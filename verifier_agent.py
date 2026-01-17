from groq_client import get_groq_client
from config import GROQ_MODEL

client = get_groq_client()

def verifier_agent(goal: str, plan: dict, execution_logs: list, attempt: int) -> dict:
    """
    Improved Verifier Agent with scoring rubric
    """

    system_prompt = """
You are an expert AI evaluator.

Evaluate the solution STRICTLY using this rubric:

Score 0.0–1.0:
- 0.9–1.0 → Fully satisfies goal, clear steps, actionable
- 0.7–0.89 → Mostly correct, minor improvements possible
- 0.5–0.69 → Generic, shallow, or incomplete
- <0.5 → Incorrect or weak

IMPORTANT:
- If retries improve structure, score MUST increase
- Do NOT repeat the same score if improvement is visible

Respond ONLY in JSON:
{
  "goal_achieved": true/false,
  "confidence_score": number,
  "feedback": "clear explanation"
}
"""

    user_prompt = f"""
GOAL:
{goal}

PLAN:
{plan}

EXECUTION LOGS:
{execution_logs}

ATTEMPT NUMBER:
{attempt + 1}
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.1
    )

    import json
    return json.loads(response.choices[0].message.content)
