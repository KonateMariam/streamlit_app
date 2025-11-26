# Page : 3_Transcription.py
import streamlit as st
import whisper
import os

st.title("📝 Transcription & Détection de la langue")

# Vérifie si un fichier audio a été importé
audio_path = st.session_state.get("audio_path", None)

if audio_path is None or not os.path.exists(audio_path):
    st.warning("Veuillez d'abord importer un fichier audio dans la page 'Importer audio'.")
else:
    st.info(f"Transcription du fichier : {os.path.basename(audio_path)}")

    try:
        # Chargement du modèle Whisper
        model = whisper.load_model("small")
        result = model.transcribe(audio_path)

        # Langue détectée
        st.write(f"*Langue détectée :* {result['language']}")

        # Segments
        segments = result["segments"]

        # Construction du texte final
        transcription = "".join([seg["text"] for seg in segments])

        # Affichage de la transcription
        st.text_area("Résultat de la transcription", transcription, height=300)

        # Sauvegarde dans un fichier
        output_file = "transcription.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(transcription)

        st.success(f"Transcription terminée et sauvegardée dans {output_file} !")

    except Exception as e:
        st.error(f"Une erreur est survenue pendant la transcription : {e}")