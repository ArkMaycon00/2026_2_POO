import streamlit as st
from service import Service

class ClienteUI:
    @staticmethod
    def produtos():
        st.header("Produtos disponíveis")
        produtos=Service.produto_listar(); cats={c.get_id():c.get_descricao() for c in Service.categoria_listar()}
        if not produtos: st.info("Nenhum produto cadastrado."); return
        for p in produtos:
            a,b,c=st.columns([4,2,2]); a.write(f"**{p.get_descricao()}**"); a.caption(cats.get(p.get_id_categoria(),"Sem categoria")); b.write(f"R$ {p.get_preco():.2f}"); c.write(f"Estoque: {p.get_estoque()}")
            if p.get_estoque()>0:
                with st.form(f"add_prod_{p.get_id()}"):
                    qtd=st.number_input("Quantidade",min_value=1,max_value=p.get_estoque(),value=1,key=f"qtd_{p.get_id()}")
                    if st.form_submit_button("Adicionar ao carrinho"):
                        try: Service.carrinho_inserir(st.session_state.usuario["id"],p.get_id(),qtd); st.success("Produto adicionado ao carrinho."); st.rerun()
                        except (ValueError,TypeError) as erro: st.error(str(erro))
            st.divider()
    @staticmethod
    def carrinho():
        st.header("Meu carrinho"); uid=st.session_state.usuario["id"]; itens=Service.carrinho_listar(uid)
        if not itens: st.info("Seu carrinho está vazio."); return
        total=0
        for item in itens:
            p=Service.produto_listar_id(item.get_id_produto()); nome=p.get_descricao() if p else f"Produto {item.get_id_produto()}"; subtotal=item.get_qtd()*item.get_preco(); total+=subtotal
            a,b,c=st.columns([4,2,2]); a.write(nome); b.write(f"{item.get_qtd()} x R$ {item.get_preco():.2f}"); c.write(f"R$ {subtotal:.2f}")
            if st.button("Remover",key=f"remove_{item.get_id()}"):
                try: Service.carrinho_remover(uid,item.get_id()); st.success("Item removido."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
        st.subheader(f"Total: R$ {total:.2f}")
        if st.button("Confirmar compra",type="primary"):
            try: venda=Service.carrinho_comprar(uid); st.success(f"Compra realizada! Pedido nº {venda.get_id()}."); st.rerun()
            except (ValueError,TypeError) as erro: st.error(str(erro))
    @staticmethod
    def compras():
        st.header("Minhas compras"); vendas=Service.compras_cliente(st.session_state.usuario["id"])
        if not vendas: st.info("Você ainda não realizou compras.")
        for venda in vendas:
            with st.expander(f"Pedido {venda.get_id()} — {venda.get_data():%d/%m/%Y %H:%M} — R$ {venda.get_total():.2f}"):
                for item in Service.venda_itens(venda.get_id()):
                    p=Service.produto_listar_id(item.get_id_produto()); nome=p.get_descricao() if p else f"Produto {item.get_id_produto()}"
                    st.write(f"{nome} | {item.get_qtd()} un. | R$ {item.get_preco():.2f}")
