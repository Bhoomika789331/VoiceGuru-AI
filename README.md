# 📚 VoiceGuru AI

### Your Safe, Voice-First AI Teacher

VoiceGuru AI is an AI-powered educational assistant designed for school students from Class 1 to Class 10. It helps students learn, understand homework, and explore school subjects by asking questions through voice, text, or images.

Our goal is to make learning simple, interactive, and accessible to every student.

## 🌟 Key Features

- 🎤 Voice Questions – Ask questions naturally using your voice.
- ✍️ Text Questions – Type questions whenever needed.
- 📷 Image-Based Learning – Upload homework or textbook images and ask questions.
- 🤖 AI-Powered Answers – Get educational responses using Google Gemini.
- 🌍 Language Support – English and Telugu explanations.
- 🔊 Voice Answers – Listen to answers using text-to-speech.
- 📚 Class Selection – Learning support for Classes 1–10.
- 📖 Multiple Subjects – Support for different school subjects.
- 🛡️ Student Safety – Designed with responsible AI and student privacy awareness.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | User interface |
| Google Gemini API | AI-powered answers |
| Streamlit Mic Recorder | Voice input |
| Edge TTS / Browser Speech Synthesis | Voice output |
| Docker | Containerization (optional) |

## 📁 Project Structure

```text
VoiceGuru-AI/
│
├── app.py
├── ai_teacher.py
├── config.py
├── voice_engine.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Bhoomika789331/VoiceGuru-AI.git
```

### 2. Open the project folder

```bash
cd VoiceGuru-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

Open the Local URL displayed in your terminal (usually http://localhost:8501).

## 🐳 Docker Setup (Optional)

If Docker Desktop is installed and running:

```bash
docker compose up -d --build
```

Open http://localhost:8501.

To stop:

```bash
docker compose down
```

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Google Gemini API key required for AI responses |

## 🛡️ Safety and Responsible AI

- Designed for educational assistance.
- Students should avoid sharing personal information.
- AI-generated answers may sometimes be inaccurate.
- Parents and teachers should guide younger students.
- Important educational information should be verified.

## 🚀 Future Scope

- Personalized learning experiences.
- More Indian language support.
- Improved speech recognition.
- Interactive quizzes and practice exercises.
- Progress tracking for students.

## 🎯 Our Vision

We believe every student deserves access to quality learning support.

VoiceGuru AI aims to remove barriers in learning by allowing students to ask questions naturally through voice, text, and images.

**VoiceGuru AI – Every Question Deserves an Answer! ❤️**

---

**Developed for Scaler × Wispr Flow Hackathon 2026**
