"""Ponto de entrada: login, menu por perfil e execução da página."""
import streamlit as st

from config import APP_NOME
from services.auth_service import exigir_login
from utils.navegacao import PAGINA_INICIAL, paginas_do_perfil
from utils.ui import ASSETS

st.set_page_config(page_title=APP_NOME, page_icon=str(ASSETS / "favicon.png"), layout="wide")

st.logo(str(ASSETS / "logo_escuro.svg"), icon_image=str(ASSETS / "icone.svg"), size="large")

usuario = exigir_login()
st.session_state["usuario"] = usuario

secoes: dict[str, list] = {}
for pg in paginas_do_perfil(usuario["perfil"]):
    secoes.setdefault(pg.secao, []).append(
        st.Page(pg.arquivo, title=pg.titulo, icon=pg.icone, default=(pg.arquivo == PAGINA_INICIAL))
    )

pagina = st.navigation(secoes)

with st.sidebar:
    st.caption(f"{usuario['nome']}  \n{usuario['perfil'].title()}")
    st.button("Sair", icon=":material/logout:", on_click=st.logout)

pagina.run()
