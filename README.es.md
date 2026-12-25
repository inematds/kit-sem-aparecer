# Kit Divulgue sem Aparecer (Promociona sin aparecer)

[![Kit Divulgue sem Aparecer (Promociona sin aparecer)](guia/assets/banner-es.jpg)](https://inematds.github.io/kit-sem-aparecer/guia/es/)

**¿Te da vergüenza salir en video, o simplemente no quieres, y aun así necesitas promocionar tu trabajo? Este kit te muestra cómo hacer videos cortos sin mostrar la cara: con tu voz, con tus manos, con un avatar o con una versión digital tuya, y un método para descubrir qué comienzo de video retiene la atención.** Kit gratuito de INEMA: 4 caminos para elegir, 6 guiones de reel, 20 ganchos, la serie "responde comentario" y el método 3×3×3 con un script que arma 27 versiones del mismo video para que las pruebes.

🎬 Video: https://www.youtube.com/watch?v=tjZMGNqacrs

📖 Guía: https://inematds.github.io/kit-sem-aparecer/guia/es/

🛠️ Construir el flujo desde cero: [PLAYBOOK.md](PLAYBOOK.md)

[🇧🇷 Português](README.md) · [🇺🇸 English](README.en.md) · 🇪🇸 Español

Los archivos del kit están en portugués; este README es la traducción al español.

## Para quién es

Para quien necesita promocionar un trabajo y se bloquea al momento de encender la cámara: dueños de pequeños negocios, profesionales independientes, artesanos, freelancers, creadores que prefieren quedarse detrás de cámaras. No necesitas saber editar video ni programar. Para el script, basta una computadora con Python 3.

## Cuánto cuesta

La guía y el kit son gratuitos. Con tu voz, tus manos o la pantalla, puedes hacer todo sin pagar. El gasto aparece si usas avatar o voz con IA: algunas herramientas tienen prueba gratis limitada, y el uso frecuente pide suscripción. Revisa el precio en el sitio oficial.

- **🧠 IA:** Opcional: pegas el pedido listo en tu IA y ella escribe las 3 aperturas, los 3 medios y los 3 finales. Esto gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Combinar los textos en 27 guiones, armar los 27 videos y comparar los resultados. Corre en tu computadora con Python 3 y ffmpeg, sin gastar IA.
- **🔌 Servicio externo:** El kit no llama a ninguna API. Las herramientas de avatar y voz son opcionales, las usas tú en el sitio de cada una, y pueden cobrar suscripción o créditos.

## Qué incluye el kit

Este kit te ayuda a dar a conocer tu trabajo en videos cortos sin mostrar la cara y a probar, con tu público, qué inicio retiene más la atención.

| Archivo | Para qué sirve |
|---|---|
| [`caminhos/escolha-seu-caminho.md`](caminhos/escolha-seu-caminho.md) | las 4 formas de aparecer sin aparecer (solo voz + imágenes; manos o pantalla; avatar de foto; gemelo digital), con lo que exige cada una, costo (gratis o suscripción), pros, contras y cuidados éticos |
| [`roteiros/`](roteiros/) | 6 modelos de guion de reel de 30 a 60 s, cada uno con gancho, desarrollo y CTA con pregunta, y un ejemplo completado |
| [`roteiros/ganchos.md`](roteiros/ganchos.md) | 20 ganchos para los 3 primeros segundos, en 5 tipos: dolor, deseo, número, contraste y pregunta |
| [`serie/responde-comentario.md`](serie/responde-comentario.md) | cómo convertir las preguntas reales de tus clientes en videos: recopilar, elegir, guion en 4 partes y frecuencia |
| [`metodo-3x3x3/`](metodo-3x3x3/) | el método 3×3×3 (3 aperturas × 3 desarrollos × 3 cierres = 27 versiones), la hoja de medición y 3 herramientas: `combina.py`, `monta.sh` y `decide.py` |
| [`exemplos/`](exemplos/) | el `combina.py` ejecutado de verdad sobre el propio kit, con las entradas y la salida completa |
| [`PLAYBOOK.md`](PLAYBOOK.md) | el flujo del 3×3×3 desde la carpeta vacía hasta las 27 versiones medidas, con el árbol de carpetas y cada comando |

## Cómo usarlo en 5 pasos

1. **Descarga el kit.** Botón verde "Code" → "Download ZIP" en GitHub, o `git clone https://github.com/inematds/kit-sem-aparecer`.
2. **Elige tu camino.** Lee `caminhos/escolha-seu-caminho.md` y quédate con uno de los 4 para empezar.
3. **Escribe el primer guion.** Toma uno de los 6 modelos de `roteiros/`, cambia los campos `[assim]` por tu caso y elige un gancho en `roteiros/ganchos.md`.
4. **Prueba qué apertura retiene la atención.** Escribe 3 aperturas, 3 desarrollos y 3 cierres y ejecuta `python3 metodo-3x3x3/combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes`. Publica las versiones y anota las métricas en la hoja.
5. **Convierte preguntas en videos.** Empieza la serie "responde comentario" con 1 video por semana.

## El proceso, de principio a fin

🧠 = lo haces tú · ⚙️ = lo hace el script

| # | Paso | Comando o dónde | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/kit-sem-aparecer` | 🧠 |
| 2 | Elegir el camino (voz, manos, avatar de foto o gemelo digital) | `caminhos/escolha-seu-caminho.md` | 🧠 |
| 3 | Escribir 3 aperturas, 3 desarrollos y 3 cierres | `roteiros/ganchos.md` + `roteiros/` → `aberturas.txt`, `meios.txt`, `finais.txt` | 🧠 |
| 4 | Generar las 27 combinaciones, los guiones y la hoja | `python3 metodo-3x3x3/combina.py aberturas.txt meios.txt finais.txt --saida minhas-versoes` | ⚙️ |
| 5 | Leer 4 guiones en voz alta y corregir las uniones | `minhas-versoes/roteiros.md` | 🧠 |
| 6 | Grabar o generar los 9 fragmentos (`A1.mp4` … `F3.mp4`) | celular, grabador de pantalla o herramienta de avatar | 🧠 |
| 7 | Armar las 27 versiones en lote | `bash metodo-3x3x3/monta.sh modulos minhas-versoes/planilha.csv versoes` | ⚙️ |
| 8 | Publicar en 3 rondas (aperturas, luego desarrollos, luego cierres), marcando "contenido de IA" cuando la red lo pida | tu red social | 🧠 |
| 9 | Anotar las métricas 48 h después de cada publicación | `minhas-versoes/planilha.csv` | 🧠 |
| 10 | Calcular el promedio de cada fragmento y elegir los ganadores | `python3 metodo-3x3x3/decide.py minhas-versoes/planilha.csv` | ⚙️ + 🧠 |
| 11 | Recopilar preguntas y publicar 1 "responde comentario" por semana | `serie/responde-comentario.md` | 🧠 |

El paso a paso completo, desde la carpeta vacía, está en el [PLAYBOOK.md](PLAYBOOK.md).

## Ejemplo medido

El `combina.py` se ejecutó el 07/12/2026 con 3 aperturas, 3 desarrollos y 3 cierres sobre el propio kit: **27 combinaciones**, de 91 a 108 palabras cada una (de ~36 a ~43 s), todas dentro de un reel de 30 a 60 s. La salida completa está en [`exemplos/`](exemplos/). Las versiones no se publicaron, así que el ejemplo no dice qué apertura ganó: eso lo descubres con las tuyas.

## Lo que el kit no promete

El avatar y la voz con IA quitan del camino la vergüenza de la cámara; **no construyen confianza por sí solos**. La confianza viene de mostrar trabajo real, responder preguntas de verdad y aparecer con constancia. Varias plataformas piden que marques el contenido hecho o alterado con IA: márcalo. Usa solo tu rostro y tu voz, o los de alguien que lo haya autorizado. El 3×3×3 muestra qué versión funcionó mejor con tu público, pero con pocas visualizaciones la diferencia puede ser casualidad: confírmalo antes de cambiarlo todo. El kit menciona herramientas (HeyGen, Kling, ElevenLabs) solo como ejemplos; los planes y precios cambian, así que revisa la página de cada una.

## Cursos y kits relacionados

Para profundizar, gratis, en INEMA:

- **Avatares, Lip Sync y Motion Control** (elegir el camino, grabar la referencia, voz, primer presentador, serie): https://inematds.github.io/curso-avatares-ia/
- **Kit Aparece en Google y en ChatGPT:** https://inematds.github.io/kit-apareca-nas-ias/guia/
- **Kit Cuánto Cobrar:** https://inematds.github.io/kit-quanto-cobrar/guia/
- **Kit Prompt Fotógrafo:** https://inematds.github.io/kit-prompt-fotografo/guia/
- **Desafío 30 Días:** https://inematds.github.io/desafio-30-dias/guia/

Todo abierto y gratuito en [inema.club](https://inema.club).

## Licencia

MIT, © 2026 INEMA. Úsalo, adáptalo y compártelo libremente. Consulta [LICENSE](LICENSE).
