import streamlit as st
from templates.manterclienteui import ManterClienteUI
from templates.manterservicoui import ManterServicoUI
from templates.manterhorarioui import ManterHorarioUI
from templates.manterprofissionalui import ManterProfissionalUI
from templates.manteratendimentoui import ManterAtendimentoUI
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.perfilprofissionalui import PerfilProfissionalUI
from templates.agendarservicoui import AgendarServicoUI
from templates.abrirminhaagendaui import AbrirMinhaAgendaUI
from templates.visualizarmeusservicosui import VisualizarMeusServicosUI
from templates.visualizarminhaagendaui import VisualizarMinhaAgendaUI
from templates.confirmarservicoui import ConfirmarServicoUI
from templates.listarhorariosconfirmadoshojeui import ListarHorariosConfirmadosHojeUI
from templates.listaragendaprofissionalui import ListarAgendaProfissionalUI
from templates.mostraragendasemanaui import MostrarAgendaSemanaUI
from templates.totalizaratendimentosprofissionaisui import (
    TotalizarAtendimentosProfissionaisUI,
)
from templates.totalizarmeusatendimentosui import TotalizarMeusAtendimentosUI
from templates.mostrarvacinasui import MostrarVacinasUI
from templates.mantervacinaui import ManterVacinaUI
from service import Service


class IndexUI:

    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox(
            "Menu",
            ["Entrar no Sistema", "Abrir Conta", "Vacinas Disponíveis"],
        )
        if op == "Entrar no Sistema":
            LoginUI.main()
        if op == "Abrir Conta":
            AbrirContaUI.main()
        if op == "Vacinas Disponíveis":
            MostrarVacinasUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox(
            "Menu",
            ["Meus Dados", "Agendar Serviço", "Meus Serviços", "Vacinas Disponíveis"],
        )
        if op == "Meus Dados":
            PerfilClienteUI.main()
        if op == "Agendar Serviço":
            AgendarServicoUI.main()
        if op == "Meus Serviços":
            VisualizarMeusServicosUI.main()
        if op == "Vacinas Disponíveis":
            MostrarVacinasUI.main()

    @staticmethod
    def menu_profissional():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Meus Dados",
                "Abrir Minha Agenda",
                "Minha Agenda",
                "Confirmar Serviço",
                "Totalizar Meus Atendimentos",
                "Vacinas Disponíveis",
            ],
        )
        if op == "Meus Dados":
            PerfilProfissionalUI.main()
        if op == "Abrir Minha Agenda":
            AbrirMinhaAgendaUI.main()
        if op == "Minha Agenda":
            VisualizarMinhaAgendaUI.main()
        if op == "Confirmar Serviço":
            ConfirmarServicoUI.main()
        if op == "Totalizar Meus Atendimentos":
            TotalizarMeusAtendimentosUI.main()
        if op == "Vacinas Disponíveis":
            MostrarVacinasUI.main()

    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Clientes",
                "Serviços",
                "Horários",
                "Profissionais",
                "Atendimentos",
                "Vacinas",
                "Horários Confirmados Hoje",
                "Agenda do Profissional",
                "Agenda da Semana",
                "Totalizar Atendimentos dos Profissionais",
            ],
        )
        if op == "Clientes":
            ManterClienteUI.main()
        if op == "Serviços":
            ManterServicoUI.main()
        if op == "Horários":
            ManterHorarioUI.main()
        if op == "Profissionais":
            ManterProfissionalUI.main()
        if op == "Atendimentos":
            ManterAtendimentoUI.main()
        if op == "Vacinas":
            ManterVacinaUI.main()
        if op == "Horários Confirmados Hoje":
            ListarHorariosConfirmadosHojeUI.main()
        if op == "Agenda do Profissional":
            ListarAgendaProfissionalUI.main()
        if op == "Agenda da Semana":
            MostrarAgendaSemanaUI.main()
        if op == "Totalizar Atendimentos dos Profissionais":
            TotalizarAtendimentosProfissionaisUI.main()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            if "usuario_id" in st.session_state:
                del st.session_state["usuario_id"]
            if "usuario_nome" in st.session_state:
                del st.session_state["usuario_nome"]
            if "usuario_tipo" in st.session_state:
                del st.session_state["usuario_tipo"]
            st.rerun()

    @staticmethod
    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state.get("usuario_nome") == "admin"
            st.sidebar.write("Bem-vindo(a), " + str(st.session_state.get("usuario_nome", "")))
            if admin:
                IndexUI.menu_admin()
            else:
                if st.session_state.get("usuario_tipo") == "cliente":
                    IndexUI.menu_cliente()
                else:
                    IndexUI.menu_profissional()
            IndexUI.sair_do_sistema()

    @staticmethod
    def main():
        Service.cliente_criar_admin()

        IndexUI.sidebar()

if __name__ == "__main__":
    IndexUI.main()