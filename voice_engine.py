import asyncio
import tempfile
import os
import streamlit as st
import edge_tts

from streamlit_mic_recorder import speech_to_text


def capture_voice_question(language="en-IN"):
    return speech_to_text(
        language=language,                      # "en-IN" or "te-IN"
        start_prompt="🎤 Start Speaking",
        stop_prompt="⏹️ Stop Recording",
        just_once=True,
        key=f"voice_question_{language}"        # separate mic per language
    )
    


async def generate_speech(text, voice):
    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate="-10%"
    )

    with tempfile.NamedTemporaryFile(
        suffix=".mp3",
        delete=False
    ) as audio_file:
        audio_path = audio_file.name

    try:
        await communicate.save(audio_path)

        with open(audio_path, "rb") as file:
            audio_bytes = file.read()

        return audio_bytes

    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)


def speak_text(answer, language="te-IN"):
    if not answer or not answer.strip():
        return

    if language.startswith("te"):
        voice = "te-IN-ShrutiNeural"
    else:
        voice = "en-IN-NeerjaNeural"

    try:
        audio_bytes = asyncio.run(
            generate_speech(answer, voice)
        )

        st.audio(
            audio_bytes,
            format="audio/mp3"
        )

    except Exception as error:
        st.error(f"Voice generation failed: {error}")