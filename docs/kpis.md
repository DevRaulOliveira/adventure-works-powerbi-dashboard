# Regras dos KPIs de Vendas

Versão de 24/12/2026. Regras propostas, **pendentes de validação pelo responsável do negócio**.

> **Atenção:** preço, custo, desconto, frete, prazo prometido e data de envio são **sintéticos (fictícios)**. Valores de origem *Sintética* ou *Mista* não podem embasar decisões.

## 1. Regras gerais

| ID | Regra |
| --- | --- |
| RG01 | Cada pedido tem um número único e um único item. |
| RG02 | A `Data Pedido` define o período de todos os KPIs. |
| RG03 | Base: pedidos de 01/01/2010 a 31/07/2017. |
| RG04 | Ano incompleto compara com os mesmos meses do ano anterior (2017: janeiro a julho). |
| RG05 | Preço e custo são os do item (`Cód. Item`) no ano do pedido. |
| RG06 | Valores em R$ para todos os países, sem conversão cambial. |
| RG07 | Percentuais são calculados sobre as somas do período, nunca pela média de percentuais. |
| RG08 | Denominador zero resulta em "não aplicável", não em zero. |
| RG09 | Data de corte para prazo vencido: 31/08/2017. |

## 2. Campos usados

| Campo | Fonte | Origem |
| --- | --- | --- |
| `Pedido`, `Cód. Cliente`, `Data Pedido`, `Cód. Item`, `Quantidade` | `pedidos_lt_1..5.xlsx` | Real |
| `Preço`, `Custo` | `itens_preco_custo_SINTETICO.xlsx` | Sintético |
| `Desconto %`, `Frete`, `Prazo prometido`, `Data de envio` | `pedidos_complemento_SINTETICO.xlsx` | Sintético |

Campos derivados:

```text
receita_bruta   = Quantidade × Preço
desconto_valor  = receita_bruta × Desconto %
receita_liquida = receita_bruta − desconto_valor
custo_total     = Quantidade × Custo
dias_ate_envio  = Data de envio − Data Pedido
prazo_vencido   = Prazo prometido < data de corte
no_prazo        = prazo_vencido E Data de envio <= Prazo prometido
```

## 3. KPIs

Valores de referência: período completo (2010 a julho de 2017), salvo indicação.

### KPI01 · Receita líquida

- **Prioridade:** 1
- **Fórmula:** `SOMA(receita_liquida)`
- **Regra:** aplica o desconto e não inclui frete.
- **Decisão:** acompanhar o desempenho.
- **Origem:** Mista · **Referência:** R$ 2.842.797

### KPI02 · Crescimento da receita

- **Prioridade:** 1
- **Fórmula:** `(receita_atual − receita_anterior) / receita_anterior`
- **Regra:** não se aplica a 2010 nem ao total do período. Em 2017, segue a RG04.
- **Decisão:** reagir a queda ou aceleração.
- **Origem:** Mista · **Referência:** +44,3% (2016 sobre 2015)

### KPI03 · Margem bruta %

- **Prioridade:** 1
- **Fórmula:** `(SOMA(receita_liquida) − SOMA(custo_total)) / SOMA(receita_liquida)`
- **Regra:** o frete não entra no custo.
- **Decisão:** priorizar o que é rentável.
- **Origem:** Mista · **Referência:** 37,7%

### KPI04 · Pedidos

- **Prioridade:** 1
- **Fórmula:** `CONTAGEM_DISTINTA(Pedido)`
- **Decisão:** acompanhar a demanda.
- **Origem:** Real · **Referência:** 4.995

### KPI05 · Ticket médio

- **Prioridade:** 1
- **Fórmula:** `SOMA(receita_liquida) / CONTAGEM_DISTINTA(Pedido)`
- **Regra:** como há um item por pedido, não mede venda cruzada.
- **Decisão:** avaliar venda cruzada (limitada pela base atual).
- **Origem:** Mista · **Referência:** R$ 569,13

### KPI06 · Entrega no prazo %

- **Prioridade:** 1
- **Fórmula:** `CONTAGEM(no_prazo) / CONTAGEM(prazo_vencido)`
- **Regra:** envio na própria data do prazo conta como no prazo. Mede o envio, não a chegada ao cliente.
- **Decisão:** atacar gargalos logísticos.
- **Origem:** Sintética · **Referência:** 92,1%

### KPI07 · Tempo médio até o envio

- **Prioridade:** 2
- **Fórmula:** `MÉDIA(dias_ate_envio)`, em dias corridos
- **Regra:** não substituir a data de envio pela de faturamento sem informar.
- **Decisão:** melhorar o processo.
- **Origem:** Mista · **Referência:** 4,80 dias
- **Alternativa com dado real:** pedido até faturamento, 3,83 dias.

### KPI08 · Desconto médio ponderado

- **Prioridade:** 2
- **Fórmula:** `SOMA(desconto_valor) / SOMA(receita_bruta)`
- **Regra:** ponderado pelo valor, incluindo pedidos sem desconto.
- **Decisão:** revisar a política comercial.
- **Origem:** Mista · **Referência:** 4,2%

### KPI09 · Clientes ativos

- **Prioridade:** 2
- **Fórmula:** `CONTAGEM_DISTINTA(Cód. Cliente)` com pedido no período
- **Regra:** os códigos não correspondem ao `ID Cliente` de `clientes.xlsx`.
- **Decisão:** avaliar a base.
- **Origem:** Real · **Referência:** 100

### KPI10 · Taxa de recompra

- **Prioridade:** 2
- **Fórmula:** `clientes com 2 ou mais pedidos / clientes ativos`
- **Regra:** os dois pedidos devem estar no período analisado. Comparar apenas períodos de mesma duração.
- **Decisão:** orientar retenção.
- **Origem:** Real · **Referência:** 100% (97% a 100% por ano)

### KPI11 · Concentração Top 10 produtos

- **Prioridade:** 2
- **Fórmula:** `SOMA(receita_liquida dos 10 maiores itens) / SOMA(receita_liquida)`
- **Regra:** o Top 10 é escolhido novamente em cada período. O total não é a média dos anos.
- **Decisão:** medir a dependência do portfólio.
- **Origem:** Mista · **Referência:** 3,2%
- **Alternativa com dado real:** por unidades, 1,3%.

### KPI12 · Itens por pedido

- **Prioridade:** 3
- **Fórmula:** `SOMA(Quantidade) / CONTAGEM_DISTINTA(Pedido)`
- **Regra:** "itens" significa unidades. Não mede combinação de produtos.
- **Decisão:** avaliar combinações de produtos (limitada pela base atual).
- **Origem:** Real · **Referência:** 4,34

### KPI13 · Frete sobre receita

- **Prioridade:** 3
- **Fórmula:** `SOMA(Frete) / SOMA(receita_liquida)`
- **Decisão:** controlar o custo logístico.
- **Origem:** Mista · **Referência:** 9,5%

## 4. Pendências

- Substituir os dados sintéticos por dados reais e recalcular as referências.
- Definir metas, limites de alerta, responsável e frequência de atualização de cada KPI.
- Obter a correspondência entre os códigos de cliente dos pedidos e do cadastro.
- Confirmar o motivo da média maior de unidades por pedido em 2010.