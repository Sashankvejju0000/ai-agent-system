import json
from groq_client import get_groq_client
from config import GROQ_MODEL, TEMPERATURE_PLANNER, PLANNER_AGENT_NAME
from vector_memory import VectorMemory

client = get_groq_client()
memory = VectorMemory()

def planner_agent(goal: str) -> dict:
    similar_memories = memory.search(goal)

    system_prompt = f"""
You are {PLANNER_AGENT_NAME}.

Relevant past experience:
{similar_memories}

Your job:
1. Understand the user's goal
2. Use past experience if helpful
3. Break the goal into steps
4. Decide required tools

Available tools:
- calculator
- file_reader
- none

Output ONLY valid JSON.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": goal}
        ],
        temperature=TEMPERATURE_PLANNER
    )

    plan = json.loads(response.choices[0].message.content)

    # Store plan in long-term memory
    memory.add(f"Goal: {goal} | Plan: {plan}")

    return plan
