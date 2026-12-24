#!/usr/bin/env python3
"""Generador estático sin dependencias. Uso: python build.py  ->  dist/
Contenido: content/<seccion>/<NN-slug>.md (español, raíz) y content/<lang>/<seccion>/... (otros idiomas).
Cabecera: title, desc, pkgs, updated. Una página traducida usa el mismo nombre de fichero que la original."""
import html, json, os, re, shutil, subprocess, sys, unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).parent
OUT = ROOT / "dist"
SITE = "LightHub Dev"
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")
# La analítica solo existe donde corre Vercel (variable VERCEL) o si se pide con ANALYTICS=1;
# la copia de GitHub Pages no tiene /_vercel/insights y daría un 404 en cada página.
ANALYTICS = ('<script defer src="/_vercel/insights/script.js"></script>'
             '<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)}</script>'
             if os.environ.get("VERCEL") == "1" or os.environ.get("ANALYTICS") == "1" else "")
PREFIX = os.environ.get("SITE_PREFIX", urlparse(SITE_URL).path.rstrip("/") + "/" if SITE_URL else "/")  # para el 404
DEFAULT = "es"
LANGS = {"es": ("Español", "es_ES"), "en": ("English", "en_US")}

T = {
    "es": dict(
        lema="Atajos para cuando la IA no te da la solución",
        skip="Saltar al contenido", menu="Abrir menú", search="Buscar (pulsa /)", searchl="Buscar", theme="Cambiar tema",
        home="Inicio", toc="En esta página", vers="Versiones en npm", chk="comprobado", unk="sin comprobar",
        rev="Última edición", news="Novedades", lang="Idioma", anchor="Enlace a la sección", copy="Copiar", copied="Copiado",
        hero="Guías cortas con código listo para copiar y pasos para resolver fallos comunes.",
        see_all="Ver los {n} →", foot="contenido estático, revisado cada semana contra la documentación oficial.",
        newt="Novedades vigiladas", newl="Último dato de cada fuente oficial, comprobado el {d}. Un flujo semanal compara y abre una incidencia si algo cambia.",
        newg="Qué ha cambiado, por tecnología", news2="Fuentes oficiales vigiladas",
        src="Fuente", last="Último dato", md="Versión en Markdown", nf="Página no encontrada", nfp="Esa página no existe o ha cambiado de sitio.",
        callouts={"TIP": "Truco", "WARN": "Cuidado", "AI": "Con IA", "SEC": "Seguridad", "NOTE": "Nota"},
        homed="Guías breves de Lit, JS/TS, React, Angular, React Native y Expo, IA, ahorro de tokens, seguridad y SEO/GEO.",
        secs=[("ia", "IA y agentes", "Usar Claude, ChatGPT y compañía; skills, MCP y agentes."),
              ("tokens", "Ahorrar tokens y costes de IA", "Reduce el contexto y mide el gasto en agentes y aplicaciones de IA."),
              ("atascado", "Cuando la IA no resuelve", "Errores que se repiten y el método para salir del bucle."),
              ("seguridad", "Seguridad con IA", "Qué se rompe cuando una app se genera con IA y cómo evitarlo."),
              ("seo-geo", "SEO y GEO", "Que te encuentren buscadores y que te citen los modelos."),
              ("lit", "Lit y Web Components", "Resumen de Lit 3: reactividad, plantillas, estilos y datos."),
              ("js-ts", "JavaScript y TypeScript", "Lo esencial que más se busca."),
              ("react", "React", "Modelo mental de React y sus trampas."),
              ("angular", "Angular", "Modelo mental de Angular y sus trampas."),
              ("react-native", "React Native y Expo", "Desarrollo móvil con React Native y Expo."),
              ("librerias", "Librerías rápidas", "Qué usar para cada problema, en una línea.")]),
    "en": dict(
        lema="Shortcuts for when AI can't give you the answer",
        skip="Skip to content", menu="Open menu", search="Search (press /)", searchl="Search", theme="Toggle theme",
        home="Home", toc="On this page", vers="npm versions", chk="checked", unk="unchecked",
        rev="Last edited", news="News", lang="Language", anchor="Link to section", copy="Copy", copied="Copied",
        hero="Short guides with copy-ready code and steps to fix common problems.",
        see_all="See all {n} →", foot="static content, checked weekly against the official documentation.",
        newt="Watched sources", newl="Latest item from each official source, checked on {d}. A weekly job compares them and opens an issue when something changes.",
        newg="What has changed, by technology", news2="Watched official sources",
        src="Source", last="Latest item", md="Markdown version", nf="Page not found", nfp="That page does not exist or has moved.",
        callouts={"TIP": "Tip", "WARN": "Careful", "AI": "With AI", "SEC": "Security", "NOTE": "Note"},
        homed="Short guides on Lit, JS/TS, React, Angular, React Native and Expo, AI, token savings, security and SEO/GEO.",
        secs=[("ia", "AI and agents", "Using Claude, ChatGPT and friends; skills, MCP and agents."),
              ("tokens", "Save tokens and AI costs", "Reduce context and measure spending on AI agents and applications."),
              ("atascado", "When AI can't fix it", "Recurring errors and a method to break out of the loop."),
              ("seguridad", "Security with AI", "What breaks when an app is generated by AI, and how to avoid it."),
              ("seo-geo", "SEO and GEO", "Get found by search engines and cited by models."),
              ("lit", "Lit and Web Components", "Lit 3 summary: reactivity, templates, styles and data."),
              ("js-ts", "JavaScript and TypeScript", "The essentials people search for most."),
              ("react", "React", "The React mental model and its traps."),
              ("angular", "Angular", "The Angular mental model and its traps."),
              ("react-native", "React Native and Expo", "Mobile development with React Native and Expo."),
              ("librerias", "Quick library picks", "What to use for each problem, in one line.")]),
}

def purl(lang, rel):
    return rel if lang == DEFAULT else f"{lang}/{rel}"

def git_date(path, first=False):
    try:
        cmd = ["git", "log", "--format=%cs"] + (["--diff-filter=A"] if first else ["-1"]) + ["--", str(path)]
        out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.split()
        return (out[-1] if first else out[0]) if out else ""
    except Exception:
        return ""

def esc(s): return html.escape(s, quote=False)

def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

# ---------- Markdown mínimo ----------
def inline(t, base):
    codes = []
    def guarda(m):
        codes.append("<code>" + esc(m.group(0)[1:-1]) + "</code>")
        return f"\x00{len(codes) - 1}\x00"
    # El código se aparta antes de tratar negritas y enlaces: así funcionan alrededor de él y no dentro.
    p = esc(re.sub(r"`[^`]+`", guarda, t))
    p = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p)
    p = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", p)
    def link(m):
        u = m.group(2)
        if u.startswith("@/"):
            return f'<a href="{base}{u[2:]}.html">{m.group(1)}</a>'
        ext = ' rel="noopener" target="_blank"' if u.startswith("http") else ""
        return f'<a href="{u}"{ext}>{m.group(1)}</a>'
    p = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, p)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], p)

BLOCK = re.compile(r"^(```|!\[|#{2,3} |\||>|\s*([-*]|\d+\.) )")
CALLOUTS = {"TIP": "Truco", "WARN": "Cuidado", "AI": "Con IA", "SEC": "Seguridad", "NOTE": "Nota"}

def md(src, base, heads=None):
    L, i, h = src.split("\n"), 0, []
    while i < len(L):
        l = L[i]
        if not l.strip():
            i += 1
        elif re.match(r"!\[[^\]]*\]\([^)\s]+\)\s*$", l):
            m = re.match(r"!\[([^\]]*)\]\(([^)\s]+)\)", l)
            ruta = m.group(2)
            if ruta.startswith("/"):  # raíz del sitio, también desde /en/
                ruta = (base[:-3] if base.endswith("en/") else base) + ruta.lstrip("/")
            h.append(f'<figure class="shot"><img src="{html.escape(ruta)}" alt="{html.escape(m.group(1))}" loading="lazy">'
                     f'<figcaption>{esc(m.group(1))}</figcaption></figure>')
            i += 1
        elif l.startswith("```"):
            lang, buf = l[3:].strip(), []
            i += 1
            while i < len(L) and not L[i].startswith("```"):
                buf.append(L[i]); i += 1
            i += 1
            h.append(f'<div class="code" data-lang="{esc(lang)}"><button class="copy" type="button">Copiar</button>'
                     f'<pre><code class="language-{esc(lang)}">{esc(chr(10).join(buf))}</code></pre></div>')
        elif re.match(r"#{2,3} ", l):
            n = 2 if l.startswith("## ") else 3
            txt = l[n + 1:].strip()
            sid = slugify(txt)
            if heads is not None and n == 2: heads.append((sid, txt))
            h.append(f'<h{n} id="{sid}"><a class="anc" href="#{sid}" aria-label="Enlace a la sección">#</a>{inline(txt, base)}</h{n}>')
            i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(L) and L[i].startswith("|"):
                rows.append([c.strip().replace("§", "|") for c in L[i].strip().strip("|").replace("\\|", "§").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[2:]]
            t = "<div class='tbl'><table><thead><tr>" + "".join(f"<th>{inline(c, base)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c, base)}</td>" for c in r) + "</tr>" for r in body)
            h.append(t + "</tbody></table></div>")
        elif l.startswith(">"):
            q = []
            while i < len(L) and L[i].startswith(">"):
                q.append(re.sub(r"^> ?", "", L[i])); i += 1
            m = re.match(r"\[!(\w+)\]\s*(.*)", q[0])
            if m and m.group(1) in CALLOUTS:
                k = m.group(1)
                tit = m.group(2).strip()
                # El título va en su propia línea; si repite la etiqueta («Con IA»), sobra.
                tit = f'<p class="ct">{inline(tit, base)}</p>' if tit and tit != CALLOUTS[k] else ""
                h.append(f'<aside class="callout {k.lower()}"><b>{CALLOUTS[k]}</b>{tit}{md(chr(10).join(q[1:]), base)}</aside>')
            else:
                h.append("<blockquote>" + md("\n".join(q), base) + "</blockquote>")
        elif re.match(r"\s*([-*]|\d+\.) ", l):
            tag = "ol" if re.match(r"\s*\d+\.", l) else "ul"
            items = []
            while i < len(L) and re.match(r"\s*([-*]|\d+\.) ", L[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.) ", "", L[i])); i += 1
            h.append(f"<{tag}>" + "".join(f"<li>{inline(x, base)}</li>" for x in items) + f"</{tag}>")
        else:
            p = []
            while i < len(L) and L[i].strip() and not (p and BLOCK.match(L[i])):
                p.append(L[i].strip()); i += 1
            h.append(f"<p>{inline(' '.join(p), base)}</p>")
    return "\n".join(h)

# ---------- Carga ----------
def parse(path):
    raw = path.read_text(encoding="utf-8-sig")
    meta, body = {}, raw
    if raw.startswith("---"):
        _, fm, body = raw.split("---", 2)
        for ln in fm.strip().splitlines():
            k, _, v = ln.partition(":")
            meta[k.strip()] = v.strip().replace('"', "")
    return meta, body.strip()

def cargar(lang):
    pages = []
    for sec, stitle, _ in T[lang]["secs"]:
        d = ROOT / "content" / sec if lang == DEFAULT else ROOT / "content" / lang / sec
        for f in sorted(d.glob("*.md")) if d.exists() else []:
            meta, body = parse(f)
            slug = re.sub(r"^\d+-", "", f.stem)
            rel = f"{sec}/{slug}.html"
            mod = meta.get("updated") or git_date(f.relative_to(ROOT)) or date.today().isoformat()
            pages.append(dict(lang=lang, sec=sec, stitle=stitle, slug=slug, rel=rel, url=purl(lang, rel), body=body,
                              title=meta.get("title", slug), desc=meta.get("desc", ""), tipo="error" if meta.get("tipo") == "error" else "leccion",
                              pkgs=[p.strip() for p in meta.get("pkgs", "").split(",") if p.strip()],
                              mod=mod, created=git_date(f.relative_to(ROOT), True) or mod))
    return pages

# ---------- Plantillas ----------
def canon(lang, rel):
    p = purl(lang, rel)
    if p.endswith("index.html"): p = p[:-10]
    return f"{SITE_URL}/{p}"

def sidebar(pages, base, cur, lang):
    t = T[lang]
    s = [f"<nav id='nav' aria-label='{esc(t['secl'])}'>"]
    for tipo in ("leccion", "error"):
        grupos = [(sec, st, [p for p in pages if p["sec"] == sec and p["tipo"] == tipo]) for sec, st, _ in t["secs"]]
        grupos = [g for g in grupos if g[2]]
        if not grupos: continue
        s.append(f'<h2 class="navt {tipo}">{esc(t["tipos"][tipo])}</h2>')
        for sec, st, ps in grupos:
            op = " open" if cur and cur["sec"] == sec and cur["tipo"] == tipo else ""
            s.append(f'<details class="grp" data-sec="{sec}-{tipo}"{op}><summary><span>{esc(st)}</span><span class="cnt">{len(ps)}</span></summary>')
            for n, p in enumerate(ps, 1):
                c = ' aria-current="page"' if cur and p is cur else ""
                k = " cur" if c else ""
                s.append(f'<a class="trow{k}" href="{base}{p["url"]}"{c}><span class="tn">{n:02d}</span><span class="tt">{esc(p["title"])}</span></a>')
            s.append("</details>")
    s.append("</nav>")
    return "".join(s)

def versiones(p, vers):
    if not p["pkgs"]: return ""
    t = T[p["lang"]]
    rows = []
    for k in p["pkgs"]:
        v = vers.get("pkgs", {}).get(k)
        label = f"<code>{esc(k)}</code>"
        if v:
            label = f'<a href="https://www.npmjs.com/package/{html.escape(k, quote=True)}/v/{html.escape(v["v"], quote=True)}">{label}</a>'
        rows.append(f"<li>{label} <span>{esc(v['v']) if v else t['unk']}</span></li>")
    return (f"<aside class='vers'><b>{t['vers']}</b> ({t['chk']} <time datetime='{esc(vers.get('checked', ''))}'>{esc(vers.get('checked', '—'))}</time>)"
            f"<ul>{''.join(rows)}</ul></aside>")

ICONS = dict(
    leccion='<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
    esquema='<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><path d="M14 17.5h7M14 14h7"/>',
    test='<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    prueba='<path d="m8 8-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>')

def svg(path): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'

def search_box(t, featured=False):
    label = f'<label for="q">{t["find"]}</label>' if featured else ""
    return (f'<div role="search" class="search-box">{label}'
            f'<input id="q" class="sinput" type="search" placeholder="{t["search"]}" aria-label="{t["find"] if featured else t["searchl"]}" '
            f'autocomplete="off" aria-controls="res"><ul id="res" data-empty="{t["nohits"]}" aria-live="polite" hidden></ul></div>')

def shell(lang, pages, base, cur, title, desc, main, rel, alts, ld="", mdurl="", tabs="", kick=""):
    t = T[lang]
    full = f"{SITE} · {t['lema']}" if rel == "index.html" else f"{title} · {SITE}"
    d = html.escape(desc)
    head = []
    if SITE_URL:
        head.append(f'<link rel="canonical" href="{canon(lang, rel)}">')
        for l, r in alts.items():
            head.append(f'<link rel="alternate" hreflang="{l}" href="{canon(l, r)}">')
        if DEFAULT in alts:
            head.append(f'<link rel="alternate" hreflang="x-default" href="{canon(DEFAULT, alts[DEFAULT])}">')
        head.append(f'<meta property="og:url" content="{canon(lang, rel)}">')
        head.append(f'<meta property="og:image" content="{SITE_URL}/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                    f'<meta name="twitter:image" content="{SITE_URL}/assets/og.png">')
    head.append(f'<meta property="og:locale" content="{LANGS[lang][1]}">' +
                "".join(f'<meta property="og:locale:alternate" content="{LANGS[l][1]}">' for l in alts if l != lang))
    if mdurl:
        head.append(f'<link rel="alternate" type="text/markdown" href="{base}{mdurl}" title="{esc(t["md"])}">')
    langs = "".join(
        f'<a lang="{l}" hreflang="{l}" href="{base}{purl(l, alts[l]) if l in alts else purl(l, "index.html")}"'
        f'{" aria-current=true" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    home = f"{base}{purl(lang, 'index.html')}"
    logo = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 7h-6zM9 9h6l1 11H8zM3 22h18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{d}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">
<meta property="og:site_name" content="{SITE}"><meta property="og:title" content="{html.escape(full)}"><meta property="og:description" content="{d}"><meta property="og:type" content="{'article' if cur else 'website'}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(full)}"><meta name="twitter:description" content="{d}">{''.join(head)}
<meta name="theme-color" content="#0d1117"><link rel="icon" href="{base}assets/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/style.css">{ld}{ANALYTICS}
<script>document.documentElement.className='js';try{{var t=localStorage.getItem('lighthub-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head><body{' class="has-tabs"' if tabs else ''} data-base="{base}" data-search="{base}{purl(lang, 'search.json')}" data-copy="{esc(t['copy'])}" data-copied="{esc(t['copied'])}">
<a class="skip" href="#main">{t['skip']}</a>
<aside id="side"><div class="side-h"><a href="{home}"><strong>{logo}{SITE}</strong></a></div>
{search_box(t) if rel != "index.html" else ""}
{sidebar(pages, base, cur, lang)}</aside><div id="scrim" hidden></div>
<div id="col"><header class="top"><div class="wrap appbar"><button id="menu" class="iconbtn" aria-controls="side" aria-expanded="false" aria-label="{t['menu']}">{svg('<path d="M4 6h16M4 12h16M4 18h16"/>')}</button>
<div class="apptitle">{f'<small>{esc(kick)}</small>' if kick else ""}<strong>{esc(title)}</strong></div>
<nav class="langs" aria-label="{t['lang']}">{langs}</nav>
<button id="theme" class="iconbtn" aria-label="{t['theme']}">{svg('<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/>')}</button></div>{tabs}</header>
<main id="main" class="wrap">{main}</main>
<footer>{SITE} · {t['foot']} <a href="{base}{purl(lang, 'novedades.html')}">{t['news']}</a> · <a href="{base}{purl(lang, 'privacidad.html')}">{"Privacidad" if lang == "es" else "Privacy"}</a></footer></div>
<script src="{base}assets/app.js" defer></script></body></html>"""

T["es"].update(
    tabs=dict(leccion="Lección", esquema="Esquema", test="Test", prueba="Pruébalo"), tabl="Secciones del tema",
    ok="¡Correcto!", ko="Incorrecto.", score="Aciertos", run="Ejecutar", reset="Restaurar", reto="Reto", clave="Idea clave",
    result="Resultado", retry="Reintentar", cons="Consola", sandbox="Se ejecuta en tu navegador, aislado. Esc y luego Tab para salir del editor.", jsl="JavaScript", jsx="JSX", tsx="TSX",
    secl="Secciones", qn="Pregunta {n} de {m}", kick="Guía {n} de {m} · {s}", prev="Anterior", next="Siguiente",
    st_g="guías", st_s="secciones", st_l="idiomas", find="Busca un error, una tecnología o una tarea",
    examples=("CORS", "La UI no se actualiza", "APIs inventadas"), nohits="No hay guías que coincidan.",
    tipos=dict(leccion="Lecciones", error="Errores"), kick_err="{n} de {m} · {s}", badge_err="Error",
    homee="Mensajes de error concretos con su captura, causa y arreglo.", fig="Captura")
T["en"].update(
    tabs=dict(leccion="Lesson", esquema="Outline", test="Quiz", prueba="Try it"), tabl="Topic sections",
    ok="Correct!", ko="Not quite.", score="Score", run="Run", reset="Reset", reto="Challenge", clave="Key idea",
    result="Result", retry="Try again", cons="Console", sandbox="Runs in your browser, sandboxed. Press Esc, then Tab, to leave the editor.", jsl="JavaScript", jsx="JSX", tsx="TSX",
    secl="Sections", qn="Question {n} of {m}", kick="Guide {n} of {m} · {s}", prev="Previous", next="Next",
    st_g="guides", st_s="sections", st_l="languages", find="Search for an error, a technology or a task",
    examples=("CORS", "UI does not update", "Invented APIs"), nohits="No matching guides.",
    tipos=dict(leccion="Lessons", error="Errors"), kick_err="{n} of {m} · {s}", badge_err="Error",
    homee="Specific error messages with a screenshot, the cause and the fix.", fig="Screenshot")

def split_sections(body):
    parts = re.split(r"^=== (\w+)\s*$", body, flags=re.M)
    out = {"leccion": parts[0].strip()}
    for i in range(1, len(parts), 2):
        out[parts[i]] = parts[i + 1].strip()
    return out

def render_esquema(txt, base, title=""):
    blocks, cur = [], None
    for l in txt.splitlines():
        if l.startswith("# "):
            cur = [l[2:].strip(), []]; blocks.append(cur)
        elif l.startswith("- ") and cur:
            term, _, desc = l[2:].partition(" — ")
            cur[1].append((term.strip(), desc.strip()))
    return (f'<div class="esq-raiz">{esc(title)}</div><div class="esq-grid">' + "".join(
        f'<section class="esq-bloque c{n % 3 + 1}"><h3 class="esq-h"><span class="esq-n">{n + 1}</span>{inline(t, base)}</h3><ul class="esq-ul">' +
        "".join(f"<li><b>{inline(a, base)}</b><span>{inline(b, base)}</span></li>" for a, b in items) + "</ul></section>"
        for n, (t, items) in enumerate(blocks)) + "</div>")

def render_test(txt, t, base):
    qs, q, L, i = [], None, txt.splitlines(), 0
    while i < len(L):
        l = L[i]
        if l.startswith("? "):
            q = dict(q=l[2:], code="", lang="", o=[], a=0, f="", marcas=0); qs.append(q)
        elif l.startswith("```") and q is not None and not q["o"]:
            q["lang"] = l[3:].strip()
            i += 1; buf = []
            while i < len(L) and not L[i].startswith("```"):
                buf.append(L[i]); i += 1
            q["code"] = "\n".join(buf)
        elif l[:2] in ("- ", "* ") and q is not None:
            if l[0] == "*": q["a"] = len(q["o"]); q["marcas"] += 1
            q["o"].append(l[2:])
        elif l.startswith("! ") and q is not None:
            q["f"] = l[2:]
        i += 1
    items = []
    for n, q in enumerate(qs, 1):
        if len(q["o"]) < 2 or q["marcas"] != 1:
            raise ValueError(f"la pregunta «{q['q'][:50]}» necesita 2 opciones o más y exactamente una respuesta marcada con *")
        code =f'<pre class="qc"><code class="language-{esc(q["lang"])}">{esc(q["code"])}</code></pre>' if q["code"] else ""
        opts = "".join(f'<button type="button" class="o opt"{" data-c=1" if k == q["a"] else ""}>{inline(o, base)}</button>' for k, o in enumerate(q["o"]))
        items.append(f'<li class="q card"><p class="qcount">{t["qn"].format(n=n, m=len(qs))}</p><p class="qtext">{inline(q["q"], base)}</p>{code}<div class="opts" role="group">{opts}</div>'
                     f'<p class="fb" hidden>{inline(q["f"], base)}</p></li>')
    return (f'<div class="quiz" data-score="{t["score"]}" data-ok="{t["ok"]}" data-ko="{t["ko"]}"><div class="bar"><i></i></div>'
            f'<ol style="list-style:none;margin:0;padding:0">{"".join(items)}</ol>'
            f'<p class="score" aria-live="polite"></p><button type="button" class="retry btn" hidden>{t["retry"]}</button></div>')

def render_prueba(txt, t, base):
    intro = re.split(r"^## ", txt, maxsplit=1, flags=re.M)[0].strip()
    out = [md(intro, base)] if intro else []
    for n, g in enumerate(re.split(r"^## ", txt, flags=re.M)[1:], 1):
        title, _, rest = g.partition("\n")
        code = {k: v.rstrip("\n") for k, v in re.findall(r"```(\w+)\n(.*?)```", rest, re.S)}
        kind = "tsx" if "tsx" in code else "jsx" if "jsx" in code else "js"
        label = t[kind] if kind != "js" else t["jsl"]
        attrs = (' data-jsx="1"' + (' data-ts="1"' if kind == "tsx" else "")) if kind != "js" else ""
        html_code = code.get("html", '<div id="app"></div>' if kind != "js" else "")
        desc = re.split(r"^(?:Reto|Clave): ", rest.split("```")[0], flags=re.M)[0].strip()
        reto = re.search(r"^Reto: (.*)$", rest, re.M); clave = re.search(r"^Clave: (.*)$", rest, re.M)
        out.append(
            f'<section class="cx try"><h3 class="cx-t"><span class="cx-num">{n}</span>{inline(title, base)}</h3><p class="cx-d">{inline(desc, base)}</p>'
            f'<div class="cx-two"><div><div class="cx-lab"><span class="cx-dot html"></span>HTML</div><div class="cx-ed"><textarea class="th" spellcheck="false" rows="5" aria-label="HTML">{esc(html_code)}</textarea></div></div>'
            f'<div><div class="cx-lab"><span class="cx-dot js"></span>{label}</div><div class="cx-ed"><textarea class="tj"{attrs} spellcheck="false" rows="14" aria-label="{label}">{esc(code.get(kind, ""))}</textarea></div></div></div>'
            f'<div class="cx-acts"><button type="button" class="run btn primary">{t["run"]}</button><button type="button" class="reset btn">{t["reset"]}</button>'
            f'<span class="cx-hint">{t["sandbox"]}</span></div>'
            f'<div class="cx-lab"><span class="cx-dot res"></span>{t["result"]}</div>'
            f'<iframe class="out cx-frame" sandbox="allow-scripts" title="{t["result"]}"></iframe><pre class="con" aria-label="{t["cons"]}" hidden></pre>'
            + (f'<p class="cx-reto"><b>{t["reto"]}:</b> {inline(reto.group(1), base)}</p>' if reto else "")
            + (f'<p class="cx-clave"><b>{t["clave"]}:</b> {inline(clave.group(1), base)}</p>' if clave else "") + "</section>")
    return "".join(out)

def pagina(p, pages, vers, alts):
    lang, t = p["lang"], T[p["lang"]]
    base = "../" * p["url"].count("/")
    lroot = base + purl(lang, "")
    sec = split_sections(p["body"])
    idx = [x for x in pages if x["sec"] == p["sec"] and x["tipo"] == p["tipo"]]
    k = idx.index(p)
    # lección: cabecera con índice numerado y una tarjeta por cada ## del texto
    chunks, cur_c, fence = [[None, []]], 0, False
    for ln in sec["leccion"].split("\n"):
        if ln.startswith("```"): fence = not fence
        if not fence and ln.startswith("## "):
            chunks.append([ln[3:].strip(), []])
        else:
            chunks[-1][1].append(ln)
    toc_items, cards = [], []
    for n, (h2, lines) in enumerate([c for c in chunks if c[0] or "".join(c[1]).strip()], 0):
        txt = "\n".join(lines).strip()
        if h2 is None:
            if txt: cards.append(f'<section class="lec-s">{md(txt, lroot)}</section>')
            continue
        sid = slugify(h2); num = len(toc_items) + 1
        toc_items.append(f'<a class="lec-toc-b" href="#{sid}"><span class="lec-n">{num}</span>{inline(h2, lroot)}</a>')
        cards.append(f'<section class="lec-s" id="{sid}"><h2 class="lec-h"><span class="lec-n">{num}</span>{inline(h2, lroot)}</h2>{md(txt, lroot)}</section>')
    toc = f'<div class="lec-toc"><span class="lec-toc-t">{t["toc"]}</span>{"".join(toc_items)}</div>' if len(toc_items) > 1 else ""
    kicker = t["kick_err" if p["tipo"] == "error" else "kick"].format(n=k + 1, m=len(idx), s=p["stitle"])
    badge = f'<span class="badge-err">{esc(t["badge_err"])}</span> ' if p["tipo"] == "error" else ""
    hero = (f'<header class="lec-hero"><div class="lec-kicker">{badge}{esc(kicker)}</div><h1 class="lec-title">{esc(p["title"])}</h1>'
            f'<p class="lec-intro">{esc(p["desc"])}</p>{toc}</header>')
    lec = hero + versiones(p, vers) + "".join(cards)
    panels = [("leccion", lec)]
    if "esquema" in sec: panels.append(("esquema", render_esquema(sec["esquema"], lroot, p["title"])))
    if "test" in sec:
        try:
            panels.append(("test", render_test(sec["test"], t, lroot)))
        except ValueError as e:
            sys.exit(f"{p['url']}: {e}")
    if "prueba" in sec: panels.append(("prueba", render_prueba(sec["prueba"], t, lroot)))
    tabs = ""
    if len(panels) > 1:
        tabs = (f'<div class="tabs"><div class="tabs-wrap"><div class="tabs-in" role="tablist" aria-label="{t["tabl"]}" style="--n:{len(panels)}">' + "".join(
            f'<button type="button" class="tab" role="tab" id="t-{kk}" aria-controls="p-{kk}" aria-selected="{"true" if n == 0 else "false"}">{svg(ICONS[kk])}<span>{t["tabs"][kk]}</span></button>'
            for n, (kk, _) in enumerate(panels)) + "</div></div></div>")
    body = "".join(f'<section id="p-{kk}" class="panel" role="tabpanel" aria-labelledby="t-{kk}" tabindex="0"><h2 class="ph">{t["tabs"][kk]}</h2>{h}</section>'
                   for kk, h in panels)
    prev = (f'<a class="lec-pnb" href="{base}{idx[k-1]["url"]}"><small>← {t["prev"]}</small>{esc(idx[k-1]["title"])}</a>' if k else "<span></span>")
    nxt = (f'<a class="lec-pnb next" href="{base}{idx[k+1]["url"]}"><small>{t["next"]} →</small>{esc(idx[k+1]["title"])}</a>' if k + 1 < len(idx) else "<span></span>")
    main = (f'<article class="lec">{body}'
            f'<p class="meta">{t["rev"]} <time datetime="{p["mod"]}">{p["mod"]}</time> · <a href="{base}{p["url"][:-5]}.md">{t["md"]}</a></p><div class="lec-pn">{prev}{nxt}</div></article>')
    ld = ""
    if SITE_URL:
        u = canon(lang, p["rel"])
        g = [{"@type": "TechArticle", "@id": u + "#article", "headline": p["title"], "description": p["desc"], "inLanguage": lang,
              "datePublished": p["created"], "dateModified": p["mod"], "mainEntityOfPage": u, "url": u,
              "author": {"@id": SITE_URL + "/#org"}, "publisher": {"@id": SITE_URL + "/#org"}, "isPartOf": {"@id": SITE_URL + "/#site"},
              "image": SITE_URL + "/assets/og.png", "about": p["stitle"]},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": t["home"], "item": canon(lang, "index.html")},
                 {"@type": "ListItem", "position": 2, "name": p["stitle"], "item": canon(lang, "index.html") + "#" + p["sec"] + ("-error" if p["tipo"] == "error" else "")},
                 {"@type": "ListItem", "position": 3, "name": p["title"], "item": u}]},
             {"@type": "Organization", "@id": SITE_URL + "/#org", "name": SITE, "url": SITE_URL + "/", "logo": SITE_URL + "/assets/icon.svg", "sameAs": ["https://github.com/PowerOfMind/lighthub-dev"]},
             {"@type": "WebSite", "@id": SITE_URL + "/#site", "name": SITE, "url": SITE_URL + "/", "publisher": {"@id": SITE_URL + "/#org"}}]
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>"
    return shell(lang, pages, base, p, p["title"], p["desc"], main, p["rel"], alts, ld, p["url"][:-5] + ".md", tabs=tabs, kick=p["stitle"])

def portada(lang, pages, alts):
    t = T[lang]
    base = "../" * (0 if lang == DEFAULT else 1)
    grupos = {}
    for tipo in ("leccion", "error"):
        cards = []
        for sec, st, d in t["secs"]:
            ps = [p for p in pages if p["sec"] == sec and p["tipo"] == tipo]
            if not ps: continue
            listing = ""
            if len(ps) > 1:
                links = "".join(f'<li><a href="{base}{p["url"]}">{esc(p["title"])}</a></li>' for p in ps)
                label = f"Ver las {len(ps)} guías" if lang == "es" else f"See all {len(ps)} guides"
                listing = f"<details class='guide-list'><summary>{label}</summary><ul>{links}</ul></details>"
            cards.append(f"<section class='card' id='{sec}{'-error' if tipo == 'error' else ''}' data-sec='{sec}'><h2>{esc(st)}</h2>"
                         f"<p>{esc(d) if tipo == 'leccion' else ' · '.join(esc(x['title']) for x in ps[:2])}</p>"
                         f"<a class='btn primary small' href='{base}{ps[0]['url']}'>{esc(ps[0]['title'])}</a>{listing}</section>")
        grupos[tipo] = cards
    examples = "".join(f'<button class="chip" type="button" data-query="{html.escape(term)}">{esc(term)}</button>' for term in t["examples"])
    main = (f"<article class='lec'><header class='lec-hero'><h1 class='lec-title'>{t['lema']}</h1>"
            f"<p class='lec-intro'>{t['hero']}</p>"
            f"<div class='home-search'>{search_box(t, featured=True)}<div class='search-examples'>{examples}</div></div>"
            f"<p class='home-stats'>{len(pages)} {t['st_g']} · {len({p['sec'] for p in pages})} {t['st_s']} · {len(LANGS)} {t['st_l']} (ES / EN)</p></header>"
            f"<h2 class='navt leccion'>{t['tipos']['leccion']}</h2><div class='ov'>{''.join(grupos['leccion'])}</div>"
            + (f"<h2 class='navt error'>{t['tipos']['error']}</h2><p class='sub'>{t['homee']}</p><div class='ov'>{''.join(grupos['error'])}</div>" if grupos["error"] else "")
            + "</article>")
    ld = ""
    if SITE_URL:
        g = [{"@type": "WebSite", "@id": SITE_URL + "/#site", "name": SITE, "url": SITE_URL + "/", "inLanguage": list(LANGS), "description": t["lema"],
              "publisher": {"@id": SITE_URL + "/#org"}},
             {"@type": "Organization", "@id": SITE_URL + "/#org", "name": SITE, "url": SITE_URL + "/", "logo": SITE_URL + "/assets/icon.svg", "sameAs": ["https://github.com/PowerOfMind/lighthub-dev"]}]
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>"
    return shell(lang, pages, base, None, SITE, t["homed"], main, "index.html", alts, ld)

def novedades(lang, pages, vers, alts):
    t = T[lang]
    base = "../" * (0 if lang == DEFAULT else 1)
    path = ROOT / "data" / "fuentes.json"
    src = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    rows = "".join(f"<tr><td><a href='{esc(v.get('url',''))}' rel='noopener' target='_blank'>{esc(k)}</a></td><td>{esc(v.get('ultimo','—'))}</td></tr>"
                   for k, v in src.get("fuentes", {}).items())
    guias = "".join(f"<li><a href='{base}{p['url']}'>{esc(p['title'])}</a>: {esc(p['desc'])}</li>" for p in pages if p["slug"] == "novedades")
    main = (f"<article class='lec'><header class='lec-hero'><div class='lec-kicker'>{SITE}</div><h1 class='lec-title'>{t['newt']}</h1><p class='lec-intro'>{t['newl'].format(d=esc(src.get('checked') or vers.get('checked','—')))}</p></header>"
            f"<h2>{t['newg']}</h2><ul>{guias}</ul><h2>{t['news2']}</h2>"
            f"<div class='tbl'><table><thead><tr><th>{t['src']}</th><th>{t['last']}</th></tr></thead><tbody>{rows}</tbody></table></div></article>")
    return shell(lang, pages, base, None, t["newt"], t["newt"], main, "novedades.html", alts)

def no_encontrada(pages):
    t = T[DEFAULT]
    main = f"<article class='lec'><header class='lec-hero'><h1 class='lec-title'>{t['nf']}</h1><p class='lec-intro'>{t['nfp']}</p><a class='btn primary' href='{PREFIX}index.html'>{t['home']}</a></header></article>"
    return shell(DEFAULT, pages, PREFIX, None, t["nf"], t["nfp"], main, "404.html", {}).replace(
        '<meta name="robots" content="index,follow', '<meta name="robots" content="noindex,follow')

def redirecciones():
    destinos = {"react": "react/react", "angular": "angular/angular",
                "react-native-expo": "react-native/react-native-expo",
                "elegir-framework": "librerias/elegir-framework"}
    for lang in LANGS:
        carpeta = OUT / purl(lang, "frameworks")
        carpeta.mkdir(parents=True, exist_ok=True)
        for anterior, nuevo in destinos.items():
            for ext in ("html", "md"):
                destino = (f"{SITE_URL}/{purl(lang, nuevo)}.{ext}" if SITE_URL
                           else f"../{nuevo}.{ext}")
                destino = html.escape(destino, quote=True)
                puente = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
                          f'<meta name="robots" content="noindex">'
                          f'<meta http-equiv="refresh" content="0; url={destino}">'
                          f'<link rel="canonical" href="{destino}"><title>Redirect</title>{ANALYTICS}</head>'
                          f'<body><a href="{destino}">{destino}</a></body></html>')
                (carpeta / f"{anterior}.{ext}").write_text(puente, encoding="utf-8")


def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    for f in (ROOT / "static").glob("*"):  # ficheros de verificación (Search Console, etc.) en la raíz
        shutil.copyfile(f, OUT / f.name)
    vercel_config = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
    for key in ("buildCommand", "outputDirectory", "installCommand"):
        vercel_config.pop(key, None)
    (OUT / "vercel.json").write_text(json.dumps(vercel_config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    vp = ROOT / "data" / "versions.json"
    vers = json.loads(vp.read_text(encoding="utf-8")) if vp.exists() else {}
    allp = {l: cargar(l) for l in LANGS}
    for l, pages in allp.items():
        ok = {p["rel"][:-5] for p in pages}
        mal = [(p["url"], m) for p in pages for m in re.findall(r"\(@/([^)]+)\)", p["body"]) if m not in ok]
        if mal:
            sys.exit("Enlaces rotos: " + ", ".join(f"{a} -> {b}" for a, b in mal))
    exist = {(p["lang"], p["rel"]) for ps in allp.values() for p in ps} | {(l, r) for l in LANGS for r in ("index.html", "novedades.html", "privacidad.html")}
    def alts(rel): return {l: rel for l in LANGS if (l, rel) in exist}
    sitemap, llms, full = [], [f"# {SITE}", f"> {T[DEFAULT]['lema']}. Short guides checked against official documentation.", ""], []
    for l, pages in allp.items():
        CALLOUTS.update(T[l]["callouts"])
        if l != DEFAULT: (OUT / l).mkdir(exist_ok=True)
        (OUT / purl(l, "index.html")).write_text(portada(l, pages, alts("index.html")), encoding="utf-8")
        (OUT / purl(l, "novedades.html")).write_text(novedades(l, pages, vers, alts("novedades.html")), encoding="utf-8")
        privacy_path = ROOT / "content" / ("privacidad.md" if l == DEFAULT else f"{l}/privacidad.md")
        privacy_meta, privacy_body = parse(privacy_path)
        privacy_title, privacy_desc = privacy_meta["title"], privacy_meta["desc"]
        privacy_base = "../" if l != DEFAULT else ""
        privacy_main = f'<article class="lec"><header class="lec-hero"><h1 class="lec-title">{esc(privacy_title)}</h1></header><section class="lec-s">{md(privacy_body, privacy_base)}</section></article>'
        (OUT / purl(l, "privacidad.html")).write_text(shell(l, pages, privacy_base, None, privacy_title, privacy_desc, privacy_main, "privacidad.html", alts("privacidad.html"), mdurl=purl(l, "privacidad.md")), encoding="utf-8")
        privacy_md = f"# {privacy_title}\n\n{privacy_body}\n"
        (OUT / purl(l, "privacidad.md")).write_text(privacy_md, encoding="utf-8")
        full.append(privacy_md)
        sitemap.append(("privacidad.html", l, git_date(privacy_path.relative_to(ROOT)) or date.today().isoformat()))
        idx = []
        llms += [f"## {LANGS[l][0]}", ""]
        llms += [f"- [{privacy_title}]({(SITE_URL + '/' if SITE_URL else '')}{purl(l, 'privacidad.md')}): {privacy_desc}", ""]
        for sec, st, tipo in [(a, b, k) for k in ("leccion", "error") for a, b, _ in T[l]["secs"]]:
            ps = [p for p in pages if p["sec"] == sec and p["tipo"] == tipo]
            if not ps: continue
            llms.append(f"### {st}" + (f" · {T[l]['tipos']['error']}" if tipo == "error" else ""))
            for p in ps:
                (OUT / purl(l, sec)).mkdir(parents=True, exist_ok=True)
                (OUT / p["url"]).write_text(pagina(p, pages, vers, alts(p["rel"])), encoding="utf-8")
                md_text = f"# {p['title']}\n\n> {p['desc']}\n\nURL: {canon(l, p['rel']) if SITE_URL else p['url']}\nUpdated: {p['mod']}\n\n{p['body']}\n"
                (OUT / (p["url"][:-5] + ".md")).write_text(md_text, encoding="utf-8")
                full.append(md_text)
                llms.append(f"- [{p['title']}]({(SITE_URL + '/' if SITE_URL else '')}{p['url'][:-5]}.md): {p['desc']}")
                txt = re.sub(r"```.*?```", " ", split_sections(p["body"])["leccion"], flags=re.S)
                txt = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", txt)
                txt = re.sub(r"[#*`|>\[\]()-]+", " ", txt)
                idx.append(dict(t=p["title"], s=p["stitle"] + (f" · {T[l]['tipos']['error']}" if tipo == "error" else ""), u=p["url"], d=p["desc"], x=re.sub(r"\s+", " ", txt)[:1500]))
                sitemap.append((p["rel"], l, p["mod"]))
            llms.append("")
        (OUT / purl(l, "search.json")).write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
        sitemap += [("index.html", l, vers.get("checked", "")), ("novedades.html", l, vers.get("checked", ""))]
    redirecciones()
    (OUT / "404.html").write_text(no_encontrada(allp[DEFAULT]), encoding="utf-8")
    (OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    (OUT / "llms-full.txt").write_text("\n\n---\n\n".join(full), encoding="utf-8")
    bots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in
                   ("*", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Google-Extended", "Applebot-Extended"))
    (OUT / "robots.txt").write_text(bots + (f"Sitemap: {SITE_URL}/sitemap.xml\n" if SITE_URL else ""))
    if SITE_URL:
        urls = []
        for rel, l, mod in sitemap:
            al = "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{canon(x, rel)}"/>' for x in alts(rel))
            if DEFAULT in alts(rel): al += f'<xhtml:link rel="alternate" hreflang="x-default" href="{canon(DEFAULT, rel)}"/>'
            urls.append(f"<url><loc>{canon(l, rel)}</loc><lastmod>{mod}</lastmod>{al}</url>")
        (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                         'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + "".join(urls) + "</urlset>")
    print(", ".join(f"{l}: {len(p)} páginas" for l, p in allp.items()), "->", OUT)

if __name__ == "__main__":
    main()
