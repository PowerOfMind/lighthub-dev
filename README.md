# LightHub Dev

Atajos para cuando la IA no te da la solución: guías cortas de Lit, JS/TS, React, Angular, React Native y Expo, IA y agentes, ahorro de tokens y costes, seguridad con IA y SEO/GEO. Sitio **estático** (HTML generado, sin dependencias de ejecución).

## Uso
```bash
python build.py                 # genera dist/
python -m http.server 8793 -d dist
python tools/check_updates.py   # comprueba versiones, seguridad, modelos de IA y fuentes oficiales
python tools/test_vigilante.py  # pruebas del vigilante, sin red
```

## Contenido
Cada página tiene pestañas: **Lección** (Markdown), **Esquema**, **Test** y **Pruébalo** (código editable que se ejecuta en un iframe aislado). Se escriben en el mismo `.md` tras marcadores `=== esquema`, `=== test`, `=== prueba` (formato en cualquier página de `content/lit/`).
Idiomas: español en la raíz y otros en `content/<lang>/<seccion>/` con el **mismo nombre de fichero**; el selector solo enlaza a traducciones que existen. Añadir un idioma: entrada en `LANGS` y `T` de `build.py`.
`content/<seccion>/<NN-slug>.md` con cabecera `title`, `desc`, `pkgs` (paquetes npm cuya versión se muestra y vigila) y `updated` (opcional). Callouts: `> [!TIP]`, `[!WARN]`, `[!AI]`, `[!SEC]`, `[!NOTE]`. Enlaces internos: `(@/seccion/slug)`; el build falla si alguno está roto.
Cada sección (salvo `atascado`) abre con `00-novedades.md`: qué ha cambiado, qué se rompe y si compensa actualizar. Es lo que hay que revisar cuando el vigilante abre una incidencia; `novedades.html` las enlaza todas.
Las secciones se declaran en `T` de `build.py` para cada idioma; el nombre del sitio, en `SITE`.

## Cómo se mantiene al día
- `.github/workflows/vigilante.yml` (lunes y jueves): ejecuta `tools/check_updates.py`, guarda los datos y redespliega. **Solo avisa** de seguridad alta o crítica, versiones mayores, modelos de IA nuevos (Anthropic, OpenAI, Google), anuncios que casen con el campo `avisa` de cada fuente y fuentes que fallan tres veces seguidas. Menores y parches van al resumen de la ejecución.
- Los avisos se acumulan en **una** incidencia abierta con la etiqueta `vigilante`. Al cerrarla, el siguiente aviso abre otra. Cada línea dice qué páginas revisar.
- `.github/workflows/pages.yml`: construye y publica en GitHub Pages en cada push a `main`.
- Añadir una fuente: entrada en `data/fuentes.json` con `url` (Atom o RSS) y, si debe avisar, `avisa` (expresión regular sobre el título). `data/vigilante.json` es su memoria: no se edita a mano.

## Despliegue

El proyecto de Vercel `lighthub-dev`, conectado a `PowerOfMind/lighthub-dev`, construye y despliega producción con cada push a `main`. La configuración de la raíz ejecuta primero `python3 tools/validar.py` y después `SITE_URL=https://lighthub-dev.vercel.app python3 build.py`, sin instalar dependencias (si el validador falla, no se publica nada), y publica `dist/`. GitHub Pages también se publica con cada push a `main`.

Para desplegar manualmente en Vercel, construye primero con `ANALYTICS=1 SITE_URL=https://lighthub-dev.vercel.app` (la analítica solo se incluye en Vercel, donde existe la variable `VERCEL`, o con `ANALYTICS=1`) y después, desde `dist/`, ejecuta `vercel link --yes --project lighthub-dev` y `vercel deploy --prod --yes`. El generador elimina las opciones de construcción del `vercel.json` de `dist/` y conserva las cabeceras y redirecciones.

En Vercel se mide el número de visitas con Vercel Web Analytics, sin cookies ni identificación de personas, mediante datos agregados y sin fingerprinting persistente. GitHub Pages no incluye esta analítica. Más información en la página de privacidad.

## SEO/GEO del propio sitio
Título y descripción únicos, canonical, Open Graph, JSON-LD `TechArticle`, `sitemap.xml`, `robots.txt` y `llms.txt` (con `SITE_URL` definido).

## Añadir contenido nuevo
Usa las plantillas: `plantillas/LEEME.md` explica el flujo (`python tools/nueva_pagina.py`, `python tools/validar.py`, `python build.py -W error`).
