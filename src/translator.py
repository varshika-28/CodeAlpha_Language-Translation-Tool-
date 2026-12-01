"""Translation service module for the MyMemory Translation API."""

import html
from typing import Any, Dict, Optional

import requests

from src.config import (
    APIConfig,
    MAX_INPUT_BYTES,
    MYMEMORY_API_URL,
    REQUEST_TIMEOUT_SECONDS,
    load_api_config,
)
from src.languages import get_language_code


class TranslationError(Exception):
    """Raised when input validation or the translation API request fails."""


class SameLanguageError(TranslationError):
    """Raised when the selected source and target languages are identical."""


def get_utf8_byte_length(text: str) -> int:
    """Return the UTF-8 byte length of text (used for the 500-byte API limit)."""
    return len(text.encode("utf-8"))


def validate_request(
    text: str,
    source_language: str,
    target_language: str,
) -> tuple[str, str, str]:
    """Validate user input and resolve language names to API codes.

    Returns:
        A tuple of (cleaned_text, source_code, target_code).

    Raises:
        TranslationError: If input text or language selection is invalid.
        SameLanguageError: If source and target languages are the same.
    """
    if not isinstance(text, str) or not text.strip():
        raise TranslationError("Please enter some text to translate.")

    cleaned_text = text.strip()
    byte_length = get_utf8_byte_length(cleaned_text)
    if byte_length > MAX_INPUT_BYTES:
        raise TranslationError(
            f"Input text is too long ({byte_length} bytes). "
            f"Maximum allowed is {MAX_INPUT_BYTES} bytes per request."
        )

    source_code = get_language_code(source_language)
    if not source_code:
        raise TranslationError(
            f"Unsupported source language: '{source_language}'."
        )

    target_code = get_language_code(target_language)
    if not target_code:
        raise TranslationError(
            f"Unsupported target language: '{target_language}'."
        )

    if source_code == target_code:
        raise SameLanguageError(
            "Source and target languages are the same. "
            "Please select two different languages."
        )

    return cleaned_text, source_code, target_code


def _parse_mymemory_response(data: Any) -> str:
    """Validate the JSON payload from MyMemory and extract translated text."""
    if not isinstance(data, dict):
        raise TranslationError(
            "Received an unexpected response from the translation service."
        )

    if data.get("quotaFinished") is True:
        raise TranslationError(
            "Daily translation quota exceeded. Please try again later or add "
            "a valid MYMEMORY_EMAIL in your .env file."
        )

    response_status = data.get("responseStatus")
    details = str(data.get("responseDetails") or "")

    if response_status != 200:
        details_upper = details.upper()
        if "INVALID LANGUAGE PAIR" in details_upper:
            raise TranslationError(
                "The selected language pair is not supported by the translation service."
            )
        if "QUOTA" in details_upper or "LIMIT" in details_upper:
            raise TranslationError(
                "Translation rate limit or quota exceeded. Please try again later."
            )
        if response_status in (401, 403):
            raise TranslationError(
                "Authentication failed or access was denied by the translation service."
            )
        raise TranslationError(
            "The translation service could not complete this request. Please try again."
        )

    response_data = data.get("responseData")
    if not isinstance(response_data, dict):
        raise TranslationError(
            "Received an unexpected response from the translation service."
        )

    translated_text = response_data.get("translatedText")
    if not isinstance(translated_text, str) or not translated_text.strip():
        # MyMemory's top TM match can occasionally be empty; check fallback matches.
        for match in data.get("matches") or []:
            if isinstance(match, dict):
                candidate = match.get("translation")
                if isinstance(candidate, str) and candidate.strip():
                    translated_text = candidate
                    break

    if not isinstance(translated_text, str) or not translated_text.strip():
        raise TranslationError(
            "The translation service returned an empty translation."
        )

    return html.unescape(translated_text).strip()


def translate_text(
    text: str,
    source_language: str,
    target_language: str,
    config: Optional[APIConfig] = None,
) -> str:
    """Translate text from source_language to target_language via MyMemory API.

    Args:
        text: The text entered by the user.
        source_language: Display name of the source language (e.g., "English").
        target_language: Display name of the target language (e.g., "Spanish").
        config: Optional APIConfig; loaded from environment if omitted.

    Returns:
        The translated text string.

    Raises:
        SameLanguageError: When source and target languages match.
        TranslationError: When validation, network, or API errors occur.
    """
    cleaned_text, source_code, target_code = validate_request(
        text, source_language, target_language
    )

    active_config = config if config is not None else load_api_config()

    params: Dict[str, str] = {
        "q": cleaned_text,
        "langpair": f"{source_code}|{target_code}",
    }
    if active_config.email:
        params["de"] = active_config.email
    if active_config.api_key:
        params["key"] = active_config.api_key

    try:
        response = requests.get(
            MYMEMORY_API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
    except requests.exceptions.Timeout as exc:
        raise TranslationError(
            "The translation request timed out. Please try again."
        ) from exc
    except requests.exceptions.ConnectionError as exc:
        raise TranslationError(
            "Unable to connect to the translation service. "
            "Please check your internet connection."
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise TranslationError(
            "A network error occurred while contacting the translation service."
        ) from exc

    if response.status_code == 429:
        raise TranslationError(
            "Translation rate limit or quota exceeded. Please try again later."
        )
    if response.status_code in (401, 403):
        raise TranslationError(
            "Authentication failed or access was denied. "
            "Please check your optional credentials in .env."
        )
    if response.status_code >= 500:
        raise TranslationError(
            "The translation service is temporarily unavailable. Please try again later."
        )
    if response.status_code != 200:
        raise TranslationError(
            "The translation request failed. Please try again later."
        )

    try:
        payload = response.json()
    except ValueError as exc:
        raise TranslationError(
            "Received an unexpected response from the translation service."
        ) from exc

    return _parse_mymemory_response(payload)
