#!/usr/bin/env python3
"""Dia 013 - Contando a colonia (recursao).

A rainha quer saber quantas formigas tem a colonia inteira.
Ninguem conta uma por uma: cada formiga pergunta as filhas
"quantas sao voces, com as suas filhas?" e soma as respostas.

A arvore da familia: rainha -> 2 filhas -> 4 netas -> 8 bisnetas.
Total esperado: 1 + 2 + 4 + 8 = 15 formigas.
"""


# Cada formiga e um dicionario: nome + lista de filhas.
# Quem nao tem filhas tem a lista vazia: e o caso base.
def formiga(nome, filhas=None):
    return {"nome": nome, "filhas": filhas or []}


rainha = formiga("Rainha", [
    formiga("Filha A", [
        formiga("Neta A1", [formiga("Bisneta A1a"), formiga("Bisneta A1b")]),
        formiga("Neta A2", [formiga("Bisneta A2a"), formiga("Bisneta A2b")]),
    ]),
    formiga("Filha B", [
        formiga("Neta B1", [formiga("Bisneta B1a"), formiga("Bisneta B1b")]),
        formiga("Neta B2", [formiga("Bisneta B2a"), formiga("Bisneta B2b")]),
    ]),
])


def contar(f, nivel=0):
    """Conta f e todas as descendentes dela, com recursao."""
    recuo = "  " * nivel
    if not f["filhas"]:
        # Caso base: nao tem filhas, responde "uma, so eu".
        print(f"{recuo}{f['nome']}: nao tenho filhas, sou 1")
        return 1
    print(f"{recuo}{f['nome']} pergunta as filhas...")
    total = 1  # ela mesma
    for filha in f["filhas"]:
        total += contar(filha, nivel + 1)  # a funcao chama ela mesma
    print(f"{recuo}{f['nome']}: minha familia tem {total}")
    return total


if __name__ == "__main__":
    total = contar(rainha)
    print()
    print(f"A colonia inteira tem {total} formigas.")
    assert total == 15, total
