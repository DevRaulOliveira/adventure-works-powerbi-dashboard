# Evidências da Issue #44

## 1. Identificação

- Issue: #47
- Título: [Bug] Alteração da estrutura de validate-pr
- Pull Request: fix/47-alteração-validate-pr

## 2. Descrição da implementação

Ajuste realizado no script validate PR, aumentando a flexibilidade de aceite de issues.


## 3. Soluções técnicas adotadas

Alteração do parâmetro "exigeCheckBox" na etapa de critérios de aceite e adição da sessão de riscos e impactos da entrega.

## 4. Testes realizados

Serão realizados durante o momento de deploy

## 5. Evidências visuais

### Evidência 01

![Implantação de flexibilidade de estrutura de issue](./imagens/issue-47/issue-47.png)


## 6. Resultado final

A implantação reduziu os impactos durante a realização dos PRs, sem gerar impacto na qualidade dos entregáveis, visto que o modelo atual gerava grandes restrições na escrita de issue no Git Hub.

## 7. Conclusão

A alteração visa gerar ganho de eficiência nas tarefas.