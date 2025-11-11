import streamlit as st
import numpy as np
import joblib

# Charger le modèle
model = joblib.load('model_cancer_sein.tkl')

# Configuration
st.set_page_config(page_title="Prédiction du cancer du sein", page_icon="🧠", layout="wide")

# Arrière-plan doux avec CSS
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: linear-gradient(to right, #ffe4e6, #fbcfe8);
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# En-tête avec image
col1, col2 = st.columns([1, 3])
with col1:
    st.image("C:/Users/samba/Downloads/CANCER DU SEIN/Logo Msas paysage(14).jpg", width=200)

with col2:
    st.title("🧠 Application de Prédiction du Cancer du Sein")
    st.markdown("""
    <p style="font-size:18px;">
    Entrez les caractéristiques de la tumeur pour prédire si elle est <b>bénigne</b> ou <b>maligne</b>.
    </p>
    """, unsafe_allow_html=True)

# Caractéristiques du modèle
features = {
    'radius_mean': "Rayon moyen",
    'texture_mean': "Texture moyenne",
    'perimeter_mean': "Périmètre moyen",
    'area_mean': "Aire moyenne",
    'smoothness_mean': "Lissage moyen",
    'compactness_mean': "Compacité moyenne",
    'concavity_mean': "Concavité moyenne",
    'concave_points_mean': "Points concaves moyens",
    'symmetry_mean': "Symétrie moyenne",
    'fractal_dimension_mean': "Dimension fractale moyenne",
    'radius_se': "Écart-type du rayon",
    'texture_se': "Écart-type de la texture",
    'perimeter_se': "Écart-type du périmètre",
    'area_se': "Écart-type de l’aire",
    'smoothness_se': "Écart-type du lissage",
    'compactness_se': "Écart-type de la compacité",
    'concavity_se': "Écart-type de la concavité",
    'concave_points_se': "Écart-type des points concaves",
    'symmetry_se': "Écart-type de la symétrie",
    'fractal_dimension_se': "Écart-type de la dimension fractale",
    'radius_worst': "Rayon maximal (pire cas)",
    'texture_worst': "Texture maximale (pire cas)",
    'perimeter_worst': "Périmètre maximal (pire cas)",
    'area_worst': "Aire maximale (pire cas)",
    'smoothness_worst': "Lissage maximal (pire cas)",
    'compactness_worst': "Compacité maximale (pire cas)",
    'concavity_worst': "Concavité maximale (pire cas)",
    'concave_points_worst': "Points concaves maximaux (pire cas)",
    'symmetry_worst': "Symétrie maximale (pire cas)",
    'fractal_dimension_worst': "Dimension fractale maximale (pire cas)"
}

# Formulaire
st.subheader("🧩 Entrez les valeurs :")
user_input = []
for feature, label in features.items():
    value = st.number_input(label, step=0.01, format="%.4f")
    user_input.append(value)

# Prédiction
if st.button("🔍 Prédire"):
    input_array = np.array(user_input).reshape(1, -1)
    prediction = model.predict(input_array)[0]
    st.image("C:/Users/samba/Downloads/CANCER DU SEIN/rose.jpg", width=200)
    if prediction == 1:
        st.error("⚠️ La tumeur est probablement **maligne**.")
    else:
        st.success("✅ La tumeur est probablement **bénigne**.")
