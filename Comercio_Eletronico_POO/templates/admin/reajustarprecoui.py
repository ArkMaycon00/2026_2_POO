import streamlit as st
from service import Service
from templates.componentes import Componentes


class ReajustarPrecoUI:
    @staticmethod
    def main():
        st.header("Reajustar preços")
        percentual = st.number_input("Percentual (%)", value=5.0, step=1.0, format="%.2f")
        st.caption("Percentual positivo aumenta os preços; negativo concede desconto. Zero não é permitido.")
        if st.button("Aplicar reajuste"):
            Componentes.executar(lambda: Service.produto_reajustar(percentual), "Preços reajustados.")
