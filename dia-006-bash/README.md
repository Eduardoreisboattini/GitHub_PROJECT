# Dia 006 — Backup com data no nome (Bash)

Um script que guarda os documentos num arquivo compactado com a data de hoje no nome.

Programa: [`backup.sh`](backup.sh)

Aula completa: [docs/aulas/dia-006-bash-backup.md](../docs/aulas/dia-006-bash-backup.md)

## O que ele faz

Copia a pasta `$HOME/documentos` para um arquivo `backup-AAAA-MM-DD.tar.gz` dentro de `$HOME/backups`, criando a pasta de destino se ela ainda não existir.

## Como rodar

```bash
chmod +x backup.sh
./backup.sh
```

## Saída esperada

```text
Backup criado: backup-2026-12-28.tar.gz
```

Depois ele lista os backups que já existem na pasta de destino, com tamanho e data.

---

© 2026 Kalish World. Todos os direitos reservados.
