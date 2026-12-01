import streamlit as st
import pandas as pd
from service import Service

st.set_page_config(page_title="Comércio eletrônico", page_icon="🛒", layout="wide")

def mostrar_login():
    st.title("Sistema de Comércio Eletrônico")
    entrar, cadastro = st.tabs(["Entrar no sistema", "Abrir conta"])
    with entrar:
        email = st.text_input("E-mail", key="login_email")
        senha = st.text_input("Senha", type="password", key="login_senha")
        if st.button("Entrar", key="btn_login"):
            usuario = Service.autenticar(email, senha)
            if usuario:
                st.session_state.usuario = usuario
                st.rerun()
            else: st.error("E-mail ou senha inválidos.")
        st.caption("Acesso administrativo: e-mail admin (não é necessário informar senha).")
    with cadastro:
        nome = st.text_input("Nome completo", key="cad_nome")
        email_novo = st.text_input("E-mail", key="cad_email")
        fone = st.text_input("Telefone", key="cad_fone")
        senha_nova = st.text_input("Senha", type="password", key="cad_senha")
        confirmar = st.text_input("Confirme a senha", type="password", key="cad_confirma")
        if st.button("Criar conta", key="btn_cadastro"):
            try:
                if senha_nova != confirmar: raise ValueError("As senhas não conferem.")
                if len(senha_nova) < 4: raise ValueError("A senha deve possuir pelo menos 4 caracteres.")
                Service.cliente_cadastrar(nome, email_novo, fone, senha_nova)
                st.success("Conta criada! Agora entre no sistema.")
            except Exception as e: st.error(str(e))

def admin_page():
    st.title("Painel administrativo")
    paginas = ["Cadastro de Clientes", "Cadastro de Categorias", "Cadastro de Produtos",
               "Reajustar Preço", "Listar as Vendas"]
    pagina = st.sidebar.selectbox("Páginas administrativas", paginas)
    if pagina == "Cadastro de Clientes":
        st.header(pagina)
        clientes = Service.cliente_listar()
        st.dataframe([{"id":c.get_id(),"nome":c.get_nome(),"email":c.get_email(),"fone":c.get_fone()} for c in clientes], use_container_width=True)
        with st.expander("Inserir cliente"):
            n=st.text_input("Nome",key="acn"); e=st.text_input("E-mail",key="ace"); f=st.text_input("Telefone",key="acf"); s=st.text_input("Senha",type="password",key="acs")
            if st.button("Cadastrar cliente"):
                try: Service.cliente_cadastrar(n,e,f,s); st.success("Cliente cadastrado."); st.rerun()
                except Exception as x: st.error(str(x))
        if clientes:
            op=st.selectbox("Cliente para excluir",clientes,format_func=lambda c:f'{c.get_id()} - {c.get_nome()}')
            if st.button("Excluir cliente"):
                try: Service.cliente_excluir(op.get_id()); st.success("Cliente excluído."); st.rerun()
                except Exception as x: st.error(str(x))
    elif pagina == "Cadastro de Categorias":
        st.header(pagina)
        cats=Service.categoria_listar()
        st.dataframe([{"id":c.get_id(),"descrição":c.get_descricao()} for c in cats],use_container_width=True)
        with st.form("form_cat"):
            desc=st.text_input("Descrição da categoria")
            if st.form_submit_button("Inserir categoria"):
                try: Service.categoria_inserir(desc); st.success("Categoria inserida."); st.rerun()
                except Exception as x: st.error(str(x))
        if cats:
            op=st.selectbox("Categoria",cats,format_func=str)
            novo=st.text_input("Nova descrição",op.get_descricao())
            c1,c2=st.columns(2)
            if c1.button("Atualizar categoria"):
                try: Service.categoria_atualizar(op.get_id(),novo); st.success("Atualizada."); st.rerun()
                except Exception as x: st.error(str(x))
            if c2.button("Excluir categoria"):
                try: Service.categoria_excluir(op.get_id()); st.success("Excluída."); st.rerun()
                except Exception as x: st.error(str(x))
    elif pagina == "Cadastro de Produtos":
        st.header(pagina)
        cats=Service.categoria_listar(); prods=Service.produto_listar()
        st.dataframe([{"id":p.get_id(),"descrição":p.get_descricao(),"preço":p.get_preco(),"estoque":p.get_estoque(),"categoria":next((c.get_descricao() for c in cats if c.get_id()==p.get_id_categoria()),"")} for p in prods],use_container_width=True)
        if not cats: st.info("Cadastre uma categoria antes de inserir produtos.")
        else:
            with st.form("form_prod"):
                desc=st.text_input("Descrição"); preco=st.number_input("Preço",min_value=0.0,step=1.0); qtd=st.number_input("Estoque",min_value=0,step=1); cat=st.selectbox("Categoria",cats,format_func=lambda c:c.get_descricao())
                if st.form_submit_button("Inserir produto"):
                    try: Service.produto_inserir(desc,preco,int(qtd),cat.get_id()); st.success("Produto inserido."); st.rerun()
                    except Exception as x: st.error(str(x))
        if prods:
            op=st.selectbox("Produto",prods,format_func=str)
            if st.button("Excluir produto"): Service.produto_excluir(op.get_id()); st.success("Produto excluído."); st.rerun()
    elif pagina == "Reajustar Preço":
        st.header(pagina)
        percentual=st.number_input("Percentual de reajuste (%)",value=0.0,step=1.0)
        if st.button("Reajustar todos os produtos"):
            try: Service.produto_reajustar(percentual); st.success("Preços reajustados."); st.rerun()
            except Exception as e: st.error(str(e))
    elif pagina == "Listar as Vendas":
        st.header(pagina)
        vendas=Service.vendas()
        if not vendas: st.info("Nenhuma venda realizada.")
        for v in vendas:
            cliente=next((c for c in Service.cliente_listar() if c.get_id()==v.get_id_cliente()),None)
            st.subheader(f"Venda {v.get_id()} — {cliente.get_nome() if cliente else 'Cliente removido'}")
            st.write(f"Data: {v.get_data():%d/%m/%Y %H:%M} | Total: R$ {v.get_total():.2f}")
            st.dataframe([{"produto":(Service.produto_listar_id(i.get_id_produto()).get_descricao() if Service.produto_listar_id(i.get_id_produto()) else "Produto removido"),"quantidade":i.get_qtd(),"preço unitário":i.get_preco(),"subtotal":i.get_qtd()*i.get_preco()} for i in Service.itens_venda(v.get_id())],use_container_width=True)

def cliente_page():
    usuario=st.session_state.usuario
    st.title(f"Olá, {usuario['nome']}!")
    pagina=st.sidebar.selectbox("Menu do cliente",["Listar produtos","Visualizar carrinho","Listar minhas compras"])
    if pagina=="Listar produtos":
        st.header("Produtos disponíveis")
        produtos=Service.produto_listar()
        if not produtos: st.info("Nenhum produto cadastrado.")
        for p in produtos:
            c1,c2=st.columns([4,1])
            c1.markdown(f"**{p.get_descricao()}**  \nR$ {p.get_preco():.2f} · Estoque: {p.get_estoque()}")
            with c2:
                qtd=st.number_input("Quantidade",min_value=1,max_value=max(1,p.get_estoque()),value=1,key=f"qtd_{p.get_id()}",disabled=p.get_estoque()==0)
                if st.button("Adicionar ao carrinho",key=f"add_{p.get_id()}",disabled=p.get_estoque()==0):
                    try: Service.carrinho_adicionar(usuario["id"],p.get_id(),int(qtd)); st.success("Produto adicionado."); st.rerun()
                    except Exception as e: st.error(str(e))
    elif pagina=="Visualizar carrinho":
        st.header("Meu carrinho")
        venda,itens=Service.carrinho_itens(usuario["id"])
        if not itens: st.info("Seu carrinho está vazio.")
        else:
            linhas=[]
            for i in itens:
                p=next((p for p in Service.produto_listar() if p.get_id()==i.get_id_produto()),None)
                linhas.append({"produto":p.get_descricao() if p else "Produto removido","quantidade":i.get_qtd(),"preço":i.get_preco(),"subtotal":i.get_qtd()*i.get_preco()})
            st.dataframe(linhas,use_container_width=True)
            st.subheader(f"Total: R$ {venda.get_total():.2f}")
            if st.button("Comprar carrinho"):
                try: Service.comprar_carrinho(usuario["id"]); st.success("Compra confirmada!"); st.rerun()
                except Exception as e: st.error(str(e))
    elif pagina=="Listar minhas compras":
        st.header("Minhas compras")
        compras=Service.minhas_compras(usuario["id"])
        if not compras: st.info("Você ainda não realizou compras.")
        for v in compras:
            st.subheader(f"Pedido {v.get_id()} — {v.get_data():%d/%m/%Y %H:%M}")
            st.write(f"Total: R$ {v.get_total():.2f}")
            st.dataframe([{"produto":next((p.get_descricao() for p in Service.produto_listar() if p.get_id()==i.get_id_produto()),"Produto removido"),"quantidade":i.get_qtd(),"preço":i.get_preco(),"subtotal":i.get_qtd()*i.get_preco()} for i in Service.itens_venda(v.get_id())],use_container_width=True)

if "usuario" not in st.session_state:
    mostrar_login()
else:
    st.sidebar.write(f"**{st.session_state.usuario['nome']}**")
    st.sidebar.caption(f"Perfil: {st.session_state.usuario['perfil'].capitalize()}")
    if st.sidebar.button("Sair do sistema"):
        del st.session_state["usuario"]; st.rerun()
    if st.session_state.usuario["perfil"]=="admin": admin_page()
    else: cliente_page()
