# Mapa de herramientas
25 herramientas para hacer un corto con IA, ordenadas por fase. Cada ficha se comprobó en su web oficial o en su repositorio el **23/12/2026**: para qué sirve, qué hay gratis y si deja usar el resultado con fines comerciales. No las hemos probado todas: solo decimos «usada» en las que pasaron por YELLOW STRING.

Los precios y límites cambian a menudo, así que mira el enlace antes de decidir. Esto es un resumen, no asesoría legal. En software libre (GPL, MIT, Apache), la licencia cubre el programa; los modelos y las voces que cargues llevan la suya.

Punto de partida: los títulos visibles del directorio de Dr. PC7 (@DRPC777), https://drpc7.flinger.app/toolkit. Trelby, Kling, Higgsfield y Suno los añadimos nosotros. La selección, la comprobación y los textos son nuestros.

## 1. Guion y plano
- **Trelby**. Editor de guion con formato de cine. Importa y exporta Fountain, un formato de guion en texto plano que también sabe leer un agente. https://trelby.org/
  - **Gratis:** entero. Software libre (GPL).
  - **Uso comercial:** sí, lo que escribes es tuyo.
- **Storyboarder**. Dibuja el tablero con monigotes, le pone tiempos y lo reproduce como animática. Abre guiones Fountain. https://wonderunit.com/storyboarder/
  - **Gratis:** entero, según su web. La última versión publicada es de 2020: no esperes novedades.
  - **Uso comercial:** su web lo ofrece sin restricciones; el repositorio no trae un fichero de licencia estándar.

## 2. Imagen y personaje
- **Krita**. Pintar y corregir a mano: limpiar una hoja de personaje, tapar un dedo de más, preparar el primer fotograma. https://krita.org/en/about/license/
  - **Gratis:** entero. GPL-3.0.
  - **Uso comercial:** sí, su web lo dice expresamente.
- **InvokeAI**. Generar y retocar imágenes en tu propio ordenador, con lienzo y varias familias de modelos. https://github.com/invoke-ai/InvokeAI
  - **Gratis:** entero (Apache 2.0). Necesita tarjeta gráfica: de 4 a 24 GB según el modelo.
  - **Uso comercial:** depende del modelo. Z-Image y Qwen Image son Apache 2.0; Ideogram 4 y Anima no permiten uso comercial.
- **rembg**. Quitar el fondo de una imagen desde la terminal, para separar personaje y decorado. https://github.com/danielgatis/rembg
  - **Gratis:** entero (MIT), en local.
  - **Uso comercial:** ojo con el modelo que trae por defecto: `bria-rmbg` exige un acuerdo de pago. Elige otro con `-m` y mira su licencia.

## 3. Vídeo
- **Google Flow**. Vídeo desde texto o imagen, con montaje de escenas en el navegador. https://support.google.com/flow/answer/16526234
  - **Gratis:** 50 créditos al día, que no se acumulan. Dan para 5 clips de Veo 3.1 Lite a 720p (10 créditos cada uno, hasta 8 s) o unos 16 s de Omni Flash a 720p. Entre las 14:00 y las 17:00 UTC puede no dejarte generar vídeo sin suscripción.
  - **Uso comercial:** Google no reclama la propiedad del resultado y remite a sus condiciones. Todo lleva una marca SynthID invisible.
- **Kling**. Vídeo con varios planos y movimiento fuerte. Usada en YELLOW STRING (4.0 y 4.5 Preview, dentro de Higgsfield). https://kling.ai/app/membership/membership-plan
  - **Gratis:** plan Basic a 0 $, sin créditos mensuales ni 1080p. La tabla no aclara cuánto se puede generar.
  - **Uso comercial:** la tabla de planes lo incluye desde Standard, igual que quitar la marca de agua.
- **Higgsfield**. Muchos modelos de vídeo e imagen con un solo saldo de créditos. Usada en YELLOW STRING. https://higgsfield.ai/pricing
  - **Gratis:** «uso limitado», sin cifra. En nuestra prueba, los modelos de vídeo estaban bloqueados dentro del proyecto de un concurso.
  - **Uso comercial:** sus condiciones no lo restringen ni reclaman la propiedad del resultado.
- **Runway**. Vídeo, imagen y audio, con modelos propios y de terceros. https://runway.com/pricing
  - **Gratis:** 125 créditos una sola vez. Gen-4.5 gasta 12 por segundo, así que equivalen a unos 10 s, si el plan gratuito te da acceso a ese modelo.
  - **Uso comercial:** sus condiciones no lo restringen. «Sin marca de agua» aparece desde el plan Standard.
- **LTX-2.5**. Modelo de pesos abiertos que genera vídeo y audio a la vez, con varios planos por escena. https://ltx.io/model
  - **Gratis:** pesos y código descargables; necesita una tarjeta gráfica potente. También hay API de pago.
  - **Uso comercial:** gratis para entidades con menos de 10 millones de dólares de ingresos al año; a partir de ahí, contrato.
- **Wan2.2**. Modelo de vídeo abierto para generar en local sin gastar créditos. https://github.com/Wan-Video/Wan2.2
  - **Gratis:** entero. El modelo de 5B hace 720p a 24 fps con 24 GB de memoria gráfica; los de 14B piden unos 80 GB en la configuración oficial.
  - **Uso comercial:** sí (Apache 2.0). No reclaman derechos sobre lo que generas.
- **ComfyUI**. Conecta modelos de imagen y vídeo en un flujo repetible. Es la forma habitual de mover modelos abiertos en local. https://github.com/Comfy-Org/ComfyUI
  - **Gratis:** entero en tu equipo (GPL-3.0). En su nube, 5 ejecuciones de prueba y después plan de pago.
  - **Uso comercial:** depende del modelo que cargues.

## 4. Voz
- **ElevenLabs**. Voces, efectos y doblaje en muchos idiomas. https://elevenlabs.io/pricing
  - **Gratis:** 10.000 créditos al mes, unos 10 minutos de voz.
  - **Uso comercial:** no en el plan gratuito, lo dicen sus condiciones. La licencia comercial empieza en Starter (6 $/mes).
- **Piper**. Voz sintética en local, rápida y sin conexión. Buena para voces provisionales. https://github.com/OHF-Voice/piper1-gpl
  - **Gratis:** entero (GPL-3.0).
  - **Uso comercial:** depende de la voz. El proyecto publica una lista de las que solo usan datos con permiso comercial; incluye `es_ES-davefx-medium`.
- **MuseTalk**. Ajusta los labios de una cara ya grabada a una pista de voz. https://github.com/TMElyralab/MuseTalk
  - **Gratis:** entero (MIT), en local. Su prueba con 4 GB de memoria gráfica tarda unos 5 minutos por 8 s.
  - **Uso comercial:** el equipo lo permite, pero remite a los autores del conjunto de datos HDTF para aclarar los pesos. No hemos comprobado cómo se porta con caras de anime.

## 5. Música y sonido
- **Suno**. Canciones y bases instrumentales a partir de texto. https://suno.com/pricing
  - **Gratis:** 50 créditos al día, sin descargas. Sirve para buscar el tono, no para montar.
  - **Uso comercial:** solo en planes de pago, desde Pro.
- **Stable Audio 3**. Familia de modelos de música y efectos con pesos descargables. https://stability.ai/license
  - **Gratis:** licencia Community, en local.
  - **Uso comercial:** sí por debajo de 1 millón de dólares de ingresos al año, con registro previo en Stability AI.
- **Freesound**. Grabaciones de efectos y ambientes subidas por la comunidad. https://freesound.org/help/faq/
  - **Gratis:** entero.
  - **Uso comercial:** según el sonido. CC0, sí; CC BY, sí con crédito; CC BY-NC, no. Apunta autor y enlace al descargar.
- **Mixkit**. Efectos y música de archivo listos para usar. https://mixkit.co/license/
  - **Gratis:** los efectos, con su licencia Free.
  - **Uso comercial:** los efectos, sí, dentro de una obra mayor y nunca sueltos. La música lleva otra licencia: léela aparte.

## 6. Montaje
- **DaVinci Resolve**. Montaje, color y sonido en un solo programa. https://www.blackmagicdesign.com/products/davinciresolve/studio
  - **Gratis:** la versión normal, hasta Ultra HD y 60 fps. La versión Studio cuesta 295 $.
  - **Uso comercial:** su web no pone límite en lo que hemos leído; no hemos revisado el contrato completo.
- **Kdenlive**. Editor libre de varias pistas, con color y subtítulos automáticos. https://kdenlive.org/
  - **Gratis:** entero (GPL-3.0). Linux, Windows, macOS y BSD.
  - **Uso comercial:** sí, lo que montas es tuyo.
- **FFmpeg**. Cortar, unir, mezclar y exportar con un comando. Usada en YELLOW STRING: el script de montaje está en `produccion/yellow-string/tools/`. https://www.ffmpeg.org/legal.html
  - **Gratis:** entero (LGPL, o GPL según las partes que incluya).
  - **Uso comercial:** sí para tus vídeos. Las obligaciones son para quien distribuye el programa.

## 7. Acabado
- **Upscayl**. Ampliar imágenes en local: hojas de personaje, primeros fotogramas y carteles. https://upscayl.org/
  - **Gratis:** la aplicación de escritorio (AGPL-3.0). Su versión en la nube va aparte.
  - **Uso comercial:** la licencia del programa no lo limita; mira la del modelo que elijas.
- **Whisper**. Transcribe el audio y saca subtítulos. También sirve para comprobar que el diálogo generado dice lo que escribiste. https://github.com/openai/whisper
  - **Gratis:** entero, en local. De 1 a 10 GB de memoria según el tamaño.
  - **Uso comercial:** sí. Código y pesos con licencia MIT.
- **Aegisub**. Ajustar subtítulos al fotograma y darles estilo. https://aegisub.org/
  - **Gratis:** entero, código abierto de tipo BSD.
  - **Uso comercial:** sí.

## Sin comprobar
Las otras 30 entradas del directorio de Dr. PC7 no están aquí porque no las hemos revisado. Eso no significa que sean malas. Pixabay (efectos de sonido) sí lo intentamos: su página de licencia rechazó la consulta automática.
