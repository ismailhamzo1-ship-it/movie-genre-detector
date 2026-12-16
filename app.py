import os
import streamlit as st
from PIL import Image
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()

MODEL_NAME = "gemini-3.1-flash-lite"

st.set_page_config(
    page_title="Movie Genre Detector",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Détecteur lalala de Genre Cinématographique")

st.write(
    "Téléversez une affiche de film pour analyser "
    "son genre cinématographique."
)

uploaded_file = st.file_uploader(
    "Choisissez une affiche de film",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Affiche du film",
        use_container_width=False 
    )

    if st.button("Analyser l'affiche"):

        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            st.error(
                "Clé API introuvable. Vérifiez votre fichier .env."
            )

        else:
            try:
                with st.spinner(
                    "Analyse de l'affiche en cours..."
                ):

                    client = genai.Client(api_key=api_key)

                    image_part = types.Part.from_bytes(
                        data=uploaded_file.getvalue(),
                        mime_type=uploaded_file.type
                    )

                    prompt = """
                    Analyse cette affiche de film.

                    Identifie le ou les genres cinématographiques
                    les plus probables parmi :
                    Comédie, Drame, Action, Romance, Horreur,
                    Thriller, Science-fiction, Aventure,
                    Animation et Documentaire.

                    Réponds en français avec :
                    1. Genre principal.
                    2. Genres secondaires éventuels.
                    3. Une courte justification basée sur
                       les éléments visuels de l'affiche.

                    Précise que cette classification est une
                    estimation visuelle et non une certitude.
                    """

                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=[prompt, image_part]
                    )

                if response.text:
                    st.success("Analyse terminée !")
                    st.subheader("🎬 Résultat de l'analyse")
                    st.write(response.text)
                else:
                    st.warning(
                        "Le modèle n'a pas retourné de texte."
                    )

            except Exception as e:
                st.error(
                    "Une erreur est survenue pendant l'analyse."
                )
                st.caption(str(e))

st.write("TEST: Application is working!")
