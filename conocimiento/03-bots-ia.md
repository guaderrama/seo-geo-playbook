# Bots de IA: quién es quién (verificado 5-dic-2026 en las páginas oficiales de OpenAI, Anthropic y Perplexity)

La regla: **permitir los bots de búsqueda y de usuario** (son los que pueden citarte y traer visitas). **Los de entrenamiento son decisión del dueño** (bloquearlos no te saca de las respuestas con búsqueda).

| Empresa | Bot | Para qué | ¿Respeta robots.txt? |
|---|---|---|---|
| OpenAI | OAI-SearchBot | Búsqueda de ChatGPT (citas) | Sí. OpenAI recomienda permitirlo |
| OpenAI | ChatGPT-User | Visita una página cuando un usuario lo pide | Puede no aplicar |
| OpenAI | GPTBot | Entrenamiento | Sí |
| OpenAI | OAI-AdsBot | Revisa páginas enviadas como anuncios | No lo dice |
| Anthropic | Claude-SearchBot | Búsqueda de Claude | Sí |
| Anthropic | Claude-User | Visita a pedido del usuario | Sí |
| Anthropic | ClaudeBot | Entrenamiento | Sí (soporta Crawl-delay) |
| Perplexity | PerplexityBot | Búsqueda y enlaces en Perplexity | Sí (según su doc) |
| Perplexity | Perplexity-User | Visita a pedido del usuario | En general no (lo pidió un usuario) |
| Google | Googlebot | Búsqueda, AI Overviews y AI Mode | Sí |
| Google | Google-Extended | Token de control para entrenamiento/grounding de Gemini, no es un crawler. Bloquearlo NO te saca de AI Overviews | Sí |
| Apple | Applebot-Extended | Token de control de entrenamiento | Sí |
| Microsoft | Bingbot | Bing y Copilot | Sí |

Obsoletos que no deben aparecer: `Claude-Web`, `anthropic-ai`.

## Errores comunes
- Los grupos de `robots.txt` no heredan de `User-agent: *`: si das a un bot su propio grupo con `Allow: /`, deja de respetar los `Disallow` generales.
- Bloquear bots en el CDN/WAF (Cloudflare tiene opciones de "bloquear bots de IA") sin revisar: puede bloquear también los de búsqueda. Revisar la configuración de bots de Cloudflare al lanzar.
- Contenido solo en JavaScript: los crawlers de IA no lo ven.

## Configuración recomendada por defecto
- Permitir: Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User.
- Decidir con el dueño: GPTBot, ClaudeBot, Google-Extended, Applebot-Extended (entrenamiento). Bloquearlos no saca al sitio de las respuestas con búsqueda. Ojo con Google-Extended: también controla el uso para *grounding* en Gemini, y en un estudio los medios que lo bloqueaban no fueron citados por Gemini (correlación). Por defecto, permitirlo.
- Revisar que el CDN/WAF no bloquee a los de búsqueda (Cloudflare permite bloquear "bots de IA" en bloque).
- Search Console: el ajuste de IA generativa de la propiedad debe estar en "Include" salvo decisión contraria.

Fuentes: ver `fuentes.md`.
