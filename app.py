
import streamlit as st

from config import (
    APP_NAME,
    SUPPORTED_CLASSES,
    SUPPORTED_SUBJECTS,
    get_api_key
)
from ai_teacher import get_ai_answer
from voice_engine import capture_voice_question, speak_text

st.set_page_config(
    page_title=APP_NAME,
    page_icon="📚",
    layout="centered"
)

st.title("📚 VoiceGuru AI")
st.subheader("Your Safe, Voice-First AI Teacher")

st.info("Speak your school question. Learn in simple English and Telugu.")

student_class = st.selectbox(
    "Select your class",
    SUPPORTED_CLASSES
)

subject = st.selectbox(
    "Select your subject",
    SUPPORTED_SUBJECTS
)

st.subheader("🎤 Ask Your Question by Voice")

voice_question = capture_voice_question()

if voice_question:
    st.session_state["question"] = voice_question

question = st.text_area(
    "Your question",
    key="question",
    placeholder="Speak or type your school question here..."
)

if st.button("📖 Ask VoiceGuru", type="primary"):
    if not question.strip():
        st.warning("Please speak or type a question.")
    elif not get_api_key():
        st.error("AI key is not set. Please configure your Gemini API key.")
    else:
        with st.spinner("Your AI teacher is thinking..."):
            answer = get_ai_answer(
                question,
                student_class,
                subject
            )
            st.session_state["answer"] = answer
            st.session_state["explanation"] = None

if st.session_state.get("answer"):
    st.divider()
    st.subheader("📚 Your AI Teacher's Answer")

    st.write(st.session_state["answer"])
    speak_text(st.session_state["answer"], "en-US")

    st.subheader("🌍 Choose your explanation language")

    language = st.radio(
        "Explain in:",
        ["English", "Telugu"],
        horizontal=True
    )

    if st.button("Explain to Me"):
        if not get_api_key():
            st.error("AI key is not set.")
        else:
            from google import genai

            client = genai.Client(api_key=get_api_key())

            prompt = f"""
Explain this school question to a {student_class} student.

Question: {question}

Answer: {st.session_state['answer']}

Language: {language}

Use 3 to 5 short sentences.
Use a simple real-life example.
If Telugu is selected, write entirely in Telugu script.
If English is selected, use simple English.
"""

            try:
                with st.spinner("Preparing your explanation..."):
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                st.session_state["explanation"] = response.text

            except Exception:
                st.error("Our AI teacher is busy. Please try again.")

    if st.session_state.get("explanation"):
        st.subheader(f"Explanation in {language}")
        st.write(st.session_state["explanation"])

        voice_language = "te-IN" if language == "Telugu" else "en-US"
        speak_text(
            st.session_state["explanation"],
            voice_language
        )

with st.expander("👨‍👩‍👧 Parent & Teacher Safety Information"):
    st.write("""
    - Designed for school learning from Class 1 to Class 10.
    - Students should not share personal information.
    - AI answers can sometimes be incorrect. Please verify important information.
    - Parents and teachers should guide younger students.
    """)
