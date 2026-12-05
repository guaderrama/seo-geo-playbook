# Evidencia: qué dicen los estudios y qué significa en la práctica

Selección de los estudios que cambian decisiones. Base: investigación propia de agosto de 2026 (45 estudios primarios). Lee la columna "condición" antes de citar una cifra.

## Qué hace que una fuente se use y se cite

| Estudio | Hallazgo | Condición | Qué hacemos |
|---|---|---|---|
| GEO (Princeton, KDD 2024) | Citas textuales +41 % de visibilidad, estadísticas +31 %, citar fuentes +27.5 %, fluidez +28 %; keyword stuffing −8 %. Citar fuentes ayudó a fuentes de rango bajo (+115 % en la 5.ª) y dañó a la 1.ª (−30 %) | 5 fuentes ya dadas al generador; benchmark propio; no mide recuperación, tráfico ni ventas | Citas y cifras **auténticas** con fuente. Nunca inventarlas para "subir" |
| What Gets Cited (SIGIR 2026) | Decisivo: que la fuente sea del tema y esté primera en el contexto. Ayudan: precio explícito, especificaciones, fecha reciente, cobertura profunda, evidencia, tono seguro, sin contradicciones | 2 fuentes inyectadas, 6 modelos | Responder la intención exacta; datos concretos y fechados |
| What Gets Cited | Estructura visual (listas, encabezados) vs párrafo denso: **sin efecto consistente** | Igual que arriba | Estructurar por claridad para personas, no como truco |
| SAGEO Arena (preprint) | Reescribir solo el cuerpo bajó recuperación −9 % y cita −6 %. Campos estructurales (título, meta, encabezados, JSON-LD) subieron recuperación +22 % pero bajaron reordenamiento −17 %. Jerga propia daña la búsqueda léxica | Simulación de pipeline completo | Cuidar título, descripción y encabezados con el lenguaje del comprador; no reescribir el cuerpo por reescribir |
| C-SEO Bench | La mayoría de 10 reescrituras populares no ayudó o dañó; "añadir estadísticas" empeoró en 19 de 24 configuraciones. La ventaja desaparece cuando todos la usan | Benchmark multi-dominio | No vender reescrituras como mejora |
| E-GEO (ecommerce) | 11 de 15 heurísticas empeoraron: storytelling −4.36, tono publicitario −1.82. Longitud ≈ sin efecto. Ayudó: intención explícita, atributos concretos, encabezados, sinónimos, preguntas frecuentes | Productos; reescritor barato empeoró más | Tono factual, atributos concretos, cero publicidad en el texto |
| What Evidence LMs Find Convincing | La relevancia a la pregunta pesa más que el estilo | Experimento controlado | Responder explícitamente la intención |
| AgentGEO | Problemas: 10 % técnicos, 62 % semánticos, 27 % de calidad. Algunas consultas no se arreglan en la página (autoridad, recuperación) | Diagnóstico | Diagnosticar antes de reescribir; aceptar "no reparable en la página" |

## Cómo se comportan los motores

| Estudio | Hallazgo | Condición |
|---|---|---|
| Characterizing Web Search (ACL 2026) | AIO: 53 % de dominios fuera del top 10 y 27 % fuera del top 100. Estabilidad de URLs a 2 meses: orgánico 0.45, AIO 0.18. Polaridad cambia 9-27 % entre corridas | EE.UU. y Alemania, 2025 |
| AIO longitudinal | AIO aparece en 64.7 % de consultas-pregunta vs 9.5 % no-pregunta; "cómo" 84 %, "por qué" 73 %; 6+ palabras 39 % vs 1 palabra 10 % | EE.UU., consultas en tendencia |
| AIO por tipo de consulta | Aparece en 92 % de preguntas, 88 % de comparaciones, 48.8 % de consultas locales, 17 % retail | Muestra de un estudio |
| How to Dominate AI Search | Fuentes de terceros dominan muchas categorías: ChatGPT search 82-95 %, Claude 86-87 %, Perplexity 67-73 %, Gemini 63-66 %; Google orgánico 31-45 %. En algunas categorías el sitio de marca domina | Correlacional, ago-2025 |
| Don't Measure Once | Fuentes día a día Jaccard 0.34-0.42; 57.8 % de corridas de ChatGPT sin ninguna cita | Suiza, alemán |
| Discovery Gap | Reconocimiento por nombre 99 % vs aparición en consulta de categoría 3-8 % | |
| Selection → Absorption | ChatGPT absorbe mucho de pocas fuentes; Google y Perplexity reparten. Fuentes muy usadas tienen definiciones, números, comparaciones y pasos | Correlacional |
| Verificabilidad (2023) | Solo 51.5 % de oraciones totalmente soportadas por sus citas | Motores de 2023 |
| Search engines in AI era | En IA se exploran ~2 fuentes y ~1 clic vs ~3.8 clics en Google | 21 participantes |
| AIO ecosystem | El AI Overview captura casi toda la atención y reduce el examen de resultados orgánicos | 50 participantes |

## Lo que NO está demostrado

- Que el schema cause citas (Ahrefs, 1,885 páginas con JSON-LD: sin mejora clara en ChatGPT ni AI Mode).
- Que `llms.txt` cause descubrimiento o citas (Google dice que no lo usa; logs reportados sin lecturas).
- Que espejos en Markdown ayuden (experimento: cero visitas a los `.md`).
- Que los metadatos de imagen (alt, nombre de archivo) sirvan como fuente de datos (3 aciertos en 120 corridas).
- Que "respuestas de 40-60 palabras", "foros valen más que backlinks" o "más encabezados" sean reglas.
- Que backlinks o Reddit causen aparición en IA.
- Que cualquier "score GEO" prediga resultados.

## Experimentos de vendors: cómo leerlos

Casi todo lo que circula en redes es de vendors (53 % del corpus de Instagram era promoción; 3 % citaba evidencia rastreable). Antes de adoptar algo, pasa el filtro de `procesos/experimento.md`: ¿hay control?, ¿repeticiones?, ¿datos crudos?, ¿el mismo modelo optimiza y evalúa?, ¿mezcla varias tácticas a la vez?

## Huecos abiertos

Casi no hay réplicas en español, México o Latinoamérica, ni resultados de negocio separados. Cada sitio que medimos con método es evidencia nueva: registrar resultados, incluidos los nulos.
