# Hoja de calificación · <título de la pieza>

- **Sitio:** <sitio>
- **Rama / vista previa:** `borrador-<slug>` · <URL de vista previa con noindex>
- **Búsqueda objetivo:** «<frase>»
- **Ronda:** <1 | 2 | 3> · **Fecha:** <AAAA-MM-DD> · **Revisor:** <agente>

## Veredicto: <LISTO | LISTO CON NOTAS | NO LISTO>

<Una frase con la razón.>

## Bloqueos

| Id | ¿Hay? | Evidencia |
|---|---|---|
| B1 Fact-lock | | |
| B2 Quote-lock | | |
| B3 URL-lock | | |
| B4 Marcadores | | |
| B5 Indexación | | |
| B6 Schema | | |
| B7 Trucos | | |
| B8 Reglas del sitio | | |
| B9 Intención | | |

## Criterios

| Id | Calificación | Evidencia |
|---|---|---|
| A1 ★ Búsqueda objetivo | | |
| A2 ★ Respuesta al inicio | | |
| A3 Subpreguntas | | |
| A4 Aporte frente a la competencia | | |
| B1 ★ Experiencia propia | | |
| B2 ★ Datos con fuente | | |
| B3 Límites honestos | | |
| B4 Autor y fechas | | |
| B5 Fuentes primarias | | |
| B6 Estilo | | |
| C1 ★ Pasajes autocontenidos | | |
| C2 Encabezados | | |
| C3 Estructura | | |
| C4 Entidad | | |
| C5 Preguntas frecuentes | | |
| C6 Extracción simulada | | |
| D1 ★ Indexable | | |
| D2 HTML inicial | | |
| D3 Imágenes | | |
| D4 ★ Schema | | |
| D5 Enlazado interno | | |
| D6 Title y descripción | | |
| D7 Rendimiento | | |
| D8 Idiomas | | |

## Prueba de extracción simulada (C6)

| Pregunta que lanzaría una IA | Pasaje que la respondería | ¿Se sostiene solo? |
|---|---|---|
| | | |

*Simulación hecha por el revisor. No prueba que una IA vaya a citar la página.*

## Correcciones, en orden de impacto

1. **<Id>** · Cambiar: «…» · Por: «…»

## No medido

- <herramienta o dato> · <por qué>

## Después de publicar

- [ ] `revisar_borrador.py <URL> --modo produccion --sitemap <sitemap>` sin bloqueos
- [ ] Rich Results Test sin errores
- [ ] Inspección de URL en Search Console e IndexNow/Bing
- [ ] Re-medición a 60 días con `procesos/medir-visibilidad-ia.md` (varias corridas por pregunta)
