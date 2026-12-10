import streamlit as st

from templates import (
    login_ui, manter_usuario_ui, manter_categoria_ui, manter_produtos_ui,
    reajustar_preco_ui, gerenciar_vendas_ui, manter_entregadores_ui,
    catalogo_produtos_ui, checkout_ui, minhas_compras_ui,
    minhas_entregas_ui, visualizar_perfil_ui,
)

PAGINAS = {
    "admin": {
        "Clientes": manter_usuario_ui,
        "Categorias": manter_categoria_ui,
        "Produtos": manter_produtos_ui,
        "Reajustar preços": reajustar_preco_ui,
        "Vendas e entregas": gerenciar_vendas_ui,
        "Entregadores": manter_entregadores_ui,
    },
    "cliente": {
        "Listar produtos": catalogo_produtos_ui,
        "Visualizar carrinho": checkout_ui,
        "Minhas compras": minhas_compras_ui,
        "Meu perfil": visualizar_perfil_ui,
    },
    "entregador": {
        "Minhas entregas": minhas_entregas_ui,
        "Meu perfil": visualizar_perfil_ui,
    },
}

def main():
    st.set_page_config(page_title="Comércio Eletrônico", page_icon="🛒", layout="wide")
    if "usuario" not in st.session_state:
        st.session_state.usuario = None

    usuario = st.session_state.usuario
    if usuario is None:
        login_ui.mostrar()
        return

    st.sidebar.title("Comércio Eletrônico")
    st.sidebar.write(f"Olá, **{usuario['nome']}**")
    st.sidebar.caption(f"Perfil: {usuario['perfil'].capitalize()}")

    opcoes = PAGINAS[usuario["perfil"]]
    pagina = st.sidebar.radio("Menu", list(opcoes))
    st.sidebar.divider()
    if st.sidebar.button("Sair do sistema"):
        st.session_state.usuario = None
        st.rerun()

    opcoes[pagina].mostrar()

if __name__ == "__main__":
    main()
