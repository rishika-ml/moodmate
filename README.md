# 🌙 MoodMate – AI Mood-Based Chatbot

**Your mood. Your conversation. Your AI companion.**

MoodMate is an interactive AI-powered chatbot that adapts its conversational personality based on the user's selected mood. It offers three unique personalities — **Angry, Funny, and Sad** — to make conversations more expressive, engaging, and personalized.

With both text and voice interaction, MoodMate allows users to type messages or speak directly through the microphone and receive intelligent AI-generated responses.

## 🚀 Live Demo

**[Try MoodMate Live](https://rishika-ml-moodmate-app-jxs5sz.streamlit.app/)**

## ✨ Features

- **Three AI Personalities**
  - 😤 Angry Mode – Sassy, dramatic, and sarcastic responses.
  - 😄 Funny Mode – Humorous, witty, and entertaining conversations.
  - 😢 Sad Mode – Gentle, empathetic, and supportive responses.

- **Text-Based Chat:** Interact with the AI through a simple chat interface.

- **Voice Input:** Speak directly through the integrated microphone.

- **Speech-to-Text:** Converts spoken messages into text using Groq Whisper.

- **AI-Powered Responses:** Generates context-aware responses using Groq-hosted LLMs through LangChain.

- **Text-to-Speech:** Reads AI-generated responses aloud using browser speech synthesis.

- **Conversation Memory:** Maintains conversation history within the active session.

- **Responsive Dark UI:** A minimal, modern interface designed for desktop and mobile devices.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and web application |
| LangChain | LLM integration and conversation management |
| Groq API | AI-powered response generation |
| GPT-OSS-120B | Conversational language model |
| Whisper Large V3 Turbo | Speech-to-text transcription |
| Browser Speech Synthesis | Text-to-speech functionality |
| python-dotenv | Environment variable management |

## ⚙️ How It Works

1. The user selects a preferred mood.
2. The user sends a message through text or voice input.
3. Voice messages are transcribed into text using Whisper.
4. The selected mood determines the AI's conversational personality.
5. LangChain sends the conversation to the Groq-hosted language model.
6. The AI generates a response based on the conversation context.
7. The response is displayed in the chat and can be spoken aloud.

## 📂 Project Structure

```text
MoodMate/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── .env                   # API key configuration (not uploaded)
├── .gitignore             # Files excluded from Git
└── README.md              # Project documentation
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/MoodMate.git
```

### 2. Navigate to the project directory

```bash
cd MoodMate
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key required to access Groq services |

**Security Note:** Never upload your `.env` file or expose your API key in a public GitHub repository. For deployment, configure the key through Streamlit Secrets.

## 🌐 Deployment

MoodMate is deployed using **Streamlit Community Cloud**.

🔗 **Live Application:** [https://rishika-ml-moodmate-app-jxs5sz.streamlit.app/](https://rishika-ml-moodmate-app-jxs5sz.streamlit.app/)

## 🔮 Future Improvements

- More customizable AI personalities.
- Additional natural-sounding voice options.
- Improved real-time voice interaction.
- Conversation export and chat history management.
- Multilingual voice and text support.
- Personalized conversational experiences.

## 👩‍💻 Author

**Rishika Mandal**

- GitHub: [@rishika-ml](https://github.com/rishika-ml)
- LinkedIn: [Rishika Mandal](https://www.linkedin.com/in/rishika-mandal-4b5ba536/)

---

⭐ If you like MoodMate, feel free to explore the project and try the live application!

**Made with ❤️ by Rishika**
