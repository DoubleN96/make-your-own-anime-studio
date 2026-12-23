# Biblioteca de prompts
Fragmentos propios para encajar en la plantilla de `plantillas/README.md`. Van en inglés porque es como escribimos los prompts de vídeo. Cambia lo que está entre corchetes.

**Estado** dice la verdad sobre cada uno: «Usado» significa que sale de un prompt del corte final de YELLOW STRING; «Sin probar», que está escrito con el mismo método pero no lo hemos generado todavía.

Tres reglas: un movimiento de cámara por plano, un verbo por tramo y ningún nombre de estudio, director u obra. Describe lo que se ve.

## Planos

### Apertura con escala
- **Sección:** FIRST FRAME
- **Cuándo:** para presentar el lugar y decir quién es pequeño en él.
- **Estado:** Usado (`RACE_A`)
```
helicopter-high wide of the full stadium bowl, the crowd a sea of colour and camera flashes, the tiny runners at the blocks on the left third, the yellow tape glowing at the right end of the straight, enormous gold sky.
```

### Vacío alrededor
- **Sección:** FIRST FRAME
- **Cuándo:** después de un clímax, para que el espacio cuente la soledad.
- **Estado:** Usado (`K_AFTERMATH`)
```
low wide angle at dusk, Nao alone on the top step on the left third, the empty second and third steps on the right, the stands already emptying, golden hour dying into violet.
```

### Detalle que decide
- **Sección:** SHOTS
- **Cuándo:** un objeto pequeño cambia la escena.
- **Estado:** Sin probar
```
0:04-0:07 tight insert of [a hand closing around a brass key], fingertips whitening, everything behind melted into soft shapes; the movement stops completely for the last half second.
```

## Movimiento de cámara

### Seguimiento lateral a la carrera
- **Sección:** SHOTS
- **Cuándo:** mostrar ventaja y esfuerzo entre dos personajes.
- **Estado:** Usado (`RACE_B`)
```
side tracking at full speed, the rivals' faces straining as Nao edges ahead, speed lines, after-images.
```

### Grúa de despedida
- **Sección:** SHOTS
- **Cuándo:** cerrar la pieza dejando al personaje pequeño.
- **Estado:** Usado (`K_DAWN`)
```
crane up and pull back: an immense pearl-grey sky over the silent bay, Nao tiny beside the post and the slack yellow ribbon, the only colour in the world.
```

### Acercamiento que se detiene
- **Sección:** CAMERA AND FRAMING
- **Cuándo:** el personaje entiende algo.
- **Estado:** Sin probar
```
one slow push-in from waist-up to face over four seconds, eye level, no pan and no tilt; the camera settles and holds still while [her expression changes from polite to certain].
```

### Descubrir en la segunda mitad
- **Sección:** SHOTS
- **Cuándo:** esconder algo y enseñarlo tarde. Deja un segundo quieto al final.
- **Estado:** Sin probar
```
0:00-0:03 the frame is filled by [the dark hull of a fishing boat], the camera sliding right along its peeling paint.
0:03-0:06 the hull ends and [a flooded train station, every lamp still lit] opens up behind it.
0:06-0:07 the camera rests; only the water moves.
```

## Luz

### Hora dorada con cara legible
- **Sección:** LIGHTING
- **Cuándo:** contraluz épico sin perder los ojos.
- **Estado:** Usado (`RACE_A`)
```
warm golden-hour key from the low sun, faces clearly lit with gold rim light, god rays through the stadium lights, anamorphic lens flare; never dark.
```

### Amanecer sin sol
- **Sección:** LIGHTING
- **Cuándo:** calma, duelo o final abierto.
- **Estado:** Usado (`K_DAWN`)
```
soft sunless pearl-grey dawn, her face readable, faint silver rim.
```

### Una sola lámpara
- **Sección:** LIGHTING
- **Cuándo:** interior íntimo o confesión.
- **Estado:** Sin probar
```
a single paper lamp at table height is the only source: warm light on the lower half of both faces, shadows climbing the wall behind them, a cool blue window far in the background; this light stays the same in every shot.
```

## Continuidad de personaje

### Hoja de personaje en tres edades
- **Sección:** prompt de imagen, antes de cualquier vídeo
- **Cuándo:** siempre lo primero. Con una sola edad, pide frente, perfil y espalda.
- **Estado:** Usado (`REF_nao`), aquí con huecos para tu personaje
```
Anime character model sheet, single image, plain warm off-white background, clean thin linework, two-tone cel shading with soft gradients. [NAME], original character, shown at three ages side by side, all clearly the same person: LEFT age [8] ([outfit]), CENTER age [15] ([outfit]), RIGHT age [23] ([outfit]). Each full body front view plus a small face close-up: [build], [eye colour and shape], [hair colour, cut and how it falls], [one small permanent mark and which side it is on], [resting expression]. [Accent colour] only on [one object]. No text, no letters, no labels, no logos.
```

### Ancla de identidad
- **Sección:** CHARACTERS
- **Cuándo:** se pega igual en todos los clips, con la hoja como referencia.
- **Estado:** Usado (`RACE_B`)
```
NAO, 23, slim Japanese sprinter, large dark-brown eyes, straight black hair in a low short ponytail with loose strands, small mole under her left eye, plain white crop top, navy briefs, blank white bib, white spikes, a lemon-yellow ribbon on her left wrist; same face as the reference sheet.
```

### Daño que se conserva
- **Sección:** POSITIVE CONSTRAINTS
- **Cuándo:** heridas, barro o ropa rota que deben seguir en el clip siguiente.
- **Estado:** Sin probar
```
state carried over from the previous clip: [left sleeve torn at the elbow, dried mud on the right cheek, hair wet]; these marks stay on the same side in every shot and never heal or move; [NAME] always faces screen right.
```

### Vueltas y gestos
- **Sección:** prompt de imagen, después de aprobar la cara
- **Cuándo:** el personaje saldrá de espaldas o tendrá primeros planos.
- **Estado:** Sin probar
```
Two-row reference sheet of the character in the attached image, identical face, hair and clothes in every drawing. Top row, full body at the same height: facing us, turned halfway, profile, from behind. Bottom row, head only: [holding back a laugh], [listening without believing it], [out of breath], [about to cry and refusing to]. Flat grey backdrop, even light, no writing anywhere.
```

### Relevo desde el último fotograma
- **Sección:** SHOTS, con la imagen guardada como fotograma inicial
- **Cuándo:** el clip continúa justo donde acabó el anterior.
- **Estado:** Sin probar
```
Continue from the supplied image without redesigning anything in it. [NAME] is already mid-stride towards screen right at an even jog; she keeps that pace for two steps, slows, and rests [her left hand] on [the gate]. The camera keeps drifting right at the speed it already had and stops when she stops.
```

### Dos personajes sin confundirse
- **Sección:** CHARACTERS
- **Cuándo:** hay dos personas en el mismo plano.
- **Estado:** Sin probar
```
SCREEN LEFT for the whole clip: [IRIA], tall, cropped white hair, long red raincoat. SCREEN RIGHT for the whole clip: [BRUNO], short and broad, black curls, mustard jumper. A table stands between them; neither crosses it or walks behind the other.
```

## Acción

### Rotura a cámara lenta
- **Sección:** SHOTS
- **Cuándo:** el golpe principal de la pieza. Solo uno.
- **Estado:** Usado (`RACE_B`)
```
SLOW MOTION: her chest breaks the lemon-yellow tape, the tape snaps and flutters into the blazing sun, a white flash.
```

### Golpe en tres tiempos
- **Sección:** SHOTS
- **Cuándo:** una pelea o un salto que tiene que leerse a la primera.
- **Estado:** Sin probar
```
0:00-0:02 anticipation: [the swordswoman] sinks onto her back foot, blade low, dust lifting around her heel.
0:02-0:03 strike: one rising diagonal cut from lower left to upper right, a single smear frame, no other movement in frame.
0:03-0:05 consequence: both fighters stand still, back to back; a beat later [the rival's lantern] splits in two and drops.
```

### De una pose a otra
- **Sección:** SHOTS, con fotograma inicial y final
- **Cuándo:** un gesto exacto entre dos dibujos ya aprobados.
- **Estado:** Sin probar
```
From the first image to the last in one unbroken gesture: [she lifts the mask from her face with her right hand and lowers it to her chest]. Her elbow leads, the ribbon trails and settles last. Feet planted, background untouched, fixed camera.
```

## Diálogo

### Una frase y una reacción
- **Sección:** SHOTS y AUDIO
- **Cuándo:** el modelo genera voz. Frases de menos de diez palabras y un solo hablante por plano.
- **Estado:** Sin probar
```
0:00-0:04 medium close-up of [MARA], still, she speaks quietly in [Spanish]: "[No he venido a despedirme.]" Her mouth moves only during the line.
0:04-0:07 cut to [TEO], silent, mouth closed; he looks down at the two cups, then slides one towards her.
AUDIO: one voice only, close and dry; kettle ticking as it cools; no music under the line.
```

### Voz añadida en el montaje
- **Sección:** SHOTS y AUDIO
- **Cuándo:** quieres elegir la voz después. La boca no se ve, así que no hay labios que casar.
- **Estado:** Sin probar
```
over-the-shoulder shot from behind [MARA], her face turned away and never visible while she talks; [TEO] listens in focus, mouth closed, his expression softening halfway through.
AUDIO: no voices; room tone, rain on the window, a chair creaking once.
```

### Sonido con sitio
- **Sección:** AUDIO
- **Cuándo:** el modelo genera audio y quieres que se note el espacio.
- **Estado:** Sin probar
```
AUDIO: steady drizzle on a tin roof overhead, constant from start to end. A bicycle bell passes far off, right to left. At 0:03, close and centred, [a match strikes]. Nobody speaks and there is no music.
```

## Transiciones y producto

### Paso por detrás de un objeto
- **Sección:** SHOTS, en dos clips
- **Cuándo:** cambiar de lugar o de época sin corte visible. El cambio cae cuando el cuadro está tapado.
- **Estado:** Sin probar
```
CLIP A, last second: the camera slides right until [a stone column] covers the whole frame in flat shadow.
CLIP B, first second: the same flat shadow slides off to the left at the same speed, uncovering [the same courtyard forty years later, overgrown].
```

### Producto quieto con aire
- **Sección:** SHOTS, con una foto real como referencia
- **Cuándo:** último plano de un anuncio. El logotipo y la frase entran en el montaje.
- **Estado:** Sin probar
```
[The enamel lantern] exactly as in the reference photo, same proportions, same three rivets, standing on [wet slate] in the left third. A strip of light crosses the enamel once, from base to handle, then everything is still for two seconds. The right two thirds stay empty and dark, every surface blank.
```
