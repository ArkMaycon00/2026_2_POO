import streamlit as st
from models.situacaopedido import SituacaoPedido
from service import Service
from templates.componentes import Componentes
from templates.entregador.minhasentregasui import MinhasEntregasUI


class ConfirmarEntregaUI:
    @staticmethod
    def main():
        st.header("Confirmar entrega")
        id_entregador = st.session_state.usuario["id"]
        pendentes = [e for e in Service.entregas_do_entregador(id_entregador)
                     if e.get_situacao() == SituacaoPedido.ENVIADO]
        if not pendentes:
            st.info("Você não tem entregas pendentes de confirmação.")
            return

        opcoes = {f"Pedido {e.get_id()} — {Componentes.nome_do_cliente(e.get_id_cliente())}": e
                  for e in pendentes}
        entrega = opcoes[st.selectbox("Pedido entregue ao cliente", list(opcoes))]
        MinhasEntregasUI.detalhes(entrega)
        if st.button("Confirmar entrega", type="primary"):
            Componentes.executar(lambda: Service.entrega_confirmar(id_entregador, entrega.get_id()),
                                 "Entrega confirmada.")
