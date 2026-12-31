# Dia 014 — As formações dos batalhões (padrões numéricos)

A colônia foi contada no Dia 013. Agora o Exército das Formigas treina
formações: quatro batalhões, quatro desenhos feitos só com números.
Todos nascem do mesmo esqueleto — **laços aninhados**: o laço de fora
conta as fileiras, o de dentro coloca cada formiga no lugar.

Programa completo: [`programas/dia014.py`](../../programas/dia014.py)

## 1. Triângulo de Floyd — números em ordem, sem repetir

```python
contador = 1
for i in range(1, 6):        # fileiras
    for _ in range(i):       # soldados da fileira
        print(contador, end=" ")
        contador += 1
    print()
```

```
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15
```

O segredo é o **contador que nunca volta**: ele vive fora dos laços e
só anda para a frente. A fileira `i` tem exatamente `i` soldados.

## 2. Triângulo de Pascal — cada um soma os dois de cima

```python
linhas = []
for i in range(5):
    linha = [1] * (i + 1)                # bordas sempre 1
    for j in range(1, i):                # miolo
        linha[j] = linhas[i-1][j-1] + linhas[i-1][j]
    linhas.append(linha)
```

```
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

Cada formiga do miolo carrega a **soma dos dois companheiros da
fileira de cima**: o 6, por exemplo, é 3 + 3. Parece mágica, mas é só
adição — e esses números são os coeficientes binomiais, os mesmos da
probabilidade e do `(a + b) ** n`.

## 3. Pirâmide — sobe até o topo e desce

```python
for i in range(1, 6):
    sobe = list(range(1, i + 1))     # 1, 2, ..., i
    desce = list(range(i - 1, 0, -1))  # i-1, ..., 1
    print(" ".join(map(str, sobe + desce)))
```

```
        1
      1 2 1
    1 2 3 2 1
  1 2 3 4 3 2 1
1 2 3 4 5 4 3 2 1
```

Formação **simétrica**: a segunda metade é o espelho da primeira.
Centralizar na tela é imprimir o espaço certo antes de cada linha.

## 4. Triângulo 0-1 — alternando como tabuleiro de xadrez

```python
for i in range(5):
    for j in range(i + 1):
        print(1 if (i + j) % 2 == 0 else 0, end=" ")
    print()
```

```
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1
```

Quem decide o uniforme é o **resto da divisão por dois**: `(i + j) % 2`.
Soma par, entra 1; soma ímpar, entra 0. Par, ímpar, par, ímpar.

## O que aprendemos

- Laços aninhados: fora = fileiras, dentro = colunas.
- Um contador fora dos laços gera sequência contínua (Floyd).
- Guardar as linhas anteriores permite somar os dois de cima (Pascal).
- `range` subindo e descendo faz simetria (pirâmide).
- O operador `%` alterna padrões (0-1).

Quatro formações, dois laços aninhados. Mudou a ordem do comandante,
mudou a formação.

Um programa por dia útil. Amanhã as formigas exploram o formigueiro
por dentro.
