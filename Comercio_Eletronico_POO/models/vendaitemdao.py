from models.dao import DAO
from models.vendaitem import VendaItem

class VendaItemDAO(DAO):
    arquivo = "vendaitens.json"
    classe = VendaItem
