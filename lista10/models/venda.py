from datetime import datetime

class Venda:
    def __init__(self, id: int, data=None, carrinho=True, total=0.0, id_cliente=0):
        self.__id = int(id)
        self.__data = data if data is not None else datetime.now()
        self.__carrinho = bool(carrinho)
        self.set_total(total)
        self.__id_cliente = int(id_cliente)
    def set_id(self, id): self.__id = int(id)
    def set_total(self, total):
        if float(total) < 0: raise ValueError("Total inválido")
        self.__total = round(float(total), 2)
    def set_carrinho(self, carrinho): self.__carrinho = bool(carrinho)
    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_carrinho(self): return self.__carrinho
    def get_total(self): return self.__total
    def get_id_cliente(self): return self.__id_cliente
    def to_json(self):
        data = self.__data.strftime("%Y-%m-%d %H:%M:%S") if isinstance(self.__data, datetime) else str(self.__data)
        return {"id": self.__id, "data": data, "carrinho": self.__carrinho,
                "total": self.__total, "id_cliente": self.__id_cliente}
    @staticmethod
    def from_json(dic):
        data = datetime.strptime(dic["data"], "%Y-%m-%d %H:%M:%S") if isinstance(dic["data"], str) else dic["data"]
        return Venda(dic["id"], data, dic["carrinho"], dic["total"], dic["id_cliente"])
    def __str__(self):
        return f"Pedido {self.__id} - {self.__data:%d/%m/%Y %H:%M} - R$ {self.__total:.2f}"
