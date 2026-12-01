import json
from pathlib import Path
from abc import ABC, abstractmethod

class DAO(ABC):
    arquivo = ""
    objetos = []
    @classmethod
    def caminho(cls): return Path(__file__).resolve().parent.parent / cls.arquivo
    @classmethod
    def abrir(cls):
        try:
            with cls.caminho().open(encoding="utf-8") as f:
                cls.objetos = [cls.classe.from_json(d) for d in json.load(f)]
        except FileNotFoundError: cls.objetos = []
    @classmethod
    def salvar(cls):
        with cls.caminho().open("w", encoding="utf-8") as f:
            json.dump([o.to_json() for o in cls.objetos], f, ensure_ascii=False, indent=2)
    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        obj.set_id(max((o.get_id() for o in cls.objetos), default=0) + 1)
        cls.objetos.append(obj); cls.salvar()
    @classmethod
    def listar(cls):
        cls.abrir(); return list(cls.objetos)
    @classmethod
    def listar_id(cls, id):
        cls.abrir()
        return next((o for o in cls.objetos if o.get_id() == int(id)), None)
    @classmethod
    def atualizar(cls, obj):
        cls.abrir()
        for i, atual in enumerate(cls.objetos):
            if atual.get_id() == obj.get_id():
                cls.objetos[i] = obj; cls.salvar(); return True
        return False
    @classmethod
    def excluir(cls, id):
        cls.abrir()
        for obj in cls.objetos:
            if obj.get_id() == int(id):
                cls.objetos.remove(obj); cls.salvar(); return True
        return False
