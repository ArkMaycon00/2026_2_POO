import pandas as pd
import streamlit as st
from service import Service
from templates.componentes import Componentes


class ManterUsuarioUI:
    """Tela de cadastro (listar, inserir, atualizar e excluir) para qualquer tipo de usuário.

    ManterClienteUI e ManterEntregadorUI herdam desta classe e só definem
    o `perfil` e o `titulo`.
    """
    perfil = ""
    titulo = ""

    @classmethod
    def main(cls):
        st.header(cls.titulo)
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: cls.listar()
        with tab2: cls.inserir()
        with tab3: cls.atualizar()
        with tab4: cls.excluir()

    @classmethod
    def listar(cls):
        usuarios = Service.usuario_listar(cls.perfil)
        if not usuarios:
            st.info("Nenhum cadastro encontrado.")
            return
        tabela = pd.DataFrame([{"id": u.get_id(), "nome": u.get_nome(),
                                "e-mail": u.get_email(), "telefone": u.get_fone()} for u in usuarios])
        st.dataframe(tabela, hide_index=True)

    @classmethod
    def inserir(cls):
        with st.form(f"inserir_{cls.perfil}"):
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            fone = st.text_input("Telefone")
            senha = st.text_input("Senha", type="password")
            if st.form_submit_button("Cadastrar"):
                Componentes.executar(lambda: Service.usuario_inserir(cls.perfil, nome, email, fone, senha),
                                     "Cadastro realizado.")

    @classmethod
    def atualizar(cls):
        usuario = cls.__escolher("Escolha o cadastro para atualizar", "atualizar")
        if usuario is None:
            return
        id = usuario.get_id()
        with st.form(f"atualizar_{cls.perfil}_{id}"):
            nome = st.text_input("Nome", usuario.get_nome())
            email = st.text_input("E-mail", usuario.get_email())
            fone = st.text_input("Telefone", usuario.get_fone())
            senha = st.text_input("Nova senha (deixe vazia para manter)", type="password")
            if st.form_submit_button("Atualizar"):
                Componentes.executar(lambda: Service.usuario_atualizar(cls.perfil, id, nome, email, fone, senha),
                                     "Cadastro atualizado.")

    @classmethod
    def excluir(cls):
        usuario = cls.__escolher("Escolha o cadastro para excluir", "excluir")
        if usuario is None:
            return
        if st.button("Excluir", key=f"btn_excluir_{cls.perfil}"):
            Componentes.executar(lambda: Service.usuario_excluir(cls.perfil, usuario.get_id()),
                                 "Cadastro excluído.")

    @classmethod
    def __escolher(cls, rotulo, chave):
        usuarios = Service.usuario_listar(cls.perfil)
        if not usuarios:
            st.info("Nenhum cadastro encontrado.")
            return None
        opcoes = {f"{u.get_id()} - {u.get_nome()}": u for u in usuarios}
        escolhido = st.selectbox(rotulo, list(opcoes), key=f"sel_{chave}_{cls.perfil}")
        return opcoes[escolhido]
