import pandas as pd
import streamlit as st
from service import Service
from templates.componentes import Componentes


class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Cadastro de Categorias")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterCategoriaUI.listar()
        with tab2: ManterCategoriaUI.inserir()
        with tab3: ManterCategoriaUI.atualizar()
        with tab4: ManterCategoriaUI.excluir()

    @staticmethod
    def listar():
        categorias = Service.categoria_listar()
        if not categorias:
            st.info("Nenhuma categoria cadastrada.")
            return
        st.dataframe(pd.DataFrame([c.to_json() for c in categorias]), hide_index=True)

    @staticmethod
    def inserir():
        with st.form("inserir_categoria"):
            descricao = st.text_input("Descrição")
            if st.form_submit_button("Cadastrar"):
                Componentes.executar(lambda: Service.categoria_inserir(descricao), "Categoria cadastrada.")

    @staticmethod
    def atualizar():
        categoria = ManterCategoriaUI.__escolher("Escolha a categoria para atualizar", "atualizar")
        if categoria is None:
            return
        with st.form(f"atualizar_categoria_{categoria.get_id()}"):
            descricao = st.text_input("Descrição", categoria.get_descricao())
            if st.form_submit_button("Atualizar"):
                Componentes.executar(lambda: Service.categoria_atualizar(categoria.get_id(), descricao),
                                     "Categoria atualizada.")

    @staticmethod
    def excluir():
        categoria = ManterCategoriaUI.__escolher("Escolha a categoria para excluir", "excluir")
        if categoria is None:
            return
        if st.button("Excluir", key="btn_excluir_categoria"):
            Componentes.executar(lambda: Service.categoria_excluir(categoria.get_id()), "Categoria excluída.")

    @staticmethod
    def __escolher(rotulo, chave):
        categorias = Service.categoria_listar()
        if not categorias:
            st.info("Nenhuma categoria cadastrada.")
            return None
        opcoes = {str(c): c for c in categorias}
        return opcoes[st.selectbox(rotulo, list(opcoes), key=f"sel_{chave}_categoria")]
