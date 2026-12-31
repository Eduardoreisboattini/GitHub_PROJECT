# Dia 008 - As formigas e os azulejos
# Os mesmos 25 azulejos do piso, 4 trajetorias diferentes.

n = 5
m = [[r * n + c + 1 for c in range(n)] for r in range(n)]

print("O piso da casa:")
for linha in m:
    print(linha)

print("\n1. Row by Row (linha por linha)")
for i in range(n):
    for j in range(n):
        print(m[i][j], end=" ")
print()

print("\n2. Snake (cobra)")
for i in range(n):
    linha = m[i][::-1] if i % 2 else m[i]
    print(*linha, end=" ")
print()

print("\n3. Diagonal")
for d in range(2 * n - 1):
    for i in range(n):
        if 0 <= d - i < n:
            print(m[i][d - i], end=" ")
print()

print("\n4. Spiral (espiral)")
copia = [linha[:] for linha in m]
while copia:
    print(*copia.pop(0), end=" ")
    copia = [list(col) for col in zip(*copia)][::-1]
print()
