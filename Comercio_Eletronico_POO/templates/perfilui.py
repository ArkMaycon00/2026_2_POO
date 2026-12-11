import streamlit as st
from service import Service
from templates.componentes import Componentes


class PerfilUI:
    """Visualizar e alterar os próprios dados (clientes e entregadores)."""

    @staticmethod
    def main():
        st.header("Meu perfil")
        sessao = st.session_state.usuario
        perfil, id = sessao["perfil"], sessao["id"]
        usuario = Service.perfil_obter(perfil, id)

        st.caption(f"Conta de {perfil}")
        with st.form("form_perfil"):
            nome = st.text_input("Nome", usuario.get_nome())
            email = st.text_input("E-mail", usuario.get_email())
            fone = st.text_input("Telefone", usuario.get_fone())
            st.markdown("**Alterar senha** (deixe em branco para manter a atual)")
            senha_atual = st.text_input("Senha atual", type="password")
            nova_senha = st.text_input("Nova senha", type="password")
            confirmar = st.text_input("Confirme a nova senha", type="password")
            if st.form_submit_button("Salvar alterações"):
                PerfilUI.salvar(perfil, id, nome, email, fone, senha_atual, nova_senha, confirmar)

    @staticmethod
    def salvar(perfil, id, nome, email, fone, senha_atual, nova_senha, confirmar):
        def atualizar():
            if nova_senha != confirmar:
                raise ValueError("A confirmação não confere com a nova senha.")
            st.session_state.usuario = Service.perfil_atualizar(perfil, id, nome, email, fone,
                                                                senha_atual, nova_senha)
        Componentes.executar(atualizar, "Dados atualizados.")
