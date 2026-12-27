import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")


def _get_windows_user_environment(name: str) -> str | None:
    if os.name != "nt":
        return None

    try:
        import winreg

        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as environment_key:
            value, _ = winreg.QueryValueEx(environment_key, name)
            return value if isinstance(value, str) and value else None
    except (ImportError, OSError):
        return None


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY_1") or _get_windows_user_environment("GEMINI_API_KEY_1")


def get_gemini_api_key() -> str:
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY_1 is not set in the environment.")
    return GEMINI_API_KEY
