import streamlit as st
from PIL import Image
import html
import io

from config import APP_NAME, get_api_key
from ai_teacher import get_ai_answer, get_explanation
from voice_engine import capture_voice_question, speak_text


# PAGE SETTINGS
st.set_page_config(
    page_title="VoiceGuru AI",
    page_icon="📚",
    layout="centered"
)


# COMPACT DESIGN
st.markdown("""
<style>
.stApp {
    background: #fffaf3;
}

.block-container {
    max-width: 720px;
    padding-top: 0.8rem;
    padding-bottom: 1.2rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: #eee5ff;
    padding: 12px 18px;
    border-radius: 16px;
    margin-bottom: 10px;
    border: 1px solid #e3d5ff;
}

.hero h1 {
    color: #493477;
    font-size: 25px;
    margin: 0;
    padding: 0;
}

.hero p {
    color: #71628e;
    font-size: 13px;
    margin: 2px 0 0 0;
}

.section-title {
    color: #493477;
    font-weight: 700;
    font-size: 16px;
    margin-bottom: 5px;
}

div.stButton > button {
    border-radius: 12px;
    min-height: 38px;
    font-weight: 600;
    border: 1px solid #e5d9f5;
    padding: 4px 10px;
}

div.stButton > button[kind="primary"] {
    background: #7856c9;
    color: white;
    border: none;
}

div[data-testid="stTextArea"] textarea {
    border-radius: 12px;
    background: white;
}

.answer-card {
    background: #f0eaff;
    border: 1px solid #e0d2ff;
    border-radius: 15px;
    padding: 15px;
    color: #38265f;
    line-height: 1.65;
    overflow-wrap: anywhere;
}

.footer {
    text-align: center;
    color: #867b97;
    font-size: 11px;
    padding-top: 10px;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.65rem;
}

/* Compact upload button (no big dashed box, no "200MB" text) */
[data-testid="stFileUploaderDropzone"] {
    padding: 0;
    border: none;
    background: transparent;
    min-height: 0;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
    display: none;
}
[data-testid="stFileUploaderDropzone"] button {
    width: 100%;
    min-height: 2.5rem;
    justify-content: center;
}
[data-testid="stFileUploader"] section + div {
    padding-top: 0.25rem;
}
</style>
""", unsafe_allow_html=True)


# SESSION STATE
defaults = {
    "question": "",
    "answer": "",
    "answer_te": "",
    "question_used": "",
    "show_camera": False,
    "camera_bytes": None,
    "last_upload_id": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# HEADER
st.markdown("""
<div class="hero">
    <h1>📚 VoiceGuru AI</h1>
    <p>Learn by Voice • Text • Photo | English • తెలుగు</p>
</div>
""", unsafe_allow_html=True)


# VOICE
st.markdown('<div class="section-title">🎤 Ask your AI Teacher</div>',
            unsafe_allow_html=True)

voice_lang_label = st.radio(
    "Voice language",
    ["English", "తెలుగు"],
    horizontal=True,
    key="voice_lang",
    label_visibility="collapsed",
)
voice_lang = "en-IN" if voice_lang_label == "English" else "te-IN"

st.caption(f"🎙️ Mic language: {voice_lang}")   # temporary check

voice_question = capture_voice_question(voice_lang)

if voice_question:
    st.session_state["question"] = voice_question


# TEXT QUESTION
question = st.text_area(
    "Your question",
    key="question",
    placeholder="Type or speak your school question... / మీ ప్రశ్న రాయండి లేదా చెప్పండి...",
    height=75
)


# CAMERA + PHOTO
col1, col2 = st.columns(2, gap="small")

uploaded_file = None

with col1:
    uploaded_file = st.file_uploader(
        "Upload Photo",
        type=["png", "jpg", "jpeg"],
        key="homework_upload",
        label_visibility="collapsed",
    )

# A newly uploaded file replaces any earlier camera photo
if uploaded_file is not None:
    upload_id = f"{uploaded_file.name}-{uploaded_file.size}"
    if upload_id != st.session_state.last_upload_id:
        st.session_state.last_upload_id = upload_id
        st.session_state.camera_bytes = None

with col2:
    if not st.session_state.show_camera:
        btn_label = (
            "🔄 Retake Photo"
            if st.session_state.camera_bytes
            else "📷 Take Photo"
        )
        if st.button(btn_label, use_container_width=True):
            st.session_state.camera_bytes = None
            st.session_state.show_camera = True
            st.rerun()
    else:
        if st.button("✖ Close Camera", use_container_width=True):
            st.session_state.show_camera = False
            st.rerun()

# Camera: capture once, save it, close the camera
if st.session_state.show_camera:
    shot = st.camera_input(
        "Capture Photo",
        key="homework_camera",
        label_visibility="collapsed",
    )
    if shot is not None:
        st.session_state.camera_bytes = shot.getvalue()
        st.session_state.show_camera = False
        st.rerun()


# IMAGE PROCESSING (runs once)
uploaded_image = None

try:
    if st.session_state.camera_bytes:
        uploaded_image = Image.open(
            io.BytesIO(st.session_state.camera_bytes)
        ).convert("RGB")
    elif uploaded_file is not None:
        uploaded_image = Image.open(uploaded_file).convert("RGB")
except Exception:
    st.error("Unable to read image. Please try another photo.")

if uploaded_image is not None:
    st.image(
        uploaded_image,
        caption="Homework photo",
        use_container_width=True
    )
    
# GEMINI API KEY SETTINGS
with st.expander("🔑 Configure Gemini API Key"):
    st.text_input(
        "Enter your Gemini API Key",
        type="password",
        key="user_api_key",
        placeholder="Enter your Gemini API key",
        help="Required only for AI answers. Your key is not displayed."
    )


# ASK AI
if st.button("✨ Ask AI", type="primary", use_container_width=True):

    if not question.strip() and uploaded_image is None:
        st.warning("Please speak, type or upload a question.")

    elif not get_api_key():
        st.error("Please configure your Gemini API key.")

    else:
        question_for_ai = question.strip()

        if not question_for_ai and uploaded_image is not None:
            question_for_ai = "Read and answer the question in this image."

        try:
            with st.spinner("AI is thinking..."):
                answer = get_ai_answer(question_for_ai, uploaded_image)

            if answer:
                st.session_state["answer"] = answer
                st.session_state["question_used"] = question_for_ai
                st.session_state["answer_te"] = ""   # reset Telugu for new answer
            else:
                st.warning("No answer received.")

        except Exception as error:
            st.error(f"Error: {error}")


# ANSWER (English + Telugu)
if st.session_state.get("answer"):

    st.markdown("---")
    st.markdown('<div class="section-title">🌟 AI Answer</div>',
                unsafe_allow_html=True)

    tab_en, tab_te = st.tabs(["English", "తెలుగు"])

    # ENGLISH
    with tab_en:
        st.markdown(
            f'<div class="answer-card">{html.escape(str(st.session_state["answer"]))}</div>',
            unsafe_allow_html=True
        )
        st.markdown("🔊 **Listen to Answer**")
        speak_text(st.session_state["answer"], "en-IN")

    # TELUGU
    with tab_te:
        if not st.session_state["answer_te"]:
            if st.button("తెలుగులో చూడండి (Show in Telugu)",
                         use_container_width=True,
                         key="get_telugu"):
                try:
                    with st.spinner("Preparing Telugu..."):
                        st.session_state["answer_te"] = get_explanation(
                            st.session_state["question_used"],
                            st.session_state["answer"],
                            "Telugu"
                        )
                    st.rerun()
                except Exception as error:
                    st.error(f"Telugu error: {error}")
        else:
            st.markdown(
                f'<div class="answer-card">{html.escape(str(st.session_state["answer_te"]))}</div>',
                unsafe_allow_html=True
            )
            st.markdown("🔊 **వినండి (Listen)**")
            speak_text(st.session_state["answer_te"], "te-IN")


# PARENT INFORMATION
with st.expander("🛡️ Parent & Teacher Information"):
    st.write("""
    - Designed for school learning.
    - Students should not share personal information.
    - AI answers may sometimes be incorrect.
    - Parents and teachers should guide younger students.
    - Verify important information.
    """)


# FOOTER
st.markdown("""
<div class="footer">
    Made with ❤️ for every student.
    <br>
    VoiceGuru AI | Learn • Explore • Grow
</div>
""", unsafe_allow_html=True)