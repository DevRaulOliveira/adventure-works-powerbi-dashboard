<a id="topo"></a>

# Adventure Works

<img width="1790" height="870" alt="Dashboard Adventure Works" src="https://github.com/user-attachments/assets/f0ce0797-f2f0-4e3d-b127-216225b2fe8c" />

---

## 📌 Sobre o projeto

O **Adventure Works** é um projeto de Business Intelligence que integra uma fonte de dados consolidada ao Power BI, trata essas informações no Power Query e as apresenta em um dashboard navegável, voltado ao apoio à tomada de decisão.

O desenvolvimento é conduzido por demandas registradas em issues, com entregáveis documentados, evidências e validação automatizada dos Pull Requests.


## 🗂️ Fonte de dados

A base atual do projeto é o [arquivo consolidado `adventure_works_simulado.xlsx`](data/adventure_works_simulado.xlsx). Ele reúne, em 9 abas relacionadas, os dados antes distribuídos em arquivos separados: dimensões de clientes, itens e estados; fatos de pedidos, preço/custo anual, população, clientes/itens anuais e indicadores anuais.

- **Valor da entrega:** fonte única para Power BI e Tableau, com o modelo pronto para atualização e menos trabalho manual de integração.
- **Conteúdo consolidado:** informações reais de pedidos e clientes, além de complementos sintéticos para descontos, frete, prazos, preços e custos.
- **Observação:** os dados sintéticos ampliam o contexto de demonstração, mas não representam o desempenho operacional real da empresa.

A mudança está registrada na [evidência da issue #4](docs/evidencia/issue-4.md) e elimina a necessidade de manter os arquivos originais separados.


## 📊 Contexto e dicionário de dados

A issue #2 realizou o inventário das bases disponíveis e criou o [dicionário de dados e regras de negócio](docs/dicionario-de-dados.md).

O contexto consolidado separa a origem e a confiabilidade das informações:

| Origem | Abas no workbook consolidado | Uso |
|---|---|---|
| Real | `dClientes`, `dItem`, `dEstado`, `fPedidos`, `fPopulacao`, `fClienteAno` | Pode embasar decisões sobre volume, pedidos, clientes ativos e recompra, respeitadas as limitações documentadas |
| Sintética | Complementos de preço, custo, desconto, frete e prazo em `fPedidos` e `fPrecoCustoAno` | Deve ser usada somente para testar o modelo; não representa a operação real |
| Mista | `fItemAno` e `fIndicadoresAno` | Combina dados reais e sintéticos e não deve ser tratada como evidência operacional |

Os dados sintéticos complementam descontos, frete, prazos, preços e custos para viabilizar a criação das métricas. O dicionário documenta campos, relacionamentos, regras de negócio, indicadores, cuidados de leitura e pendências de validação. O processo de inventário e geração dos dados sintéticos está descrito no [relatório da issue #2](docs/evidencia/issue-2.md).


## 🎯 Perguntas de negócio e catálogo de KPIs

Na issue #3, o dicionário de dados foi transformado em uma base única de perguntas de negócio, regras gerais e indicadores, documentada em [Regras dos KPIs de Vendas](docs/kpis.md). Essa etapa consolidou o cálculo dos 13 KPIs antes da implementação no relatório e reduziu ambiguidades sobre período, moeda, desconto, margens e indicadores operacionais.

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

Consulte o [relatório da issue #3](docs/evidencia/issue-3.md) e o [catálogo completo](docs/kpis.md).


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

Entregas concluídas, em ordem de execução. A numeração das issues não indica a cronologia.

| Marco | Issues | Entregável | Evidência | Status |
|---|---|---|---|---|
| Configuração e governança | #15 a #23 | Configuração inicial, modelo de evidências, validação de PRs e proteção da `main` | [#21](docs/evidencia/issue-21.md), [#22](docs/evidencia/issue-22.md) | ✅ Concluído |
| Inventário dos dados | #2 | Dicionário de dados e regras de negócio | [#2](docs/evidencia/issue-2.md) | ✅ Concluído |
| Definição dos indicadores | #3 | Catálogo com 13 KPIs | [#3](docs/evidencia/issue-3.md) | ✅ Concluído |
| Consolidação da fonte | #4 | Workbook único para Power BI e Tableau | [#4](docs/evidencia/issue-4.md) | ✅ Concluído |

### Pontos em aberto

- [ ] Definir metas e limites de alerta dos KPIs.
- [ ] Definir a frequência de atualização.
- [ ] Substituir os dados sintéticos por dados reais.

<!--
Como atualizar esta seção:
1. Ao concluir uma issue, adicione uma linha ao final da tabela, com o link da evidência.
2. Para demandas abertas, use o status "🔄 Em andamento" ou "📋 Planejado".
3. Marque ou remova os pontos em aberto resolvidos.
-->


## 🔀 Issues e Pull Requests

As issues #15 a #23 prepararam a configuração inicial, a governança e a validação dos Pull Requests. As issues #2 e #3 estruturaram o conteúdo analítico, e a issue #4 consolidou as bases, reduzindo a manutenção associada à multiplicidade de arquivos.

As issues #19 e #20 estabeleceram um processo padronizado e automatizado para a entrega de Pull Requests. A issue #19 criou o [modelo de relatório de evidências](docs/evidencia/00-issue-TEMPLATE.md). A issue #20 adicionou o workflow de validação, executado quando um PR é aberto, atualizado, reaberto ou editado.

A issue #21 configurou a proteção da branch `main` e tornou o status check obrigatório. Foram testados arquivos, campos e informações incompletos ou inconsistentes. Os Pull Requests realizados confirmaram que o GitHub Actions impede a chegada desse conteúdo à branch principal.

A issue #22 homologou os cenários 01 a 09 da validação de PR. As falhas foram registradas na documentação e nos casos visuais, e os resultados confirmaram que a esteira está consistente com os requisitos de entrega. Consulte o [relatório da issue #21](docs/evidencia/issue-21.md) e o [relatório da issue #22](docs/evidencia/issue-22.md).

### Critérios de aceite de um Pull Request

O workflow [Validação de Pull Request](.github/workflows/validate-pr.yml) aplica os seguintes critérios:

| Código | Critério automatizado |
|---|---|
| VAL-001 | O corpo do PR deve conter exatamente uma referência válida `Closes #NUMERO`; referências ausentes ou múltiplas são rejeitadas. |
| VAL-002 | O número informado deve corresponder a uma Issue existente no repositório, não a um Pull Request, e a consulta deve retornar dados válidos pela API do GitHub. |
| VAL-003 | A Issue deve possuir checklists válidos nas seções `Tarefas` e `Critérios de aceite`, sem tarefas pendentes. |
| VAL-004 | Deve existir o arquivo `docs/evidencia/issue-NUMERO.md`, com o número da Issue principal. |
| VAL-005 | O relatório deve conter conteúdo nas seções `Identificação`, `Descrição da implementação`, `Soluções técnicas adotadas`, `Testes realizados`, `Evidências visuais` e `Resultado final`. |
| VAL-006 | O relatório deve referenciar capturas locais em Markdown. As imagens não podem ser externas, não podem estar fora de `docs/evidencia/` e precisam existir fisicamente no repositório. |

A homologação contempla: ausência de `Closes #NUMERO`; vinculação de mais de uma Issue; referência inexistente ou a outro Pull Request; tarefas ou critérios pendentes; ausência do relatório de evidências; seções obrigatórias vazias; ausência de capturas; imagens externas ou fora do diretório permitido; e referência a imagem inexistente. Qualquer cenário reprovado gera o resultado `VALIDAÇÃO REPROVADA` e impede a aprovação pela esteira.

### Como entregar uma issue

1. Crie o arquivo `issue-numero-NUMERO.md` na raiz do projeto, substituindo `NUMERO` pelo número da issue.
2. Crie o relatório `docs/evidencia/issue-NUMERO.md` com base no [modelo de evidências](docs/evidencia/00-issue-TEMPLATE.md).
3. Salve as capturas em `docs/evidencia/imagens/issue-NUMERO/` e inclua-as no relatório, com numeração sequencial (ex.: `evidencia-01.png`).
4. Abra o Pull Request seguindo o [template](.github/PULL_REQUEST_TEMPLATE.md), tratando uma issue principal com `Closes #NUMERO`.
5. Descreva resumidamente a implementação, indique o caminho do relatório e registre os testes e resultados.
6. Confirme no checklist que a implementação e a documentação estão completas, que as evidências e capturas foram criadas e verificadas, e que o trabalho atende aos critérios de aceite.

O workflow também exige que as tarefas e os critérios de aceite da issue vinculada estejam concluídos. O PR só poderá ser integrado à `main` após a aprovação de todas as validações.

[⬆️ Voltar ao topo](#topo)