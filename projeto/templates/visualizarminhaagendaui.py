
import streamlit as st
from service import Service


class VisualizarMinhaAgendaUI:
    @staticmethod
    def main():
        st.header("Minha Agenda")

        if "usuario_id" not in st.session_state:
            st.warning("Faça login para visualizar sua agenda.")
            return

        horarios = Service.horario_visualizar_minha_agenda(
            st.session_state["usuario_id"]
        )

        if not horarios:
            st.info("Nenhum horário cadastrado.")
            return

        for horario in horarios:
            cliente = Service.cliente_listar_id(
                horario.get_id_cliente()
            )
            servico = Service.servico_listar_id(
                horario.get_id_servico()
            )
            cliente_agendado = (
                cliente
                if cliente and horario.get_id_cliente() not in [0, None]
                else None
            )

            with st.container(border=True):
                coluna_foto, coluna_dados = st.columns([1, 4])
                with coluna_foto:
                    if cliente_agendado and cliente_agendado.get_foto():
                        st.image(cliente_agendado.get_foto(), width=100)
                    else:
                        st.caption("Sem foto")

                with coluna_dados:
                    st.caption(f"Horário #{horario.get_id()}")
                    st.write(
                        "**Cliente:** "
                        + (
                            cliente_agendado.get_nome()
                            if cliente_agendado
                            else "Disponível"
                        )
                    )
                    st.write(
                        "**Data e horário:** "
                        + horario.get_data().strftime("%d/%m/%Y %H:%M")
                    )
                    st.write(
                        "**Serviço:** "
                        + (
                            servico.get_descricao()
                            if servico
                            and horario.get_id_servico() not in [0, None]
                            else "Não definido"
                        )
                    )
                    st.write(
                        "**Confirmado:** "
                        + ("Sim" if horario.get_confirmado() else "Não")
                    )
