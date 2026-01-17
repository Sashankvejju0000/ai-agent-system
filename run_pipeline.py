from retry_controller import autonomous_loop
from memory import ShortTermMemory
from vector_memory import VectorMemory

if __name__ == "__main__":
    goal = "Prepare a 7-day Python study plan"

    short_memory = ShortTermMemory()
    long_memory = VectorMemory()

    result = autonomous_loop(goal, short_memory)

    long_memory.add(f"FINAL RESULT for goal '{goal}': {result}")

    print("\n🏁 FINAL RESULT\n")
    print(result)
