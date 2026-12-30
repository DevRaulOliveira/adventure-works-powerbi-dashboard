<a id="topo"></a>

# Adventure Works

<img width="1790" height="870" alt="Dashboard Adventure Works" src="https://github.com/user-attachments/assets/f0ce0797-f2f0-4e3d-b127-216225b2fe8c" />

---

## 📌 Sobre o projeto

O **Adventure Works** é um projeto de Business Intelligence que integra uma fonte de dados consolidada ao Power BI, trata essas informações no Power Query e as apresenta em um dashboard navegável, voltado ao apoio à tomada de decisão.


## 🗂️ Fonte de dados

A base atual do projeto é o [arquivo consolidado `adventure_works_simulado.xlsx`](data/adventure_works_simulado.xlsx). Ele reúne, em 9 abas relacionadas, os dados antes distribuídos em arquivos separados: dimensões de clientes, itens e estados; fatos de pedidos, preço/custo anual, população, clientes/itens anuais e indicadores anuais.

- **Valor da entrega:** fonte única para Power BI e Tableau, com o modelo pronto para atualização e menos trabalho manual de integração.
- **Conteúdo consolidado:** informações reais de pedidos e clientes, além de complementos sintéticos para descontos, frete, prazos, preços e custos.
- **Observação:** os dados sintéticos ampliam o contexto de demonstração, mas não representam o desempenho operacional real da empresa.

A consolidação elimina a necessidade de manter os arquivos originais separados.


## 📊 Contexto e dicionário de dados

O inventário das bases disponíveis deu origem ao [dicionário de dados e regras de negócio](docs/dicionario-de-dados.md).

O contexto consolidado separa a origem e a confiabilidade das informações:

| Origem | Abas no workbook consolidado | Uso |
|---|---|---|
| Real | `dClientes`, `dItem`, `dEstado`, `fPedidos`, `fPopulacao`, `fClienteAno` | Pode embasar decisões sobre volume, pedidos, clientes ativos e recompra, respeitadas as limitações documentadas |
| Sintética | Complementos de preço, custo, desconto, frete e prazo em `fPedidos` e `fPrecoCustoAno` | Deve ser usada somente para testar o modelo; não representa a operação real |
| Mista | `fItemAno` e `fIndicadoresAno` | Combina dados reais e sintéticos e não deve ser tratada como evidência operacional |

Os dados sintéticos complementam descontos, frete, prazos, preços e custos para viabilizar a criação das métricas. O dicionário documenta campos, relacionamentos, regras de negócio, indicadores, cuidados de leitura e pendências de validação.


## 🎯 Perguntas de negócio e catálogo de KPIs

O dicionário de dados foi transformado em uma base única de perguntas de negócio, regras gerais e indicadores, documentada em [Regras dos KPIs de Vendas](docs/kpis.md). Essa etapa consolidou o cálculo dos 13 KPIs antes da implementação no relatório e reduziu ambiguidades sobre período, moeda, desconto, margens e indicadores operacionais.

Regras de referência:

- A `Data Pedido` define o período.
- Os cálculos comparativos usam o mesmo período anterior.
- Porcentagens são calculadas sobre somas.
- Denominador zero retorna “não aplicável”.
- O ano incompleto de 2017 compara janeiro a julho com o ano anterior.

| P | KPI | Fórmula resumida | Origem | Referência |
|---|---|---|---|---|
| 1 | Receita líquida | Soma da receita bruta menos desconto | Mista | R$ 2.842.797 |
| 1 | Crescimento da receita | (Receita atual - anterior) / Receita anterior | Mista | +44,3% em 2016/2015 |
| 1 | Margem bruta % | (Receita líquida - custo total) / Receita líquida | Mista | 37,7% |
| 1 | Pedidos | Contagem distinta de pedidos | Real | 4.995 |
| 1 | Ticket médio | Receita líquida / pedidos | Mista | R$ 569,13 |
| 1 | Entrega no prazo % | Envios no prazo / pedidos com prazo vencido | Sintética | 92,1% |
| 2 | Tempo médio até o envio | Média de dias entre pedido e envio | Mista | 4,80 dias |
| 2 | Desconto médio ponderado | Desconto em reais / receita bruta | Mista | 4,2% |
| 2 | Clientes ativos | Contagem distinta de clientes com pedido | Real | 100 |
| 2 | Taxa de recompra | Clientes com 2+ pedidos / clientes ativos | Real | 100% |
| 2 | Concentração Top 10 | Receita dos 10 maiores itens / receita total | Mista | 3,2% |
| 3 | Itens por pedido | Quantidade total / pedidos distintos | Real | 4,34 |
| 3 | Frete sobre receita | Frete total / receita líquida | Mista | 9,5% |

> **Atenção:** os KPIs que usam preço, custo, desconto, frete, prazo ou data de envio dependem de dados sintéticos e não podem embasar decisões atuais.

Consulte o [catálogo completo](docs/kpis.md).


## ⚙️ Desenvolvimento

1. **Conexão:** `adventure_works_simulado.xlsx` conectado ao Power Query com linguagem M.
2. **Tratamento:** dados consolidados organizados em dimensões e fatos, reduzindo a integração manual.
3. **Modelagem:** relacionamentos, medidas e colunas calculadas com fórmulas DAX.
4. **Visualização:** dashboard harmônico e sustentável, que prioriza visuais em vez de tabelas sem omitir informações importantes.


## 🔀 Fluxo do projeto

```mermaid
flowchart TD
    A[("Workbook consolidado<br/>adventure_works_simulado.xlsx")] --> B["Power Query<br/>Conexão com linguagem M"]
    B --> C["Modelagem<br/>Relacionamentos"]
    C --> D["DAX<br/>Medidas e colunas calculadas"]
    D --> E["Dashboard<br/>Homepage, botões, guias e visuais"]
    U["Unsplash<br/>Imagens"] --> E
    E --> F(["Publicação na web<br/>Power BI"])
```


## ✨ Funcionalidades

- Página inicial (homepage)
- Botões de navegação
- Guias informativas
- Diferentes visuais disponíveis no Power BI


## 💼 Valor gerado e ganhos de negócio

O projeto transforma o workbook consolidado em uma visão visual e navegável para apoiar a tomada de decisão. Aplicada em um cenário real, a solução pode gerar:

| Valor gerado | Ganho de negócio potencial |
|---|---|
| Informações de produtos e pedidos reunidas em um dashboard | Visão mais clara da operação |
| Visuais no lugar de tabelas extensas | Leitura e interpretação mais rápidas |
| Medidas em DAX com regras definidas no modelo | Indicadores calculados de forma consistente |
| Conexão estruturada no Power Query | Menos trabalho manual na atualização das análises |
| Homepage, botões e guias informativas | Uso mais intuitivo por quem não é da área técnica |
| Publicação na web | Acesso e compartilhamento facilitados |

> **Nota:** por se tratar de um projeto de estudo com uma empresa fictícia, os ganhos são potenciais e não foram medidos.


## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Power BI | Construção do dashboard |
| Excel consolidado | Fonte única para Power BI e Tableau |
| Linguagem M | Conexão dos dados no Power Query |
| DAX | Medidas e colunas calculadas |
| Unsplash | Imagens de uso gratuito |


## 🔗 Acesso

O dashboard está disponível em: [Adventure Works](https://app.powerbi.com/view?r=eyJrIjoiMWE4NzgzZjItN2NmMS00NzZhLWIwNWEtNzUyMTU2OTMwNWNmIiwidCI6ImNmNzJlMmJkLTdhMmItNDc4My1iZGViLTM5ZDU3YjA3Zjc2ZiIsImMiOjR9&embedImagePlaceholder=true)


## 📚 Aprendizados

A experiência diária com Power BI motivou a aplicação de um design mais elaborado, com o objetivo de quebrar o paradigma de que a ferramenta se limita a ser um Microsoft Excel mais "bonito".


## 📈 Evolução do projeto

| Entrega | Resultado | Status |
|---|---|---|
| Inventário dos dados | Dicionário de dados e regras de negócio | ✅ Concluído |
| Definição dos indicadores | Catálogo com 13 KPIs | ✅ Concluído |
| Consolidação da fonte | Workbook único para Power BI e Tableau | ✅ Concluído |

### Próximos passos

- [ ] Expansão da estrutura do projeto para multiplataformas.


[⬆️ Voltar ao topo](#topo)