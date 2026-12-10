import streamlit as st
from service import Service

def mostrar():
    st.header("Reajustar preços")
    percentual=st.number_input("Percentual (%)",value=5.0,step=1.0)
    if st.button("Aplicar reajuste"):
        try: Service.produto_reajustar(percentual); st.success("Preços atualizados."); st.rerun()
        except (ValueError,TypeError) as e: st.error(str(e))
