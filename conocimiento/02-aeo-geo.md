# AEO/GEO: que buscadores e IAs encuentren, entiendan y citen el sitio

Base: `00-principios.md` y `08-evidencia.md`. Aquí está la aplicación.

## 1. Arquitectura: una página por intención real

- Mapea las **familias de preguntas** del comprador (ver `plantillas/panel-prompts.csv`): definición, problema, proceso, costos y tiempos, comparación, alternativas, recomendación ("¿a quién contrato?"), local, confianza/reputación, después de la compra.
- Cada intención importante tiene **una** página que la responde mejor que nadie. Las subpreguntas (lo que la IA buscará en *fan-out*) se responden **dentro** de esa página, en secciones.
- **No** crear una página por cada variación de la consulta: Google lo trata como abuso de contenido escalado. [Seguro: guía de IA de Google]
- Antes de crear una página, revisa en Search Console si ya hay una URL que aparece para esa consulta: mejora, consolida o crea, en ese orden.
- Prioriza páginas existentes que "casi" aparecen sobre páginas nuevas.

## 2. Cómo se ve una página citable

1. **Título y H1 con las palabras del comprador**, no con la jerga del negocio.
2. **Respuesta breve al inicio** (2-4 frases): qué es, para quién, alcance y condición. Se entiende sin leer lo demás. Es útil para claridad; su efecto en citas es hipótesis, no regla. [Probable]
3. **Secciones con encabezados descriptivos** (pueden ser preguntas). Cada sección abre respondiendo y luego desarrolla.
4. **Datos concretos y fechados**: rangos, tiempos, medidas, materiales, lugares, en tablas o listas cuando ayudan a leer. Cada cifra con fuente.
5. **Experiencia propia**: al menos un caso real con nombre, lugar y decisión explicada. Es lo que una IA no puede sacar de otro lado.
6. **Límites honestos**: para quién no es, qué no incluye, cuándo no conviene. Aumenta confianza y precisión de la respuesta de la IA.
7. **Autor real con rol**, fecha de publicación y de actualización visibles.
8. **Fuentes primarias enlazadas** (reglamento, dependencia, fabricante, estudio).
9. **Preguntas frecuentes visibles** si hay dudas cortas reales (ya no dan resultado enriquecido en Google desde el 7-may-2026, pero sirven a lectores e IAs).
10. **Enlaces internos contextuales** hacia el servicio y los casos relacionados, con texto de ancla descriptivo.

Tono: factual, seguro, sin publicidad ni adjetivos vacíos. El tono promocional y el storytelling empeoraron resultados en experimentos.

## 3. Pasajes autocontenidos

Escribe párrafos que se entiendan sacados de la página: sujeto explícito (no "esto", "nosotros"), dato, condición y, si aplica, fecha. Ejemplo:

> Mal: "Nosotros lo hacemos en unos meses."
> Bien: "En Baja California Sur, una casa de 200 m² tarda entre X y Y meses en obra, según [fuente o experiencia del estudio, año]."

No hace falta "trocear" el contenido en piezas mínimas: Google dice que entiende páginas con varios temas. [Seguro: guía de Google]

## 4. Entidad

- **Frase canónica** (quién es, qué hace, para quién, dónde, desde cuándo) idéntica en el sitio, Google Business Profile, redes, directorios y `llms.txt`.
- **Personas reales** con página propia, rol y credenciales (Person en JSON-LD, enlazada a la organización con `@id` estable).
- `sameAs` solo a perfiles oficiales verificados.
- **Corroboración externa** con hechos verificables (publicaciones de proyectos, gremio, prensa local, directorios relevantes). Ver `10-autoridad-externa.md`.

## 5. Método *source-gap* (antes de invertir fuera del sitio)

1. Panel de 20-36 preguntas reales por familias, en cada idioma del mercado.
2. Corre cada pregunta varias veces en cada superficie que usan los compradores. Guarda respuesta cruda, marcas mencionadas y URLs citadas, con fecha.
3. Lista los dominios externos que se repiten. Esas son las fuentes que la IA usa en ese nicho.
4. Decide dónde estar solo si la fuente es recurrente, relevante y obtenible de forma legítima.

## 6. Mitos que no hace falta seguir (Google, guía oficial, verificada 5-dic-2026)

- Archivos especiales para IA (`llms.txt`, espejos en Markdown) o marcado "para IA". Google no los usa. `llms.txt` puede mantenerse como resumen barato para otros motores, sin prometer nada.
- "Chunking": partir el contenido en trozos para la IA.
- Reescribir el contenido "para IA" o perseguir cada sinónimo de cola larga.
- Buscar menciones inauténticas.
- Obsesionarse con el schema (sí sirve para resultados enriquecidos y para describir la entidad).

## 7. Por superficie (lo que cambia)

| Superficie | Qué la alimenta | Énfasis |
|---|---|---|
| Google (AIO, AI Mode) | Índice y ranking de Google, Google Business Profile | SEO completo, contenido no-commodity, imágenes y video propios, perfil de negocio |
| ChatGPT | Su búsqueda (OAI-SearchBot) y fuentes de terceros | Permitir OAI-SearchBot; fuentes externas que hablan de la marca; referencias llegan con `utm_source=chatgpt.com` |
| Copilot | Índice de Bing | Bing Webmaster Tools, sitemap, IndexNow |
| Gemini | Google | Igual que Google |
| Perplexity | Su índice (PerplexityBot) | Permitir el bot; fuentes creíbles y frescas |
| Claude | Su búsqueda (Claude-SearchBot) | Permitir el bot; terceros pesan mucho |

Prioriza por los compradores reales del sitio, no por cobertura total.
