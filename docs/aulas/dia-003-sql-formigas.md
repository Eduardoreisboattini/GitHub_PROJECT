# Aula 003 — SQL: o exército de formigas vira banco de dados

⬅️ Voltar para a [sequência de aulas](README.md) ·
Aula anterior: [002 — Bash](dia-002-bash-logs.md)

- **Tempo estimado:** 30–45 minutos
- **Pré-requisitos:** Aula 002 concluída e SQLite instalado. Confira
  com `sqlite3 --version`. (SQLite é um banco de dados de verdade que
  roda num arquivo só, sem servidor — perfeito para aprender.)
- **Código desta aula:** pasta `#04_MySQL/dia-003-formigas-sql/`,
  arquivo `formigas.sql`.
  ⚠️ Ainda está no pull request em rascunho
  [#4](https://github.com/Eduardoreisboattini/GitHub_PROJECT/pull/4),
  aguardando revisão — os comandos abaixo funcionam após o merge, ou
  na branch `dia-003-formigas-sql` do PR.

## Objetivo

Responder, com SQL, à pergunta: **de onde as formigas estão vindo
mais?** Você vai criar uma tabela de avistamentos de formigas (local,
alimento, quantidade), agrupar os registros por local, somar as
quantidades e disparar um alerta só onde o total passa do limite —
descobrindo a rota principal do exército. É o mesmo raciocínio das
Aulas 001 e 002 (contar, agrupar, alertar), agora na linguagem dos
bancos de dados.

## O conceito, em linguagem simples

Uma **tabela** é uma planilha com regras: cada linha é um avistamento,
cada coluna é uma informação dele (`local`, `alimento`, `quantidade`).

A pergunta "de onde vêm mais formigas?" pede três operações:

1. **`GROUP BY local`** — junta todas as linhas do mesmo local num
   grupo só, como separar a correspondência por rua.
2. **`SUM(quantidade)`** — dentro de cada grupo, soma as quantidades.
   Juntos, `GROUP BY` + `SUM` respondem "quantas formigas por local".
3. **`HAVING`** — filtra os grupos **depois** de agrupar: "só me mostre
   os locais com total maior ou igual a 20". Não confunda com `WHERE`,
   que filtra as linhas **antes** de agrupar. Essa diferença é a lição
   central desta aula.

## Passo a passo

1. Abra o terminal e entre na pasta da aula (aspas por causa do `#`):

   ```bash
   cd GitHub_PROJECT
   cd '#04_MySQL/dia-003-formigas-sql'
   ```

2. Rode o arquivo SQL inteiro no SQLite, em memória (nada fica gravado
   em disco; é um laboratório descartável):

   ```bash
   sqlite3 :memory: < formigas.sql
   ```

3. Compare com a saída esperada abaixo: primeiro o ranking de todos os
   locais, depois só o alerta.

4. Agora abra o SQLite interativo para experimentar você mesmo:

   ```bash
   sqlite3 :memory:
   ```

   O prompt muda para `sqlite>`. Daqui em diante, cada comando termina
   com ponto e vírgula `;`.

5. Crie a tabela e insira os avistamentos (pode copiar e colar):

   ```sql
   CREATE TABLE avistamentos (
     id INTEGER PRIMARY KEY,
     local TEXT NOT NULL,
     alimento TEXT NOT NULL,
     quantidade INTEGER NOT NULL
   );
   INSERT INTO avistamentos (local, alimento, quantidade) VALUES
     ('porta da cozinha','açúcar',12),
     ('janela da cozinha','bolo',8),
     ('porta da cozinha','açúcar',15),
     ('varanda','ração',4),
     ('janela da cozinha','bolo',6),
     ('porta da cozinha','farinha',9),
     ('quintal','fruta',3);
   ```

6. Veja a tabela crua, linha por linha:

   ```sql
   SELECT * FROM avistamentos;
   ```

7. Faça o ranking — agrupar, somar e ordenar do maior para o menor:

   ```sql
   SELECT local, SUM(quantidade) AS total_formigas
   FROM avistamentos
   GROUP BY local
   ORDER BY total_formigas DESC;
   ```

8. Dispare o alerta — só os locais com 20 ou mais formigas:

   ```sql
   SELECT local, SUM(quantidade) AS total_formigas
   FROM avistamentos
   GROUP BY local
   HAVING SUM(quantidade) >= 20
   ORDER BY total_formigas DESC;
   ```

9. Saia do SQLite:

   ```sql
   .quit
   ```

## Saída esperada

Ranking (passo 7):

```text
porta da cozinha|36
janela da cozinha|14
varanda|4
quintal|3
```

Alerta (passo 8): só uma linha —

```text
porta da cozinha|36
```

Ou seja: a **porta da cozinha**, com 36 formigas somadas, é a rota
principal do exército. É lá que a defesa deve se concentrar.

## Exercício — a sua modificação

1. No alerta, troque o limite do `HAVING` de `20` para `10`. Preveja
   quem mais entra, rode e confira (a janela da cozinha, com 14, entra
   no alerta).
2. Insira um avistamento novo seu, por exemplo:
   `INSERT INTO avistamentos (local, alimento, quantidade) VALUES ('varanda','ração',30);`
   e rode o ranking de novo. Quem lidera agora?
3. Bônus — a pergunta que separa `WHERE` de `HAVING`: rode
   `SELECT local, SUM(quantidade) FROM avistamentos WHERE quantidade >= 10 GROUP BY local;`
   e compare com o alerta. Por que os números são diferentes? (Dica: o
   `WHERE` descartou linhas antes de somar.)

## Como conferir se deu certo

- [ ] O arquivo rodou e o ranking bateu com o esperado (36, 14, 4, 3).
- [ ] Você refez as consultas no modo interativo, digitando você mesmo.
- [ ] Você sabe explicar a diferença entre `WHERE` (antes de agrupar) e
      `HAVING` (depois de agrupar).
- [ ] Você fez a modificação do limite e previu o efeito antes de rodar.

## Erros comuns

- **`sqlite3: command not found`** — SQLite não instalado. No
  Ubuntu/Debian: `sudo apt install sqlite3`. No Windows, baixe de
  [sqlite.org](https://www.sqlite.org/download.html) ou use o WSL.
- **O comando não executa e o prompt fica esperando (`...>` )** — você
  esqueceu o ponto e vírgula `;` no fim. Digite `;` e Enter para
  completar, ou `Ctrl+C` para cancelar e recomeçar a linha.
- **`Error: near "GROUP": syntax error`** — ordem das cláusulas
  trocada. A ordem é sempre: `SELECT ... FROM ... WHERE ... GROUP BY
  ... HAVING ... ORDER BY ...;`
- **Acentos quebrados na saída** (`a��car`) — problema de codificação
  do terminal, não do SQL. Os números continuam certos; no Windows,
  prefira rodar dentro do WSL.
