# Revisor SEO/GEO: nada se le enseña al dueño sin pasar por aquí

Todo artículo o página nueva de un sitio de Ivan Guaderrama (blogs, páginas de servicio, landings) pasa por este revisor **antes** de que el dueño lo vea. No importa qué agente lo escribió (Claude, Codex, Grok Bot u otro): el que escribe no se califica a sí mismo.

El revisor no promete posiciones ni citas en IAs. Comprueba que la pieza cumple las reglas de este playbook y que es la mejor respuesta que el sitio puede dar a esa búsqueda con los hechos que tiene.

## Piezas

| Archivo | Para qué |
|---|---|
| `RUBRICA.md` | Bloqueos y criterios 0/1/2, y cómo sale el veredicto (LISTO / LISTO CON NOTAS / NO LISTO). |
| `AGENTE-REVISOR.md` | Instrucciones del revisor independiente. Se le pasan a un subagente o a otra sesión. |
| `HOJA-DE-CALIFICACION.md` | Plantilla de la hoja que recibe el dueño junto con la vista previa. |
| `calibracion/` | Ejemplos de pasajes bien y mal calificados, para que distintos revisores califiquen igual. |
| `../scripts/revisar_borrador.py` | La parte medible: lee el HTML y marca BLOQUEA / AVISA / OK. Solo biblioteca estándar. |
| `../.claude/skills/revisor-seo-geo/` y `../.claude/agents/revisor-seo-geo.md` | Atajos para Claude Code: el skill dice cómo correr el ciclo y el agente es el revisor. |

## El ciclo

1. **Escritor.** Escribe el borrador en una rama `borrador-<slug>` (nunca en la rama de producción) con su ficha: búsqueda objetivo, hechos usados y su fuente en `sitios/<sitio>/hechos.md` o en el expediente privado del sitio.
2. **Chequeo medible.** Arma la página en local y corre:
   ```bash
   python3 scripts/revisar_borrador.py <pagina.html> --md <fuente.md> --busqueda "<búsqueda objetivo>" --sitio-raiz <carpeta-del-sitio>
   ```
   Lo que salga en BLOQUEA se corrige antes de seguir.
3. **Revisor independiente.** Otro agente, sin la conversación del escritor, lee `AGENTE-REVISOR.md`, `RUBRICA.md`, el expediente del sitio, la salida del script y la competencia de la búsqueda objetivo. Califica cada criterio con su evidencia y entrega **correcciones exactas** (texto de reemplazo, línea por línea). Nunca agrega hechos: lo que necesita un dato lo marca `[PENDIENTE: qué falta]`.
4. **Corrección.** El escritor aplica las correcciones y vuelve al paso 2. **Máximo 3 rondas.** Si a la tercera sigue NO LISTO, la pieza se entrega marcada "no listo" con lo que falta (casi siempre un dato o una foto que solo el dueño tiene).
5. **Vista previa.** Se publica en vista previa con `noindex` y se corre el script con `--modo vista-previa`. El dueño recibe **la vista previa y la hoja de calificación juntas**. Antes de este paso no se le enseña nada.
6. **Publicación.** Solo con el sí del dueño.
7. **Verificación en vivo** (la primera hora después de publicar): `--modo produccion` sobre la URL real (o su HTML descargado) y `--sitemap` con el sitemap real; Rich Results Test; inspección de URL en Search Console; IndexNow/Bing. Si algo bloquea, se avisa y se corrige de inmediato. Se agenda la re-medición a 60 días (`procesos/medir-visibilidad-ia.md`).

## Qué usa el revisor como verdad

1. Las reglas de este repo (`conocimiento/`, `procesos/`) y el expediente del sitio (`sitios/<sitio>/` o el privado del proyecto).
2. Fuentes primarias cuando una regla puede haber cambiado: Google Search Central, schema.org, Bing Webmaster. `conocimiento/fuentes.md` dice cuándo se verificó cada cosa; si pasaron más de 90 días, se vuelve a verificar.
3. El radar semanal más reciente del equipo, si el agente tiene acceso. Lo nuevo del radar entra como [Probable] hasta verificarlo en la fuente primaria.
4. Mediciones: el script, la SERP de la búsqueda objetivo, PageSpeed Insights o Lighthouse si se pueden correr. Lo que no se pudo medir se escribe "no medido", nunca se supone.

## Costos

Algunas herramientas gastan créditos. Por pieza, lo mínimo: una búsqueda de la SERP (Firecrawl: 2 créditos) y una descarga del HTML en vivo después de publicar (Firecrawl: 1 crédito). Cualquier otra herramienta medida (Apify, APIs de pago) se cotiza antes y se pide permiso.

## Lo que no hace

- No inventa datos, citas ni enlaces para "subir la calificación".
- No da un puntaje de visibilidad en IA ni un número compuesto. Las pruebas de cita reales solo existen después de publicar y se miden con el panel de `medir-visibilidad-ia.md`, con varias corridas.
- No publica. Publicar es del dueño.
