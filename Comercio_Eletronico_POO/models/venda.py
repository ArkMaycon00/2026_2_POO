from datetime import datetime

class Venda:
    def __init__(self, id, data=None, carrinho=True, total=0.0, id_cliente=0):
        self.set_id(id)
        self.set_data(data if data is not None else datetime.now())
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)
    def set_id(self, id):
        id = int(id)
        if id < 0: raise ValueError("O ID da venda não pode ser negativo.")
        self.__id = id
    def set_data(self, data):
        if isinstance(data, str): data = datetime.fromisoformat(data)
        if not isinstance(data, datetime): raise ValueError("A data da venda é inválida.")
        if data > datetime.now(): raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = data
    def set_carrinho(self, carrinho): self.__carrinho = bool(carrinho)
    def set_total(self, total):
        total = float(total)
        if total < 0: raise ValueError("O total da venda não pode ser negativo.")
        self.__total = round(total, 2)
    def set_id_cliente(self, id_cliente):
        id_cliente = int(id_cliente)
        if id_cliente < 0: raise ValueError("O cliente da venda é inválido.")
        self.__id_cliente = id_cliente
    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def to_json(self):
        return {"id": self.__id, "data": self.__data.isoformat(), "carrinho": self.__carrinho,
                "total": self.__total, "id_cliente": self.__id_cliente}
    @staticmethod
    def from_json(dic): return Venda(dic["id"], dic["data"], dic["carrinho"], dic["total"], dic["id_cliente"])
    def __str__(self): return f"Pedido {self.__id} - {self.__data:%d/%m/%Y %H:%M} - R$ {self.__total:.2f}"
