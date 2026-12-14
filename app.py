import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("Add GOOGLE_API_KEY to the .env file before starting the app.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel(model_name="gemini-2.5-flash")

def language_translate(user_txt, source_lang, target_lang):
    prompt = f"""
        Translate the following text from {source_lang} to {target_lang}:

        {user_txt}

        Please don't add extra text, only translate the text.
        """
    response = model.generate_content(prompt)
    return getattr(response, "text", "Translation failed!")

# Living background
def living_background():
    words = ["Hello", "Hola", "Bonjour", "Hallo", "Ciao", "Olá", "Привет", "你好",
             "こんにちは", "안녕하세요", "مرحبا", "नमस्ते", "নমস্কার", "Merhaba", "سلام", "สวัสดี"]
    # position (%), font size (px), duration (s), negative delay (s) so words are on screen at once
    spans = "".join(
        f'<span style="left:{(i * 37) % 92}%;font-size:{18 + (i * 7) % 26}px;'
        f'animation-duration:{22 + (i * 5) % 19}s;animation-delay:-{(i * 11) % 31}s">{word}</span>'
        for i, word in enumerate(words)
    )
    css = """
<style>
.stApp {
    background: linear-gradient(-45deg, #0f0c29, #302b63, #0b486b, #3a1c71);
    background-size: 400% 400%;
    animation: aurora 18s ease infinite;
}
@keyframes aurora {
    0%, 100% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
}
header[data-testid="stHeader"] { background: transparent; }

.floating-words {
    position: fixed;
    inset: 0;
    overflow: hidden;
    pointer-events: none;   /* never blocks clicks */
    z-index: 0;
}
.floating-words span {
    position: absolute;
    top: 100%;
    white-space: nowrap;
    color: rgba(255, 255, 255, 0.18);
    animation: rise linear infinite;
}
@keyframes rise {
    from { transform: translateY(0) rotate(-6deg); }
    to   { transform: translateY(-115vh) rotate(6deg); }
}
[data-testid="stMainBlockContainer"], .block-container { position: relative; z-index: 1; }

/* keep text readable on the dark background, in light or dark theme */
.stApp h1, .stApp h3,
[data-testid="stWidgetLabel"] p,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] p,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] li { color: #ffffff; }
[data-testid="stBaseButton-secondary"] { background: #ffffff !important; border: none !important; }
[data-testid="stMain"] [data-testid="stBaseButton-secondary"] p { color: #1f1b4d !important; }
[data-testid="stAlertContainer"] { background: rgba(15, 12, 41, 0.9) !important; }
[data-testid="stAlertContainer"] p { color: #ffffff !important; }
header[data-testid="stHeader"] button, header[data-testid="stHeader"] button * { color: #ffffff !important; }

@media (prefers-reduced-motion: reduce) {
    .stApp { animation: none; }
    .floating-words { display: none; }
}
</style>
"""
    st.markdown(css + f'<div class="floating-words">{spans}</div>', unsafe_allow_html=True)

# UI
living_background()
st.title("🌐 Language Translation with GenAI")
user_txt = st.text_area("Enter Your Text :")

selected_lang = [
    "English", "Spanish", "French", "German", "Italian", "Portuguese",
    "Russian", "Chinese (Simplified)", "Chinese (Traditional)", "Japanese",
    "Korean", "Arabic", "Hindi", "Bengali", "Urdu", "Turkish",
    "Persian (Farsi)", "Thai", "Vietnamese", "Indonesian"
]
source_lang = st.selectbox("Choose Source Language", selected_lang)
target_lang = st.selectbox("Choose Target Language", selected_lang)

if st.button("Translate"):
    if user_txt.strip():
        translation = language_translate(user_txt, source_lang, target_lang)
        st.subheader("Translated Text :")
        st.write(translation)
    else:
        st.warning("⚠️ Please enter text to translate")
