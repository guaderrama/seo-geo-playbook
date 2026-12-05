# Proceso: escribir un artículo de blog

1. **Elegir la pregunta** del calendario del sitio (`sitios/<sitio>/temas-y-calendario.md`). Una pregunta principal por artículo. Antes, revisa en Search Console si ya hay una página que aparece para esa consulta (mejorar > consolidar > crear). Las subpreguntas van dentro del mismo artículo, no en artículos clonados.
2. **Brief** con `plantillas/brief.md`: intención, lector, respuesta corta, hechos disponibles y hechos que faltan.
3. **Fuente original**: entrevista al experto con `plantillas/entrevista-experto.md` si el tema lo pide. Sin experiencia propia, el artículo es commodity.
4. **Revisar hechos** en `sitios/<sitio>/hechos.md`. Todo dato que no esté ahí → `[PENDIENTE: ...]` y lista para pedirle al cliente.
5. **Mirar qué ya existe**: buscar la pregunta en Google y en 2-3 IAs; anotar qué fuentes aparecen y qué les falta (datos locales, experiencia real). El artículo debe aportar lo que falta, no repetir.
6. **Escribir** con `plantillas/articulo.md`: respuesta corta, H2 en forma de pregunta, un caso real, datos en tabla, FAQ, fuentes. Seguir `conocimiento/05-contenido-y-eeat.md`.
7. **Enlazar**: al menos un proyecto y un servicio del sitio; desde esas páginas, de vuelta al artículo cuando se publique.
8. **Generar y revisar en vista previa** (con el generador del sitio, en una rama de vista previa).
9. **QA** con `procesos/qa-antes-de-publicar.md`.
10. **Aprobación**: el cliente valida datos; el dueño (Ivan) aprueba diseño e imágenes. Ninguna foto nueva sin que Ivan la vea.
11. **Publicar** (cambiar `estado: publicado`), pedir indexación en Search Console y Bing (o IndexNow), y anotar la fecha para medir a los 60 días.
12. **Versión en inglés** cuando aplique: adaptar intención y frases de búsqueda, no traducir literal; enlazar con hreflang.
