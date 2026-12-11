from datetime import datetime


class Avaliacao:
    """Nota (1 a 5) e comentário de um cliente sobre um produto que ele recebeu."""

    def __init__(self, id, nota, comentario, data, id_cliente, id_produto):
        self.set_id(id)
        self.set_nota(nota)
        self.set_comentario(comentario)
        self.set_data(data)
        self.set_id_cliente(id_cliente)
        self.set_id_produto(id_produto)

    # ---- set ----
    def set_id(self, id):
        id = int(id)
        if id < 0:
            raise ValueError("O ID da avaliação não pode ser negativo.")
        self.__id = id

    def set_nota(self, nota):
        nota = int(nota)
        if not 1 <= nota <= 5:
            raise ValueError("A nota da avaliação deve estar entre 1 e 5.")
        self.__nota = nota

    def set_comentario(self, comentario):
        self.__comentario = (comentario or "").strip()

    def set_data(self, data):
        if isinstance(data, str):
            data = datetime.fromisoformat(data)
        if not isinstance(data, datetime):
            raise ValueError("A data da avaliação é inválida.")
        self.__data = data

    def set_id_cliente(self, id_cliente):
        id_cliente = int(id_cliente)
        if id_cliente <= 0:
            raise ValueError("O cliente da avaliação é inválido.")
        self.__id_cliente = id_cliente

    def set_id_produto(self, id_produto):
        id_produto = int(id_produto)
        if id_produto <= 0:
            raise ValueError("O produto da avaliação é inválido.")
        self.__id_produto = id_produto

    # ---- get ----
    def get_id(self): return self.__id
    def get_nota(self): return self.__nota
    def get_comentario(self): return self.__comentario
    def get_data(self): return self.__data
    def get_id_cliente(self): return self.__id_cliente
    def get_id_produto(self): return self.__id_produto

    # ---- persistência ----
    def to_json(self):
        return {
            "id": self.__id,
            "nota": self.__nota,
            "comentario": self.__comentario,
            "data": self.__data.isoformat(),
            "id_cliente": self.__id_cliente,
            "id_produto": self.__id_produto,
        }

    @staticmethod
    def from_json(dic):
        return Avaliacao(dic["id"], dic["nota"], dic["comentario"], dic["data"],
                         dic["id_cliente"], dic["id_produto"])

    def __str__(self):
        return f"{self.__id} - produto {self.__id_produto} - nota {self.__nota}"
