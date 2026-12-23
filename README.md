# Make Your Own Anime Studio

Skill y base de referencias para dirigir cine y anime con IA: estructura de guion, gramática de cámara, luz, música y prompts listos para modelos de vídeo (Kling, Seedance, Higgsfield).

Estado: en construcción. Web: https://doublen96.github.io/make-your-own-anime-studio/

- `SKILL.md`: la skill para agentes. Une el flujo, la plantilla, los prompts y el mapa de herramientas.
- `HERRAMIENTAS.md`: 25 herramientas por fase, con lo que hay gratis y la licencia, comprobadas el 23/12/2026.
- `REFERENCIAS.md`: bandeja de referencias (películas, directores, estudios, bandas sonoras) e ideas de producto.
- `plantillas/`: plantilla de prompt multiplano por secciones y biblioteca de prompts propia (`prompts.md`).
- `produccion/FLUJO.md`: del guion al acabado en diez pasos, con puertas de coste, continuidad entre clips, formatos y tabla de fallos.
- `docs/`: web estática (GitHub Pages). `python3 docs/build.py` regenera `docs/assets/data.js` desde estos markdown.
- `produccion/yellow-string/`: material completo de nuestro corto YELLOW STRING (guiones, prompts, música, orden de planos, costes y lecciones).
- `referencias/`: tableros visuales (p. ej. el «look Shinkai») con análisis propio y enlaces.

## Usar la skill

Clona el repositorio en la carpeta de skills de tu agente:

```bash
# Claude Code
git clone https://github.com/DoubleN96/make-your-own-anime-studio ~/.claude/skills/make-your-own-anime-studio
# Codex
git clone https://github.com/DoubleN96/make-your-own-anime-studio ~/.agents/skills/make-your-own-anime-studio
```

Después pide, por ejemplo: «prepárame un tráiler de 30 s con este guion y dime cuánto costará generarlo».

## Créditos y reglas

Créditos y fuentes: `docs/creditos.html`. La estructura de prompt por secciones está inspirada en un prompt publicado por Tudor Morari (@tudormorari) en Higgsfield: https://higgsfield.ai/@tudormorari/blogs/the-paper-nightmare. El mapa de herramientas parte del directorio del kit de cine con IA de Dr. PC7 (@DRPC777): https://drpc7.flinger.app/toolkit. De él salen también ideas para la continuidad, los formatos y la tabla de fallos. No reproducimos sus textos, prompts ni skills.

Reglas: solo enlaces y análisis propio; no se suben guiones, clips ni música con copyright.
