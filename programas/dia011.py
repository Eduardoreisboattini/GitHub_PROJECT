"""Dia 011 - O mapa da casa: grafo e caminho mais curto (BFS).

As formigas precisam ir da porta ate a despensa sem passar pelo
banheiro, onde esta o gato. Cada comodo e um ponto do grafo e cada
porta e uma ligacao entre dois pontos.
"""
from collections import deque

# O mapa da casa: comodo -> comodos vizinhos (ligados por uma porta)
casa = {
    "porta":    ["sala"],
    "sala":     ["porta", "cozinha", "corredor"],
    "cozinha":  ["sala", "corredor", "banheiro"],
    "corredor": ["sala", "cozinha", "quarto"],
    "quarto":   ["corredor", "banheiro", "despensa"],
    "banheiro": ["cozinha", "quarto", "despensa"],  # o gato esta aqui!
    "despensa": ["quarto", "banheiro"],
}

BLOQUEADO = "banheiro"  # sem passar pelo gato


def caminho_mais_curto(grafo, inicio, destino, bloqueado=None):
    """Busca em largura (BFS): explora em ondas, nivel a nivel."""
    fila = deque([inicio])          # quem falta visitar
    veio_de = {inicio: None}        # o caderno: de onde cada comodo foi descoberto

    while fila:
        atual = fila.popleft()
        if atual == destino:
            break
        for vizinho in grafo[atual]:
            if vizinho == bloqueado or vizinho in veio_de:
                continue            # gato ou comodo ja descoberto: pula
            veio_de[vizinho] = atual
            fila.append(vizinho)

    if destino not in veio_de:
        return None

    # Volta pelo caderno, do destino ate o inicio
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = veio_de[atual]
    return caminho[::-1]


if __name__ == "__main__":
    caminho = caminho_mais_curto(casa, "porta", "despensa", BLOQUEADO)
    print("Caminho mais curto (sem passar pelo gato):")
    print(" -> ".join(caminho))
    print(f"{len(caminho) - 1} portas atravessadas")
