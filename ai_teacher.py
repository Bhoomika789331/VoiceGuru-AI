from google import genai
from config import get_api_key

MODEL_NAME = "gemini-3.5-flash-lite"


def get_ai_answer(question, image=None):

    api_key = get_api_key()

    if not api_key:
        return "AI key is not set. Please configure your Gemini API key."

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
You are VoiceGuru AI, a friendly and patient school teacher.

You help students from Class 1 to Class 10.

Student question: {question}

Follow these rules:
1. Give a correct answer in very simple English.
   (The student may ask in English or Telugu. Always answer in English.)
2. Use words suitable for school students.
3. Keep the answer clear and easy to understand.
4. For maths, show each calculation step.
5. For science, explain concepts with simple examples.
6. For definitions, give a short and accurate definition.
7. If an image is provided, carefully read the question.
8. Never guess if the image or question is unclear.
9. If information is missing, ask the student to clarify.
10. If the question is unrelated to education,
    politely guide the student back to learning.
11. Never provide dangerous instructions.
12. Do NOT start with any greeting or introduction
    (no "Hello", no "I am VoiceGuru AI", no "Let's learn").
13. Do NOT end with any closing line, encouragement or follow-up
    question (no "Keep up your curiosity", no "Do you have any other questions?").
14. Start directly with "Answer:".


Use this format when suitable:

Answer:
[Direct answer]

Simple Explanation:
[Explain in easy English]

Example:
[Give one simple example]

Keep the response short and student-friendly.
"""

        content = [prompt]

        if image is not None:
            content.append(image)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=content,
            config={"max_output_tokens": 600}
        )

        if response.text:
            return response.text.strip()

        return "Sorry, I could not understand the question. Please try again."

    except Exception as e:
        print("AI Error:", e)
        return "Our AI teacher is busy. Please try again."


def translate_answer(answer, language="Telugu"):
    """Translate the English answer into Telugu (same meaning, same structure)."""

    api_key = get_api_key()

    if not api_key:
        return "AI key is not set."

    if language != "Telugu":
        return answer

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
You are a careful English to Telugu translator for school students.

Translate the text below into natural, simple Telugu.
Use Telugu script (తెలుగు అక్షరాలు).

Rules:
1. Keep the same meaning. Do not add new facts or remove facts.
2. Keep the same structure and order.
3. Translate the headings:
   Answer -> సమాధానం
   Simple Explanation -> సులభమైన వివరణ
   Example -> ఉదాహరణ
4. Keep numbers, formulas and calculation steps exactly the same.
5. Keep technical terms in English inside brackets only when needed.
6. Use easy words that school children understand.
7. If the text has a greeting at the start (like "Hello" or "I am VoiceGuru AI")
   or an encouraging line at the end, leave those lines out.
8. Output only the Telugu translation, nothing else.

Text:
{answer}
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config={"max_output_tokens": 1500}
        )

        if response.text:
            return response.text.strip()

        return "క్షమించండి, దయచేసి మళ్లీ ప్రయత్నించండి."

    except Exception as e:
        print("Translation Error:", e)
        return "Our AI teacher is busy. Please try again."


def get_explanation(question, answer, language):

    api_key = get_api_key()

    if not api_key:
        return "AI key is not set."

    try:
        client = genai.Client(api_key=api_key)

        if language == "Telugu":

            language_instruction = """
Explain completely in natural and simple Telugu.
Use Telugu script (తెలుగు అక్షరాలు).

Use English technical terms in brackets only when necessary.
Avoid difficult Telugu words.
Make the explanation easy for school children to understand.
"""

            output_format = """
నిర్వచనం:
[విషయం గురించి చిన్న నిర్వచనం]

సులభమైన వివరణ:
[చాలా సులభంగా వివరించండి]

ఉదాహరణ:
[ఒక చిన్న ఉదాహరణ ఇవ్వండి]

ముఖ్యమైన విషయం:
[గుర్తుంచుకోవాల్సిన విషయం]
"""

        else:

            language_instruction = """
Explain completely in simple English.
Use short sentences and easy words.
Make it suitable for school children.
"""

            output_format = """
Definition:
[Give a short definition]

Simple Explanation:
[Explain in easy words]

Example:
[Give one simple example]

Important Point:
[Give one point to remember]
"""

        prompt = f"""
You are VoiceGuru AI, a friendly school teacher.

Original question:
{question}

Correct answer:
{answer}

Language instructions:
{language_instruction}

Follow these rules:
1. Explain step by step.
2. Use the requested output format.
3. Keep each section short and clear.
4. Give one useful real-life or textbook example.
5. Do not change the meaning of the original answer.
6. Do not invent facts or examples.
7. For maths, explain the calculation step by step.
8. For science, explain the scientific concept correctly.
9. For difficult topics, use simple comparisons.
10. Keep the explanation appropriate for school students.

Output format:
{output_format}
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config={"max_output_tokens": 1000}
        )

        if response.text:
            return response.text.strip()

        return "Sorry, please try again."

    except Exception as e:
        print("Explanation Error:", e)
        return "Our AI teacher is busy. Please try again."