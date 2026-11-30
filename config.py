import os
import streamlit as st

# .env file is optional (used on your own PC only, never uploaded to GitHub)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

APP_NAME = "VoiceGuru AI"

SUPPORTED_CLASSES = [f"Class {i}" for i in range(1, 11)]

SUPPORTED_LANGUAGES = ["English", "Telugu"]

SUPPORTED_SUBJECTS = [
    "Mathematics",
    "Science",
    "English",
    "Social Studies",
    "General Knowledge"
]


def get_api_key():
    # 1. key typed in the app (works on any computer, no secrets needed)
    key = st.session_state.get("user_api_key")
    if key:
        return key.strip()

    # 2. environment variable or .env file (PowerShell / Docker / your own PC)
    for name in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        value = os.getenv(name)
        if value:
            return value.strip()

    # 3. Streamlit secrets file (optional)
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None