#!/usr/bin/env python3
"""decide.py — lê a planilha do 3×3×3 preenchida e mostra a média de cada pedaço.

Uso:  python3 decide.py planilha.csv

- Abertura (A1, A2, A3): média de retencao_3s_pct
- Meio (M1, M2, M3):     média de pct_assistido
- Final (F1, F2, F3):    média de comentarios
Só entram as linhas com a métrica preenchida. Aceita vírgula ou ponto como decimal.
Python 3, só biblioteca padrão. Kit Divulgue sem Aparecer (INEMA, licença MIT).
"""

import csv
import sys
from collections import defaultdict

PARTES = [
    ("abertura", "retencao_3s_pct", "retenção nos 3 s (%)"),
    ("meio", "pct_assistido", "% assistido"),
    ("final", "comentarios", "comentários"),
]


def numero(texto):
    texto = (texto or "").strip().replace("%", "").replace(",", ".")
    if not texto:
        return None
    try:
        return float(texto)
    except ValueError:
        return None


def main(argv):
    if len(argv) != 2:
        print("Uso: python3 decide.py planilha.csv", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as arq:
            linhas = list(csv.DictReader(arq))
    except FileNotFoundError:
        print(f"ERRO: planilha não encontrada: {argv[1]}", file=sys.stderr)
        return 2

    for parte, coluna, rotulo in PARTES:
        valores = defaultdict(list)
        for linha in linhas:
            v = numero(linha.get(coluna))
            if v is not None and linha.get(parte):
                valores[linha[parte]].append(v)
        print(f"{parte.upper()} · {rotulo}")
        if not valores:
            print("  (nenhuma linha com essa métrica preenchida)\n")
            continue
        medias = {k: sum(v) / len(v) for k, v in valores.items()}
        topo = max(medias.values())
        no_topo = [k for k in medias if medias[k] == topo]
        for k in sorted(medias):
            marca = ""
            if k in no_topo:
                marca = "  <- maior" if len(no_topo) == 1 else "  <- empate"
            print(f"  {k}: {medias[k]:.1f}  ({len(valores[k])} versão(ões)){marca}")
        print()
    print("Lembrete: com poucas visualizações, diferença pequena pode ser acaso. "
          "Confirme a vencedora num segundo tema.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
