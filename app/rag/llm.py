from groq import Groq
from core.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def generate_answer(messages):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",   # best model on Groq
        messages=messages,
        temperature=0.3,
        max_tokens=800
    )

    return response.choices[0].message.content