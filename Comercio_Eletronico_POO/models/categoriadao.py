from models.dao import DAO
from models.categoria import Categoria

class CategoriaDAO(DAO):
    arquivo = "categorias.json"
    classe = Categoria
