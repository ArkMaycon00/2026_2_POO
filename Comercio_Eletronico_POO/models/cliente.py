class Cliente:
    def __init__(self, id, nome, email, fone, senha):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)

    def set_id(self, id):
        id = int(id)
        if id < 0: raise ValueError("O ID do cliente não pode ser negativo.")
        self.__id = id
    def set_nome(self, nome):
        if not isinstance(nome, str) or not nome.strip(): raise ValueError("O nome do cliente não pode ficar vazio.")
        self.__nome = nome.strip()
    def set_email(self, email):
        if not isinstance(email, str) or not email.strip(): raise ValueError("O e-mail do cliente não pode ficar vazio.")
        self.__email = email.strip().lower()
    def set_fone(self, fone):
        if not isinstance(fone, str) or not fone.strip(): raise ValueError("O telefone do cliente não pode ficar vazio.")
        self.__fone = fone.strip()
    def set_senha(self, senha):
        if not isinstance(senha, str) or not senha.strip(): raise ValueError("A senha do cliente não pode ficar vazia.")
        self.__senha = senha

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
        # Compatibilidade com cadastros antigos da Lista 10, que não armazenavam senha.
        senha = dic.get("senha") or "1234"
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"], senha)
    def __str__(self): return f"{self.__id} - {self.__nome} - {self.__email} - {self.__fone}"
