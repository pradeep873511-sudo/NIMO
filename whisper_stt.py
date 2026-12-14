import os
import speech_recognition as sr
from faster_whisper import WhisperModel

class WhisperSTT:
    def __init__(self):
        print("Loading Speech Recognition Model...")
        self.model = WhisperModel("base.en", device="cpu", compute_type="int8")
        self.recognizer = sr.Recognizer()
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.energy_threshold = 300
        self.recognizer.pause_threshold = 3.0  # Waits for 3s of silence before processing
        self.recognizer.non_speaking_duration = 0.8

    def listen(self) -> str:
        with sr.Microphone() as source:
            print("\n[NIMO IS LISTENING... SPEAK NOW]")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.8)
            
            try:
                audio = self.recognizer.listen(source, timeout=10.0, phrase_time_limit=None)
                print("[PROCESSING AUDIO...]")
                
                wav_path = "temp_voice.wav"
                with open(wav_path, "wb") as f:
                    f.write(audio.get_wav_data())

                segments, _ = self.model.transcribe(wav_path, beam_size=5)
                text = " ".join([segment.text for segment in segments]).strip()

                if os.path.exists(wav_path):
                    os.remove(wav_path)

                if not text:
                    print("Voice not detected.")
                    return ""

                return text

            except sr.WaitTimeoutError:
                print("Voice not detected (5s timeout). Retrying...")
                return ""
            except Exception as e:
                print(f"STT Error: {str(e)}")
                return ""