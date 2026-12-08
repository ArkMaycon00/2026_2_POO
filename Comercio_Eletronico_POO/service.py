from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.venda import Venda
from models.vendadao import VendaDAO
from models.vendaitem import VendaItem
from models.vendaitemdao import VendaItemDAO

class Service:
    # Autenticação e clientes
    @staticmethod
    def autenticar(email, senha):
        email = email.strip().lower()
        if email == "admin":
            if senha != "admin": raise ValueError("Senha administrativa incorreta.")
            return {"id": 0, "nome": "Administrador", "email": "admin", "perfil": "admin"}
        cliente = next((c for c in ClienteDAO.listar() if c.get_email() == email), None)
        if cliente is None or cliente.get_senha() != senha: return None
        return {"id": cliente.get_id(), "nome": cliente.get_nome(), "email": cliente.get_email(), "perfil": "cliente"}

    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        obj = Cliente(0, nome, email, fone, senha)
        if obj.get_email() == "admin": raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if any(c.get_email() == obj.get_email() for c in ClienteDAO.listar()): raise ValueError("Já existe um cliente cadastrado com esse e-mail.")
        return ClienteDAO.inserir(obj)
    @staticmethod
    def cliente_cadastrar(nome, email, fone, senha): return Service.cliente_inserir(nome, email, fone, senha)
    @staticmethod
    def cliente_listar(): return ClienteDAO.listar()
    @staticmethod
    def cliente_listar_id(id): return ClienteDAO.listar_id(id)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        atual = ClienteDAO.listar_id(id)
        if atual is None: raise ValueError("Cliente não encontrado.")
        novo = Cliente(id, nome, email, fone, senha if senha else atual.get_senha())
        if novo.get_email() == "admin": raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if any(c.get_id() != int(id) and c.get_email() == novo.get_email() for c in ClienteDAO.listar()):
            raise ValueError("Já existe outro cliente cadastrado com esse e-mail.")
        return ClienteDAO.atualizar(novo)
    @staticmethod
    def cliente_excluir(id):
        id = int(id)
        if any(v.get_id_cliente() == id for v in VendaDAO.listar()):
            raise ValueError("Não é possível excluir este cliente: ele possui carrinho ou vendas cadastradas.")
        if not ClienteDAO.excluir(id): raise ValueError("Cliente não encontrado.")
        return True

    # Categorias
    @staticmethod
    def categoria_listar(): return CategoriaDAO.listar()
    @staticmethod
    def categoria_listar_id(id): return CategoriaDAO.listar_id(id)
    @staticmethod
    def categoria_inserir(descricao):
        obj = Categoria(0, descricao)
        if any(c.get_descricao().casefold() == obj.get_descricao().casefold() for c in CategoriaDAO.listar()):
            raise ValueError("Já existe uma categoria com essa descrição.")
        return CategoriaDAO.inserir(obj)
    @staticmethod
    def categoria_atualizar(id, descricao):
        if CategoriaDAO.listar_id(id) is None: raise ValueError("Categoria não encontrada.")
        obj = Categoria(id, descricao)
        if any(c.get_id() != int(id) and c.get_descricao().casefold() == obj.get_descricao().casefold() for c in CategoriaDAO.listar()):
            raise ValueError("Já existe outra categoria com essa descrição.")
        return CategoriaDAO.atualizar(obj)
    @staticmethod
    def categoria_excluir(id):
        if any(p.get_id_categoria() == int(id) for p in ProdutoDAO.listar()): raise ValueError("Não é possível excluir: existem produtos cadastrados nesta categoria.")
        if not CategoriaDAO.excluir(id): raise ValueError("Categoria não encontrada.")
        return True

    # Produtos
    @staticmethod
    def produto_listar(): return ProdutoDAO.listar()
    @staticmethod
    def produto_listar_id(id): return ProdutoDAO.listar_id(id)
    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        obj = Produto(0, descricao, preco, estoque, id_categoria)
        if CategoriaDAO.listar_id(id_categoria) is None: raise ValueError("Categoria não encontrada.")
        if any(p.get_descricao().casefold() == obj.get_descricao().casefold() for p in ProdutoDAO.listar()): raise ValueError("Já existe um produto com essa descrição.")
        return ProdutoDAO.inserir(obj)
    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        if ProdutoDAO.listar_id(id) is None: raise ValueError("Produto não encontrado.")
        obj = Produto(id, descricao, preco, estoque, id_categoria)
        if CategoriaDAO.listar_id(id_categoria) is None: raise ValueError("Categoria não encontrada.")
        if any(p.get_id() != int(id) and p.get_descricao().casefold() == obj.get_descricao().casefold() for p in ProdutoDAO.listar()): raise ValueError("Já existe outro produto com essa descrição.")
        return ProdutoDAO.atualizar(obj)
    @staticmethod
    def produto_excluir(id):
        id = int(id)
        if any(i.get_id_produto() == id for i in VendaItemDAO.listar()): raise ValueError("Não é possível excluir: o produto está em um carrinho ou já foi vendido.")
        if not ProdutoDAO.excluir(id): raise ValueError("Produto não encontrado.")
        return True
    @staticmethod
    def produto_reajustar(percentual):
        percentual = float(percentual)
        if percentual == 0: raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual < -100: raise ValueError("O percentual não pode ser menor que -100%.")
        produtos = ProdutoDAO.listar()
        for p in produtos:
            p.set_preco(p.get_preco() * (1 + percentual / 100))
            ProdutoDAO.atualizar(p)

    # Carrinho e vendas
    @staticmethod
    def __venda_aberta(id_cliente):
        venda = next((v for v in VendaDAO.listar() if v.get_id_cliente() == int(id_cliente) and v.get_carrinho()), None)
        if venda is None:
            venda = Venda(0, carrinho=True, id_cliente=id_cliente)
            VendaDAO.inserir(venda)
        return venda
    @staticmethod
    def carrinho_listar(id_cliente):
        venda = next((v for v in VendaDAO.listar() if v.get_id_cliente() == int(id_cliente) and v.get_carrinho()), None)
        if venda is None: return []
        return [i for i in VendaItemDAO.listar() if i.get_id_venda() == venda.get_id()]
    @staticmethod
    def carrinho_inserir(id_cliente, id_produto, qtd):
        if ClienteDAO.listar_id(id_cliente) is None: raise ValueError("Cliente não encontrado.")
        produto = ProdutoDAO.listar_id(id_produto)
        if produto is None: raise ValueError("Produto não encontrado.")
        qtd = int(qtd)
        if qtd <= 0: raise ValueError("A quantidade deve ser maior que zero.")
        itens = Service.carrinho_listar(id_cliente)
        existente = next((i for i in itens if i.get_id_produto() == int(id_produto)), None)
        qtd_total = qtd + (existente.get_qtd() if existente else 0)
        if qtd_total > produto.get_estoque(): raise ValueError(f"Estoque insuficiente. Disponível: {produto.get_estoque()}.")
        venda = Service.__venda_aberta(id_cliente)
        if existente:
            novo_item = VendaItem(existente.get_id(), qtd_total, existente.get_preco(), venda.get_id(), produto.get_id())
            VendaItemDAO.atualizar(novo_item)
        else: VendaItemDAO.inserir(VendaItem(0, qtd, produto.get_preco(), venda.get_id(), produto.get_id()))
        Service.__atualizar_total(venda.get_id())
    @staticmethod
    def __atualizar_total(id_venda):
        venda = VendaDAO.listar_id(id_venda)
        itens = [i for i in VendaItemDAO.listar() if i.get_id_venda() == int(id_venda)]
        if venda:
            venda.set_total(sum(i.get_qtd() * i.get_preco() for i in itens))
            VendaDAO.atualizar(venda)
    @staticmethod
    def carrinho_remover(id_cliente, id_item):
        itens = Service.carrinho_listar(id_cliente)
        item = next((i for i in itens if i.get_id() == int(id_item)), None)
        if item is None: raise ValueError("Item não encontrado no carrinho.")
        VendaItemDAO.excluir(item.get_id())
        Service.__atualizar_total(item.get_id_venda())
        if not [i for i in VendaItemDAO.listar() if i.get_id_venda() == item.get_id_venda()]: VendaDAO.excluir(item.get_id_venda())
        return True
    @staticmethod
    def carrinho_comprar(id_cliente):
        venda = next((v for v in VendaDAO.listar() if v.get_id_cliente() == int(id_cliente) and v.get_carrinho()), None)
        if venda is None: raise ValueError("O carrinho está vazio.")
        itens = [i for i in VendaItemDAO.listar() if i.get_id_venda() == venda.get_id()]
        if not itens: raise ValueError("O carrinho está vazio.")
        # Valida todo o estoque antes de alterar qualquer produto.
        produtos = []
        for item in itens:
            produto = ProdutoDAO.listar_id(item.get_id_produto())
            if produto is None: raise ValueError("Um produto do carrinho não está mais cadastrado.")
            if item.get_qtd() <= 0: raise ValueError("A quantidade do produto deve ser maior que zero.")
            if produto.get_estoque() < item.get_qtd(): raise ValueError(f"Estoque insuficiente para {produto.get_descricao()}. Disponível: {produto.get_estoque()}.")
            produtos.append((produto, item.get_qtd()))
        for produto, qtd in produtos:
            produto.baixar_estoque(qtd)
            ProdutoDAO.atualizar(produto)
        venda.set_carrinho(False)
        VendaDAO.atualizar(venda)
        return venda
    @staticmethod
    def compras_cliente(id_cliente):
        return sorted([v for v in VendaDAO.listar() if v.get_id_cliente() == int(id_cliente) and not v.get_carrinho()], key=lambda v:v.get_data(), reverse=True)
    @staticmethod
    def vendas_listar(): return sorted([v for v in VendaDAO.listar() if not v.get_carrinho()], key=lambda v:v.get_data(), reverse=True)
    @staticmethod
    def venda_itens(id_venda): return [i for i in VendaItemDAO.listar() if i.get_id_venda() == int(id_venda)]
