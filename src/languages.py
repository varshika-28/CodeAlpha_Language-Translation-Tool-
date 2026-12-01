"""Supported language names and their MyMemory API language codes."""

from typing import Dict, List, Optional

# Maps user-friendly language names to ISO 639-1 / RFC3066 codes used by MyMemory.
SUPPORTED_LANGUAGES: Dict[str, str] = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Hindi": "hi",
    "Arabic": "ar",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Dutch": "nl",
    "Turkish": "tr",
    "Tamil": "ta",
    "Telugu": "te",
}


def get_language_names() -> List[str]:
    """Return the list of supported language display names."""
    return list(SUPPORTED_LANGUAGES.keys())


def get_language_code(language_name: str) -> Optional[str]:
    """Return the API language code for a display name, or None if unsupported."""
    return SUPPORTED_LANGUAGES.get(language_name)
