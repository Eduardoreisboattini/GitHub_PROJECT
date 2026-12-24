# Dia 004 — Patrulha das formigas em PowerShell

**Tempo estimado:** 15–20 minutos · **Pré-requisito:** Dia 003 (SQL) — a ideia é a mesma, muda a ferramenta.

## Objetivo
Contar, em PowerShell, quantas tentativas das formigas foram barradas em cada
entrada da casa e disparar um alerta onde o exército insiste. Ao final você terá
usado `Where-Object`, `Group-Object` e `Sort-Object` — o trio do dia a dia de
quem trabalha com suporte e infraestrutura no Windows.

## O conceito, em linguagem simples
No PowerShell, o pipe (`|`) passa **objetos**, não texto solto. Cada tentativa
é um objeto com `Entrada` e `Resultado`. Por isso dá para filtrar, agrupar e
ordenar sem cortar colunas na mão — é o mesmo raciocínio do `WHERE`, `GROUP BY`
e `ORDER BY` do SQL do Dia 003.

## Passo a passo
1. Abra o PowerShell e entre na pasta do programa:
   ```powershell
   cd caminho\para\a\pasta
   ```
2. Veja a lista de tentativas no arquivo `patrulha-formigas.ps1`: cada linha é
   uma formiga tentando entrar, com a entrada e o resultado (`Barrada` ou `Entrou`).
3. Rode o programa:
   ```powershell
   .\patrulha-formigas.ps1
   ```
   Se o Windows bloquear script, rode uma vez com:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\patrulha-formigas.ps1
   ```
4. Leia o pipe de cima para baixo: `Where-Object` separa só as barradas,
   `Group-Object Entrada` junta por entrada, `Sort-Object Count -Descending`
   coloca a maior contagem primeiro.
5. Confira o alerta: onde a contagem chega a 3 (`$limiteAlerta`), o script
   aponta a rota principal do exército.

## Saída esperada
```
Tentativas barradas por entrada:
porta da cozinha: 4
ALERTA: rota principal do exercito de formigas: porta da cozinha
janela da sala: 2
```
A formiga que **entrou** pela janela não entra na conta — o `Where-Object`
filtrou só as barradas, igual ao `WHERE` do SQL.

## Sua modificação (2 minutos)
Antes de rodar, preveja: troque `$limiteAlerta = 3` para `$limiteAlerta = 2`.
O que acontece com a janela da sala? Rode e confira — ela também entra no alerta.

## Como conferir se deu certo
- [ ] A porta da cozinha aparece primeiro, com 4.
- [ ] O alerta aparece só para a porta da cozinha (limite 3).
- [ ] A janela da sala mostra 2, sem contar a formiga que entrou.
- [ ] Com limite 2, a janela também dispara alerta.

## Erros comuns
- **"A execução de scripts foi desabilitada":** use o comando com
  `-ExecutionPolicy Bypass` do passo 3.
- **Contagem errada:** confira se o filtro é `-eq "Barrada"` — sem ele, a
  formiga que entrou infla a janela para 3.
- **Ordem trocada:** sem `-Descending`, a menor contagem vem primeiro.

## Ligação com a sequência
Dia 001 Python · Dia 002 Bash · Dia 003 SQL · **Dia 004 PowerShell** — o mesmo
problema de contar e alertar, em quatro ferramentas. Pausa de Natal: o Dia 005
vem na segunda-feira.
