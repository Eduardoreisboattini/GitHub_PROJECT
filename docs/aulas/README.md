# Aulas do Programming Progress Tracker — comece aqui

Esta é a **página de sequência**: ela mostra, em ordem, todas as aulas,
o que fazer em cada uma e como saber que você concluiu. Não precisa
adivinhar por onde começar nem o que vem depois.

## Como usar (vale para todas as aulas)

1. Faça **uma aula por dia útil**, na ordem da tabela abaixo. Não pule:
   cada aula usa o que a anterior ensinou.
2. Abra a aula e siga o **passo a passo numerado** dela, na ordem, sem
   pular passos. Cada passo diz o comando exato para digitar.
3. Compare a sua saída com a **saída esperada** mostrada na aula. Se for
   igual, o passo deu certo. Se for diferente, veja **Erros comuns** no
   fim da aula antes de continuar.
4. Faça o **exercício/modificação** da aula. É a sua modificação, com as
   suas mãos — é ela que transforma leitura em aprendizado.
5. Marque o **checkbox** da aula aqui nesta página (edite o arquivo e
   troque `- [ ]` por `- [x]`, ou anote no seu diário de bordo).
6. Escreva 3 linhas no [diário de bordo](../diario/README.md): o que o
   programa faz, o que você modificou e o que aprendeu.

> **Regra de ouro:** uma aula só está concluída quando o programa rodou
> no seu computador, a saída bateu com a esperada e você fez a sua
> modificação. Ler sem rodar não conta.

## Trilha 1 — Um programa por dia (aulas práticas)

| # | Aula | Pré-requisito | Tempo | Ao final você terá… | Concluída? |
|---|------|---------------|-------|---------------------|------------|
| 001 | [Python: analisador de logs e força bruta](dia-001-python-logs.md) | Python 3 instalado | 30–45 min | rodado um programa que conta falhas de login por usuário/IP e alerta força bruta; entendido dicionário e `Counter` | - [ ] |
| 002 | [Bash: o mesmo problema só com o terminal](dia-002-bash-logs.md) | Aula 001 + terminal Linux (ou WSL/Git Bash) | 30–45 min | resolvido o mesmo problema com `grep`, `awk`, `sort` e `uniq` ligados por pipe | - [ ] |
| 003 | [SQL: o exército de formigas vira banco de dados](dia-003-sql-formigas.md) | Aula 002 + SQLite instalado | 30–45 min | criado uma tabela, agrupado e somado com `GROUP BY`/`SUM` e disparado alerta com `HAVING` | - [ ] |
| 004 | [PowerShell: patrulha das formigas](dia-004-powershell-formigas.md) | Aula 003 + PowerShell (Windows) | 15–20 min | contado tentativas barradas com `Where-Object`, `Group-Object` e `Sort-Object` e disparado o alerta da rota principal | - [ ] |
| 005 | [Python: auditor de senha](dia-005-python-senha.md) | Aula 001 (função e lista) + Python 3 | 30–45 min | Uma função que avalia a senha em 5 critérios e devolve nota e dicas | - [ ] |
| 006 | [Bash: backup com data no nome](dia-006-bash-backup.md) | Aula 002 (terminal) + Bash | 30–45 min | Um script que compacta a pasta de documentos com a data no nome do arquivo | - [ ] |
| 007 | [SQL: para onde vai o dinheiro?](dia-007-sql-gastos.md) | Aula 003 (SQLite) | 30–45 min | Uma tabela de gastos somada por categoria, do maior para o menor | - [ ] |

**Sequência dos passos para concluir a Trilha 1:**

1. Instale/confira o Python 3 (`python3 --version`).
2. Faça a Aula 001 inteira, incluindo a modificação.
3. Faça a Aula 002 inteira — repare que é o **mesmo problema** da 001,
   resolvido com outra ferramenta. Comparar as duas é a lição.
4. Instale/confira o SQLite (`sqlite3 --version`).
5. Faça a Aula 003 inteira, incluindo a modificação.
6. Faça a Aula 004 inteira — o mesmo contar-e-alertar, agora no PowerShell do Windows.
7. Faça a Aula 005 inteira — agora a senha da cozinha precisa aguentar as formigas.
8. Faça a Aula 006 inteira — backup com data no nome, para nunca mais perder arquivo.
9. Faça a Aula 007 inteira — o último programa de 2026: para onde vai o dinheiro?
10. Com as sete marcadas, você já sabe ler log, filtrar no terminal e
   consultar banco de dados — a base do trabalho de suporte/infra e de
   segurança (SOC/blue team).

> ⚠️ **Estado atual:** o código da Aula 001 já está na `main`. O código
> das Aulas 002 e 003 está nos pull requests em rascunho
> [#3](https://github.com/Eduardoreisboattini/GitHub_PROJECT/pull/3) e
> [#4](https://github.com/Eduardoreisboattini/GitHub_PROJECT/pull/4),
> aguardando revisão. As páginas das aulas já estão completas; os
> comandos delas funcionam assim que esses PRs forem mesclados (ou
> direto nas branches dos PRs).

## Trilha 2 — GitHub do básico ao avançado (24 lições)

Uma lição curta (10–20 min) por dia útil, junto da sessão do programa
do dia, praticando neste repositório de verdade. A sequência completa,
com objetivo, passo a passo e como conferir cada lição, está em
**[Trilha de GitHub — 24 lições](trilha-github.md)**.

| Módulo | Lições | Você aprende a… |
|--------|--------|-----------------|
| 1 — Revisão do básico | 1–8 | fazer branch → commit → PR → merge sem pensar, com os conceitos nomeados |
| 2 — Intermediário | 9–17 | trabalhar como em equipe: issues, review, conflitos, Actions, Pages, perfil |
| 3 — Avançado | 18–24 | releases, segurança, API do GitHub, `gh` CLI e contribuir em projeto aberto |

**Sequência dos passos para concluir a Trilha 2:**

1. Comece pela Lição 1 na [trilha de GitHub](trilha-github.md) e avance
   uma por dia útil, na ordem — cada lição usa a anterior.
2. Em cada lição, faça a **prática no repositório** indicada nela, com o
   programa daquele dia. Nada de exercício de mentira.
3. Confira o item **"Como saber que deu certo"** da lição antes de
   marcar o checkbox dela na trilha.
4. Se uma lição não couber no dia (sobreaviso, cansaço), ela desliza
   para o próximo dia útil — sem acumular duas no mesmo dia.

## E depois?

- [Catálogo completo dos capítulos](../catalogo.md) — todas as pastas
  de estudo do repositório, por área.
- [Trilhas de estudo](../trilhas.md) — caminhos maiores (segurança/
  infra, fundamentos, web, dados).
- [Diário de bordo](../diario/README.md) — uma página por dia de
  programa.

Um programa por dia útil, rodando de verdade, com uma modificação sua.
Constância vence intensidade.
