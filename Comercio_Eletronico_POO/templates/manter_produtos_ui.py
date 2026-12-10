import streamlit as st
from service import Service
from templates.ui_helpers import mostrar_imagem

def mostrar():
    st.header("Cadastro de produtos")
    categorias=Service.categoria_listar()
    if not categorias: st.warning("Cadastre uma categoria antes de cadastrar produtos."); return
    mapa={f"{c.get_id()} - {c.get_descricao()}":c.get_id() for c in categorias}
    with st.form("novo_produto"):
        descricao=st.text_input("Nome do produto"); preco=st.number_input("Preço",min_value=0.0,step=1.0); estoque=st.number_input("Estoque",min_value=0,step=1); categoria=st.selectbox("Categoria",list(mapa)); imagem=st.file_uploader("Imagem do produto",type=["png","jpg","jpeg","webp"])
        if st.form_submit_button("Cadastrar produto"):
            try:
                caminho=Service.imagem_salvar(imagem)
                Service.produto_inserir(descricao,preco,int(estoque),mapa[categoria],caminho)
                st.success("Produto cadastrado."); st.rerun()
            except (ValueError,TypeError) as e: st.error(str(e))
    st.subheader("Produtos cadastrados")
    produtos=Service.produto_listar()
    for p in produtos:
        with st.expander(f"{p.get_descricao()} — R$ {p.get_preco():.2f}"):
            mostrar_imagem(p.get_imagem(),160)
            st.write(f"Estoque: {p.get_estoque()} | Categoria: {p.get_id_categoria()}")
            nova_imagem=st.file_uploader("Substituir imagem",type=["png","jpg","jpeg","webp"],key=f"imagem_{p.get_id()}")
            desc=st.text_input("Descrição",p.get_descricao(),key=f"desc_{p.get_id()}")
            preco=st.number_input("Preço",min_value=0.0,value=float(p.get_preco()),key=f"preco_{p.get_id()}")
            estoque=st.number_input("Estoque",min_value=0,value=int(p.get_estoque()),key=f"estoque_{p.get_id()}")
            categoria=st.selectbox("Categoria",list(mapa),index=list(mapa.values()).index(p.get_id_categoria()),key=f"cat_{p.get_id()}")
            a,b=st.columns(2)
            if a.button("Salvar",key=f"salvar_{p.get_id()}"):
                try:
                    caminho=Service.imagem_salvar(nova_imagem,p.get_id()) if nova_imagem else p.get_imagem()
                    Service.produto_atualizar(p.get_id(),desc,preco,int(estoque),mapa[categoria],caminho); st.success("Produto atualizado."); st.rerun()
                except (ValueError,TypeError) as e: st.error(str(e))
            if b.button("Excluir",key=f"excluir_{p.get_id()}"):
                try: Service.produto_excluir(p.get_id()); st.success("Produto excluído."); st.rerun()
                except (ValueError,TypeError) as e: st.error(str(e))
