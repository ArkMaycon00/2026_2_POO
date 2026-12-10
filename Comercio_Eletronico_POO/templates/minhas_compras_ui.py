import streamlit as st
from service import Service
from templates.ui_helpers import mostrar_imagem

def mostrar():
    st.header("Minhas compras")
    vendas=Service.compras_cliente(st.session_state.usuario["id"])
    if not vendas: st.info("Você ainda não realizou compras."); return
    for venda in vendas:
        with st.expander(f"Pedido #{venda.get_id()} — {venda.get_data():%d/%m/%Y} — R$ {venda.get_total():.2f} — {venda.get_situacao()}"):
            st.write(f"Situação da entrega: **{venda.get_situacao()}**")
            for item in Service.venda_itens(venda.get_id()):
                p=Service.produto_listar_id(item.get_id_produto())
                if p: mostrar_imagem(p.get_imagem(),110); st.write(f"{p.get_descricao()} | {item.get_qtd()} un. | R$ {item.get_preco():.2f}")
