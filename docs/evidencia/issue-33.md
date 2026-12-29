# Evidências da Issue #33

## 1. Identificação

- Issue: #33
- Título: [Dados] Diagnóstico da base original e enriquecimento com dados sintéticos
- Pull Request: `chore/33-analise-base-original-enriquecimento-sintetico`

## 2. Descrição da implementação

### 2.1 Diagnóstico da base original

Foram analisados oito arquivos: cinco de pedidos, um de clientes e dois de população. A base de pedidos soma **4.995 pedidos**, de 01/01/2010 a 31/07/2017.

Viabilidade das 13 métricas solicitadas, usando somente os dados originais:

| Situação | Qtde. | Métricas |
| --- | --- | --- |
| Calculável | 4 | Pedidos, clientes ativos, taxa de recompra, itens por pedido |
| Calculável por aproximação | 3 | Crescimento (pedidos e unidades), tempo até o envio (usa faturamento), concentração Top 10 (unidades) |
| Não calculável | 6 | Receita líquida, margem bruta, ticket médio, entrega no prazo, desconto médio, frete sobre receita |

Achados de qualidade:

- Os códigos de cliente dos pedidos (900 a 999) não correspondem aos IDs do cadastro (11078 a 29288).
- Cada pedido tem um único item, o que impede a análise de combinação de produtos.
- 2010 tem média de 6 unidades por pedido; os demais anos, cerca de 4,1 a 4,3.
- 2017 vai apenas até julho.
- Os 100 clientes compraram nos quatro países, o que exige confirmar o significado da coluna `Pais`.
- Os dados de população cobrem estados brasileiros e não entram nas 13 métricas.

### 2.2 Enriquecimento com dados sintéticos

Foram gerados os campos ausentes. **São dados fictícios e não podem embasar decisões.**

| Arquivo | Conteúdo |
| --- | --- |
| `itens_preco_custo_SINTETICO.xlsx` | Preço e custo por item e ano (2.835 itens, 2010 a 2017) |
| `pedidos_complemento_SINTETICO.xlsx` | Desconto, frete, prazo prometido e data de envio por pedido |
| `indicadores_SIMULADOS.xlsx` | Base consolidada e os 13 indicadores calculados por fórmulas, no total e por ano |

### 2.3 Documentação

- Dicionário de dados e guia de regras de negócio (`dicionario_de_dados_e_regras_de_negocio.md`).
- Regras dos 13 KPIs em arquivo único (`regras_kpis.md`).

## 3. Soluções técnicas adotadas

- **Preservação da origem:** os arquivos originais não foram alterados. Os dados novos ficam em arquivos separados, identificados como sintéticos ou simulados.
- **Chaves de ligação:** complemento pelo número do `Pedido` (1:1); preço e custo por `Cód. Item` e ano do pedido (N:1).
- **Reprodutibilidade:** geração em Python com semente aleatória 42.
- **Premissas da simulação:**
  - preço base log-normal (mediana R$ 90, entre R$ 15 e R$ 900), com reajuste anual de 3% a 7%;
  - custo entre 35% e 85% do preço;
  - desconto de 0%, 5%, 10%, 15% ou 20% (frequências de 55%, 20%, 15%, 7% e 3%);
  - frete de R$ 8 mais um percentual da receita líquida por país, com variação aleatória;
  - prazo de 5 a 7 dias após o pedido e envio de 0 a 3 dias após o faturamento.
- **Cadastro de clientes:** não foi criada correspondência fictícia de códigos, para não atribuir compras inventadas a nomes do cadastro.
- **Comparação de períodos:** 2017 é comparado com janeiro a julho de 2016.
- **Cálculo rastreável:** os indicadores são fórmulas na planilha, sobre a base consolidada.

## 4. Testes realizados

| Teste | Resultado |
| --- | --- |
| Perfil dos pedidos: campos vazios e números repetidos | Nenhum encontrado em 4.995 registros |
| Cruzamento de clientes entre pedidos e cadastro | 0 correspondências |
| Recálculo da planilha de indicadores no LibreOffice | 96.460 fórmulas, 0 erros |
| Conferência independente em pandas, período completo | Valores iguais em receita líquida, margem, ticket médio, entrega no prazo, tempo até o envio, desconto, frete e Top 10 |
| Inspeção visual das imagens de evidência | Textos legíveis, sem sobreposição |

Não foram testados: abertura das planilhas no Microsoft Excel, conferência independente dos valores anuais e do crescimento da receita.

## 5. Evidências visuais

As imagens foram geradas a partir dos dados e resultados do trabalho. Não são capturas de tela.

### Evidência 01

![Viabilidade das 13 métricas com os dados originais](./imagens/issue-33/evidencia-01.png)

### Evidência 02

![Pedidos por ano, dados reais](./imagens/issue-33/evidencia-02.png)

### Evidência 03

![Relacionamento entre as fontes de dados](./imagens/issue-33/evidencia-03.png)

### Evidência 04

![Indicadores do período completo, com valores fictícios](./imagens/issue-33/evidencia-04.png)

## 6. Resultado final

- **Diagnóstico:** cada uma das 13 métricas foi classificada, com o dado faltante identificado.
- **Enriquecimento:** as 13 métricas passaram a ser calculáveis para teste e demonstração.
- **Separação das origens:** apenas pedidos, clientes ativos, recompra e itens por pedido são totalmente reais entre os indicadores finais.
- **Base de conhecimento:** dicionário de dados e regras dos KPIs entregues em Markdown.

Pendências:

- Validar as regras de negócio com o responsável.
- Obter preço, custo, desconto, frete, prazo e data de envio reais.
- Obter a correspondência entre os códigos de cliente.
- Definir metas, limites de alerta, responsáveis e frequência de atualização dos KPIs.

## 7. Conclusão

A base original permite acompanhar demanda e recorrência de clientes, mas não desempenho financeiro nem cumprimento de prazos. O enriquecimento sintético permite construir e testar o modelo dos 13 indicadores. Para uso em decisões financeiras ou logísticas, os dados fictícios precisam ser substituídos por dados reais e os indicadores, recalculados.