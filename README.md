# Kit Divulgue sem Aparecer

[![Kit Divulgue sem Aparecer](guia/assets/banner.jpg)](https://inematds.github.io/kit-sem-aparecer/guia/)

**Você tem vergonha de aparecer em vídeo, ou simplesmente não quer, e mesmo assim precisa divulgar o seu trabalho? Este kit mostra como fazer vídeos curtos sem mostrar o rosto: com a sua voz, com as suas mãos, com um avatar ou com uma versão digital sua, e um método para descobrir qual começo de vídeo segura a atenção.** Kit grátis do INEMA: 4 caminhos para escolher, 6 roteiros de reel, 20 ganchos, a série "responde comentário" e o método 3×3×3 com um script que monta 27 versões do mesmo vídeo para você testar.

🎬 Vídeo: https://www.youtube.com/watch?v=tjZMGNqacrs

📖 Guia: https://inematds.github.io/kit-sem-aparecer/guia/

🛠️ Construir a esteira do zero: [PLAYBOOK.md](PLAYBOOK.md)

🇧🇷 Português · [🇺🇸 English](README.en.md) · [🇪🇸 Español](README.es.md)

Os arquivos do kit estão em português; o README também está em inglês e espanhol.

## Para quem é

Para quem precisa divulgar um trabalho e trava na hora de ligar a câmera: dono de pequeno negócio, profissional liberal, artesão, freelancer, criador que prefere ficar atrás das câmeras. Não precisa saber editar vídeo nem programar. Para o script, basta um computador com Python 3.

## O que tem no kit

| Arquivo | Para que serve |
|---|---|
| [`caminhos/escolha-seu-caminho.md`](caminhos/escolha-seu-caminho.md) | os 4 jeitos de aparecer sem aparecer (só voz + imagens; mãos ou tela; avatar de foto; gêmeo digital), com o que cada um exige, custo (grátis ou assinatura), prós, contras e cuidados éticos |
| [`roteiros/`](roteiros/) | 6 modelos de roteiro de reel de 30 a 60 s, cada um com gancho, desenvolvimento e CTA com pergunta, e um exemplo preenchido |
| [`roteiros/ganchos.md`](roteiros/ganchos.md) | 20 ganchos para os 3 primeiros segundos, em 5 tipos: dor, desejo, número, contraste e pergunta |
| [`serie/responde-comentario.md`](serie/responde-comentario.md) | como transformar as perguntas reais dos seus clientes em vídeos: coletar, escolher, roteiro em 4 partes e frequência |
| [`metodo-3x3x3/`](metodo-3x3x3/) | o método 3×3×3 (3 aberturas × 3 meios × 3 finais = 27 versões), a planilha de medição e 3 ferramentas: `combina.py`, `monta.sh` e `decide.py` |
| [`exemplos/`](exemplos/) | o `combina.py` rodado de verdade sobre o próprio kit, com as entradas e a saída completa |
| [`PLAYBOOK.md`](PLAYBOOK.md) | a esteira do 3×3×3 da pasta vazia às 27 versões medidas, com a árvore de pastas e cada comando |

## Como usar em 5 passos

1. **Baixe o kit.** Botão verde "Code" → "Download ZIP" no GitHub, ou `git clone https://github.com/inematds/kit-sem-aparecer`.
2. **Escolha o seu caminho.** Leia `caminhos/escolha-seu-caminho.md` e fique com um dos 4 para começar.
3. **Escreva o primeiro roteiro.** Pegue um dos 6 modelos de `roteiros/`, troque os campos `[assim]` pelo seu caso e escolha um gancho em `roteiros/ganchos.md`.
4. **Teste qual abertura segura a atenção.** Escreva 3 aberturas, 3 meios e 3 finais e rode `python3 metodo-3x3x3/combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes`. Publique as versões e anote as métricas na planilha.
5. **Transforme perguntas em vídeos.** Comece a série "responde comentário" com 1 vídeo por semana.

## O processo, do início ao fim

🧠 = você faz · ⚙️ = o script faz

| # | Passo | Comando ou onde | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/kit-sem-aparecer` | 🧠 |
| 2 | Escolher o caminho (voz, mãos, avatar de foto ou gêmeo digital) | `caminhos/escolha-seu-caminho.md` | 🧠 |
| 3 | Escrever 3 aberturas, 3 meios e 3 finais | `roteiros/ganchos.md` + `roteiros/` → `aberturas.txt`, `meios.txt`, `finais.txt` | 🧠 |
| 4 | Gerar as 27 combinações, os roteiros e a planilha | `python3 metodo-3x3x3/combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes` | ⚙️ |
| 5 | Ler 4 roteiros em voz alta e corrigir as emendas | `minhas-versoes/roteiros.md` | 🧠 |
| 6 | Gravar ou gerar os 9 pedaços (`A1.mp4` … `F3.mp4`) | celular, gravador de tela ou ferramenta de avatar | 🧠 |
| 7 | Montar as 27 versões em lote | `bash metodo-3x3x3/monta.sh modulos minhas-versoes/planilha.csv versoes` | ⚙️ |
| 8 | Publicar em 3 rodadas (aberturas, depois meios, depois finais), marcando "conteúdo de IA" quando a rede pedir | a sua rede | 🧠 |
| 9 | Anotar as métricas 48 h depois de cada publicação | `minhas-versoes/planilha.csv` | 🧠 |
| 10 | Calcular a média de cada pedaço e escolher os vencedores | `python3 metodo-3x3x3/decide.py minhas-versoes/planilha.csv` | ⚙️ + 🧠 |
| 11 | Coletar perguntas e publicar 1 "responde comentário" por semana | `serie/responde-comentario.md` | 🧠 |

O passo a passo completo, da pasta vazia, está no [PLAYBOOK.md](PLAYBOOK.md).

## Exemplo medido

O `combina.py` foi rodado em 07/12/2026 com 3 aberturas, 3 meios e 3 finais sobre o próprio kit: **27 combinações**, de 91 a 108 palavras cada (de ~36 a ~43 s), todas dentro de um reel de 30 a 60 s. A saída inteira está em [`exemplos/`](exemplos/). As versões não foram publicadas, então o exemplo não diz qual abertura venceu: isso você descobre com as suas.

## O que o kit não promete

Avatar e voz com IA tiram a vergonha da câmera do caminho; **eles não constroem confiança sozinhos**. Confiança vem de mostrar trabalho real, responder pergunta de verdade e aparecer com constância. Várias plataformas pedem que você marque o conteúdo feito ou alterado com IA: marque. Use só rosto e voz seus ou de quem autorizou. O 3×3×3 mostra qual versão foi melhor com o seu público, mas com poucas visualizações a diferença pode ser acaso: confirme antes de mudar tudo. O kit cita ferramentas (HeyGen, Kling, ElevenLabs) só como exemplos; os planos e preços mudam, então confira na página de cada uma.

## Cursos e kits relacionados

Para aprofundar, de graça, no INEMA:

- **Avatares, Lip Sync e Motion Control** (escolher o caminho, gravar a referência, voz, primeiro apresentador, série): https://inematds.github.io/curso-avatares-ia/
- **Kit Apareça no Google e no ChatGPT:** https://inematds.github.io/kit-apareca-nas-ias/guia/
- **Kit Quanto Cobrar:** https://inematds.github.io/kit-quanto-cobrar/guia/
- **Kit Prompt Fotógrafo:** https://inematds.github.io/kit-prompt-fotografo/guia/
- **Desafio 30 Dias:** https://inematds.github.io/desafio-30-dias/guia/

Tudo aberto e gratuito em [inema.club](https://inema.club).

## Licença

MIT, © 2026 INEMA. Use, adapte e compartilhe à vontade. Veja [LICENSE](LICENSE).
