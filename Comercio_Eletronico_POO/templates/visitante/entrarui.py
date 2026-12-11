import streamlit as st
from service import Service


class EntrarUI:
    @staticmethod
    def main():
        st.header("Entrar no sistema")
        email = st.text_input("E-mail", key="login_email")
        senha = st.text_input("Senha", type="password", key="login_senha")
        st.caption("Acesso administrativo: e-mail admin e senha admin.")
        if st.button("Entrar", key="btn_entrar"):
            try:
                usuario = Service.autenticar(email, senha)
            except ValueError as erro:
                st.error(str(erro))
                return
            if usuario is None:
                st.error("E-mail ou senha inválidos.")
            else:
                st.session_state.usuario = usuario
                st.rerun()
