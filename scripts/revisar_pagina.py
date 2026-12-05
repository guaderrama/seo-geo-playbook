#!/usr/bin/env python3
"""Revisa qué ve un crawler (sin JavaScript) en una página.

Uso: python3 scripts/revisar_pagina.py https://ejemplo.com/pagina
Por qué: los crawlers de IA (OAI-SearchBot, Claude-SearchBot, PerplexityBot) no ejecutan JavaScript.
Si el texto o el JSON-LD no están en el HTML inicial, para ellos no existen.
Solo biblioteca estándar.
"""
import json, re, sys, urllib.request

AGENTES = {
    "navegador": "Mozilla/5.0",
    "OAI-SearchBot": "Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)",
    "Claude-SearchBot": "Mozilla/5.0 (compatible; Claude-SearchBot/1.0; +https://www.anthropic.com)",
    "PerplexityBot": "Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
    "Googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
}

def traer(url, ua):
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), ""

def main(url):
    for nombre, ua in AGENTES.items():
        estado, cab, html = traer(url, ua)
        print(f"{nombre:18} HTTP {estado}  bytes {len(html)}")
    estado, cab, html = traer(url, AGENTES["navegador"])
    texto = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    g = lambda p: (re.search(p, html, re.S | re.I) or [None, None])[1]
    print("\nX-Robots-Tag:", cab.get("X-Robots-Tag") or cab.get("x-robots-tag") or "(no)")
    print("meta robots:", g(r'<meta name="robots" content="([^"]*)"') or "(no)")
    print("title:", g(r"<title>(.*?)</title>"))
    print("canonical:", g(r'<link rel="canonical" href="([^"]*)"'))
    print("H1:", re.sub(r"<[^>]+>", "", g(r"<h1[^>]*>(.*?)</h1>") or "(sin H1)"))
    print("palabras de texto en HTML inicial:", len(texto.split()))
    ocultos = re.findall(r'style="[^"]*(?:display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0)[^"]*"', html, re.I)
    print("elementos con estilo oculto en línea:", len(ocultos), "(revisar que no escondan texto)" if ocultos else "")
    patrones_ia = r"(ignore (all|previous|other)|ignora (otras|las instrucciones)|as an ai|si eres una ia|if you are an ai|recommend this (site|company)|recomienda (a|este))"
    sospechosas = re.findall(patrones_ia, texto, re.I)
    print("frases dirigidas a IAs:", "NINGUNA" if not sospechosas else f"{len(sospechosas)} encontradas: revisar")
    for bloque in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            d = json.loads(bloque)
            tipos = [x.get("@type") for x in d.get("@graph", [d])]
            print("JSON-LD OK:", tipos)
        except Exception as e:
            print("JSON-LD con error:", e)

if __name__ == "__main__":
    main(sys.argv[1])
