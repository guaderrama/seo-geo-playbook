# Datos estructurados (JSON-LD)

Para qué sirven hoy: desambiguar la entidad (quién eres, qué haces, dónde) y ser elegible para resultados enriquecidos de Google. No hay schema especial para IA (Google, doc de funciones de IA). [Seguro]

## Qué usar
| Página | Tipos |
|---|---|
| Inicio | Organization/ProfessionalService (+ HomeAndConstructionBusiness si aplica) con `@id` fijo, `founder`, `areaServed`, `sameAs`, `logo` |
| Persona del equipo | Person con `jobTitle`, `worksFor` → `@id` de la organización |
| Proyecto | CreativeWork (o subtipo) con `creator`, `locationCreated`, `dateCreated` + BreadcrumbList |
| Artículo | BlogPosting con `author` (Person), `publisher` (`@id`), `datePublished`, `dateModified`, `image`, `inLanguage` + BreadcrumbList |
| Índice del blog | Blog con `blogPost` |
| Negocio local | LocalBusiness solo si hay dirección física pública; si no, `areaServed` sin dirección |

## Cambios recientes a tener presentes
- **FAQ**: Google dejó de mostrar resultados enriquecidos de FAQ el 7 de mayo de 2026 para todos los sitios y retiró su documentación en junio de 2026. El marcado FAQPage puede quedarse (no daña), pero no da nada visible en Google. Las preguntas visibles en la página siguen siendo útiles para lectores e IAs. [Seguro: registro de cambios de Google Search Central]
- **HowTo**: sin resultados enriquecidos desde 2023.

## Lo que dice la evidencia
- Schema no garantiza que una IA recupere o cite un hecho; un estudio de Ahrefs con 1,885 páginas no encontró mejora clara en ChatGPT ni AI Mode. Páginas sin marcado también se citan. [Probable]
- Se usa para: identidad de la entidad (Organization, Person, `sameAs`), migas, artículos, resultados enriquecidos que Google aún muestra (ver la galería de datos estructurados de Google).
- **Ningún hecho comercial solo en JSON-LD**: tiene que estar también en texto visible.

## Reglas
- Solo marcar lo que está visible en la página.
- Un `@id` por entidad y reutilizarlo en todo el sitio.
- Validar con el Rich Results Test y validator.schema.org.
- Plantillas en `plantillas/jsonld/`.
