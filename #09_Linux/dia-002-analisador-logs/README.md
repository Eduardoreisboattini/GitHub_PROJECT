# Dia 002 — Analisador de logs em Bash

Mesmo problema do Dia 001 (Python), resolvido só com o terminal:
`grep`, `awk`, `sort` e `uniq -c` ligados por pipe (`|`).

## Como rodar

```bash
bash analisador_logs.sh
# ou com um log seu:
bash analisador_logs.sh meu.log
```

## O que ele faz

- Conta falhas de login por IP, do maior para o menor.
- Dispara alerta quando um IP tem 3 ou mais falhas (possível força bruta).

## Conceitos

- Pipe: a saída de um comando vira a entrada do próximo.
- `grep FAILED`: filtra só as linhas de falha.
- `awk -F'ip='`: extrai o IP de cada linha.
- `sort | uniq -c`: conta repetições.

## Sua modificação sugerida

Troque o limite do alerta de `>= 3` para `>= 2` e veja o que muda.

Vídeo do dia no Kalish World: https://youtube.com/shorts/jCNJExaYCJo
