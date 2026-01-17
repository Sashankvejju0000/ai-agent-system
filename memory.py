class ShortTermMemory:
    """
    Simple in-memory storage for agent context
    """

    def __init__(self):
        self.memory = []

    def add(self, entry: dict):
        self.memory.append(entry)

    def get_all(self):
        return self.memory

    def clear(self):
        self.memory = []
