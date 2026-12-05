# Herramientas

Regla: las herramientas generan candidatos; un humano o agente verifica cada hallazgo. Ninguna tiene un "AI readiness score" con validez demostrada. Los precios cambian: verificar en la web antes de recomendar (última revisión de precios del archivo de investigación: ago-sep 2026).

## Gratis y primero
- **Google Search Console**: indexación, rendimiento, reporte de IA generativa, Insights.
- **Bing Webmaster Tools**: indexación, IndexNow, AI Performance.
- **Analítica**: GA4 o Cloudflare Web Analytics; eventos de contacto.
- **PageSpeed Insights** y **Rich Results Test** / **validator.schema.org**.
- **`scripts/revisar_pagina.py`** de este repo: qué ve un crawler sin JavaScript.
- **Hoja propia** para el panel de prompts (ver plantilla).

## SEO de pago (cuando haya presupuesto)
- **Ahrefs** o **Semrush**: palabras clave, competidores, enlaces, *link intersect*. Ambos tienen módulos de visibilidad en IA (Brand Radar en Ahrefs, varios sistemas en Semrush) con cuotas aparte: leer qué cuenta cada uno.
- **Screaming Frog**: rastreo y extracción personalizada.
- **Hunter**: contactos verificados para outreach.

## Monitores de visibilidad en IA
Shortlist de la investigación (sin ganador de precisión demostrado): **Otterly** (económico, diario, varios clientes), **LLMrefs** (piloto barato; aclarar cuotas y método), **Peec** (operación de 5-10 clientes). **Profound** y **Scrunch** para servicios de mayor precio. Ninguno publica cuántas muestras independientes toma por prompt, motor, país y día.

Antes de pagar: prueba comparativa con las mismas preguntas, exportación cruda, historial, repetibilidad, modelos y países cubiertos, API, precio por prompt y contraste manual de una muestra.

## Para agentes
- Firecrawl o similar para leer páginas y SERPs.
- Conectores de Search Console / analítica cuando existan; si no, exportaciones CSV.
