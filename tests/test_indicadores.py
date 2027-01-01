import numpy as np
import pandas as pd
import pytest

from indicadores import (
    calcular_cartoes,
    calcular_taxa_recompra,
    converter_data,
    crescimento_mensal,
    gerar_curva_abc,
    gerar_receita_por_pais,
    gerar_resumo_anual,
    gerar_resumo_mensal,
)


@pytest.fixture
def pedidos():
    """Três pedidos e dois clientes. O pedido P1 tem dois itens."""
    return pd.DataFrame(
        {
            "pedido": ["P1", "P1", "P2", "P3"],
            "id_cliente": [1, 1, 1, 2],
            "id_item": ["A", "B", "A", "C"],
            "pais": ["Brasil", "Brasil", "Brasil", "Canadá"],
            "data_pedido": pd.to_datetime(
                ["2024-01-05", "2024-01-05", "2024-03-10", "2025-01-15"]
            ),
            "data_faturamento": pd.to_datetime(
                ["2024-01-08", "2024-01-08", "2024-03-12", "2025-01-20"]
            ),
            "quantidade": [1, 2, 3, 4],
            "receita_bruta": [100.0, 200.0, 300.0, 400.0],
            "receita_liquida": [90.0, 180.0, 270.0, 360.0],
            "custo_total": [50.0, 100.0, 150.0, 200.0],
            "lead_time": [3, 3, 2, 5],
        }
    )


def test_cartoes(pedidos):
    cartoes = calcular_cartoes(pedidos)

    assert cartoes["receita_liquida"] == pytest.approx(900)
    assert cartoes["custo_total"] == pytest.approx(500)
    assert cartoes["pedidos"] == 3
    assert cartoes["ticket_medio"] == pytest.approx(300)  # 900 / 3
    assert cartoes["lead_time_medio"] == pytest.approx(3.25)  # média por linha
    # A margem usa a receita BRUTA: 1000 - 500
    assert cartoes["margem_bruta"] == pytest.approx(500)
    assert cartoes["margem_bruta_pct"] == pytest.approx(50)


def test_cartoes_sem_pedidos(pedidos):
    cartoes = calcular_cartoes(pedidos.iloc[0:0])

    assert cartoes["ticket_medio"] == 0
    assert cartoes["margem_bruta_pct"] == 0


def test_taxa_recompra(pedidos):
    # Só o cliente 1 tem mais de um pedido: 1 de 2
    assert calcular_taxa_recompra(pedidos) == pytest.approx(50)


def test_varios_itens_nao_contam_como_recompra(pedidos):
    so_p1 = pedidos[pedidos["pedido"] == "P1"]
    assert calcular_taxa_recompra(so_p1) == 0


def test_crescimento_mensal_com_mes_anterior_zero():
    resultado = crescimento_mensal(pd.Series([100.0, 0.0, 50.0]))

    assert np.isnan(resultado.iloc[0])
    assert resultado.iloc[1] == pytest.approx(-100)
    assert np.isnan(resultado.iloc[2])


def test_resumo_mensal_preenche_meses_sem_venda(pedidos):
    resumo = gerar_resumo_mensal(pedidos).set_index("mes")

    assert len(resumo) == 13  # jan/2024 a jan/2025
    assert resumo.loc["2024-01-01", "receita_liquida"] == pytest.approx(270)
    assert resumo.loc["2024-01-01", "pedidos"] == 1
    assert resumo.loc["2024-01-01", "itens_distintos"] == 2
    assert resumo.loc["2024-02-01", "receita_liquida"] == 0


def test_resumo_anual(pedidos):
    resumo = gerar_resumo_anual(pedidos).set_index("ano_faturamento")

    assert resumo.loc[2024, "receita_liquida"] == pytest.approx(540)
    assert resumo.loc[2024, "pedidos"] == 2
    assert resumo.loc[2025, "custo_total"] == pytest.approx(200)


def test_receita_por_pais_em_ordem_decrescente(pedidos):
    resultado = gerar_receita_por_pais(pedidos)

    assert resultado["pais"].tolist() == ["Brasil", "Canadá"]
    assert resultado["receita_liquida"].tolist() == pytest.approx([540, 360])


def test_curva_abc_nos_limites():
    df = pd.DataFrame(
        {"id_item": ["x", "y", "z"], "receita_liquida": [5.0, 80.0, 15.0]}
    )
    curva = gerar_curva_abc(df)

    assert curva["id_item"].tolist() == ["y", "z", "x"]
    assert curva["classe"].tolist() == ["A", "B", "C"]  # 80%, 95%, 100%


def test_converter_data_serial_do_excel():
    resultado = converter_data(pd.Series([45292]))
    assert resultado.iloc[0] == pd.Timestamp("2024-01-01")