import streamlit as st
from service import Service

def mostrar():
    st.title("Comércio Eletrônico")
    entrar, criar = st.tabs(["Entrar", "Abrir conta"])
    with entrar:
        with st.form("login"):
            email=st.text_input("E-mail")
            senha=st.text_input("Senha",type="password")
            if st.form_submit_button("Entrar"):
                try:
                    usuario=Service.autenticar(email,senha)
                    if usuario is None: st.error("E-mail ou senha inválidos.")
                    else: st.session_state.usuario=usuario; st.rerun()
                except ValueError as erro: st.error(str(erro))
        st.caption("Administrador: usuário admin / senha admin.")
    with criar:
        tipo=st.radio("Tipo de conta",["Cliente","Entregador"],horizontal=True)
        with st.form("cadastro_conta"):
            nome=st.text_input("Nome completo")
            email=st.text_input("E-mail",key="novo_email")
            telefone=st.text_input("Telefone")
            senha=st.text_input("Senha",type="password",key="nova_senha")
            confirmar=st.text_input("Confirmar senha",type="password")
            if st.form_submit_button("Criar conta"):
                try:
                    if senha != confirmar: raise ValueError("As senhas não conferem.")
                    if tipo == "Cliente": Service.cliente_inserir(nome,email,telefone,senha)
                    else: Service.entregador_cadastrar(nome,email,telefone,senha)
                    st.success("Cadastro realizado. Você já pode entrar no sistema.")
                except (ValueError,TypeError) as erro: st.error(str(erro))
