import streamlit as st
from service import Service
from templates.componentes import Componentes


class ListarProdutoUI:
    @staticmethod
    def main():
        st.header("Produtos disponíveis")
        produtos = Service.produto_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return

        categorias = {c.get_id(): c.get_descricao() for c in Service.categoria_listar()}
        produtos = ListarProdutoUI.__filtrar(produtos, categorias)
        if not produtos:
            st.info("Nenhum produto encontrado com esses filtros.")
            return

        for produto in produtos:
            col_img, col_info, col_compra = st.columns([2, 4, 3])
            with col_img:
                Componentes.imagem_produto(produto, largura=150)
            with col_info:
                st.write(f"**{produto.get_descricao()}**")
                st.caption(categorias.get(produto.get_id_categoria(), "Sem categoria"))
                st.write(f"R$ {produto.get_preco():.2f}  |  Estoque: {produto.get_estoque()}")
                media, quantidade = Service.avaliacao_resumo(produto.get_id())
                st.caption(Componentes.estrelas(media, quantidade))
            with col_compra:
                ListarProdutoUI.__inserir_no_carrinho(produto)
            st.divider()

    @staticmethod
    def __filtrar(produtos, categorias):
        col_busca, col_categoria = st.columns(2)
        busca = col_busca.text_input("Buscar pelo nome").strip().casefold()
        escolhida = col_categoria.selectbox("Categoria", ["Todas"] + list(categorias.values()))
        return [p for p in produtos
                if busca in p.get_descricao().casefold()
                and (escolhida == "Todas" or categorias.get(p.get_id_categoria()) == escolhida)]

    @staticmethod
    def __inserir_no_carrinho(produto):
        if produto.get_estoque() <= 0:
            st.warning("Produto esgotado")
            return
        with st.form(f"carrinho_produto_{produto.get_id()}"):
            qtd = st.number_input("Quantidade", min_value=1, max_value=produto.get_estoque(), value=1)
            if st.form_submit_button("Adicionar ao carrinho"):
                id_cliente = st.session_state.usuario["id"]
                Componentes.executar(lambda: Service.carrinho_inserir(id_cliente, produto.get_id(), qtd),
                                     "Produto adicionado ao carrinho.")
