import streamlit as st
from models.situacaopedido import SituacaoPedido
from service import Service
from templates.componentes import Componentes


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Vendas realizadas")
        vendas = Service.vendas_listar()
        if not vendas:
            st.info("Ainda não existem vendas.")
            return

        situacoes = ["Todas"] + [s.value for s in SituacaoPedido]
        filtro = st.selectbox("Filtrar por situação", situacoes)
        if filtro != "Todas":
            vendas = [v for v in vendas if v.get_situacao().value == filtro]
        if not vendas:
            st.info("Nenhum pedido com essa situação.")
            return

        for venda in vendas:
            cliente = Componentes.nome_do_cliente(venda.get_id_cliente())
            titulo = f"Pedido {venda.get_id()} — {cliente} — R$ {venda.get_total():.2f} — {venda.get_situacao().value}"
            with st.expander(titulo):
                st.write(f"**Data:** {venda.get_data():%d/%m/%Y %H:%M}")
                st.write(f"**Situação:** {venda.get_situacao().value}")
                st.write(f"**Entregador:** {Componentes.nome_do_entregador(venda.get_id_entregador())}")
                Componentes.itens_do_pedido(venda.get_id())
