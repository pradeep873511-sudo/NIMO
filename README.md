# 🤖 NIMO – Your Personal AI Voice Assistant

*NIMO* is an AI-powered personal voice assistant developed using Python and Google's Gemini AI. It is designed to understand natural voice commands, engage in intelligent conversations, remember useful information, and automate everyday desktop tasks.

NIMO combines conversational AI, speech recognition, text-to-speech, memory management, OCR, and desktop automation into a single personal assistant.

> *NIMO – Your Personal AI Assistant, created by Pradeep.*

---

## 🚀 Key Features

### 🧠 AI Intelligence
- Integrated with Google Gemini 2.5 Flash.
- Natural-language conversations.
- Intelligent command understanding.
- AI-powered responses.
- Tool selection and execution through a centralized tool router.

### 🎙️ Voice Interaction
- Speech recognition using Faster-Whisper.
- Whisper Base model for Speech-to-Text (STT).
- Voice responses using Piper TTS.
- Audio recording and playback.
- Voice-based interaction without requiring a graphical interface.

### 💾 Memory Management
- Short-term memory.
- Long-term memory.
- Persistent information storage using JSON.
- Recall of previously shared information.
- Context-aware conversations.

### 🛠️ Desktop Automation
- Open Google Chrome.
- Search and open YouTube content.
- Control system volume.
- Adjust screen brightness.
- Open Notepad and Calculator.
- Open File Explorer.
- Capture screenshots.
- Restart and shut down the computer.
- Bluetooth control module.

### 📁 File Management
- Create files and folders.
- Delete files and folders.
- Rename files and folders.
- Copy files and folders.
- Move files and folders.
- Search for files.
- Find folders.
- Open files and folders.
- File indexing and management.
- File index updates.

### 🌐 Internet Tools
- Web search integration.
- Internet tool routing.
- Web-based information retrieval.

### 📅 Productivity Tools
- Notes management.
- Task management.
- Reminder functionality.
- JSON-based data storage.

### 📧 Communication Tools
- Gmail integration.
- Gmail client module.
- WhatsApp automation module.
- Dedicated communication tool routing.

### 👁️ OCR Capabilities
- Tesseract OCR integration.
- Optical Character Recognition.
- Text extraction from images and screen content.

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core programming language |
| Google Gemini 2.5 Flash | AI intelligence |
| Google Gen AI SDK | Gemini API integration |
| Faster-Whisper | Speech recognition |
| Whisper Base | Speech-to-text model |
| Piper TTS | Voice generation |
| ONNX Runtime | Voice model execution |
| SoundDevice | Audio recording and playback |
| Tesseract OCR | Optical Character Recognition |
| Pywinauto | Windows desktop automation |
| yt-dlp | YouTube-related functionality |
| FFmpeg | Audio processing |
| Deno | JavaScript/TypeScript runtime support |
| JSON | Memory and data storage |

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

bash
git clone YOUR_GITHUB_REPOSITORY_URL


### 2. Navigate to the Project

bash
cd NIMO


### 3. Install Python Dependencies

bash
pip install -r requirements.txt


### 4. Configure Gemini API

Create a .env file in the project root directory.

env
GEMINI_API_KEY=your_google_gemini_api_key


Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 5. Install Required System Dependencies

NIMO also requires supporting components:

- FFmpeg
- Tesseract OCR
- Deno
- Piper voice model files

Ensure these components are installed and configured correctly.

### 6. Run NIMO

bash
python app/main.py


---

## 🔐 Security

- API credentials are stored using environment variables.
- Sensitive authentication files must remain private.
- .env must be excluded from GitHub.
- Gmail credentials and authentication tokens must never be uploaded publicly.
- Use .gitignore to prevent accidental exposure of sensitive files.

---

## 🔮 Future Development

- More natural and expressive AI voices.
- Improved contextual and long-term memory.
- Advanced desktop automation.
- Enhanced Bluetooth and Wi-Fi controls.
- Improved WhatsApp communication assistance.
- Expanded Gmail integration.
- Better OCR and visual understanding.
- More intelligent tool selection and execution.
- Improved error handling and reliability.

---

## 🎯 Project Vision

NIMO aims to become a reliable personal AI assistant capable of understanding natural conversations, remembering important information, and interacting with the computer to simplify everyday activities.

The long-term vision is to build an intelligent desktop companion that combines conversational AI, voice interaction, personal memory, and practical computer automation into one unified system.

---

## 👨‍💻 Developer

*Created by Pradeep*

NIMO is an independent personal AI assistant project built using Python and Google's Gemini AI.

*Built with curiosity, persistence, and a vision for intelligent automation.* ❤️

---

⭐ If you find this project interesting, consider giving it a star!

Thank you for checking out NIMO! 🚀
