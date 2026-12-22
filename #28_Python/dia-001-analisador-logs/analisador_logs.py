"""Dia 001 - Python + Cibersegurança: analisador de logs de login.

Objetivo didático: ler linhas de log, contar falhas por usuário/IP
e sinalizar possíveis tentativas de força bruta.
Conceitos: dicionários, laços, funções, leitura de texto, ordenação.
"""
from collections import Counter

LOG_EXEMPLO = """
2026-12-18 01:02:10 FAILED user=eduardo ip=192.168.0.10
2026-12-18 01:02:15 FAILED user=eduardo ip=192.168.0.10
2026-12-18 01:02:20 FAILED user=admin ip=203.0.113.7
2026-12-18 01:02:25 SUCCESS user=eduardo ip=192.168.0.10
2026-12-18 01:02:30 FAILED user=admin ip=203.0.113.7
2026-12-18 01:02:35 FAILED user=admin ip=203.0.113.7
2026-12-18 01:02:40 FAILED user=admin ip=203.0.113.7
""".strip().splitlines()


def analisar(linhas, limite=3):
    falhas_por_ip = Counter()
    falhas_por_usuario = Counter()
    sucessos = 0
    for linha in linhas:
        partes = dict(p.split("=", 1) for p in linha.split() if "=" in p)
        if "FAILED" in linha:
            falhas_por_ip[partes.get("ip", "?")] += 1
            falhas_por_usuario[partes.get("user", "?")] += 1
        elif "SUCCESS" in linha:
            sucessos += 1
    suspeitos = {ip: n for ip, n in falhas_por_ip.items() if n >= limite}
    return falhas_por_ip, falhas_por_usuario, sucessos, suspeitos


if __name__ == "__main__":
    por_ip, por_usuario, sucessos, suspeitos = analisar(LOG_EXEMPLO)
    print("Falhas por IP:", dict(por_ip))
    print("Falhas por usuário:", dict(por_usuario))
    print("Logins com sucesso:", sucessos)
    for ip, n in suspeitos.items():
        print(f"ALERTA: {ip} teve {n} falhas - possível força bruta")
