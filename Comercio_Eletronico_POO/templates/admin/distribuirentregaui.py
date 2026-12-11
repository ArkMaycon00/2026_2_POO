import pandas as pd
import streamlit as st
from service import Service
from templates.componentes import Componentes


class DistribuirEntregaUI:
    @staticmethod
    def main():
        st.header("Distribuir entregas")
        pedidos = Service.pedidos_a_distribuir()
        entregadores = Service.usuario_listar("entregador")
        if not pedidos:
            st.info("Não há pedidos aguardando entrega.")
            return
        if not entregadores:
            st.warning("Cadastre ao menos um entregador para distribuir as entregas.")
            return

        st.subheader("Pedidos aguardando entrega")
        st.dataframe(pd.DataFrame([{
            "pedido": p.get_id(),
            "cliente": Componentes.nome_do_cliente(p.get_id_cliente()),
            "total (R$)": p.get_total(),
            "situação": p.get_situacao().value,
            "entregador": Componentes.nome_do_entregador(p.get_id_entregador()),
        } for p in pedidos]), hide_index=True)

        st.subheader("Atribuir a um entregador")
        opcoes_pedido = {f"Pedido {p.get_id()} — {Componentes.nome_do_cliente(p.get_id_cliente())} "
                         f"— {p.get_situacao().value}": p for p in pedidos}
        opcoes_entregador = {f"{e.get_id()} - {e.get_nome()}": e for e in entregadores}
        pedido = opcoes_pedido[st.selectbox("Pedido", list(opcoes_pedido))]
        entregador = opcoes_entregador[st.selectbox("Entregador", list(opcoes_entregador))]

        with st.expander("Itens do pedido", expanded=True):
            Componentes.itens_do_pedido(pedido.get_id())
        if st.button("Distribuir entrega", type="primary"):
            Componentes.executar(lambda: Service.entrega_distribuir(pedido.get_id(), entregador.get_id()),
                                 "Pedido enviado ao entregador.")
