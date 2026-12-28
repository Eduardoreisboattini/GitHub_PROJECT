-- Dia 007 - Para onde vai o dinheiro?
CREATE TABLE gastos (id INTEGER PRIMARY KEY, descricao TEXT, categoria TEXT, valor REAL);
INSERT INTO gastos (descricao, categoria, valor) VALUES ('mercado','comida',320.50),('padaria','comida',45.00),('gasolina','transporte',200.00),('onibus','transporte',60.00),('cinema','lazer',80.00);
SELECT categoria, SUM(valor) AS total FROM gastos GROUP BY categoria ORDER BY total DESC;
