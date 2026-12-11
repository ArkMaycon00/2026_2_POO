from enum import Enum


class SituacaoPedido(Enum):
    """Etapas pelas quais um pedido passa depois da compra."""
    REALIZADO = "Pedido realizado"   # cliente comprou, ainda sem entregador
    ENVIADO = "Pedido enviado"       # admin distribuiu para um entregador
    ENTREGUE = "Pedido entregue"     # entregador confirmou a entrega

    @classmethod
    def _missing_(cls, value):
        """Aceita registros antigos que salvaram a situação em minúsculas."""
        if isinstance(value, str):
            normalizado = value.strip().casefold()
            for situacao in cls:
                if situacao.value.casefold() == normalizado:
                    return situacao
        return None
