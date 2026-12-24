# Aula 001 — Python: analisador de logs e força bruta

⬅️ Voltar para a [sequência de aulas](README.md) ·
Próxima aula: [002 — Bash](dia-002-bash-logs.md)

- **Tempo estimado:** 30–45 minutos
- **Pré-requisitos:** Python 3 instalado. Confira com `python3 --version`
  (qualquer versão 3.8+ serve). Nenhuma biblioteca externa é necessária.
- **Código desta aula:** pasta `#28_Python/dia-001-analisador-logs/`,
  arquivo `analisador_logs.py` (já está na `main`).

## Objetivo

Ao final desta aula você terá rodado um programa que lê um log de
login, conta quantas vezes cada usuário e cada IP falharam ao tentar
entrar, e dispara um alerta quando um IP falha muitas vezes seguidas —
o sinal clássico de um **ataque de força bruta** (alguém tentando
adivinhar a senha na base da repetição).

## O conceito, em linguagem simples

Um **log** é um diário que o sistema escreve sozinho: cada linha diz
*quando* aconteceu, *o quê* aconteceu (`FAILED` = falhou, `SUCCESS` =
deu certo), *quem* tentou (`user=`) e *de onde* (`ip=`).

O programa faz o que um analista de segurança faz olhando esse diário:
**conta as falhas**. Para contar, ele usa um **dicionário** — uma
estrutura que guarda pares "chave → valor", como uma agenda: a chave é
o IP, o valor é quantas vezes ele falhou. O Python já tem um contador
pronto para isso, o `collections.Counter`: cada vez que um IP aparece,
ele soma 1 sozinho.

Se um mesmo IP acumulou **3 ou mais falhas**, o programa considera
suspeito e imprime `ALERTA`. Esse número 3 é o **limite** (*threshold*) —
e é ele que você vai mudar no exercício.

## Passo a passo

1. Abra o terminal e entre na pasta do repositório:

   ```bash
   cd GitHub_PROJECT
   ```

2. Entre na pasta da aula. Atenção: o nome começa com `#`, então use
   aspas, senão o terminal entende `#` como comentário:

   ```bash
   cd '#28_Python/dia-001-analisador-logs'
   ```

3. Veja o que tem na pasta:

   ```bash
   ls
   ```

   Você deve ver `analisador_logs.py` e `README.md`.

4. Rode o programa:

   ```bash
   python3 analisador_logs.py
   ```

5. Compare com a saída esperada abaixo. Se bateu, o programa rodou.

6. Abra o arquivo `analisador_logs.py` no seu editor e leia com calma,
   nesta ordem: primeiro o `LOG_EXEMPLO` (os dados), depois a função
   `analisar` (a contagem), por último o bloco `if __name__` (a
   impressão do resultado).

7. Faça o exercício da próxima seção.

## Saída esperada

```text
Falhas por IP: {'192.168.0.10': 2, '203.0.113.7': 4}
Falhas por usuário: {'eduardo': 2, 'admin': 4}
Logins com sucesso: 1
ALERTA: 203.0.113.7 teve 4 falhas - possível força bruta
```

Como ler essa saída:

- O IP `192.168.0.10` (rede interna, o próprio Eduardo) falhou 2 vezes
  e depois conseguiu entrar — comportamento normal de quem errou a
  senha.
- O IP `203.0.113.7` (externo) falhou **4 vezes** tentando entrar como
  `admin` e nunca conseguiu — comportamento de ataque. Por isso o
  alerta.

## Exercício — a sua modificação

1. No arquivo `analisador_logs.py`, ache a linha
   `def analisar(linhas, limite=3):` e troque o limite de `3` para `2`.
2. **Antes de rodar**, preveja: quem mais vai entrar no alerta?
3. Rode de novo: `python3 analisador_logs.py`
4. Confira: agora o `192.168.0.10` também dispara alerta. Pense: isso é
   bom (mais segurança) ou ruim (alarme falso para usuário legítimo)?
   Esse equilíbrio é o coração de um alerta de segurança de verdade.
5. Bônus: adicione uma linha nova ao `LOG_EXEMPLO` (por exemplo, mais
   uma falha do `eduardo`) e preveja o resultado antes de rodar.

## Como conferir se deu certo

- [ ] O programa rodou sem erro e a saída bateu com a esperada.
- [ ] Você sabe explicar, com suas palavras, por que o IP externo
      disparou alerta e o interno não.
- [ ] Você mudou o limite para 2, previu o efeito e confirmou rodando.
- [ ] Você escreveu 3 linhas no diário de bordo.

## Erros comuns

- **`python3: command not found`** — o Python não está instalado ou não
  está no PATH. Instale de [python.org](https://www.python.org) ou, no
  Windows, tente o comando `py analisador_logs.py`.
- **`No such file or directory`** ao dar `cd` — provavelmente você
  esqueceu as aspas em volta da pasta com `#`, ou está na pasta errada.
  Use `pwd` para ver onde você está e `ls` para ver as pastas.
- **Saída diferente da esperada** — confira se você não alterou o
  `LOG_EXEMPLO` sem querer. Para voltar ao original:
  `git checkout -- analisador_logs.py` (isso desfaz suas alterações no
  arquivo — só use se quiser mesmo recomeçar).
