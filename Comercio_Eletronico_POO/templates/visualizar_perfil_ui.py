import streamlit as st
from service import Service

def mostrar():
    usuario=st.session_state.usuario
    st.header("Meu perfil")
    if usuario["perfil"]=="cliente":
        pessoa=Service.cliente_listar_id(usuario["id"]); telefone=pessoa.get_fone()
    elif usuario["perfil"]=="entregador":
        pessoa=next((e for e in Service.entregadores_listar() if e.get_id()==usuario["id"]),None); telefone=pessoa.get_telefone()
    else: st.info("O perfil administrativo não pode ser alterado nesta tela."); return
    with st.form("perfil_usuario"):
        nome=st.text_input("Nome",pessoa.get_nome()); email=st.text_input("E-mail",pessoa.get_email()); fone=st.text_input("Telefone",telefone); senha=st.text_input("Nova senha (deixe vazia para manter)",type="password")
        if st.form_submit_button("Salvar perfil"):
            try:
                if usuario["perfil"]=="cliente": Service.perfil_cliente_atualizar(usuario["id"],nome,email,fone,senha)
                else: Service.entregador_atualizar(usuario["id"],nome,email,fone,senha)
                st.session_state.usuario.update({"nome":nome,"email":email}); st.success("Perfil atualizado.")
            except (ValueError,TypeError) as e: st.error(str(e))
