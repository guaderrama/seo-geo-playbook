# Proceso: diseñar un sitio nuevo con SEO y AEO/GEO desde el inicio

Para cualquier agente que vaya a construir o rehacer un sitio. Hazlo antes de escribir código: cambiar la arquitectura después cuesta redirecciones y posiciones.

## 1. Inventario de hechos (día 1)
Crea `sitios/<sitio>/hechos.md` en el repositorio **privado** del proyecto: nombre, frase canónica, fundación, personas y roles, servicios y qué incluyen, zonas, idiomas, casos con datos autorizados, contacto de negocio, perfiles oficiales. Cada hecho con fuente (quién lo dijo y cuándo). Lo que falte: `[PENDIENTE: ...]`.

## 2. Compradores y preguntas
- ¿Quién compra, en qué idioma busca, desde qué país, qué superficies usa? (Ej.: extranjeros en inglés desde EE.UU. vs. locales en español.)
- Lista las preguntas por familias (`plantillas/panel-prompts.csv`). Corre una línea base en Google y en 2-3 IAs: qué responden, qué fuentes citan, qué les falta.

## 3. Arquitectura de páginas (una por intención)
Plantilla para un negocio de servicios; adáptala:

| Página | Intención | Notas |
|---|---|---|
| Inicio | "¿Quién es X y qué hace?" | Frase canónica visible, servicios, zonas, prueba (casos), contacto. Animaciones encima de un HTML con contenido |
| Servicios (una por servicio real) | "¿Quién hace X en Y? ¿Qué incluye? ¿Cuánto tarda?" | Proceso, alcance, límites, casos relacionados, preguntas frecuentes |
| Casos / proyectos (una por proyecto) | "Ejemplos de X en Y" | Ficha factual (lugar, año, superficie, alcance, materiales), fotos propias, decisión explicada, enlaces a servicio y artículos |
| Nosotros / equipo | "¿Quiénes son? ¿Qué experiencia tienen?" | Una página o sección por persona con rol y credenciales |
| Proceso / cómo trabajamos | "¿Cómo es trabajar con ellos?" | Pasos, tiempos típicos, qué necesita el cliente |
| Zonas (solo si hay contenido real distinto) | "X en [zona]" | Proyectos en esa zona, condiciones propias; nunca plantillas clonadas |
| Blog / guías | Preguntas de investigación y comparación | Cada artículo enlaza a un servicio y a un caso |
| Contacto | Contratar | Formulario con "¿cómo nos conociste?" |

Reglas: URLs cortas y estables en el idioma de la página; migas de pan; cada página prioritaria con enlaces contextuales; nada huérfano.

## 4. Idiomas
Una URL por idioma (`/` y `/en/`), `hreflang` recíproco + `x-default`, canonical propio. Traducción con intención y revisión humana. Si el inglés no está listo, lanzar en un idioma y no publicar páginas a medio traducir.

## 5. Técnica (ver `conocimiento/01-seo-tecnico.md`)
HTML estático o prerenderizado; texto y JSON-LD en el HTML inicial; sitemap, robots.txt (ver `conocimiento/03-bots-ia.md`), canonical, 404 real, Core Web Vitals, imágenes AVIF/WebP. Vista previa con `noindex` hasta que el dueño apruebe el lanzamiento.

## 6. Datos estructurados (ver `conocimiento/04-schema.md`)
Grafo con `@id` estables: Organization (o el subtipo que aplique) en todo el sitio; Person por miembro; WebSite; BreadcrumbList; BlogPosting en artículos; CreativeWork o subtipo en proyectos; Service en servicios. Todo lo marcado, visible.

## 7. Entidad fuera del sitio (ver `09-seo-local.md` y `10-autoridad-externa.md`)
Google Business Profile, Bing Places, Apple Business Connect, redes oficiales con la misma frase canónica, NAP desde el registro canónico, directorios relevantes del gremio.

## 8. Medición desde el día 1 (ver `06-medicion.md`)
Search Console y Bing Webmaster verificados antes del lanzamiento; analítica con evento de contacto; panel de prompts con línea base; pregunta de atribución.

## 9. Lanzamiento
Quitar `noindex` solo con aprobación del dueño; enviar sitemap a Google y Bing; IndexNow; revisar bots en el CDN; `procesos/qa-antes-de-publicar.md`; anotar fecha para re-medir a los 60 días.
