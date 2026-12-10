class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria, imagem=""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_imagem(imagem)

    def set_id(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O ID do produto não pode ser negativo.")
        self.__id = valor

    def set_descricao(self, valor):
        if not isinstance(valor, str) or not valor.strip(): raise ValueError("A descrição do produto é obrigatória.")
        self.__descricao = valor.strip()

    def set_preco(self, valor):
        valor = float(valor)
        if valor < 0: raise ValueError("O preço não pode ser negativo.")
        self.__preco = round(valor, 2)

    def set_estoque(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = valor

    def set_id_categoria(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("A categoria informada é inválida.")
        self.__id_categoria = valor

    def set_imagem(self, valor):
        self.__imagem = valor.strip() if isinstance(valor, str) else ""

    def get_id(self): return self.__id
    def get_descricao(self): return self.__descricao
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque
    def get_id_categoria(self): return self.__id_categoria
    def get_imagem(self): return self.__imagem

    def baixar_estoque(self, quantidade):
        quantidade = int(quantidade)
        if quantidade <= 0: raise ValueError("A quantidade deve ser maior que zero.")
        if quantidade > self.__estoque: raise ValueError(f"Estoque insuficiente para {self.__descricao}.")
        self.__estoque -= quantidade

    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao, "preco": self.__preco,
                "estoque": self.__estoque, "id_categoria": self.__id_categoria,
                "imagem": self.__imagem}

    @staticmethod
    def from_json(dados):
        return Produto(dados["id"], dados["descricao"], dados["preco"], dados["estoque"],
                       dados["id_categoria"], dados.get("imagem", ""))

    def __str__(self):
        return f"{self.__id} - {self.__descricao} - R$ {self.__preco:.2f}"
