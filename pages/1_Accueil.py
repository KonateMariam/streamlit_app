
if page == "Accueil":
    st.markdown('<div class="title">🎙️ Application de Transcription & Traduction</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Basée sur Whisper + Traduction automatique</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="card">📥 <b>Import audio</b><br><small>MP3, WAV, M4A</small></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card">🌍 <b>Détection automatique</b><br><small>Reconnaissance de la langue</small></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="card">📝 <b>Transcription + traduction</b><br><small>Résultat instantané</small></div>', unsafe_allow_html=True)

    st.markdown("## 💡 Fonctionnement")
    st.write("""
    1. Importez un fichier audio.  
    2. Whisper détecte la langue et transcrit automatiquement.  
    3. Vous pouvez ensuite traduire dans la langue que vous voulez.  
    """)