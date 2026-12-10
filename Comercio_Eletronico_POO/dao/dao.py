import json
from abc import ABC
from pathlib import Path

class DAO(ABC):
    """DAO genérico: concentra toda a persistência comum em arquivos JSON.

    Cada DAO específico apenas informa:
      - arquivo: nome do arquivo JSON onde os dados são gravados;
      - classe : entidade persistida (deve ter to_json(), from_json(), get_id() e set_id()).
    A lista `objetos` é criada automaticamente para cada subclasse.
    """
    arquivo = ""
    classe = None
    objetos = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.objetos = []  # cada DAO filho tem sua própria lista em memória

    @classmethod
    def caminho(cls): return Path(__file__).resolve().parent.parent / "data" / cls.arquivo
    @classmethod
    def abrir(cls):
        try:
            with cls.caminho().open("r", encoding="utf-8") as arq:
                dados = json.load(arq)
            cls.objetos = [cls.classe.from_json(item) for item in dados]
        except FileNotFoundError:
            cls.objetos = []
    @classmethod
    def salvar(cls):
        with cls.caminho().open("w", encoding="utf-8") as arq:
            json.dump([obj.to_json() for obj in cls.objetos], arq, ensure_ascii=False, indent=4)
    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        obj.set_id(max((item.get_id() for item in cls.objetos), default=0) + 1)
        cls.objetos.append(obj); cls.salvar()
        return obj
    @classmethod
    def listar(cls): cls.abrir(); return list(cls.objetos)
    @classmethod
    def listar_id(cls, id):
        cls.abrir(); return next((obj for obj in cls.objetos if obj.get_id() == int(id)), None)
    @classmethod
    def atualizar(cls, obj):
        cls.abrir()
        for indice, atual in enumerate(cls.objetos):
            if atual.get_id() == obj.get_id():
                cls.objetos[indice] = obj; cls.salvar(); return True
        return False
    @classmethod
    def excluir(cls, id):
        cls.abrir()
        for obj in cls.objetos:
            if obj.get_id() == int(id):
                cls.objetos.remove(obj); cls.salvar(); return True
        return False
