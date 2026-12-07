#!/usr/bin/env python3
"""decide.py — lê a planilha do 3×3×3 preenchida e compara cada pedaço de forma justa.

Uso:  python3 decide.py planilha.csv

Cada parte só é comparada entre versões em que as OUTRAS duas partes são iguais:
- Abertura (A1, A2, A3): pela retencao_3s_pct, com o mesmo meio e o mesmo final
- Meio (M1, M2, M3):     pelo pct_assistido, com a mesma abertura e o mesmo final
- Final (F1, F2, F3):    pelos comentarios, com a mesma abertura e o mesmo meio
Só entram as linhas com a métrica preenchida. Aceita vírgula ou ponto como decimal.
Python 3, só biblioteca padrão. Kit Divulgue sem Aparecer (INEMA, licença MIT).
"""

import csv
import sys
from collections import defaultdict

PARTES = [
    ("abertura", ("meio", "final"), "retencao_3s_pct", "retenção nos 3 s (%)"),
    ("meio", ("abertura", "final"), "pct_assistido", "% assistido"),
    ("final", ("abertura", "meio"), "comentarios", "comentários"),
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

    for parte, outras, coluna, rotulo in PARTES:
        # grupo = as outras duas partes fixas; dentro dele, valores por pedaço desta parte
        grupos = defaultdict(lambda: defaultdict(list))
        for linha in linhas:
            v = numero(linha.get(coluna))
            if v is None or not linha.get(parte):
                continue
            chave = tuple(linha.get(o, "") for o in outras)
            grupos[chave][linha[parte]].append(v)

        comparaveis = {k: g for k, g in grupos.items() if len(g) >= 2}
        print(f"{parte.upper()} · {rotulo}")
        if not comparaveis:
            print("  (ainda não há 2 versões que mudem só esta parte, com a métrica preenchida)\n")
            continue
        for chave in sorted(comparaveis):
            g = comparaveis[chave]
            medias = {k: sum(v) / len(v) for k, v in g.items()}
            topo = max(medias.values())
            no_topo = [k for k in medias if medias[k] == topo]
            print(f"  com {' + '.join(chave)}:")
            for k in sorted(medias):
                marca = ""
                if k in no_topo:
                    marca = "  <- maior" if len(no_topo) == 1 else "  <- empate"
                print(f"    {k}: {medias[k]:.1f}{marca}")
        print()
    print("Lembrete: com poucas visualizações, diferença pequena pode ser acaso. "
          "Confirme a vencedora num segundo tema.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
