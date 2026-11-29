
import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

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
    return GEMINI_API_KEY
