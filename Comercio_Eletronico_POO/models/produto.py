class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria, imagem=""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_imagem(imagem)

    # ---- set ----
    def set_id(self, id):
        id = int(id)
        if id < 0:
            raise ValueError("O ID do produto não pode ser negativo.")
        self.__id = id

    def set_descricao(self, descricao):
        if not isinstance(descricao, str) or not descricao.strip():
            raise ValueError("A descrição do produto não pode ficar vazia.")
        self.__descricao = descricao.strip()

    def set_preco(self, preco):
        preco = float(preco)
        if preco < 0:
            raise ValueError("O preço do produto não pode ser negativo.")
        self.__preco = round(preco, 2)

    def set_estoque(self, estoque):
        estoque = int(estoque)
        if estoque < 0:
            raise ValueError("O estoque do produto não pode ser negativo.")
        self.__estoque = estoque

    def set_id_categoria(self, id_categoria):
        id_categoria = int(id_categoria)
        if id_categoria < 0:
            raise ValueError("A categoria informada é inválida.")
        self.__id_categoria = id_categoria

    def set_imagem(self, imagem):
        # Guarda só o nome do arquivo dentro da pasta imagens/. Vazio = produto sem imagem.
        self.__imagem = (imagem or "").strip()

    # ---- get ----
    def get_id(self): return self.__id
    def get_descricao(self): return self.__descricao
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque
    def get_id_categoria(self): return self.__id_categoria
    def get_imagem(self): return self.__imagem

    # ---- comportamento ----
    def baixar_estoque(self, qtd):
        qtd = int(qtd)
        if qtd <= 0:
            raise ValueError("A quantidade para venda deve ser maior que zero.")
        if qtd > self.__estoque:
            raise ValueError(f"Estoque insuficiente para {self.__descricao}. Disponível: {self.__estoque}.")
        self.__estoque -= qtd

    # ---- persistência ----
    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "preco": self.__preco,
            "estoque": self.__estoque,
            "id_categoria": self.__id_categoria,
            "imagem": self.__imagem,
        }

    @staticmethod
    def from_json(dic):
        return Produto(dic["id"], dic["descricao"], dic["preco"], dic["estoque"],
                       dic["id_categoria"], dic.get("imagem", ""))

    def __str__(self):
        return f"{self.__id} - {self.__descricao} - R$ {self.__preco:.2f} - Estoque: {self.__estoque}"
