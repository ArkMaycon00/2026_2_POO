import streamlit as st
from service import Service

class AutenticacaoUI:
    @staticmethod
    def main():
        st.title("Sistema de Comércio Eletrônico")
        entrar, cadastro = st.tabs(["Entrar no sistema", "Abrir conta"])
        with entrar:
            email = st.text_input("E-mail", key="login_email")
            senha = st.text_input("Senha", type="password", key="login_senha")
            st.caption("Acesso administrativo: e-mail admin e senha admin.")
            if st.button("Entrar", key="btn_entrar"):
                try:
                    usuario = Service.autenticar(email, senha)
                    if usuario is None: st.error("E-mail ou senha inválidos.")
                    else: st.session_state.usuario = usuario; st.rerun()
                except ValueError as erro: st.error(str(erro))
        with cadastro:
            nome = st.text_input("Nome completo", key="cad_nome")
            email = st.text_input("E-mail", key="cad_email")
            fone = st.text_input("Telefone", key="cad_fone")
            senha = st.text_input("Senha", type="password", key="cad_senha")
            confirmar = st.text_input("Confirme a senha", type="password", key="cad_confirma")
            if st.button("Criar conta", key="btn_cadastro"):
                try:
                    if senha != confirmar: raise ValueError("As senhas não conferem.")
                    Service.cliente_inserir(nome, email, fone, senha)
                    st.success("Conta criada. Agora entre com seu e-mail e senha.")
                except (ValueError, TypeError) as erro: st.error(str(erro))
