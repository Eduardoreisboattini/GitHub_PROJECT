#!/usr/bin/env python3
"""Dia 009 - A fila da despensa: busca linear x busca binária.

As formigas procuram o pote de açúcar entre 10 potes iguais,
ordenados por peso (em gramas). O açúcar está no último pote:
é o pior caso da busca linear.
"""

# Pesos dos 10 potes, já ordenados do mais leve ao mais pesado.
potes = [120, 180, 240, 310, 390, 470, 560, 660, 780, 920]
acucar = 920  # o pote que as formigas procuram


def busca_linear(potes, alvo):
    """Olha pote por pote, do primeiro ao último."""
    olhadas = 0
    for i, pote in enumerate(potes):
        olhadas += 1
        print(f"  olhada {olhadas}: pote {i} = {pote} g")
        if pote == alvo:
            return i, olhadas
    return -1, olhadas


def busca_binaria(potes, alvo):
    """Olha o pote do meio e descarta metade da prateleira."""
    esq, dir = 0, len(potes) - 1
    olhadas = 0
    while esq <= dir:
        meio = (esq + dir) // 2
        olhadas += 1
        print(f"  olhada {olhadas}: meio = pote {meio} = {potes[meio]} g"
              f"  (esq={esq}, dir={dir})")
        if potes[meio] == alvo:
            return meio, olhadas
        elif potes[meio] < alvo:
            esq = meio + 1  # o açúcar está depois: descarta a metade de antes
        else:
            dir = meio - 1  # o açúcar está antes: descarta a metade de depois
    return -1, olhadas


print("Potes na prateleira (gramas):", potes)
print(f"Procurando o pote de açúcar: {acucar} g\n")

print("Jeito 1 - busca linear (pote por pote):")
pos, n = busca_linear(potes, acucar)
print(f"  -> achou no pote {pos} com {n} olhadas\n")

print("Jeito 2 - busca binária (descartando metade):")
pos, n = busca_binaria(potes, acucar)
print(f"  -> achou no pote {pos} com {n} olhadas")
