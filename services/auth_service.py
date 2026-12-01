"""Autenticação (Google via st.login) e autorização por perfil."""
from urllib.parse import quote

import streamlit as st

from services import usuarios_service
from utils.ui import ilustracao_login, logo_marca, tema_escuro


def _auth_configurado() -> bool:
    try:
        return "auth" in st.secrets
    except Exception:
        return False


_ICONE_GOOGLE = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'>"
    "<path fill='#EA4335' d='M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 "
    "14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z'/>"
    "<path fill='#4285F4' d='M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 "
    "5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z'/>"
    "<path fill='#FBBC05' d='M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19"
    "C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z'/>"
    "<path fill='#34A853' d='M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 "
    "2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z'/></svg>"
)


def _estilo_login() -> None:
    """Estilo do cartão de login e do botão do Google (claro ou escuro, conforme o tema)."""
    escuro = tema_escuro()
    fundo, borda, texto, hover = (
        ("#131314", "#8E918F", "#E3E3E3", "#1E1F20") if escuro else ("#FFFFFF", "#747775", "#1F1F1F", "#F3F6FC")
    )
    icone = quote(_ICONE_GOOGLE)
    st.markdown(
        f"""
        <style>
        .st-key-login_cartao [data-testid="stElementContainer"]:has([data-testid="stImage"]) {{
            margin-left: auto; margin-right: auto;
        }}
        .st-key-login_cartao h3, .st-key-login_cartao p {{ text-align: center; }}
        .st-key-login_google {{ margin-left: auto; margin-right: auto; }}
        .st-key-login_google button {{
            height: 46px; background: {fundo}; color: {texto}; border: 1px solid {borda};
            border-radius: 8px; font-weight: 500; gap: 12px; transition: background .15s;
        }}
        .st-key-login_google button > div {{ flex: none; width: auto; }}
        .st-key-login_google button:hover, .st-key-login_google button:focus {{
            background: {hover}; color: {texto}; border-color: {borda};
        }}
        .st-key-login_google button::before {{
            content: ""; width: 20px; height: 20px; flex: none;
            background: url("data:image/svg+xml,{icone}") center / contain no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def _tela_login() -> None:
    _estilo_login()
    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        with st.container(border=True, key="login_cartao"):
            logo_marca(240)
            ilustracao_login(380)
            st.markdown("### Bem-vindo(a)")
            st.caption("Entre com a conta Google autorizada para acessar o sistema.")
            if not _auth_configurado():
                st.error(
                    "Login Google não configurado. Preencha a seção [auth] em "
                    ".streamlit/secrets.toml (veja o README)."
                )
            else:
                st.button("Continuar com o Google", key="login_google", on_click=st.login, width=280)


def _tela_negado(email: str, motivo: str) -> None:
    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        logo_marca(260)
        st.error(f"Acesso negado para **{email}**. {motivo}")
        st.button("Sair", icon=":material/logout:", on_click=st.logout)


def exigir_login() -> dict:
    """Garante usuário autenticado e autorizado; interrompe a execução se não."""
    if not _auth_configurado() or not getattr(st.user, "is_logged_in", False):
        _tela_login()
        st.stop()

    email = (st.user.get("email") or "").strip().lower()
    if not email or not st.user.get("email_verified", True):
        _tela_negado(email or "(sem e-mail)", "O e-mail Google não está verificado.")
        st.stop()

    usuario = usuarios_service.buscar_por_email(email)
    if usuario is None:
        _tela_negado(email, "Este e-mail não está cadastrado. Peça a um administrador.")
        st.stop()
    if not usuario["ativo"]:
        _tela_negado(email, "Seu usuário está desativado.")
        st.stop()

    if not st.session_state.get("_login_registrado"):
        usuarios_service.registrar_login(usuario["id"])
        st.session_state["_login_registrado"] = True
    return usuario


def usuario_atual() -> dict:
    return st.session_state["usuario"]


def exigir_perfil(*perfis: str) -> dict:
    """Interrompe a página se o perfil do usuário não estiver entre os permitidos."""
    usuario = usuario_atual()
    if usuario["perfil"] not in perfis:
        st.error("Você não tem permissão para acessar esta página.")
        st.stop()
    return usuario
