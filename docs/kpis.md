# Vendas: indicadores (KPIs)
 
Versão 2, de 01/01/2027, baseada em `scripts/indicadores.py` e `scripts/painel.py`. Colunas e regras (RN) estão no [dicionário de dados](dicionario-de-dados.md).
 
> **Atenção:** os valores financeiros e de entrega são fictícios (sintéticos ou mistos). Não servem para decisão (RN13).
 
## Cartões do painel web
 
| Indicador | Cálculo | Data usada nos filtros | Origem |
| --- | --- | --- | --- |
| Receita líquida | Soma da receita líquida | Faturamento | Misto |
| Custo total | Soma do custo total | Faturamento | Misto |
| Pedidos | Quantidade de pedidos | Faturamento | Real |
| Ticket médio | Receita líquida ÷ pedidos | Faturamento | Misto |
| Tempo médio até o envio | Média de dias entre pedido e envio | Pedido | Misto |
| Taxa de recompra | % de clientes com mais de um pedido no recorte | Pedido | Real |
 
## Gráficos do painel web
 
Todos usam a data de faturamento.
 
| Gráfico | Conteúdo |
| --- | --- |
| Receita e custo por ano | Totais anuais |
| Pedidos por ano | Quantidade de pedidos |
| Receita e custo por mês | Por mês; com Ano e Mês escolhidos, por dia |
| Receita líquida por país | Mapa |
| Curva ABC | Participação das classes e quantidade de itens. A: até 80%; B: acima de 80% até 95%; C: acima de 95% |
 
## Filtros
 
Ano, Mês, País e Código do item (busca por trecho). Ano e Mês valem sobre a data de cada indicador (RN02). Sem dados no recorte, o painel avisa.
 
## Cálculos em `indicadores.py` fora do painel
 
| Saída | Conteúdo |
| --- | --- |
| `margem_bruta`, `margem_bruta_pct` | Receita **bruta** − custo; percentual sobre a receita bruta |
| `resumo_mensal` | Inclui quantidade e itens distintos (data do pedido) e variação sobre o mês anterior |
 
O `painel.py` refaz os cálculos em JavaScript. Ao mudar uma regra no `indicadores.py`, mude também no painel.
 
## Divergências entre o código e as regras
 
| Tema | Regra documentada | O que o código faz |
| --- | --- | --- |
| Margem bruta (RN06) | Sobre a receita líquida | Sobre a receita bruta (40,3% contra 37,7%) |
| Ano incompleto (RN03) | Comparar os mesmos meses | Não há essa comparação |
| Crescimento da receita | Anual | Mensal |
 
## Diferenças em relação ao Power BI
 
| Tema | Painel web | Power BI |
| --- | --- | --- |
| Valores por ano | Data de faturamento | Os valores observados correspondem à data do pedido |
| Taxa de recompra sem filtro | 100% (período inteiro) | 98,11%, igual à média das taxas anuais pela data do pedido |
 
## Previstos e ainda ausentes no painel
 
| Indicador | Fórmula prevista | Origem |
| --- | --- | --- |
| Crescimento da receita | (Atual − anterior) ÷ anterior | Misto |
| Margem bruta % | (Receita líquida − custo) ÷ receita líquida | Misto |
| Entrega no prazo % | Enviados no prazo ÷ pedidos com prazo vencido | Sintético |
| Desconto médio ponderado | Descontos ÷ receita bruta | Misto |
| Clientes ativos | Clientes distintos com pedido | Real |
| Concentração Top 10 | Receita dos 10 maiores itens ÷ receita total | Misto |
| Itens por pedido | Unidades ÷ pedidos | Real |
| Frete sobre receita | Frete ÷ receita líquida | Misto |
 
## Valores de referência
 
Período completo (2010 a 2017), conferidos com a planilha atual.
 
| Indicador | Valor |
| --- | --- |
| Receita líquida | R$ 2.842.797 |
| Custo total | R$ 1.772.007 |
| Crescimento da receita, 2016 sobre 2015 (data do pedido) | +44,3% |
| Margem bruta % (sobre a receita líquida) | 37,7% |
| Pedidos | 4.995 |
| Ticket médio | R$ 569,13 |
| Entrega no prazo | 92,1% |
| Tempo médio até o envio | 4,80 dias |
| Desconto médio ponderado | 4,2% |
| Clientes ativos | 200 |
| Taxa de recompra | 100% (95% a 99% por ano de faturamento; 97% a 100% por ano do pedido) |
| Concentração Top 10 | 3,2% |
| Itens por pedido | 4,34 |
| Frete sobre receita | 9,5% |
 
## Cuidados de leitura
 
- Com um item por pedido, ticket médio e itens por pedido não medem venda cruzada nem combinação de produtos.
- Até haver data de envio real, use o prazo até o faturamento (3,83 dias, dado real).
- A concentração por receita é sintética. Por unidades, o dado real é 1,3%.
- Metas e limites de alerta ainda não foram definidos.
 