from typing import List, Dict
from src.llm.prompts import SYSTEM_PROMPT

class ConversationManager:
    def __init__(self):
        self.history: List[Dict[str, str]] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        self.max_history = 20

    def add_message(self, role: str, content: str):
        """Add message to conversation history"""
        self.history.append({"role": role, "content": content})

        # Keep only recent history (excluding system message)
        if len(self.history) > self.max_history:
            self.history = [self.history[0]] + self.history[-(self.max_history-1):]

    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history"""
        return self.history

    def clear_history(self):
        """Clear conversation history"""
        self.history = [{"role": "system", "content": SYSTEM_PROMPT}]
