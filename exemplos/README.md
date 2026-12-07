# Exemplo medido: o 3×3×3 rodado sobre o próprio kit

O `combina.py` rodado de verdade em **07/12/2026, 00:24** (horário de Brasília), com Python 3.12.3, usando 3 aberturas, 3 meios e 3 finais que divulgam este kit.

## Entradas

| Arquivo | O que tem |
|---|---|
| [`entrada/aberturas.txt`](entrada/aberturas.txt) | A1 produto ("Divulgue sem Aparecer: um kit grátis…"), A2 contrário ("Pare de adiar o vídeo…"), A3 pergunta que cutuca ("Quantos vídeos você já deixou de gravar…") |
| [`entrada/meios.txt`](entrada/meios.txt) | M1 os 4 caminhos, M2 roteiros e série, M3 o método 3×3×3 |
| [`entrada/finais.txt`](entrada/finais.txt) | F1, F2 e F3: três perguntas de verdade + "o kit está grátis no inema.club, direto na internet" |

## Comando

```bash
python3 metodo-3x3x3/combina.py exemplos/entrada/aberturas.txt exemplos/entrada/meios.txt exemplos/entrada/finais.txt --saida exemplos/saida
```

## Resultado

- **27 combinações**, de `V01 A1-M1-F1` a `V27 A3-M3-F3`, todas diferentes.
- **De 91 a 108 palavras** por roteiro: a mais curta é a `V04` (91 palavras, ~36 s) e a mais longa, a `V11` (108 palavras, ~43 s). Todas cabem num reel de 30 a 60 s.
- Duração estimada a 2,5 palavras por segundo; a real depende da voz.

| Arquivo | O que é |
|---|---|
| [`saida/terminal.txt`](saida/terminal.txt) | a saída do terminal, inteira |
| [`saida/roteiros.md`](saida/roteiros.md) | os 27 roteiros completos |
| [`saida/planilha.csv`](saida/planilha.csv) | a planilha com as 27 linhas, códigos, palavras e duração |

## O que este exemplo não mede

A planilha está com as colunas de métricas vazias: as 27 versões não foram publicadas. Este exemplo mostra o script funcionando, não qual abertura venceu. Quando você publicar as suas, as métricas são suas.

O `monta.sh` (montagem em lote) e o `decide.py` foram testados em 07/12/2026 com 9 pedaços de vídeo de teste de 2 s gerados pelo ffmpeg (27 versões em 1080x1920 em 26 s) e com uma planilha de números inventados para teste. Esses números não são resultado de nada e não estão aqui.
