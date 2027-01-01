"""
Indicadores comerciais da Adventure Works.

Uso na etapa de gráficos:

    from indicadores import carregar_pedidos, calcular_indicadores

    indicadores = calcular_indicadores(carregar_pedidos())
    indicadores["resumo_anual"]
"""

import numpy as np
import pandas as pd

from caminhos import DADOS_BRUTOS

# ---------------------------------------------------------------------------
# Configurações
# ---------------------------------------------------------------------------
ARQUIVO_VENDAS = DADOS_BRUTOS / "vendas_adventure_works.xlsx"
ABA_PEDIDOS = "fPedidos"

COLUNAS_PEDIDOS = {
    "Pedido": "pedido",
    "ID Cliente": "id_cliente",
    "Data Pedido": "data_pedido",
    "Data Faturamento": "data_faturamento",
    "Cód. Item": "id_item",
    "Quantidade": "quantidade",
    "Pais": "pais",
    "Ano": "ano",
    "Preço unit.": "preco_unitario",
    "Custo unit.": "custo_unitario",
    "Desconto %": "indice_desconto",
    "Frete": "frete",
    "Prazo": "prazo",
    "Envio": "envio",
    "Receita bruta": "receita_bruta",
    "Desconto R$": "valor_desconto",
    "Receita líquida": "receita_liquida",
    "Custo total": "custo_total",
    "Dias até envio": "lead_time",
    "Prazo vencido": "prazo_vencido",
    "No prazo": "no_prazo",
}

COLUNAS_DATA = ["data_pedido", "data_faturamento"]

# Base da margem bruta. Confirme a regra com o negócio.
COLUNA_BASE_MARGEM = "receita_bruta"

# Limites (% acumulado) das classes A e B; o restante é C
LIMITE_A = 80
LIMITE_B = 95


# ---------------------------------------------------------------------------
# Leitura e tratamento
# ---------------------------------------------------------------------------
def converter_data(coluna):
    """Converte datas, inclusive no formato serial do Excel."""
    if pd.api.types.is_numeric_dtype(coluna):
        return pd.to_datetime(coluna, unit="D", origin="1899-12-30")
    return pd.to_datetime(coluna)


def carregar_pedidos(caminho=ARQUIVO_VENDAS):
    """Lê a aba de pedidos, padroniza as colunas e converte as datas."""
    df = pd.read_excel(caminho, sheet_name=ABA_PEDIDOS)
    df = df.rename(columns=COLUNAS_PEDIDOS)

    for coluna in COLUNAS_DATA:
        df[coluna] = converter_data(df[coluna])

    return df


# ---------------------------------------------------------------------------
# Funções auxiliares
# ---------------------------------------------------------------------------
def agrupa_dados(df, grupo, colunas):
    """Agrupa por um critério e seleciona as colunas a calcular."""
    return df.groupby(grupo)[colunas]


def total_acumulado(valores):
    """Percentual acumulado sobre o total."""
    return valores.cumsum() / valores.sum() * 100


def crescimento_mensal(totais):
    """
    Variação percentual sobre o mês anterior.

    Quando o mês anterior é zero, o resultado fica vazio (NaN).
    """
    return (totais.pct_change() * 100).replace([np.inf, -np.inf], np.nan)


# ---------------------------------------------------------------------------
# Indicadores gerais (cartões)
# ---------------------------------------------------------------------------
def calcular_taxa_recompra(df):
    """Percentual de clientes com mais de um pedido."""
    pedidos_por_cliente = agrupa_dados(df, "id_cliente", "pedido").nunique()
    return (pedidos_por_cliente > 1).mean() * 100


def calcular_cartoes(df):
    """Indicadores consolidados do conjunto de pedidos recebido."""
    receita = df["receita_liquida"].sum()
    pedidos = df["pedido"].nunique()
    base_margem = df[COLUNA_BASE_MARGEM].sum()
    custo = df["custo_total"].sum()

    return {
        "receita_liquida": receita,
        "custo_total": custo,
        "pedidos": pedidos,
        "ticket_medio": receita / pedidos if pedidos else 0.0,
        "lead_time_medio": df["lead_time"].mean(),
        "taxa_recompra": calcular_taxa_recompra(df),
        "margem_bruta": base_margem - custo,
        "margem_bruta_pct": (
            (base_margem - custo) / base_margem * 100 if base_margem else 0.0
        ),
    }


# ---------------------------------------------------------------------------
# Tabelas para os gráficos
# ---------------------------------------------------------------------------
def gerar_resumo_mensal(df):
    """
    Totais e crescimento por mês.

    Valores e pedidos usam a data de faturamento; quantidade e variedade
    de itens usam a data do pedido.
    """
    faturado = df.resample("MS", on="data_faturamento").agg(
        {
            "receita_liquida": "sum",
            "receita_bruta": "sum",
            "custo_total": "sum",
            "pedido": "nunique",
        }
    )
    pedido = df.resample("MS", on="data_pedido").agg(
        {"quantidade": "sum", "id_item": "nunique"}
    )

    totais = (
        pd.concat([faturado, pedido], axis=1)
        .sort_index()
        .asfreq("MS")
        .fillna(0)
        .rename(columns={"pedido": "pedidos", "id_item": "itens_distintos"})
    )

    resumo = pd.concat(
        [totais, crescimento_mensal(totais).add_prefix("cresc_")], axis=1
    )
    return resumo.rename_axis("mes").reset_index()


def gerar_resumo_anual(df):
    """Receita, custo e pedidos por ano de faturamento."""
    ano = df["data_faturamento"].dt.year.rename("ano_faturamento")

    return df.groupby(ano).agg(
        receita_liquida=("receita_liquida", "sum"),
        custo_total=("custo_total", "sum"),
        pedidos=("pedido", "nunique"),
    ).reset_index()


def gerar_receita_por_pais(df):
    """Receita líquida por país, da maior para a menor."""
    return (
        agrupa_dados(df, "pais", "receita_liquida")
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )


def gerar_curva_abc(df):
    """Classifica os itens em A, B ou C conforme a receita líquida."""
    curva = (
        agrupa_dados(df, "id_item", "receita_liquida")
        .sum()
        .sort_values(ascending=False)
        .to_frame()
    )
    curva["pct_acumulado"] = total_acumulado(curva["receita_liquida"])
    curva["classe"] = pd.cut(
        curva["pct_acumulado"],
        bins=[0, LIMITE_A, LIMITE_B, float("inf")],
        labels=["A", "B", "C"],
    )
    return curva.reset_index()


def calcular_indicadores(df):
    """Reúne todos os indicadores em um único dicionário."""
    return {
        "cartoes": calcular_cartoes(df),
        "resumo_mensal": gerar_resumo_mensal(df),
        "resumo_anual": gerar_resumo_anual(df),
        "receita_por_pais": gerar_receita_por_pais(df),
        "curva_abc": gerar_curva_abc(df),
    }


# ---------------------------------------------------------------------------
# Execução direta: conferência dos resultados
# ---------------------------------------------------------------------------
def main():
    indicadores = calcular_indicadores(carregar_pedidos())

    for nome, resultado in indicadores.items():
        print(f"\n=== {nome} ===")
        if isinstance(resultado, dict):
            for chave, valor in resultado.items():
                print(f"{chave}: {valor:,.2f}")
        else:
            print(resultado.head(12).to_string(index=False))


if __name__ == "__main__":
    main()