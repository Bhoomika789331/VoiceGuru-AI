from streamlit_mic_recorder import speech_to_text
import streamlit.components.v1 as components
import json
import streamlit.components.v1 as components
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Page settings
st.set_page_config(
    page_title="VoiceGuru AI",
    page_icon="📚",
    layout="centered"
)

# Heading
st.title("📚 VoiceGuru AI")
st.write("Your Personal AI Teacher")
st.info("Welcome! Let's make learning easy.")

# Select class
student_class = st.selectbox(
    "Select Your Class",
    [f"Class {i}" for i in range(1, 11)]
)


# Voice input
st.subheader("🎤 Ask Your Question by Voice")

voice_text = speech_to_text(
    language="en",
    start_prompt="🎤 Start Speaking",
    stop_prompt="⏹️ Stop Recording",
    just_once=True,
    key="voice_input"
)

# Save recognized voice question
if voice_text:
    st.session_state["homework_question"] = voice_text

# Text question
question = st.text_area(
    "Ask your homework question",
    key="homework_question",
    placeholder="Speak or type your question here..."
)


# Image upload
st.subheader("📸 Upload Homework Image")

uploaded_image = st.file_uploader(
    "Upload your textbook or homework photo",
    type=["jpg", "jpeg", "png"]
)

# Show image preview
if uploaded_image is not None:
    st.image(
        uploaded_image,
        caption="Your uploaded homework",
        use_container_width=True
    )

# Session memory
if "short_answer" not in st.session_state:
    st.session_state.short_answer = None

if "explanation" not in st.session_state:
    st.session_state.explanation = None


# Ask AI
if st.button("Ask AI"):

    if not question.strip() and uploaded_image is None:
        st.warning("Please enter a question or upload an image.")

    elif not api_key:
        st.error("API key not found. Check your .env file.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
You are VoiceGuru AI, a friendly school teacher.

Student Class: {student_class}
Student Question: {question}

Give a scientifically correct answer.
Use simple English suitable for the student's class.
Keep the answer within 2-3 short sentences.
Do not give a long explanation yet.
"""

            contents = [prompt]

            if uploaded_image is not None:
                image_bytes = uploaded_image.getvalue()

                image_part = types.Part.from_bytes(
                    data=image_bytes,
                    mime_type=uploaded_image.type
                )

                contents.append(image_part)

            with st.spinner("Your AI teacher is thinking..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents
                )

            st.session_state.short_answer = response.text
            st.session_state.explanation = None

        except Exception as e:
            error_message = str(e)

            if "503" in error_message:
                st.warning("Our AI teacher is busy. Please try again.")
            elif "429" in error_message:
                st.warning("API request limit reached. Try again later.")
            else:
                st.error("Something went wrong. Please try again.")
                st.caption(error_message)


# Display first answer
if st.session_state.short_answer:

    st.subheader("📖 Your AI Teacher's Short Answer")
    st.write(st.session_state.short_answer)

    # Voice output for first answer
    answer_text = json.dumps(st.session_state.short_answer)

    components.html(
        f"""
        <button onclick="speakAnswer()">
            🔊 Listen to Answer
        </button>

        <script>
        const answer = {answer_text};

        function speakAnswer() {{
            window.speechSynthesis.cancel();

            const speech = new SpeechSynthesisUtterance(answer);
            speech.lang = "en-US";
            speech.rate = 0.9;

            window.speechSynthesis.speak(speech);
        }}

        // Try to speak automatically
        speakAnswer();
        </script>
        """,
        height=60
    )

    st.divider()

    st.subheader("🌍 Would you like the explanation in English or Telugu?")

    language = st.radio(
        "Choose your explanation language:",
        ["English", "Telugu"],
        horizontal=True,
        key="explanation_language"
    )

    if st.button("Explain to Me"):

        try:
            client = genai.Client(api_key=api_key)

            explanation_prompt = f"""
You are VoiceGuru AI, a friendly Telugu and English school teacher.

Student Class: {student_class}
Student Question: {question}

Short Answer:
{st.session_state.short_answer}

The student selected: {language}

IMPORTANT:
If the selected language is Telugu:
- Write the entire explanation in natural Telugu script.
- Use తెలుగు అక్షరాలు only.
- Do NOT write Telugu using English letters.
- Do NOT give English explanations.
- Explain in simple Telugu suitable for Class {student_class} students.

If the selected language is English:
- Explain entirely in simple English.

Explain the concept in 3 to 5 short sentences.
Give one simple real-life example.
Do not return numbers or codes instead of an explanation.
"""

            with st.spinner("Your teacher is preparing the explanation..."):

                explanation_response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=explanation_prompt
                )

            st.session_state.explanation = explanation_response.text

        except Exception as e:
            st.error("Could not generate the explanation. Please try again.")
            st.caption(str(e))


    # Display explanation
    if st.session_state.explanation:

        st.subheader(f"📚 Explanation in {language}")
        st.write(st.session_state.explanation)

        explanation_text = json.dumps(st.session_state.explanation)

        voice_language = "te-IN" if language == "Telugu" else "en-US"

        components.html(
            f"""
            <button onclick="speakExplanation()">
                🔊 Listen to Explanation
            </button>

            <script>
            const explanation = {explanation_text};

            function speakExplanation() {{
                window.speechSynthesis.cancel();

                const speech = new SpeechSynthesisUtterance(explanation);
                speech.lang = "{voice_language}";
                speech.rate = 0.9;

                window.speechSynthesis.speak(speech);
            }}
            </script>
            """,
            height=60
        )