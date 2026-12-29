<a id="topo"></a>

# Adventure Works

**🌐 Idioma / Language:** [Português](#pt) | [English](#en)

<img width="1790" height="870" alt="Dashboard Adventure Works" src="https://github.com/user-attachments/assets/f0ce0797-f2f0-4e3d-b127-216225b2fe8c" />

---

<a id="pt"></a>

## 🇧🇷 Português

### 📌 Sobre o projeto

O **Adventure Works** foi desenvolvido durante o curso **"Técnicas Avançadas de Power BI"**, ministrado por Karine Lago.

O objetivo é demonstrar a integração de uma fonte consolidada com o Power Query do Power BI e transformar os dados em informações úteis em formato de dashboard.


### 🗂️ Fonte de dados

A base atual do projeto é o [arquivo consolidado `adventure_works_simulado.xlsx`](data/adventure_works_simulado.xlsx). Ele reúne os dados antes distribuídos em arquivos separados em 9 abas relacionadas: dimensão de clientes, itens e estados, fatos de pedidos, preço/custo anual, população, clientes/itens anuais e indicadores anuais.

- **Valor da entrega:** uma única fonte para Power BI e Tableau, com o modelo pronto para atualização e menos trabalho manual de integração.
- **Conteúdo consolidado:** informações reais de pedidos e clientes, além de complementos sintéticos para descontos, frete, prazos, preços e custos.
- **Observação:** os dados sintéticos ampliam o contexto de demonstração, mas não representam o desempenho operacional real da empresa.

A mudança foi registrada na [evidência da issue #4](docs/evidencia/issue-4.md) e substitui a necessidade de manter os arquivos originais separados.


### 📊 Contexto e dicionário de dados

Após a configuração inicial do projeto, a issue #2 realizou o inventário das bases disponíveis e criou o [dicionário de dados e regras de negócio](docs/dicionario-de-dados.md). **Apesar da nomenclatura como issue #2, a tarefa foi executada após o desenvolvimento das issues #15 a #23, que prepararam a configuração inicial, a governança e a validação dos Pull Requests.**

O contexto consolidado separa a origem e a confiabilidade das informações:

| Origem | Abas no workbook consolidado | Uso |
|---|---|---|
| Real | `dClientes`, `dItem`, `dEstado`, `fPedidos`, `fPopulacao`, `fClienteAno` | Pode embasar decisões de volume, pedidos, clientes ativos e recompra, respeitando as limitações documentadas |
| Sintético | Complementos de preço, custo, desconto, frete e prazo em `fPedidos` e `fPrecoCustoAno` | Deve ser usado somente para testar o modelo; não representa a operação real |
| Misto | `fItemAno` e `fIndicadoresAno` | Combina dados reais e sintéticos e não deve ser tratado como evidência operacional |

Os dados sintéticos complementam descontos, frete, prazos, preços e custos para viabilizar a criação das métricas. O dicionário documenta campos, relacionamentos, regras de negócio, indicadores, cuidados de leitura e pendências que ainda precisam ser validadas. Consulte o [relatório da issue #2](docs/evidencia/issue-2.md) para conhecer o processo de inventário e geração de dados sintéticos.


### 🎯 Perguntas de negócio e catálogo de KPIs

Na issue #3, o dicionário de dados foi transformado em uma base única de perguntas de negócio, regras gerais e indicadores, documentada em [Regras dos KPIs de Vendas](docs/kpis.md). Essa etapa consolidou o cálculo dos 13 KPIs antes da implementação no relatório e reduziu ambiguidades sobre período, moeda, desconto, margens e indicadores operacionais.

As regras de referência são: a `Data Pedido` define o período; os cálculos comparativos usam o mesmo período anterior; porcentagens são calculadas sobre somas; o denominador zero retorna “não aplicável”; e o ano incompleto de 2017 compara janeiro a julho com o ano anterior.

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

Os KPIs que usam preço, custo, desconto, frete, prazo ou data de envio dependem de dados sintéticos e não podem embasar decisões atuais. Metas, limites de alerta, frequência de atualização e substituição dos dados sintéticos por dados reais continuam pendentes. Consulte o [relatório da issue #3](docs/evidencia/issue-3.md) e o catálogo completo em [docs/kpis.md](docs/kpis.md).


### ⚙️ Desenvolvimento

1. **Conexão:** `adventure_works_simulado.xlsx` conectado ao Power Query com linguagem M.
2. **Tratamento:** os dados consolidados foram organizados em dimensões e fatos, reduzindo a integração manual.
3. **Modelagem:** relacionamentos, medidas e colunas calculadas, com lógica de programação e fórmulas DAX.
4. **Visualização:** dashboard mais harmônico e sustentável, com poucas ou praticamente nenhuma tabela, sem deixar de apresentar as informações importantes.


### 🔀 Fluxo do projeto
 
```mermaid
flowchart TD
    A[("Workbook consolidado<br/>adventure_works_simulado.xlsx")] --> B["Power Query<br/>Conexão com linguagem M"]
    B --> C["Modelagem<br/>Relacionamentos"]
    C --> D["DAX<br/>Medidas e colunas calculadas"]
    D --> E["Dashboard<br/>Homepage, botões, guias e visuais"]
    U["Unsplash<br/>Imagens"] --> E
    E --> F(["Publicação na web<br/>Power BI"])
```



### ✨ Funcionalidades

- Página inicial (homepage)
- Botões
- Guias informativas
- Diferentes visuais disponíveis no Power BI


### 💼 Valor gerado e ganhos de negócio
 
O projeto transforma o workbook consolidado em uma visão visual e navegável, para apoiar a tomada de decisão. Aplicada em um cenário real, a solução pode gerar:
 
| Valor gerado | Ganho de negócio potencial |
|---|---|
| Informações de produtos e pedidos reunidas em um dashboard | Visão mais clara da operação |
| Visuais no lugar de tabelas extensas | Leitura e interpretação mais rápidas |
| Medidas em DAX com regras definidas no modelo | Indicadores calculados de forma consistente |
| Conexão estruturada no Power Query | Menos trabalho manual na atualização das análises |
| Homepage, botões e guias informativas | Uso mais intuitivo por quem não é da área técnica |
| Publicação na web | Acesso e compartilhamento facilitados |
 
> **Nota:** por se tratar de um projeto de estudo com uma empresa fictícia, os ganhos são potenciais e não foram medidos.


### 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Power BI | Construção do dashboard |
| Excel consolidado | Fonte única para Power BI e Tableau |
| Linguagem M | Conexão dos dados no Power Query |
| DAX | Medidas e colunas calculadas |
| Unsplash | Imagens de uso gratuito |


### 🔗 Acesso

O dashboard está disponível em: [Adventure Works](https://app.powerbi.com/view?r=eyJrIjoiMWE4NzgzZjItN2NmMS00NzZhLWIwNWEtNzUyMTU2OTMwNWNmIiwidCI6ImNmNzJlMmJkLTdhMmItNDc4My1iZGViLTM5ZDU3YjA3Zjc2ZiIsImMiOjR9&embedImagePlaceholder=true)

### 📚 Aprendizados

Por já trabalhar com Power BI no dia a dia, resolvi ir um passo além do curso e aplicar um design mais elaborado, com o objetivo de quebrar o paradigma de que o Power BI se limita a ser um Microsoft Excel mais "bonito".


### 🔀 Issues e Pull Requests

**Ordem cronológica das issues:** a issue #2, intitulada _[Dados] Inventariar a base e criar o dicionário de dados_, foi executada depois das issues #15 a #23. Essas issues prepararam a configuração inicial, a governança e a validação dos Pull Requests; o número menor da issue #2 não representa uma execução anterior.

As issues #2 e #3 estruturaram o conteúdo analítico: a issue #2 criou o inventário e o dicionário de dados, enquanto a issue #3 consolidou as perguntas de negócio e as regras dos 13 KPIs no catálogo [docs/kpis.md](docs/kpis.md).

A issue #4 consolidou as bases em `adventure_works_simulado.xlsx`, preparando uma fonte única para Power BI e Tableau e reduzindo a manutenção associada à multiplicidade de arquivos. Consulte a [evidência da issue #4](docs/evidencia/issue-4.md).

As issues #19 e #20 estabeleceram um processo padronizado e automatizado para entrega de Pull Requests. A issue #19 criou o modelo de relatório de evidências em `docs/evidencia/00-issue-TEMPLATE.md`. A issue #20 adicionou o workflow `.github/workflows/validate-pr.yml`, que executa as validações quando um PR é aberto, atualizado, reaberto ou editado.

A issue #21 consolidou essa governança ao configurar a proteção da branch `main` e tornar o status check obrigatório. Foram realizados testes de incompletude dos arquivos, campos e informações, além da validação de informações inconsistentes. Os Pull Requests realizados validaram que o GitHub Actions estava configurado conforme o esperado, impedindo a chegada de conteúdo incompleto ou inconsistente à branch principal.

A issue #22 realizou a homologação dos cenários 01 a 09 da validação de PR. Os testes cobriram incompletude de arquivos e campos, além da ausência de arquivos de evidências. As falhas foram registradas na documentação e nos casos visuais, e os resultados confirmaram que a esteira de PR está consistente com os requisitos de entrega estabelecidos. Consulte o [relatório da issue #21](docs/evidencia/issue-21.md) e o [relatório da issue #22](docs/evidencia/issue-22.md).

#### Critérios de aceite de um Pull Request

O workflow [Validação de Pull Request](.github/workflows/validate-pr.yml) é executado quando o PR é aberto, atualizado, reaberto ou editado e aplica os seguintes critérios:

| Código | Critério automatizado |
|---|---|
| VAL-001 | O corpo do PR deve conter exatamente uma referência válida `Closes #NUMERO`; referências ausentes ou múltiplas são rejeitadas. |
| VAL-002 | O número informado deve corresponder a uma Issue existente no repositório, não a um Pull Request, e a consulta deve retornar dados válidos pela API do GitHub. |
| VAL-003 | A Issue deve possuir checklists válidos nas seções `Tarefas` e `Critérios de aceite`, sem tarefas pendentes. |
| VAL-004 | Deve existir o arquivo `docs/evidencia/issue-NUMERO.md`, com o número da Issue principal. |
| VAL-005 | O relatório deve conter conteúdo nas seções `Identificação`, `Descrição da implementação`, `Soluções técnicas adotadas`, `Testes realizados`, `Evidências visuais` e `Resultado final`. |
| VAL-006 | O relatório deve referenciar capturas locais em Markdown. As imagens não podem ser externas, não podem estar fora de `docs/evidencia/` e precisam existir fisicamente no repositório. |

A homologação dos cenários 01 a 09 contempla: ausência de `Closes #NUMERO`; vinculação de mais de uma Issue; referência inexistente ou de outro Pull Request; tarefas ou critérios pendentes; ausência do relatório de evidências; seções obrigatórias vazias; ausência de capturas; imagens externas ou fora do diretório permitido; e referência a imagem inexistente. Qualquer cenário reprovado gera o resultado `VALIDAÇÃO REPROVADA` e impede a aprovação pela esteira.

Para cada issue executada, crie um arquivo Markdown `issue-numero-NUMERO.md` na raiz do projeto, substituindo `NUMERO` pelo número da issue. Crie também o relatório de evidências `docs/evidencia/issue-NUMERO.md`, usando como referência o [modelo de evidências](docs/evidencia/00-issue-TEMPLATE.md). Organize as capturas em `docs/evidencia/imagens/issue-NUMERO/` e inclua-as no relatório; siga a numeração sequencial do modelo, como `evidencia-01.png`.

Todo Pull Request deve seguir o [template de Pull Request](.github/PULL_REQUEST_TEMPLATE.md) e tratar uma issue principal. Informe a issue com `Closes #NUMERO`, descreva resumidamente a implementação, indique o caminho do relatório de evidências e registre os testes realizados e seus resultados. O workflow também consulta a issue vinculada e exige que as tarefas e os critérios de aceite estejam marcados como concluídos. Ele verifica se o relatório contém as seções obrigatórias e se as imagens Markdown referenciadas existem no repositório, dentro de `docs/evidencia/`. Antes de enviar, confirme no checklist que a implementação e a documentação estão completas, que as evidências foram criadas, que as capturas foram adicionadas e verificadas, e declare que a implementação atende aos critérios de aceite e que as evidências correspondem ao trabalho. O PR só será aprovado e poderá ser integrado à branch `main` quando essas validações forem aprovadas.

[⬆️ Voltar ao topo](#topo)


---


<a id="en"></a>

## 🇺🇸 English


### 📌 About the project

**Adventure Works** was developed during the **"Advanced Power BI Techniques"** course, taught by Karine Lago.

Its goal is to demonstrate the integration of a consolidated data source with Power BI Power Query and turn the data into useful dashboard information.


### 🗂️ Data source

The project's current source is the [consolidated `adventure_works_simulado.xlsx` workbook](data/adventure_works_simulado.xlsx). It combines the previously separate files into 9 related sheets: customer, item and state dimensions, order facts, annual price/cost, population, annual customer/item facts and annual indicators.

- **Delivery value:** one source for Power BI and Tableau, with a model ready for refresh and less manual integration work.
- **Consolidated content:** real order and customer data, plus synthetic complements for discounts, freight, deadlines, prices and costs.
- **Caution:** synthetic data improves the demonstration context but does not represent the company's real operational performance.

This change is documented in the [issue #4 evidence report](docs/evidencia/issue-4.md) and removes the need to maintain the original source files separately.


### 📊 Data context and dictionary

After the initial project setup, issue #2 inventoried the available datasets and created the [data dictionary and business rules](docs/dicionario-de-dados.md). **Despite its #2 issue number, this work was executed after issues #15 through #23, which prepared the initial configuration, governance and Pull Request validation.**

The consolidated context separates source type and reliability:

| Source | Sheets in the consolidated workbook | Usage |
|---|---|---|
| Real | `dClientes`, `dItem`, `dEstado`, `fPedidos`, `fPopulacao`, `fClienteAno` | May support decisions on volume, orders, active customers and repeat purchases, subject to the documented limitations |
| Synthetic | Price, cost, discount, freight and deadline complements in `fPedidos` and `fPrecoCustoAno` | Use only to test the model; it does not represent real operations |
| Mixed | `fItemAno` and `fIndicadoresAno` | Combines real and synthetic data and must not be presented as operational evidence |

The synthetic data adds discounts, shipping, deadlines, prices and costs to enable metric creation. The dictionary documents fields, relationships, business rules, indicators, reading precautions and items that still need validation. See the [issue #2 evidence report](docs/evidencia/issue-2.md) for the inventory and synthetic-data process.


### 🎯 Business questions and KPI catalogue

In issue #3, the data dictionary was turned into a single reference for business questions, general rules and indicators, documented in [Sales KPI Rules](docs/kpis.md). This step consolidated the calculation of 13 KPIs before implementation in the report and reduced ambiguity about periods, currency, discounts, margins and operational indicators.

The reference rules are: `Data Pedido` (order date) defines the period; comparative calculations use the same prior period; percentages are calculated from sums; a zero denominator returns "not applicable"; and the incomplete 2017 year compares January through July with the previous year.

| P | KPI | Summary formula | Source | Reference |
|---|---|---|---|---|
| 1 | Net revenue | Sum of gross revenue less discount | Mixed | R$ 2,842,797 |
| 1 | Revenue growth | (Current revenue - previous revenue) / Previous revenue | Mixed | +44.3% in 2016/2015 |
| 1 | Gross margin % | (Net revenue - total cost) / Net revenue | Mixed | 37.7% |
| 1 | Orders | Distinct order count | Real | 4,995 |
| 1 | Average ticket | Net revenue / orders | Mixed | R$ 569.13 |
| 1 | On-time delivery % | On-time shipments / orders with an elapsed deadline | Synthetic | 92.1% |
| 2 | Average time to shipment | Average days between order and shipment | Mixed | 4.80 days |
| 2 | Weighted average discount | Discount amount / gross revenue | Mixed | 4.2% |
| 2 | Active customers | Distinct customers with an order | Real | 100 |
| 2 | Repeat purchase rate | Customers with 2+ orders / active customers | Real | 100% |
| 2 | Top 10 concentration | Revenue of the 10 highest items / total revenue | Mixed | 3.2% |
| 3 | Items per order | Total quantity / distinct orders | Real | 4.34 |
| 3 | Freight as a percentage of revenue | Total freight / net revenue | Mixed | 9.5% |

KPIs that use price, cost, discount, freight, deadline or shipment date depend on synthetic data and must not support current operational decisions. Targets, alert thresholds, update frequency and replacement of synthetic data with real data remain pending. See the [issue #3 evidence report](docs/evidencia/issue-3.md) and the complete catalogue in [docs/kpis.md](docs/kpis.md).


### ⚙️ Development

1. **Connection:** `adventure_works_simulado.xlsx` connected to Power Query with M language.
2. **Preparation:** consolidated data organized into dimensions and facts, reducing manual integration.
3. **Modeling:** relationships, measures and calculated columns, using programming logic and DAX formulas.
4. **Visualization:** a more harmonious and sustainable dashboard, with few or almost no tables, while still presenting critical information.


### 🔀 Project flow
 
```mermaid
flowchart TD
    A[("Consolidated workbook<br/>adventure_works_simulado.xlsx")] --> B["Power Query<br/>M language connection"]
    B --> C["Modeling<br/>Relationships"]
    C --> D["DAX<br/>Measures and calculated columns"]
    D --> E["Dashboard<br/>Homepage, buttons, guides and visuals"]
    U["Unsplash<br/>Images"] --> E
    E --> F(["Web publishing<br/>Power BI"])
```


### ✨ Features

- Homepage
- Buttons
- Informative guides
- A variety of Power BI visuals


### 💼 Value delivered and business gains
 
The project turns the consolidated workbook into a visual, navigable view to support decision-making. Applied to a real scenario, the solution can deliver:
 
| Value delivered | Potential business gain |
|---|---|
| Product and order information brought together in a dashboard | A clearer view of the operation |
| Visuals instead of long tables | Faster reading and interpretation |
| DAX measures with rules defined in the model | Consistently calculated indicators |
| Structured connection in Power Query | Less manual work to update analyses |
| Homepage, buttons and informative guides | More intuitive use for non-technical people |
| Web publishing | Easier access and sharing |
 
> **Note:** as this is a study project based on a fictitious company, these gains are potential and have not been measured.


### 🛠️ Technologies used

| Technology | Purpose |
|---|---|
| Power BI | Dashboard development |
| Consolidated Excel workbook | Single source for Power BI and Tableau |
| M language | Data connection in Power Query |
| DAX | Measures and calculated columns |
| Unsplash | Royalty-free images |


### 🔗 Access

The dashboard is available at: [Adventure Works](https://app.powerbi.com/view?r=eyJrIjoiMWE4NzgzZjItN2NmMS00NzZhLWIwNWEtNzUyMTU2OTMwNWNmIiwidCI6ImNmNzJlMmJkLTdhMmItNDc4My1iZGViLTM5ZDU3YjA3Zjc2ZiIsImMiOjR9&embedImagePlaceholder=true)


### 📚 Lessons learned

Since I already work with Power BI daily, I decided to go a step beyond the course and apply a more refined design, aiming to break the paradigm that Power BI is just a "prettier" version of Microsoft Excel.


### 🔀 Issues and Pull Requests

**Issue numbering and project chronology:** issue #2, titled _[Data] Inventory the database and create the data dictionary_, was carried out after issues #15 through #23. The latter issues prepared the project's initial setup, governance and Pull Request validation; the lower issue number does not indicate an earlier execution.

Issues #2 and #3 shaped the analytical content: issue #2 created the inventory and data dictionary, while issue #3 consolidated the business questions and rules for all 13 KPIs in the [docs/kpis.md](docs/kpis.md) catalogue.

Issue #4 consolidated the datasets into `adventure_works_simulado.xlsx`, establishing one source for Power BI and Tableau and reducing maintenance caused by multiple files. See the [issue #4 evidence report](docs/evidencia/issue-4.md).

Issues #19 and #20 established a standardized and automated Pull Request delivery process. Issue #19 introduced the evidence report template at `docs/evidencia/00-issue-TEMPLATE.md`. Issue #20 added the `.github/workflows/validate-pr.yml` workflow, which runs its validations when a PR is opened, updated, reopened, or edited.

Issue #21 consolidated this governance by configuring protection for the `main` branch and making the status check mandatory. It included tests for incomplete files, fields and information, as well as validation of inconsistent information. The Pull Requests completed throughout the process verified that GitHub Actions was configured as expected and prevented incomplete or inconsistent content from reaching the primary branch.

Issue #22 completed homologation of PR validation scenarios 01 through 09. The tests covered incomplete files and fields, as well as missing evidence files. Failures were documented with visual evidence, and the results confirmed that the PR pipeline is consistent with the established delivery requirements. See the [issue #21 report](docs/evidencia/issue-21.md) and [issue #22 report](docs/evidencia/issue-22.md).

#### Pull Request acceptance criteria

The [Pull Request validation workflow](.github/workflows/validate-pr.yml) runs when a PR is opened, updated, reopened, or edited and applies the following criteria:

| Code | Automated criterion |
|---|---|
| VAL-001 | The PR body must contain exactly one valid `Closes #NUMERO` reference; missing or multiple references are rejected. |
| VAL-002 | The referenced number must belong to an existing repository Issue, not another Pull Request, and the GitHub API query must return valid data. |
| VAL-003 | The Issue must contain valid checklists in the `Tarefas` and `Critérios de aceite` sections, with no pending tasks. |
| VAL-004 | The `docs/evidencia/issue-NUMERO.md` file must exist and use the primary Issue number. |
| VAL-005 | The report must contain content in `Identificação`, `Descrição da implementação`, `Soluções técnicas adotadas`, `Testes realizados`, `Evidências visuais`, and `Resultado final`. |
| VAL-006 | The report must reference local Markdown screenshots. Images cannot be external, cannot be outside `docs/evidencia/`, and must physically exist in the repository. |

Homologation scenarios 01 through 09 cover missing `Closes #NUMERO`; multiple linked Issues; nonexistent references or references to another Pull Request; pending tasks or acceptance criteria; missing evidence reports; empty required sections; missing screenshots; external or out-of-directory images; and referenced images that do not exist. Any failed scenario produces `VALIDAÇÃO REPROVADA` and prevents approval by the pipeline.

For each completed issue, create a Markdown file named `issue-numero-NUMERO.md` in the project root, replacing `NUMERO` with the issue number. Also create the evidence report at `docs/evidencia/issue-NUMERO.md`, using the [evidence template](docs/evidencia/00-issue-TEMPLATE.md) as a guide. Store screenshots in `docs/evidencia/imagens/issue-NUMERO/` and include them in the report; follow the template's sequential naming, such as `evidencia-01.png`.

Every Pull Request must follow the [Pull Request template](.github/PULL_REQUEST_TEMPLATE.md) and cover one primary issue. Reference it with `Closes #NUMERO`, summarize the implementation, provide the evidence report path, and document the tests performed and their results. The workflow also queries the linked issue and requires its tasks and acceptance criteria to be marked complete. It checks that the evidence report contains the required sections and that all referenced Markdown images exist in the repository under `docs/evidencia/`. Before submitting, confirm in the checklist that implementation and documentation are complete, evidence has been created, screenshots have been added and verified, and state that the implementation meets the acceptance criteria and the evidence matches the work. A PR is eligible for approval and merge into the `main` branch only after these validations pass.

[⬆️ Back to top](#topo)
