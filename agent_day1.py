from groq_client import get_groq_client
from config import GROQ_MODEL, TEMPERATURE_AGENT

client = get_groq_client()

def ai_agent(task: str) -> str:
    system_prompt = (
        "You are an intelligent AI agent. "
        "Understand the task, think step by step, "
        "and give a clear structured response."
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task}
        ],
        temperature=TEMPERATURE_AGENT
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    task = "Create a 3-step plan to learn Python"
    print("\n🤖 AI AGENT OUTPUT\n")
    print(ai_agent(task))
