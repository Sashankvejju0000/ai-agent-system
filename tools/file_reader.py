def file_reader(file_path: str) -> str:
    """
    Reads text from a file.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except Exception as e:
        return f"File error: {str(e)}"
