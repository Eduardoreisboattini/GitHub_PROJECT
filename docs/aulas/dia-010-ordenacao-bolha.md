# Dia 010 — A fila por tamanho

As formigas acharam o açúcar. Agora precisam enfileirar os grãos
do menor para o maior, para carregar sem derrubar.

Algoritmo do dia: **ordenação bolha** (*bubble sort*).

## A fila inicial

Cada número é o tamanho de um grão:

```python
graos = [5, 2, 6, 1, 4, 3]
```

## A ideia

Comparar dois grãos vizinhos. Se o da esquerda é maior, troca.
Anda a fila inteira assim — isso é uma **passada**.

A cada passada, o maior grão que falta "borbulha" até o fim da
fila. Por isso o nome: ordenação bolha.

- Passada 1: o 6 chega ao fim → `[2, 5, 1, 4, 3, 6]`
- Passada 2: o 5 chega ao lugar → `[2, 1, 4, 3, 5, 6]`
- Passada 3: a fila se arruma → `[1, 2, 3, 4, 5, 6]`
- Passada 4: ninguém troca → paramos.

## O código

Dois laços: o de fora conta as passadas, o de dentro compara
os vizinhos.

```python
graos = [5, 2, 6, 1, 4, 3]
n = len(graos)

for passada in range(n):
    trocou = False
    for j in range(n - 1 - passada):
        if graos[j] > graos[j + 1]:
            graos[j], graos[j + 1] = graos[j + 1], graos[j]
            trocou = True
    print(f"Depois da passada {passada + 1}:", graos)
    if not trocou:
        break

print("Fila ordenada:", graos)
```

## Saída

```
Fila inicial: [5, 2, 6, 1, 4, 3]
Depois da passada 1: [2, 5, 1, 4, 3, 6]
Depois da passada 2: [2, 1, 4, 3, 5, 6]
Depois da passada 3: [1, 2, 3, 4, 5, 6]
Depois da passada 4: [1, 2, 3, 4, 5, 6]
Fila ordenada: [1, 2, 3, 4, 5, 6]
```

## Passo a passo

1. `graos[j] > graos[j + 1]` pergunta: o vizinho da esquerda
   é maior que o da direita?
2. Se for, a troca acontece numa linha só:
   `graos[j], graos[j + 1] = graos[j + 1], graos[j]`.
3. `range(n - 1 - passada)`: os últimos grãos já estão no
   lugar, não precisa comparar de novo.
4. `trocou` avisa se houve alguma troca na passada. Se ninguém
   trocou, a fila já está ordenada e o `break` encerra.

## O que aprendemos

- Ordenar é comparar vizinhos e trocar quando estão fora de ordem.
- A cada passada, o maior elemento restante chega ao fim.
- Não é o jeito mais rápido do mundo, mas é o mais fácil de
  entender — e de ver funcionando.

© 2026 Kalish World. Todos os direitos reservados.
