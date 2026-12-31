-- Dia 003 - O exército de formigas em SQL
-- Pergunta: de onde as formigas estão vindo mais?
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
-- Ranking: GROUP BY junta, SUM soma, ORDER BY ordena
SELECT local, SUM(quantidade) AS total_formigas
FROM avistamentos
GROUP BY local
ORDER BY total_formigas DESC;
-- Alerta: HAVING filtra depois do agrupamento
SELECT local, SUM(quantidade) AS total_formigas
FROM avistamentos
GROUP BY local
HAVING SUM(quantidade) >= 20
ORDER BY total_formigas DESC;
