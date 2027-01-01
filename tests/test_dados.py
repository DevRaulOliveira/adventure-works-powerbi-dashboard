import pandas as pd

from caminhos import ARQUIVO_VENDAS

def test_arquivo_existe():
    assert ARQUIVO_VENDAS.is_file()

def test_arquivo_vazio():
    assert not pd.read_excel(ARQUIVO_VENDAS).empty