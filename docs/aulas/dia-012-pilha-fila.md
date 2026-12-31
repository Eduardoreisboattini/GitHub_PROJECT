# Dia 012 — A despensa organizada: pilha e fila

As formigas acharam o caminho da casa no Dia 011. Agora precisam organizar a
despensa: pratos empilhados de um lado, fila de formigas esperando o açúcar do
outro. Duas estruturas que aparecem em todo programa: a **pilha** e a **fila**.

## Passo 1 — A pilha de pratos (LIFO)

Pilha é igual à pilha de pratos: o último que entra é o primeiro que sai.
Empilhou o prato, tirou o de cima. Em inglês, **LIFO** (*Last In, First Out*).
Só se mexe no topo: não dá para tirar o prato do meio sem desmontar a pilha.

No código, a pilha é uma lista:

```python
pilha = []
pilha.append("prato 1")   # entra no topo
pilha.append("prato 2")
pilha.pop()               # sai do topo -> "prato 2", o último que entrou
```

## Passo 2 — A fila das formigas (FIFO)

Fila é o contrário: a primeira formiga que chega é a primeira atendida.
**FIFO** (*First In, First Out*). Entra atrás, sai pela frente.

No código, a fila usa uma `deque` (fila de duas pontas), que tira da frente
sem esforço:

```python
from collections import deque

fila = deque()
fila.append("formiga 1")  # entra atrás
fila.append("formiga 2")
fila.popleft()            # sai da frente -> "formiga 1", a primeira que chegou
```

> Por que não usar lista na fila? Tirar da frente de uma lista (`pop(0)`)
> obriga o Python a empurrar todos os outros itens uma casa para trás.
> A `deque` foi feita para isso: entrar e sair pelas duas pontas é rápido.

## Passo 3 — O programa completo

O programa do dia ([`programas/dia012.py`](../../programas/dia012.py)) empilha
5 pratos e desempilha todos, depois coloca 5 formigas na fila e atende todas,
mostrando o estado a cada passo. Rode com:

```bash
python3 programas/dia012.py
```

Saída (resumo): os pratos saem na ordem 5, 4, 3, 2, 1 — o contrário da
entrada. As formigas são atendidas na ordem 1, 2, 3, 4, 5 — a mesma da chegada.

## Passo 4 — Onde isso aparece

- **Pilha:** o botão *desfazer* de qualquer editor (desfaz sempre a última
  ação), o botão *voltar* do navegador, a pilha de chamadas de funções.
- **Fila:** clientes atendidos por ordem de chegada, tarefas esperando
  impressão, e a busca em largura do Dia 011, que usava uma fila para guardar
  os próximos cômodos a visitar.

## Resumo

| Estrutura | Entra | Sai | Regra | Exemplo |
|---|---|---|---|---|
| Pilha | no topo (`append`) | do topo (`pop`) | LIFO | pilha de pratos, desfazer |
| Fila | atrás (`append`) | da frente (`popleft`) | FIFO | fila do açúcar, atendimento |

Mesma ideia, duas disciplinas: quem sai primeiro muda tudo.

---

© 2026 Kalish World. Todos os direitos reservados.
