class Entregador:
    def __init__(self, id, nome, email, telefone, senha):
        self.set_id(id); self.set_nome(nome); self.set_email(email)
        self.set_telefone(telefone); self.set_senha(senha)
    def set_id(self, valor):
        valor=int(valor)
        if valor < 0: raise ValueError("ID inválido.")
        self.__id=valor
    def set_nome(self, valor):
        if not isinstance(valor,str) or not valor.strip(): raise ValueError("Informe o nome do entregador.")
        self.__nome=valor.strip()
    def set_email(self, valor):
        if not isinstance(valor,str) or not valor.strip(): raise ValueError("Informe o e-mail do entregador.")
        self.__email=valor.strip().lower()
    def set_telefone(self, valor):
        if not isinstance(valor,str) or not valor.strip(): raise ValueError("Informe o telefone do entregador.")
        self.__telefone=valor.strip()
    def set_senha(self, valor):
        if not isinstance(valor,str) or not valor.strip(): raise ValueError("Informe uma senha.")
        self.__senha=valor
    def get_id(self): return self.__id
    def get_nome(self): return self.__nome
    def get_email(self): return self.__email
    def get_telefone(self): return self.__telefone
    def get_senha(self): return self.__senha
    def to_json(self): return {"id":self.__id,"nome":self.__nome,"email":self.__email,"telefone":self.__telefone,"senha":self.__senha}
    @staticmethod
    def from_json(d): return Entregador(d["id"],d["nome"],d["email"],d["telefone"],d["senha"])
