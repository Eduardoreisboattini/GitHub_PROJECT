# Dia 010 - A fila por tamanho
# As formigas enfileiram os graos de acucar do menor para o maior.
# Algoritmo: ordenacao bolha (bubble sort).

graos = [5, 2, 6, 1, 4, 3]  # tamanho de cada grao, fora de ordem
n = len(graos)

print("Fila inicial:", graos)

# Laco de fora: conta as passadas pela fila.
# A cada passada, o maior grao que falta "borbulha" ate o fim.
for passada in range(n):
    trocou = False
    # Laco de dentro: compara dois vizinhos de cada vez.
    # Os ultimos "passada" graos ja estao no lugar, nao precisa olhar.
    for j in range(n - 1 - passada):
        if graos[j] > graos[j + 1]:  # esquerda maior? troca!
            graos[j], graos[j + 1] = graos[j + 1], graos[j]
            trocou = True
    print(f"Depois da passada {passada + 1}:", graos)
    if not trocou:  # ninguem trocou: a fila ja esta ordenada
        break

print("Fila ordenada:", graos)
