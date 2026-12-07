# Método 3×3×3: 27 versões para descobrir qual abertura segura a atenção

Você não sabe qual começo faz a pessoa parar de rolar a tela. Ninguém sabe antes de testar. O método 3×3×3 transforma esse chute em teste: você prepara **3 aberturas, 3 meios e 3 finais** e combina tudo. São 3 × 3 × 3 = **27 versões** do mesmo vídeo, feitas com só 9 pedaços.

## O que tem nesta pasta

| Arquivo | Para que serve |
|---|---|
| `combina.py` | monta as 27 combinações e os 27 roteiros a partir de 3 arquivos de texto |
| `planilha.csv` | a planilha vazia de medição, com as 27 linhas e os códigos |
| `monta.sh` | junta os 9 pedaços de vídeo nas 27 versões, em lote (precisa do ffmpeg) |
| `decide.py` | lê a planilha preenchida e compara cada abertura, meio e final só entre versões que mudam só aquela parte |

## Por que funciona

- **Você grava (ou gera) 9 pedaços, não 27 vídeos.** Com avatar ou só voz, cada pedaço é um trecho curto. A combinação é trabalho de edição, não de gravação.
- **Você compara uma coisa de cada vez.** Duas versões que só mudam a abertura mostram o efeito da abertura. É assim que você descobre o que segura a atenção, e não "qual vídeo deu sorte".
- **Os pedaços viram estoque.** A abertura que venceu volta no próximo tema; o final que mais puxou comentário também.

## As 3 partes

| Parte | Duração | O que faz | Regra |
|---|---|---|---|
| **Abertura (A1, A2, A3)** | 3 a 8 s | o gancho dos 3 primeiros segundos + 1 frase de apoio | cada uma de um tipo diferente (veja `../roteiros/ganchos.md`) |
| **Meio (M1, M2, M3)** | 20 a 40 s | o desenvolvimento: o que a pessoa ganha, como funciona, a prova | não pode depender de uma abertura específica |
| **Final (F1, F2, F3)** | 5 a 10 s | uma pergunta de verdade + onde está o que você oferece | nunca "comenta PALAVRA", "link na bio" ou "me pede o link" |

**A regra que faz o método funcionar:** qualquer abertura tem de encaixar em qualquer meio, e qualquer meio em qualquer final. Não comece o meio com "como eu disse" nem termine a abertura com "e agora vou mostrar os três passos" se só um meio tem três passos. Depois de rodar o script, leia pelo menos 4 versões inteiras em voz alta.

## Passo a passo

1. **Escreva os 3 arquivos.** Um para aberturas, um para meios, um para finais. Em cada arquivo, separe os 3 blocos com uma linha que tem só `---`. Linhas que começam com `#` são comentários. Modelo pronto em [`../exemplos/entrada/`](../exemplos/entrada/).
2. **Rode o script** (precisa só do Python 3, sem instalar nada):
   ```bash
   python3 combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes
   ```
   Ele imprime as 27 combinações com o número de palavras e a duração estimada (2,5 palavras por segundo) e grava:
   - `minhas-versoes/roteiros.md`: os 27 roteiros completos, numerados de V01 a V27;
   - `minhas-versoes/planilha.csv`: a planilha de medição com as 27 linhas já preenchidas com os códigos.
3. **Grave ou gere os 9 pedaços**, cada um num arquivo com o nome do código: `A1.mp4`, `M2.mp4`, `F3.mp4`.
4. **Monte as versões** juntando os pedaços na ordem do código (`A2-M1-F3` = `A2.mp4` + `M1.mp4` + `F3.mp4`). Dá para fazer em qualquer editor, ou as 27 de uma vez com o `monta.sh` (precisa do ffmpeg):
   ```bash
   bash monta.sh modulos minhas-versoes/planilha.csv versoes
   ```
   O passo a passo completo está no [`../PLAYBOOK.md`](../PLAYBOOK.md).
5. **Publique e meça.** Anote na planilha as métricas de cada versão (abaixo).
6. **Decida** com a regra do fim desta página. O `decide.py` lê a planilha preenchida e compara cada pedaço só entre versões que mudam só ele:
   ```bash
   python3 decide.py minhas-versoes/planilha.csv
   ```

Você não precisa publicar as 27. Um jeito leve de começar: publique as 3 versões que só mudam a abertura (`A1-M1-F1`, `A2-M1-F1`, `A3-M1-F1`). Achou a abertura vencedora, teste os 3 meios com ela. Depois os 3 finais. São 9 publicações em vez de 27, e cada rodada responde uma pergunta.

## As colunas da planilha

| Coluna | O que anotar | Onde achar |
|---|---|---|
| `id`, `codigo` | V01 a V27 e o código A-M-F | já vem preenchido |
| `palavras`, `duracao_estimada_s` | contagem do script | o script preenche |
| `data_publicacao`, `plataforma` | quando e onde saiu | você |
| `visualizacoes` | quantas vezes o vídeo começou a tocar | painel de métricas da rede |
| `retencao_3s_pct` | % de quem continuou depois dos 3 primeiros segundos | gráfico de retenção da rede (o nome muda de rede para rede) |
| `pct_assistido` | % médio do vídeo que as pessoas assistiram | painel de métricas da rede |
| `comentarios` | número de comentários | o próprio post |
| `observacoes` | o que você percebeu (horário, tema do dia, repost) | você |

Anote depois do mesmo intervalo para todas (por exemplo, 48 horas depois de publicar), senão a comparação fica torta.

## Como decidir

- **Abertura:** olhe `retencao_3s_pct`. É a métrica que a abertura controla.
- **Meio:** olhe `pct_assistido` entre versões com a mesma abertura.
- **Final:** olhe `comentarios` entre versões com a mesma abertura e o mesmo meio.
- **Poucos dados, pouca certeza.** Com poucas centenas de visualizações por versão, diferença pequena pode ser acaso. Considere vencedora a parte que ganha por uma margem clara e repete o resultado num segundo tema.
- **Guarde as vencedoras** num arquivo de estoque. Elas são o ponto de partida do próximo 3×3×3.

## Exemplo medido

O script rodado de verdade com 3 aberturas, 3 meios e 3 finais sobre o próprio kit está em [`../exemplos/`](../exemplos/): as entradas, a saída do terminal, os 27 roteiros e a planilha.
