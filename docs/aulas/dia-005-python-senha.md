# Dia 005 — Auditor de senha em Python

> As formigas tentam adivinhar a senha da cozinha. A sua aguenta?

Código: [`dia-005-python/auditor_senha.py`](../../dia-005-python/auditor_senha.py)

Vídeo: https://youtu.be/EyYT0prYH_k

## Objetivo

Escrever uma função que avalia uma senha em 5 critérios e devolve a nota (de 0 a 5) junto com as dicas do que falta para ela ficar forte.

## Conceito

Senha forte é longa e misturada: comprimento e variedade de caracteres dificultam a adivinhação. O programa confere cada critério com `any()`, que responde "existe pelo menos um caractere assim na senha?".

Os 5 critérios são:

1. Pelo menos 12 caracteres — `len(senha) >= 12`
2. Pelo menos uma letra maiúscula — `any(c.isupper() for c in senha)`
3. Pelo menos uma letra minúscula — `any(c.islower() for c in senha)`
4. Pelo menos um número — `any(c.isdigit() for c in senha)`
5. Pelo menos um símbolo, tipo `!` ou `#` — `any(not c.isalnum() for c in senha)`

Cada critério atendido soma 1 ponto. Cada critério que falta vira uma dica na lista `dicas`.

## Pré-requisitos

- Python 3 instalado (confira com `python --version`).
- Função e lista, do Dia 001.
- Um editor de texto ou o terminal aberto na pasta do programa.

## Passo a passo

1. Crie a pasta `dia-005-python` e, dentro dela, o arquivo `auditor_senha.py`.
2. Escreva a função `auditar(senha)`: ela começa com `pontos = 0` e `dicas = []`.
3. Para cada um dos 5 critérios, faça um `if`: se a senha passar, some 1 ponto; senão (`else`), adicione a dica correspondente com `dicas.append(...)`.
4. No fim da função, devolva os dois valores com `return pontos, dicas`.
5. Abaixo da função, crie a lista de testes com senhas inventadas: `"formiga"`, `"Formiga2026!"` e `"Acucar#NaCozinha51"`.
6. Percorra a lista com `for senha in testes:`, chame `auditar(senha)` e imprima a nota com o veredito: `FORTE` se a nota for 5, `FRACA` caso contrário.
7. Imprima também cada dica, com uma setinha `->` na frente, para a pessoa saber o que corrigir.
8. Rode o programa e confira a saída abaixo.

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

Repare: `formiga` só passa no critério da letra minúscula, por isso tira 1/5 e recebe 4 dicas. Já `Formiga2026!` é longa, mistura maiúscula, minúsculas, números e símbolo — 5/5, FORTE, sem nenhuma dica.

## Como conferir

- A primeira linha da saída é `'formiga': 1/5 - FRACA`, seguida das 4 dicas.
- `Formiga2026!` e `Acucar#NaCozinha51` tiram 5/5 - FORTE, sem dicas.
- Teste uma senha inventada sua: a nota e as dicas mudam de acordo com os critérios.
- Se tirar um critério de uma senha forte (por exemplo, apagar o `!`), a nota cai para 4/5 e aparece a dica do símbolo.

## Modificação sugerida

Barrar palavras óbvias: crie uma lista com palavras fáceis de adivinhar (como `"senha"`, `"formiga"` ou `"123456"`) e, se a senha contiver alguma delas, desconte um ponto e adicione a dica `"evite palavras obvias"`.

## Erros comuns

- Esquecer os dois-pontos no fim do `if` ou do `else` — o Python reclama com `SyntaxError`.
- Confundir `isupper()` (pergunta "é maiúscula?") com `upper()` (transforma o texto em maiúsculas).
- Testar com a sua senha de verdade. Nunca faça isso: use só senhas inventadas, como as dos exemplos.

---

© 2026 Kalish World. Todos os direitos reservados.
