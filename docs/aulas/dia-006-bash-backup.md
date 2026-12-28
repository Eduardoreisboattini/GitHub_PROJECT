# Dia 006 — Backup com data no nome em Bash

> Quem nunca perdeu um arquivo que atire a primeira pedra. Hoje o backup se faz sozinho.

Código: [`dia-006-bash/backup.sh`](../../dia-006-bash/backup.sh)

## Objetivo

Escrever um script em Bash que faz backup de uma pasta num arquivo compactado com a data de hoje no nome, para cada dia ter o seu arquivo sem apagar o anterior.

## Conceito

Backup bom é backup com data: se o nome do arquivo carrega o dia, você sabe exatamente de quando é cada cópia e pode voltar no tempo.

As peças do script são:

- **Variáveis** — `origem` e `destino` guardam os caminhos, para mudar num lugar só.
- **`date +%Y-%m-%d`** — devolve a data de hoje no formato ano-mês-dia, por exemplo `2026-12-28`.
- **`mkdir -p`** — cria a pasta de destino se ela ainda não existir, sem erro se já existir.
- **`tar -czf`** — junta a pasta inteira num arquivo só (`-c` cria, `-z` compacta com gzip, `-f` diz o nome do arquivo).

## Pré-requisitos

- Um terminal com Bash (Linux, macOS ou WSL no Windows).
- Uma pasta para copiar — o script usa `$HOME/documentos` como exemplo; troque pelo seu caminho.
- Noções de caminho e pasta, dos dias anteriores.

## Passo a passo

1. Crie a pasta `dia-006-bash` e, dentro dela, o arquivo `backup.sh`.
2. Comece com a linha `#!/bin/bash`, que avisa o sistema qual interpretador usar.
3. Defina as variáveis `origem` (a pasta que será copiada) e `destino` (onde os backups vão morar).
4. Guarde a data de hoje com `data=$(date +%Y-%m-%d)`.
5. Garanta a pasta de destino com `mkdir -p "$destino"`.
6. Crie o arquivo compactado com `tar -czf "$destino/backup-$data.tar.gz" "$origem"`.
7. Avise no terminal com `echo "Backup criado: backup-$data.tar.gz"` e liste o que já existe com `ls -lh "$destino"`.
8. Dê permissão de execução e rode o script:

```bash
chmod +x backup.sh
./backup.sh
```

## Saída esperada

```text
Backup criado: backup-2026-12-28.tar.gz
```

Logo abaixo aparece a lista dos backups da pasta de destino, com tamanho e data de cada arquivo. A data no nome muda conforme o dia em que você rodar.

## Como conferir

- A primeira linha da saída é `Backup criado: backup-` seguida da data de hoje e de `.tar.gz`.
- Rode `ls -lh "$HOME/backups"` e veja o arquivo novo na lista, com tamanho maior que zero.
- Rode o script de novo no mesmo dia: ele atualiza o arquivo de hoje, sem criar duplicado.
- Para espiar o conteúdo sem descompactar, use `tar -tzf "$HOME/backups/backup-2026-12-28.tar.gz"`.

## Modificação sugerida

Apagar backups com mais de 30 dias para a pasta não crescer sem fim: adicione no fim do script um comando com `find "$destino" -name 'backup-*.tar.gz' -mtime +30 -delete`. Teste primeiro trocando `-delete` por `-print`, para ver o que seria apagado antes de apagar de verdade.

## Erros comuns

- Esquecer o `chmod +x backup.sh` — o terminal responde `Permission denied` ao tentar rodar com `./backup.sh`.
- Caminho errado na variável `origem` — o `tar` não encontra a pasta e o backup nasce vazio ou nem nasce. Confira com `ls "$origem"` antes.
- Espaços ao redor do `=` ao criar variável: em Bash é `origem="..."`, sem espaços.

---

© 2026 Kalish World. Todos os direitos reservados.
