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
Dibuja el instante en que la acción arranca, que es el que servirá de primer fotograma.
**Puerta:** la historia se entiende sin explicar nada. Aquí se corrigen el ritmo y el orden, no en el paso 7.

### 5. Presupuesto
Cuenta segundos por precio por intentos. Nosotros calculamos con tres intentos por clip y guardamos aparte un 20 % para arreglos; es una regla nuestra, no un dato medido.
**Aprendido:** unos 900 créditos se fueron en Seedance, a 240 por clip de 15 s en 1080p, antes de cambiar a Kling.
**Puerta:** el total con tres intentos cabe en el saldo, y quien paga ha dicho que sí a esa cifra.

### 6. Prueba barata
Genera el clip más difícil, no el más bonito, en el modelo o la resolución más baratos. Lo que se prueba es la acción y la cara, no el detalle.
**Aprendido:** comprueba también que el plan y las reglas te dejan generar ahí. En el proyecto del concurso, la prueba gratuita tenía bloqueados los modelos de vídeo.
Si dudas entre dos modelos, dales el mismo plano y el mismo prompt, y elige por la cara y el peso del cuerpo.
**Puerta:** la acción se lee en 720p. Si falla dos veces, cambia el prompt o parte el plano; no subas de modelo a ciegas.

### 7. Generación final
Clips de 10 a 15 s con varios planos dentro, escritos con la plantilla (`plantillas/README.md`) y con la hoja de personaje como referencia. Uno a uno: mira cada resultado antes de lanzar el siguiente.
Cuando partes de una imagen, el aspecto ya está decidido: el prompt cuenta solo qué se mueve, cómo y qué hace la cámara. Repetir la descripción del decorado invita al modelo a redibujarlo.
**Aprendido:** los clips largos con planos dentro nos rindieron más que trece clips de 5 s: menos cortes que casar y un personaje más estable.
**Puerta:** tras cada clip, apunta prompt, modelo, créditos y segundos que sirven. El precio real es créditos entre segundos aprovechados. Si pasas de la mitad del saldo sin la mitad de la pieza, para y replantea.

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

## Continuidad entre clips
Los modelos no recuerdan el clip anterior. La continuidad la llevas tú, con tres cosas: una ficha que no cambia, un fotograma que pasa de un clip al siguiente y una revisión por parejas.

**La ficha.** Cara, pelo, ropa y una marca pequeña con su lado («lunar bajo el ojo izquierdo»). Se pega siempre idéntica: un sinónimo ya es otro vestuario. Debajo, una línea que sí cambia por clip: qué lleva en cada mano, qué tiene roto, mojado o sucio, y hacia qué lado avanza.

**El relevo.** Si dos clips van seguidos, guarda el último fotograma nítido del primero y úsalo como imagen inicial del segundo. Si el modelo admite también fotograma final, dale los dos: tiene menos que inventar. Funciona cuando las dos poses están cerca; si entre ellas hay medio decorado de distancia, el cuerpo se deforma por el camino. Cada relevo arrastra pequeños errores, así que vuelve a la hoja de personaje cada dos o tres.

**La revisión.** Pon juntos el final de un clip y el principio del siguiente, y busca estas seis cosas:

| Qué miras | Error típico | Arreglo más barato |
|---|---|---|
| Cara y marca | El lunar salta de lado | Comprobar si el clip está volteado; si no, repetir ese tramo |
| Manos y objetos | La llave cambia de mano | Cortar antes o meter un plano detalle |
| Estado | La ropa mojada aparece seca | Añadir el estado a la ficha y repetir |
| Dirección | Corre hacia la derecha y luego hacia la izquierda | Voltear el clip, si no hay letras ni marcas |
| Mirada | Dos personas hablan y las dos miran al mismo lado | Voltear uno o insertar un plano de los dos |
| Luz | El sol cambia de lado | Igualar el color no lo arregla: separar los clips con otro plano |

Dos comandos de FFmpeg para esto. El primero guarda el último fotograma; el segundo hace una hoja con un fotograma por segundo de un clip de 15 s:

```
ffmpeg -sseof -0.2 -i clip.mp4 -update 1 ultimo.png
ffmpeg -i clip.mp4 -vf "fps=1,scale=320:-1,tile=5x3" -frames:v 1 hoja.png
```

## Sonido por capas
Monta el sonido de abajo arriba y escucha cada capa sola antes de añadir la siguiente. Los clips generados traen un ambiente distinto cada uno; la primera capa es la que los convierte en el mismo lugar.
- **Lugar:** un ambiente continuo por escena, que pasa por debajo de los cortes sin interrumpirse.
- **Cuerpo:** pasos, ropa, respiración. Solo lo que el ojo espera oír.
- **Golpes:** uno por momento importante, clavado en el fotograma del contacto.
- **Voz:** por encima de todo. Baja la música mientras hablan.
- **Música y silencio:** decide primero dónde calla. En YELLOW STRING, el vacío después de ganar lo cuenta el silencio.

Si el modelo genera audio, dirígelo: qué suena, desde qué lado y a qué distancia. Si la imagen sirve y el sonido no, quédate la imagen y sustituye el sonido.

## Formatos
Los tiempos son un punto de partida nuestro, no una norma. Cada formato cambia el reparto, no el método.

### Anuncio de producto · 15 s
- **0–2 s:** el problema en marcha, sin presentación. Una mano golpea una linterna que no enciende.
- **2–7 s:** el producto lo resuelve en un gesto y en un solo plano.
- **7–11 s:** el detalle que justifica el precio: un cierre, una textura, un sonido.
- **11–15 s:** producto quieto y aire alrededor para el logotipo y la frase, que se ponen en el montaje.
- **Trampa:** el modelo cambia botones y proporciones. Parte de una foto real y compara el último fotograma con ella.

### Tráiler · 40 s
- **0–10 s:** un mundo normal y alguien que quiere algo.
- **10–25 s:** lo que se lo impide, en planos cada vez más cortos.
- **25–33 s:** silencio y una sola imagen que no se explica.
- **33–40 s:** título y, si acaso, un último plano de dos segundos.
- **Trampa:** contar el final. Si el tráiler responde a su propia pregunta, sobra la película.

### Corto de anime · 75 s
- **0–15 s:** el motivo visual cuando todavía significa algo bueno.
- **15–45 s:** el esfuerzo. Aquí va el movimiento caro.
- **45–55 s:** la victoria o la pérdida, con el único plano a cámara lenta.
- **55–75 s:** el mismo motivo, con el significado cambiado.
- **Trampa:** animarlo todo. Un plano casi quieto, con pelo y tela en movimiento, descansa la vista y cuesta menos de acertar.

### Explicativo · 45 s
- **0–5 s:** la pregunta, dicha como la diría quien no sabe del tema.
- **5–30 s:** una sola metáfora física de principio a fin. Si la memoria es un almacén, no la cambies a mitad por una autopista.
- **30–40 s:** el resultado, en el mismo sitio donde empezó.
- **40–45 s:** la frase para recordar.
- **Trampa:** pedir diagramas y rótulos al modelo de vídeo. Los datos, las flechas y los textos se dibujan en el montaje. Graba antes la voz: ella marca los tiempos.

### Redes en vertical · 20 s
- **0–1 s:** algo a medio pasar. Nada de fundidos ni de logotipo.
- **1–12 s:** consecuencia tras consecuencia, con un cambio de plano cada dos o tres segundos.
- **12–18 s:** el giro o la respuesta.
- **18–20 s:** un final que enlace con el primer fotograma, para que vuelva a empezar sin salto.
- **Trampa:** tapar la acción con la interfaz. Deja libres el tercio inferior y el borde derecho, y revisa la pieza dentro de la aplicación.

### Videoclip · lo que dure la canción
- **Antes de generar:** marca en la canción los golpes y los cambios de parte.
- **Estrofa:** pocos planos, largos, en un decorado.
- **Estribillo:** el decorado contrario y cortes en los golpes.
- **Última vuelta:** los dos mundos se mezclan.
- **Trampa:** labios cantando. Evita el primer plano de la boca, y comprueba que tienes derechos sobre el tema.

## Si algo falla
De más barato a más caro: recortar, tapar con otro plano, arreglar en el montaje, repetir solo el tramo malo desde el último fotograma bueno, repetir entero en baja resolución y, al final, en alta. Cambia una sola cosa por intento; si cambias tres, no sabrás cuál funcionó. Las causas son las más probables según nuestro criterio: de esta lista, en YELLOW STRING solo tenemos documentado el cambio de cara.

### Personaje
| Síntoma | Causa probable | Qué cambiar |
|---|---|---|
| La cara cambia | No hay referencia, o la cabeza gira deprisa y el modelo la reinventa | Hoja de personaje y ficha idéntica; si el giro no cuenta nada, que ocurra fuera de cuadro |
| La ropa cambia | «Chaqueta oscura» admite mil chaquetas, y cada clip elige la suya | Escribirla como en una tintorería: «cazadora vaquera gris, cremallera rota, parche en el codo derecho» |
| Dos personajes se intercambian | Se parecen o se cruzan | Siluetas y colores opuestos, un lado fijo para cada uno y ningún cruce |
| Dedos de más | Mano grande en cuadro haciendo algo fino | Corregir la imagen inicial; mano apoyada o cerrada sobre un objeto |
| Piel de plástico (imagen realista) | La imagen inicial ya salía retocada, y el vídeo lo exagera | Rehacer la imagen con pecas, ojeras o sudor; el clip hereda lo que ve |

### Movimiento
| Síntoma | Causa probable | Qué cambiar |
|---|---|---|
| Los pies patinan | Falta contar el apoyo, o la cámara va a otra velocidad | Describir talón, peso y ritmo; cámara a su paso, o encuadre por encima de la rodilla |
| Cuerpo de goma | Mucha acción para tan pocos segundos | Menos verbos, peso explícito y clip más corto |
| Los objetos flotan | No se ve el contacto en la imagen inicial | Empezar con el objeto ya agarrado y decir con qué mano |
| Todo va a cámara lenta | Adjetivos como «épico» o «elegante», o poca acción para la duración | Decir «a velocidad real» y en cuántos segundos ocurre; acelerar en el montaje |
| Acción confusa | Varios verbos en el mismo tramo | Preparación, golpe y consecuencia, cada uno con su tiempo |
| Animación tiesa | Solo se mueve el cuerpo | Añadir lo que llega tarde: pelo, mangas, polvo; dejar una pausa al final |
| La cámara se pierde | Dos órdenes que chocan, o ninguna | Un movimiento con principio y final, o «cámara fija» |

### Imagen
| Síntoma | Causa probable | Qué cambiar |
|---|---|---|
| El fondo tiembla | Demasiado detalle pequeño: hojas, ventanas, gente | Simplificar o desenfocar la imagen inicial; si no basta, separar al personaje y poner un fondo fijo |
| Letras o logotipos rotos | El modelo dibuja formas, no escribe | Superficies lisas en el prompt y texto real en el montaje |
| El brillo late | Hay un neón, una llama o un sol entre hojas que el modelo no sabe repetir igual | Sacar esa fuente de cuadro. Si el clip ya está pagado, probar el filtro `deflicker` de FFmpeg |
| El color salta entre clips | «Atardecer» es naranja en un clip y rosa en el siguiente | Elegir un clip como patrón y llevar los demás hacia él; en el próximo prompt, nombrar el tono y no la hora |
| Horizonte torcido | La imagen inicial ya estaba inclinada, o se pidió cámara al hombro | Poner una línea recta sobre la imagen antes de animar; si ya está hecho, enderezar pierde algo de borde |
| Al ampliar se ensucia | El programa inventa detalle donde solo había compresión | Probar tres segundos con caras y con pelo antes del clip entero; si empeora, entregar en 1080p sin complejos |

### Corte y sonido
| Síntoma | Causa probable | Qué cambiar |
|---|---|---|
| El corte da un tirón | La forma o el movimiento no continúan | Cortar en mitad del gesto y colocar al sujeto en el mismo punto del cuadro |
| Avanza al revés | Nadie escribió la dirección | Fijar el lado en la ficha; voltear el clip si no hay letras |
| El bucle se nota | El último gesto queda a medias y el primero empieza de cero | Hacer que la pieza acabe en la postura del arranque, o esconder el salto detrás de algo que tape el cuadro |
| Los labios no cuadran | Frase larga o dos personas a la vez | Una frase corta, un hablante; o contar la frase desde quien escucha |
| Voz con ruido | El modelo mezcló voz y ambiente | Generar la voz aparte y poner el ambiente por debajo |
| Créditos tapados | Texto pegado al borde o bajo la interfaz | Margen de un 10 % y prueba en el móvil |
