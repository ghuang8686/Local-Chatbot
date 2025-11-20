# memory.py
import json
import os
from typing import List, Dict

MEMORY_FILE = "chat_memory.json"


class ChatMemory:
    """Simple long-term memory stored in a JSON file."""

    def __init__(self, memory_file: str = MEMORY_FILE):
        self.memory_file = memory_file
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.memory_file):
            with open(self.memory_file, "w") as f:
                json.dump([], f)

    def load(self) -> List[Dict]:
        with open(self.memory_file, "r") as f:
            return json.load(f)

    def save(self, history: List[Dict]):
        with open(self.memory_file, "w") as f:
            json.dump(history, f, indent=2)

    def add(self, role: str, content: str):
        history = self.load()
        history.append({"role": role, "content": content})
        self.save(history)

    def last_n(self, n: int = 10) -> List[Dict]:
        history = self.load()
        return history[-n:]
