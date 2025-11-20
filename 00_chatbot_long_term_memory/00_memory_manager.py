import json
import os
from typing import List, Dict

MEMORY_FILE = "memory.json"


class MemoryManager:
    def __init__(self, memory_file: str = MEMORY_FILE):
        self.memory_file = memory_file
        self.memory = {
            "long_summary": "",
            "user_profile": {},
            "history": []
        }
        self._load()

    # -------------------------------
    # Basic file handling
    # -------------------------------
    def _load(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                try:
                    self.memory = json.load(f)
                except json.JSONDecodeError:
                    pass

    def _save(self):
        with open(self.memory_file, "w") as f:
            json.dump(self.memory, f, indent=2)

    # -------------------------------
    # Short-term memory buffer
    # -------------------------------
    def add_message(self, role: str, content: str):
        self.memory["history"].append({"role": role, "content": content})
        self._save()

    def get_recent_history(self, limit: int = 10):
        return self.memory["history"][-limit:]

    def get_full_history(self):
        return self.memory["history"]

    # -------------------------------
    # Long-term summary memory
    # -------------------------------
    def get_summary(self):
        return self.memory.get("long_summary", "")

    def update_summary(self, new_summary: str):
        self.memory["long_summary"] = new_summary
        self._save()

    # -------------------------------
    # User profile memory (optional)
    # -------------------------------
    def get_user_profile(self):
        return self.memory.get("user_profile", {})

    def update_user_profile(self, data: Dict):
        self.memory["user_profile"].update(data)
        self._save()
