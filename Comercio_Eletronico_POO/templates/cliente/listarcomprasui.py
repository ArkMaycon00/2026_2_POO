import streamlit as st
from service import Service
from templates.componentes import Componentes


class ListarComprasUI:
    @staticmethod
    def main():
        st.header("Minhas compras")
        compras = Service.compras_cliente(st.session_state.usuario["id"])
        if not compras:
            st.info("Você ainda não realizou compras.")
            return

        for compra in compras:
            titulo = (f"Pedido {compra.get_id()} — {compra.get_data():%d/%m/%Y %H:%M} "
                      f"— R$ {compra.get_total():.2f} — {compra.get_situacao().value}")
            with st.expander(titulo):
                st.write(f"**Situação:** {compra.get_situacao().value}")
                st.write(f"**Entregador:** {Componentes.nome_do_entregador(compra.get_id_entregador())}")
                st.write("**Itens comprados:**")
                Componentes.itens_do_pedido(compra.get_id())
