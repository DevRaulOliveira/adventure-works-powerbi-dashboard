# Evidências da Issue #NUMERO

## 1. Identificação

- Issue: #15
- Título: [SetUp] Implementar governança e validação obrigatória de Pull Requests com GitHub Actions
- Pull Request: chore/02-validacao-pr-github-actions

## 2. Descrição da implementação

Foi realizada a criação dos repositórios e dos respectivos arquivos solicitados. Além da criação de um template voltado exclusivamente as issues, desta forma padronizando o PR

## 3. Soluções técnicas adotadas

Adição do script a seguir que contempla todos os requisitos técnicos de um arquivo de validação de pull requests usando Git Hub Acionts
```
name: Validação de Pull Request

on:
  pull_request:
    types:
      - opened
      - synchronize
      - reopened
      - edited

permissions:
  contents: read
  issues: read
  pull-requests: read

jobs:
  validar-pr:
    name: Validar PR e Evidências
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do repositório
        uses: actions/checkout@v4

      - name: Configurar Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'

      - name: Executar validações (VAL-001 a VAL-007)
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          GITHUB_REPOSITORY: ${{ github.repository }}
          PR_BODY: ${{ github.event.pull_request.body }}
        run: |
          node << 'EOF'
          const fs = require('fs');
          const path = require('path');

          const problemas = [];
          let issueNumber = null;

          const status = {
            issueIdentificada: false,
            tarefasConcluidas: false,
            evidenciaEncontrada: false,
            descricaoValidada: false,
            capturasEncontradas: false,
            imagensExistentes: false,
          };

          function imprimirResultadoFinal() {
            if (problemas.length === 0) {
              console.log('VALIDAÇÃO APROVADA\n');
              console.log('Issue identificada.');
              console.log('Todas as tarefas concluídas.');
              console.log('Arquivo de evidências encontrado.');
              console.log('Descrição da implementação validada.');
              console.log('Capturas de tela encontradas.');
              console.log('Arquivos de imagem existentes.\n');
              console.log('RESULTADO: APROVADO.');
              process.exit(0);
            } else {
              console.error('VALIDAÇÃO REPROVADA\n');
              if (issueNumber !== null) {
                console.error(`Issue: #${issueNumber}\n`);
              }
              console.error('Problemas encontrados:\n');
              for (const p of problemas) {
                console.error(`- ${p}`);
              }
              console.error('\nRESULTADO: REPROVADO.');
              process.exit(1);
            }
          }

          async function main() {
            const token = process.env.GITHUB_TOKEN;
            const repoFull = process.env.GITHUB_REPOSITORY || '';
            const prBody = process.env.PR_BODY || '';

            const [owner, repo] = repoFull.split('/');
            if (!owner || !repo) {
              problemas.push('Não foi possível identificar o repositório (GITHUB_REPOSITORY).');
              return imprimirResultadoFinal();
            }

            // ============================================================
            // VAL-001 — Identificação da Issue
            // ============================================================
            // Busca todas as ocorrências de "Closes #NUMERO" (case-insensitive)
            const closesRegex = /\bCloses\s+#(\d+)\b/gi;
            const matches = [];
            let m;
            while ((m = closesRegex.exec(prBody)) !== null) {
              matches.push(m[1]);
            }

            const uniqueIssues = [...new Set(matches)];

            if (uniqueIssues.length === 0) {
              problemas.push('Nenhuma referência válida "Closes #NUMERO" encontrada no corpo do Pull Request.');
              return imprimirResultadoFinal();
            }

            if (uniqueIssues.length > 1) {
              problemas.push(
                `Mais de uma Issue vinculada no PR (${uniqueIssues.map(n => '#' + n).join(', ')}). Informe exatamente uma Issue principal com "Closes #NUMERO".`
              );
              return imprimirResultadoFinal();
            }

            issueNumber = uniqueIssues[0];

            // ============================================================
            // VAL-002 — Consulta da Issue original via GitHub REST API
            // ============================================================
            const apiUrl = `https://api.github.com/repos/${owner}/${repo}/issues/${issueNumber}`;
            let issueData;
            try {
              const response = await fetch(apiUrl, {
                headers: {
                  'Authorization': `Bearer ${token}`,
                  'Accept': 'application/vnd.github+json',
                  'X-GitHub-Api-Version': '2022-11-28',
                  'User-Agent': 'pr-validation-workflow'
                }
              });

              if (!response.ok) {
                problemas.push(`Não foi possível consultar a Issue #${issueNumber} no repositório ${owner}/${repo} (HTTP ${response.status}).`);
                return imprimirResultadoFinal();
              }

              issueData = await response.json();
            } catch (err) {
              problemas.push(`Erro ao consultar a GitHub REST API para a Issue #${issueNumber}: ${err.message}`);
              return imprimirResultadoFinal();
            }

            // Verifica se o identificador corresponde a uma Issue e não a um Pull Request
            if (issueData.pull_request) {
              problemas.push(`A referência #${issueNumber} corresponde a um Pull Request, e não a uma Issue.`);
              return imprimirResultadoFinal();
            }

            status.issueIdentificada = true;
            const issueBody = issueData.body || '';

            // ============================================================
            // VAL-003 — Validação das tarefas e critérios de aceite
            // ============================================================
            // Captura checklists Markdown em qualquer nível de indentação (listas aninhadas)
            // Suporta "-", "*" ou "+" como marcadores
            const checklistRegex = /^[ \t]*[-*+]\s+\[([ xX])\]\s+(.*)$/gm;
            const tarefasEncontradas = [];
            const tarefasPendentes = [];

            // Remove blocos de código para evitar falsos positivos
            const issueBodySemCodigo = issueBody.replace(/```[\s\S]*?```/g, '');

            let taskMatch;
            while ((taskMatch = checklistRegex.exec(issueBodySemCodigo)) !== null) {
              const marcada = taskMatch[1].toLowerCase() === 'x';
              const texto = taskMatch[2].trim();
              tarefasEncontradas.push({ marcada, texto });
              if (!marcada) {
                tarefasPendentes.push(texto);
              }
            }

            // Verifica também se existem seções "Tarefas" e "Critérios de aceite" com checklists
            function extrairSecao(markdown, tituloRegex) {
              const lines = markdown.split(/\r?\n/);
              let inside = false;
              let currentLevel = 0;
              const content = [];

              for (const line of lines) {
                const headingMatch = line.match(/^(#{1,6})\s+(.+)$/);
                if (headingMatch) {
                  const level = headingMatch[1].length;
                  const title = headingMatch[2].trim();
                  if (!inside && tituloRegex.test(title)) {
                    inside = true;
                    currentLevel = level;
                    continue;
                  } else if (inside && level <= currentLevel) {
                    break;
                  }
                }
                if (inside) {
                  content.push(line);
                }
              }
              return content.join('\n');
            }

            const secaoTarefas = extrairSecao(issueBodySemCodigo, /^tarefas\b/i);
            const secaoCriterios = extrairSecao(issueBodySemCodigo, /^crit[eé]rios\s+de\s+aceite\b/i);

            const checklistLocalRegex = /^[ \t]*[-*+]\s+\[([ xX])\]\s+(.*)$/gm;

            if (tarefasEncontradas.length === 0) {
              problemas.push(`A Issue #${issueNumber} não possui checklists (tarefas/critérios de aceite) válidas.`);
            } else {
              if (!secaoTarefas || !checklistLocalRegex.test(secaoTarefas)) {
                problemas.push(`A Issue #${issueNumber} não possui tarefas válidas na seção "Tarefas".`);
              }
              checklistLocalRegex.lastIndex = 0;
              if (!secaoCriterios || !checklistLocalRegex.test(secaoCriterios)) {
                problemas.push(`A Issue #${issueNumber} não possui checklists válidas na seção "Critérios de aceite".`);
              }

              if (tarefasPendentes.length > 0) {
                problemas.push(`Existem ${tarefasPendentes.length} tarefa(s)/critério(s) pendente(s) na Issue #${issueNumber}:`);
                for (const t of tarefasPendentes) {
                  problemas.push(`  [Pendente] ${t}`);
                }
              } else {
                status.tarefasConcluidas = true;
              }
            }

            // ============================================================
            // VAL-004 — Existência do arquivo de evidências
            // ============================================================
            const evidenciaRelPath = path.posix.join('docs', 'evidencia', `issue-${issueNumber}.md`);
            const evidenciaFullPath = path.resolve(process.cwd(), evidenciaRelPath);

            if (!fs.existsSync(evidenciaFullPath) || !fs.statSync(evidenciaFullPath).isFile()) {
              problemas.push(`Arquivo de evidências não encontrado: ${evidenciaRelPath}`);
              return imprimirResultadoFinal();
            }

            status.evidenciaEncontrada = true;
            const evidenciaContent = fs.readFileSync(evidenciaFullPath, 'utf8');
            const evidenciaDir = path.dirname(evidenciaFullPath);

            // ============================================================
            // VAL-005 — Validação do conteúdo do arquivo de evidências
            // ============================================================
            const secoesObrigatorias = [
              { nome: 'Identificação', regex: /^(\d+\.?\s*)?identifica[cç][aã]o\b/i },
              { nome: 'Descrição da implementação', regex: /^(\d+\.?\s*)?descri[cç][aã]o\s+da\s+implementa[cç][aã]o\b/i },
              { nome: 'Soluções técnicas adotadas', regex: /^(\d+\.?\s*)?solu[cç][oõ]es\s+t[eé]cnicas\s+adotadas\b/i },
              { nome: 'Testes realizados', regex: /^(\d+\.?\s*)?testes\s+realizados\b/i },
              { nome: 'Evidências visuais', regex: /^(\d+\.?\s*)?evid[eê]ncias\s+visuais\b/i },
              { nome: 'Resultado final', regex: /^(\d+\.?\s*)?resultado\s+final\b/i },
            ];

            let todasSecoesValidas = true;

            for (const secao of secoesObrigatorias) {
              const conteudoSecao = extrairSecao(evidenciaContent, secao.regex);
              // Remove comentários HTML e espaços em branco para validar conteúdo real
              const conteudoLimpo = conteudoSecao
                .replace(/<!--[\s\S]*?-->/g, '')
                .replace(/\s+/g, '')
                .trim();

              if (!conteudoSecao || conteudoLimpo.length === 0) {
                problemas.push(`A seção obrigatória "${secao.nome}" está ausente ou sem conteúdo em ${evidenciaRelPath}.`);
                todasSecoesValidas = false;
              }
            }

            if (todasSecoesValidas) {
              status.descricaoValidada = true;
            }

            // ============================================================
            // VAL-006 — Validação das capturas de tela
            // ============================================================
            const imgRegex = /!\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;
            const imagensRef = [];
            let imgMatch;

            // Remove blocos de código do arquivo de evidência antes de procurar imagens
            const evidenciaSemCodigo = evidenciaContent.replace(/```[\s\S]*?```/g, '');

            while ((imgMatch = imgRegex.exec(evidenciaSemCodigo)) !== null) {
              imagensRef.push(imgMatch[1].trim());
            }

            if (imagensRef.length === 0) {
              problemas.push(`Nenhuma captura de tela (imagem Markdown) encontrada em ${evidenciaRelPath}.`);
            } else {
              status.capturasEncontradas = true;
              const repoRoot = path.resolve(process.cwd());
              const allowedBaseDir = path.resolve(repoRoot, 'docs', 'evidencia');
              let todasImagensOk = true;

              for (const rawImgPath of imagensRef) {
                // Rejeita imagens externas (http://, https://, data:, //)
                if (/^(https?:)?\/\//i.test(rawImgPath) || /^data:/i.test(rawImgPath)) {
                  problemas.push(`Imagem externa não permitida em ${evidenciaRelPath}: ${rawImgPath}`);
                  todasImagensOk = false;
                  continue;
                }

                // Resolve o caminho relativo ao diretório do arquivo de evidências
                const resolvedImgPath = path.resolve(evidenciaDir, rawImgPath);

                // Bloqueia path traversal / caminhos fora de docs/evidencia/
                const relativeToAllowed = path.relative(allowedBaseDir, resolvedImgPath);
                if (relativeToAllowed.startsWith('..') || path.isAbsolute(relativeToAllowed)) {
                  problemas.push(`Caminho de imagem fora do diretório permitido (docs/evidencia/): ${rawImgPath}`);
                  todasImagensOk = false;
                  continue;
                }

                // Verifica existência física do arquivo
                if (!fs.existsSync(resolvedImgPath) || !fs.statSync(resolvedImgPath).isFile()) {
                  problemas.push(`Arquivo de imagem referenciado não existe no repositório: ${rawImgPath}`);
                  todasImagensOk = false;
                }
              }

              if (todasImagensOk) {
                status.imagensExistentes = true;
              }
            }

            return imprimirResultadoFinal();
          }

          main();
```

## 4. Testes realizados

Não foram realizados testes, apenas a aplicação das configurações solicitadas.

## 5. Evidências visuais

### Evidência 01

![Criação de diretorios e branch](./imagens/issue-15/evidencia-01.png)

### Evidência 02



## 6. Resultado final

Após a criação dos respectivos conteúdos a validação dos PRs será feita utilizando o recurso Git Hub Actions, desta forma um PR só será aprovado se possuir os requisitos necessários

## 7. Conclusão

A estrutura solicitada foi implantada e encaminhada para a aprovação e análise.