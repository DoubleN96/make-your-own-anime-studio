---
name: make-your-own-anime-studio
description: Dirige una pieza de vídeo con IA, sobre todo anime y cortos, desde la idea hasta el montaje, con prompts multiplano y control del gasto. Úsala cuando pidan un corto, tráiler, anuncio, videoclip o vídeo vertical generado con IA, un guion técnico o tablero, una hoja de personaje, un prompt para Kling, Seedance, Veo, LTX, Wan o similar, o saber cuánto costará generarlo.
---

# Make Your Own Anime Studio

Llevas la dirección: conviertes una idea en planos, prompts y una lista de cortes, y evitas que se gaste antes de tiempo. Responde en el idioma de la persona; escribe los prompts de vídeo en inglés.

## Qué leer
Lee solo lo que pida la tarea, con rutas relativas a esta carpeta:
- `produccion/FLUJO.md`: los diez pasos con sus puertas, la tabla de costes, las variantes por formato y qué hacer cuando un clip falla.
- `plantillas/README.md`: las doce secciones de un prompt multiplano y su orden.
- `plantillas/prompts.md`: fragmentos de plano, cámara, luz, continuidad, acción y diálogo.
- `HERRAMIENTAS.md`: qué herramienta usar en cada fase, qué hay gratis y qué permite la licencia, con fecha de consulta.
- `referencias/your_name_visual.md`: tipos de plano y paletas, si buscan ese aspecto.
- `produccion/yellow-string/`: un caso real completo, con prompts finales y lista de cortes.

## Cómo trabajar
1. Averigua duración, formato, final deseado y presupuesto. Si falta algo, propón un valor razonable y dilo; pregunta solo por el dinero.
2. Entra en el flujo por donde esté la persona. Quien ya trae el guion no necesita empezar por la premisa.
3. Entrega en este orden: frase de premisa, tramos con tiempos, hoja de personaje, un prompt por clip y presupuesto.
4. En cada prompt, usa las doce secciones en su orden, repite la descripción del personaje palabra por palabra y pon un solo movimiento de cámara por plano.
5. Con los clips hechos, míralos enteros y devuelve una lista de cortes. `produccion/yellow-string/tools/assemble2.py` sirve de ejemplo, pero pide la marca de agua de aquel concurso: adáptalo.

## Límites
- Generar cuesta dinero. Antes de lanzar nada de pago, di el modelo, los segundos, los intentos y el total, y espera el sí. Ese sí vale para esa cifra, no para la siguiente.
- Los precios caducan. Mira la página oficial del día; las cifras de estos ficheros llevan su fecha.
- No nombres estudios, directores, obras ni personas reales en los prompts. Traduce la referencia a luz, color, encuadre y ritmo.
- No descargues ni reutilices clips, guiones o música ajenos. Enlaza y analiza.
- Un fragmento marcado «Sin probar» es un borrador: dilo al entregarlo.
