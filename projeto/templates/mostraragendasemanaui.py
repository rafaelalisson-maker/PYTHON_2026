import pandas as pd
import streamlit as st

from service import Service


class MostrarAgendaSemanaUI:
    @staticmethod
    def main():
        st.header("Agenda dos Próximos Sete Dias")

        horarios = Service.horario_listar_agenda_semana()
        if not horarios:
            st.info("Nenhum horário agendado nos próximos sete dias.")
            return

        dados = []
        for horario in horarios:
            cliente = Service.cliente_listar_id(horario.get_id_cliente())
            servico = Service.servico_listar_id(horario.get_id_servico())
            profissional = Service.profissional_listar_id(
                horario.get_id_profissional()
            )

            dados.append({
                "ID": horario.get_id(),
                "Data e hora": horario.get_data().strftime("%d/%m/%Y %H:%M"),
                "Cliente": cliente.get_nome() if cliente else "Não informado",
                "Serviço": (
                    servico.get_descricao() if servico else "Não informado"
                ),
                "Profissional": (
                    profissional.get_nome()
                    if profissional
                    else "Não informado"
                ),
            })

        st.dataframe(pd.DataFrame(dados), hide_index=True)
