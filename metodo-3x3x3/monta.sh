#!/usr/bin/env bash
# monta.sh — junta os 9 pedaços do método 3×3×3 nas 27 versões (Kit Divulgue sem Aparecer, INEMA, MIT).
#
# Uso:  bash monta.sh <pasta-dos-modulos> <planilha.csv> <pasta-de-saida>
#   <pasta-dos-modulos>  tem A1.mp4 A2.mp4 A3.mp4 M1.mp4 M2.mp4 M3.mp4 F1.mp4 F2.mp4 F3.mp4
#                        (cada pedaço com vídeo e áudio)
#   <planilha.csv>       a planilha gerada pelo combina.py (usa as colunas id e codigo)
#   <pasta-de-saida>     onde ficam V01_A1-M1-F1.mp4 ... V27_A3-M3-F3.mp4
#
# Precisa do ffmpeg. Saída vertical 1080x1920, 30 quadros por segundo, H.264 + AAC.
# Pedaço em outro tamanho é encaixado sem cortar (sobra vira faixa preta).
# Versão que já existe na saída é pulada; apague o arquivo para refazer.
set -euo pipefail

if [ $# -ne 3 ]; then
  echo "Uso: bash monta.sh <pasta-dos-modulos> <planilha.csv> <pasta-de-saida>" >&2
  exit 2
fi
MOD="$1"; PLAN="$2"; OUT="$3"
command -v ffmpeg >/dev/null || { echo "ERRO: ffmpeg não encontrado" >&2; exit 2; }
[ -f "$PLAN" ] || { echo "ERRO: planilha não encontrada: $PLAN" >&2; exit 2; }

for p in A1 A2 A3 M1 M2 M3 F1 F2 F3; do
  [ -f "$MOD/$p.mp4" ] || { echo "ERRO: falta o pedaço $MOD/$p.mp4" >&2; exit 2; }
done
mkdir -p "$OUT"

AJUSTE="scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30"
feitas=0; puladas=0
# lê id e codigo (colunas 1 e 2), pula o cabeçalho
while IFS=, read -r id codigo _; do
  [ "$id" = "id" ] && continue
  [ -z "$id" ] && continue
  IFS=- read -r a m f <<< "$codigo"
  destino="$OUT/${id}_${codigo}.mp4"
  if [ -f "$destino" ]; then puladas=$((puladas + 1)); continue; fi
  ffmpeg -nostdin -loglevel error -y \
    -i "$MOD/$a.mp4" -i "$MOD/$m.mp4" -i "$MOD/$f.mp4" \
    -filter_complex "[0:v]$AJUSTE[v0];[1:v]$AJUSTE[v1];[2:v]$AJUSTE[v2];\
[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[2:a]aresample=48000[a2];\
[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]" \
    -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 160k \
    -movflags +faststart "$destino"
  echo "ok  $destino"
  feitas=$((feitas + 1))
done < "$PLAN"

echo "Pronto: $feitas versão(ões) montada(s), $puladas já existiam."
