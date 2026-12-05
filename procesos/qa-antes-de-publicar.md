# Proceso: revisión antes de publicar una página o artículo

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
- [ ] `python3 scripts/revisar_pagina.py <url-de-vista-previa>`: HTTP 200, canonical correcto, un H1, texto en HTML inicial, JSON-LD válido, sin texto oculto ni frases dirigidas a IAs.
- [ ] Datos clave en texto visible, no solo en imágenes ni en JSON-LD.
- [ ] Imágenes optimizadas, con `alt`, `width`/`height`. Fotos aprobadas por el dueño.
- [ ] `hreflang` si hay versión en otro idioma.
- [ ] Rich Results Test / validator.schema.org sin errores.
- [ ] En vista previa: `noindex` presente. En producción: ausente.

## Después de publicar
- [ ] Sitemap actualizado; inspección de URL en Search Console; IndexNow/Bing.
- [ ] Fecha anotada para re-medir a los 60 días.
