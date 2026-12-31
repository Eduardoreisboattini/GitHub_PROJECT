# Dia 011 — O mapa da casa: grafo e caminho mais curto (BFS)

As formigas organizaram a fila no Dia 010. Agora precisam do caminho
mais curto da porta até a despensa — sem passar pelo gato, que está
no banheiro.

## Passo 1 — A casa vira um mapa (grafo)

Cada cômodo é um **ponto** e cada porta é uma **linha** ligando dois
pontos. Em programação, isso se chama **grafo**. No Python, um grafo
cabe num dicionário: cada cômodo guarda a lista dos vizinhos.

```python
casa = {
    "porta":    ["sala"],
    "sala":     ["porta", "cozinha", "corredor"],
    "cozinha":  ["sala", "corredor", "banheiro"],
    "corredor": ["sala", "cozinha", "quarto"],
    "quarto":   ["corredor", "banheiro", "despensa"],
    "banheiro": ["cozinha", "quarto", "despensa"],  # o gato está aqui!
    "despensa": ["quarto", "banheiro"],
}
```

## Passo 2 — Explorar em ondas (busca em largura, BFS)

O truque é espalhar como água a partir do ponto de partida: primeiro
todos os vizinhos, depois os vizinhos dos vizinhos. É a **busca em
largura** (BFS, *breadth-first search*).

- Nível 0: porta
- Nível 1: sala
- Nível 2: cozinha, corredor
- Nível 3: quarto (o banheiro é pulado: tem gato!)
- Nível 4: despensa

Como a onda anda nível a nível, a primeira vez que ela chega à
despensa é pelo caminho mais curto. Nem um passo a mais.

## Passo 3 — A fila e o caderno

No código, duas estruturas fazem o trabalho:

- uma **fila** (`deque`) guarda quem falta visitar — quem entra
  primeiro, sai primeiro;
- um **caderno** (dicionário `veio_de`) anota de onde cada cômodo foi
  descoberto. É ele que impede andar em círculo e, no fim, permite
  reconstruir o caminho.

```python
from collections import deque

def caminho_mais_curto(grafo, inicio, destino, bloqueado=None):
    fila = deque([inicio])
    veio_de = {inicio: None}

    while fila:
        atual = fila.popleft()
        if atual == destino:
            break
        for vizinho in grafo[atual]:
            if vizinho == bloqueado or vizinho in veio_de:
                continue
            veio_de[vizinho] = atual
            fila.append(vizinho)

    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = veio_de[atual]
    return caminho[::-1]
```

## Passo 4 — Voltar pelo caderno

No fim, é só voltar pelo caderno, da despensa até a porta, e inverter
a lista. O caminho aparece:

```
Caminho mais curto (sem passar pelo gato):
porta -> sala -> corredor -> quarto -> despensa
4 portas atravessadas
```

## O que aprendemos

- **Grafo**: pontos (cômodos) ligados por linhas (portas).
- **BFS**: explorar em ondas garante o caminho mais curto.
- **Fila + caderno**: a fila organiza a visita; o caderno lembra o
  caminho de volta.
- É o mesmo truque que o GPS usa para achar a rota mais curta — só
  que na escala da formiga.

Programa completo: `programas/dia011.py`. Rode com
`python3 dia011.py`.

Um programa por dia útil. Amanhã as formigas organizam a despensa.
