import streamlit as st

st.set_page_config(page_title="Membres de l'équipe", layout="wide")

st.title("👥 Membres de l'équipe")
st.write("Découvrez les membres de notre équipe et leurs domaines d'expertise.")

# ---- STYLE DES CARTES ----
card_style = """
<style>
.card {
    background-color: #ffffff;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.15);
    text-align: center;
}
.card h3 {
    margin-bottom: 5px;
    color: #0f3a6e;
}
.card p {
    margin-bottom: 3px;
}
.card-role {
    font-weight: bold;
    color: #0073e6;
}
.card-desc {
    color: #4d4d4d;
    font-size: 15px;
}
</style>
"""

st.markdown(card_style, unsafe_allow_html=True)

# ---- DONNEES DES MEMBRES ----
membres = [
    {
        "nom": "Tioté Fatoumata",
        "role": "Data Scientist",
        "description": "Spécialisée en NLP, traitement automatique du langage, traduction automatique et modèles de reconnaissance vocale."
    },
    {
        "nom": "KONATÉ Mariam",
        "role": "Data Scientist",
        "description": "Experte en machine learning, modélisation prédictive, optimisation de modèles et visualisation des données."
    },
    {
        "nom": "Danho Tania",
        "role": "Data Scientist",
        "description": "Focus sur l’ingénierie des données, la préparation des datasets, l’automatisation et la mise en production."
    }
]

# ---- AFFICHAGE EN COLONNES ----
col1, col2, col3 = st.columns(3)

colonnes = [col1, col2, col3]

for i, membre in enumerate(membres):
    with colonnes[i]:
        st.markdown(
            f"""
            <div class="card">
                <h3>{membre['nom']}</h3>
                <p class="card-role">{membre['role']}</p>
                <p class="card-desc">{membre['description']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
