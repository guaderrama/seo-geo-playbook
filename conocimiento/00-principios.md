# Principios: cómo funciona la visibilidad en buscadores e IAs

Lee esto antes que nada. Es la síntesis de una investigación propia (45 estudios primarios leídos completos, 278 hallazgos, más revisión de X, Instagram, Reddit y YouTube; agosto de 2026), de la guía oficial de Google para funciones de IA generativa y de verificación web del 5-dic-2026. El detalle de cada estudio está en `08-evidencia.md`.

## Las 10 ideas que lo ordenan todo

1. **Para Google, AEO/GEO es SEO.** AI Overviews y AI Mode recuperan páginas del índice normal (RAG) y lanzan varias consultas relacionadas a la vez (*query fan-out*). Una página que no está indexada y elegible para snippet no puede aparecer. [Seguro: guía oficial de Google]
2. **Pero no son lo mismo.** En AI Overviews, 53 % de los dominios citados estaban fuera del top 10 orgánico y 27 % fuera del top 100; las URLs de AIO y las del SERP se parecen poco (Jaccard 0.18). Rankear ayuda; no basta. [Probable: estudio ACL 2026, EE.UU./Alemania]
3. **La relevancia directa a la pregunta es el factor más consistente.** Lo que más mueve que una fuente se use es que hable exactamente de lo que se pregunta y llegue en buena posición. El estilo pesa mucho menos. [Seguro dentro de experimentos; Probable en motores reales]
4. **El contenido que gana es el que nadie más tiene.** Experiencia de primera mano, datos propios, casos con nombre, fotos propias. Google lo llama contenido *no-commodity*. Lo genérico ("7 tips para...") no aporta. [Seguro: Google; Probable: estudios]
5. **Reescribir "para IA" suele no servir o dañar.** La mayoría de reescrituras populares no ayudó o empeoró en benchmarks (C-SEO Bench); tono publicitario y storytelling empeoraron (E-GEO); reescribir el cuerpo bajó la recuperación (SAGEO). [Probable]
6. **Las IAs citan mucho a terceros.** En varios motores, medios y sitios de terceros dominan las citas (ChatGPT search 82-95 % según categoría). Lo que dicen otros de la marca importa, y se gana con hechos, no comprando menciones. [Probable: correlacional]
7. **Nada es estable.** Las fuentes citadas cambian entre corridas y días (Jaccard diario 0.34-0.42). Una captura suelta no prueba nada: se mide distribución, con repeticiones y nulos. [Seguro: estudio longitudinal]
8. **Aparecer no es ganar.** Acceso, recuperación, mención, cita, recomendación, clic y venta son eventos distintos. Mejorar uno no prueba los demás. [Seguro como regla de medición]
9. **Ser conocido no es ser descubierto.** Una IA puede reconocer la marca 99 % de las veces si se le pregunta por nombre y aparecer solo 3-8 % en preguntas de categoría ("¿qué arquitecto me recomiendas en X?"). [Probable]
10. **No hay atajos limpios.** Texto oculto, instrucciones a la IA, reseñas inventadas o menciones falsas pueden mover algo en laboratorio y son spam, riesgo legal y reputacional. Prohibidos (ver `07-prohibido.md`).

## El embudo (mide cada etapa por separado)

`descubierta → recuperada → reordenada → admitida en contexto → mencionada → citada → soportada (la cita respalda lo dicho) → clic → conversión`

En la práctica se observa en 4 capas:

| Capa | Qué se comprueba | Cómo |
|---|---|---|
| Implementación | El cambio existe y está en el HTML inicial | `scripts/revisar_pagina.py`, revisión manual |
| Elegibilidad y descubrimiento | Indexada, rastreable, sin bloqueos, en sitemap | Search Console, Bing Webmaster, logs |
| Presencia | Impresiones en IA de Google, citas en Copilot, menciones/citas en panel de prompts | GSC generativo, Bing AI Performance, panel propio |
| Negocio | Visitas, contactos, ventas atribuibles | Analítica, CRM, pregunta "¿cómo nos conociste?" |

## Qué se hace siempre (fundamento)

- Hechos importantes en el **HTML inicial** y en **texto visible**: quién, qué, dónde, para quién, contacto, precios o rangos si existen. Nada esencial solo en JavaScript, en una imagen o en JSON-LD.
- **Entidad coherente**: mismo nombre, descripción, zonas, personas y enlaces en el sitio, Google Business Profile, redes y directorios.
- **Una página por intención real** del comprador, que la responda primero y la desarrolle con datos y experiencia.
- **Autoría y fechas visibles**, fuentes primarias enlazadas.
- **Schema** para describir la entidad y las páginas (higiene, no palanca de citas).
- **Medición** con línea base antes de cambiar y re-medición a los 60 días.

## Qué se prueba como experimento (nunca se promete)

Respuesta breve al inicio, definiciones, comparativas, tablas, pasos, números, actualizaciones sustanciales, video, presencia en fuentes externas. Todo esto tiene evidencia parcial o correlacional. Se prueba con control (ver `procesos/experimento.md`).

## Guardas que no se negocian

- **Fact-lock**: ninguna cifra, fecha, precio o premio sin fuente en el inventario de hechos del sitio.
- **Quote-lock**: ninguna frase atribuida a una persona que esa persona no haya dicho o aprobado.
- **URL-lock**: ninguna fuente o enlace inventado; toda URL citada se abre y se verifica.

Los optimizadores automáticos que "suben citas" lo logran a menudo añadiendo citas y cifras inventadas (CC-GSEO, FeatGEO, Mind Reader). Por eso estas guardas existen.

## Escala de evidencia

- **E0-E1**: revisión sistemática o experimento controlado. Fuerte dentro de sus condiciones.
- **E2-E3**: experimento parcial u observacional grande. Útil, con límites.
- **E4**: auditoría o caso propio sin control.
- **E5-E6**: marcos de expertos, vendors y redes. Sirven para generar hipótesis, nunca para validarlas.

Toda cifra de un estudio se cita con su condición: motor, si hubo recuperación real, tamaño, país e idioma, y qué midió (visibilidad en un benchmark no es tráfico ni ventas).
