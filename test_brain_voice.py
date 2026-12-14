from llm.gemini_client import GeminiClient
from tts.piper_tts import speak
from stt.whisper_stt import WhisperSTT

gemini = GeminiClient()
stt = WhisperSTT()

print("NIMO is ready! Say 'exit' to quit.")

while True:
    user_input = stt.listen()

    print(f"You: {user_input}")

    if user_input.lower() in ["exit", "quit", "bye"]:
        speak("Goodbye Pradeep!")
        break

    chat_history = [
        {"role": "user", "content": user_input}
    ]

    response = gemini.generate_response(chat_history)

    print(f"NIMO: {response}")

    speak(response)