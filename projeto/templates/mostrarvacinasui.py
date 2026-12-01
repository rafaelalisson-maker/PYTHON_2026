import pandas as pd
import streamlit as st

from service import Service


class MostrarVacinasUI:
    @staticmethod
    def main():
        st.header("Vacinas Disponíveis")
        vacinas = Service.vacina_listar()
        if not vacinas:
            st.info("Nenhuma vacina disponível no momento.")
            return

        st.dataframe(
            pd.DataFrame(
                [
                    {"Vacina": vacina.get_nome(), "Preço": vacina.get_preco()}
                    for vacina in vacinas
                ]
            ),
            hide_index=True,
        )
