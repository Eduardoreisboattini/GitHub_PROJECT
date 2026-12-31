# Dia 013 — Contando a colônia (recursão)

A despensa está organizada desde o Dia 012. Agora a rainha quer saber:
**quantas formigas tem a colônia inteira?**

Ninguém conta uma por uma. Cada formiga pergunta às suas filhas:
"quantas são vocês, com as suas filhas?" A pergunta desce até a última
formiga, que não tem filhas e responde: "uma, só eu". Aí as respostas
sobem somando, até chegar na rainha com o total.

Isso é **recursão**: uma função que chama ela mesma, com um **caso base**
que para a descida.

## A árvore da família

```
              Rainha
             /      \
        Filha A    Filha B
        /    \      /    \
     Neta   Neta  Neta   Neta
     / \    / \   / \    / \
    8 bisnetas (não têm filhas)
```

Total: 1 + 2 + 4 + 8 = **15 formigas**.

## Passo a passo

### 1. Cada formiga guarda o nome e as filhas

```python
def formiga(nome, filhas=None):
    return {"nome": nome, "filhas": filhas or []}
```

Quem não tem filhas tem a lista vazia. É esse detalhe que vira o caso base.

### 2. Montando a família

```python
rainha = formiga("Rainha", [
    formiga("Filha A", [
        formiga("Neta A1", [formiga("Bisneta A1a"), formiga("Bisneta A1b")]),
        formiga("Neta A2", [formiga("Bisneta A2a"), formiga("Bisneta A2b")]),
    ]),
    formiga("Filha B", [
        formiga("Neta B1", [formiga("Bisneta B1a"), formiga("Bisneta B1b")]),
        formiga("Neta B2", [formiga("Bisneta B2a"), formiga("Bisneta B2b")]),
    ]),
])
```

Repare: a estrutura é uma árvore — cada formiga contém outras formigas,
que contêm outras. É o mesmo formato de uma pasta dentro da outra no
computador.

### 3. A função que chama ela mesma

```python
def contar(f, nivel=0):
    recuo = "  " * nivel
    if not f["filhas"]:
        # Caso base: não tem filhas, responde "uma, só eu".
        print(f"{recuo}{f['nome']}: nao tenho filhas, sou 1")
        return 1
    print(f"{recuo}{f['nome']} pergunta as filhas...")
    total = 1  # ela mesma
    for filha in f["filhas"]:
        total += contar(filha, nivel + 1)  # a função chama ela mesma
    print(f"{recuo}{f['nome']}: minha familia tem {total}")
    return total
```

São só três ideias:

1. **Caso base** — sem filhas, retorna `1`. É o que para a descida.
2. **Chamada recursiva** — para cada filha, `contar(filha)` resolve o
   problema menor: o tamanho da família dela.
3. **Soma na volta** — `1` (ela mesma) mais a resposta de cada filha.

Sem o caso base, a pergunta desceria para sempre — em Python, isso vira
o erro `RecursionError`. Com ele, a colônia inteira se conta sozinha.

### 4. Rodando

```python
total = contar(rainha)
print(f"A colonia inteira tem {total} formigas.")
```

Saída:

```
Rainha pergunta as filhas...
  Filha A pergunta as filhas...
    Neta A1 pergunta as filhas...
      Bisneta A1a: nao tenho filhas, sou 1
      Bisneta A1b: nao tenho filhas, sou 1
    Neta A1: minha familia tem 3
    ...
  Filha A: minha familia tem 7
  ...
Rainha: minha familia tem 15

A colonia inteira tem 15 formigas.
```

O recuo mostra a profundidade: a pergunta desce nível a nível, e as
respostas sobem somando — bisneta `1`, neta `3`, filha `7`, rainha `15`.

## Para praticar

1. Acrescente uma terceira filha à rainha, sem filhas. Qual é o novo total?
2. Tire o caso base e rode. Que erro aparece? Por quê?
3. Mude a função para contar só as bisnetas (quem não tem filhas).

Programa completo: [`programas/dia013.py`](../../programas/dia013.py)

Um programa por dia útil. Amanhã os batalhões entram em formação:
é o Exército das Formigas.
