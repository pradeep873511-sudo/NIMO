import json
import os

class LongTermMemory:

    def __init__(self):
        self.file_path = "memory.json"

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump([], f)

    def save(self, role, content):
        with open(self.file_path, "r") as f:
            data = json.load(f)

        data.append({
            "role": role,
            "content": content
        })

        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def load(self):
        with open(self.file_path, "r") as f:
            return json.load(f)