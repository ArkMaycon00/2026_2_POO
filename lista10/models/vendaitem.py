class VendaItem:
    def __init__(self, id: int, qtd: int, preco: float, id_venda: int, id_produto: int):
        self.__id = int(id); self.set_qtd(qtd); self.set_preco(preco)
        self.__id_venda = int(id_venda); self.__id_produto = int(id_produto)
    def set_id(self, id): self.__id = int(id)
    def set_qtd(self, qtd):
        if int(qtd) <= 0: raise ValueError("Quantidade inválida")
        self.__qtd = int(qtd)
    def set_preco(self, preco):
        if float(preco) < 0: raise ValueError("Preço inválido")
        self.__preco = float(preco)
    def get_id(self): return self.__id
    def get_qtd(self): return self.__qtd
    def get_preco(self): return self.__preco
    def get_id_venda(self): return self.__id_venda
    def get_id_produto(self): return self.__id_produto
    def to_json(self):
        return {"id": self.__id, "qtd": self.__qtd, "preco": self.__preco,
                "id_venda": self.__id_venda, "id_produto": self.__id_produto}
    @staticmethod
    def from_json(dic):
        return VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])
