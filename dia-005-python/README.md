# Dia 005 — Auditor de senha (Python)

As formigas tentam adivinhar a senha da cozinha. A sua aguenta?

Programa: [`auditor_senha.py`](auditor_senha.py)

Aula completa: [docs/aulas/dia-005-python-senha.md](../docs/aulas/dia-005-python-senha.md)

Vídeo: https://youtu.be/EyYT0prYH_k

## O que ele faz

A função `auditar(senha)` confere 5 critérios — pelo menos 12 caracteres, letra maiúscula, letra minúscula, número e símbolo — e devolve a nota de 0 a 5 junto com as dicas do que falta.

## Como rodar

```powershell
python auditor_senha.py
```

## Saída esperada

```text
'formiga': 1/5 - FRACA
  -> use pelo menos 12 caracteres
  -> adicione uma letra maiuscula
  -> adicione um numero
  -> adicione um simbolo, tipo ! ou #
'Formiga2026!': 5/5 - FORTE
'Acucar#NaCozinha51': 5/5 - FORTE
```

Nunca teste com a sua senha de verdade: use senhas inventadas, como as dos exemplos.

---

© 2026 Kalish World. Todos os direitos reservados.
