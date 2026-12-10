import streamlit as st
from service import Service
from templates.ui_helpers import mostrar_imagem

def mostrar():
    st.header("Minhas entregas")
    entregas=Service.entregas_entregador(st.session_state.usuario["id"])
    if not entregas: st.info("Você ainda não possui pedidos atribuídos."); return
    for venda in entregas:
        cliente=Service.cliente_listar_id(venda.get_id_cliente())
        with st.expander(f"Pedido #{venda.get_id()} — {venda.get_situacao()}"):
            st.write(f"Cliente: {cliente.get_nome() if cliente else 'Não encontrado'}")
            st.write(f"Total: R$ {venda.get_total():.2f} | Data: {venda.get_data():%d/%m/%Y %H:%M}")
            for item in Service.venda_itens(venda.get_id()):
                p=Service.produto_listar_id(item.get_id_produto())
                if p: mostrar_imagem(p.get_imagem(),100); st.write(f"{p.get_descricao()} — {item.get_qtd()} unidade(s)")
            if venda.get_situacao()=="pedido enviado":
                if st.button("Confirmar entrega",key=f"confirmar_{venda.get_id()}"):
                    try: Service.confirmar_entrega(venda.get_id(),st.session_state.usuario["id"]); st.success("Entrega confirmada."); st.rerun()
                    except (ValueError,TypeError) as e: st.error(str(e))
