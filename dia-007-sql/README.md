# Dia 007 — Para onde vai o dinheiro? (SQL)

O último programa de 2026: uma tabela de gastos que responde, por categoria, para onde o dinheiro foi.

Programa: [`gastos.sql`](gastos.sql)

Aula completa: [docs/aulas/dia-007-sql-gastos.md](../docs/aulas/dia-007-sql-gastos.md)

## O que ele faz

Cria a tabela `gastos`, insere cinco gastos de exemplo e soma os valores por categoria, do maior para o menor.

## Como rodar

Com o SQLite:

```bash
sqlite3 gastos.db < gastos.sql
```

## Saída esperada

```text
comida|365.5
transporte|260.0
lazer|80.0
```

---

© 2026 Kalish World. Todos os direitos reservados.
