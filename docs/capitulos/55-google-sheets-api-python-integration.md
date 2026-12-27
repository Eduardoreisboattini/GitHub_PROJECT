# Google Sheets API - Python Integration

> Pasta original: [#55_Google_Sheets_API_-_Python_Integration](../../%2355_Google_Sheets_API_-_Python_Integration/) · [← Todos os capítulos](README.md) · [Navegação](../navegacao.md)

## Objetivo
Entender Google Sheets API - Python Integration na prática, com um exemplo pequeno que roda/serve de referência, no ritmo de um programa por dia útil.

## Conceito em palavras simples
Google Sheets API - Python Integration é um capítulo da biblioteca do Programming Progress Tracker. Comece pelo exemplo abaixo, depois explore os exercícios numerados dentro da pasta original, do básico ao avançado.

## Exemplo
```python
# Exemplo: contar falhas por usuário
falhas = {}
for linha in open('login.log'):
    if 'FAILED' in linha:
        u = linha.split()[1]
        falhas[u] = falhas.get(u,0)+1
print(falhas)
```

## Passo a passo
1. Abra a [pasta original](../../%2355_Google_Sheets_API_-_Python_Integration/) e veja os arquivos numerados.
2. Rode/reproduza o exemplo acima e compare com o resultado esperado.
3. Faça **uma modificação sua** (mude um valor, um nome, uma regra).
4. Anote 3 linhas no [diário de bordo](../diario/README.md).

## Como conferir
- [ ] Exemplo reproduzido sem erro
- [ ] Modificação própria feita
- [ ] 3 linhas anotadas no diário

## Erros comuns
- Pular o exemplo e ir direto ao avançado.
- Copiar sem rodar. Rode sempre.
- Não anotar o que aprendeu.
