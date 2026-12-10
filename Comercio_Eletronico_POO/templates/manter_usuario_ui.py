import streamlit as st
from service import Service

def mostrar():
    st.header("Cadastro de clientes")
    clientes=Service.cliente_listar()
    if clientes: st.dataframe([{"ID":c.get_id(),"Nome":c.get_nome(),"E-mail":c.get_email(),"Telefone":c.get_fone()} for c in clientes],hide_index=True,use_container_width=True)
    else: st.info("Nenhum cliente cadastrado.")
    st.caption("Os clientes podem abrir suas próprias contas pela tela inicial.")
    if clientes:
        op={f"{c.get_id()} - {c.get_nome()}":c for c in clientes}; c=st.selectbox("Cliente",list(op.values()),format_func=lambda x:f"{x.get_id()} - {x.get_nome()}")
        with st.form("editar_cliente_admin"):
            nome=st.text_input("Nome",c.get_nome()); email=st.text_input("E-mail",c.get_email()); fone=st.text_input("Telefone",c.get_fone()); senha=st.text_input("Nova senha (opcional)",type="password")
            a,b=st.columns(2); atualizar=a.form_submit_button("Salvar alterações"); excluir=b.form_submit_button("Excluir cliente")
            if atualizar:
                try: Service.cliente_atualizar(c.get_id(),nome,email,fone,senha); st.success("Cliente atualizado."); st.rerun()
                except (ValueError,TypeError) as e: st.error(str(e))
            if excluir:
                try: Service.cliente_excluir(c.get_id()); st.success("Cliente excluído."); st.rerun()
                except (ValueError,TypeError) as e: st.error(str(e))
