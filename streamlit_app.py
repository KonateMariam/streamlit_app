import streamlit as st
import whisper
from deep_translator import GoogleTranslator

# ---------------------------------------------
# CONFIGURATION
# ---------------------------------------------
st.set_page_config(
    page_title="Whisper Transcription",
    page_icon="🎙️",
    layout="wide",
)

# ---------------------------------------------
# CSS (design moderne)
# ---------------------------------------------
st.markdown("""
<style>
    .main {
        background-color: #f5f7fa;
    }
    .card {
        background: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }
    .title {
        font-size: 40px;
        text-align: center;
        font-weight: bold;
        color: #2b547e;
    }
    .subtitle {
        text-align: center;
        font-size: 20px;
        color: #444;
    }
</style>
""", unsafe_allow_html=True)

# Charger Whisper (petit modèle conseillé)
@st.cache_resource
def load_model():
    return whisper.load_model("base")

model = load_model()

# ---------------------------------------------
# SIDEBAR MENU
# ---------------------------------------------
st.sidebar.title("📌 Menu")
page = st.sidebar.radio("Navigation", ["Accueil", "Transcription"])