class Cliente:
    def __init__(self, id: int, nome: str, email: str, fone: str, senha: str = ""):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)

    def set_id(self, id: int): self.__id = int(id)
    def set_nome(self, nome: str):
        if not nome.strip(): raise ValueError("Nome inválido")
        self.__nome = nome.strip()
    def set_email(self, email: str):
        if not email.strip(): raise ValueError("E-mail inválido")
        self.__email = email.strip().lower()
    def set_fone(self, fone: str):
        if not fone.strip(): raise ValueError("Telefone inválido")
        self.__fone = fone.strip()
    def set_senha(self, senha: str): self.__senha = senha

    def get_id(self): return self.__id
    def get_nome(self): return self.__nome
    def get_email(self): return self.__email
    def get_fone(self): return self.__fone
    def get_senha(self): return self.__senha

    def to_json(self):
        return {"id": self.__id, "nome": self.__nome, "email": self.__email,
                "fone": self.__fone, "senha": self.__senha}

    @staticmethod
    def from_json(dic):
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"], dic.get("senha", ""))

    def __str__(self): return f"{self.__id} - {self.__nome} - {self.__email} - {self.__fone}"
