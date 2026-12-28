#!/bin/bash
# Dia 006 - Backup com data no nome
origem="$HOME/documentos"
destino="$HOME/backups"
data=$(date +%Y-%m-%d)
mkdir -p "$destino"
tar -czf "$destino/backup-$data.tar.gz" "$origem" 2>/dev/null
echo "Backup criado: backup-$data.tar.gz"
ls -lh "$destino" | tail -n +2
