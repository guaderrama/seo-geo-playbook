# Rúbrica del revisor SEO/GEO

Se usa en el paso 3 del ciclo (`README.md`). Cada calificación lleva su evidencia: la frase, el dato del script o la fuente. Sin evidencia no hay calificación.

## 1. Bloqueos (cualquiera = NO LISTO)

| Id | Bloqueo | Cómo se comprueba |
|---|---|---|
| B1 | **Fact-lock**: cifra, fecha, precio, premio o nombre sin fuente en los hechos del sitio o sin enlace a fuente primaria. | Revisar cada párrafo que el script lista en C03. |
| B2 | **Quote-lock**: frase atribuida a una persona que no la dijo o no la aprobó. | Expediente del sitio. |
| B3 | **URL-lock**: enlace que no abre o no dice lo que el texto le atribuye. | Abrir cada enlace externo que lista el script. |
| B4 | Marcadores sin resolver (`[PENDIENTE]`, TODO, lorem). | Script C02. |
| B5 | Indexación mal puesta: `noindex` en producción o ausente en vista previa; canonical a otra URL; HTTP distinto de 200. | Script T01-T03. |
| B6 | JSON-LD que no parsea, o que marca algo que no está visible (preguntas, precios, reseñas). | Script T10, T10e. Rich Results Test en vivo. |
| B7 | Trucos: texto oculto, frases dirigidas a IAs, keyword stuffing, reseñas o estadísticas fabricadas. | Script T11, T11b y lectura. `conocimiento/07-prohibido.md`. |
| B8 | Una regla dura del expediente del sitio rota (por ejemplo, nombrar a un cliente que no autorizó). | Expediente del sitio. |
| B9 | La pieza no responde la búsqueda objetivo (otra intención, o canibaliza una página existente del sitio). | Comparar con la SERP y con las páginas del sitio. |

## 2. Criterios (0 = falla · 1 = cumple con huecos · 2 = cumple)

Los marcados con ★ son esenciales.

### A. Intención y respuesta
- **A1 ★ Búsqueda objetivo** en title, H1, descripción y primeras 100 palabras, con las palabras del comprador. (Script G01)
- **A2 ★ Respuesta al inicio**: 2-4 frases que dicen qué, para quién y con qué condición; se entienden sin leer lo demás. (Script G03 y lectura)
- **A3 Subpreguntas cubiertas**: las dudas que la SERP y los primeros resultados resuelven (fan-out) están respondidas, o se decidió no tocarlas por una razón escrita.
- **A4 Aporte frente a la competencia**: qué tiene esta pieza que los 10 primeros no tienen (caso propio, dato propio, foto propia, criterio explícito). Si no aporta nada distinto, es 0.

### B. Contenido y E-E-A-T
- **B1 ★ Experiencia propia**: al menos un caso real con nombre (o descripción autorizada), lugar y decisión explicada.
- **B2 ★ Datos concretos con fuente**: medidas, tiempos, rangos, precios o resultados; cada uno con fuente.
- **B3 Límites honestos**: para quién no es, qué no incluye, cuándo no conviene.
- **B4 Autor y fechas**: autor real con rol; fecha de publicación visible; fecha de actualización cuando cambió algo de verdad. (Script C04)
- **B5 Fuentes primarias enlazadas** cuando se afirma algo de terceros (estudio, dependencia, fabricante, medio).
- **B6 Estilo**: una idea por párrafo, datos antes que adjetivos, sin palabras vacías ni introducciones genéricas; respeta la guía de estilo del sitio (largo, tono, idioma). (Script C01)

### C. GEO/AEO: que se pueda citar
- **C1 ★ Pasajes autocontenidos**: los párrafos se entienden sacados de la página (sujeto explícito, dato, condición). (Script G04)
- **C2 Encabezados descriptivos** que abren respondiendo; preguntas donde el lector las haría. (Script G02)
- **C3 Estructura legible**: tablas o listas cuando comparan o enumeran; no por adorno. (Script C06)
- **C4 Entidad coherente**: Organization y Person con `@id` estable, frase canónica del sitio, `sameAs` a perfiles reales. (Script G05)
- **C5 Preguntas frecuentes reales y visibles**, si hay dudas cortas reales. FAQPage solo de lo visible. (Script C05, T10e)
- **C6 Prueba de extracción simulada**: el revisor toma 3 preguntas que una IA lanzaría para esta búsqueda y busca en la página el pasaje que respondería cada una. Cuenta cuántas se responden con un pasaje que se sostiene solo. 3 de 3 = 2; 2 de 3 = 1; menos = 0. Es una simulación, se etiqueta así; no prueba que una IA vaya a citar.

### D. Técnico
- **D1 ★ Indexable**: 200, canonical propio, sin `noindex` en producción, en el sitemap. (Script T01-T03, T16)
- **D2 Texto en el HTML inicial**, no solo después de JavaScript. (Script T08)
- **D3 Imágenes**: `alt` descriptivo, `width`/`height`, peso dentro de la regla del sitio, fotos propias aprobadas. (Script T09, T09b)
- **D4 ★ Schema** válido y fiel a lo visible (BlogPosting con autor, fechas, imagen y publisher; BreadcrumbList). (Script T10-T10d)
- **D5 Enlazado interno**: al menos un enlace contextual al servicio y a un caso relacionado; esas páginas enlazan de vuelta. (Script T14 y lectura)
- **D6 Title y descripción**: title orientativo 30-65 caracteres visibles (si el sitio agrega un sufijo de marca, el sufijo es lo que se corta primero); descripción 70-160. (Script T04, T05)
- **D7 Rendimiento**: Lighthouse o PageSpeed Insights móvil según la regla del sitio. Si no se pudo correr, "no medido" (no es 0 ni 2).
- **D8 Idiomas**: `lang` correcto; `hreflang` si hay versión en otro idioma. (Script T07, T12)

## 3. Veredicto

No hay número compuesto. El veredicto sale de reglas:

- **NO LISTO**: cualquier bloqueo, o cualquier criterio ★ en 0.
- **LISTO CON NOTAS**: sin bloqueos y sin ★ en 0, pero algún criterio no esencial en 0 o más de 4 criterios en 1. Las notas dicen qué falta y quién lo resuelve.
- **LISTO**: sin bloqueos, ningún 0 y a lo más 4 criterios en 1.

"No medido" no cuenta para el veredicto, pero se escribe en la hoja.

## 4. Cómo se escribe una corrección

Cada criterio por debajo de 2 trae su corrección lista:

```
A2 · 1 · El primer párrafo dice qué es pero no para quién.
Cambiar: «…frase actual…»
Por: «…frase nueva, sin datos nuevos…»
```

Si la corrección necesita un dato que no está en los hechos del sitio: `[PENDIENTE: dato que falta y quién lo tiene]`. El revisor nunca lo inventa ni lo "estima".
