import streamlit as st
import google.generativeai as genai
import PyPDF2
from dotenv import load_dotenv
import os
# 1. configuration de l'API Google
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
#lister tous les modèles
#models=genai.list_models()
#for m in models:
    #print(m)
def extract_text_from_pdf(pdf_file):
    reader= PyPDF2.PdfReader(pdf_file)
    text=""
    for page in reader.pages:
        text += page.extract_text()
    return text
#interface Streamlit pour transformer python en web
st.set_page_config(page_title="Agent IA Google", page_icon="⌚")
st.title("⌚Agent IA Analyseur de Documents")
st.write("Charger un PDF et laisser l'IA l'analyser pour vous.")
uploaded_file=st.file_uploader("Choisir un fichier PDF", type="pdf")

if uploaded_file is not None:
    with st.spinner("Lecture du document..."):
        text_content=extract_text_from_pdf(uploaded_file)
    user_query=st.text_input("Quelle analyse souhaites tu?")
    if st.button("Lancer L'IA"):
        with st.spinner("Google Gemini analyse ton fichier..."):
            model=genai.GenerativeModel("models/gemini-2.5-flash")
            #Envoi du contexte
            response= model.generate_content(f"Voici le texte d'un document: {text_content[:10000]}\n\nQuestion : {user_query}")
            st.success("Analyse terminée:")
            st.write (response.text)
