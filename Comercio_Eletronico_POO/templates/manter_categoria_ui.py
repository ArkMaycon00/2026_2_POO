import streamlit as st
from service import Service

def mostrar():
    st.header("Cadastro de categorias")
    with st.form("nova_categoria"):
        descricao=st.text_input("Descrição")
        if st.form_submit_button("Cadastrar"):
            try: Service.categoria_inserir(descricao); st.success("Categoria cadastrada."); st.rerun()
            except (ValueError,TypeError) as e: st.error(str(e))
    categorias=Service.categoria_listar()
    if categorias:
        st.dataframe([{"ID":c.get_id(),"Descrição":c.get_descricao()} for c in categorias],hide_index=True)
        c=st.selectbox("Editar ou excluir",categorias,format_func=lambda x:f"{x.get_id()} - {x.get_descricao()}")
        descricao=st.text_input("Nova descrição",c.get_descricao(),key="descricao_categoria_edit")
        a,b=st.columns(2)
        if a.button("Atualizar categoria"):
            try: Service.categoria_atualizar(c.get_id(),descricao); st.success("Categoria atualizada."); st.rerun()
            except (ValueError,TypeError) as e: st.error(str(e))
        if b.button("Excluir categoria"):
            try: Service.categoria_excluir(c.get_id()); st.success("Categoria excluída."); st.rerun()
            except (ValueError,TypeError) as e: st.error(str(e))
