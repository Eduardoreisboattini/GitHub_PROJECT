# Dia 005 - Auditor de senha (Python)
# As formigas tentam adivinhar a senha da cozinha. A sua aguenta?

def auditar(senha):
    pontos = 0
    dicas = []
    if len(senha) >= 12:
        pontos += 1
    else:
        dicas.append("use pelo menos 12 caracteres")
    if any(c.isupper() for c in senha):
        pontos += 1
    else:
        dicas.append("adicione uma letra maiuscula")
    if any(c.islower() for c in senha):
        pontos += 1
    else:
        dicas.append("adicione uma letra minuscula")
    if any(c.isdigit() for c in senha):
        pontos += 1
    else:
        dicas.append("adicione um numero")
    if any(not c.isalnum() for c in senha):
        pontos += 1
    else:
        dicas.append("adicione um simbolo, tipo ! ou #")
    return pontos, dicas

testes = ["formiga", "Formiga2026!", "Acucar#NaCozinha51"]
for senha in testes:
    pontos, dicas = auditar(senha)
    veredito = "FORTE" if pontos == 5 else "FRACA"
    print(f"{senha!r}: {pontos}/5 - {veredito}")
    for dica in dicas:
        print(f"  -> {dica}")

