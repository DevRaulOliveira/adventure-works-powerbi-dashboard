# Vendas: dicionário de dados e regras de negócio
 
Versão 2, de 01/01/2027, conferida com a planilha atual. Os indicadores e o que o código calcula estão em [kpis.md](kpis.md).
 
## Como usar este guia
 
**Hoje, só use para decidir o que vem de dados reais:** pedidos, unidades, itens por pedido, clientes ativos, recompra e prazo até o faturamento. Valores financeiros e de entrega são fictícios e servem apenas para testar o modelo.
 
| Origem | Significado | Pode embasar decisão? |
| --- | --- | --- |
| Real | Veio dos arquivos originais | Sim, observadas as limitações ao final |
| Sintético | Gerado artificialmente, sem relação com a operação | Não |
| Misto | Calculado com dados reais e sintéticos | Não |
 
## Arquivo usado pelo projeto
 
`data/raw/vendas_adventure_works.xlsx` é a fonte do painel web. O código lê a aba `fPedidos` e renomeia as colunas. As datas aceitam também o número serial do Excel.
 
| Aba | Linhas | Conteúdo | Usada pelo código |
| --- | --- | --- | --- |
| `fPedidos` | 4.995 | Um pedido por linha | Sim |
| `dClientes` | 200 | Cadastro (ID, nome, país, primeiro e último pedido) | Não |
| `dItem` | 2.835 | Códigos de item | Não |
| `dEstado` | 27 | Estados e regiões | Não |
| `fPrecoCustoAno` | 22.680 | Preço e custo por item e ano | Não |
| `fPopulacao` | 513 | População por estado e ano | Não |
| `fClienteAno` | 1.600 | Pedidos por cliente e ano | Não |
| `fItemAno` | 22.680 | Receita por item e ano | Não |
| `fIndicadoresAno` | 8 | Indicadores anuais | Não |
 
### Colunas de `fPedidos`
 
| Coluna na planilha | Nome no código | Origem | Descrição |
| --- | --- | --- | --- |
| Pedido | `pedido` | Real | Chave do pedido |
| ID Cliente | `id_cliente` | Real | Comprador; ver a observação abaixo |
| Data Pedido | `data_pedido` | Real | Data do pedido |
| Data Faturamento | `data_faturamento` | Real | Data do faturamento |
| Cód. Item | `id_item` | Real | Item vendido |
| Quantidade | `quantidade` | Real | Unidades |
| Pais | `pais` | Real | Significado a confirmar |
| Ano | `ano` | Real | Ano da Data Pedido |
| Preço unit. | `preco_unitario` | Sintético | Preço no ano |
| Custo unit. | `custo_unitario` | Sintético | Custo no ano |
| Desconto % | `indice_desconto` | Sintético | Percentual de desconto |
| Frete | `frete` | Sintético | Custo de frete |
| Prazo | `prazo` | Sintético | Prazo prometido |
| Envio | `envio` | Sintético | Data de envio |
| Receita bruta | `receita_bruta` | Misto | Quantidade × preço |
| Desconto R$ | `valor_desconto` | Misto | Receita bruta × desconto |
| Receita líquida | `receita_liquida` | Misto | Receita bruta − desconto |
| Custo total | `custo_total` | Misto | Quantidade × custo |
| Dias até envio | `lead_time` | Misto | Envio − Data Pedido |
| Prazo vencido | `prazo_vencido` | Sintético | Indicador 0/1 |
| No prazo | `no_prazo` | Sintético | Indicador 0/1 |
 
Na planilha atual, `ID Cliente` tem 200 códigos (11078 a 29288), todos presentes em `dClientes`, e cada cliente compra em um único país, igual ao do cadastro.
 
**A confirmar:** os arquivos de origem usavam `Cód. Cliente` (900 a 999), sem correspondência com o cadastro. Registrar como a ligação atual foi criada e se ela é real ou sintética, porque afeta clientes ativos e recompra.
 
## Fontes e relacionamentos
 
Arquivos que deram origem à base, mantidos aqui como histórico. O projeto não os usa mais diretamente, e o diagrama retrata a situação antes da consolidação.
 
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
 
### Clientes (aba `dClientes`)
 
| Campo | Tipo | Domínio ou exemplo | Descrição |
| --- | --- | --- | --- |
| ID Cliente | Inteiro | 11078 a 29288 | Chave do cadastro |
| Cliente | Texto | Nome completo | Dado pessoal se for de pessoa real |
| Pais | Texto | Argentina, Brasil, Chile, Colômbia | País do cliente |
| Primeiro Pedido | Data | | Primeiro pedido do cliente |
| Último Pedido | Data | | Último pedido do cliente |
 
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
 
As regras abaixo são a proposta de negócio. O código e o painel ainda não seguem todas (ver [kpis.md](kpis.md#divergências-entre-o-código-e-as-regras)). O responsável pelo negócio precisa validá-las antes de se tornarem oficiais.
 
| ID | Tema | Regra |
| --- | --- | --- |
| RN01 | Pedido | O número do pedido é único; cada pedido tem um item |
| RN02 | Período | Cada indicador usa a própria data. Faturamento: receita, custo, pedidos, ticket médio e gráficos. Pedido: tempo até o envio, recompra, quantidade e itens |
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
 
Fórmulas, situação no código e cuidados de leitura: ver [kpis.md](kpis.md).
 
## Qualidade dos dados e pendências
 
Os pedidos não têm campos vazios nem números repetidos. As pendências abaixo limitam o uso.
 
| Situação | Efeito | O que resolver |
| --- | --- | --- |
| Faltam preço, custo, desconto e frete reais | Indicadores financeiros não são confiáveis | Extrair do sistema comercial ou ERP |
| Faltam prazo e data de envio reais | Entrega no prazo não é mensurável | Extrair do sistema de logística |
| 2010 tem média de 6 unidades por pedido (depois, 4,1 a 4,3) | Comparações com 2010 podem distorcer | Confirmar mudança de registro ou operação |
| Pedidos vão só até julho de 2017 (faturamento até 04/08/2017) | O total de 2017 e o mês de agosto aparentam queda | Aplicar a RN03 |
| Origem da ligação entre pedidos e cadastro não documentada | Análises por cliente podem não refletir a operação | Registrar como foi criada |
| População cobre só estados brasileiros | Não se liga aos pedidos nem entra nos 13 indicadores | Definir se haverá análise regional |
 
### Parâmetros dos dados sintéticos
 
- Preço base: distribuição log-normal com mediana de R$ 90, entre R$ 15 e R$ 900, com reajuste anual de 3% a 7%.
- Custo: 35% a 85% do preço.
- Desconto: 0% em 55% dos pedidos, 5% em 20%, 10% em 15%, 15% em 7% e 20% em 3%.
- Frete: R$ 8 mais um percentual da receita líquida por país (Brasil 6%, Argentina 8%, Chile 9%, Colômbia 11%), variando de 0,6 a 1,2 vez.
- Semente aleatória: 42.