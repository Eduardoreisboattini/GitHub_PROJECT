# Dia 003 — O exército de formigas em SQL

De onde as formigas estão vindo mais? SQL responde agrupando e somando.

## Como rodar

Com SQLite:

```bash
sqlite3 :memory: < formigas.sql
```

## O que ele faz

- Cria a tabela `avistamentos` (local, alimento, quantidade).
- Ranking por local com `GROUP BY` + `SUM`, ordenado com `ORDER BY`.
- Alerta com `HAVING SUM(quantidade) >= 20`: só a porta da cozinha passa.

## Conceitos

- `GROUP BY`: junta linhas do mesmo local.
- `SUM`: soma as quantidades de cada grupo.
- `HAVING`: filtra depois do agrupamento (o `WHERE` filtra antes).

## Sua modificação sugerida

Troque o limite do `HAVING` de `20` para `10` e veja quem mais entra no alerta.
