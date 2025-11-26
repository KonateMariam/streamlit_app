# Page : 4_Traduction.py
import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 Traduction")

try:
    with open("transcription.txt", "r", encoding="utf-8") as f:
        text = f.read()
except:
    st.error("Veuillez d'abord faire la transcription.")
    st.stop()

langs = {
    "Anglais": "en",
    "Français": "fr",
    "Espagnol": "es",
    "Allemand": "de",
    "Arabe": "ar",
    "Chinois": "zh-cn"
}

choice = st.selectbox("Choisir une langue cible :", list(langs.keys()))

if st.button("Traduire"):
    translated = GoogleTranslator(source="auto", target=langs[choice]).translate(text)
    st.success(f"Traduction en {choice}")
    st.text_area("Résultat", translated, height=300)
