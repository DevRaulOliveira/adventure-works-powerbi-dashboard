import pandas as pd
from caminhos import DADOS_BRUTOS, DADOS_PROCESSADOS

# Contagem de registros de todas as abas e identificação dos dados

DADOS_PROCESSADOS.mkdir(parents=True, exist_ok=True)

abas = pd.read_excel(DADOS_BRUTOS / "vendas_adventure_works.xlsx", sheet_name=None)

for nome, tabela in abas.items():
    print(f"\n{nome}: {len(tabela)} linhas")
    print(list(tabela.columns))

