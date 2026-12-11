import streamlit as st
from models.situacaopedido import SituacaoPedido
from service import Service
from templates.componentes import Componentes


class MinhasEntregasUI:
    @staticmethod
    def main():
        st.header("Minhas entregas")
        entregas = Service.entregas_do_entregador(st.session_state.usuario["id"])
        if not entregas:
            st.info("Nenhum pedido foi atribuído a você ainda.")
            return

        filtro = st.selectbox("Filtrar por situação", ["Todas"] + [s.value for s in SituacaoPedido])
        if filtro != "Todas":
            entregas = [e for e in entregas if e.get_situacao().value == filtro]
        if not entregas:
            st.info("Nenhuma entrega com essa situação.")
            return

        for entrega in entregas:
            with st.expander(f"Pedido {entrega.get_id()} — {Componentes.nome_do_cliente(entrega.get_id_cliente())} "
                             f"— {entrega.get_situacao().value}"):
                MinhasEntregasUI.detalhes(entrega)

    @staticmethod
    def detalhes(entrega):
        """Dados do pedido que o entregador precisa para fazer a entrega."""
        cliente = Service.usuario_listar_id("cliente", entrega.get_id_cliente())
        st.write(f"**Cliente:** {cliente.get_nome() if cliente else 'Cliente removido'}")
        if cliente:
            st.write(f"**Telefone:** {cliente.get_fone()}")
        st.write(f"**Data da compra:** {entrega.get_data():%d/%m/%Y %H:%M}")
        st.write(f"**Situação:** {entrega.get_situacao().value}")
        Componentes.itens_do_pedido(entrega.get_id())
