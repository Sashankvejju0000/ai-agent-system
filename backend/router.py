def needs_agent_mode(prompt: str) -> bool:
    keywords = [
        "plan", "step by step", "research",
        "analyze", "compare", "strategy",
        "schedule", "workflow"
    ]
    return any(word in prompt.lower() for word in keywords)
