from datetime import datetime
from models.situacaopedido import SituacaoPedido


class Venda:
    """Um carrinho (carrinho=True) ou um pedido já comprado (carrinho=False)."""

    def __init__(self, id, data=None, carrinho=True, total=0.0, id_cliente=0,
                 situacao=SituacaoPedido.REALIZADO, id_entregador=0):
        self.set_id(id)
        self.set_data(data if data is not None else datetime.now())
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)
        self.set_situacao(situacao)
        self.set_id_entregador(id_entregador)

    # ---- set ----
    def set_id(self, id):
        id = int(id)
        if id < 0:
            raise ValueError("O ID da venda não pode ser negativo.")
        self.__id = id

    def set_data(self, data):
        if isinstance(data, str):
            data = datetime.fromisoformat(data)
        if not isinstance(data, datetime):
            raise ValueError("A data da venda é inválida.")
        if data > datetime.now():
            raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = data

    def set_carrinho(self, carrinho):
        self.__carrinho = bool(carrinho)

    def set_total(self, total):
        total = float(total)
        if total < 0:
            raise ValueError("O total da venda não pode ser negativo.")
        self.__total = round(total, 2)

    def set_id_cliente(self, id_cliente):
        id_cliente = int(id_cliente)
        if id_cliente < 0:
            raise ValueError("O cliente da venda é inválido.")
        self.__id_cliente = id_cliente

    def set_situacao(self, situacao):
        if not isinstance(situacao, SituacaoPedido):
            try:
                situacao = SituacaoPedido(situacao)
            except ValueError:
                raise ValueError("A situação do pedido é inválida.")
        self.__situacao = situacao

    def set_id_entregador(self, id_entregador):
        # 0 significa "ainda sem entregador".
        id_entregador = int(id_entregador)
        if id_entregador < 0:
            raise ValueError("O entregador do pedido é inválido.")
        self.__id_entregador = id_entregador

    # ---- get ----
    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def get_situacao(self): return self.__situacao
    def get_id_entregador(self): return self.__id_entregador

    # ---- ciclo de vida do pedido ----
    def enviar_para(self, id_entregador):
        """Admin entrega o pedido a um entregador (também serve para trocar o entregador)."""
        if self.__carrinho:
            raise ValueError("Um carrinho ainda não é um pedido.")
        if self.__situacao == SituacaoPedido.ENTREGUE:
            raise ValueError("Este pedido já foi entregue.")
        self.set_id_entregador(id_entregador)
        self.__situacao = SituacaoPedido.ENVIADO

    def confirmar_entrega(self):
        """Entregador confirma que o cliente recebeu o pedido."""
        if self.__situacao != SituacaoPedido.ENVIADO:
            raise ValueError("Só é possível confirmar a entrega de um pedido que já foi enviado.")
        self.__situacao = SituacaoPedido.ENTREGUE

    # ---- persistência ----
    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data.isoformat(),
            "carrinho": self.__carrinho,
            "total": self.__total,
            "id_cliente": self.__id_cliente,
            "situacao": self.__situacao.value,
            "id_entregador": self.__id_entregador,
        }

    @staticmethod
    def from_json(dic):
        # Vendas antigas não tinham situação nem entregador.
        return Venda(dic["id"], dic["data"], dic["carrinho"], dic["total"], dic["id_cliente"],
                     dic.get("situacao", SituacaoPedido.REALIZADO.value), dic.get("id_entregador", 0))

    def __str__(self):
        return f"Pedido {self.__id} - {self.__data:%d/%m/%Y %H:%M} - R$ {self.__total:.2f}"
