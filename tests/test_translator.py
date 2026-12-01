"""Unit tests for the Language Translation Tool."""

import os
import unittest
from unittest.mock import Mock, patch

import requests

from src.config import APIConfig, MAX_INPUT_BYTES, load_api_config
from src.translator import (
    SameLanguageError,
    TranslationError,
    translate_text,
    validate_request,
)


class TestValidation(unittest.TestCase):
    """Tests for input and language validation."""

    def test_empty_input_raises_error(self) -> None:
        with self.assertRaises(TranslationError) as ctx:
            validate_request("   \n\t  ", "English", "Spanish")
        self.assertIn("enter some text", str(ctx.exception).lower())

    def test_input_exceeding_500_bytes_raises_error(self) -> None:
        long_text = "a" * (MAX_INPUT_BYTES + 1)
        with self.assertRaises(TranslationError) as ctx:
            validate_request(long_text, "English", "Spanish")
        self.assertIn("500 bytes", str(ctx.exception))

    def test_multibyte_utf8_exceeding_500_bytes_raises_error(self) -> None:
        # Each 'é' is 2 bytes in UTF-8; 251 characters = 502 bytes.
        multibyte_text = "é" * 251
        with self.assertRaises(TranslationError):
            validate_request(multibyte_text, "French", "English")

    def test_unsupported_source_language_raises_error(self) -> None:
        with self.assertRaises(TranslationError):
            validate_request("Hello", "Klingon", "Spanish")

    def test_unsupported_target_language_raises_error(self) -> None:
        with self.assertRaises(TranslationError):
            validate_request("Hello", "English", "Klingon")

    def test_same_source_and_target_raises_same_language_error(self) -> None:
        with self.assertRaises(SameLanguageError):
            validate_request("Hello", "English", "English")

    def test_valid_request_returns_cleaned_text_and_codes(self) -> None:
        cleaned, src, tgt = validate_request("  Hello world  ", "English", "Spanish")
        self.assertEqual(cleaned, "Hello world")
        self.assertEqual(src, "en")
        self.assertEqual(tgt, "es")


class TestConfig(unittest.TestCase):
    """Tests for environment configuration loading."""

    @patch.dict(os.environ, {"MYMEMORY_EMAIL": "your_email@example.com", "MYMEMORY_API_KEY": ""}, clear=False)
    def test_placeholder_email_is_ignored(self) -> None:
        with patch("src.config.load_dotenv"):
            cfg = load_api_config()
        self.assertIsNone(cfg.email)
        self.assertFalse(cfg.has_email)
        self.assertIsNone(cfg.api_key)


class TestTranslateAPI(unittest.TestCase):
    """Tests for MyMemory API request, response parsing, and error handling."""

    @patch("src.translator.requests.get")
    def test_successful_translation_and_html_unescape(self, mock_get: Mock) -> None:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "responseData": {"translatedText": "Buenos d&iacute;as"},
            "responseStatus": 200,
            "responseDetails": "",
            "quotaFinished": False,
        }
        mock_get.return_value = mock_response

        result = translate_text(
            "Good morning",
            "English",
            "Spanish",
            config=APIConfig(email="user@example.com"),
        )
        self.assertEqual(result, "Buenos días")
        _, kwargs = mock_get.call_args
        self.assertEqual(kwargs["params"]["langpair"], "en|es")
        self.assertEqual(kwargs["params"]["de"], "user@example.com")

    @patch("src.translator.requests.get")
    def test_timeout_raises_friendly_error(self, mock_get: Mock) -> None:
        mock_get.side_effect = requests.exceptions.Timeout()
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("timed out", str(ctx.exception).lower())

    @patch("src.translator.requests.get")
    def test_connection_error_raises_friendly_error(self, mock_get: Mock) -> None:
        mock_get.side_effect = requests.exceptions.ConnectionError()
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("internet connection", str(ctx.exception).lower())

    @patch("src.translator.requests.get")
    def test_http_429_raises_rate_limit_error(self, mock_get: Mock) -> None:
        mock_response = Mock(status_code=429)
        mock_get.return_value = mock_response
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("quota", str(ctx.exception).lower())

    @patch("src.translator.requests.get")
    def test_http_500_raises_server_unavailable_error(self, mock_get: Mock) -> None:
        mock_response = Mock(status_code=503)
        mock_get.return_value = mock_response
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("unavailable", str(ctx.exception).lower())

    @patch("src.translator.requests.get")
    def test_quota_finished_flag_raises_error(self, mock_get: Mock) -> None:
        mock_response = Mock(status_code=200)
        mock_response.json.return_value = {
            "responseData": {"translatedText": ""},
            "responseStatus": 200,
            "quotaFinished": True,
        }
        mock_get.return_value = mock_response
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("quota", str(ctx.exception).lower())

    @patch("src.translator.requests.get")
    def test_invalid_language_pair_in_payload_raises_error(self, mock_get: Mock) -> None:
        mock_response = Mock(status_code=200)
        mock_response.json.return_value = {
            "responseData": {"translatedText": ""},
            "responseStatus": 403,
            "responseDetails": "INVALID LANGUAGE PAIR SPECIFIED",
            "quotaFinished": False,
        }
        mock_get.return_value = mock_response
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("not supported", str(ctx.exception).lower())

    @patch("src.translator.requests.get")
    def test_fallback_to_matches_when_primary_text_is_empty(self, mock_get: Mock) -> None:
        mock_response = Mock(status_code=200)
        mock_response.json.return_value = {
            "responseData": {"translatedText": ""},
            "responseStatus": 200,
            "quotaFinished": False,
            "matches": [
                {"translation": ""},
                {"translation": "Bonjour comment vas-tu aujourd'hui"},
            ],
        }
        mock_get.return_value = mock_response
        result = translate_text("Hello, how are you today?", "English", "French", config=APIConfig())
        self.assertEqual(result, "Bonjour comment vas-tu aujourd'hui")

    @patch("src.translator.requests.get")
    def test_malformed_json_raises_error(self, mock_get: Mock) -> None:
        mock_response = Mock(status_code=200)
        mock_response.json.side_effect = ValueError("Invalid JSON")
        mock_get.return_value = mock_response
        with self.assertRaises(TranslationError) as ctx:
            translate_text("Hello", "English", "Spanish", config=APIConfig())
        self.assertIn("unexpected response", str(ctx.exception).lower())


if __name__ == "__main__":
    unittest.main()
