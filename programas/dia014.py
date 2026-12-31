#!/usr/bin/env python3
"""
Dia 014 - As formacoes dos batalhoes (padroes numericos)

O Exercito das Formigas treina quatro formacoes, todas desenhadas
com lacos dentro de lacos:
  1. Triangulo de Floyd   - numeros em ordem, sem repetir
  2. Triangulo de Pascal  - cada numero soma os dois de cima
  3. Piramide             - sobe ate o topo e desce, simetrica
  4. Triangulo 0-1        - alternando como tabuleiro de xadrez
"""

LINHAS = 5


def floyd(n=LINHAS):
    """Um contador so, marcando o passo fileira apos fileira."""
    contador = 1
    linhas = []
    for i in range(1, n + 1):            # laco de fora: fileiras
        linha = []
        for _ in range(i):               # laco de dentro: soldados
            linha.append(contador)
            contador += 1
        linhas.append(linha)
    return linhas


def pascal(n=LINHAS):
    """Cada soldado carrega a soma dos dois companheiros de cima."""
    linhas = []
    for i in range(n):
        linha = [1] * (i + 1)            # bordas sempre 1
        for j in range(1, i):            # miolo: soma dos dois acima
            linha[j] = linhas[i - 1][j - 1] + linhas[i - 1][j]
        linhas.append(linha)
    return linhas


def piramide(n=LINHAS):
    """Sobe 1..i e desce i-1..1: formacao simetrica."""
    linhas = []
    for i in range(1, n + 1):
        sobe = list(range(1, i + 1))
        desce = list(range(i - 1, 0, -1))
        linhas.append(sobe + desce)
    return linhas


def zero_um(n=LINHAS):
    """Par ou impar decide o uniforme: (i + j) % 2."""
    linhas = []
    for i in range(n):
        linha = [1 if (i + j) % 2 == 0 else 0 for j in range(i + 1)]
        linhas.append(linha)
    return linhas


def mostrar(titulo, linhas, centrar=False):
    print(f"\n{titulo}")
    largura = max(len(l) for l in linhas)
    for linha in linhas:
        texto = " ".join(str(x) for x in linha)
        if centrar:
            texto = texto.center(largura * 2 - 1)
        print(texto)


if __name__ == "__main__":
    print("Dia 014 - As formacoes dos batalhoes")
    mostrar("1. Triangulo de Floyd", floyd())
    mostrar("2. Triangulo de Pascal", pascal(), centrar=True)
    mostrar("3. Piramide", piramide(), centrar=True)
    mostrar("4. Triangulo 0-1", zero_um())
    print("\nQuatro formacoes, dois lacos aninhados.")
