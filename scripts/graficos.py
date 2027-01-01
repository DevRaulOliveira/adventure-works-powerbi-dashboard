"""
Gera o painel comercial (cartões e gráficos) em um arquivo HTML.

    python graficos.py
"""

import unicodedata
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

from indicadores import calcular_indicadores, carregar_pedidos

ARQUIVO_SAIDA = Path("painel_vendas.html")

AZUL = "#2a78d6"
LARANJA = "#eb6834"
ESCALA_AZUL = ["#cde2fb", "#2a78d6", "#0d366b"]

# Nome do país (sem acento, minúsculo) -> código ISO-3 usado pelo mapa
CODIGOS_PAIS = {
    "argentina": "ARG", "bolivia": "BOL", "brasil": "BRA", "brazil": "BRA",
    "chile": "CHL", "colombia": "COL", "equador": "ECU", "ecuador": "ECU",
    "paraguai": "PRY", "paraguay": "PRY", "peru": "PER",
    "uruguai": "URY", "uruguay": "URY", "venezuela": "VEN",
}


# ---------------------------------------------------------------------------
# Formatação
# ---------------------------------------------------------------------------
def formatar_numero(valor, casas=0):
    """Formata no padrão brasileiro: 1.234,56."""
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "_").replace(".", ",").replace("_", ".")


def formatar_moeda(valor):
    """Abrevia valores a partir de um milhão."""
    if abs(valor) >= 1_000_000:
        return f"R$ {formatar_numero(valor / 1_000_000, 2)} Mi"
    return f"R$ {formatar_numero(valor, 2)}"


def padronizar_layout(figura, titulo):
    """Aplica o mesmo visual a todos os gráficos."""
    figura.update_layout(
        title=titulo,
        template="plotly_white",
        separators=",.",
        font={"family": "system-ui, sans-serif", "color": "#0b0b0b"},
        margin={"l": 60, "r": 20, "t": 70, "b": 40},
        legend={"orientation": "h", "y": 1.08, "x": 0},
    )
    return figura


# ---------------------------------------------------------------------------
# Cartões
# ---------------------------------------------------------------------------
def gerar_cartoes(cartoes):
    """Monta os cartões em HTML."""
    itens = {
        "Receita líquida": formatar_moeda(cartoes["receita_liquida"]),
        "Custo total": formatar_moeda(cartoes["custo_total"]),
        "Pedidos": formatar_numero(cartoes["pedidos"]),
        "Lead time médio (dias)": formatar_numero(cartoes["lead_time_medio"], 1),
        "Ticket médio": formatar_moeda(cartoes["ticket_medio"]),
        "Taxa de recompra": f"{formatar_numero(cartoes['taxa_recompra'], 2)}%",
    }
    blocos = "".join(
        f'<div class="cartao"><span>{nome}</span><strong>{valor}</strong></div>'
        for nome, valor in itens.items()
    )
    return f'<section class="cartoes">{blocos}</section>'


# ---------------------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------------------
def grafico_receita_custo(df, coluna_x, titulo, tipo):
    """Receita e custo no mesmo eixo, em barras ou linhas."""
    figura = go.Figure()
    series = [
        ("receita_liquida", "Receita líquida", AZUL),
        ("custo_total", "Custo total", LARANJA),
    ]
    for coluna, nome, cor in series:
        if tipo == "barra":
            traco = go.Bar(x=df[coluna_x], y=df[coluna], name=nome,
                           marker_color=cor)
        else:
            traco = go.Scatter(x=df[coluna_x], y=df[coluna], name=nome,
                               mode="lines", line={"color": cor, "width": 2})
        traco.hovertemplate = "R$ %{y:,.2f}"
        figura.add_trace(traco)

    figura.update_layout(hovermode="x unified", bargap=0.3, bargroupgap=0.05)
    figura.update_yaxes(tickprefix="R$ ")
    if tipo == "barra":
        figura.update_xaxes(type="category")  # anos sem valores intermediários
    return padronizar_layout(figura, titulo)


def grafico_pedidos(resumo_anual):
    """Pedidos em gráfico próprio, para não misturar escalas."""
    figura = go.Figure(go.Bar(
        x=resumo_anual["ano_faturamento"], y=resumo_anual["pedidos"],
        marker_color=AZUL, text=resumo_anual["pedidos"],
        textposition="outside", hovertemplate="%{x}: %{y} pedidos<extra></extra>",
    ))
    figura.update_xaxes(type="category")
    return padronizar_layout(figura, "Pedidos por ano")


def grafico_mapa(receita_por_pais):
    """Mapa de calor da receita por país."""
    nomes = receita_por_pais["pais"].map(
        lambda nome: unicodedata.normalize("NFKD", str(nome))
        .encode("ascii", "ignore").decode().strip().lower()
    )
    codigos = nomes.map(CODIGOS_PAIS)

    fora = receita_por_pais.loc[codigos.isna(), "pais"].tolist()
    if fora:
        print(f"Aviso: países sem código no mapa: {fora}")

    figura = go.Figure(go.Choropleth(
        locations=codigos, z=receita_por_pais["receita_liquida"],
        text=receita_por_pais["pais"], colorscale=ESCALA_AZUL,
        colorbar={"title": "R$"},
        hovertemplate="%{text}: R$ %{z:,.2f}<extra></extra>",
    ))
    figura.update_geos(scope="south america", showcountries=True)
    return padronizar_layout(figura, "Receita líquida por país")


def grafico_curva_abc(curva):
    """Participação de cada classe na receita e quantidade de itens."""
    classes = (
        curva.groupby("classe", observed=False)["receita_liquida"]
        .agg(["sum", "count"])
    )
    participacao = classes["sum"] / classes["sum"].sum() * 100
    rotulos = [
        f"{formatar_numero(p, 1)}% ({n} itens)"
        for p, n in zip(participacao, classes["count"])
    ]
    figura = go.Figure(go.Bar(
        x=classes.index.astype(str), y=participacao, marker_color=AZUL,
        text=rotulos, textposition="outside", cliponaxis=False,
        hovertemplate="Classe %{x}: %{text}<extra></extra>",
    ))
    figura.update_yaxes(ticksuffix="%", range=[0, 100])
    return padronizar_layout(figura, "Curva ABC: participação na receita")


# ---------------------------------------------------------------------------
# Montagem do painel
# ---------------------------------------------------------------------------
def montar_painel(indicadores, caminho=ARQUIVO_SAIDA):
    """Junta cartões e gráficos em um único HTML."""
    anual = indicadores["resumo_anual"]
    figuras = [
        grafico_receita_custo(anual, "ano_faturamento",
                              "Receita e custo por ano", "barra"),
        grafico_pedidos(anual),
        grafico_receita_custo(indicadores["resumo_mensal"], "mes",
                              "Receita e custo por mês", "linha"),
        grafico_mapa(indicadores["receita_por_pais"]),
        grafico_curva_abc(indicadores["curva_abc"]),
    ]
    # A biblioteca é incluída uma única vez, no primeiro gráfico
    graficos = "".join(
        '<div class="grafico">'
        + figura.to_html(full_html=False, include_plotlyjs=(posicao == 0),
                         config={"responsive": True})
        + "</div>"
        for posicao, figura in enumerate(figuras)
    )
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Performance Comercial</title>
<style>
  body {{ font-family: system-ui, sans-serif; background: #f4f4f2;
         color: #0b0b0b; margin: 24px; }}
  .cartoes, .graficos {{ display: grid; gap: 16px; margin-bottom: 16px; }}
  .cartoes {{ grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); }}
  .graficos {{ grid-template-columns: repeat(auto-fit, minmax(480px, 1fr)); }}
  .cartao, .grafico {{ background: #fff; border-radius: 8px; padding: 16px;
                      min-width: 0; }}
  .cartao span {{ display: block; color: #52514e; }}
  .cartao strong {{ font-size: 1.8rem; }}
  @media (max-width: 560px) {{ .graficos {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<h1>Performance Comercial &amp; KPI de Vendas</h1>
{gerar_cartoes(indicadores["cartoes"])}
<section class="graficos">{graficos}</section>
</body>
</html>"""
    caminho.write_text(html, encoding="utf-8")
    return caminho


def main():
    caminho = montar_painel(calcular_indicadores(carregar_pedidos()))
    print(f"Painel gerado em: {caminho.resolve()}")


if __name__ == "__main__":
    main()