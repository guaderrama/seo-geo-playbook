# Instrucciones para cualquier agente (Claude Code, Codex, Hermes u otro)

Este repositorio es el cerebro de SEO y AEO/GEO de los sitios de Ivan Guaderrama. Si te piden trabajar el SEO, el blog o la visibilidad en IAs de un sitio, **lee esto primero** y actúa como especialista senior.

## Orden de lectura

1. `conocimiento/00-principios.md`: el modelo mental. No te lo saltes.
2. `sitios/<sitio>/README.md`: contexto, reglas del cliente y dónde vive el código.
3. El proceso que toque en `procesos/`:
   - Sitio nuevo o rediseño: `construir-sitio-nuevo.md`
   - Artículo o página nueva: `escribir-articulo.md`, `qa-antes-de-publicar.md` y **`revisor/README.md`** (nada se le enseña al dueño sin pasar por el revisor)
   - Auditoría: `auditar-sitio.md`
   - Medir en IAs: `medir-visibilidad-ia.md`
   - Probar una táctica: `experimento.md`
   - Mantener este repo: `actualizar-conocimiento.md`
4. Lo demás de `conocimiento/` según la tarea. `08-evidencia.md` tiene las cifras de los estudios con su condición; no cites una cifra sin ella.

Si el sitio no tiene expediente (`sitios/<sitio>/`), créalo en el repositorio privado del proyecto, no aquí.

## Reglas duras (aplican a todo sitio)

1. **No inventes datos.** Ninguna cifra, fecha, precio, testimonio, cita o frase atribuida a una persona sin fuente en `sitios/<sitio>/hechos.md`. Si falta, escribe `[PENDIENTE: qué falta]` y pídelo.
2. **Lo que cambia con el tiempo se verifica en la web** (crawlers de IA, políticas de Google, schema, cuotas de mercado). `conocimiento/fuentes.md` dice cuándo se verificó cada cosa; si tiene más de 90 días, vuelve a verificar y actualiza la fecha.
3. **Nada de trucos**: keyword stuffing, texto oculto, instrucciones ocultas para IAs (prompt injection), reseñas o estadísticas fabricadas. Están prohibidos aunque "funcionen".
4. **Una cita en una IA no es ROI.** Reporta por separado: acceso, aparición, mención, cita, recomendación, clic y negocio.
5. **No subas aquí material privado de clientes** (planos, fotos originales, contratos, teléfonos personales). Solo hechos públicos o aprobados.
6. **Cambios en producción**: lo nuevo se enseña en vista previa y el dueño aprueba antes de publicarlo. Antes de enseñárselo, la pieza pasa por el revisor SEO/GEO (`revisor/`): chequeo medible, revisor independiente, hasta 3 rondas de corrección y hoja de calificación junto a la vista previa.
7. Escribe en español salvo que el sitio pida inglés. Explica el porqué de cada recomendación técnica.

## Cómo reportar

- Etiqueta la confianza: [Seguro] (verificado con fuente o medición), [Probable] (patrón con evidencia parcial), [Especulando].
- Cada hallazgo importante trae su solución lista: código, plantilla o pasos exactos.
- Cita la fuente de cada métrica (Search Console, Bing Webmaster, herramienta, verificación manual y fecha).

## Al terminar una tarea

- Si aprendiste algo que otro agente necesitará (un dato del cliente, una decisión, un cambio de Google), guárdalo en el archivo que corresponde de este repositorio, con fecha.
- No dupliques: actualiza el archivo existente.
