import streamlit as st
from service import Service
from templates.ui_helpers import mostrar_imagem

def mostrar():
    st.header("Meu carrinho")
    uid=st.session_state.usuario["id"]; itens=Service.carrinho_listar(uid)
    if not itens: st.info("Seu carrinho está vazio."); return
    total=0
    for item in itens:
        p=Service.produto_listar_id(item.get_id_produto())
        subtotal=item.get_qtd()*item.get_preco(); total+=subtotal
        with st.container(border=True):
            if p: mostrar_imagem(p.get_imagem(),120); st.write(p.get_descricao())
            st.write(f"{item.get_qtd()} x R$ {item.get_preco():.2f} = R$ {subtotal:.2f}")
            if st.button("Remover",key=f"remover_{item.get_id()}"):
                try: Service.carrinho_remover(uid,item.get_id()); st.rerun()
                except (ValueError,TypeError) as e: st.error(str(e))
    st.subheader(f"Total: R$ {total:.2f}")
    if st.button("Finalizar compra",type="primary"):
        try: venda=Service.carrinho_comprar(uid); st.success(f"Pedido #{venda.get_id()} realizado."); st.rerun()
        except (ValueError,TypeError) as e: st.error(str(e))
