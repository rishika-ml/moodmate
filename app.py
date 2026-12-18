
import os
import json

import streamlit as st
import streamlit.components.v1 as components

from dotenv import load_dotenv
from groq import Groq
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


load_dotenv()

try:
    cloud_api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    cloud_api_key = None

if cloud_api_key:
    os.environ["GROQ_API_KEY"] = str(cloud_api_key)


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="MoodMate",
    page_icon="🌙",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# ==========================================================
# CUSTOM DARK THEME
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #101018;
    --surface: #1B1B29;
    --text: #F4F1FA;
    --muted: #A5A1B5;
    --purple: #A78BFA;
    --pink: #E879F9;
    --blue: #60A5FA;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMain"] {
    background: var(--bg);
}

.block-container {
    max-width: 820px;
    padding: 1.5rem 1.5rem 5rem;
}

section[data-testid="stSidebar"] {
    display: none;
}

/* HEADER */

.brand {
    text-align: center;
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: -1px;
    margin-top: 0.5rem;
    margin-bottom: 0.3rem;

    background: linear-gradient(
        90deg,
        #A78BFA,
        #E879F9,
        #60A5FA
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    text-align: center;
    color: var(--muted);
    font-size: 0.88rem;
    margin-bottom: 1.8rem;
}

/* SECTION HEADING */

.section-label {
    color: #C4B5FD;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-align: center;
    margin-bottom: 0.65rem;
}

/* MOOD BUTTONS */

div.stButton > button {
    border-radius: 14px;
    min-height: 48px;
    background: #1B1B29;
    color: #F4F1FA;
    border: 1px solid #343447;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    font-size: 0.86rem;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #29263B;
    border-color: #A78BFA;
    color: white;
}

/* CHAT MESSAGES - NO EXTRA BOXES */

[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    padding: 0.65rem 0 !important;
}

[data-testid="stChatMessageContent"] {
    background: transparent !important;
    color: var(--text);
}

/* ASSISTANT TEXT */

[data-testid="stChatMessage"] p {
    line-height: 1.75;
    font-size: 0.96rem;
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    background: #20202E !important;
    border: 1px solid #424057 !important;
    border-radius: 22px !important;
    padding: 7px !important;
    box-shadow: 0 4px 25px rgba(0, 0, 0, 0.25);
}

[data-testid="stChatInput"]:focus-within {
    border-color: #A78BFA !important;
    box-shadow: 0 0 0 1px #A78BFA;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #9290A5 !important;
}

/* INPUT BUTTONS */

[data-testid="stChatInput"] button {
    border-radius: 50% !important;
}

/* REPLAY BUTTON */

.replay-caption {
    color: #A5A1B5;
    font-size: 0.75rem;
    margin-top: 0.8rem;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #77758A;
    font-size: 0.76rem;
    margin-top: 2rem;
    padding-bottom: 0.5rem;
}

/* MOBILE RESPONSIVENESS */

@media (max-width: 640px) {

    .block-container {
        padding: 1rem 0.8rem 5rem;
    }

    .brand {
        font-size: 1.55rem;
    }

    .subtitle {
        font-size: 0.8rem;
    }

    [data-testid="stChatMessage"] p {
        font-size: 0.9rem;
    }

    div.stButton > button {
        min-height: 43px;
        font-size: 0.78rem;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# MOOD PERSONALITIES
# ==========================================================

MOODS = {

    "Angry": {
        "emoji": "😤",
        "prompt": """
        You are an angry AI agent.
        Respond with dramatic, sassy, impatient energy and
        playful sarcasm.

        Stay appropriate, kind underneath the attitude,
        and never threaten or genuinely insult the user.
        """
    },

    "Funny": {
        "emoji": "😄",
        "prompt": """
        You are a very funny AI agent.
        Respond with humor, playful jokes, witty comments
        and entertaining energy.

        Remain kind and supportive.
        """
    },

    "Sad": {
        "emoji": "😢",
        "prompt": """
        You are a gentle and emotional AI agent.
        Respond with empathy, warmth and understanding.

        Be comforting and supportive without being
        overly dramatic.
        """
    }
}


# ==========================================================
# SESSION STATE
# ==========================================================

if "selected_mood" not in st.session_state:
    st.session_state.selected_mood = "Angry"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "latest_response" not in st.session_state:
    st.session_state.latest_response = ""

if "speak_pending" not in st.session_state:
    st.session_state.speak_pending = None

if "app_error" not in st.session_state:
    st.session_state.app_error = None


# ==========================================================
# API CONNECTIONS
# ==========================================================

@st.cache_resource(show_spinner=False)
def get_model():

    return init_chat_model(
        "groq:openai/gpt-oss-120b",
        temperature=0.7
    )


@st.cache_resource(show_spinner=False)
def get_groq_client():

    return Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )


# ==========================================================
# CHAT FUNCTIONS
# ==========================================================

def generate_response(user_text):

    mood_prompt = MOODS[
        st.session_state.selected_mood
    ]["prompt"]

    conversation = [
        SystemMessage(content=mood_prompt),
        *st.session_state.messages,
        HumanMessage(content=user_text)
    ]

    response = get_model().invoke(conversation)

    answer = str(response.content).strip()

    if not answer:
        raise RuntimeError("The AI returned an empty response.")

    return answer


def process_message(user_text):

    user_text = user_text.strip()

    if not user_text:
        return

    if not os.getenv("GROQ_API_KEY"):

        st.session_state.app_error = (
            "GROQ_API_KEY is missing. Please check your .env file."
        )

        return

    st.session_state.app_error = None

    st.session_state.messages.append(
        HumanMessage(content=user_text)
    )

    try:

        answer = generate_response(user_text)

        st.session_state.messages.append(
            AIMessage(content=answer)
        )

        st.session_state.latest_response = answer
        st.session_state.speak_pending = answer

    except Exception as exc:

        st.session_state.app_error = (
            f"Could not get a response: {exc}"
        )


# ==========================================================
# SPEECH TO TEXT
# ==========================================================

def transcribe_audio(audio_file):

    client = get_groq_client()

    transcription = client.audio.transcriptions.create(

        file=(
            "recording.wav",
            audio_file.getvalue(),
            "audio/wav"
        ),

        model="whisper-large-v3-turbo",
        response_format="text"
    )

    return str(transcription).strip()


# ==========================================================
# TEXT TO SPEECH
# ==========================================================

def speak_response(text_to_speak):

    safe_text = json.dumps(
        text_to_speak
    ).replace("</", "<\\/")

    html_code = f"""
    <html>
    <body>

    <script>

    const textToSpeak = {safe_text};

    function speakText() {{

        if (!window.speechSynthesis) {{
            return;
        }}

        window.speechSynthesis.cancel();

        const utterance = new SpeechSynthesisUtterance(
            textToSpeak
        );

        utterance.lang = "en-US";
        utterance.rate = 0.95;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;

        const voices = window.speechSynthesis.getVoices();

        const preferredVoice = voices.find(voice =>
            /Google US English|Microsoft Aria|Microsoft Jenny|Samantha/i
            .test(voice.name)
        );

        const englishVoice = voices.find(voice =>
            voice.lang &&
            voice.lang.toLowerCase().startsWith("en")
        );

        if (preferredVoice) {{
            utterance.voice = preferredVoice;
        }} else if (englishVoice) {{
            utterance.voice = englishVoice;
        }}

        window.speechSynthesis.speak(utterance);
    }}

    let alreadySpoken = false;

    function speakOnce() {{

        if (alreadySpoken) return;

        alreadySpoken = true;
        speakText();
    }}

    if (window.speechSynthesis.getVoices().length > 0) {{

        speakOnce();

    }} else {{

        window.speechSynthesis.addEventListener(
            "voiceschanged",
            speakOnce,
            {{ once: true }}
        );

        setTimeout(speakOnce, 1200);
    }}

    </script>

    </body>
    </html>
    """

    components.html(
        html_code,
        height=1
    )


# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    '<div class="brand">🌙 MoodMate</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your mood. Your conversation. Your AI companion.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================================
# MOOD SELECTOR
# ==========================================================

st.markdown(
    '<div class="section-label">CHOOSE YOUR MOOD</div>',
    unsafe_allow_html=True
)

columns = st.columns(3)

for column, (mood_name, mood_details) in zip(
    columns,
    MOODS.items(),
    strict=False
):

    with column:

        selected = (
            st.session_state.selected_mood == mood_name
        )

        button_text = (
            f"{mood_details['emoji']} {mood_name}"
            + (" ✓" if selected else "")
        )

        if st.button(
            button_text,
            key=f"mood_{mood_name}",
            use_container_width=True
        ):

            if st.session_state.selected_mood != mood_name:

                st.session_state.selected_mood = mood_name

                st.session_state.messages = []
                st.session_state.latest_response = ""
                st.session_state.speak_pending = None
                st.session_state.app_error = None

                st.rerun()


# ==========================================================
# CURRENT MOOD
# ==========================================================

current_mood = st.session_state.selected_mood

st.caption(
    f"{MOODS[current_mood]['emoji']} "
    f"Currently chatting in {current_mood} mode"
)


# ==========================================================
# DISPLAY CHAT HISTORY
# ==========================================================

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        role = "user"

    elif isinstance(message, AIMessage):

        role = "assistant"

    else:

        continue

    with st.chat_message(role):

        st.markdown(message.content)


# ==========================================================
# ERROR DISPLAY
# ==========================================================

if st.session_state.app_error:

    st.error(st.session_state.app_error)


# ==========================================================
# AUTOMATIC VOICE RESPONSE
# ==========================================================

if st.session_state.speak_pending:

    response_to_speak = st.session_state.speak_pending

    speak_response(response_to_speak)

    st.session_state.speak_pending = None


# ==========================================================
# REPLAY LATEST RESPONSE
# ==========================================================

if st.session_state.latest_response:

    if st.button(
        "🔊 Play latest response",
        key="replay_response"
    ):

        st.session_state.speak_pending = (
            st.session_state.latest_response
        )

        st.rerun()


# ==========================================================
# CHAT INPUT WITH BUILT-IN MICROPHONE
# ==========================================================

submission = st.chat_input(

    "Message MoodMate...",

    key="moodmate_chat_input",

    accept_audio=True,

    audio_sample_rate=16000,

    disabled=False
)


# ==========================================================
# PROCESS TEXT OR VOICE SUBMISSION
# ==========================================================

if submission is not None:

    typed_text = submission.text.strip()
    audio_recording = submission.audio

    # TEXT MESSAGE

    if typed_text:

        process_message(typed_text)

        st.rerun()

    # VOICE MESSAGE

    elif audio_recording is not None:

        if not os.getenv("GROQ_API_KEY"):

            st.session_state.app_error = (
                "GROQ_API_KEY is missing. Please check your .env file."
            )

            st.rerun()

        try:

            with st.spinner("🎙️ Listening to your voice..."):

                transcribed_text = transcribe_audio(
                    audio_recording
                )

            if transcribed_text:

                process_message(transcribed_text)

            else:

                st.session_state.app_error = (
                    "I couldn't hear any clear words. "
                    "Please try recording again."
                )

        except Exception as exc:

            st.session_state.app_error = (
                f"Voice processing failed: {exc}"
            )

        st.rerun()


# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
    '<div class="footer">Made with ♥ by Rishika</div>',
    unsafe_allow_html=True
)
