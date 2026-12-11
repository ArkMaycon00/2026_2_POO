import streamlit as st
from service import Service
from templates.componentes import Componentes

FORMATOS_IMAGEM = ["png", "jpg", "jpeg", "gif", "webp"]


class ManterProdutoUI:
    @staticmethod
    def main():
        st.header("Cadastro de Produtos")
        if not Service.categoria_listar():
            st.warning("Cadastre uma categoria antes de cadastrar produtos.")
            return
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProdutoUI.listar()
        with tab2: ManterProdutoUI.inserir()
        with tab3: ManterProdutoUI.atualizar()
        with tab4: ManterProdutoUI.excluir()

    @staticmethod
    def listar():
        produtos = Service.produto_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return
        categorias = {c.get_id(): c.get_descricao() for c in Service.categoria_listar()}
        for produto in produtos:
            col_img, col_desc, col_preco, col_estoque, col_cat = st.columns([1, 3, 1, 1, 2])
            with col_img:
                Componentes.imagem_produto(produto, largura=70)
            col_desc.write(f"**{produto.get_id()} - {produto.get_descricao()}**")
            col_preco.write(f"R$ {produto.get_preco():.2f}")
            col_estoque.write(f"Estoque: {produto.get_estoque()}")
            col_cat.write(categorias.get(produto.get_id_categoria(), "Sem categoria"))

    @staticmethod
    def inserir():
        categorias = {f"{c.get_id()} - {c.get_descricao()}": c.get_id() for c in Service.categoria_listar()}
        with st.form("inserir_produto"):
            descricao = st.text_input("Descrição")
            preco = st.number_input("Preço", min_value=0.0, step=1.0, format="%.2f")
            estoque = st.number_input("Estoque", min_value=0, step=1)
            categoria = st.selectbox("Categoria", list(categorias))
            arquivo = st.file_uploader("Imagem do produto (opcional)", type=FORMATOS_IMAGEM)
            if st.form_submit_button("Cadastrar"):
                Componentes.executar(
                    lambda: Service.produto_inserir(descricao, preco, int(estoque), categorias[categoria],
                                                    ManterProdutoUI.__imagem(arquivo)),
                    "Produto cadastrado.")

    @staticmethod
    def atualizar():
        produto = ManterProdutoUI.__escolher("Escolha o produto para atualizar", "atualizar")
        if produto is None:
            return
        id = produto.get_id()
        categorias = {f"{c.get_id()} - {c.get_descricao()}": c.get_id() for c in Service.categoria_listar()}
        ids = list(categorias.values())
        indice = ids.index(produto.get_id_categoria()) if produto.get_id_categoria() in ids else 0

        st.caption("Imagem atual")
        Componentes.imagem_produto(produto, largura=150)
        with st.form(f"atualizar_produto_{id}"):
            descricao = st.text_input("Descrição", produto.get_descricao())
            preco = st.number_input("Preço", min_value=0.0, value=float(produto.get_preco()), step=1.0, format="%.2f")
            estoque = st.number_input("Estoque", min_value=0, value=int(produto.get_estoque()), step=1)
            categoria = st.selectbox("Categoria", list(categorias), index=indice)
            arquivo = st.file_uploader("Nova imagem (deixe vazio para manter a atual)", type=FORMATOS_IMAGEM)
            if st.form_submit_button("Atualizar"):
                Componentes.executar(
                    lambda: Service.produto_atualizar(id, descricao, preco, int(estoque), categorias[categoria],
                                                      ManterProdutoUI.__imagem(arquivo)),
                    "Produto atualizado.")

    @staticmethod
    def excluir():
        produto = ManterProdutoUI.__escolher("Escolha o produto para excluir", "excluir")
        if produto is None:
            return
        if st.button("Excluir", key="btn_excluir_produto"):
            Componentes.executar(lambda: Service.produto_excluir(produto.get_id()), "Produto excluído.")

    @staticmethod
    def __escolher(rotulo, chave):
        produtos = Service.produto_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return None
        opcoes = {f"{p.get_id()} - {p.get_descricao()}": p for p in produtos}
        return opcoes[st.selectbox(rotulo, list(opcoes), key=f"sel_{chave}_produto")]

    @staticmethod
    def __imagem(arquivo):
        """Converte o arquivo enviado no formato esperado pelo Service: (nome, bytes) ou None."""
        return (arquivo.name, arquivo.getvalue()) if arquivo is not None else None
