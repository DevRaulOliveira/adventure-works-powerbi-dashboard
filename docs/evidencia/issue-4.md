# Evidências da Issue #4

## 1. Identificação

- Issue: #4
- Título: [Dados] Preparar uma fonte comum para Power BI e Tableau
- Pull Request: chore/4-preparacao-da-fonte-de-dados

## 2. Descrição da implementação

A entrega dessa tarefa concluiu a organização e normalização dos dados a serem utilizados no projeto no arquivo *adventure_works_simulado.xlsx*. Essa mudança unificou os conteúdos dos arquivos a seguir em uma fonte de dados unica para o desenvolvimento de relatórios. Por isso a relação de arquivos a seguir foi excluida após a conclusão do processo, sendo eles:
- itens_preco_custo_SINTETICO.xlsx
- pedidos_lt_1.xlsx
- pedidos_lt_2.xlsx
- pedidos_lt_3.xlsx
- pedidos_lt_4.xlsx
- pedidos_lt_5.xlsx
- populacao_2019.xlsx
- indicadores_SIMULADOS.xlsx
- pedidos_complemento_SINTETICO.xlsx
- populacao_2001_2018.xlsx

O arquivo com os dados consolidados, contou com a inclusão de dados sintéticos, medida que ampliou o escopo do projeto e aumentou a aderencia do objeto de estudo a cenários reais.

## 3. Soluções técnicas adotadas

A entrega desta tarefa necessitou da analise e entendimento dos dados e suas respetivas limitações de escopo de dados. Por isso após o entendimento desse contexto foi utilizado o Claude Code para realizar a geração de dados sintéticos que complementassem o contexto de dados afim de ter maior aderencia com os cenários reais das equipes de negócio, por isso foram criados uma série de indicadores com essa finalidade, como amplitude de contextos por pedidos, preço de custo por pedido, ticket médio, entre outros de forma a amplicar o contexto da entrega do relatório comercial.

## 4. Testes realizados

Os testes focaram exclusivamente em entender os cenários de valor atingíveis com os dados atuais do projeto e após a identificação do GAP, foram se introduzidos dados sintéticos ao cenário do projeto.

## 5. Evidências visuais

### Evidência 01

![Relação com todos os arquivos de fontes de dados](./imagens/issue-4/issue-4-1.png)

### Evidência 02

![Escopo com os dados excluidos e consolidados em um arquivo único](./imagens/issue-4/issue-4-2.png)


### Evidência 03

![Arquivo com os dados consolidados do relatório](./imagens/issue-4/issue-4-3.png)


## 6. Resultado final

O entendimento dos dados e definição do escopo de negócio, permitiu a consolidação das informações em um arquivo unico pronto para ser utilizado como fonte de dados do projeto. Essa mudança trouxe arquivos sintéticos que agregam para a obtenção de valor com o projeto e otimizam questões de performance, visto que os dados estão em estado de pronto para a geração de indicadores no projeto.

## 7. Conclusão

Os dados apresentam nível de maturidade aptos para o desenvolvimento do relatório atendendo as expectativas esperadas.