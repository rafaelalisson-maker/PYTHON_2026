from datetime import date

import pandas as pd
import streamlit as st

from service import Service


class TotalizarMeusAtendimentosUI:
    @staticmethod
    def main():
        st.header("Totalizar Meus Atendimentos")

        if (
            "usuario_id" not in st.session_state
            or st.session_state.get("usuario_tipo") != "profissional"
        ):
            st.warning("Faça login como profissional para continuar.")
            return

        data_inicio = st.date_input("Data inicial", value=date.today())
        data_fim = st.date_input("Data final", value=date.today())
        if data_inicio > data_fim:
            st.warning(
                "A data inicial deve ser anterior ou igual à data final."
            )
            return

        totais = Service.atendimento_totalizar_por_servico_profissional(
            st.session_state["usuario_id"], data_inicio, data_fim
        )
        if not totais:
            st.info("Nenhum serviço cadastrado.")
            return

        tabela = pd.DataFrame(
            [
                {
                    "Serviço": servico.get_descricao(),
                    "Total de atendimentos": total,
                }
                for servico, total in totais
            ]
        )
        st.dataframe(tabela, hide_index=True)
        st.bar_chart(
            tabela.set_index("Serviço"),
            y="Total de atendimentos",
        )
