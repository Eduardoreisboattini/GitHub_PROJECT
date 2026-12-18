# Dia 001 - Python + Cibersegurança: analisador de logs

Primeiro programa da série **um programa por dia** do Programming Progress Tracker.

## O que faz
Lê linhas de log de login, conta falhas por usuário e por IP e sinaliza IPs com muitas falhas, sinal clássico de força bruta.

## Conceitos
- Dicionários e `collections.Counter`
- Laços, condicionais e funções
- Quebra de texto com `split`

## Como rodar
```bash
python3 analisador_logs.py
```

## Exercícios
1. Mude o limite de alerta de 3 para 2 e observe a saída.
2. Adicione uma linha de log e preveja o resultado antes de rodar.
3. Como isso se ligaria ao `/var/log/auth.log` de um servidor Linux?
