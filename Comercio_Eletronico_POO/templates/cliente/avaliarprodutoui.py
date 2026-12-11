import streamlit as st
from service import Service
from templates.componentes import Componentes


class AvaliarProdutoUI:
    """Nova funcionalidade: o cliente avalia (nota e comentário) os produtos que já recebeu."""

    @staticmethod
    def main():
        st.header("Avaliar produtos")
        id_cliente = st.session_state.usuario["id"]
        tab1, tab2 = st.tabs(["Avaliar", "Minhas avaliações"])
        with tab1: AvaliarProdutoUI.avaliar(id_cliente)
        with tab2: AvaliarProdutoUI.minhas_avaliacoes(id_cliente)

    @staticmethod
    def avaliar(id_cliente):
        produtos = Service.produtos_avaliaveis(id_cliente)
        if not produtos:
            st.info("Você poderá avaliar um produto depois que o pedido dele for entregue.")
            return

        opcoes = {p.get_descricao(): p for p in produtos}
        produto = opcoes[st.selectbox("Produto", list(opcoes))]
        anterior = Service.avaliacao_do_cliente(id_cliente, produto.get_id())

        Componentes.imagem_produto(produto, largura=150)
        if anterior:
            st.caption("Você já avaliou este produto. Ao salvar, a avaliação anterior será substituída.")
        with st.form(f"avaliar_produto_{produto.get_id()}"):
            nota = st.slider("Nota", 1, 5, anterior.get_nota() if anterior else 5)
            comentario = st.text_area("Comentário (opcional)", anterior.get_comentario() if anterior else "")
            if st.form_submit_button("Salvar avaliação"):
                Componentes.executar(
                    lambda: Service.avaliacao_salvar(id_cliente, produto.get_id(), nota, comentario),
                    "Avaliação salva.")

    @staticmethod
    def minhas_avaliacoes(id_cliente):
        avaliacoes = Service.avaliacoes_do_cliente(id_cliente)
        if not avaliacoes:
            st.info("Você ainda não avaliou nenhum produto.")
            return
        for avaliacao in avaliacoes:
            produto = Service.produto_listar_id(avaliacao.get_id_produto())
            nome = produto.get_descricao() if produto else f"Produto {avaliacao.get_id_produto()}"
            col_img, col_texto = st.columns([1, 5])
            with col_img:
                Componentes.imagem_produto(produto, largura=70)
            col_texto.write(f"**{nome}** — {'⭐' * avaliacao.get_nota()}")
            if avaliacao.get_comentario():
                col_texto.write(avaliacao.get_comentario())
            col_texto.caption(f"{avaliacao.get_data():%d/%m/%Y %H:%M}")
