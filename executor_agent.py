from typing import Dict, List
from tools import calculator, file_reader

def execute_step(step: str, tools_required: List[str]) -> Dict:
    """
    Execute a single step using required tools (if any)
    """
    log = {"step": step, "action": None, "result": None}

    # Tool-based execution
    if "calculator" in tools_required:
        # Example heuristic: detect math expressions
        log["action"] = "calculator"
        log["result"] = calculator(step)

    elif "file_reader" in tools_required:
        log["action"] = "file_reader"
        log["result"] = file_reader(step)

    else:
        # No tool needed; mark as informational execution
        log["action"] = "none"
        log["result"] = f"Step acknowledged: {step}"

    return log


def executor_agent(plan: Dict) -> Dict:
    """
    Executor Agent:
    - Reads planner JSON
    - Executes steps
    - Returns execution logs
    """
    execution_logs = []

    steps = plan.get("steps", [])
    tools_required = plan.get("tools_required", ["none"])

    for idx, step in enumerate(steps, start=1):
        log = execute_step(step, tools_required)
        log["step_number"] = idx
        execution_logs.append(log)

    return {
        "goal": plan.get("goal"),
        "status": "completed",
        "execution_logs": execution_logs
    }


if __name__ == "__main__":
    # Sample plan (normally comes from planner_agent)
    sample_plan = {
        "goal": "Prepare a 7-day Python study plan",
        "steps": [
            "Identify Python basics to cover",
            "Allocate topics across 7 days",
            "Include practice and revision sessions"
        ],
        "tools_required": ["none"]
    }

    result = executor_agent(sample_plan)

    print("\n⚙️ EXECUTOR OUTPUT\n")
    for log in result["execution_logs"]:
        print(log)
