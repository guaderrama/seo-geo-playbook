# Proceso: medir visibilidad en IAs

1. **Panel**: 20-36 preguntas del sitio (`sitios/<sitio>/panel-prompts.csv`, basado en `plantillas/panel-prompts.csv`), repartidas por familias y etapas, con marca y sin marca, en cada idioma del mercado. Congelarlo; las preguntas nuevas van a un panel exploratorio aparte.
2. **Superficies**: solo las que usan los compradores reales (por ejemplo ChatGPT con búsqueda, Google AI Mode/AI Overviews, Gemini, Copilot, Perplexity, Claude). Interfaz web y API son superficies distintas.
3. **Corridas**: mínimo 3 por pregunta × superficie × idioma, en sesión limpia, desde el país del comprador. Más corridas y 2-4 semanas para afirmar estabilidad.
4. **Registro** en `sitios/<sitio>/mediciones/AAAA-MM-DD.csv`: fecha y hora, superficie y modo, país, idioma, id de pregunta y versión, corrida, estado (ok / no buscó / sin AIO / error), ¿mencionó la marca?, ¿citó URL propia? (cuál), ¿citó a un tercero que habla de la marca?, ¿recomendó?, posición, sentimiento con fragmento, exactitud contra `hechos.md`, competidores mencionados, dominios citados, respuesta cruda.
5. **Resumen** por superficie con denominador (n de N): aparición, mención, cita propia, recomendación, exactitud; dominios externos más citados (*source-gap*); errores sobre la marca para corregir. Sin score compuesto.
6. **Complementar** con Search Console (reporte de IA generativa, Insights por grupos de consultas), Bing AI Performance, analítica por referencia y la pregunta "¿cómo nos conociste?".
7. **Repetir** cada 60 días o después de un cambio grande; comparar contra la línea base y, si hay, contra páginas control.
