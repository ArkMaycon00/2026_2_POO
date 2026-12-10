from datetime import datetime

class Venda:
    SITUACOES = ("pedido realizado", "pedido enviado", "pedido entregue")

    def __init__(self, id, data=None, carrinho=True, total=0.0, id_cliente=0,
                 situacao="pedido realizado", id_entregador=None):
        self.set_id(id)
        self.set_data(data if data is not None else datetime.now())
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)
        self.set_situacao(situacao)
        self.set_id_entregador(id_entregador)

    def set_id(self, valor):
        valor=int(valor)
        if valor < 0: raise ValueError("O ID da venda não pode ser negativo.")
        self.__id=valor
    def set_data(self, valor):
        if isinstance(valor, str): valor=datetime.fromisoformat(valor)
        if not isinstance(valor, datetime): raise ValueError("Data da venda inválida.")
        if valor > datetime.now(): raise ValueError("A data da venda não pode estar no futuro.")
        self.__data=valor
    def set_carrinho(self, valor): self.__carrinho=bool(valor)
    def set_total(self, valor):
        valor=float(valor)
        if valor < 0: raise ValueError("O total não pode ser negativo.")
        self.__total=round(valor,2)
    def set_id_cliente(self, valor):
        valor=int(valor)
        if valor < 0: raise ValueError("Cliente inválido.")
        self.__id_cliente=valor
    def set_situacao(self, valor):
        if valor not in self.SITUACOES: raise ValueError("Situação de entrega inválida.")
        self.__situacao=valor
    def set_id_entregador(self, valor):
        self.__id_entregador=None if valor in (None, "", 0, "0") else int(valor)
    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def get_situacao(self): return self.__situacao
    def get_id_entregador(self): return self.__id_entregador
    def to_json(self):
        return {"id":self.__id,"data":self.__data.isoformat(),"carrinho":self.__carrinho,
                "total":self.__total,"id_cliente":self.__id_cliente,
                "situacao":self.__situacao,"id_entregador":self.__id_entregador}
    @staticmethod
    def from_json(dados):
        return Venda(dados["id"],dados["data"],dados["carrinho"],dados["total"],dados["id_cliente"],
                     dados.get("situacao","pedido realizado"),dados.get("id_entregador"))
    def __str__(self): return f"Pedido {self.__id} - {self.__data:%d/%m/%Y} - R$ {self.__total:.2f}"
