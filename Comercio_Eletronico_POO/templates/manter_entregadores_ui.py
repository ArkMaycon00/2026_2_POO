import streamlit as st
from service import Service

def mostrar():
    st.header("Cadastro de entregadores")
    entregadores=Service.entregadores_listar()
    if entregadores: st.dataframe([{"ID":e.get_id(),"Nome":e.get_nome(),"E-mail":e.get_email(),"Telefone":e.get_telefone()} for e in entregadores],hide_index=True)
    else: st.info("Nenhum entregador cadastrado.")
    if entregadores:
        e=st.selectbox("Entregador",entregadores,format_func=lambda x:f"{x.get_id()} - {x.get_nome()}")
        with st.form("editar_entregador"):
            nome=st.text_input("Nome",e.get_nome()); email=st.text_input("E-mail",e.get_email()); telefone=st.text_input("Telefone",e.get_telefone()); senha=st.text_input("Nova senha (opcional)",type="password")
            a,b=st.columns(2); atualizar=a.form_submit_button("Atualizar"); excluir=b.form_submit_button("Excluir")
            if atualizar:
                try: Service.entregador_atualizar(e.get_id(),nome,email,telefone,senha); st.success("Cadastro atualizado."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
            if excluir:
                try: Service.entregador_excluir(e.get_id()); st.success("Entregador excluído."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
    st.caption("O entregador também pode criar sua própria conta na tela inicial.")
