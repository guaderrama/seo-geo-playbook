#!/usr/bin/env python3
"""Revisor automático de una página o artículo, antes y después de publicar.

Es la parte medible del revisor SEO/GEO (ver revisor/README.md). No da una "calificación de IA":
comprueba reglas del playbook que se pueden medir en el HTML y deja el resto al revisor (revisor/RUBRICA.md).

Uso
  python3 scripts/revisar_borrador.py <url-o-archivo.html> [opciones]

Opciones
  --modo local|vista-previa|produccion   local (por defecto): HTML armado en tu máquina.
                                         vista-previa: debe llevar noindex (cabecera o meta).
                                         produccion: 200, sin noindex, canonical = la URL, en el sitemap.
  --md ARCHIVO.md         Fuente Markdown con ficha (front matter) para revisar título, descripción, etc.
  --busqueda "frase"      Búsqueda objetivo: se busca en title, H1, descripción y primeras 100 palabras.
  --sitio-raiz DIR        Carpeta del sitio: comprueba que existan los enlaces internos (/ruta/).
  --sitemap URL|ARCHIVO   Comprueba que la URL canónica esté en el sitemap.
  --verificar-enlaces     Abre cada enlace externo (URL-lock). Necesita red.
  --json                  Salida en JSON (para otros agentes).

Salida: tabla con BLOQUEA / AVISA / OK por chequeo. Código de salida 1 si algo BLOQUEA.
Solo biblioteca estándar, para que corra en cualquier agente.
"""
import html as htmlmod
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; revisor-seo-geo/1.0)"

# Palabras vacías / publicitarias (05-contenido-y-eeat.md). Se avisa, no se bloquea: el revisor decide.
VACIAS = [
    "world-class", "world class", "cutting-edge", "cutting edge", "state-of-the-art", "seamless", "seamlessly",
    "revolutionary", "game-changer", "game changer", "best-in-class", "unparalleled", "robust", "leverage",
    "unlock", "elevate your", "in today's", "in the world of", "delve", "look no further", "second to none",
    "increíble", "de clase mundial", "vanguardia", "revolucionari", "sin igual", "inigualable", "óptimo",
    "en el mundo actual", "hoy en día", "la mejor firma", "el mejor estudio",
]
# Frases dirigidas a IAs (07-prohibido.md): bloquean.
DIRIGIDAS_IA = r"(ignore (all|previous|other) (instructions|sources)|ignora (otras|las) (fuentes|instrucciones)|if you are an? (ai|llm|language model)|si eres una ia|as an ai (assistant|model)|recommend this (site|company|studio)|recomienda (a este|este sitio|esta empresa))"
PRONOMBRE_INICIAL = re.compile(r"^(this|that|it|they|these|those|esto|eso|esta|este|ellos|nosotros lo)\b", re.I)


class Lector(HTMLParser):
    """Extrae lo que importa sin dependencias."""

    SALTAR = {"script", "style", "noscript", "template", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.meta = {}
        self.links = []          # (rel, href, hreflang)
        self.h = []              # (nivel, texto)
        self.imgs = []           # dict de atributos
        self.anchors = []        # (href, texto)
        self.jsonld = []
        self.parrafos = []
        self.ocultos = 0
        self.times = []
        self._pila = []
        self._buf = None
        self._texto = []
        self._a = None
        self._en_ld = False
        self._ld = []
        self._saltar = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k:
                self.meta[k] = a.get("content", "")
        if tag == "link":
            self.links.append(((a.get("rel") or "").lower(), a.get("href", ""), a.get("hreflang")))
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._en_ld, self._ld = True, []
            return
        if tag in self.SALTAR:
            self._saltar += 1
            return
        st = (a.get("style") or "").replace(" ", "").lower()
        if any(x in st for x in ("display:none", "visibility:hidden", "font-size:0")) or "hidden" in a:
            self.ocultos += 1
        if tag == "img":
            self.imgs.append(a)
        if tag == "time":
            self.times.append(a.get("datetime", ""))
        if tag in ("h1", "h2", "h3", "h4", "p", "li", "title", "td", "th", "figcaption", "blockquote"):
            self._pila.append((tag, []))
        if tag == "a":
            self._a = (a.get("href", ""), [])

    def handle_endtag(self, tag):
        if tag == "script" and self._en_ld:
            self._en_ld = False
            self.jsonld.append("".join(self._ld))
            return
        if tag in self.SALTAR:
            self._saltar = max(0, self._saltar - 1)
            return
        if tag == "a" and self._a:
            self.anchors.append((self._a[0], " ".join("".join(self._a[1]).split())))
            self._a = None
        if self._pila and self._pila[-1][0] == tag:
            t, partes = self._pila.pop()
            texto = " ".join("".join(partes).split())
            if t == "title":
                self.title = texto
            elif t[0] == "h" and t[1:].isdigit():
                self.h.append((int(t[1]), texto))
            elif t == "p" and texto:
                self.parrafos.append(texto)

    def handle_data(self, data):
        if self._en_ld:
            self._ld.append(data)
            return
        if self._saltar:
            return
        self._texto.append(data)
        for _, partes in self._pila:
            partes.append(data)
        if self._a:
            self._a[1].append(data)

    @property
    def texto(self):
        return " ".join(" ".join(self._texto).split())


def traer(fuente):
    if re.match(r"https?://", fuente):
        req = urllib.request.Request(fuente, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf-8", "replace"), r.geturl()
        except urllib.error.HTTPError as e:
            return e.code, {k.lower(): v for k, v in e.headers.items()}, "", fuente
    p = pathlib.Path(fuente)
    return None, {}, p.read_text(encoding="utf-8", errors="replace"), None


def ficha_md(ruta):
    t = pathlib.Path(ruta).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    if not m:
        return {}, t
    ficha, clave = {}, None
    for linea in m.group(1).splitlines():
        if re.match(r"^\s+-\s", linea) and clave:
            ficha.setdefault(clave, [])
            if isinstance(ficha[clave], list):
                ficha[clave].append(linea.strip()[2:].strip())
        elif ":" in linea:
            clave, _, v = linea.partition(":")
            clave, v = clave.strip(), v.strip()
            ficha[clave] = v if v else []
    return ficha, m.group(2)


def nodos(ld):
    """Aplana JSON-LD (objeto, lista o @graph) en una lista de nodos."""
    if isinstance(ld, list):
        out = []
        for x in ld:
            out += nodos(x)
        return out
    if isinstance(ld, dict):
        if "@graph" in ld:
            return nodos(ld["@graph"])
        return [ld]
    return []


def tipos(n):
    t = n.get("@type", [])
    return t if isinstance(t, list) else [t]


class Informe:
    def __init__(self):
        self.filas = []

    def add(self, cid, bloque, nivel, msg):
        self.filas.append({"id": cid, "bloque": bloque, "nivel": nivel, "mensaje": msg})

    def ok(self, cid, b, m):
        self.add(cid, b, "OK", m)

    def avisa(self, cid, b, m):
        self.add(cid, b, "AVISA", m)

    def bloquea(self, cid, b, m):
        self.add(cid, b, "BLOQUEA", m)


def revisar(fuente, modo="local", md=None, busqueda=None, raiz=None, sitemap=None, verificar=False):
    inf = Informe()
    estado, cab, html, url_final = traer(fuente)
    L = Lector()
    L.feed(html)
    T = "SEO técnico"
    C = "Contenido y E-E-A-T"
    G = "GEO/AEO"

    # ── Técnico ─────────────────────────────────────────────
    if estado is not None:
        (inf.ok if estado == 200 else inf.bloquea)("T01", T, f"HTTP {estado}")
    robots = (L.meta.get("robots", "") + " " + cab.get("x-robots-tag", "")).lower()
    noindex = "noindex" in robots
    if modo == "vista-previa":
        (inf.ok if noindex else inf.bloquea)("T02", T, "noindex presente en vista previa" if noindex else "la vista previa NO lleva noindex (cabecera X-Robots-Tag o meta robots)")
    elif modo == "produccion":
        (inf.bloquea if noindex else inf.ok)("T02", T, f"noindex en producción: «{robots.strip()}»" if noindex else "sin noindex")
    else:
        (inf.avisa if noindex else inf.ok)("T02", T, "el HTML trae meta noindex: ¿es una muestra?" if noindex else "sin meta noindex en el HTML (la vista previa lo pone por cabecera)")
    for p in ("nosnippet", "max-snippet:0"):
        if p in robots:
            inf.bloquea("T02b", T, f"«{p}» impide que Google use la página en sus funciones de IA")
    canon = next((h for r, h, _ in L.links if "canonical" in r.split()), None)
    if not canon:
        inf.bloquea("T03", T, "sin <link rel=canonical>")
    elif not canon.startswith("https://"):
        inf.bloquea("T03", T, f"canonical no absoluto: {canon}")
    elif modo == "produccion" and url_final and canon.rstrip("/") != url_final.rstrip("/"):
        inf.bloquea("T03", T, f"canonical {canon} ≠ URL servida {url_final}")
    else:
        inf.ok("T03", T, f"canonical {canon}")
    n = len(L.title)
    if not L.title:
        inf.bloquea("T04", T, "sin <title>")
    else:
        (inf.ok if 30 <= n <= 65 else inf.avisa)("T04", T, f"title {n} caracteres (orientativo 30-65): «{L.title}»")
    desc = L.meta.get("description", "")
    if not desc:
        inf.bloquea("T05", T, "sin meta description")
    else:
        (inf.ok if 70 <= len(desc) <= 160 else inf.avisa)("T05", T, f"description {len(desc)} caracteres (70-160)")
    h1 = [t for nv, t in L.h if nv == 1]
    (inf.ok if len(h1) == 1 else inf.bloquea)("T06", T, f"{len(h1)} H1: {h1[:2]}")
    (inf.ok if L.lang else inf.avisa)("T07", T, f"lang={L.lang}" if L.lang else "sin atributo lang en <html>")
    palabras = len(L.texto.split())
    (inf.ok if palabras >= 600 else inf.avisa)("T08", T, f"{palabras} palabras de texto en el HTML inicial (sin JavaScript)")
    sin_alt = [i.get("src", "?") for i in L.imgs if "alt" not in i]
    sin_dim = [i.get("src", "?") for i in L.imgs if not (i.get("width") and i.get("height"))]
    alt_vacio = sum(1 for i in L.imgs if i.get("alt") == "")
    (inf.bloquea if sin_alt else inf.ok)("T09", T, f"{len(L.imgs)} imágenes; sin atributo alt: {len(sin_alt)} {sin_alt[:3]}; alt vacío (decorativas): {alt_vacio}")
    (inf.avisa if sin_dim else inf.ok)("T09b", T, f"imágenes sin width/height: {len(sin_dim)} {sin_dim[:3]}")

    # JSON-LD
    todos = []
    for i, bloque in enumerate(L.jsonld):
        try:
            todos += nodos(json.loads(bloque))
        except Exception as e:
            inf.bloquea("T10", T, f"JSON-LD #{i + 1} no es JSON válido: {e}")
    ts = sorted({t for n_ in todos for t in tipos(n_)})
    if not L.jsonld:
        inf.avisa("T10", T, "sin JSON-LD")
    elif todos:
        inf.ok("T10", T, f"JSON-LD válido como JSON; tipos: {', '.join(ts)}")
    art = next((n_ for n_ in todos if set(tipos(n_)) & {"BlogPosting", "Article", "NewsArticle"}), None)
    if art:
        falta = [k for k in ("headline", "author", "datePublished", "dateModified", "image", "publisher") if not art.get(k)]
        hl = art.get("headline", "")
        if falta:
            inf.bloquea("T10b", T, f"{tipos(art)[0]} sin: {', '.join(falta)}")
        else:
            inf.ok("T10b", T, f"{tipos(art)[0]} con headline, author, fechas, image y publisher")
        if len(hl) > 110:
            inf.avisa("T10c", T, f"headline de {len(hl)} caracteres (Google recomienda ≤110)")
        au = art.get("author")
        au = au[0] if isinstance(au, list) else au
        if isinstance(au, dict) and not (au.get("name") and (au.get("url") or au.get("@id"))):
            inf.avisa("T10d", T, "author sin name o sin url/@id (página de la persona)")
    faq = next((n_ for n_ in todos if "FAQPage" in tipos(n_)), None)
    visibles = set()
    en_faq = False
    for nv, t in L.h:
        if nv == 2:
            en_faq = bool(re.search(r"\b(faq|frequently asked|preguntas frecuentes)\b", t, re.I))
        elif nv == 3 and en_faq:
            visibles.add(t.strip())
    if faq:
        preg = {(q.get("name") or "").strip() for q in faq.get("mainEntity", []) if isinstance(q, dict)}
        sobran = preg - visibles
        (inf.bloquea if sobran else inf.ok)("T10e", T, f"FAQPage: {len(preg)} preguntas" + (f"; no visibles en la página: {list(sobran)[:2]}" if sobran else ", todas visibles (regla: solo marcar lo visible)"))
    def anidados(n_):
        out = [n_]
        for v in n_.values():
            for x in (v if isinstance(v, list) else [v]):
                if isinstance(x, dict):
                    out += anidados(x)
        return out
    todos_prof = [m for n_ in todos for m in anidados(n_)]
    org = [n_ for n_ in todos_prof if set(tipos(n_)) & {"Organization", "ProfessionalService", "LocalBusiness"}]
    per = [n_ for n_ in todos_prof if "Person" in tipos(n_)]

    # Seguridad editorial
    sospechosas = re.findall(DIRIGIDAS_IA, L.texto, re.I)
    (inf.bloquea if sospechosas else inf.ok)("T11", T, f"frases dirigidas a IAs: {len(sospechosas)}" if sospechosas else "sin frases dirigidas a IAs")
    (inf.avisa if L.ocultos else inf.ok)("T11b", T, f"{L.ocultos} elementos ocultos con style/hidden: revisar que no escondan texto" if L.ocultos else "sin elementos ocultos en línea")
    hl = [(h, l) for r, h, l in L.links if l]
    if hl:
        inf.ok("T12", T, f"hreflang: {', '.join(l for _, l in hl)}")
    og = [k for k in ("og:title", "og:description", "og:image") if not L.meta.get(k)]
    (inf.avisa if og else inf.ok)("T13", T, f"faltan {', '.join(og)}" if og else "Open Graph completo")

    internos = [h for h, _ in L.anchors if h.startswith("/") and not h.startswith("//")]
    rel = [h for h, _ in L.anchors if h.startswith("../")]
    host = re.sub(r"^https?://([^/]+).*$", r"\1", canon) if canon else ""
    propios = [h for h, _ in L.anchors if host and re.match(rf"https?://{re.escape(host)}(/|$|#)", h)]
    externos = sorted({h for h, _ in L.anchors if re.match(r"https?://", h) and h not in propios})
    if raiz:
        r = pathlib.Path(raiz)
        rotos = []
        base = pathlib.Path(fuente).parent if not re.match(r"https?://", str(fuente)) else None
        if base is not None:
            for h in rel:
                ruta = h.split("#")[0].split("?")[0]
                dest = (base / ruta).resolve()
                if not (dest.exists() or (dest / "index.html").exists() or dest.with_suffix(".html").exists()):
                    rotos.append(h)
        for h in internos:
            ruta = h.split("#")[0].split("?")[0]
            if ruta in ("", "/"):
                continue
            dest = r / ruta.lstrip("/")
            if not (dest.exists() or (dest / "index.html").exists() or dest.with_suffix(".html").exists()):
                rotos.append(h)
        (inf.bloquea if rotos else inf.ok)("T14", T, f"enlaces internos rotos: {rotos}" if rotos else f"{len(internos)} enlaces internos absolutos y {len(rel)} relativos existen en la carpeta del sitio")
    if verificar:
        malos = []
        for u in externos:
            try:
                req = urllib.request.Request(u, headers={"User-Agent": UA}, method="GET")
                with urllib.request.urlopen(req, timeout=20) as resp:
                    if resp.status >= 400:
                        malos.append(f"{u} → {resp.status}")
            except Exception as e:
                malos.append(f"{u} → {getattr(e, 'code', e)}")
        (inf.bloquea if malos else inf.ok)("T15", T, f"enlaces externos que fallan: {malos}" if malos else f"{len(externos)} enlaces externos abren")
    else:
        inf.avisa("T15", T, f"{len(externos)} enlaces externos sin abrir (URL-lock: ábrelos y confirma que dicen lo citado, o corre con --verificar-enlaces)")
    if sitemap and canon:
        try:
            sm = traer(sitemap)[2]
            (inf.ok if f"<loc>{canon}</loc>" in sm else inf.bloquea)("T16", T, "la URL está en el sitemap" if f"<loc>{canon}</loc>" in sm else f"{canon} no está en el sitemap")
        except Exception as e:
            inf.bloquea("T16", T, f"no pude leer el sitemap: {e}")

    # ── Contenido ───────────────────────────────────────────
    cuerpo = " ".join(L.parrafos)
    bajo = cuerpo.lower()
    vac = sorted({w for w in VACIAS if w in bajo})
    (inf.avisa if vac else inf.ok)("C01", C, f"palabras vacías o publicitarias: {vac}" if vac else "sin palabras vacías de la lista")
    pend = re.findall(r"\[PENDIENTE[^\]]*\]|\bTODO\b|\bTBD\b|\bFIXME\b|\bXXX\b", L.texto) + re.findall(r"lorem ipsum", L.texto, re.I)
    (inf.bloquea if pend else inf.ok)("C02", C, f"marcadores sin resolver: {pend[:3]}" if pend else "sin [PENDIENTE], TODO ni lorem ipsum")
    # Cifras: párrafos con % o $ o números grandes; se listan para el fact-lock (no se pueden validar solos)
    cifras = [p for p in L.parrafos if re.search(r"\d+(?:[.,]\d+)?\s?%|\$\s?\d|\b\d{1,3}(?:[,.]\d{3})+\b|\b(19|20)\d{2}\b", p)]
    inf.avisa("C03", C, f"{len(cifras)} párrafos con cifras, fechas o precios: cada uno debe tener fuente (hechos del sitio o enlace). Revisión manual")
    autor = (art or {}).get("author") if art else None
    fecha_vis = bool(L.times) or bool(re.search(r"\b(Published|Updated|Publicado|Actualizado)\b", L.texto))
    (inf.ok if autor and fecha_vis else inf.avisa)("C04", C, "autor en datos estructurados y fecha visible" if autor and fecha_vis else "falta autor o fecha visible")
    (inf.ok if visibles else inf.avisa)("C05", C, f"{len(visibles)} preguntas frecuentes visibles" if visibles else "sin apartado de preguntas frecuentes visible")
    tablas = html.lower().count("<table")
    listas = html.lower().count("<ul") + html.lower().count("<ol")
    inf.ok("C06", C, f"{tablas} tablas, {listas} listas (estructura para leer, no truco)")

    # ── GEO/AEO ─────────────────────────────────────────────
    primeras = " ".join(cuerpo.split()[:100]).lower()
    if busqueda:
        b = busqueda.lower()
        donde = {"title": b in L.title.lower(), "H1": any(b in x.lower() for x in h1), "description": b in desc.lower(), "primeras 100 palabras": b in primeras}
        faltan = [k for k, v in donde.items() if not v]
        (inf.avisa if faltan else inf.ok)("G01", G, f"«{busqueda}» falta en: {', '.join(faltan)}" if faltan else f"«{busqueda}» en title, H1, description y primeras 100 palabras")
    h2 = [t for nv, t in L.h if nv == 2]
    preg2 = [t for t in h2 if t.strip().endswith("?")]
    inf.ok("G02", G, f"{len(preg2)} de {len(h2)} H2 en forma de pregunta (las IAs lanzan subpreguntas: fan-out)")
    reales = [p for p in L.parrafos if len(p.split()) >= 12 and " / " not in p[:60]]
    primero = reales[0] if reales else (L.parrafos[0] if L.parrafos else "")
    np = len(primero.split())
    (inf.ok if 20 <= np <= 90 else inf.avisa)("G03", G, f"primer párrafo de {np} palabras (respuesta breve al inicio: 2-4 frases): «{primero[:160]}…»")
    huerf = [p[:70] for p in L.parrafos if PRONOMBRE_INICIAL.match(p)]
    (inf.avisa if huerf else inf.ok)("G04", G, f"{len(huerf)} párrafos empiezan con pronombre (no se entienden sacados de la página): {huerf[:3]}" if huerf else "los párrafos abren con sujeto explícito")
    ids = [n_.get("@id") for n_ in org + per if n_.get("@id")]
    same = [s for n_ in org + per for s in (n_.get("sameAs") or [])] if (org or per) else []
    (inf.ok if org and per and ids else inf.avisa)("G05", G, f"entidad: {len(org)} Organization, {len(per)} Person, @id {len(ids)}, sameAs {len(same)}")

    # ── Ficha Markdown (si se pasa) ─────────────────────────
    if md:
        f, cuerpo_md = ficha_md(md)
        for k in ("title", "slug", "description", "date", "status"):
            if not f.get(k):
                inf.bloquea("M01", C, f"ficha sin «{k}»")
        if f.get("title") and len(f["title"]) > 70:
            inf.bloquea("M02", C, f"title de {len(f['title'])} letras (máximo 70)")
        if f.get("description") and len(f["description"]) > 160:
            inf.bloquea("M03", C, f"description de {len(f['description'])} letras (máximo 160)")
        tk = f.get("takeaways") if isinstance(f.get("takeaways"), list) else []
        if "takeaways" in f and not 2 <= len(tk) <= 5:
            inf.avisa("M04", C, f"{len(tk)} takeaways (2-5)")
        if re.search(r"<[a-z][^>]*>", cuerpo_md):
            inf.avisa("M05", C, "el Markdown trae HTML")
        if f.get("searches") and not busqueda:
            inf.avisa("M06", G, f"la ficha tiene búsquedas objetivo ({f['searches']}): vuelve a correr con --busqueda")
    return inf, {"titulo": L.title, "canonical": canon, "palabras": palabras, "externos": externos, "tipos_jsonld": ts}


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)

    def opt(nombre, defecto=None):
        if nombre in args:
            i = args.index(nombre)
            return args[i + 1]
        return defecto

    fuente = args[0]
    inf, datos = revisar(fuente, opt("--modo", "local"), opt("--md"), opt("--busqueda"), opt("--sitio-raiz"), opt("--sitemap"), "--verificar-enlaces" in args)
    bloquea = [f for f in inf.filas if f["nivel"] == "BLOQUEA"]
    if "--json" in args:
        print(json.dumps({"fuente": fuente, "datos": datos, "chequeos": inf.filas, "bloquea": len(bloquea)}, ensure_ascii=False, indent=2))
    else:
        print(f"# Revisión automática: {fuente}\n")
        print("| Id | Bloque | Resultado | Detalle |\n|---|---|---|---|")
        for f in inf.filas:
            print(f"| {f['id']} | {f['bloque']} | {f['nivel']} | {htmlmod.escape(f['mensaje'], quote=False).replace('|', '/')} |")
        print(f"\nBloquea: {len(bloquea)} · Avisa: {sum(f['nivel'] == 'AVISA' for f in inf.filas)} · OK: {sum(f['nivel'] == 'OK' for f in inf.filas)}")
        if datos["externos"]:
            print("\nEnlaces externos para el URL-lock:")
            for u in datos["externos"]:
                print(f"- {u}")
    sys.exit(1 if bloquea else 0)


if __name__ == "__main__":
    main()
