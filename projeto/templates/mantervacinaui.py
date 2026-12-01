import streamlit as st

from service import Service


class ManterVacinaUI:
    @staticmethod
    def main():
        st.header("Cadastro de Vacinas")
        tab_listar, tab_inserir, tab_atualizar, tab_excluir = st.tabs(
            ["Listar", "Cadastrar", "Atualizar", "Excluir"]
        )

        with tab_listar:
            vacinas = Service.vacina_listar()
            if not vacinas:
                st.info("Nenhuma vacina cadastrada.")
            else:
                st.dataframe(
                    [
                        {
                            "ID": vacina.get_id(),
                            "Nome": vacina.get_nome(),
                            "Preço": vacina.get_preco(),
                        }
                        for vacina in vacinas
                    ],
                    hide_index=True,
                )

        with tab_inserir:
            nome = st.text_input("Nome da vacina")
            preco = st.number_input(
                "Preço",
                min_value=0.0,
                value=0.0,
                step=0.01,
                format="%.2f",
            )
            if st.button("Cadastrar vacina"):
                if not nome.strip():
                    st.error("Informe o nome da vacina.")
                else:
                    Service.vacina_inserir(nome, preco)
                    st.success("Vacina cadastrada com sucesso.")
                    st.rerun()

        with tab_atualizar:
            vacinas = Service.vacina_listar()
            if not vacinas:
                st.info("Nenhuma vacina cadastrada.")
            else:
                vacina = st.selectbox(
                    "Vacina para atualizar",
                    vacinas,
                    format_func=lambda item: item.get_nome(),
                )
                nome = st.text_input(
                    "Novo nome",
                    value=vacina.get_nome(),
                    key=f"vacina_novo_nome_{vacina.get_id()}",
                )
                preco = st.number_input(
                    "Novo preço",
                    min_value=0.0,
                    value=float(vacina.get_preco()),
                    step=0.01,
                    format="%.2f",
                    key=f"vacina_novo_preco_{vacina.get_id()}",
                )
                if st.button("Atualizar vacina"):
                    if not nome.strip():
                        st.error("Informe o nome da vacina.")
                    else:
                        Service.vacina_atualizar(vacina.get_id(), nome, preco)
                        st.success("Vacina atualizada com sucesso.")
                        st.rerun()

        with tab_excluir:
            vacinas = Service.vacina_listar()
            if not vacinas:
                st.info("Nenhuma vacina cadastrada.")
            else:
                vacina = st.selectbox(
                    "Vacina para excluir",
                    vacinas,
                    format_func=lambda item: item.get_nome(),
                )
                if st.button("Excluir vacina"):
                    Service.vacina_excluir(vacina.get_id())
                    st.success("Vacina excluída com sucesso.")
                    st.rerun()
