# Del guion al acabado
El flujo que usaríamos hoy para una pieza de 60 a 90 s. Sale de lo que hicimos en YELLOW STRING (`produccion/yellow-string/README.md`) y de lo que nos costó no hacer. Donde pone «Aprendido» es algo que nos pasó; el resto es el método corregido.

La regla que manda: **nada caro se genera hasta que lo barato funciona.** Cada paso acaba en una puerta. Si no se cumple, no se pasa al siguiente.

## Pasos

### 1. Una frase y un final
Escribe la premisa en una frase y decide la última imagen. Elige un motivo visual que cambie de significado, como la cinta amarilla.
**Aprendido:** pasamos por tres historias (cometas, salto de altura, velocista). Cambiar de idea en papel es gratis; con clips hechos, no.
**Puerta:** alguien ajeno entiende la frase y te dice qué siente al final.

### 2. Guion por tramos
Reparte la duración en tramos de 10 a 15 s. Para cada uno apunta qué cambia, qué se oye y dónde hay silencio.
**Puerta:** cada tramo cambia algo. Si se puede quitar sin que se note, fuera.

### 3. Hoja de personaje
Una sola imagen con cara, cuerpo entero, ropa y edades. Copia después la misma descripción, palabra por palabra, en todos los prompts.
**Aprendido:** sin hoja, la cara cambia de plano a plano.
**Puerta:** cubres la ropa con la mano y sigues reconociendo al personaje.

### 4. Animática
Coloca dibujos o imágenes fijas sobre una música provisional, con la duración real. Un monigote vale.
**Puerta:** la historia se entiende sin explicar nada. Aquí se corrigen el ritmo y el orden, no en el paso 7.

### 5. Presupuesto
Cuenta segundos por precio por intentos. Nosotros calculamos con tres intentos por clip y guardamos aparte un 20 % para arreglos; es una regla nuestra, no un dato medido.
**Aprendido:** unos 900 créditos se fueron en Seedance, a 240 por clip de 15 s en 1080p, antes de cambiar a Kling.
**Puerta:** el total con tres intentos cabe en el saldo, y quien paga ha dicho que sí a esa cifra.

### 6. Prueba barata
Genera el clip más difícil, no el más bonito, en el modelo o la resolución más baratos. Lo que se prueba es la acción y la cara, no el detalle.
**Aprendido:** comprueba también que el plan y las reglas te dejan generar ahí. En el proyecto del concurso, la prueba gratuita tenía bloqueados los modelos de vídeo.
**Puerta:** la acción se lee en 720p. Si falla dos veces, cambia el prompt o parte el plano; no subas de modelo a ciegas.

### 7. Generación final
Clips de 10 a 15 s con varios planos dentro, escritos con la plantilla (`plantillas/README.md`) y con la hoja de personaje como referencia. Uno a uno: mira cada resultado antes de lanzar el siguiente.
**Aprendido:** los clips largos con planos dentro nos rindieron más que trece clips de 5 s: menos cortes que casar y un personaje más estable.
**Puerta:** tras cada clip, apunta lo gastado y lo que queda. Si pasas de la mitad del saldo sin la mitad de la pieza, para y replantea.

### 8. Revisión entera
Mira cada clip completo, sin saltar, primero con sonido y luego sin él. Apunta los segundos buenos.
**Aprendido:** `K_AFTERMATH` entró en tres trozos y se saltaron los segundos flojos. Recortar cuesta cero créditos.
**Puerta:** lista de cortes con entrada y salida de cada trozo.

### 9. Montaje y sonido
Corta en seco, mezcla el sonido de los clips con la música y respeta los silencios del guion. En nuestro caso, un script con FFmpeg y volumen final de −14 LUFS.
**Puerta:** funciona con los ojos cerrados y también sin sonido.

### 10. Acabado y entrega
Color parejo entre clips, título, subtítulos si hay diálogo y créditos. Repasa la licencia de cada voz, música y efecto (`HERRAMIENTAS.md`), y activa la etiqueta de contenido hecho con IA donde la plataforma la tenga.
**Aprendido:** en un concurso, las reglas mandan en el montaje: duración, marca de agua y qué puede ir encima de la imagen.
**Puerta:** visionado completo del archivo final, no del proyecto, en un móvil y con auriculares.

## Cuánto cuesta una pieza de 75 s
Créditos de Higgsfield para cinco clips de 15 s, con los precios por cada 5 s vistos en https://higgsfield.ai/pricing el 23/12/2026. Hay ofertas temporales que no contamos. Comprueba la duración máxima de cada modelo.

| Modelo | Un clip de 15 s | Cinco clips | Con tres intentos |
|---|---|---|---|
| Wan 3.0, 480p | 11,25 | 56,25 | 168,75 |
| Kling 4.0 Flash, 720p | 22,5 | 112,5 | 337,5 |
| Happy Wan, 720p | 30 | 150 | 450 |
| Kling 4.0, 720p | 37,5 | 187,5 | 562,5 |
| Kling 4.0, 1080p | 56,25 | 281,25 | 843,75 |
| Seedance 2.5, 1080p | 240 | 1.200 | 3.600 |

## Variantes por formato
- **Corto de anime (60–90 s):** los diez pasos. Un personaje, un motivo visual y un final que cambie el significado del principio.
- **Tráiler (30–45 s):** promesa, problema y pregunta sin responder. Primero la música, porque los cortes caen en ella; guarda el mejor plano para antes del título.
- **Anuncio de producto (15–30 s):** un gesto que muestre para qué sirve, un detalle y el producto quieto. Usa fotos reales como referencia y pon el logotipo y el texto en el montaje, nunca en el prompt.
- **Videoclip (lo que dure la canción):** marca antes los golpes y repite dos o tres decorados con cambios. Comprueba que tienes derechos sobre el tema.
- **Vertical para redes (15–30 s):** la acción empieza en el primer fotograma, con el sujeto centrado y espacio libre abajo para los botones. Escribe el prompt ya en 9:16; recortar un 16:9 tira casi todo el encuadre.

## Si algo falla
Prueba en este orden, de más barato a más caro: recortar, tapar con otro plano, retocar un fotograma, repetir en baja resolución y, al final, repetir en alta.
- **La cara cambia:** vuelve a la hoja de personaje, copia la descripción exacta y acerca menos la cámara.
- **La acción es confusa:** demasiadas cosas por tramo. Un verbo por plano y un destino claro.
- **Los pies patinan:** describe el apoyo y el peso («planta el pie, el talón baja») o encuadra de rodilla para arriba.
- **La cámara se pierde:** un solo movimiento por plano, con principio y final.
- **El color salta entre clips:** repite la misma línea de luz en todos y termina de igualar en el montaje.
- **Aparecen letras inventadas:** pide superficies lisas y añade los textos en el montaje.
