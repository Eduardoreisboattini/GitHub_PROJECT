# Trilha de GitHub — 24 lições, uma por dia útil

⬅️ Voltar para a [sequência de aulas](README.md)

Uma lição curta (10–20 min) por dia útil, junto da sessão do programa do dia, praticando **neste repositório de verdade** — nada de exercício de mentira. Faça na ordem: cada lição usa a anterior. Marque o checkbox ao concluir; se uma lição não couber no dia, ela desliza para o próximo dia útil, sem acumular.


## Módulo 1 — Revisão do básico (lições 1–8)

*Voltar a fazer branch → commit → PR → merge sem pensar, com os conceitos nomeados.*


### Lição 1 — Repositório, clone e `main`

**Conceito:** Entender onde mora o código: repositório é a casa do projeto, `main` é a versão oficial, clone é a cópia na sua máquina.

**Passo a passo:**

1. Abra o GitHub_PROJECT no GitHub e reconheça as pastas: capítulos `#...`, biblioteca em `docs/`, aulas em `docs/aulas/`.
2. No terminal, clone ou atualize: `git clone https://github.com/Eduardoreisboattini/GitHub_PROJECT.git` (ou `git pull` se já tiver).
3. Confira em que branch você está: `git branch` — o asterisco marca a atual, deve ser `main`.

**Como saber que deu certo:** Você sabe apontar onde fica a biblioteca, onde ficam as aulas e dizer o que é a `main`.

- [ ] Lição 1 concluída

### Lição 2 — Commit: foto do código com legenda

**Conceito:** Commit é uma foto do projeto num momento, com uma mensagem que conta o que mudou e por quê.

**Passo a passo:**

1. Faça a modificação do programa do dia.
2. Veja o que mudou: `git status` e `git diff`.
3. Registre: `git add <arquivo>` e `git commit -m "Dia 005: <o que você fez>"`.

**Como saber que deu certo:** `git log --oneline -3` mostra seu commit no topo, com mensagem que você entende relendo depois.

- [ ] Lição 2 concluída

### Lição 3 — Branch: rascunho seguro

**Conceito:** Branch é uma linha de trabalho paralela: você experimenta sem mexer na versão oficial (`main`).

**Passo a passo:**

1. Crie a branch do dia: `git checkout -b dia-005-<tema>`.
2. Confira: `git branch` mostra o asterisco na branch nova.
3. Trabalhe e faça o commit do dia nela (Lição 2).

**Como saber que deu certo:** Você está na branch do dia e a `main` continua intacta (`git checkout main` volta sem suas mudanças).

- [ ] Lição 3 concluída

### Lição 4 — Push e pull: computador ↔ GitHub

**Conceito:** Push envia seus commits para o GitHub; pull traz os de lá para sua máquina. É a conversa entre os dois.

**Passo a passo:**

1. Envie a branch: `git push -u origin dia-005-<tema>`.
2. Abra o repositório no site e confira a branch lá.
3. Volte para a `main` e atualize: `git checkout main && git pull`.

**Como saber que deu certo:** Sua branch aparece no GitHub com o commit do dia.

- [ ] Lição 4 concluída

### Lição 5 — Pull Request: propor a mudança

**Conceito:** PR é o pedido formal: 'quero juntar esta branch na main, e aqui está o porquê'. É onde o trabalho é revisado.

**Passo a passo:**

1. No GitHub, abra um PR da branch do dia para a `main` (ou `gh pr create`).
2. Escreva título claro e descrição: o que o programa faz, o que você modificou, como rodar.
3. Confira a aba Files changed: só entra o que você quis.

**Como saber que deu certo:** PR aberto, descrição completa, sem arquivo estranho no diff. (Conta para o selo Pull Shark ao mesclar.)

- [ ] Lição 5 concluída

### Lição 6 — Merge: fechar o ciclo

**Conceito:** Merge junta a branch na `main`. Merge commit mantém a história; squash resume em um commit; rebase reescreve em linha reta.

**Passo a passo:**

1. No PR, escolha **Merge pull request** e confirme.
2. Apague a branch mesclada (botão Delete branch).
3. Local: `git checkout main && git pull` para trazer o resultado.

**Como saber que deu certo:** O programa do dia está na `main` no site e na sua máquina. Mesclar sem revisão rende o selo **YOLO**.

- [ ] Lição 6 concluída

### Lição 7 — `.gitignore` e README

**Conceito:** `.gitignore` lista o que nunca entra no repositório (lixo, segredos, arquivos temporários). README é a porta de entrada: quem chega entende o projeto em 1 minuto.

**Passo a passo:**

1. Abra o `.gitignore` e o `README.md` da raiz.
2. Confira se o README aponta para `docs/aulas/` (comece aqui).
3. Se algo estiver faltando, ajuste via branch + PR (ciclo das Lições 3–6).

**Como saber que deu certo:** Quem abre o repositório sabe por onde começar sem perguntar a ninguém.

- [ ] Lição 7 concluída

### Lição 8 — Histórico e desfazer sem medo

**Conceito:** `git log` conta a história; `git restore` desfaz alteração não commitada; `git revert` desfaz um commit já feito, sem apagar a história.

**Passo a passo:**

1. Leia o histórico: `git log --oneline -10`.
2. Veja um commit específico: `git show <hash>`.
3. Teste desfazer: altere um arquivo, `git restore <arquivo>`, confira que voltou.

**Como saber que deu certo:** Você sabe responder 'o que mudou, quando e como desfazer' sem pânico.

- [ ] Lição 8 concluída

## Módulo 2 — Intermediário (lições 9–17)

*Trabalhar como em equipe, mesmo sozinho — e deixar o repositório apresentável.*


### Lição 9 — Issues: anotar tarefa, bug e ideia

**Conceito:** Issue é o caderno de tarefas do repositório: cada uma descreve um trabalho, com etiqueta (label) e responsável.

**Passo a passo:**

1. Crie uma issue real (ex.: 'Organizar pastas antigas — lote 1').
2. Escreva o que precisa ser feito e como saber que terminou.
3. Coloque uma etiqueta (ex.: `enhancement` ou `documentation`).

**Como saber que deu certo:** Issue aberta, clara o bastante para você mesmo executar daqui a um mês. (Fechar em <5 min rende **Quickdraw**.)

- [ ] Lição 9 concluída

### Lição 10 — Fechar issue pelo PR (`Closes #n`)

**Conceito:** Escrever `Closes #12` na descrição do PR fecha a issue 12 automaticamente quando o PR mescla. Trabalho e registro ligados.

**Passo a passo:**

1. Pegue uma issue aberta e faça o trabalho numa branch.
2. No PR, inclua `Closes #<número>` na descrição.
3. Mescle e confira a issue fechada sozinha.

**Como saber que deu certo:** Issue fechada pelo merge, com link para o PR que resolveu.

- [ ] Lição 10 concluída

### Lição 11 — Code review do próprio PR

**Conceito:** Antes de mesclar, revisar o próprio diff como se fosse de outra pessoa: é onde a maioria dos erros aparece.

**Passo a passo:**

1. Abra a aba Files changed do PR do dia.
2. Leia linha por linha; comente nos pontos duvidosos.
3. Corrija o que achar, com novo commit na mesma branch.

**Como saber que deu certo:** Você achou (ou confirmou que não há) pelo menos um ponto de atenção antes do merge.

- [ ] Lição 11 concluída

### Lição 12 — Conflito de merge sem pânico

**Conceito:** Conflito acontece quando duas branches mexem na mesma linha. O Git marca o trecho e pede sua decisão — não é erro, é pergunta.

**Passo a passo:**

1. Numa branch de teste, altere uma linha do README; na `main` local, altere a mesma linha de outro jeito.
2. Tente juntar: `git merge <branch-teste>` e veja as marcas `<<<<<<<`, `=======`, `>>>>>>>`.
3. Edite deixando a versão certa, apague as marcas, `git add` + `git commit`.

**Como saber que deu certo:** Conflito resolvido e arquivo final do jeito que você decidiu.

- [ ] Lição 12 concluída

### Lição 13 — GitHub Actions I: o que é CI

**Conceito:** CI (integração contínua) é um robô que roda seus testes a cada PR, para o erro aparecer antes do merge, não depois.

**Passo a passo:**

1. Crie `.github/workflows/ci.yml` com um job que roda o programa do dia.
2. Abra um PR e veja a aba Checks rodar sozinha.
3. Leia o log do job até o fim.

**Como saber que deu certo:** Check verde (ou vermelho explicado) no PR, sem você rodar nada na mão.

- [ ] Lição 13 concluída

### Lição 14 — GitHub Actions II: checagem que protege

**Conceito:** Com CI no lugar, o merge só acontece com checagem verde: qualidade vira regra do repositório, não força de vontade.

**Passo a passo:**

1. Adicione ao workflow uma checagem de sintaxe (ex.: `python -m py_compile`).
2. Quebre de propósito numa branch de teste e veja o check ficar vermelho.
3. Corrija e veja voltar ao verde.

**Como saber que deu certo:** Você viu o CI barrar um erro real antes do merge.

- [ ] Lição 14 concluída

### Lição 15 — GitHub Pages: biblioteca como site

**Conceito:** Pages publica os arquivos do repositório como site. A biblioteca/aulas viram página navegável para qualquer pessoa.

**Passo a passo:**

1. Em Settings → Pages, publique a partir da `main` (pasta `/docs`).
2. Abra a URL gerada e navegue até as aulas.
3. Coloque o link do site no README.

**Como saber que deu certo:** Site no ar, linkado no README. (Vitrine para o selo **Starstruck**.)

- [ ] Lição 15 concluída

### Lição 16 — Perfil que conta a história

**Conceito:** Bio, repositórios fixados (pins) e gráfico de contribuições são seu cartão de visita técnico.

**Passo a passo:**

1. Escreva a bio: quem você é, o que estuda, um programa por dia útil.
2. Fixe o GitHub_PROJECT e outros repos fortes.
3. Confira o gráfico de contribuições refletindo sua rotina.

**Como saber que deu certo:** Quem visita seu perfil entende seu projeto em 30 segundos.

- [ ] Lição 16 concluída

### Lição 17 — Discussions e comunidade

**Conceito:** Discussions é o fórum do repositório: perguntar bem e responder bem constrói reputação (e o selo Galaxy Brain).

**Passo a passo:**

1. Escolha um repositório que você estuda (Linux/Python/CS50).
2. Leia as Discussions abertas e ache uma pergunta que você sabe responder.
3. Responda com exemplo testado, não palpite.

**Como saber que deu certo:** Primeira resposta útil publicada. (Respostas aceitas contam para **Galaxy Brain**.)

- [ ] Lição 17 concluída

## Módulo 3 — Avançado (lições 18–24)

*Segurança, automação e o GitHub como ferramenta de trabalho.*


### Lição 18 — Releases e tags

**Conceito:** Tag marca um ponto da história (ex.: `v1.0`); release é a página desse marco, com notas do que mudou.

**Passo a passo:**

1. Escolha um marco real (ex.: biblioteca de aulas completa).
2. Crie a tag e a release no GitHub com notas claras.
3. Confira a release na página do repositório.

**Como saber que deu certo:** Release publicada, contando o que aquela versão entrega.

- [ ] Lição 18 concluída

### Lição 19 — Segurança I: segredos e Dependabot

**Conceito:** Senha e token nunca entram no código. Dependabot avisa quando uma dependência tem falha conhecida.

**Passo a passo:**

1. Varra o repo: nenhum segredo commitado (se houver, troque a senha — apagar não basta).
2. Ative Dependabot alerts em Settings → Security.
3. Leia o primeiro alerta, se houver, até entender.

**Como saber que deu certo:** Alertas de segurança ligados e nenhum segredo no código.

- [ ] Lição 19 concluída

### Lição 20 — Segurança II: branch protection

**Conceito:** Proteger a `main` obriga PR (e checagem verde) para qualquer mudança — inclusive as suas. É o cinto de segurança do repo.

**Passo a passo:**

1. Em Settings → Branches, proteja a `main`: exigir PR e status checks.
2. Tente um push direto na `main` e veja ser recusado.
3. Faça a mudança pelo caminho certo: branch + PR.

**Como saber que deu certo:** `main` protegida; mudança só entra revisada. (Depois do YOLO já conquistado.)

- [ ] Lição 20 concluída

### Lição 21 — API do GitHub por programa

**Conceito:** A API deixa seu programa ler dados do GitHub (PRs, commits, estrelas) — automação de verdade sobre o próprio trabalho.

**Passo a passo:**

1. Programa do dia: consultar a API pública do GitHub_PROJECT.
2. Exemplo: contar PRs mesclados e imprimir o total.
3. Documente no README da aula como rodar.

**Como saber que deu certo:** Programa rodando com dado real da API. (Rende **Developer Program Member** ao registrar o app.)

- [ ] Lição 21 concluída

### Lição 22 — `gh` CLI: GitHub pelo terminal

**Conceito:** O `gh` faz no terminal tudo que o site faz: abrir PR, revisar, mesclar, ver checks — sem sair do fluxo.

**Passo a passo:**

1. Instale e autentique: `gh auth login`.
2. Abra o PR do dia com `gh pr create` e veja checks com `gh pr checks`.
3. Mescle com `gh pr merge` quando estiver pronto.

**Como saber que deu certo:** Ciclo completo do dia feito sem abrir o navegador.

- [ ] Lição 22 concluída

### Lição 23 — Co-autoria de verdade

**Conceito:** `Co-authored-by:` no commit credita quem programou junto. Só vale com parceiro real — nunca inventado.

**Passo a passo:**

1. Quando surgir parceiro real de estudo/trabalho, pareiem num programa do dia.
2. Commit com o trailer `Co-authored-by: Nome <email>` do parceiro.
3. Confira os dois avatares no commit no GitHub.

**Como saber que deu certo:** Commit em dupla creditado. (Conta para **Pair Extraordinaire**.)

- [ ] Lição 23 concluída

### Lição 24 — Contribuir em projeto aberto

**Conceito:** Fork + branch + PR pequeno e real num projeto que você usa: é a formatura da trilha.

**Passo a passo:**

1. Escolha um projeto aberto que você usa/estuda e uma issue pequena (`good first issue`).
2. Faça fork, branch, correção e PR seguindo o guia do projeto.
3. Responda à revisão com calma até o merge (ou o aprendizado).

**Como saber que deu certo:** Primeiro PR externo aberto — e o ciclo inteiro, agora em casa alheia.

- [ ] Lição 24 concluída
