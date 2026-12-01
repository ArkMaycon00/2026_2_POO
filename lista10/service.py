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
    @staticmethod
    def autenticar(email, senha):
        email = email.strip().lower()
        if email == "admin":
            return {"perfil": "admin", "id": 0, "nome": "Administrador", "email": "admin"}
        cliente = next((c for c in ClienteDAO.listar() if c.get_email() == email and c.get_senha() == senha), None)
        if cliente is None: return None
        return {"perfil": "cliente", "id": cliente.get_id(), "nome": cliente.get_nome(), "email": cliente.get_email()}

    @staticmethod
    def cliente_cadastrar(nome, email, fone, senha):
        if email.strip().lower() == "admin": raise ValueError("Este e-mail é reservado ao administrador.")
        if any(c.get_email() == email.strip().lower() for c in ClienteDAO.listar()):
            raise ValueError("Já existe uma conta com este e-mail.")
        ClienteDAO.inserir(Cliente(0, nome, email, fone, senha))

    @staticmethod
    def cliente_listar(): return ClienteDAO.listar()
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha=""):
        atual = ClienteDAO.listar_id(id)
        if atual is None: return False
        ClienteDAO.atualizar(Cliente(id, nome, email, fone, senha or atual.get_senha())); return True
    @staticmethod
    def cliente_excluir(id): return ClienteDAO.excluir(id)

    @staticmethod
    def categoria_listar(): return CategoriaDAO.listar()
    @staticmethod
    def categoria_listar_id(id): return CategoriaDAO.listar_id(id)
    @staticmethod
    def categoria_inserir(descricao): CategoriaDAO.inserir(Categoria(0, descricao))
    @staticmethod
    def categoria_atualizar(id, descricao): return CategoriaDAO.atualizar(Categoria(id, descricao))
    @staticmethod
    def categoria_excluir(id):
        if any(p.get_id_categoria() == id for p in ProdutoDAO.listar()):
            raise ValueError("Não é possível excluir: existem produtos nesta categoria.")
        return CategoriaDAO.excluir(id)

    @staticmethod
    def produto_listar(): return ProdutoDAO.listar()
    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        if CategoriaDAO.listar_id(id_categoria) is None: raise ValueError("Categoria não encontrada.")
        ProdutoDAO.inserir(Produto(0, descricao, preco, estoque, id_categoria))
    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        return ProdutoDAO.atualizar(Produto(id, descricao, preco, estoque, id_categoria))
    @staticmethod
    def produto_excluir(id): return ProdutoDAO.excluir(id)
    @staticmethod
    def produto_reajustar(percentual):
        produtos = ProdutoDAO.listar()
        if any(p.get_preco() * (1 + percentual / 100) < 0 for p in produtos):
            raise ValueError("O reajuste não pode gerar preços negativos.")
        for p in produtos:
            p.set_preco(round(p.get_preco() * (1 + percentual / 100), 2))
            ProdutoDAO.atualizar(p)

    @staticmethod
    def venda_carrinho(cliente_id):
        venda = next((v for v in VendaDAO.listar() if v.get_id_cliente() == cliente_id and v.get_carrinho()), None)
        if venda is None:
            VendaDAO.inserir(Venda(0, carrinho=True, total=0, id_cliente=cliente_id))
            venda = next(v for v in VendaDAO.listar() if v.get_id_cliente() == cliente_id and v.get_carrinho())
        return venda

    @staticmethod
    def carrinho_itens(cliente_id):
        venda = Service.venda_carrinho(cliente_id)
        return venda, [i for i in VendaItemDAO.listar() if i.get_id_venda() == venda.get_id()]

    @staticmethod
    def carrinho_adicionar(cliente_id, produto_id, qtd):
        produto = next((p for p in ProdutoDAO.listar() if p.get_id() == produto_id), None)
        if produto is None: raise ValueError("Produto não encontrado.")
        if qtd <= 0: raise ValueError("Quantidade deve ser maior que zero.")
        venda, itens = Service.carrinho_itens(cliente_id)
        existente = next((i for i in itens if i.get_id_produto() == produto_id), None)
        nova_qtd = qtd + (existente.get_qtd() if existente else 0)
        if nova_qtd > produto.get_estoque(): raise ValueError("Estoque insuficiente.")
        if existente:
            VendaItemDAO.atualizar(VendaItem(existente.get_id(), nova_qtd, produto.get_preco(), venda.get_id(), produto_id))
        else:
            VendaItemDAO.inserir(VendaItem(0, qtd, produto.get_preco(), venda.get_id(), produto_id))
        Service._atualizar_total(venda.get_id())

    @staticmethod
    def _atualizar_total(venda_id):
        venda = VendaDAO.listar_id(venda_id)
        total = sum(i.get_qtd() * i.get_preco() for i in VendaItemDAO.listar() if i.get_id_venda() == venda_id)
        VendaDAO.atualizar(Venda(venda.get_id(), venda.get_data(), venda.get_carrinho(), total, venda.get_id_cliente()))

    @staticmethod
    def comprar_carrinho(cliente_id):
        venda, itens = Service.carrinho_itens(cliente_id)
        if not itens: raise ValueError("O carrinho está vazio.")
        produtos = {p.get_id(): p for p in ProdutoDAO.listar()}
        for item in itens:
            p = produtos.get(item.get_id_produto())
            if p is None or p.get_estoque() < item.get_qtd(): raise ValueError("Estoque insuficiente para concluir a compra.")
        for item in itens:
            p = produtos[item.get_id_produto()]
            p.set_estoque(p.get_estoque() - item.get_qtd())
            ProdutoDAO.atualizar(p)
        VendaDAO.atualizar(Venda(venda.get_id(), venda.get_data(), False, venda.get_total(), venda.get_id_cliente()))

    @staticmethod
    def minhas_compras(cliente_id):
        return [v for v in VendaDAO.listar() if v.get_id_cliente() == cliente_id and not v.get_carrinho()]
    @staticmethod
    def vendas():
        return [v for v in VendaDAO.listar() if not v.get_carrinho()]
    @staticmethod
    def itens_venda(venda_id):
        return [i for i in VendaItemDAO.listar() if i.get_id_venda() == venda_id]
