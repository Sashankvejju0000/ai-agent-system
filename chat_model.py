from groq_client import get_groq_client
from config import GROQ_MODEL

client = get_groq_client()

def chat_response(message: str) -> str:
    system_prompt = (
        "You are a helpful AI assistant like ChatGPT. "
        "Answer clearly, naturally, and accurately. "
        "Use simple language and examples when helpful."
    )

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            temperature=0.6
        )
        return response.choices[0].message.content

    except Exception:
        return "⚠️ AI service is temporarily unavailable. Please try again."
