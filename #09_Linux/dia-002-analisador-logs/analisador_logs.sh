#!/usr/bin/env bash
# Dia 002 - Bash/Linux + Cibersegurança: quem mais falhou no login?
#
# No Dia 001 (sexta) resolvemos isso em Python. No Dia 002 (segunda), o mesmo problema
# só com ferramentas do terminal: grep, awk, sort e uniq.
# Conceitos: pipe (|), filtro de texto, contagem e ordenação.
#
# Uso: ./analisador_logs.sh [arquivo_de_log]
# Sem arquivo, usa o log de exemplo embutido abaixo.

set -euo pipefail

LOG_EXEMPLO='2026-12-18 01:02:10 FAILED user=eduardo ip=192.168.0.10
2026-12-18 01:02:15 FAILED user=eduardo ip=192.168.0.10
2026-12-18 01:02:20 FAILED user=admin ip=203.0.113.7
2026-12-18 01:02:25 SUCCESS user=eduardo ip=192.168.0.10
2026-12-18 01:02:30 FAILED user=admin ip=203.0.113.7
2026-12-18 01:02:35 FAILED user=admin ip=203.0.113.7
2026-12-18 01:02:40 FAILED user=admin ip=203.0.113.7'

if [[ $# -ge 1 ]]; then
  entrada=$(cat -- "$1")
else
  entrada=$LOG_EXEMPLO
fi

echo "Falhas por IP (maior primeiro):"
# 1) grep FAILED   -> só as linhas de falha
# 2) awk           -> extrai o valor depois de ip=
# 3) sort | uniq -c -> conta repetições
# 4) sort -nr      -> ordena do maior para o menor
printf '%s\n' "$entrada" \
  | grep 'FAILED' \
  | awk -F'ip=' '{print $2}' \
  | sort \
  | uniq -c \
  | sort -nr \
  | awk '{printf "  %s: %d falhas\n", $2, $1}'

echo
echo "Alerta (3 ou mais falhas do mesmo IP):"
printf '%s\n' "$entrada" \
  | grep 'FAILED' \
  | awk -F'ip=' '{print $2}' \
  | sort \
  | uniq -c \
  | awk '$1 >= 3 {printf "  ALERTA: %s teve %d falhas - possivel forca bruta\n", $2, $1}'
