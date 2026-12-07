# Playbook — a esteira do 3×3×3, da pasta vazia às 27 versões medidas

**O que você vai construir:** uma pasta de trabalho onde 9 pedaços de vídeo (3 aberturas, 3 meios, 3 finais) viram 27 versões prontas para publicar, com uma planilha que diz qual abertura segura a atenção. Você grava ou gera 9 pedaços, não 27 vídeos, e nunca precisa mostrar o rosto.

```
 textos/aberturas.txt ─┐
 textos/meios.txt  ────┼─► combina.py ─► roteiros/roteiros.md (27 roteiros)
 textos/finais.txt ────┘                 roteiros/planilha.csv (27 linhas)
                                                │
 você grava ou gera os 9 pedaços ─► modulos/A1.mp4 … F3.mp4
                                                │
                                   monta.sh ─► versoes/V01_A1-M1-F1.mp4 … V27
                                                │
                    publica + anota as métricas ─► medicao/planilha.csv
                                                │
                                   decide.py ─► abertura, meio e final vencedores
```

## Antes de começar

- **Python 3** (testado no 3.12; o `combina.py` e o `decide.py` só usam a biblioteca padrão, nada para instalar).
- **ffmpeg** só para montar em lote (testado no 6.1). Sem ele, monte as versões em qualquer editor de vídeo.
- **Bash** (testado no Linux, Ubuntu). No Windows, use o WSL ou monte no editor.
- **Custo:** zero para o método. O que pode custar é a ferramenta de avatar ou de voz, se você escolher os caminhos 3 ou 4 (veja [`caminhos/escolha-seu-caminho.md`](caminhos/escolha-seu-caminho.md)).
- Testado em 07/12/2026, numa pasta vazia, com 9 pedaços de vídeo de teste gerados pelo próprio ffmpeg.

## A árvore final

```
minha-esteira/
├── combina.py          monta as 27 combinações e os roteiros (copiado do kit)
├── monta.sh            junta os pedaços nas 27 versões (copiado do kit)
├── decide.py           compara cada pedaço com os outros dois fixos (copiado do kit)
├── textos/
│   ├── aberturas.txt   as 3 aberturas, separadas por ---
│   ├── meios.txt       os 3 meios
│   └── finais.txt      os 3 finais
├── roteiros/
│   ├── roteiros.md     os 27 roteiros completos (gerado)
│   └── planilha.csv    a planilha com as 27 linhas (gerada)
├── modulos/            A1.mp4 A2.mp4 A3.mp4 M1.mp4 M2.mp4 M3.mp4 F1.mp4 F2.mp4 F3.mp4
├── versoes/            V01_A1-M1-F1.mp4 … V27_A3-M3-F3.mp4 (gerado)
└── medicao/
    └── planilha.csv    a cópia que você preenche com as métricas
```

## Passos

🧠 = você · ⚙️ = script · 🤖 = Claude Code ou Codex (opcional)

### 1. Crie a pasta e copie as ferramentas ⚙️

**Objetivo:** ter a esteira montada em 1 minuto.

```bash
git clone https://github.com/inematds/kit-sem-aparecer
mkdir -p minha-esteira/{textos,roteiros,modulos,versoes,medicao}
cp kit-sem-aparecer/metodo-3x3x3/{combina.py,monta.sh,decide.py} minha-esteira/
cd minha-esteira
```

**Conferência:** `ls` → `combina.py  decide.py  medicao  modulos  monta.sh  roteiros  textos  versoes`

### 2. Escreva as 3 aberturas, os 3 meios e os 3 finais 🧠 (ou 🤖)

**Objetivo:** 9 textos que encaixam em qualquer combinação.

Comece copiando o exemplo do kit e trocando pelo seu tema:

```bash
cp ../kit-sem-aparecer/exemplos/entrada/*.txt textos/
```

Formato de cada arquivo: 3 blocos separados por uma linha que tem só `---`; linhas com `#` são comentários. Regras:
- **Aberturas:** 3 ganchos de tipos diferentes (dor, desejo, número, contraste, pergunta), de [`roteiros/ganchos.md`](roteiros/ganchos.md).
- **Meios:** nenhum começa com "como eu disse" nem depende de uma abertura específica.
- **Finais:** pergunta de verdade + onde está o que você oferece. Nunca "comenta PALAVRA", "link na bio" ou "me pede o link".

Se quiser ajuda de um assistente, cole este pedido no Claude Code, no Codex ou no seu chat de IA:

```text
Vou testar o método 3×3×3 num vídeo curto sobre: <SEU TEMA>. Público: <QUEM>.
Escreva 3 aberturas, 3 meios e 3 finais, em português do Brasil, falando com "você".
- Aberturas: 1 gancho de até 12 palavras + 1 frase de apoio; cada uma de um tipo diferente
  (dor, desejo, número, contraste ou pergunta que cutuca). Não comece com "Imagina", "Neste vídeo",
  "Você sabia" nem "Já pensou".
- Meios: 45 a 60 palavras cada, uma ideia só, com uma comparação do dia a dia.
  Qualquer meio tem de fazer sentido depois de qualquer abertura.
- Finais: uma pergunta de verdade sobre a experiência de quem assiste + onde está <O QUE EU OFEREÇO>.
  Proibido: "comenta PALAVRA", "link na bio", "me pede o link", "te mando no direct".
- Número só se eu tiver dado; não invente estatística.
Entregue 3 blocos de texto para cada arquivo, separados por uma linha com só ---.
```

**Conferência:** cada arquivo tem 2 linhas `---` → `grep -c '^---$' textos/*.txt` mostra `2` para os três.

### 3. Gere as 27 combinações ⚙️

```bash
python3 combina.py textos/aberturas.txt textos/meios.txt textos/finais.txt --saida roteiros
```

**Conferência:** a 1ª linha diz `3 aberturas × 3 meios × 3 finais = 27 combinações`, e `roteiros/` tem `roteiros.md` e `planilha.csv`. Veja a saída real do exemplo em [`exemplos/saida/terminal.txt`](exemplos/saida/terminal.txt).

Se um arquivo não tiver 3 blocos, o script para e diz qual, por exemplo: `ERRO: o arquivo de aberturas (textos/aberturas.txt) tem 2 bloco(s) com texto; precisa de exatamente 3`.

**Leia 4 roteiros inteiros em voz alta** em `roteiros/roteiros.md` (por exemplo V01, V14, V20 e V27). Se alguma emenda soar estranha, corrija o pedaço no `textos/` e rode de novo.

### 4. Grave ou gere os 9 pedaços 🧠

**Objetivo:** 9 arquivos de vídeo, cada um com imagem e som, com o nome do código.

Use o caminho que você escolheu em [`caminhos/escolha-seu-caminho.md`](caminhos/escolha-seu-caminho.md):
- **Voz + imagens / mãos / tela:** grave cada pedaço separado, com uma pausa curta no começo e no fim.
- **Avatar (foto ou gêmeo digital):** gere 9 vídeos curtos na ferramenta de avatar, um por pedaço, com o mesmo avatar, a mesma voz e o mesmo fundo. Gerar 9 pedaços curtos gasta menos créditos que gerar 27 vídeos inteiros.

Salve em `modulos/` com estes nomes: `A1.mp4 A2.mp4 A3.mp4 M1.mp4 M2.mp4 M3.mp4 F1.mp4 F2.mp4 F3.mp4`.

**Conferência:** `ls modulos | wc -l` → `9`

### 5. Monte as 27 versões em lote ⚙️

```bash
bash monta.sh modulos roteiros/planilha.csv versoes
```

O `monta.sh` lê a planilha, junta abertura + meio + final na ordem de cada código e grava `versoes/V01_A1-M1-F1.mp4` até `versoes/V27_A3-M3-F3.mp4`, em vertical 1080x1920. Pedaço horizontal é encaixado sem cortar. Versão que já existe é pulada; apague o arquivo para refazer.

**Conferência:** a última linha diz `Pronto: 27 versão(ões) montada(s), 0 já existiam.` e `ls versoes | wc -l` → `27`. No teste com 9 pedaços de 2 s, as 27 versões ficaram prontas em 26 s.

Se faltar um pedaço, o script para antes de começar: `ERRO: falta o pedaço modulos/F3.mp4`.

### 6. Publique 🧠

**Não precisa publicar as 27.** Faça em 3 rodadas de 3:
1. **Aberturas:** `V01` (A1-M1-F1), `V10` (A2-M1-F1), `V19` (A3-M1-F1). Só a abertura muda.
2. **Meios:** com a abertura vencedora, os 3 meios (ex.: se A2 venceu: `V10`, `V13`, `V16`).
3. **Finais:** com a abertura e o meio vencedores, os 3 finais.

Publique no mesmo horário, em dias diferentes, na mesma rede. Se a rede pedir, marque o vídeo como "conteúdo gerado ou alterado por IA" quando usar avatar ou voz sintética.

### 7. Meça 🧠

```bash
cp roteiros/planilha.csv medicao/planilha.csv
```

Abra `medicao/planilha.csv` numa planilha e preencha, **48 horas depois de cada publicação**: `data_publicacao`, `plataforma`, `visualizacoes`, `retencao_3s_pct`, `pct_assistido`, `comentarios`. Os números estão no painel de métricas de cada rede. Salve como CSV (separado por vírgula, UTF-8).

### 8. Decida ⚙️ + 🧠

```bash
python3 decide.py medicao/planilha.csv
```

Ele compara cada pedaço só entre versões que mudam só ele: as aberturas com o mesmo meio e o mesmo final (pela retenção nos 3 s), os meios com a mesma abertura e o mesmo final (pelo % assistido) e os finais com a mesma abertura e o mesmo meio (pelos comentários). Marca o maior de cada grupo, ou o empate. O formato da saída é este (os números são os seus):

```
ABERTURA · retenção nos 3 s (%)
  com M1 + F1:
    A1: <sua média>
    A2: <sua média>  <- maior
    A3: <sua média>
```

Enquanto não houver 2 versões que mudem só uma parte, ele avisa: `(ainda não há 2 versões que mudem só esta parte, com a métrica preenchida)`.

**Você decide:** com poucas centenas de visualizações, diferença pequena pode ser acaso. Fique com a vencedora só se ela ganhar por margem clara, e confirme num segundo tema.

### 9. Guarde as vencedoras e recomece 🧠

Copie as aberturas, meios e finais vencedores para um arquivo `estoque.md`. No próximo tema, uma das 3 aberturas novas é a vencedora antiga: ela vira o seu padrão de comparação.

## Ritmo sugerido

Não há agendamento automático: publicar e medir é com você.

| Quando | O quê |
|---|---|
| Domingo | passos 2 a 5 (textos, combinações, pedaços, montagem) |
| Segunda, quarta, sexta | uma publicação por dia da rodada da semana |
| Domingo seguinte | passo 7 e 8 (medir e decidir), depois a próxima rodada |

Em 3 semanas você tem a abertura, o meio e o final vencedores de um tema.

## Quando der errado

| Sintoma | Causa | Correção |
|---|---|---|
| `ERRO: ... tem 2 bloco(s) com texto` | faltou uma linha `---` ou um bloco ficou vazio | confira com `grep -c '^---$' textos/*.txt` (tem de dar 2) |
| `ERRO: ... não está em UTF-8` | o arquivo foi salvo em outra codificação | salve de novo como UTF-8 no editor |
| `ERRO: falta o pedaço` | nome diferente (ex.: `a1.mp4`, `A1.mov`) | renomeie para `A1.mp4` etc., maiúsculo, em MP4 |
| o ffmpeg reclama de áudio | um pedaço foi exportado sem som | exporte de novo com áudio (mesmo que seja silêncio) |
| uma emenda soa estranha | um meio depende de uma abertura | reescreva o meio para começar sozinho e rode o passo 3 de novo |
| `decide.py` diz "ainda não há 2 versões" | só uma versão de cada grupo foi medida, a métrica está vazia ou a planilha foi salva com `;` | publique a rodada inteira (3 versões que mudam só uma parte), preencha e salve como CSV separado por vírgula |

## Próximos passos

- **Série "responde comentário":** cada pergunta boa vira um 3×3×3 (veja [`serie/responde-comentario.md`](serie/responde-comentario.md)).
- **Outros formatos:** o método vale para anúncio, capa de vídeo longo e até título de e-mail. Troque os pedaços e mantenha a planilha.
- **Aprofundar o avatar:** curso gratuito **Avatares, Lip Sync e Motion Control**, https://inematds.github.io/curso-avatares-ia/ (Aula 12 — Organize quatro episódios e audite a entrega).
