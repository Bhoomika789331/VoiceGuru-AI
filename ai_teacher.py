
from google import genai
from config import get_api_key

MODEL_NAME = "gemini-3.5-flash-lite"

def get_ai_answer(question, student_class, subject):
    api_key = get_api_key()

    if not api_key:
        return "AI key is not set. Please configure your Gemini API key."

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
You are VoiceGuru AI, a friendly school teacher.

Class: {student_class}
Subject: {subject}
Question: {question}

IMPORTANT RULES:
1. Give a direct and correct answer.
2. Use very simple words suitable for the student's class.
3. Maximum 2 short sentences.
4. Maximum 30 words in total.
5. For simple maths questions, give only the calculation and answer.
6. Do not repeat the question.
7. Do not add unnecessary introductions or long explanations.
8. If unrelated to school learning, politely ask for a school-related question.
9. Never provide dangerous instructions.

Answer in simple English.
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config={"max_output_tokens": 100}
        )

        if response.text:
            return response.text.strip()

        return "Sorry, please try again."

    except Exception:
        return "Our AI teacher is busy. Please try again."

