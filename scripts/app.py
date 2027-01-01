"""
Painel interativo com filtros de Ano e Código do item.

    streamlit run app.py
"""

import streamlit as st

from graficos import (
    formatar_moeda,
    formatar_numero,
    grafico_curva_abc,
    grafico_mapa,
    grafico_pedidos,
    grafico_receita_custo,
)
from indicadores import calcular_indicadores, carregar_pedidos

TODOS = "Todos"


@st.cache_data
def obter_pedidos():
    """Lê a planilha uma vez e reaproveita nas interações."""
    return carregar_pedidos()


def filtrar_pedidos(df, ano, itens):
    """Aplica os filtros. O ano é o da data de faturamento."""
    if ano != TODOS:
        df = df[df["data_faturamento"].dt.year == ano]
    if itens:
        df = df[df["id_item"].isin(itens)]
    return df


def exibir_cartoes(cartoes):
    """Mostra os cartões em duas linhas de três."""
    valores = [
        ("Receita líquida", formatar_moeda(cartoes["receita_liquida"])),
        ("Custo total", formatar_moeda(cartoes["custo_total"])),
        ("Pedidos", formatar_numero(cartoes["pedidos"])),
        ("Lead time médio (dias)", formatar_numero(cartoes["lead_time_medio"], 1)),
        ("Ticket médio", formatar_moeda(cartoes["ticket_medio"])),
        ("Taxa de recompra", f"{formatar_numero(cartoes['taxa_recompra'], 2)}%"),
    ]
    colunas = st.columns(3) + st.columns(3)
    for coluna, (nome, valor) in zip(colunas, valores):
        coluna.metric(nome, valor, border=True)


def main():
    st.set_page_config(page_title="Performance Comercial", layout="wide")
    st.title("Performance Comercial & KPI de Vendas")

    df = obter_pedidos()

    anos = sorted(df["data_faturamento"].dt.year.dropna().astype(int).unique())
    ano = st.sidebar.selectbox("Ano", [TODOS, *anos])
    itens = st.sidebar.multiselect(
        "Código Item", sorted(df["id_item"].dropna().unique()),
        placeholder="Todos",
    )

    filtrado = filtrar_pedidos(df, ano, itens)
    if filtrado.empty:
        st.warning("Não há pedidos para os filtros escolhidos.")
        return

    indicadores = calcular_indicadores(filtrado)
    anual = indicadores["resumo_anual"]
    mensal = indicadores["resumo_mensal"]
    if ano != TODOS:
        # Descarta meses de outros anos, criados pela data do pedido
        mensal = mensal[mensal["mes"].dt.year == ano]

    exibir_cartoes(indicadores["cartoes"])

    esquerda, direita = st.columns(2)
    esquerda.plotly_chart(
        grafico_receita_custo(anual, "ano_faturamento",
                              "Receita e custo por ano", "barra")
    )
    direita.plotly_chart(grafico_pedidos(anual))
    esquerda.plotly_chart(
        grafico_receita_custo(mensal, "mes", "Receita e custo por mês", "linha")
    )
    direita.plotly_chart(grafico_mapa(indicadores["receita_por_pais"]))
    esquerda.plotly_chart(grafico_curva_abc(indicadores["curva_abc"]))


if __name__ == "__main__":
    main()