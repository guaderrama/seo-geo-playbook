# SEO técnico: lista de control

Para sitios estáticos (HTML en Cloudflare Pages, Netlify, Vercel) y adaptable a WordPress o Shopify. Requisito de partida para las funciones de IA de Google: la página debe estar **indexada y ser elegible para mostrarse con snippet**. [Seguro: guía de IA de Google]

## Indexación
- Un dominio canónico (con o sin www, https) y redirección 301 del otro.
- `<link rel="canonical">` absoluto en cada página.
- `sitemap.xml` con solo URLs 200, indexables y con `lastmod` real; declarado en `robots.txt` y enviado a Google Search Console y Bing Webmaster Tools. El sitemap ayuda a descubrir; no fuerza indexación.
- IndexNow (Bing, Yandex y otros) para avisar cambios.
- Vista previa o staging siempre con `noindex` (cabecera `X-Robots-Tag` + meta robots), fuera del sitemap y, si se puede, con contraseña. Quitarlo solo al lanzar.
- 404 real (código 404, no 200). Nada de "soft 404".
- `nosnippet`, `max-snippet` y `data-nosnippet` también limitan lo que Google puede usar en sus funciones de IA: no ponerlos por accidente.

## Contenido en el HTML inicial
- Título único (orientativo: 50-60 caracteres), meta descripción (120-160), un solo H1.
- Texto, enlaces y JSON-LD en el HTML que entrega el servidor. Los crawlers de IA (OAI-SearchBot, Claude-SearchBot, PerplexityBot) en general no ejecutan JavaScript; Googlebot sí, con retraso. [Probable]
- Compara HTML crudo (`curl`) contra la página renderizada: texto, precios, tablas, enlaces, alt, acordeones, schema, canonical. Usa `scripts/revisar_pagina.py`.
- Preferir SSG/SSR/prerender. Las animaciones (intros, 3D) van encima de un HTML que ya tiene el contenido.
- **Ningún dato crítico solo dentro de una imagen o solo en JSON-LD.** Debe existir como texto visible. [Probable: experimentos de metadatos de imagen y de schema]

## Idiomas
- Una URL por idioma (`/` y `/en/`, por ejemplo). Nada de cambiar idioma con JavaScript sobre la misma URL.
- `hreflang` recíproco entre versiones (`es-MX`, `en`) más `x-default`. Cada versión con su canonical propio.
- Traducir con intención: el comprador en inglés busca otras frases y tiene otras dudas.

## Rendimiento y experiencia
- Imágenes AVIF/WebP con `srcset`, `width`/`height`; `loading="lazy"` excepto la principal (`fetchpriority="high"`).
- Core Web Vitals: LCP < 2.5 s, INP < 200 ms, CLS < 0.1. Medir con PageSpeed Insights y el reporte de Search Console. [Seguro: umbrales de Google]
- Que se distinga claramente el contenido principal de lo demás.
- Accesibilidad: HTML semántico, contraste, foco visible. También ayuda a agentes de navegador que leen el árbol de accesibilidad.

## URLs
- Cortas, legibles, en el idioma de la página, sin parámetros innecesarios. Los atributos de la URL explican poco de las citas; no hay "estructura mágica". [Probable]
- No cambiar URLs publicadas sin 301.

## Enlazado interno
- Cada página prioritaria recibe al menos un enlace **contextual** (dentro del texto), con ancla descriptiva, además del menú.
- Migas de pan visibles + BreadcrumbList.
- Nada de páginas huérfanas. Revisar el grafo: qué páginas reciben enlaces solo del pie o del menú.

## Imágenes y video
- Fotos y video propios, de calidad: Google los usa en sus funciones de IA. [Seguro: guía de Google]
- `alt` que describe lo que se ve y dónde (no relleno de palabras clave); nombre de archivo descriptivo; leyenda visible cuando aporta contexto.
- Video en una página rastreable, con título y descripción naturales, enlazado desde la página canónica del tema.

## Seguridad editorial (control defensivo)
- Auditar texto oculto (`display:none`, `visibility:hidden`, tamaño cero, mismo color que el fondo) y cualquier frase dirigida a IAs. Algunas IAs leen texto oculto y eso contamina la entidad; también puede venir de un plugin comprometido.
