# LightHub Dev (carpeta `faro`)

Sitio estático generado con Python: guías cortas y buscables para cuando la IA no da la solución. Repo `PowerOfMind/lighthub-dev`; producción en Vercel (proyecto `lighthub-dev`) y copia en GitHub Pages.

## Contexto
- `CONTEXTO.md` (5 KB) solo está en el PC del usuario: este repositorio es público. Si no lo tienes, sigue con las reglas de este fichero. Recoge reglas del usuario, estructura, comandos y decisiones abiertas. Lee siempre la sección «Reglas que ha dado el usuario» (`grep -n -A8 'Reglas que ha dado' CONTEXTO.md`); el resto, solo si la tarea toca despliegue, SEO/GEO o Vercel.
- Preguntar SIEMPRE el nombre del proyecto de Vercel antes de crear o desplegar uno. No borrar nada de Vercel sin visto bueno.
- Todo el contenido en ES y EN completos: mismo nombre de fichero en `content/<seccion>/` y `content/en/<seccion>/`.
- Mantener la estructura visual de Placet; paleta azul de herramientas de desarrollo, clara y oscura. Nada de morado.

## Comandos
- Construir: `python build.py -W error` · validar antes de publicar: `python tools/validar.py` · probar: `python -m http.server 8801 --directory dist`
- Páginas nuevas: ver `plantillas/LEEME.md`.
- Build de producción y despliegue manual: sección «Comandos» de `CONTEXTO.md` (el build borra `dist`: construir antes de desplegar).

## No leer
- `dist/` (generado, 6 MB) y `__pycache__/`.
- `build.py` entero (42 KB): `grep -n` la función que toques y lee por rango.
