import streamlit as st
from service import Service
from templates.ui_helpers import mostrar_imagem

def mostrar():
    st.header("Produtos disponíveis")
    categorias={c.get_id():c.get_descricao() for c in Service.categoria_listar()}
    produtos=Service.produto_listar()
    if not produtos: st.info("Ainda não há produtos cadastrados."); return
    for p in produtos:
        with st.container(border=True):
            a,b=st.columns([1,3])
            with a: mostrar_imagem(p.get_imagem(),150)
            with b:
                st.subheader(p.get_descricao()); st.caption(categorias.get(p.get_id_categoria(),"Sem categoria")); st.write(f"R$ {p.get_preco():.2f} | Estoque: {p.get_estoque()}")
                if p.get_estoque()>0:
                    qtd=st.number_input("Quantidade",min_value=1,max_value=p.get_estoque(),value=1,key=f"qtd_prod_{p.get_id()}")
                    if st.button("Adicionar ao carrinho",key=f"add_{p.get_id()}"):
                        try: Service.carrinho_inserir(st.session_state.usuario["id"],p.get_id(),qtd); st.success("Adicionado ao carrinho.")
                        except (ValueError,TypeError) as e: st.error(str(e))
