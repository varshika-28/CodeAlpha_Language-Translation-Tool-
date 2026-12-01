"""Application configuration and environment variable loading."""

from dataclasses import dataclass
import os
from typing import Optional

from dotenv import load_dotenv

# MyMemory Translation API endpoint (HTTPS required)
MYMEMORY_API_URL = "https://api.mymemory.translated.net/get"

# MyMemory GET ?q= parameter accepts up to 500 bytes per request
MAX_INPUT_BYTES = 500

# Timeout (in seconds) so requests do not hang indefinitely
REQUEST_TIMEOUT_SECONDS = 10

_PLACEHOLDER_EMAIL = "your_email@example.com"


@dataclass(frozen=True)
class APIConfig:
    """Holds optional credentials loaded from environment variables."""

    email: Optional[str] = None
    api_key: Optional[str] = None

    @property
    def has_email(self) -> bool:
        """Return True when a real contact email is configured."""
        return bool(self.email)


def load_api_config() -> APIConfig:
    """Load optional MyMemory settings from .env or environment variables.

    MyMemory works in anonymous mode (up to 5,000 characters/day) even when
    no credentials are provided. Supplying a valid MYMEMORY_EMAIL increases
    the free daily quota to 50,000 characters/day.
    """
    load_dotenv()

    raw_email = os.getenv("MYMEMORY_EMAIL", "").strip()
    email = None if not raw_email or raw_email == _PLACEHOLDER_EMAIL else raw_email

    raw_key = os.getenv("MYMEMORY_API_KEY", "").strip()
    api_key = raw_key or None

    return APIConfig(email=email, api_key=api_key)
