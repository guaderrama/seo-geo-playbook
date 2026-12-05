# Proceso: auditar un sitio

Para auditorías completas con entregable al cliente usar el motor `iguaderrama-seo-audit` (skill de Ivan, tiers Express/Standard/Focus/Full). Para revisar un sitio propio rápido:

1. `python3 scripts/revisar_pagina.py <url>` en inicio, un servicio, un caso y un artículo: estado HTTP, noindex, canonical, H1, texto en HTML inicial, JSON-LD, respuesta a bots de IA, texto oculto y frases dirigidas a IAs. Comparar con lo que se ve renderizado.
2. Datos críticos (precios, horarios, contacto, credenciales) en texto visible, no solo en imágenes o JSON-LD. Inconsistencias entre páginas.
3. `robots.txt` contra `conocimiento/03-bots-ia.md`; revisar también la configuración de bots del CDN (Cloudflare).
4. `sitemap.xml`: solo URLs 200, indexables y con canonical propio.
5. Schema con el Rich Results Test y validator.schema.org.
6. Core Web Vitals con PageSpeed Insights (móvil).
7. Entidad: nombre, descripción, zonas y personas iguales en sitio, Google Business Profile, Instagram, Facebook y directorios.
8. Enlazado interno: páginas prioritarias con enlaces contextuales; huérfanas.
9. Contenido: ¿qué preguntas del comprador no responde ninguna página? ¿Qué es commodity?
10. Línea base de visibilidad en IAs (`procesos/medir-visibilidad-ia.md`).
11. Reporte: hallazgos con semáforo, confianza y "cómo arreglarlo" con código o pasos.
