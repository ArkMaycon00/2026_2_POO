import streamlit as st
from service import Service


class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir conta")
        tipo = st.radio("Quero me cadastrar como", ["Cliente", "Entregador"], horizontal=True)
        nome = st.text_input("Nome completo", key="cad_nome")
        email = st.text_input("E-mail", key="cad_email")
        fone = st.text_input("Telefone", key="cad_fone")
        senha = st.text_input("Senha", type="password", key="cad_senha")
        confirmar = st.text_input("Confirme a senha", type="password", key="cad_confirma")
        if st.button("Criar conta", key="btn_cadastro"):
            try:
                if senha != confirmar:
                    raise ValueError("As senhas não conferem.")
                Service.abrir_conta(tipo.lower(), nome, email, fone, senha)
                st.success("Conta criada! Agora entre no sistema com seu e-mail e senha.")
            except (ValueError, TypeError) as erro:
                st.error(str(erro))
