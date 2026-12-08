import streamlit as st
import pandas as pd
from service import Service

class AdminUI:
    @staticmethod
    def clientes():
        st.header("Cadastro de Clientes")
        clientes = Service.cliente_listar()
        st.dataframe(pd.DataFrame([{"id":c.get_id(),"nome":c.get_nome(),"email":c.get_email(),"telefone":c.get_fone()} for c in clientes]), hide_index=True, use_container_width=True)
        with st.form("form_cliente_admin"):
            nome=st.text_input("Nome"); email=st.text_input("E-mail"); fone=st.text_input("Telefone"); senha=st.text_input("Senha",type="password")
            if st.form_submit_button("Cadastrar cliente"):
                try: Service.cliente_inserir(nome,email,fone,senha); st.success("Cliente cadastrado."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
        clientes=Service.cliente_listar()
        if clientes:
            opcoes={f"{c.get_id()} - {c.get_nome()}":c for c in clientes}; selecionado=st.selectbox("Cliente para editar ou excluir",list(opcoes)); c=opcoes[selecionado]
            with st.form("editar_cliente"):
                nome=st.text_input("Nome",c.get_nome()); email=st.text_input("E-mail",c.get_email()); fone=st.text_input("Telefone",c.get_fone()); senha=st.text_input("Nova senha (deixe vazia para manter)",type="password")
                a,b=st.columns(2)
                atualizar=a.form_submit_button("Atualizar cliente")
                excluir=b.form_submit_button("Excluir cliente")
                if atualizar:
                    try: Service.cliente_atualizar(c.get_id(),nome,email,fone,senha); st.success("Cliente atualizado."); st.rerun()
                    except (ValueError,TypeError) as erro: st.error(str(erro))
                if excluir:
                    try: Service.cliente_excluir(c.get_id()); st.success("Cliente excluído."); st.rerun()
                    except (ValueError,TypeError) as erro: st.error(str(erro))

    @staticmethod
    def categorias():
        st.header("Cadastro de Categorias")
        cats=Service.categoria_listar()
        st.dataframe(pd.DataFrame([c.to_json() for c in cats]),hide_index=True,use_container_width=True)
        with st.form("nova_categoria"):
            desc=st.text_input("Descrição")
            if st.form_submit_button("Cadastrar categoria"):
                try: Service.categoria_inserir(desc); st.success("Categoria cadastrada."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
        cats=Service.categoria_listar()
        if cats:
            opcoes={str(c):c for c in cats}; chave=st.selectbox("Categoria para editar/excluir",list(opcoes)); c=opcoes[chave]
            nova=st.text_input("Nova descrição",c.get_descricao(),key="edit_categoria_desc")
            a,b=st.columns(2)
            if a.button("Atualizar categoria"):
                try: Service.categoria_atualizar(c.get_id(),nova); st.success("Categoria atualizada."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
            if b.button("Excluir categoria"):
                try: Service.categoria_excluir(c.get_id()); st.success("Categoria excluída."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))

    @staticmethod
    def produtos():
        st.header("Cadastro de Produtos")
        cats=Service.categoria_listar(); produtos=Service.produto_listar()
        cat_nome={c.get_id():c.get_descricao() for c in cats}
        st.dataframe(pd.DataFrame([{"id":p.get_id(),"descrição":p.get_descricao(),"preço":p.get_preco(),"estoque":p.get_estoque(),"categoria":cat_nome.get(p.get_id_categoria(),"-" )} for p in produtos]),hide_index=True,use_container_width=True)
        if not cats: st.warning("Cadastre uma categoria antes de cadastrar produtos."); return
        cat_op={f"{c.get_id()} - {c.get_descricao()}":c.get_id() for c in cats}
        with st.form("novo_produto"):
            desc=st.text_input("Descrição"); preco=st.number_input("Preço",min_value=0.0,step=1.0,format="%.2f"); estoque=st.number_input("Estoque",min_value=0,step=1); categoria=st.selectbox("Categoria",list(cat_op))
            if st.form_submit_button("Cadastrar produto"):
                try: Service.produto_inserir(desc,preco,int(estoque),cat_op[categoria]); st.success("Produto cadastrado."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
        produtos=Service.produto_listar()
        if produtos:
            op={f"{p.get_id()} - {p.get_descricao()}":p for p in produtos}; chave=st.selectbox("Produto para editar/excluir",list(op)); p=op[chave]
            nova_desc=st.text_input("Nova descrição",p.get_descricao(),key="prod_desc_edit")
            c1,c2,c3=st.columns(3)
            preco=c1.number_input("Novo preço",min_value=0.0,value=float(p.get_preco()),key="prod_preco_edit")
            estoque=c2.number_input("Novo estoque",min_value=0,value=int(p.get_estoque()),step=1,key="prod_estoque_edit")
            cat_atual=p.get_id_categoria() if p.get_id_categoria() in cat_op.values() else next(iter(cat_op.values()))
            categoria=c3.selectbox("Categoria",list(cat_op),index=list(cat_op.values()).index(cat_atual),key="prod_cat_edit")
            a,b=st.columns(2)
            if a.button("Atualizar produto"):
                try: Service.produto_atualizar(p.get_id(),nova_desc,preco,int(estoque),cat_op[categoria]); st.success("Produto atualizado."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))
            if b.button("Excluir produto"):
                try: Service.produto_excluir(p.get_id()); st.success("Produto excluído."); st.rerun()
                except (ValueError,TypeError) as erro: st.error(str(erro))

    @staticmethod
    def reajustar():
        st.header("Reajustar preços")
        percentual=st.number_input("Percentual (%)",value=5.0,step=1.0,format="%.2f")
        st.caption("Percentual positivo aumenta os preços; negativo concede desconto. Zero não é permitido.")
        if st.button("Aplicar reajuste"):
            try: Service.produto_reajustar(percentual); st.success("Preços reajustados."); st.rerun()
            except (ValueError,TypeError) as erro: st.error(str(erro))

    @staticmethod
    def vendas():
        st.header("Vendas realizadas")
        vendas=Service.vendas_listar(); clientes={c.get_id():c.get_nome() for c in Service.cliente_listar()}
        if not vendas: st.info("Ainda não existem vendas.")
        for venda in vendas:
            with st.expander(f"Pedido {venda.get_id()} — {clientes.get(venda.get_id_cliente(),'Cliente removido')} — R$ {venda.get_total():.2f}"):
                st.write(f"Data: {venda.get_data():%d/%m/%Y %H:%M}")
                for item in Service.venda_itens(venda.get_id()):
                    produto=Service.produto_listar_id(item.get_id_produto()); nome=produto.get_descricao() if produto else f"Produto {item.get_id_produto()}"
                    st.write(f"{nome} — {item.get_qtd()} x R$ {item.get_preco():.2f}")
