from app.stt.whisper_stt import WhisperSTT

stt = WhisperSTT()
text = stt.listen()

print("You said:", text)