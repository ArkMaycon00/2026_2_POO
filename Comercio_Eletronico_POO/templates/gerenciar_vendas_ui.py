import streamlit as st
from service import Service
from templates.ui_helpers import mostrar_imagem

def mostrar():
    st.header("Vendas e distribuição de entregas")
    entregadores=Service.entregadores_listar()
    for venda in Service.vendas_listar():
        cliente=Service.cliente_listar_id(venda.get_id_cliente())
        with st.expander(f"Pedido #{venda.get_id()} — {cliente.get_nome() if cliente else 'Cliente'} — R$ {venda.get_total():.2f}"):
            st.write(f"Data: {venda.get_data():%d/%m/%Y %H:%M} | Situação: **{venda.get_situacao()}**")
            for item in Service.venda_itens(venda.get_id()):
                p=Service.produto_listar_id(item.get_id_produto())
                if p:
                    mostrar_imagem(p.get_imagem(),100); st.write(f"{p.get_descricao()} — {item.get_qtd()} x R$ {item.get_preco():.2f}")
            if venda.get_situacao() != "pedido entregue":
                if entregadores:
                    escolhido=st.selectbox("Entregador responsável",entregadores,format_func=lambda e:e.get_nome(),key=f"entregador_pedido_{venda.get_id()}")
                    if st.button("Distribuir / atualizar responsável",key=f"distribuir_{venda.get_id()}"):
                        try: Service.distribuir_entrega(venda.get_id(),escolhido.get_id()); st.success("Pedido enviado ao entregador."); st.rerun()
                        except (ValueError,TypeError) as e: st.error(str(e))
                else: st.warning("Cadastre um entregador antes de distribuir pedidos.")
