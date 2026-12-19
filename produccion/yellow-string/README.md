# YELLOW STRING: material de producción

Todo el material propio de la pieza que presentamos al concurso «Runtime Sakuga» de Higgsfield (diciembre de 2026): guiones, prompts, música, orden de planos, costes y lecciones. Es nuestro y se publica para que sirva de ejemplo. No incluye clips, fotogramas ni la marca de agua de Higgsfield.

Estructura de los prompts inspirada en un prompt publicado por Tudor Morari (@tudormorari) en Higgsfield: https://higgsfield.ai/@tudormorari/blogs/the-paper-nightmare. Los prompts de esta carpeta son nuestros; solo reutilizan el orden de secciones (SCENE CONTEXT, CHARACTERS, LOCATION MAP…).

## Qué hay aquí

- `prompts/final/`: los 6 prompts que acabaron en el corte final (hoja de personaje + 5 clips de 10–15 s).
- `prompts/exploracion/`: prompts de planos sueltos y versiones descartadas.
- `guion_v3_salto_de_altura.md`: guion completo en formato por secciones (versión salto de altura, previa al corte final).
- `guion_v2_zorro_de_papel.md` y `plan_v1_cometa.md`: las dos primeras versiones (un zorro de papel y una carrera de cometas).
- `descripcion_del_proyecto.txt`: la descripción que se entregó con la pieza.
- `tools/assemble2.py`: montaje con ffmpeg a partir de una lista de cortes (EDL) en JSON.

## La historia final

Nao corre toda la vida hacia una cinta amarilla. A los 8 años otra niña le sostiene el otro extremo; a los 15 sus compañeras se van una a una; a los 18 corre sola al anochecer. A los 23 gana la final nacional de 100 m y rompe la cinta contra el sol. Después el podio está vacío, el estadio se apaga y, en un amanecer gris, ata la cinta en el camino de siempre y espera. No viene nadie. El amarillo es el único color saturado que importa: la cinta, la pulsera, la meta.

Evolución: cometa y zorro de papel (v1, v2) → salto de altura (v3) → velocista (final).

## Orden de planos del corte final (74 s)

| # | Clip | Entrada → salida | Qué cuenta |
|---|---|---|---|
| 1 | `K_PROLOGUE` | 0,0 → 15,0 s | 8, 15 y 18 años: cada vez menos gente al lado |
| 2 | `RACE_A` | 0,5 → 14,5 s | estadio, tacos, disparo y salida |
| 3 | `RACE_B` | 0,0 → 15,0 s | se escapa, rompe la cinta, se queda sola |
| 4 | `K_AFTERMATH` | 0,0 → 2,5 s | podio vacío |
| 5 | `K_AFTERMATH` | 3,0 → 5,0 s | (tramo intermedio; se saltan 0,5 s) |
| 6 | `K_AFTERMATH` | 7,5 → 15,0 s | noche, se quita la cinta |
| 7 | `K_DAWN` | 0,5 → 14,5 s | amanecer gris, nadie al otro lado |
| T | título | 4 s | «YELLOW STRING» sobre negro, línea amarilla floja |

Lista de cortes (rutas relativas a esta carpeta):

```json
{"music": "audio/score.m4a", "music_gain": 0.75, "music_offset": 2.5,
 "clips": [
  {"src": "clips/K_PROLOGUE.mp4", "in": 0.0, "out": 15.0, "gain": 0.45, "cas": 0.6},
  {"src": "clips/RACE_A.mp4", "in": 0.5, "out": 14.5, "gain": 0.7},
  {"src": "clips/RACE_B.mp4", "in": 0.0, "out": 15.0, "gain": 0.75},
  {"src": "clips/K_AFTERMATH.mp4", "in": 0.0, "out": 2.5, "gain": 0.4, "cas": 0.6},
  {"src": "clips/K_AFTERMATH.mp4", "in": 3.0, "out": 5.0, "gain": 0.4, "cas": 0.6},
  {"src": "clips/K_AFTERMATH.mp4", "in": 7.5, "out": 15.0, "gain": 0.4, "cas": 0.6},
  {"src": "clips/K_DAWN.mp4", "in": 0.5, "out": 14.5, "gain": 0.45, "cas": 0.6}
 ],
 "title": {"text": "YELLOW STRING", "dur": 4.0}}
```

Montaje: `python3 tools/assemble2.py edl.json final.mp4`. Recorta, escala a 1920×1080 con nitidez (CAS), corta en seco, añade el título, pone la marca de agua del concurso encima (`wm/wm_16_9.png`, no incluida) y mezcla el sonido nativo de los clips con la música normalizando a −14 LUFS.

## Música (prompts de IA)

Toda la música es generada con IA y original: piano, cuerdas y una banda de rock que solo aparece en la carrera. Cues escritos con el guion v3 y usados como base del score (cópialos tal cual en tu generador de música):

1. **The Other End** (0:00–0:05): «Original cinematic anime score, soft solo felt piano introducing a simple, nostalgic and hopeful five-note theme, warm and close, a light string pad underneath, 76 BPM, gentle and intimate, low dynamics, wordless, no lyrics.»
2. **Falling Away** (0:05–0:15): «Original anime score, the same five-note piano theme played slower and thinner, losing one note of its harmony every few seconds as if voices are leaving, a lone cello entering low and sad, rain-soft, 66 BPM, fading to a single sustained cello note, very low dynamics, wordless.»
3. **Golden Hour** (0:15–0:25): «Original anime score, the piano theme returning with full voicing and swelling strings rising in long phrases, a soft cymbal roll building, epic, beautiful and nervous, crescendo to a peak at 7 seconds, then strings fall away to a single sustained high violin note that thins into silence, wordless.»
4. **The Jump** (0:25–0:40): «Original anime sports climax, a sudden band entry on a hard drum hit, driving rock drums at 150 BPM, pulsing electric bass, bright chiming guitar arpeggios and staccato strings, relentless and rising for 5 seconds; then a sudden drop into half-time slow motion, one sustained piano chord with a massive string swell and wordless airy choir for 5 seconds; a half-second total silence; then the full band and orchestra land on a huge triumphant chord that rings and decays for 5 seconds, no lyrics.»
5. **Nothing Left** (0:40–1:06): «Original tragic minimal anime cue. Begins as the triumphant chord's long tail bleeding out under a fading crowd, then 5 seconds of total silence; then sparse solo piano, one or two notes at a time with long silences between, the five-note theme from the opening played incomplete, its last note never arriving; a distant solo violin far away in a large reverberant space, holding a thin high note that slowly falls; no drums, no band, no choir, no swell; 50 BPM, very low dynamics, cold and spacious; ends on a single unresolved piano note left ringing and decaying into silence, wordless, no lyrics.»

Versión de una sola pista (70 s, de la v1): «Cinematic anime orchestral score, 70 seconds. 0-29s: energetic taiko drums, driving strings and shakuhachi flute, 140 BPM, building to a triumphant brass hit at 0:19 and a big victory swell at 0:24. 0:29: sudden cut to silence then a lone soft piano with wind ambience, 70 BPM, sparse and empty. 0:39: a single plucked koto note repeats like a heartbeat. 0:44: strings slowly return, rising. 0:49: full build, drums return at 140 BPM, soaring strings and choir pad. 0:55: climax swell. 1:01: resolve to a warm sustained major chord, fade out by 1:10. No vocals with lyrics.»

Los efectos de sonido son los nativos de los modelos de vídeo (multitud, zapatillas, respiración, viento).

## Costes en créditos (precios vistos en Higgsfield el 19/12/2026)

Precio por cada 5 s de vídeo. Cambian a menudo: compruébalos antes de generar.

| Modelo | 720p | 1080p |
|---|---|---|
| Seedance 2.5 | 35 | 80 |
| Seedance 2.0 | ~22 | ~60 (4K ~110) |
| Seedance 2.0 Fast | ~12 | — |
| Happy Wan | 10 | 20 |
| Happy Wan Prime | 15 | 32,5 |
| Higgsfield Genjutsu | 35 | 60 |
| Higgsfield Genjutsu Lite | 10 | 20 |
| Kling 4.0 | 12,5 | 18,75 |
| Kling 4.0 Flash | 7,5 | — |
| Kling 3.0 | ~6 | ~7 (4K ~30) |
| Kling Omni 3 (referencia de imagen) | ~5 | ~7 |

Lo que costó de verdad: unos 900 créditos se fueron en Seedance (240 créditos por cada clip de 15 s a 1080p) antes de pasar a Kling. El corte final está hecho con Kling 4.0 y Kling 4.5 Preview para el vídeo y Nano Banana 3 para la hoja de personaje.

## Lecciones

- **La prueba gratuita no genera dentro de un Contest Project.** Con la cuenta de prueba, todos los modelos de vídeo gratuitos aparecían bloqueados dentro del proyecto del concurso. Hizo falta un plan de pago. Antes de eso, el plan B fue animar ~20 dibujos fijos en composición (guion v2).
- **Calcula el coste antes de cada generación cara.** A 1080p, 15 s de Seedance son 240 créditos: un plan de 1.000 créditos se acaba en cuatro intentos.
- **El MCP de Higgsfield no puede apuntar a un proyecto**, así que lo que genera no cuenta para el concurso. Todo se generó desde la web, dentro del proyecto.
- **Clips de 10–15 s con varios planos dentro** (prompts por secciones con tramos de tiempo) rinden más que 13 clips de 5 s: menos cortes que casar, personaje más estable.
- **Una hoja de personaje primero** (tres edades en una imagen) y como referencia en cada clip. Sin ella la cara cambia de plano a plano.
- **Revisa el vídeo entero antes del corte.** Un clip con tramos flojos se aprovecha igual: `K_AFTERMATH` entra en tres trozos y se saltan los segundos que no funcionan.
- **Reglas del concurso que condicionan el montaje:** 45–90 s, algo amarillo visible en pantalla, la marca de agua oficial sin tocar, nada encima de la película salvo lo exigido (ni nombres ni enlaces; créditos solo al final), y el pie de foto con el formato «[Título] [Modelo] Made in @higgsfield» (en Instagram, @higgsfield.ai). Un proyecto, un vídeo.
- **Publicar reels grandes en Instagram por API tarda**: el sondeo de estado necesita más de 10 minutos.
