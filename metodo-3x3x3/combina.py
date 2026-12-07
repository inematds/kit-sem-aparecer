#!/usr/bin/env python3
"""combina.py — método 3×3×3 do Kit Divulgue sem Aparecer (INEMA, licença MIT).

Recebe 3 arquivos de texto (aberturas, meios, finais), cada um com 3 blocos,
e monta as 27 combinações: 3 aberturas × 3 meios × 3 finais.

Formato de cada arquivo de entrada (UTF-8):
  - os 3 blocos são separados por uma linha que tem só  ---
  - linhas que começam com # são comentários e são ignoradas
  - linhas em branco no começo e no fim de cada bloco são ignoradas

Uso:
  python3 combina.py aberturas.txt meios.txt finais.txt
  python3 combina.py aberturas.txt meios.txt finais.txt --saida pasta/

Sem --saida, imprime só a lista das 27 combinações.
Com --saida, também grava na pasta:
  roteiros.md   os 27 roteiros completos, numerados V01 a V27
  planilha.csv  a planilha de medição já com as 27 linhas e os códigos

Só usa a biblioteca padrão do Python 3 (testado no 3.10 ou mais novo).
"""

import argparse
import csv
import itertools
import os
import sys

VERSAO = "1.0.0"
PALAVRAS_POR_SEGUNDO = 2.5  # fala calma em português: ~150 palavras por minuto
COLUNAS_PLANILHA = [
    "id", "codigo", "abertura", "meio", "final", "palavras", "duracao_estimada_s",
    "data_publicacao", "plataforma", "visualizacoes", "retencao_3s_pct",
    "pct_assistido", "comentarios", "observacoes",
]


class ErroEntrada(Exception):
    pass


def ler_blocos(caminho, nome):
    """Lê um arquivo e devolve a lista com exatamente 3 blocos de texto."""
    try:
        with open(caminho, encoding="utf-8") as arq:
            linhas = arq.read().splitlines()
    except FileNotFoundError:
        raise ErroEntrada(f"arquivo de {nome} não encontrado: {caminho}")
    except UnicodeDecodeError:
        raise ErroEntrada(f"o arquivo de {nome} não está em UTF-8: {caminho}")

    blocos, atual = [], []
    for linha in linhas:
        if linha.strip() == "---":
            blocos.append(atual)
            atual = []
        elif linha.lstrip().startswith("#"):
            continue
        else:
            atual.append(linha.rstrip())
    blocos.append(atual)

    textos = ["\n".join(b).strip() for b in blocos]
    textos = [t for t in textos if t]
    if len(textos) != 3:
        raise ErroEntrada(
            f"o arquivo de {nome} ({caminho}) tem {len(textos)} bloco(s) com texto; "
            "precisa de exatamente 3, separados por uma linha com só ---"
        )
    return textos


def contar_palavras(texto):
    return len(texto.split())


def combinar(aberturas, meios, finais):
    """Devolve as 27 combinações, na ordem A1-M1-F1, A1-M1-F2, ... A3-M3-F3."""
    combos = []
    indices = itertools.product(range(3), range(3), range(3))
    for n, (a, m, f) in enumerate(indices, start=1):
        texto = "\n\n".join([aberturas[a], meios[m], finais[f]])
        palavras = contar_palavras(texto)
        combos.append({
            "id": f"V{n:02d}",
            "codigo": f"A{a + 1}-M{m + 1}-F{f + 1}",
            "abertura": f"A{a + 1}",
            "meio": f"M{m + 1}",
            "final": f"F{f + 1}",
            "texto": texto,
            "palavras": palavras,
            "duracao_estimada_s": round(palavras / PALAVRAS_POR_SEGUNDO),
        })
    return combos


def gravar_roteiros(combos, caminho):
    with open(caminho, "w", encoding="utf-8") as arq:
        arq.write("# 27 roteiros do método 3×3×3\n\n")
        arq.write(f"Gerado por combina.py {VERSAO}. Duração estimada a "
                  f"{PALAVRAS_POR_SEGUNDO:g} palavras por segundo.\n\n")
        for c in combos:
            arq.write(f"## {c['id']} · {c['codigo']} · {c['palavras']} palavras · "
                      f"~{c['duracao_estimada_s']} s\n\n")
            arq.write(c["texto"] + "\n\n")


def gravar_planilha(combos, caminho):
    with open(caminho, "w", encoding="utf-8", newline="") as arq:
        escritor = csv.DictWriter(arq, fieldnames=COLUNAS_PLANILHA, extrasaction="ignore")
        escritor.writeheader()
        for c in combos:
            escritor.writerow(c)


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Monta as 27 combinações do método 3×3×3 (3 aberturas × 3 meios × 3 finais).")
    p.add_argument("aberturas", help="arquivo com as 3 aberturas")
    p.add_argument("meios", help="arquivo com os 3 meios")
    p.add_argument("finais", help="arquivo com os 3 finais")
    p.add_argument("--saida", help="pasta onde gravar roteiros.md e planilha.csv")
    p.add_argument("--versao", action="version", version=f"combina.py {VERSAO}")
    args = p.parse_args(argv)

    try:
        aberturas = ler_blocos(args.aberturas, "aberturas")
        meios = ler_blocos(args.meios, "meios")
        finais = ler_blocos(args.finais, "finais")
    except ErroEntrada as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2

    combos = combinar(aberturas, meios, finais)

    print(f"combina.py {VERSAO} · 3 aberturas × 3 meios × 3 finais = {len(combos)} combinações")
    print()
    for c in combos:
        print(f"{c['id']}  {c['codigo']}  {c['palavras']:>3} palavras  ~{c['duracao_estimada_s']:>2} s")
    menor = min(combos, key=lambda c: c["palavras"])
    maior = max(combos, key=lambda c: c["palavras"])
    print()
    print(f"Mais curta: {menor['id']} ({menor['palavras']} palavras, ~{menor['duracao_estimada_s']} s) · "
          f"mais longa: {maior['id']} ({maior['palavras']} palavras, ~{maior['duracao_estimada_s']} s)")

    if args.saida:
        os.makedirs(args.saida, exist_ok=True)
        rot = os.path.join(args.saida, "roteiros.md")
        pla = os.path.join(args.saida, "planilha.csv")
        gravar_roteiros(combos, rot)
        gravar_planilha(combos, pla)
        print(f"Gravado: {rot}")
        print(f"Gravado: {pla}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
