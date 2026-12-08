import streamlit as st
from service import Service
import time

class PerfilProfissionalUI:
    def main():
        st.header("Meus Dados")
        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        if op is None:
            st.error("Profissional não encontrado.")
            return

        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especialidade = st.text_input("Informe a nova especialidade", op.get_especialidade())
        senha = st.text_input("Informe a nova senha", op.get_senha(),type="password")
        if op.get_foto():
            st.caption("Foto do perfil")
            st.image(op.get_foto(), width=150)
        else:
            st.info("Nenhuma foto de perfil cadastrada.")
        arquivo_foto = st.file_uploader(
            "Alterar foto do perfil",
            type=["jpg", "jpeg", "png", "webp"],
            key=f"perfil_profissional_foto_{op.get_id()}",
        )
        if st.button("Atualizar"):
            id = op.get_id()
            try:
                Service.profissional_atualizar(
                    id,
                    nome,
                    email,
                    especialidade,
                    senha,
                    arquivo_foto.getvalue() if arquivo_foto else None,
                )
            except ValueError as exc:
                st.error(str(exc))
            else:
                st.success("Profissional atualizado com sucesso")
                time.sleep(2)
                st.rerun()