"""
config.py
---------
Loads environment variables and provides the Gemini API key.
"""

import os
from dotenv import load_dotenv

# Load variables from .env file into environment
load_dotenv()


def get_api_key() -> str:
    """Return the Gemini API key from the environment."""
    key = os.getenv("GEMINI_API_KEY", "")
    return key


def is_api_key_valid() -> bool:
    """Check if the API key looks non-empty."""
    return bool(get_api_key().strip())
