# SEO + AEO/GEO playbook

Conocimiento, plantillas y procesos para que **cualquier agente de IA** (Claude Code, Codex, Hermes o el que siga) trabaje como especialista en SEO y en posicionamiento dentro de respuestas de IA (ChatGPT, Gemini, AI Overviews/AI Mode de Google, Copilot, Perplexity, Claude) para los sitios de Ivan Guaderrama.

## Por qué existe

Cada agente empieza sin memoria. Si el conocimiento vive en un chat, se pierde; si vive aquí, cualquier agente lo lee al empezar y trabaja igual de bien. Por eso:

- `AGENTS.md` es la instrucción principal. Codex y Hermes la leen de forma nativa; Claude Code la lee porque `CLAUDE.md` la importa.
- Todo es Markdown y CSV: ningún agente necesita herramientas especiales para leerlo.
- Lo que cambia con el tiempo lleva fecha de verificación.

## Estructura

| Carpeta | Qué hay |
|---|---|
| `conocimiento/` | Principios, SEO técnico, AEO/GEO, bots de IA, schema, contenido, medición, prohibido, evidencia por estudio, SEO local, autoridad externa y herramientas |
| `procesos/` | Diseñar un sitio nuevo, escribir un artículo, revisión antes de publicar, auditar, medir visibilidad en IAs, probar tácticas y mantener esto al día |
| `plantillas/` | Brief, artículo, entrevista al experto, experimento, robots.txt, llms.txt, JSON-LD (organización, persona, proyecto, artículo), panel de prompts por familias |
| `sitios/<sitio>/` | Expediente de cada sitio: hechos verificados, entidad, temas, superficies prioritarias, estado técnico |
| `scripts/` | Utilidades sin dependencias: qué ve un crawler de IA en una página (`revisar_pagina.py`) y el chequeo medible del revisor (`revisar_borrador.py`) |
| `revisor/` | Revisor SEO/GEO: rúbrica, instrucciones del revisor independiente, hoja de calificación y ejemplos de calibración. Toda pieza pasa por aquí antes de enseñársela al dueño |

## Origen del método

La base viene de una investigación propia (45 estudios académicos leídos completos, 278 hallazgos, más lectura de X, Instagram, Reddit y YouTube, agosto de 2026), de la guía oficial de Google para funciones de IA generativa, de una revisión crítica de experimentos de vendors y de herramientas, y del motor de auditorías `iguaderrama-seo-audit`. Aquí está la síntesis operativa; el detalle y la trazabilidad están en el archivo privado de la investigación. Las prácticas que cambian (bots, Google, schema) se verificaron de nuevo en la web el 5 de diciembre de 2026.

## Sitios

- Ver `sitios/README.md`. Los expedientes de clientes no se publican aquí.
