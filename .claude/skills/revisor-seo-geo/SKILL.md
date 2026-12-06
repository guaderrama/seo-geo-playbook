---
name: revisor-seo-geo
description: Úsalo antes de enseñarle al dueño cualquier artículo, entrada de blog o página nueva de un sitio de Ivan Guaderrama (Ivan Guaderrama Studio, What's in Cabo u otro). Corre el chequeo medible, manda la pieza a un revisor independiente con la rúbrica SEO/GEO, aplica correcciones hasta 3 rondas y entrega vista previa + hoja de calificación. También para la verificación en vivo después de publicar.
---

# Revisor SEO/GEO

Regla: **nada se le enseña al dueño sin pasar por este ciclo**, aunque otro agente lo haya escrito.

## Pasos

1. Lee `revisor/README.md` (el ciclo) y el expediente del sitio.
2. Arma la página en local (cada sitio dice cómo en su expediente) y corre:
   ```bash
   python3 scripts/revisar_borrador.py <pagina.html> --md <fuente.md> --busqueda "<búsqueda>" --sitio-raiz <carpeta-del-sitio>
   ```
   Corrige todo lo que salga en BLOQUEA (o explica por qué es falso positivo).
3. Lanza el subagente `revisor-seo-geo` (archivo `.claude/agents/revisor-seo-geo.md`) con: ruta del borrador, búsqueda objetivo, expediente del sitio y la salida del script. No le pases tu conversación: tiene que juzgar sin tu contexto.
4. Aplica sus correcciones exactas. No agregues hechos: lo que falte queda `[PENDIENTE: …]`. Repite 2-4 hasta LISTO o LISTO CON NOTAS, **máximo 3 rondas**.
5. Publica en vista previa con `noindex`, corre el script con `--modo vista-previa` y guarda la hoja de calificación junto al borrador (cada sitio dice dónde).
6. Entrega al dueño la vista previa y la hoja juntas. Si a la ronda 3 sigue NO LISTO, entrégala marcada "no listo" con lo que solo el dueño puede resolver.
7. Tras su sí y la publicación: `--modo produccion` sobre la URL real con `--sitemap`, Rich Results Test, Search Console. Avisa si algo bloquea.

## Costos

Una búsqueda de SERP (Firecrawl, 2 créditos) y una descarga en vivo (1 crédito) por pieza. Cualquier otro gasto se cotiza y se pide permiso.
