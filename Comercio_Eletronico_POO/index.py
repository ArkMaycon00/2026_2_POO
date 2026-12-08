import streamlit as st
from templates.autenticacaoui import AutenticacaoUI
from templates.adminui import AdminUI
from templates.clienteui import ClienteUI

class IndexUI:
    @staticmethod
    def main():
        st.set_page_config(page_title="Comércio Eletrônico",page_icon="🛒",layout="wide")
        if "usuario" not in st.session_state: st.session_state.usuario=None
        usuario=st.session_state.usuario
        if usuario is None: AutenticacaoUI.main(); return
        st.sidebar.title("Comércio Eletrônico"); st.sidebar.write(f"Olá, **{usuario['nome']}**"); st.sidebar.caption(f"Perfil: {usuario['perfil'].capitalize()}")
        if usuario["perfil"]=="admin":
            op=st.sidebar.radio("Menu",["Cadastro de Clientes","Cadastro de Categorias","Cadastro de Produtos","Reajustar Preços","Listar Vendas"])
            if op=="Cadastro de Clientes": AdminUI.clientes()
            elif op=="Cadastro de Categorias": AdminUI.categorias()
            elif op=="Cadastro de Produtos": AdminUI.produtos()
            elif op=="Reajustar Preços": AdminUI.reajustar()
            else: AdminUI.vendas()
        else:
            op=st.sidebar.radio("Menu",["Listar Produtos","Visualizar Carrinho","Minhas Compras"])
            if op=="Listar Produtos": ClienteUI.produtos()
            elif op=="Visualizar Carrinho": ClienteUI.carrinho()
            else: ClienteUI.compras()
        st.sidebar.divider()
        if st.sidebar.button("Sair do sistema"): st.session_state.usuario=None; st.rerun()

if __name__=="__main__": IndexUI.main()
