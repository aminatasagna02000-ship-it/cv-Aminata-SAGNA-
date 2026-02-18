import streamlit as st
# Configuration de la page
st.set_page_config(page_title="CV - Aminata Sagna", layout="wide")
# ----- SIDEBAR -----
with st.sidebar:
    st.title("Aminata Sagna")
    st.write("📍 Dakar, Sénégal")
    st.write("📧 **aminatasagna02000@gmail.com**")
    st.write("📞 +221 78 262 70 62")
    st.info("🎯 Disponible immédiatement pour un stage en Géomatique")
    st.markdown("---")
    st.write("🗣 **Langues :**")
    st.write("- Français : courant")
    st.write("- Anglais : intermédiaire")
    st.write("- Wolof : courant")
    st.markdown("---")
    st.write("📚 **Centres d’intérêt :**")
    st.write("- Danse")
    st.write("- Sport")
    st.write("- Lecture & écriture")
    st.write("- Veille technologique")
# ----- MAIN CONTENT -----
st.markdown("""
    <style>
        .main {
            background: linear-gradient(to right, #1e3c72, #2a5298);
            color: white;
            padding: 20px;
        }
    </style>
""", unsafe_allow_html=True)
# Section Profil
st.title("👩‍💻 Profil Professionnel")
st.write("""
Étudiante en **2ᵉ année de BTS Géomatique**, passionnée par les **Systèmes d’Information
Géographique (SIG)**, la **cartographie numérique** et l’**analyse spatiale**.
Je souhaite effectuer un stage pour développer mes compétences et découvrir
le milieu professionnel en contribuant à des projets concrets.  
Sérieuse, curieuse et motivée, je suis prête à m’impliquer pleinement dans une
structure dynamique valorisant les données spatiales.
""")
st.markdown("---")
# Section Formation
st.header("🎓 Parcours Académique")
st.write("**2024 – 2025 :** BTS Géomatique – Centre d'Entrepreneuriat et Développement Technique (1ère année)")
st.write("**2023 – 2024 :** Licence 1 Mathématiques, Physique, Chimie, Informatique – Université Alioune Diop de Bambey")
st.write("**2022 – 2023 :** Licence 2 Physique Chimie – Université Alioune Diop de Bambey")
st.write("**2021 – 2022 :** Licence 3 Physique Chimie – Université Alioune Diop de Bambey")
st.write("**2020 – 2021 :** Baccalauréat Série S2 – Lycée de Tendouck")
st.markdown("---")
# Section Compétences
st.header("🛠 Compétences Techniques")
st.subheader("🗺 SIG & Cartographie")
st.write("- Maîtrise des **Systèmes d’Information Géographique (SIG)**")
st.write("- **Cartographie numérique** (QGIS, ArcGIS)")
st.write("- **Analyse spatiale** et traitement de données géographiques")
st.write("- **Géoréférencement**, **numérisation** et **mise en page cartographique**")
st.write("- Création et gestion de **couches spatiales** (points, lignes, polygones)")
st.subheader("💻 Outils informatiques")
st.write("- QGIS, ArcGIS, AutoCAD")
st.write("- Excel, Word, PowerPoint")
st.write("- Bonne aisance avec les outils bureautiques et techniques")
st.markdown("---")
# Section Objectif
st.header("🎯 Objectif de Stage")
st.write("""
Mon objectif est de réaliser un stage pratique dans le domaine de la **Géomatique**,
afin d’appliquer mes connaissances en **SIG, cartographie numérique et analyse des données spatiales**.
Je souhaite rejoindre une équipe dynamique où je pourrai apprendre tout en contribuant efficacement
aux projets techniques et de recherche appliquée.
""")
st.markdown("---")
# Section Footer
st.write("📫 **Contact :** aminatasagna02000@gmail.com | 📍 Dakar, Sénégal")
st.write("🔗 Développé avec ❤️ par Aminata Sagna – Étudiante en Géomatique")