# Dia 007 — Para onde vai o dinheiro? em SQL

> O último programa de 2026 fecha o ano com a pergunta que todo mundo faz em dezembro: para onde foi o dinheiro?

Código: [`dia-007-sql/gastos.sql`](../../dia-007-sql/gastos.sql)

## Objetivo

Criar uma tabela de gastos e somar os valores por categoria, do maior para o menor, para enxergar onde o dinheiro está indo.

## Conceito

Banco de dados guarda informação em tabelas, como uma planilha com linhas e colunas. Em SQL, você conversa com o banco em frases curtas:

- **`CREATE TABLE`** — cria a tabela e define as colunas: `id`, `descricao`, `categoria` e `valor`.
- **`INSERT INTO`** — coloca as linhas na tabela, uma para cada gasto.
- **`SELECT ... SUM(valor)`** — pede as colunas e soma os valores.
- **`GROUP BY categoria`** — junta as linhas da mesma categoria antes de somar; é ele que transforma cinco gastos em três totais.
- **`ORDER BY total DESC`** — ordena o resultado do maior total para o menor.

## Pré-requisitos

- SQLite instalado (confira com `sqlite3 --version`) ou qualquer banco que aceite SQL básico.
- Noções de tabela e soma, dos dias anteriores.
- Cinco gastos de exemplo — use os do programa ou troque pelos seus.

## Passo a passo

1. Crie a pasta `dia-007-sql` e, dentro dela, o arquivo `gastos.sql`.
2. Crie a tabela com `CREATE TABLE gastos (id INTEGER PRIMARY KEY, descricao TEXT, categoria TEXT, valor REAL);`.
3. Insira os gastos com um único `INSERT INTO`, separando cada gasto por vírgula: mercado e padaria em `comida`, gasolina e ônibus em `transporte`, cinema em `lazer`.
4. Faça a pergunta ao banco: `SELECT categoria, SUM(valor) AS total FROM gastos GROUP BY categoria ORDER BY total DESC;`.
5. Rode o arquivo no SQLite e confira a saída abaixo:

```bash
sqlite3 gastos.db < gastos.sql
```

## Saída esperada

```text
comida|365.5
transporte|260.0
lazer|80.0
```

Comida lidera: 320.50 do mercado + 45.00 da padaria = 365.5. Transporte vem depois, com 200.00 + 60.00 = 260.0, e lazer fecha com os 80.0 do cinema.

## Como conferir

- Aparecem três linhas, uma por categoria, já ordenadas do maior total para o menor.
- Confira na mão: comida 365.5, transporte 260.0, lazer 80.0.
- Insira um gasto novo de uma categoria existente e rode de novo: só o total daquela categoria muda.
- Para ver a tabela inteira, rode `SELECT * FROM gastos;`.

## Modificação sugerida

Mostrar só as categorias que passaram de 100: adicione `HAVING SUM(valor) > 100` entre o `GROUP BY` e o `ORDER BY`. O lazer some do resultado, e sobram comida e transporte — ótimo para focar onde o corte faz diferença.

## Erros comuns

- Esquecer o `GROUP BY categoria` — a soma mistura tudo e o banco devolve uma linha só, sem separar por categoria.
- Vírgula sobrando no fim da lista do `INSERT` — o banco reclama de erro de sintaxe perto do `;`.
- Rodar o arquivo duas vezes no mesmo banco sem apagar a tabela — o `CREATE TABLE` falha porque a tabela `gastos` já existe. Apague o arquivo `gastos.db` ou use um nome novo.

---

© 2026 Kalish World. Todos os direitos reservados.
