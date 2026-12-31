# Dia 012 - A despensa organizada: pilha e fila
# Pilha (LIFO): ultimo que entra, primeiro que sai - igual a pilha de pratos.
# Fila (FIFO): primeiro que entra, primeiro que sai - igual a fila das formigas.
from collections import deque

print("=== PILHA DE PRATOS (LIFO) ===")
pilha = []
for prato in ["prato 1", "prato 2", "prato 3", "prato 4", "prato 5"]:
    pilha.append(prato)            # entra no topo
    print(f"empilhou {prato:8} -> pilha: {pilha}")
while pilha:
    saiu = pilha.pop()             # sai do topo: sempre o ultimo que entrou
    print(f"desempilhou {saiu:8} -> pilha: {pilha}")

print()
print("=== FILA DAS FORMIGAS (FIFO) ===")
fila = deque()
for formiga in ["formiga 1", "formiga 2", "formiga 3", "formiga 4", "formiga 5"]:
    fila.append(formiga)           # entra atras
    print(f"{formiga} entrou na fila -> {list(fila)}")
while fila:
    atendida = fila.popleft()      # sai da frente: sempre a primeira que chegou
    print(f"{atendida} pegou o acucar -> fila: {list(fila)}")

print()
print("Mesma ideia, duas disciplinas: quem sai primeiro muda tudo.")
