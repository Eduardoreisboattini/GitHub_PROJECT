# Dia 001 — Python + Cibersegurança: analisador de logs

Primeiro programa da série **um programa por dia útil** do Programming
Progress Tracker.

> 📚 **Aula completa, com passo a passo, saída esperada, exercício e
> erros comuns:** [docs/aulas/dia-001-python-logs.md](../../docs/aulas/dia-001-python-logs.md)
> · Sequência de todas as aulas: [docs/aulas/README.md](../../docs/aulas/README.md)

## O que faz

Lê linhas de log de login, conta falhas por usuário e por IP e sinaliza
IPs com muitas falhas — sinal clássico de força bruta.

## Conceitos

- Dicionários e `collections.Counter`
- Laços, condicionais e funções
- Quebra de texto com `split`

## Como rodar

```bash
python3 analisador_logs.py
```

Saída esperada:

```text
Falhas por IP: {'192.168.0.10': 2, '203.0.113.7': 4}
Falhas por usuário: {'eduardo': 2, 'admin': 4}
Logins com sucesso: 1
ALERTA: 203.0.113.7 teve 4 falhas - possível força bruta
```

## Exercícios

1. Mude o limite de alerta de 3 para 2, preveja o efeito e rode.
2. Adicione uma linha de log e preveja o resultado antes de rodar.
3. Como isso se ligaria ao `/var/log/auth.log` de um servidor Linux?
