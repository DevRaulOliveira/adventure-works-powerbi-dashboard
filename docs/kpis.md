# Vendas: indicadores (KPIs)

Versão de 01/01/2027, baseada em `scripts/indicadores.py`. Colunas e regras (RN) estão no [dicionário de dados](dicionario-de-dados.md).

> **Atenção:** os valores financeiros e de entrega são fictícios (sintéticos ou mistos). Não servem para decisão (RN13).

## Cartões

| Indicador | Chave no código | Cálculo atual | Origem |
| --- | --- | --- | --- |
| Receita líquida | `receita_liquida` | Soma da receita líquida | Misto |
| Custo total | `custo_total` | Soma do custo total | Misto |
| Pedidos | `pedidos` | Contagem distinta de pedidos | Real |
| Ticket médio | `ticket_medio` | Receita líquida ÷ pedidos (0 se não houver pedidos) | Misto |
| Tempo médio até o envio | `lead_time_medio` | Média de dias até o envio, por linha | Misto |
| Taxa de recompra | `taxa_recompra` | % de clientes com mais de um pedido no conjunto analisado | Real |
| Margem bruta (R$) | `margem_bruta` | Receita **bruta** − custo total | Misto |
| Margem bruta % | `margem_bruta_pct` | (Receita bruta − custo) ÷ receita bruta (0 se não houver receita) | Misto |

## Tabelas dos gráficos

| Tabela | Conteúdo | Regras do cálculo |
| --- | --- | --- |
| `resumo_mensal` | Receita líquida e bruta, custo, pedidos, quantidade, itens distintos e variação sobre o mês anterior (`cresc_*`) | Valores e pedidos pela data de faturamento; quantidade e itens pela data do pedido. Mês sem venda vale 0. Variação vazia se o mês anterior for 0 |
| `resumo_anual` | Receita líquida, custo e pedidos por ano | Ano de faturamento |
| `receita_por_pais` | Receita líquida por país | Ordem decrescente |
| `curva_abc` | Receita líquida, % acumulado e classe por item | A: até 80%; B: acima de 80% até 95%; C: acima de 95% |

## Divergências entre o código e as regras

| Tema | Regra documentada | O que o código faz |
| --- | --- | --- |
| Margem bruta (RN06) | Sobre a receita líquida | Sobre a receita bruta, sem descontos |
| Período (RN02) | Data do pedido | Faturamento para valores e pedidos |
| Ano incompleto (RN03) | Comparar os mesmos meses | Não há essa comparação |
| Crescimento da receita | Anual | Mensal |

## Previstos e ausentes em `indicadores.py`

| Indicador | Fórmula prevista | Origem |
| --- | --- | --- |
| Entrega no prazo % | Enviados no prazo ÷ pedidos com prazo vencido (RN08, RN09) | Sintético |
| Desconto médio ponderado | Descontos ÷ receita bruta | Misto |
| Clientes ativos | Clientes distintos com pedido (RN10) | Real |
| Concentração Top 10 | Receita dos 10 maiores itens ÷ receita total (RN12) | Misto |
| Itens por pedido | Unidades ÷ pedidos | Real |
| Frete sobre receita | Frete ÷ receita líquida | Misto |

## Valores de referência

Registrados na versão de 24/12/2026 (2010 a julho de 2017) e **não reconferidos** com o código atual.

| Indicador | Valor |
| --- | --- |
| Receita líquida | R$ 2.842.797 |
| Crescimento da receita (2016 sobre 2015) | +44,3% |
| Margem bruta % (sobre a receita líquida) | 37,7% |
| Pedidos | 4.995 |
| Ticket médio | R$ 569,13 |
| Entrega no prazo | 92,1% |
| Tempo médio até o envio | 4,80 dias |
| Desconto médio ponderado | 4,2% |
| Clientes ativos | 100 |
| Taxa de recompra | 100% (97% a 100% por ano) |
| Concentração Top 10 | 3,2% |
| Itens por pedido | 4,34 |
| Frete sobre receita | 9,5% |

## Cuidados de leitura

- Com um item por pedido, ticket médio e itens por pedido não medem venda cruzada nem combinação de produtos.
- Até haver data de envio real, use o prazo até o faturamento (3,83 dias, dado real).
- A concentração por receita é sintética. Por unidades, o dado real é 1,3%.
- Metas e limites de alerta ainda não foram definidos.