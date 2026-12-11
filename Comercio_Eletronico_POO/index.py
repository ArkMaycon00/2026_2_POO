import streamlit as st

from templates.admin.distribuirentregaui import DistribuirEntregaUI
from templates.admin.listarvendasui import ListarVendasUI
from templates.admin.mantercategoriaui import ManterCategoriaUI
from templates.admin.manterclienteui import ManterClienteUI
from templates.admin.manterentregadorui import ManterEntregadorUI
from templates.admin.manterprodutoui import ManterProdutoUI
from templates.admin.reajustarprecoui import ReajustarPrecoUI
from templates.cliente.avaliarprodutoui import AvaliarProdutoUI
from templates.cliente.listarcomprasui import ListarComprasUI
from templates.cliente.listarprodutoui import ListarProdutoUI
from templates.cliente.visualizarcarrinhoui import VisualizarCarrinhoUI
from templates.entregador.confirmarentregaui import ConfirmarEntregaUI
from templates.entregador.minhasentregasui import MinhasEntregasUI
from templates.perfilui import PerfilUI
from templates.visitante.abrircontaui import AbrirContaUI
from templates.visitante.entrarui import EntrarUI

# Menu de cada perfil: texto do menu -> página (cada página fica em seu próprio arquivo).
MENUS = {
    "visitante": {
        "Entrar no sistema": EntrarUI.main,
        "Abrir conta": AbrirContaUI.main,
    },
    "admin": {
        "Cadastro de Clientes": ManterClienteUI.main,
        "Cadastro de Entregadores": ManterEntregadorUI.main,
        "Cadastro de Categorias": ManterCategoriaUI.main,
        "Cadastro de Produtos": ManterProdutoUI.main,
        "Reajustar Preços": ReajustarPrecoUI.main,
        "Distribuir Entregas": DistribuirEntregaUI.main,
        "Listar Vendas": ListarVendasUI.main,
    },
    "cliente": {
        "Listar Produtos": ListarProdutoUI.main,
        "Visualizar Carrinho": VisualizarCarrinhoUI.main,
        "Minhas Compras": ListarComprasUI.main,
        "Avaliar Produtos": AvaliarProdutoUI.main,
        "Meu Perfil": PerfilUI.main,
    },
    "entregador": {
        "Minhas Entregas": MinhasEntregasUI.main,
        "Confirmar Entrega": ConfirmarEntregaUI.main,
        "Meu Perfil": PerfilUI.main,
    },
}


class IndexUI:
    @staticmethod
    def main():
        st.set_page_config(page_title="Comércio Eletrônico", page_icon="🛒", layout="wide")
        if "usuario" not in st.session_state:
            st.session_state.usuario = None

        usuario = st.session_state.usuario
        perfil = usuario["perfil"] if usuario else "visitante"

        st.sidebar.title("Comércio Eletrônico")
        if usuario:
            st.sidebar.write(f"Olá, **{usuario['nome']}**")
            st.sidebar.caption(f"Perfil: {perfil.capitalize()}")

        menu = MENUS[perfil]
        opcao = st.sidebar.radio("Menu", list(menu), key=f"menu_{perfil}")
        menu[opcao]()  # abre a página escolhida

        if usuario:
            st.sidebar.divider()
            if st.sidebar.button("Sair do sistema"):
                st.session_state.usuario = None
                st.rerun()


if __name__ == "__main__":
    IndexUI.main()
