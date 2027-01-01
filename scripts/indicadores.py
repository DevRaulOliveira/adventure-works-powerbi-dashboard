import pandas as pd
from caminhos import DADOS_BRUTOS as db

dados = db / "vendas_adventure_works.xlsx"

df_indicadoresanuais = pd.read_excel(dados, sheet_name = "fIndicadoresAno")

df_pedidos = pd.read_excel(dados, sheet_name = "fPedidos")

colunas_pedidos ={
    'Pedido': 'pedido'
    , 'ID Cliente': 'id_cliente'
    , 'Data Pedido': 'data_pedido'
    , 'Data Faturamento': 'data_faturamento'
    , 'Cód. Item': 'id_item'
    , 'Quantidade': 'quantidade'
    , 'Pais': 'pais'
    , 'Ano': 'ano'
    , 'Preço unit.': 'preco_unitario'
    , 'Custo unit.': 'custo_unitario'
    , 'Desconto %': 'indice_desconto'
    , 'Frete': 'frete'
    , 'Prazo': 'prazo'
    , 'Envio': 'envio'
    , 'Receita bruta': 'receita_bruta'
    , 'Desconto R$': 'valor_desconto'
    , 'Receita líquida': 'receita_liquida'
    , 'Custo total': 'custo_total'
    , 'Dias até envio': 'lead_time'
    , 'Prazo vencido': 'prazo_vencido'
    , 'No prazo': 'no_prazo'}

df_pedidos = df_pedidos.rename(columns=colunas_pedidos)

colunas_indicadores_ano = {
'Ano': 'ano'
, 'Receita líquida (R$)': 'receita_liquida'
, 'Crescimento da receita': 'indice_crescimento_receita'
, 'Margem bruta %': 'indice_margem_bruta'
, 'Pedidos': 'pedido'
, 'Ticket médio (R$)': 'ticket_medio'
, 'Entrega no prazo %': 'indice_entrega_no_prazo'
, 'Tempo médio até o envio (dias)': 'indice_lead_time'
, 'Desconto médio ponderado': 'indice_desconto_medio_ponderado'
, 'Clientes ativos': 'total_clientes_ativos'
, 'Taxa de recompra': 'indice_recompra'
, 'Concentração Top 10 produtos':'indice_top_10_produtos'
, 'Itens por pedido': 'indice_media_produto_pedido'
, 'Frete sobre receita': 'indice_frete_sobre_receita'
} 

df_indicadoresanuais = df_indicadoresanuais.rename(columns=colunas_indicadores_ano)


# Tratamento data
dt_faturamento= df_pedidos["data_faturamento"]
dt_faturamento = pd.to_datetime(
    dt_faturamento, unit='D', origin='1899-12-30'
)

dt_pedido=df_pedidos['data_pedido']
dt_pedido=pd.to_datetime(
    dt_pedido, unit='D', origin='1899-12-30'
)


def calcular_total(df,coluna):
    return df[coluna].sum()

def contagem(df, coluna):
    return df[coluna].count()

def contagem_unicos(df,coluna):
    return df[coluna].nunique()

def contagem_unicos_por_grupo(df, grupo, coluna):
    return df.groupby(grupo)[coluna].nunique()


def media(df, coluna):
    return (df[coluna].sum())/(df[coluna].count())

def agrupa_dados(df, grupo, coluna_valor):
    return df.groupby(grupo)[coluna_valor]

def total_por_periodo(df, grupo, coluna_valor):
    return df.groupby(grupo.to_period("M"))[coluna_valor].sum()

def total_acumulado(coluna_valor):
    return coluna_valor.cumsum() / coluna_valor.sum() * 100

def crescimento_mensal(total_mensal):
    return total_mensal.pct_change() * 100


# Indicadores de valor

total_receita_liq = calcular_total(df_pedidos,"receita_liquida")

total_custo = calcular_total(df_pedidos,'custo_total')

total_pedidos = contagem_unicos(df_pedidos,'pedido')

med_ticket = round(calcular_total(df_indicadoresanuais, 'ticket_medio')/contagem(df_indicadoresanuais, 'ticket_medio'),2) # Revisar

med_lead_time = round(calcular_total(df_indicadoresanuais,'indice_lead_time')/contagem(df_indicadoresanuais,'indice_lead_time'))

med_taxa_recompra = round(calcular_total(df_indicadoresanuais,'indice_recompra')/contagem(df_indicadoresanuais,'indice_recompra'),5)

margem_bruta = calcular_total(df_pedidos, 'receita_bruta')-calcular_total(df_pedidos, 'custo_total')

indice_margem_bruta = round((margem_bruta/ calcular_total(df_pedidos, 'receita_bruta')* 100), 4)





# Dados tabelados

# 1 - Variedade de itens vendidos mês a mês.
vendas_item_dif_periodo = contagem_unicos_por_grupo(df_pedidos, dt_pedido, 'id_item') #Variedade de itens vendidos por dia

# 2 - Quantidade de produtos vendidos mensalmente
quantidade_venda_mensal = total_por_periodo(df_pedidos, dt_pedido, 'quantidade')

 # 3 - Tabela de evolução de parâmetros com base no mês anterior, utilizando como referencia a data de faturamento
evo_mensal_dados = ['receita_liquida', 'custo_total', 'receita_bruta', 'pedido']

evo_mensal = ( # Utilizando como referencia a data de faturamento
    total_por_periodo(df_pedidos, dt_faturamento, evo_mensal_dados)
    .resample("M")
    .pct_change() * 100
)

# 4 - Curva ABC com definição de itens em suas respectivas faixas

curva_abc = ( # 1- Fundação uma linha por item de forma ordenada
    agrupa_dados(df_pedidos, 'id_item', 'receita_liquida')
    .sum()
    .sort_values(ascending=False)
    .to_frame('receita_liquida')
)

# 4.1. Etapa que gera o valor acumulado com base no anterior, usando como referencia a tabela
curva_abc['% acumulado'] = total_acumulado(curva_abc['receita_liquida'])

# 4.2. Classificação dos itens com base no valor acumulado
curva_abc['classe'] = pd.cut(
    curva_abc['% acumulado'],
    bins=[0, 80, 95, float('inf')]
    , labels=['A','B', 'C']
)

print(curva_abc)