from datetime import datetime

from models.avaliacao import Avaliacao
from models.avaliacaodao import AvaliacaoDAO
from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.entregador import Entregador
from models.entregadordao import EntregadorDAO
from models.imagemdao import ImagemDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.situacaopedido import SituacaoPedido
from models.venda import Venda
from models.vendadao import VendaDAO
from models.vendaitem import VendaItem
from models.vendaitemdao import VendaItemDAO

# Perfis que têm cadastro próprio: nome do perfil -> (entidade, DAO)
PERFIS = {
    "cliente": (Cliente, ClienteDAO),
    "entregador": (Entregador, EntregadorDAO),
}


class Service:
    """Regras de negócio do sistema. As telas só conversam com esta classe."""

    # ------------------------------------------------------------------
    # Autenticação
    # ------------------------------------------------------------------
    @staticmethod
    def autenticar(email, senha):
        """Devolve os dados do usuário logado, ou None se e-mail/senha não conferem."""
        email = email.strip().lower()
        if email == "admin":
            if senha != "admin":
                raise ValueError("Senha administrativa incorreta.")
            return {"id": 0, "nome": "Administrador", "email": "admin", "perfil": "admin"}
        for perfil, (_, dao) in PERFIS.items():
            usuario = next((u for u in dao.listar() if u.get_email() == email), None)
            if usuario is not None and usuario.get_senha() == senha:
                return Service.__dados_da_sessao(perfil, usuario)
        return None

    @staticmethod
    def __dados_da_sessao(perfil, usuario):
        return {"id": usuario.get_id(), "nome": usuario.get_nome(),
                "email": usuario.get_email(), "perfil": perfil}

    # ------------------------------------------------------------------
    # Clientes e entregadores (mesmas regras, por isso um CRUD só)
    # ------------------------------------------------------------------
    @staticmethod
    def usuario_listar(perfil):
        return PERFIS[perfil][1].listar()

    @staticmethod
    def usuario_listar_id(perfil, id):
        return PERFIS[perfil][1].listar_id(id)

    @staticmethod
    def usuario_inserir(perfil, nome, email, fone, senha):
        entidade, dao = PERFIS[perfil]
        novo = entidade(0, nome, email, fone, senha)
        Service.__garantir_email_livre(novo.get_email())
        return dao.inserir(novo)

    @staticmethod
    def usuario_atualizar(perfil, id, nome, email, fone, senha=""):
        """Atualiza o cadastro. Senha vazia mantém a senha atual."""
        entidade, dao = PERFIS[perfil]
        atual = dao.listar_id(id)
        if atual is None:
            raise ValueError(f"{perfil.capitalize()} não encontrado.")
        novo = entidade(id, nome, email, fone, senha if senha else atual.get_senha())
        Service.__garantir_email_livre(novo.get_email(), ignorar=(perfil, int(id)))
        dao.atualizar(novo)
        return novo

    @staticmethod
    def usuario_excluir(perfil, id):
        id = int(id)
        if perfil == "cliente":
            tem_vendas = any(v.get_id_cliente() == id for v in VendaDAO.listar())
            motivo = "ele possui carrinho ou vendas cadastradas"
        else:
            tem_vendas = any(v.get_id_entregador() == id for v in VendaDAO.listar())
            motivo = "ele possui entregas atribuídas"
        if tem_vendas:
            raise ValueError(f"Não é possível excluir este {perfil}: {motivo}.")
        if not PERFIS[perfil][1].excluir(id):
            raise ValueError(f"{perfil.capitalize()} não encontrado.")
        return True

    @staticmethod
    def abrir_conta(perfil, nome, email, fone, senha):
        """Caso de uso 'Abrir conta': o visitante escolhe ser cliente ou entregador."""
        if perfil not in PERFIS:
            raise ValueError("Escolha se a conta é de cliente ou de entregador.")
        return Service.usuario_inserir(perfil, nome, email, fone, senha)

    @staticmethod
    def __garantir_email_livre(email, ignorar=None):
        """O e-mail é o login: não pode repetir entre clientes, entregadores e o admin."""
        if email == "admin":
            raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        for perfil, (_, dao) in PERFIS.items():
            for usuario in dao.listar():
                if (perfil, usuario.get_id()) == ignorar:
                    continue
                if usuario.get_email() == email:
                    raise ValueError("Já existe um usuário cadastrado com esse e-mail.")

    # ------------------------------------------------------------------
    # Perfil (cliente e entregador veem e alteram os próprios dados)
    # ------------------------------------------------------------------
    @staticmethod
    def perfil_obter(perfil, id):
        usuario = PERFIS[perfil][1].listar_id(id)
        if usuario is None:
            raise ValueError("Usuário não encontrado.")
        return usuario

    @staticmethod
    def perfil_atualizar(perfil, id, nome, email, fone, senha_atual="", nova_senha=""):
        """Atualiza os dados do próprio usuário. Trocar a senha exige a senha atual."""
        atual = Service.perfil_obter(perfil, id)
        senha = ""
        if nova_senha:
            if senha_atual != atual.get_senha():
                raise ValueError("A senha atual está incorreta.")
            senha = nova_senha
        novo = Service.usuario_atualizar(perfil, id, nome, email, fone, senha)
        return Service.__dados_da_sessao(perfil, novo)

    # ------------------------------------------------------------------
    # Categorias
    # ------------------------------------------------------------------
    @staticmethod
    def categoria_listar():
        return CategoriaDAO.listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.listar_id(id)

    @staticmethod
    def categoria_inserir(descricao):
        nova = Categoria(0, descricao)
        if any(c.get_descricao().casefold() == nova.get_descricao().casefold()
               for c in CategoriaDAO.listar()):
            raise ValueError("Já existe uma categoria com essa descrição.")
        return CategoriaDAO.inserir(nova)

    @staticmethod
    def categoria_atualizar(id, descricao):
        if CategoriaDAO.listar_id(id) is None:
            raise ValueError("Categoria não encontrada.")
        nova = Categoria(id, descricao)
        if any(c.get_id() != int(id) and c.get_descricao().casefold() == nova.get_descricao().casefold()
               for c in CategoriaDAO.listar()):
            raise ValueError("Já existe outra categoria com essa descrição.")
        return CategoriaDAO.atualizar(nova)

    @staticmethod
    def categoria_excluir(id):
        if any(p.get_id_categoria() == int(id) for p in ProdutoDAO.listar()):
            raise ValueError("Não é possível excluir: existem produtos cadastrados nesta categoria.")
        if not CategoriaDAO.excluir(id):
            raise ValueError("Categoria não encontrada.")
        return True

    # ------------------------------------------------------------------
    # Produtos (agora com imagem)
    #
    # O parâmetro `imagem` é opcional: None ou uma tupla (nome_do_arquivo, bytes).
    # ------------------------------------------------------------------
    @staticmethod
    def produto_listar():
        return ProdutoDAO.listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.listar_id(id)

    @staticmethod
    def produto_caminho_imagem(produto):
        """Caminho do arquivo da imagem do produto, ou None se ele não tem imagem."""
        return ImagemDAO.caminho(produto.get_imagem()) if produto else None

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria, imagem=None):
        novo = Produto(0, descricao, preco, estoque, id_categoria)
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria não encontrada.")
        if any(p.get_descricao().casefold() == novo.get_descricao().casefold()
               for p in ProdutoDAO.listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        if imagem:
            ImagemDAO.validar(*imagem)  # valida antes de gravar, para não deixar produto pela metade
        ProdutoDAO.inserir(novo)        # só depois do insert o produto tem id
        if imagem:
            novo.set_imagem(ImagemDAO.salvar(f"produto_{novo.get_id()}", *imagem))
            ProdutoDAO.atualizar(novo)
        return novo

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria, imagem=None):
        """Se `imagem` for None, o produto mantém a imagem que já tinha."""
        atual = ProdutoDAO.listar_id(id)
        if atual is None:
            raise ValueError("Produto não encontrado.")
        novo = Produto(id, descricao, preco, estoque, id_categoria, atual.get_imagem())
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria não encontrada.")
        if any(p.get_id() != int(id) and p.get_descricao().casefold() == novo.get_descricao().casefold()
               for p in ProdutoDAO.listar()):
            raise ValueError("Já existe outro produto com essa descrição.")
        if imagem:
            nome_novo = ImagemDAO.salvar(f"produto_{int(id)}", *imagem)
            if atual.get_imagem() and atual.get_imagem() != nome_novo:
                ImagemDAO.excluir(atual.get_imagem())  # extensão mudou: apaga o arquivo antigo
            novo.set_imagem(nome_novo)
        return ProdutoDAO.atualizar(novo)

    @staticmethod
    def produto_excluir(id):
        id = int(id)
        if any(i.get_id_produto() == id for i in VendaItemDAO.listar()):
            raise ValueError("Não é possível excluir: o produto está em um carrinho ou já foi vendido.")
        produto = ProdutoDAO.listar_id(id)
        if produto is None:
            raise ValueError("Produto não encontrado.")
        ProdutoDAO.excluir(id)
        ImagemDAO.excluir(produto.get_imagem())
        return True

    @staticmethod
    def produto_reajustar(percentual):
        percentual = float(percentual)
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual < -100:
            raise ValueError("O percentual não pode ser menor que -100%.")
        for produto in ProdutoDAO.listar():
            produto.set_preco(produto.get_preco() * (1 + percentual / 100))
            ProdutoDAO.atualizar(produto)

    # ------------------------------------------------------------------
    # Carrinho
    # ------------------------------------------------------------------
    @staticmethod
    def __carrinho_do_cliente(id_cliente):
        return next((v for v in VendaDAO.listar()
                     if v.get_id_cliente() == int(id_cliente) and v.get_carrinho()), None)

    @staticmethod
    def carrinho_listar(id_cliente):
        venda = Service.__carrinho_do_cliente(id_cliente)
        return Service.venda_itens(venda.get_id()) if venda else []

    @staticmethod
    def carrinho_inserir(id_cliente, id_produto, qtd):
        if ClienteDAO.listar_id(id_cliente) is None:
            raise ValueError("Cliente não encontrado.")
        produto = ProdutoDAO.listar_id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado.")
        qtd = int(qtd)
        if qtd <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        existente = next((i for i in Service.carrinho_listar(id_cliente)
                          if i.get_id_produto() == int(id_produto)), None)
        qtd_total = qtd + (existente.get_qtd() if existente else 0)
        if qtd_total > produto.get_estoque():
            raise ValueError(f"Estoque insuficiente. Disponível: {produto.get_estoque()}.")

        venda = Service.__carrinho_do_cliente(id_cliente)
        if venda is None:
            venda = VendaDAO.inserir(Venda(0, carrinho=True, id_cliente=id_cliente))

        if existente:
            VendaItemDAO.atualizar(VendaItem(existente.get_id(), qtd_total, existente.get_preco(),
                                             venda.get_id(), produto.get_id()))
        else:
            VendaItemDAO.inserir(VendaItem(0, qtd, produto.get_preco(), venda.get_id(), produto.get_id()))
        Service.__atualizar_total(venda.get_id())

    @staticmethod
    def carrinho_remover(id_cliente, id_item):
        item = next((i for i in Service.carrinho_listar(id_cliente) if i.get_id() == int(id_item)), None)
        if item is None:
            raise ValueError("Item não encontrado no carrinho.")
        VendaItemDAO.excluir(item.get_id())
        if Service.venda_itens(item.get_id_venda()):
            Service.__atualizar_total(item.get_id_venda())
        else:
            VendaDAO.excluir(item.get_id_venda())  # carrinho ficou vazio: some junto
        return True

    @staticmethod
    def carrinho_comprar(id_cliente):
        venda = Service.__carrinho_do_cliente(id_cliente)
        itens = Service.venda_itens(venda.get_id()) if venda else []
        if not itens:
            raise ValueError("O carrinho está vazio.")

        # Confere o estoque de todos os itens antes de baixar qualquer um.
        compras = []
        for item in itens:
            produto = ProdutoDAO.listar_id(item.get_id_produto())
            if produto is None:
                raise ValueError("Um produto do carrinho não está mais cadastrado.")
            if produto.get_estoque() < item.get_qtd():
                raise ValueError(f"Estoque insuficiente para {produto.get_descricao()}. "
                                 f"Disponível: {produto.get_estoque()}.")
            compras.append((produto, item.get_qtd()))

        for produto, qtd in compras:
            produto.baixar_estoque(qtd)
            ProdutoDAO.atualizar(produto)

        venda.set_carrinho(False)
        venda.set_data(datetime.now())                  # a data do pedido é a da compra
        venda.set_situacao(SituacaoPedido.REALIZADO)
        VendaDAO.atualizar(venda)
        return venda

    @staticmethod
    def __atualizar_total(id_venda):
        venda = VendaDAO.listar_id(id_venda)
        if venda:
            venda.set_total(sum(i.get_qtd() * i.get_preco() for i in Service.venda_itens(id_venda)))
            VendaDAO.atualizar(venda)

    # ------------------------------------------------------------------
    # Pedidos (vendas já compradas)
    # ------------------------------------------------------------------
    @staticmethod
    def venda_itens(id_venda):
        return [i for i in VendaItemDAO.listar() if i.get_id_venda() == int(id_venda)]

    @staticmethod
    def __pedidos(filtro=lambda venda: True):
        """Pedidos (carrinhos ficam de fora), do mais recente para o mais antigo."""
        pedidos = [v for v in VendaDAO.listar() if not v.get_carrinho() and filtro(v)]
        return sorted(pedidos, key=lambda v: v.get_data(), reverse=True)

    @staticmethod
    def vendas_listar():
        return Service.__pedidos()

    @staticmethod
    def compras_cliente(id_cliente):
        return Service.__pedidos(lambda v: v.get_id_cliente() == int(id_cliente))

    # ------------------------------------------------------------------
    # Entregas
    # ------------------------------------------------------------------
    @staticmethod
    def pedidos_a_distribuir():
        """Pedidos que ainda não foram entregues (novos ou já com algum entregador)."""
        return Service.__pedidos(lambda v: v.get_situacao() != SituacaoPedido.ENTREGUE)

    @staticmethod
    def entrega_distribuir(id_venda, id_entregador):
        venda = VendaDAO.listar_id(id_venda)
        if venda is None or venda.get_carrinho():
            raise ValueError("Pedido não encontrado.")
        if EntregadorDAO.listar_id(id_entregador) is None:
            raise ValueError("Entregador não encontrado.")
        venda.enviar_para(id_entregador)
        VendaDAO.atualizar(venda)
        return venda

    @staticmethod
    def entregas_do_entregador(id_entregador):
        return Service.__pedidos(lambda v: v.get_id_entregador() == int(id_entregador))

    @staticmethod
    def entrega_confirmar(id_entregador, id_venda):
        venda = VendaDAO.listar_id(id_venda)
        if venda is None or venda.get_id_entregador() != int(id_entregador):
            raise ValueError("Este pedido não está atribuído a você.")
        venda.confirmar_entrega()
        VendaDAO.atualizar(venda)
        return venda

    # ------------------------------------------------------------------
    # Avaliações (nova funcionalidade do cliente)
    # ------------------------------------------------------------------
    @staticmethod
    def produtos_avaliaveis(id_cliente):
        """Produtos que o cliente já recebeu, isto é, que estão em pedidos entregues."""
        entregues = Service.__pedidos(lambda v: v.get_id_cliente() == int(id_cliente)
                                      and v.get_situacao() == SituacaoPedido.ENTREGUE)
        ids = {item.get_id_produto() for v in entregues for item in Service.venda_itens(v.get_id())}
        return [p for p in ProdutoDAO.listar() if p.get_id() in ids]

    @staticmethod
    def avaliacao_do_cliente(id_cliente, id_produto):
        return next((a for a in AvaliacaoDAO.listar()
                     if a.get_id_cliente() == int(id_cliente) and a.get_id_produto() == int(id_produto)), None)

    @staticmethod
    def avaliacao_salvar(id_cliente, id_produto, nota, comentario):
        """Cria a avaliação ou, se o cliente já avaliou o produto, troca pela nova."""
        if int(id_produto) not in [p.get_id() for p in Service.produtos_avaliaveis(id_cliente)]:
            raise ValueError("Você só pode avaliar produtos de pedidos que já foram entregues.")
        anterior = Service.avaliacao_do_cliente(id_cliente, id_produto)
        nova = Avaliacao(anterior.get_id() if anterior else 0, nota, comentario,
                         datetime.now(), id_cliente, id_produto)
        if anterior:
            AvaliacaoDAO.atualizar(nova)
            return nova
        return AvaliacaoDAO.inserir(nova)

    @staticmethod
    def avaliacoes_do_produto(id_produto):
        avaliacoes = [a for a in AvaliacaoDAO.listar() if a.get_id_produto() == int(id_produto)]
        return sorted(avaliacoes, key=lambda a: a.get_data(), reverse=True)

    @staticmethod
    def avaliacoes_do_cliente(id_cliente):
        avaliacoes = [a for a in AvaliacaoDAO.listar() if a.get_id_cliente() == int(id_cliente)]
        return sorted(avaliacoes, key=lambda a: a.get_data(), reverse=True)

    @staticmethod
    def avaliacao_resumo(id_produto):
        """Devolve (nota média, quantidade de avaliações). Sem avaliações: (0, 0)."""
        notas = [a.get_nota() for a in Service.avaliacoes_do_produto(id_produto)]
        return (sum(notas) / len(notas), len(notas)) if notas else (0, 0)
