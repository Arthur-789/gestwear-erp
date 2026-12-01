"""Página inicial: resumo do dia, atalhos, alertas e situação do sistema, conforme o perfil."""
from datetime import datetime, timedelta

import pandas as pd
import streamlit as st

from config import FUSO, PERFIS_GESTAO
from db.connection import fetch_one
from services import bi_service, compras_service, estoque_service, vendas_service
from services.auth_service import usuario_atual
from utils.datas import hoje
from utils.formatacao import fmt_brl, fmt_brl_md, fmt_datahora
from utils.navegacao import paginas_do_perfil
from utils.ui import ASSETS, cabecalho

DIAS = ("segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo")
MESES = (
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
)

usuario = usuario_atual()
perfil = usuario["perfil"]
gestao = perfil in PERFIS_GESTAO
# Quem não é da gestão vê apenas os próprios números de venda.
somente_do_usuario = None if gestao else usuario["id"]

agora = datetime.now(FUSO)
saudacao = "Bom dia" if agora.hour < 12 else "Boa tarde" if agora.hour < 18 else "Boa noite"
data_extenso = f"{DIAS[agora.weekday()].capitalize()}, {agora.day} de {MESES[agora.month - 1]} de {agora.year}"

cabecalho("Início", "inicio")
st.markdown(f"#### {saudacao}, {usuario['nome'].split()[0]}")
st.caption(f"{data_extenso}  |  Perfil: {perfil.title()}")

# ------------------------------------------------------------------ Resumo de vendas
dia = hoje()
ontem = dia - timedelta(days=1)
inicio_mes = dia.replace(day=1)
vendas_hoje = vendas_service.resumo_periodo(dia, dia, somente_do_usuario)
vendas_ontem = vendas_service.resumo_periodo(ontem, ontem, somente_do_usuario)
vendas_mes = vendas_service.resumo_periodo(inicio_mes, dia, somente_do_usuario)

variacao = bi_service.variacao(vendas_hoje["faturamento"], vendas_ontem["faturamento"])

st.subheader("Resumo de vendas")
m1, m2, m3, m4 = st.columns(4)
m1.metric(
    "Faturamento de hoje" if gestao else "Vendido hoje",
    fmt_brl_md(vendas_hoje["faturamento"]),
    f"{variacao * 100:+.1f}% vs. ontem".replace(".", ",") if variacao is not None else None,
    border=True,
)
m2.metric("Vendas hoje" if gestao else "Atendimentos hoje", vendas_hoje["num_vendas"], border=True)
m3.metric("Ticket médio de hoje", fmt_brl_md(vendas_hoje["ticket_medio"]), border=True)
m4.metric(
    f"Faturamento em {MESES[dia.month - 1]}" if gestao else f"Vendido em {MESES[dia.month - 1]}",
    fmt_brl_md(vendas_mes["faturamento"]),
    f"{vendas_mes['num_vendas']} venda(s)",
    delta_color="off",
    delta_arrow="off",
    border=True,
)

# ------------------------------------------------------------------ Atalhos
atalhos = [p for p in paginas_do_perfil(perfil) if p.atalho]
if atalhos:
    st.subheader("Acesso rápido")
    por_linha = 5 if len(atalhos) <= 5 else 4
    for inicio_linha in range(0, len(atalhos), por_linha):
        colunas = st.columns(por_linha)
        for coluna, pagina in zip(colunas, atalhos[inicio_linha : inicio_linha + por_linha]):
            with coluna, st.container(border=True, height=210):
                st.image(str(ASSETS / "icones" / f"{pagina.ilustracao}.svg"), width=40)
                st.markdown(f"**{pagina.titulo}**")
                st.caption(pagina.descricao)
                st.page_link(pagina.arquivo, label="Abrir", icon=":material/arrow_forward:")

# ------------------------------------------------------------------ Gestão: financeiro e compras
if gestao:
    st.subheader("Financeiro e compras")
    try:
        contas = bi_service.situacao_contas()
        pedidos = compras_service.listar_compras(status="PEDIDO")
        f1, f2, f3, f4 = st.columns(4)
        f1.metric(
            "A receber vencido",
            fmt_brl_md(contas["receber"]["vencido"]),
            f"{contas['receber']['qtd_vencidas']} parcela(s)" if contas["receber"]["qtd_vencidas"] else None,
            delta_color="inverse", delta_arrow="off", border=True,
        )
        f2.metric(
            "A pagar vencido",
            fmt_brl_md(contas["pagar"]["vencido"]),
            f"{contas['pagar']['qtd_vencidas']} parcela(s)" if contas["pagar"]["qtd_vencidas"] else None,
            delta_color="inverse", delta_arrow="off", border=True,
        )
        f3.metric("A pagar em 7 dias", fmt_brl_md(contas["pagar"]["a_vencer_7"]), border=True)
        f4.metric("Pedidos a receber", len(pedidos), border=True)
    except Exception as exc:
        st.error(f"Falha ao consultar o financeiro: {exc}")

# ------------------------------------------------------------------ Últimas vendas e reposição
esquerda, direita = st.columns(2)

with esquerda:
    st.subheader("Últimas vendas" if gestao else "Minhas últimas vendas")
    try:
        ultimas = vendas_service.listar_vendas(limite=5, usuario_id=somente_do_usuario)
        if not ultimas:
            st.info("Nenhuma venda registrada ainda.")
        else:
            st.dataframe(
                pd.DataFrame(
                    [
                        {
                            "Data": fmt_datahora(v["data_venda"]),
                            "Cliente": v["cliente"] or "Consumidor final",
                            "Total": fmt_brl(v["valor_total"]),
                        }
                        for v in ultimas
                    ]
                ),
                hide_index=True,
                width="stretch",
            )
    except Exception as exc:
        st.error(f"Falha ao consultar as vendas: {exc}")

with direita:
    st.subheader("Reposição de estoque")
    try:
        alertas = estoque_service.alertas_reposicao(limite=5)
        if alertas["total"] == 0:
            st.success("Nenhum SKU abaixo do estoque mínimo.")
        else:
            st.dataframe(
                pd.DataFrame(
                    [
                        {
                            "Produto": f"{a['produto']} {a['tamanho']} {a['cor']}",
                            "Estoque": a["estoque_atual"],
                            "Mínimo": a["estoque_minimo"],
                        }
                        for a in alertas["itens"]
                    ]
                ),
                hide_index=True,
                width="stretch",
            )
            restantes = alertas["total"] - len(alertas["itens"])
            st.caption(
                f"{alertas['total']} SKU(s) com estoque igual ou abaixo do mínimo"
                + (f"; exibindo os {len(alertas['itens'])} mais críticos." if restantes > 0 else ".")
            )
    except Exception as exc:
        st.error(f"Falha ao consultar o estoque: {exc}")

# ------------------------------------------------------------------ Situação do sistema (somente administradores)
if perfil == "ADMIN":
    st.divider()
    st.subheader("Situação do sistema")
    try:
        versao = fetch_one("SELECT version() AS v")["v"].split(",")[0]
        contagens = fetch_one(
            """
            SELECT (SELECT count(*) FROM usuarios)      AS usuarios,
                   (SELECT count(*) FROM produtos)      AS produtos,
                   (SELECT count(*) FROM clientes)      AS clientes,
                   (SELECT count(*) FROM fornecedores)  AS fornecedores
            """
        )
        st.success(f"Banco de dados conectado ({versao}).")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Usuários", contagens["usuarios"])
        c2.metric("Produtos", contagens["produtos"])
        c3.metric("Clientes", contagens["clientes"])
        c4.metric("Fornecedores", contagens["fornecedores"])
    except Exception as exc:
        st.error(f"Falha ao consultar o banco: {exc}")
