import sys
import os
import time

# Ensure imports work from app folder
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from llm.gemini_client import GeminiClient
from memory.short_term import ShortTermMemory
from memory.long_term import LongTermMemory
from stt.whisper_stt import WhisperSTT
from tts.piper_tts import speak
from tools.tools_router import run_tool


# Initialize backend instances once
brain = GeminiClient()
memory = ShortTermMemory()
long_memory = LongTermMemory()
stt = WhisperSTT()


def clean_text(text: str) -> str:
    """Strip Markdown formatting for clean TTS."""
    return (
        text.replace("**", "")
            .replace("*", "")
            .replace("...", "")
            .replace("•", "")
            .replace("`", "")
    )


def router_callback(user_input):

    # 1. Handle Voice Input
    if user_input == "VOICE_INPUT":
        voice_text = stt.listen()

        if not voice_text or not voice_text.strip():
            return "I couldn't hear anything."
        print(f"\nYou: {voice_text}")

        user_input = voice_text

    # 2. Check for Exit command
    if user_input.lower().strip() in ["exit", "exit.", "stop"]:
        speak("Goodbye!")
        return "NIMO: Goodbye!"

    # 3. Save User Input to Memory
    memory.add_user_message(user_input)
    long_memory.save("user", user_input)

    # 4. Check Tools first, then Gemini
    tool_response = run_tool(user_input)

    if tool_response:
        response = tool_response
    else:
        response = brain.generate_response(memory.get_history())

    # 5. Clean response
    response = clean_text(response)

    # 6. Save AI Response
    memory.add_ai_message(response)
    long_memory.save("assistant", response)

    # 7. Speak response
    speak(response)

    return response


def main():

    print("\n-------------------------")
    print("       NIMO ONLINE")
    print("-------------------------\n")

    while True:

        print("\nListening...")

        response = router_callback("VOICE_INPUT")

        # No speech detected: keep listening
        if response == "I couldn't hear anything.":
            print("No speech detected.NIMO is shutting down.")
            break

        # Exit command
        if response == "NIMO: Goodbye!":
            break

        # Short pause after speech playback
        time.sleep(1.2)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nNIMO stopped.")