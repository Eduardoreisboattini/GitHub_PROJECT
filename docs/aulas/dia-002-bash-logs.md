# Aula 002 — Bash: o mesmo problema só com o terminal

⬅️ Voltar para a [sequência de aulas](README.md) ·
Aula anterior: [001 — Python](dia-001-python-logs.md) ·
Próxima aula: [003 — SQL](dia-003-sql-formigas.md)

- **Tempo estimado:** 30–45 minutos
- **Pré-requisitos:** Aula 001 concluída e um terminal Linux (ou WSL no
  Windows, ou Git Bash). Confira com `bash --version`.
- **Código desta aula:** pasta `#09_Linux/dia-002-analisador-logs/`,
  arquivo `analisador_logs.sh`.
  ⚠️ Ainda está no pull request em rascunho
  [#3](https://github.com/Eduardoreisboattini/GitHub_PROJECT/pull/3),
  aguardando revisão — os comandos abaixo funcionam após o merge, ou
  na branch `dia-002-bash-analisador-logs` do PR.

## Objetivo

Resolver **exatamente o mesmo problema da Aula 001** — contar falhas de
login por IP e alertar força bruta — sem escrever programa nenhum: só
ligando quatro comandos clássicos do terminal (`grep`, `awk`, `sort`,
`uniq`) um na saída do outro. Ao final, você entende por que quem
trabalha com Linux/infraestrutura resolve em segundos, no terminal, o
que levaria um script inteiro em outra linguagem.

## O conceito, em linguagem simples

Pense numa **linha de montagem**: cada comando faz uma tarefa pequena e
passa o resultado para o próximo pelo **pipe** (o símbolo `|`, que se
lê "passa para").

1. `grep FAILED` — **filtra**: só deixa passar as linhas de falha.
2. `awk -F'ip=' '{print $2}'` — **recorta**: de cada linha, pega só o
   que vem depois de `ip=`, ou seja, o endereço IP.
3. `sort` — **ordena**: coloca os IPs iguais um embaixo do outro.
4. `uniq -c` — **conta**: junta os repetidos e diz quantas vezes cada
   um apareceu.

Juntando: filtrar → recortar → ordenar → contar. É a mesma contagem que
o `Counter` fez em Python, feita com peças de terminal.

## Passo a passo

1. Abra o terminal e entre na pasta da aula (aspas por causa do `#`):

   ```bash
   cd GitHub_PROJECT
   cd '#09_Linux/dia-002-analisador-logs'
   ```

2. Rode o script sem nenhum argumento — ele usa o log de exemplo
   embutido, o mesmo da Aula 001:

   ```bash
   bash analisador_logs.sh
   ```

3. Compare com a saída esperada abaixo. Repare: o resultado é o mesmo
   da Aula 001, só muda a ferramenta.

4. Agora rode cada peça da linha de montagem **sozinha**, para ver o que
   ela faz. Primeiro, crie um arquivo de log de teste:

   ```bash
   cat > meu.log <<'EOF'
   2026-12-18 01:02:10 FAILED user=eduardo ip=192.168.0.10
   2026-12-18 01:02:15 FAILED user=eduardo ip=192.168.0.10
   2026-12-18 01:02:20 FAILED user=admin ip=203.0.113.7
   2026-12-18 01:02:25 SUCCESS user=eduardo ip=192.168.0.10
   2026-12-18 01:02:30 FAILED user=admin ip=203.0.113.7
   2026-12-18 01:02:35 FAILED user=admin ip=203.0.113.7
   2026-12-18 01:02:40 FAILED user=admin ip=203.0.113.7
   EOF
   ```

5. Filtre só as falhas:

   ```bash
   grep FAILED meu.log
   ```

   Devem sobrar 6 linhas (a linha `SUCCESS` some).

6. Recorte só os IPs:

   ```bash
   grep FAILED meu.log | awk -F'ip=' '{print $2}'
   ```

   Devem aparecer 6 IPs, um por linha, repetidos.

7. Ordene e conte:

   ```bash
   grep FAILED meu.log | awk -F'ip=' '{print $2}' | sort | uniq -c
   ```

   Agora cada IP aparece uma vez, com a contagem na frente.

8. Rode o script passando o seu arquivo, para confirmar que ele aceita
   um log de verdade, não só o exemplo:

   ```bash
   bash analisador_logs.sh meu.log
   ```

## Saída esperada

```text
Falhas por IP (maior primeiro):
  203.0.113.7: 4 falhas
  192.168.0.10: 2 falhas

Alerta (3 ou mais falhas do mesmo IP):
  ALERTA: 203.0.113.7 teve 4 falhas - possivel forca bruta
```

## Exercício — a sua modificação

1. Abra `analisador_logs.sh` e ache o trecho `awk '$1 >= 3 ...'` no
   fim do arquivo. Troque o limite de `3` para `2` (o mesmo exercício
   da Aula 001, agora em Bash).
2. Preveja o efeito antes de rodar, rode e confira: o IP interno
   também entra no alerta.
3. Bônus: adicione uma linha de falha nova ao `meu.log` com
   `echo '2026-12-18 01:03:00 FAILED user=root ip=198.51.100.9' >> meu.log`
   e rode o script de novo. O IP novo aparece na contagem? Dispara
   alerta? Por quê?

## Como conferir se deu certo

- [ ] O script rodou e a saída bateu com a esperada.
- [ ] Você rodou cada comando do pipe separadamente e sabe o que cada
      um faz.
- [ ] Você mudou o limite para 2 e confirmou o efeito.
- [ ] Você sabe dizer uma vantagem do Bash aqui (rapidez, sem instalar
      nada) e uma do Python (mais fácil de crescer e manter).

## Erros comuns

- **`Permission denied` ao rodar `./analisador_logs.sh`** — o arquivo
  não tem permissão de execução. Rode com `bash analisador_logs.sh`
  (como no passo a passo) ou dê a permissão: `chmod +x analisador_logs.sh`.
- **`grep: meu.log: No such file or directory`** — você está na pasta
  errada ou não criou o arquivo no passo 4. Confira com `pwd` e `ls`.
- **No Windows, comandos não encontrados** — use o WSL (Windows
  Subsystem for Linux) ou o Git Bash; o Prompt de Comando e o
  PowerShell não têm `grep`/`awk`/`uniq` nativos.
- **Aspas trocadas no `awk`** — o trecho `'{print $2}'` precisa de
  aspas simples; com aspas duplas, o terminal tenta expandir o `$2`
  antes da hora e o resultado sai vazio ou errado.
