# Proceso: revisión antes de publicar una página o artículo

Esta lista la aplica el revisor SEO/GEO (`revisor/README.md`). El que escribe no se califica a sí mismo: un revisor independiente califica con `revisor/RUBRICA.md` y el dueño recibe la vista previa junto con la hoja de calificación.

## Hechos
- [ ] Toda cifra, fecha, precio, premio y nombre está en el inventario de hechos con fuente.
- [ ] Ninguna frase atribuida a una persona sin su aprobación.
- [ ] Todas las URLs citadas abren y dicen lo que se afirma.
- [ ] No quedan `[PENDIENTE: ...]` (el generador debería bloquear la publicación).

## Contenido
- [ ] Título y H1 con las palabras del comprador.
- [ ] Respuesta clara al inicio; secciones que abren respondiendo.
- [ ] Al menos un caso o dato propio; límites honestos.
- [ ] Autor, fecha de publicación y de actualización visibles.
- [ ] Tono factual, sin publicidad ni adjetivos vacíos. Revisar contra las reglas de estilo del sitio.
- [ ] Enlaces contextuales a un servicio y a un caso; esas páginas enlazan de vuelta.

## Técnica
- [ ] `python3 scripts/revisar_borrador.py <pagina.html> --md <fuente.md> --busqueda "<frase>" --sitio-raiz <carpeta>` sin BLOQUEA (en local), y con `--modo vista-previa` sobre la vista previa. Cubre canonical, un H1, texto en HTML inicial, JSON-LD y FAQ visibles, alt y medidas de imágenes, enlaces internos, búsqueda objetivo, pasajes autocontenidos y frases dirigidas a IAs.
- [ ] Revisor independiente: veredicto LISTO o LISTO CON NOTAS (máximo 3 rondas).
- [ ] Datos clave en texto visible, no solo en imágenes ni en JSON-LD.
- [ ] Imágenes optimizadas, con `alt`, `width`/`height`. Fotos aprobadas por el dueño.
- [ ] `hreflang` si hay versión en otro idioma.
- [ ] Rich Results Test / validator.schema.org sin errores.
- [ ] En vista previa: `noindex` presente. En producción: ausente.

## Después de publicar (la primera hora)
- [ ] `python3 scripts/revisar_borrador.py <URL-real> --modo produccion --sitemap <URL-del-sitemap>`: 200, sin `noindex`, canonical = la URL, en el sitemap, schema válido. Si el agente no tiene red directa, descarga el HTML en vivo (por ejemplo con Firecrawl) y corre el script sobre el archivo.
- [ ] Rich Results Test sin errores.
- [ ] Inspección de URL en Search Console; IndexNow/Bing.
- [ ] Fecha anotada para re-medir a los 60 días.
