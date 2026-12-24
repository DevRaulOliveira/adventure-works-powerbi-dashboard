# Vendas: dicionário de dados e regras de negócio
 
Versão de 24/12/2026
 
## Como usar este guia
 
**Hoje, só use para decidir o que vem de dados reais:** pedidos, unidades, itens por pedido, clientes ativos, recompra e prazo até o faturamento. Valores financeiros e de entrega são fictícios e servem apenas para testar o modelo.
 
| Origem | Significado | Pode embasar decisão? |
| --- | --- | --- |
| Real | Veio dos arquivos originais | Sim, observadas as limitações ao final |
| Sintético | Gerado artificialmente, sem relação com a operação | Não |
| Misto | Calculado com dados reais e sintéticos | Não |
 
## Fontes e relacionamentos
 
```mermaid
flowchart LR
    P["Pedidos (real)<br>uma linha por pedido"]
    C["Complemento (sintético)<br>desconto, frete, datas"]
    PR["Preços e custos (sintético)<br>por item e ano"]
    CL["Clientes (real)<br>códigos incompatíveis"]
    PO["População (real)<br>por estado brasileiro"]
    P -->|"Pedido (1:1)"| C
    P -->|"Cód. Item + ano (N:1)"| PR
```
 
Clientes e População não têm ligação com os pedidos.
 
| Fonte (arquivo) | Conteúdo | Volume | Origem |
| --- | --- | --- | --- |
| pedidos\_lt\_1 a pedidos\_lt\_5.xlsx | Pedidos de 01/01/2010 a 31/07/2017 | 4.995 pedidos | Real |
| clientes.xlsx | Cadastro de clientes | 200 clientes | Real |
| populacao\_2001\_2018.xlsx | População por ano; lista de estados e siglas | 27 estados | Real |
| populacao\_2019.xlsx | População de 2019 por estado | 27 estados | Real |
| pedidos\_complemento\_SINTETICO.xlsx | Desconto, frete, prazo e envio | 4.995 pedidos | Sintético |
| itens\_preco\_custo\_SINTETICO.xlsx | Preço e custo por item e ano | 2.835 itens, 2010 a 2017 | Sintético |
| indicadores\_SIMULADOS.xlsx | Base consolidada e 13 indicadores | 4.995 linhas na base | Misto |
 
## Dicionário de dados
 
### Pedidos (real): uma linha por pedido
 
| Campo | Tipo | Domínio ou exemplo | Descrição e regra |
| --- | --- | --- | --- |
| Pedido | Inteiro | 788776 a 793770 | Chave única do pedido |
| Cód. Cliente | Inteiro | 900 a 999 (100 códigos) | Comprador; não corresponde ao ID Cliente do cadastro |
| Data Pedido | Data | 01/01/2010 a 31/07/2017 | Define o ano e o período de todos os indicadores |
| Data Faturamento | Data | 05/01/2010 a 04/08/2017 | 3 a 5 dias após o pedido |
| Cód. Item | Texto | TR + 4 dígitos (2.835 itens) | Item vendido; um por pedido |
| Quantidade | Inteiro | 1 a 13 | Unidades do item |
| Pais | Texto | Argentina, Brasil, Chile, Colômbia | Significado a confirmar (venda, entrega ou origem) |
 
### Complemento do pedido (sintético)
 
| Campo | Tipo | Domínio | Descrição |
| --- | --- | --- | --- |
| Pedido | Inteiro | Igual a Pedidos | Chave de ligação |
| Desconto % | Decimal | 0%, 5%, 10%, 15%, 20% | Desconto sobre a receita bruta |
| Frete (R$) | Decimal | 9,04 a 714,72 | Custo de frete do pedido |
| Prazo prometido | Data | 5 a 7 dias após o pedido | Data limite para o envio |
| Data de envio | Data | 0 a 3 dias após o faturamento | Data em que o pedido saiu |
 
### Preços e custos (sintético): abas Precos e Custos
 
| Campo | Tipo | Domínio | Descrição |
| --- | --- | --- | --- |
| Cód. Item | Texto | TR + 4 dígitos | Chave de ligação |
| 2010 a 2017, aba Precos | Decimal (R$) | 15,00 a 1.214,89 | Preço unitário no ano |
| 2010 a 2017, aba Custos | Decimal (R$) | 6,63 a 824,60 | Custo unitário no ano |
 
### Campos calculados (aba Base)
 
| Campo | Cálculo | Origem |
| --- | --- | --- |
| Ano | Ano da Data Pedido | Real |
| Preço unit. e Custo unit. | Busca por Cód. Item e Ano | Sintético |
| Receita bruta | Quantidade × Preço unit. | Misto |
| Desconto R$ | Receita bruta × Desconto % | Misto |
| Receita líquida | Receita bruta − Desconto R$ | Misto |
| Custo total | Quantidade × Custo unit. | Misto |
| Dias até envio | Data de envio − Data Pedido | Misto |
| Prazo vencido | 1 se Prazo prometido < data de corte | Sintético |
| No prazo | 1 se prazo vencido e envio ≤ prazo | Sintético |
 
### Clientes (real)
 
| Campo | Tipo | Domínio ou exemplo | Descrição |
| --- | --- | --- | --- |
| ID Cliente | Inteiro | 11078 a 29288 | Chave do cadastro |
| Cliente | Texto | Nome completo | Dado pessoal: restringir o acesso |
| CEP | Texto | 00000-000 | Dado pessoal quando associado ao nome |
| Data Pedido | Data | 30/11/2018 a 19/07/2019 | Significado a confirmar; fora do período dos pedidos |
 
### População e estados (real)
 
| Campo | Tipo | Domínio | Descrição |
| --- | --- | --- | --- |
| Unidades da Federação | Texto | 27 estados | Nome do estado |
| Região | Texto | 5 grandes regiões | Região do estado |
| Publicação | Data | 2019 | Data de publicação do número |
| Anos / colunas 2001 a 2018 | Inteiro | 2001 a 2019 | Ano de referência |
| Valor | Inteiro | Total 2019: 210.147.125 | Habitantes |
| Estado, Sigla | Texto | Ex.: Acre, AC | Aba Estados e Regiões |
 
## Regras de negócio
 
As regras abaixo são a proposta usada nos cálculos. O responsável pelo negócio precisa validá-las antes de se tornarem oficiais.
 
| ID | Tema | Regra |
| --- | --- | --- |
| RN01 | Pedido | O número do pedido é único; cada pedido tem um item |
| RN02 | Período | Vendas entram no período pela Data Pedido |
| RN03 | Comparação | Ano incompleto compara com os mesmos meses do ano anterior (2017: janeiro a julho) |
| RN04 | Preço e custo | Valem o preço e o custo do item no ano do pedido |
| RN05 | Receita líquida | Quantidade × preço × (1 − desconto); não inclui frete |
| RN06 | Margem bruta | (Receita líquida − custo) ÷ receita líquida; frete fora do custo |
| RN07 | Moeda | Todos os países em R$, sem conversão cambial |
| RN08 | Envio no prazo | Data de envio igual ou anterior ao prazo prometido |
| RN09 | Prazo vencido | Prazo anterior à data de corte (31/08/2017) |
| RN10 | Cliente ativo | Pelo menos 1 pedido no período |
| RN11 | Recompra | 2 ou mais pedidos no mesmo período analisado |
| RN12 | Top 10 | Os 10 itens de maior receita líquida, escolhidos em cada período |
| RN13 | Origem | Todo relatório com valores sintéticos ou mistos deve informar que são fictícios |
| RN14 | Privacidade | Nome e CEP de clientes ficam restritos a quem precisa deles |
 
## Indicadores
 
Os valores cobrem 2010 a julho de 2017, salvo indicação. Só as linhas de origem Real servem para decisão.
 
| P | Indicador | Fórmula | Decisão que apoia | Valor de referência | Origem |
| --- | --- | --- | --- | --- | --- |
| 1 | Receita líquida | Soma de quantidade × preço × (1 − desconto) | Acompanhar o desempenho | R$ 2.842.797 | Misto |
| 1 | Crescimento da receita | (Atual − anterior) ÷ anterior | Reagir a queda ou aceleração | +44,3% (2016 sobre 2015) | Misto |
| 1 | Margem bruta % | (Receita − custo) ÷ receita | Priorizar o que é rentável | 37,7% | Misto |
| 1 | Pedidos | Contagem distinta de pedidos | Acompanhar a demanda | 4.995 | Real |
| 1 | Ticket médio | Receita ÷ pedidos | Avaliar venda cruzada | R$ 569,13 | Misto |
| 1 | Entrega no prazo % | Enviados no prazo ÷ pedidos com prazo vencido | Atacar gargalos logísticos | 92,1% | Sintético |
| 2 | Tempo médio até o envio | Média de (envio − pedido), em dias | Melhorar o processo | 4,80 dias | Misto |
| 2 | Desconto médio ponderado | Descontos ÷ receita bruta | Revisar a política comercial | 4,2% | Misto |
| 2 | Clientes ativos | Clientes distintos com pedido | Avaliar a base | 100 | Real |
| 2 | Taxa de recompra | Clientes com 2+ pedidos ÷ clientes ativos | Orientar retenção | 100% (97% a 100% por ano) | Real |
| 2 | Concentração Top 10 | Receita do Top 10 ÷ receita total | Medir dependência do portfólio | 3,2% | Misto |
| 3 | Itens por pedido | Unidades ÷ pedidos | Avaliar combinações de produtos | 4,34 | Real |
| 3 | Frete sobre receita | Frete ÷ receita líquida | Controlar custo logístico | 9,5% | Misto |
 
**Cuidados de leitura**
 
- Com um item por pedido, ticket médio e itens por pedido não medem venda cruzada nem combinação de produtos.
- Até haver data de envio real, use o prazo até o faturamento (3,83 dias, dado real).
- A concentração por receita é sintética. Por unidades, o dado real é 1,3%.
- Metas e limites de alerta ainda não foram definidos.
 
## Qualidade dos dados e pendências
 
Os pedidos não têm campos vazios nem números repetidos. As pendências abaixo limitam o uso.
 
| Situação | Efeito | O que resolver |
| --- | --- | --- |
| Códigos de cliente não coincidem com o cadastro | Sem análise por nome, CEP ou região | Obter a tabela de correspondência |
| Faltam preço, custo, desconto e frete reais | Indicadores financeiros não são confiáveis | Extrair do sistema comercial ou ERP |
| Faltam prazo e data de envio reais | Entrega no prazo não é mensurável | Extrair do sistema de logística |
| 2010 tem média de 6 unidades por pedido (depois, 4,1 a 4,3) | Comparações com 2010 podem distorcer | Confirmar mudança de registro ou operação |
| 2017 vai só até julho | Total anual aparenta queda | Aplicar a RN03 |
| Os 100 clientes compraram nos 4 países | Coluna Pais pode não representar o local do cliente | Confirmar o significado |
| População cobre só estados brasileiros | Não se liga aos pedidos nem entra nos 13 indicadores | Definir se haverá análise regional |
 
### Parâmetros dos dados sintéticos
 
- Preço base: distribuição log-normal com mediana de R$ 90, entre R$ 15 e R$ 900, com reajuste anual de 3% a 7%.
- Custo: 35% a 85% do preço.
- Desconto: 0% em 55% dos pedidos, 5% em 20%, 10% em 15%, 15% em 7% e 20% em 3%.
- Frete: R$ 8 mais um percentual da receita líquida por país (Brasil 6%, Argentina 8%, Chile 9%, Colômbia 11%), variando de 0,6 a 1,2 vez.
- Semente aleatória: 42.
 