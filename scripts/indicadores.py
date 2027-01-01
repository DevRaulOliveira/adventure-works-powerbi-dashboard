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
    , 'Desconto %': 'desconto'
    , 'Frete': 'frete'
    , 'Prazo': 'prazo'
    , 'Envio': 'envio'
    , 'Receita bruta': 'receita_bruta'
    , 'Desconto R$': 'desconto'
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

total_receita_liq = calcular_total(df_pedidos,"receita_liquida")

total_custo = calcular_total(df_pedidos,'custo_total')

total_pedidos = contagem_unicos(df_pedidos,'pedido')

med_ticket = round(media(df_pedidos,'lead_time'))

med_lead_time = round(calcular_total(df_indicadoresanuais,'indice_lead_time')/contagem(df_indicadoresanuais,'indice_lead_time'))

med_taxa_recompra = round(calcular_total(df_indicadoresanuais,'indice_recompra')/contagem(df_indicadoresanuais,'indice_recompra'),5)

margem_bruta = calcular_total(df_pedidos, 'receita_bruta')-calcular_total(df_pedidos, 'custo_total')

indice_margem_bruta = round((margem_bruta/ calcular_total(df_pedidos, 'receita_bruta')* 100), 4)

# venda_por_item = contagem_unicos_por_grupo(df_pedidos,'id_item','quantidade')


print(indice_margem_bruta)


'''

med_ticket = round(float(ticket_medio.sum())/(ticket_medio.count()), 2)


vendas_por_item = pedido.groupby(item).nunique()

indice_margem = round(((margem_bruta/receita_bruta.sum()) * 100),2)


# Crescimento mensal receita liquida & Custo total
cresc_mensal_receita_liquida = (
    df_pedidos.groupby(dat_fat.dt.to_period("M"))
    ["Receita líquida"]
    .sum()
    .asfreq("M", fill_value=0)
    .pct_change() * 100
)

cresc_mensal_custo_total = (
    df_pedidos.groupby([dat_fat.dt.to_period("M")])["Custo total"]
    .sum()
    .asfreq("M", fill_value=0)
    .pct_change() * 100
)

# Crecimento mensal pedidos
evolucao_mensal_pedidos = (
    df_pedidos.groupby(dat_ped.dt.to_period("M"))
    [["Pedido"]]
    .nunique()
    .asfreq("M", fill_value=0)
    .pct_change() * 100
)

cresc_mensal_saida_produto = (
    df_pedidos.groupby([dat_ped.dt.to_period("M"), "Cód. Item"])["Quantidade"]
    .sum()
    .unstack(fill_value=0)
    .asfreq("M", fill_value=0)
)

monitoramento_curva_abc = ( #Representativade por item na receita líquida
    df_pedidos.groupby("Cód. Item")["Receita líquida"]
    .sum()
    .sort_values(ascending=False)
    .to_frame("Receita líquida")

)

monitoramento_curva_abc["% Acumulado"] = (
    monitoramento_curva_abc["Receita líquida"].cumsum() / monitoramento_curva_abc["Receita líquida"].sum() * 100
)

monitoramento_curva_abc["Classe"] = pd.cut(
    monitoramento_curva_abc["% Acumulado"],
    bins=[0, 80, 95, float("inf")],
    labels=["A", "B", "C"],
)


'''



