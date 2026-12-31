# Dia 008 — As formigas e os azulejos

Os mesmos 25 azulejos do piso da casa. Quatro trajetórias das formigas.
Só muda a ordem de passar por cada azulejo.

## O piso

```
 1  2  3  4  5
 6  7  8  9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
```

Em Python, o piso é uma lista de listas (uma matriz):

```python
n = 5
m = [[r * n + c + 1 for c in range(n)] for r in range(n)]
```

## 1. Row by Row — linha por linha

```python
for i in range(n):
    for j in range(n):
        print(m[i][j])
```

Saída: `1 2 3 4 5 6 7 8 9 10 ... 25`

## 2. Snake — cobra

Vai numa linha, volta na seguinte, sem pular azulejo.

```python
for i in range(n):
    linha = m[i][::-1] if i % 2 else m[i]
    print(*linha)
```

Saída: `1 2 3 4 5 10 9 8 7 6 11 12 13 14 15 ...`

## 3. Diagonal

Cada diagonal soma linha + coluna constante.

```python
for d in range(2 * n - 1):
    for i in range(n):
        if 0 <= d - i < n:
            print(m[i][d - i])
```

Saída: `1 2 6 3 7 11 4 8 12 16 ...`

## 4. Spiral — espiral

Tira a primeira linha, gira o resto e repete.

```python
while m:
    print(*m.pop(0))
    m = [list(col) for col in zip(*m)][::-1]
```

Saída: `1 2 3 4 5 10 15 20 25 24 23 22 21 16 11 6 7 8 9 ... 13`

## O que aprendemos

- Matriz é lista de listas: `m[linha][coluna]`.
- A mesma matriz pode ser percorrida de vários jeitos.
- O código é tão importante quanto a animação: cada trajetória é um laço.

© 2026 Kalish World. Todos os direitos reservados.
