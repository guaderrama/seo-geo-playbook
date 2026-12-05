# Medición: qué mirar, dónde y cómo no engañarse

## Indicadores (y lo que NO significan)

| Indicador | Qué significa | Qué no significa |
|---|---|---|
| Acceso del crawler | Un bot pidió una ruta y obtuvo cierta respuesta | Que la página esté indexada, citada o haya vendido |
| Impresión en IA de Google | La página apareció enlazada en un AI Overview o AI Mode | Impresiones en ChatGPT, clics o ventas |
| Mención | La marca aparece en una respuesta capturada | Enlace, recomendación favorable o exposición total |
| Cita | La respuesta enlaza el dominio o la URL | Clic humano o recomendación de compra |
| Recomendación | La IA sugiere contratar o elegir a la marca | Que lo haga siempre |
| Exactitud | Los datos de la marca en la respuesta son correctos | Que el modelo responda igual mañana |
| Share of voice | Participación según una fórmula y un conjunto de preguntas definidos | Cuota de mercado |
| Sesiones referidas | Visitas con referencia atribuible (chatgpt.com, perplexity.ai...) | Todas las visitas influidas por IA |
| Leads y ventas | Evento comercial registrado | Causalidad automática de un cambio SEO |

## Fuentes de datos

| Fuente | Qué observa | Notas (verificado 5-dic-2026) |
|---|---|---|
| Google Search Console, reporte de IA generativa | Impresiones de AI Overviews y AI Mode por página, país, dispositivo y fecha; desde dic-2026 también clics y CTR | Disponible en todo el mundo desde ago-2026; sitios con pocas impresiones pueden no verlo |
| Search Console Insights | Grupos de consultas que llevan a la propiedad en funciones de IA, con *impression share* en rangos de 20 % | Solo grupos con más de 100 impresiones |
| Search Console, ajuste "Search generative AI" | Incluir o excluir la propiedad de funciones generativas | Revisar que esté en "Include" |
| Search Console, propiedades sociales y grupos | Rendimiento de YouTube, Instagram, TikTok y X en funciones de IA; vista unificada | Requiere verificar esas propiedades |
| Bing Webmaster Tools, AI Performance | Citas en Copilot, resúmenes de Bing y socios: total, páginas citadas, consultas de *grounding*, intención, temas, *citation share* | No muestra clics; muestreado |
| Analítica (GA4, Cloudflare Web Analytics) | Visitas con referencia de IAs | ChatGPT etiqueta `utm_source=chatgpt.com` |
| Logs / Cloudflare AI Crawl Control | Visitas de bots y errores | Acceso ≠ audiencia humana |
| Panel de prompts propio | Aparición, mención, cita, recomendación, exactitud por superficie, idioma y fecha | Ver `procesos/medir-visibilidad-ia.md` |
| "¿Cómo nos conociste?" | Atribución declarada (incluye "me lo recomendó ChatGPT") | Pregunta abierta en formulario y llamada, guardada en el CRM |

## Reglas
- **Línea base antes de cambiar nada.** Re-medir a los 60 días y comparar contra páginas o grupos no tocados cuando se pueda.
- **Nunca una sola corrida.** 3 repeticiones por pregunta y superficie es exploración; para afirmar estabilidad, más corridas en 2-4 semanas. Las repeticiones no son observaciones independientes.
- **Guardar los nulos y los fallos** (la IA no buscó, no hubo AIO, error) aparte de "0 menciones".
- **Superficies separadas**: API, interfaz web, AI Mode y AI Overview no son lo mismo. Español-México e inglés-EE.UU. tampoco.
- **Sin score compuesto.** Reportar cada métrica con su denominador (n de N).
- **Por consulta, no solo promedio**: ganancia media, peor caso y % de consultas que no empeoraron. Una mejora promedio puede ocultar daños.
- **Comparar contra control y contra el crecimiento de la plataforma**: si ChatGPT crece 2x, duplicar sus visitas no es mérito propio.
- **Plazos**: dependen de la cadencia de la fuente que gana (un foro activo: semanas; una publicación anual: un año). Tres meses no bastan para declarar éxito.
- **Concentración de fuentes y conexiones materiales**: reportar si unas pocas fuentes dominan y si alguna tiene relación pagada con la marca.
