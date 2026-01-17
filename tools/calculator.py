def calculator(expression: str) -> str:
    """
    Simple calculator tool.
    Example input: "2 + 3 * 5"
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Calculation error: {str(e)}"
