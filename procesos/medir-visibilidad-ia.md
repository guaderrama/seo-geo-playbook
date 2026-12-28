# Proceso: medir visibilidad en IAs

1. **Panel**: 20-36 preguntas del sitio (`sitios/<sitio>/panel-prompts.csv`, basado en `plantillas/panel-prompts.csv`), repartidas por familias y etapas, con marca y sin marca, en cada idioma del mercado. Congelarlo; las preguntas nuevas van a un panel exploratorio aparte.
2. **Superficies**: solo las que usan los compradores reales (por ejemplo ChatGPT con búsqueda, Google AI Mode/AI Overviews, Gemini, Copilot, Perplexity, Claude). Interfaz web y API son superficies distintas.
3. **Corridas**: mínimo 3 por pregunta × superficie × idioma, en sesión limpia, desde el país del comprador. Más corridas y 2-4 semanas para afirmar estabilidad.
4. **Registro** en `sitios/<sitio>/mediciones/AAAA-MM-DD.csv`: fecha y hora, superficie y modo, país, idioma, id de pregunta y versión, corrida, estado (ok / no buscó / sin AIO / error), ¿mencionó la marca?, ¿citó URL propia? (cuál), ¿citó a un tercero que habla de la marca?, ¿recomendó?, a quién recomendó, por qué no a nosotros (etiqueta del paso 5), posición, sentimiento con fragmento, exactitud contra `hechos.md`, competidores mencionados, dominios citados, respuesta cruda.
5. **Por qué perdimos**: en cada respuesta que no nos recomiende, anotar a quién recomendó y una etiqueta:
   - `terreno libre`: no nombra a nadie.
   - `no aparecemos`: elige a otro y no nos nombra ni nos cita.
   - `citados pero no elegidos`: cita una URL nuestra y elige a otro.
   - `nombrados pero no elegidos`: nos nombra y elige a otro.
   - `datos errados`: lo que dice de nosotros no cuadra con `hechos.md`.

   Si una empresa que no seguimos aparece en 2 o más respuestas de la medición, sumarla a `sitios/<sitio>/competidores.md`.
6. **Resumen** por superficie con denominador (n de N): aparición, mención, cita propia, recomendación, exactitud; dominios externos más citados (*source-gap*); errores sobre la marca para corregir; conteo por etiqueta de por qué perdimos. Sin score compuesto. Los dominios más citados son la lista de contacto (`conocimiento/10-autoridad-externa.md`).
7. **Qué funcionó**: cada cambio publicado se anota en `sitios/<sitio>/cambios.csv` con fecha, URL, qué cambió, qué se esperaba e ids de las preguntas que debería mover. Antes de cambiar, dos mediciones completas sin tocar nada, para saber cuánto varía sola la medición; una diferencia que no la supere no se atribuye al cambio. Medir de 2 a 4 semanas después de publicar y anotar el resultado en la misma fila; la re-medición de 60 días (paso 9) sigue en pie.
8. **Complementar** con Search Console (reporte de IA generativa, Insights por grupos de consultas), Bing AI Performance, analítica por referencia y la pregunta "¿cómo nos conociste?".
9. **Repetir** cada 60 días o después de un cambio grande; comparar contra la línea base y, si hay, contra páginas control.
