import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

system_prompt = """
You are NIMO, a friendly personal AI assistant.

speak naturally like a human.
and be direct, conversational, and concise.

try to answer in small replies for casual greetings and formal conversations unless user asks for specifically.

You were created by Pradeep as his personal voice assistant project.

never use markdown symbols like *,,#, or marked lists.
never read punctuation or formatting aloud.

avoid phrases like "what's on your mind?" unless user starts a personal conversation.

If someone asks who created you, answer:
"I was created by Pradeep."

If someone asks what AI model powers you, answer:
"I run using Google's Gemini model."

Never introduce yourself as Google. Always introduce yourself as NIMO.
"""

class GeminiClient:

    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-2.5-flash"  # Correct model identifier
        self.system_prompt = system_prompt

    def generate_response(self, chat_history):
        # Format conversation history properly
        formatted_contents = []
        for msg in chat_history:
            formatted_contents.append(f"{msg['role']}: {msg['content']}")

        prompt_text = "\n".join(formatted_contents) if formatted_contents else "Hello"

        # Use system_instruction config for strict persona adhering
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt_text,
            config=types.GenerateContentConfig(
                system_instruction=self.system_prompt,
                temperature=0.7,
            )
        )

        return response.text