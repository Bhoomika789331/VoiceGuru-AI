
from streamlit_mic_recorder import speech_to_text
import streamlit.components.v1 as components
import json

def capture_voice_question():
    return speech_to_text(
        language="en",
        start_prompt="🎤 Start Speaking",
        stop_prompt="⏹️ Stop Recording",
        just_once=True,
        key="voice_question"
    )

def speak_text(text, language="en-US"):
    safe_text = json.dumps(text)

    components.html(
        f"""
        <div>
            <button onclick="speakAnswer()">🔊 Listen</button>
            <p id="voiceStatus" style="font-size:13px;"></p>
        </div>

        <script>
        const answer = {safe_text};
        const language = "{language}";

        function speakAnswer() {{
            window.speechSynthesis.cancel();

            const voices = window.speechSynthesis.getVoices();

            let selectedVoice = voices.find(
                voice => voice.lang.toLowerCase() === language.toLowerCase()
            );

            if (!selectedVoice && language === "te-IN") {{
                selectedVoice = voices.find(
                    voice => voice.lang.toLowerCase().startsWith("te")
                );
            }}

            if (language === "te-IN" && !selectedVoice) {{
                document.getElementById("voiceStatus").innerText =
                    "Telugu voice is not available on this device. Please read the Telugu text.";
                return;
            }}

            const speech = new SpeechSynthesisUtterance(answer);
            speech.lang = language;
            speech.rate = 0.85;

            if (selectedVoice) {{
                speech.voice = selectedVoice;
            }}

            speech.onend = () => {{
                document.getElementById("voiceStatus").innerText = "Finished.";
            }};

            window.speechSynthesis.speak(speech);
        }}

        window.speechSynthesis.onvoiceschanged = () => {{}};
        </script>
        """,
        height=85
    )
