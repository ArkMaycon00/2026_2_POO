from pathlib import Path
import streamlit as st

def mostrar_imagem(caminho, largura=180):
    if caminho:
        arquivo = Path(__file__).resolve().parent.parent / caminho
        if arquivo.exists(): st.image(str(arquivo), width=largura)
