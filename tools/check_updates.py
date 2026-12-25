#!/usr/bin/env python3
"""Vigilante de novedades (sin dependencias).

Actualiza siempre los datos que muestra el sitio (data/versions.json y data/fuentes.json), pero solo
AVISA de lo que obliga a revisar una página:
  1. Seguridad: avisos altos o críticos nuevos de npm para los paquetes citados en `pkgs:`, y parches
     de seguridad de Node.js y Next.js.
  2. Versiones mayores (incluye 0.x -> 0.y y pasar de candidata a estable).
  3. Modelos de IA nuevos de Anthropic, OpenAI y Google.
  4. Anuncios concretos de una fuente: los títulos que casan con su campo `avisa` en fuentes.json.
  5. Una fuente que lleva 3 ejecuciones seguidas fallando: si no, el vigilante se queda ciego sin decirlo.

Lo demás (menores y parches) queda en data/resumen.md, que el flujo enseña en el resumen de la ejecución.
data/changes.md solo existe si hay algo que avisar. La memoria está en data/vigilante.json: lo que se ve
por primera vez en una fuente nueva se apunta sin avisar.

Uso: python tools/check_updates.py
"""
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = {"User-Agent": "lighthub-vigilante/2.0 (+https://github.com)"}
NPM = "https://registry.npmjs.org"
FALLOS_MAX = 3

MODELOS = {
    "Anthropic": ("https://platform.claude.com/docs/en/about-claude/models/overview.md",
                  r"\bclaude-(?:fable|opus|sonnet|haiku)-\d+(?:-\d)?\b(?!-?\d)"),
    "OpenAI": ("https://developers.openai.com/api/docs/models.md",
               r"/api/docs/models/((?:gpt|o\d)[\w.-]*?)(?:\.md)?\)"),
    "Google": ("https://blog.google/innovation-and-ai/models-and-research/gemini-models/rss/",
               r"<title>(?:<!\[CDATA\[)?\s*((?:Introducing (?:Gemini|Nano Banana|Veo)|(?:Gemini|Nano Banana|Veo) [\w. ]*\d)[^<\]]*)"),
}


def get(url, data=None, timeout=20):
    cab = dict(UA, **({"Content-Type": "application/json"} if data else {}))
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=cab), timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def leer(nombre, defecto):
    p = DATA / nombre
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else defecto


def guardar(nombre, obj, orden=False):
    (DATA / nombre).write_text(json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=orden), encoding="utf-8")


def paquetes():
    """{paquete: [páginas en español que lo citan]}"""
    out = {}
    for f in sorted((ROOT / "content").rglob("*.md")):
        rel = f.relative_to(ROOT).as_posix()
        m = re.search(r"^pkgs:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
        for p in (m.group(1).split(",") if m else []):
            p = p.strip().strip('"')
            if p:
                out.setdefault(p, [])
                if not rel.startswith("content/en/"):
                    out[p].append(rel)
    return out


def es_mayor(old, new):
    """¿Cambia la parte de la versión que puede romper código?"""
    if "-" in old and "-" not in new:
        return True  # de candidata a estable
    a, b = (v.split("-")[0].split(".") for v in (old, new))
    return a[0] != b[0] or (a[0] == "0" and a[1:2] != b[1:2])


def titulos(xml):
    """Títulos de las entradas de un feed Atom o RSS, de la más nueva a la más antigua."""
    out = []
    for _, bloque in re.findall(r"<(entry|item)[\s>](.*?)</\1>", xml, re.S):
        t = re.search(r"<title[^>]*>(.*?)</title>", bloque, re.S)
        if t:
            out.append(html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", t.group(1))).strip())
    return out


def nuevos(lista, ultimo):
    """Entradas publicadas desde `ultimo`. Si ya no está en el feed, solo la primera."""
    if not ultimo or not lista:
        return []
    return lista[:lista.index(ultimo)] if ultimo in lista else lista[:1]


def paginas(rels):
    return " · revisar: " + ", ".join(f"`{r}`" for r in rels[:6]) + (f" y {len(rels) - 6} más" if len(rels) > 6 else "") if rels else ""


def revisar_paquetes(pkgs, vers, estado, avisos, menores, fallo):
    consulta = {}
    for p, rels in sorted(pkgs.items()):
        try:
            v = json.loads(get(f"{NPM}/{urllib.parse.quote(p, safe='@')}/latest"))["version"]
        except Exception as e:
            fallo(f"npm {p}", e)
            continue
        fallo(f"npm {p}", None)
        old = vers["pkgs"].get(p, {}).get("v")
        if old and old != v:
            if es_mayor(old, v):
                avisos["mayores"].append(f"- `{p}`: {old} → **{v}**{paginas(rels)}")
            else:
                menores.append(f"- `{p}`: {old} → {v}")
        vers["pkgs"][p] = {"v": v}
        # La anterior, la actual y el inicio de su rama: así cuenta un aviso aunque el parche ya haya salido.
        n = v.split("-")[0].split(".")
        consulta[p] = sorted({x for x in (old, v, f"{n[0]}.0.0", f"{n[0]}.{n[1]}.0") if x})
    if not consulta:
        return
    try:
        res = json.loads(get(f"{NPM}/-/npm/v1/security/advisories/bulk", json.dumps(consulta).encode()))
    except Exception as e:
        return fallo("avisos de seguridad de npm", e)
    fallo("avisos de seguridad de npm", None)
    vistos = estado.setdefault("seguridad", {})
    for p, lista in sorted(res.items()):
        primera = p not in vistos
        ya = set(vistos.get(p, []))
        for a in lista:
            if a["severity"] in ("high", "critical") and not primera and a["url"] not in ya:
                grav = {"high": "alta", "critical": "CRÍTICA"}[a["severity"]]
                avisos["seguridad"].append(f"- `{p}` · gravedad {grav} · [{a['title']}]({a['url']}) · afecta a `{a['vulnerable_versions']}`{paginas(pkgs[p])}")
        vistos[p] = sorted(ya | {a["url"] for a in lista})
    for p in consulta:
        vistos.setdefault(p, [])


def revisar_modelos(estado, avisos, fallo):
    vistos = estado.setdefault("modelos", {})
    for empresa, (url, patron) in MODELOS.items():
        try:
            hay = {html.unescape(m).strip() for m in re.findall(patron, get(url))}
            if not hay:
                raise ValueError("la página ya no tiene el formato esperado")
        except Exception as e:
            fallo(f"modelos de {empresa}", e)
            continue
        fallo(f"modelos de {empresa}", None)
        if empresa in vistos:
            avisos["modelos"] += [f"- **{empresa}**: `{m}`" for m in sorted(hay - set(vistos[empresa]))]
        vistos[empresa] = sorted(hay | set(vistos.get(empresa, [])))


def revisar_fuentes(fu, avisos, menores, fallo):
    for nombre, s in fu["fuentes"].items():
        try:
            lista = titulos(get(s["url"]))
            if not lista:
                raise ValueError("el feed no tiene entradas")
        except Exception as e:
            fallo(nombre, e)
            continue
        fallo(nombre, None)
        for t in nuevos(lista, s.get("ultimo")):
            linea = f"- **{nombre}**: {t}"
            if s.get("avisa") and re.search(s["avisa"], t):
                avisos["seguridad" if re.search(r"(?i)securit|vulnerab", t) else "anuncios"].append(linea)
            else:
                menores.append(linea)
        s["ultimo"] = lista[0]


def main():
    hoy = date.today().isoformat()
    vers, fu, estado = leer("versions.json", {"pkgs": {}}), leer("fuentes.json", {"fuentes": {}}), leer("vigilante.json", {})
    avisos = {"seguridad": [], "mayores": [], "modelos": [], "anuncios": [], "fallos": []}
    menores, cuenta = [], estado.setdefault("fallos", {})

    def fallo(que, error):
        if error is None:
            cuenta.pop(que, None)
            return
        cuenta[que] = cuenta.get(que, 0) + 1
        print(f"! {que}: {error}", file=sys.stderr)
        if cuenta[que] == FALLOS_MAX:
            avisos["fallos"].append(f"- {que}: {error}")

    pkgs = paquetes()
    vers["pkgs"] = {k: v for k, v in vers["pkgs"].items() if k in pkgs}
    revisar_paquetes(pkgs, vers, estado, avisos, menores, fallo)
    revisar_modelos(estado, avisos, fallo)
    revisar_fuentes(fu, avisos, menores, fallo)

    vers["checked"] = fu["checked"] = hoy
    guardar("versions.json", vers, True)
    guardar("fuentes.json", fu)
    guardar("vigilante.json", estado, True)

    titulo = {"seguridad": "🔴 Seguridad", "mayores": "Versiones mayores", "modelos": "Modelos de IA nuevos (revisar `content/ia/01-ultimos-modelos-de-ia.md` y `content/tokens/00-novedades.md`)",
              "anuncios": "Anuncios", "fallos": f"Fuentes que llevan {FALLOS_MAX} ejecuciones fallando"}
    texto = "\n\n".join(f"### {titulo[k]}\n" + "\n".join(v) for k, v in avisos.items() if v)
    (DATA / "changes.md").unlink(missing_ok=True)
    if texto:
        (DATA / "changes.md").write_text(f"**Detectado el {hoy}**\n\n{texto}\n\nCada página citada tiene su pareja en `content/en/`.\n", encoding="utf-8")
    resumen = (texto or "Nada que revisar.") + (f"\n\n### Menores y parches ({len(menores)}): no requieren nada\n" + "\n".join(menores) if menores else "")
    (DATA / "resumen.md").write_text(resumen + "\n", encoding="utf-8")
    print(f"{len(vers['pkgs'])} paquetes, {len(fu['fuentes'])} fuentes: {sum(map(len, avisos.values()))} avisos, {len(menores)} cambios menores")


if __name__ == "__main__":
    main()
