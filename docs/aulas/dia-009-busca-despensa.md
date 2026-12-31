# Dia 009 — A fila da despensa

As formigas entraram na casa no Dia 008 e já acharam a despensa.
Agora elas procuram o pote de açúcar entre 10 potes iguais,
ordenados por peso. Dois jeitos de procurar — e uma diferença
enorme de esforço.

**Objetivo:** entender busca linear e busca binária, e por que
descartar metade do problema a cada passo muda tudo.
**Pré-requisito:** Dia 008 (listas e laços). Tempo estimado: 15 minutos.

## A prateleira

Os 10 potes, do mais leve ao mais pesado, em gramas:

```python
potes = [120, 180, 240, 310, 390, 470, 560, 660, 780, 920]
acucar = 920
```

O açúcar está no último pote. É o pior caso para quem olha um por um.

## 1. Busca linear — pote por pote

Olhar do primeiro ao último, sem pular nenhum:

```python
def busca_linear(potes, alvo):
    olhadas = 0
    for i, pote in enumerate(potes):
        olhadas += 1
        if pote == alvo:
            return i, olhadas
    return -1, olhadas
```

Funciona sempre, mesmo com os potes bagunçados. Mas no pior caso
são 10 olhadas — e se fossem 1.000 potes, seriam 1.000 olhadas.

## 2. Busca binária — descartando metade

Como os potes estão ordenados, a formiga olha o pote do meio.
Se o açúcar pesa mais que o pote do meio, ele só pode estar
depois — então toda a metade de antes é descartada de uma vez:

```python
def busca_binaria(potes, alvo):
    esq, dir = 0, len(potes) - 1
    olhadas = 0
    while esq <= dir:
        meio = (esq + dir) // 2
        olhadas += 1
        if potes[meio] == alvo:
            return meio, olhadas
        elif potes[meio] < alvo:
            esq = meio + 1
        else:
            dir = meio - 1
    return -1, olhadas
```

Dois ponteiros guardam o pedaço da prateleira que ainda interessa:
`esq` (esquerda) e `dir` (direita). A cada olhada, o pedaço cai
pela metade: 10, 5, 2, 1. Quatro olhadas no máximo.

## Rode e confira

```bash
python3 dia009.py
```

Saída esperada (resumo):

```text
Jeito 1 - busca linear (pote por pote):
  ...
  -> achou no pote 9 com 10 olhadas

Jeito 2 - busca binária (descartando metade):
  olhada 1: meio = pote 4 = 390 g  (esq=0, dir=9)
  olhada 2: meio = pote 7 = 660 g  (esq=5, dir=9)
  olhada 3: meio = pote 8 = 780 g  (esq=8, dir=9)
  olhada 4: meio = pote 9 = 920 g  (esq=9, dir=9)
  -> achou no pote 9 com 4 olhadas
```

## Experimente

1. Mude o açúcar para `acucar = 120` (o primeiro pote) e rode de novo.
   Quem ganha agora?
2. Acrescente mais potes à lista, mantendo a ordem, e veja quantas
   olhadas a busca binária precisa. Dobre os potes: ela só precisa
   de **uma** olhada a mais.

## Erros comuns

- **Usar busca binária em lista bagunçada.** Ela só funciona se a
  lista estiver ordenada — é a ordem que permite descartar metade.
- **Esquecer o `+ 1` / `- 1`** ao mover os ponteiros: sem isso, o
  laço pode olhar o mesmo pote para sempre.
- **Confundir posição com valor:** `meio` é a posição do pote;
  `potes[meio]` é o peso dele.

## O que aprendemos

Mesma despensa, mesmo açúcar. Um algoritmo olha tudo; o outro
descarta metade a cada passo. Amanhã as formigas organizam a fila:
ordenação bolha, no Dia 010.

---

© 2026 Kalish World. Todos os direitos reservados.
