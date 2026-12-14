class ShortTermMemory:
    def __init__(self):
        # Stores the conversation history
        self.chat_history = []

    def add_user_message(self, message):
        """Store a user message."""
        self.chat_history.append({
            "role": "user",
            "content": message
        })

    def add_ai_message(self, message):
        """Store an AI response."""
        self.chat_history.append({
            "role": "assistant",
            "content": message
        })

    def get_history(self):
        """Return the entire conversation history."""
        return self.chat_history

    def clear(self):
        """Erase the current conversation."""
        self.chat_history.clear()
    