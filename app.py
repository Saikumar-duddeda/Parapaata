import streamlit as st
import json
from datetime import datetime, timezone
from pathlib import Path
from googletrans import Translator
from gtts import gTTS
import tempfile

# File to store proverbs
DATA_FILE = "proverbs_data.json"
translator = Translator()

# Page config
st.set_page_config(page_title="Parapaata – Proverbs Collector", layout="centered")

st.title("📚 Parapaata – Multilingual Proverbs and Wisdom Collector")
st.markdown("Preserve cultural wisdom by contributing and listening to proverbs, folk sayings, and idioms.")

# Input Form
with st.form("proverb_form"):
    contributor = st.text_input("👤 Your Name (optional)")
    language = st.selectbox("🌐 Select Language", [
        "Telugu", "Hindi", "Tamil", "Kannada", "Malayalam",
        "Odia", "Bengali", "Punjabi", "Gujarati", "Marathi", "Urdu", "Other"
    ])
    proverb = st.text_area("📝 Enter the Proverb")
    explanation = st.text_area("💬 Optional: Meaning or Cultural Context")
    translate_now = st.form_submit_button("🔁 Translate to English")
    submitted = st.form_submit_button("✅ Submit Proverb")

# Translate action
if translate_now and proverb.strip():
    try:
        translation = translator.translate(proverb.strip(), dest="en")
        st.info(f"🗣️ Translation: {translation.text}")
    except Exception as e:
        st.error(f"❌ Translation failed: {e}")

# Save proverb
if submitted and proverb.strip():
    entry = {
        "name": contributor.strip() or "Anonymous",
        "language": language,
        "proverb": proverb.strip(),
        "explanation": explanation.strip(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    Path(DATA_FILE).touch(exist_ok=True)
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    st.success("✅ Proverb submitted successfully!")

# Voice Output
if proverb.strip() and st.button("🔊 Listen to this Proverb"):
    try:
        tts = gTTS(text=proverb.strip(), lang='hi')  # You can change 'hi' based on language
        temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(temp_audio.name)
        st.audio(temp_audio.name, format="audio/mp3")
    except Exception as e:
        st.error(f"❌ Could not generate audio: {e}")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ by Team Parapaata – Summer of AI 2025")
