import streamlit as st
import os

st.title("📥 Importer un fichier audio")
st.write("Chargez un fichier audio (mp3 ou wav) pour démarrer.")

# Création du dossier pour les fichiers uploadés
UPLOAD_DIR = "data/audio_uploaded"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# File uploader
uploaded_file = st.file_uploader("Uploader un fichier audio", type=["mp3", "wav"])

if uploaded_file:
    # Nom unique pour éviter les collisions
    file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
    
    # Sauvegarde du fichier
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Stockage dans session_state pour récupérer le chemin depuis d'autres pages
    st.session_state["audio_path"] = file_path

    st.success("✔ Fichier audio importé avec succès")
    
    # Affichage du lecteur audio
    st.audio(file_path, format='audio/wav')
