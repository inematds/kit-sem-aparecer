# Kit Divulgue sem Aparecer (Promote Without Showing Your Face)

[![Kit Divulgue sem Aparecer (Promote Without Showing Your Face)](guia/assets/banner-en.jpg)](https://inematds.github.io/kit-sem-aparecer/guia/en/)

**Are you shy about appearing on video, or do you simply not want to, but still need to promote your work? This kit shows you how to make short videos without showing your face: with your voice, with your hands, with an avatar, or with a digital version of yourself, plus a method to find out which video opening holds attention.** A free INEMA kit: 4 paths to choose from, 6 reel scripts, 20 hooks, the "answer a comment" series, and the 3×3×3 method with a script that builds 27 versions of the same video for you to test.

🎬 Video: https://www.youtube.com/watch?v=tjZMGNqacrs

📖 Guide: https://inematds.github.io/kit-sem-aparecer/guia/en/

🛠️ Build the pipeline from scratch: [PLAYBOOK.md](PLAYBOOK.md)

[🇧🇷 Português](README.md) · 🇺🇸 English · [🇪🇸 Español](README.es.md)

The kit files are in Portuguese; this README is the English translation.

## Who it's for

For anyone who needs to promote their work and freezes when it's time to turn on the camera: small business owners, independent professionals, artisans, freelancers, creators who prefer to stay behind the camera. You don't need to know how to edit video or code. For the script, all you need is a computer with Python 3.

## How much it costs

The guide and the kit are free. With your voice, your hands or your screen, you can do everything without paying. The cost comes in if you use an AI avatar or voice: some tools have a limited free trial, and frequent use requires a subscription. Check the price on the official site.

- **🧠 AI:** Optional: you paste the ready-made prompt into your AI and it writes the 3 openings, the 3 middles and the 3 endings. This uses up your plan's limit.
- **⚙️ Software, no AI:** Combining the texts into 27 scripts, assembling the 27 videos and comparing the results. It runs on your computer with Python 3 and ffmpeg, without using any AI.
- **🔌 External service:** The kit doesn't call any API. Avatar and voice tools are optional, used by you on their sites, and may charge a subscription or credits.

## What's in the kit

This kit helps you promote your work in short videos without showing your face and test, with your own audience, which opening holds attention best.

| File | What it's for |
|---|---|
| [`caminhos/escolha-seu-caminho.md`](caminhos/escolha-seu-caminho.md) | the 4 ways to show up without showing up (voice + images only; hands or screen; photo avatar; digital twin), with what each one requires, cost (free or subscription), pros, cons, and ethical precautions |
| [`roteiros/`](roteiros/) | 6 reel script templates of 30 to 60 s, each with a hook, body, and a CTA with a question, plus a filled-in example |
| [`roteiros/ganchos.md`](roteiros/ganchos.md) | 20 hooks for the first 3 seconds, in 5 types: pain, desire, number, contrast, and question |
| [`serie/responde-comentario.md`](serie/responde-comentario.md) | how to turn your customers' real questions into videos: collect, choose, a 4-part script, and posting frequency |
| [`metodo-3x3x3/`](metodo-3x3x3/) | the 3×3×3 method (3 openings × 3 middles × 3 endings = 27 versions), the tracking spreadsheet, and 3 tools: `combina.py`, `monta.sh`, and `decide.py` |
| [`exemplos/`](exemplos/) | `combina.py` actually run on the kit itself, with the inputs and the full output |
| [`PLAYBOOK.md`](PLAYBOOK.md) | the 3×3×3 pipeline from an empty folder to 27 measured versions, with the folder tree and every command |

## How to use it in 5 steps

1. **Download the kit.** Green "Code" button → "Download ZIP" on GitHub, or `git clone https://github.com/inematds/kit-sem-aparecer`.
2. **Choose your path.** Read `caminhos/escolha-seu-caminho.md` and pick one of the 4 to start with.
3. **Write your first script.** Take one of the 6 templates in `roteiros/`, replace the `[assim]` fields with your own case, and choose a hook from `roteiros/ganchos.md`.
4. **Test which opening holds attention.** Write 3 openings, 3 middles, and 3 endings and run `python3 metodo-3x3x3/combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes`. Publish the versions and log the metrics in the spreadsheet.
5. **Turn questions into videos.** Start the "answer a comment" series with 1 video per week.

## The process, start to finish

🧠 = you do it · ⚙️ = the script does it

| # | Step | Command or where | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/kit-sem-aparecer` | 🧠 |
| 2 | Choose your path (voice, hands, photo avatar, or digital twin) | `caminhos/escolha-seu-caminho.md` | 🧠 |
| 3 | Write 3 openings, 3 middles, and 3 endings | `roteiros/ganchos.md` + `roteiros/` → `aberturas.txt`, `meios.txt`, `finais.txt` | 🧠 |
| 4 | Generate the 27 combinations, the scripts, and the spreadsheet | `python3 metodo-3x3x3/combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes` | ⚙️ |
| 5 | Read 4 scripts out loud and fix the transitions | `minhas-versoes/roteiros.md` | 🧠 |
| 6 | Record or generate the 9 pieces (`A1.mp4` … `F3.mp4`) | phone, screen recorder, or avatar tool | 🧠 |
| 7 | Assemble the 27 versions in a batch | `bash metodo-3x3x3/monta.sh modulos minhas-versoes/planilha.csv versoes` | ⚙️ |
| 8 | Publish in 3 rounds (openings, then middles, then endings), labeling it "AI-generated content" when the platform asks | your social network | 🧠 |
| 9 | Log the metrics 48 h after each post | `minhas-versoes/planilha.csv` | 🧠 |
| 10 | Calculate the average for each piece and pick the winners | `python3 metodo-3x3x3/decide.py minhas-versoes/planilha.csv` | ⚙️ + 🧠 |
| 11 | Collect questions and publish 1 "answer a comment" video per week | `serie/responde-comentario.md` | 🧠 |

The full step-by-step guide, starting from an empty folder, is in [PLAYBOOK.md](PLAYBOOK.md).

## Measured example

`combina.py` was run on December 7, 2026 with 3 openings, 3 middles, and 3 endings about the kit itself: **27 combinations**, from 91 to 108 words each (~36 to ~43 s), all within a 30 to 60 s reel. The full output is in [`exemplos/`](exemplos/). The versions were not published, so the example doesn't tell you which opening won: you'll find that out with your own.

## What the kit doesn't promise

AI avatars and voices take camera shyness out of the way; **they don't build trust on their own**. Trust comes from showing real work, genuinely answering questions, and showing up consistently. Many platforms ask you to label content made or altered with AI: label it. Only use your own face and voice, or those of someone who has given permission. The 3×3×3 method shows which version performed best with your audience, but with few views the difference may be chance: confirm before changing everything. The kit mentions tools (HeyGen, Kling, ElevenLabs) only as examples; plans and prices change, so check each one's page.

## Related courses and kits

To go deeper, for free, at INEMA:

- **Avatars, Lip Sync, and Motion Control** (choosing your path, recording the reference, voice, your first presenter, series): https://inematds.github.io/curso-avatares-ia/
- **Show Up on Google and ChatGPT Kit:** https://inematds.github.io/kit-apareca-nas-ias/guia/
- **How Much to Charge Kit:** https://inematds.github.io/kit-quanto-cobrar/guia/
- **Photographer Prompt Kit:** https://inematds.github.io/kit-prompt-fotografo/guia/
- **30-Day Challenge:** https://inematds.github.io/desafio-30-dias/guia/

Everything is open and free at [inema.club](https://inema.club).

## License

MIT, © 2026 INEMA. Use, adapt, and share freely. See [LICENSE](LICENSE).
