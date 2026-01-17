from retry_controller import autonomous_loop
from memory import ShortTermMemory

def run_agent(goal: str):
    memory = ShortTermMemory()
    result = autonomous_loop(goal, memory)
    return result
