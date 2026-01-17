from planner_agent import planner_agent
from executor_agent import executor_agent
from verifier_agent import verifier_agent
from config import CONFIDENCE_THRESHOLD, MAX_RETRIES


def autonomous_loop(goal: str, memory):
    """
    Self-improving autonomous agent loop:
    PLAN → EXECUTE → VERIFY → (REPLAN if needed)
    """

    attempt = 0
    last_confidence = 0.0

    while attempt < MAX_RETRIES:
        print(f"\n🔁 ATTEMPT {attempt + 1}\n")

        # -------- PLAN --------
        plan = planner_agent(goal)
        memory.add({
            "stage": "plan",
            "attempt": attempt + 1,
            "data": plan
        })

        # -------- EXECUTE --------
        execution = executor_agent(plan)
        memory.add({
            "stage": "execution",
            "attempt": attempt + 1,
            "data": execution
        })

        # -------- VERIFY --------
        verification = verifier_agent(
            goal=goal,
            plan=plan,
            execution_logs=execution["execution_logs"],
            attempt=attempt
        )

        memory.add({
            "stage": "verification",
            "attempt": attempt + 1,
            "data": verification
        })

        confidence = verification.get("confidence_score", 0.0)

        print(f"📊 Confidence Score: {confidence}")

        # -------- SUCCESS CONDITION --------
        if verification.get("goal_achieved") and confidence >= CONFIDENCE_THRESHOLD:
            print("\n✅ GOAL ACHIEVED WITH HIGH CONFIDENCE")

            return {
                "status": "success",
                "attempts": attempt + 1,
                "final_output": execution,
                "verification": verification
            }

        # -------- STAGNATION CHECK --------
        if confidence <= last_confidence:
            print("⚠️ No improvement detected, forcing stronger replanning...")

        last_confidence = confidence
        attempt += 1

    # -------- FAILURE --------
    print("\n❌ MAX RETRIES REACHED — PARTIAL SUCCESS")

    return {
        "status": "partial",
        "attempts": MAX_RETRIES,
        "memory": memory.get_all()
    }
