# Evidências da Issue #NUMERO

## 1. Identificação

- Issue: #20
- Título: [CI] Implementar workflow de validação de PR e evidências (VAL-001 a VAL-007)
- Pull Request: chore/20-validador-prs

## 2. Descrição da implementação

Implantado o arquivo de validação de PRs que valida se existe um arquivo de evidencia criado com a respectiva documentação e também a presença do arquivo com captura de tela ou equivalente que ateste que o que foi solicitado de fato foi entregue.
Além disso foi adicionada a necessidade de validação dos checklist da respectiva tarefa no Git Hub Projects.

## 3. Soluções técnicas adotadas

Criação de arquivo yml ```validate-pr.yml```para garantir conformidade de requisitos da realização do PR.

## 4. Testes realizados

Não foram realizados testes ao longo do desenvolvimento, visto que é uma etapa que gera impacto no processo de deploy.

## 5. Evidências visuais

### Evidência 01

![Criação do validate-pr](./imagens/issue-20/issue-20.png)


## 6. Resultado final

A implantação dessa mudança adiciona mais uma camada de qualidade de padronização do processo de deploy na esteira principal do projeto.

## 7. Conclusão

A implantação do padrão minimo de aceite no processo de deploy visa mitigar impactos negativos na esteira principal do projeto.