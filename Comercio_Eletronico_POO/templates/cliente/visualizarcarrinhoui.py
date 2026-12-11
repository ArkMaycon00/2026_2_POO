import streamlit as st
from service import Service
from templates.componentes import Componentes


class VisualizarCarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu carrinho")
        id_cliente = st.session_state.usuario["id"]
        itens = Service.carrinho_listar(id_cliente)
        if not itens:
            st.info("Seu carrinho está vazio.")
            return

        total = 0
        for item in itens:
            produto = Service.produto_listar_id(item.get_id_produto())
            nome = produto.get_descricao() if produto else f"Produto {item.get_id_produto()}"
            subtotal = item.get_qtd() * item.get_preco()
            total += subtotal

            col_img, col_nome, col_qtd, col_sub, col_botao = st.columns([2, 4, 2, 2, 2])
            with col_img:
                Componentes.imagem_produto(produto, largura=90)
            col_nome.write(f"**{nome}**")
            col_qtd.write(f"{item.get_qtd()} x R$ {item.get_preco():.2f}")
            col_sub.write(f"R$ {subtotal:.2f}")
            if col_botao.button("Remover", key=f"remover_{item.get_id()}"):
                Componentes.executar(lambda: Service.carrinho_remover(id_cliente, item.get_id()),
                                     "Item removido.")

        st.subheader(f"Total: R$ {total:.2f}")
        if st.button("Confirmar compra", type="primary"):
            Componentes.executar(lambda: Service.carrinho_comprar(id_cliente), "Compra realizada!")
