---
title: Novedades de SEO y buscadores con IA
desc: Novedades de SEO en 2026 según Google: fin de las FAQ enriquecidas, guía oficial para AI Overviews, llms.txt, informes nuevos y Core Web Vitals.
pkgs: web-vitals
---
Revisado en diciembre de 2026. La noticia del año es que **Google ha publicado su propia guía para aparecer en AI Overviews y AI Mode**, y desmonta buena parte de lo que se vende como GEO.

## Lo que Google dice que puedes ignorar
| Consejo habitual | Qué dice la guía oficial |
|---|---|
| Crear `llms.txt` | Google Search **lo ignora**: ni ayuda ni perjudica. Tenlo si te sirve para otras herramientas |
| Trocear el contenido para la IA | No hace falta, ni hay una longitud ideal |
| Reescribir los textos para los modelos | No hace falta: entienden sinónimos |
| Buscar menciones artificiales en otras webs | Sirve de poco, y los filtros de spam se aplican también a las respuestas con IA |
| Marcado especial de schema.org para IA | No existe. Los datos estructurados siguen valiendo para resultados enriquecidos |
| Una página por cada variante de búsqueda | Puede incumplir la política de abuso de contenido a escala |

Esto vale para **Google**. ChatGPT, Perplexity y otros no han publicado algo equivalente, así que ahí sigue habiendo más incertidumbre.

## Lo que sí pide
1. **Contenido que no sea genérico.** Experiencia propia, datos propios, un punto de vista. Un resumen de lo que ya está en todas partes no aporta motivo para citarte.
2. **Página indexada y con fragmento permitido.** Sin eso no puedes salir en las respuestas con IA.
3. **El sitio incluido en las funciones de IA** en Search Console: compruébalo.
4. **Datos correctos y al día.**

## Cambios que te pueden afectar
| Fecha | Cambio | Qué hacer |
|---|---|---|
| Mayo de 2026 | **Desaparecen los resultados enriquecidos de FAQ** | No añadas `FAQPage` esperando verlos. Quitar el existente no es urgente |
| Abril de 2026 | Nueva política contra **secuestrar el botón Atrás** | Revisa scripts de anuncios y usos de `history.pushState` al cargar |
| Julio de 2026 | Google lleva a tu AMP, no a su caché | Buen momento para plantearte si aún necesitas AMP |
| Junio de 2026 | Cambio de dominio: avisa por cada variante | Usa la herramienta también para `www` y sin `www` |
| Diciembre de 2026 | «Fuentes preferidas» pasa a llamarse **favoritos** | Si tienes el botón, sigue funcionando |

## Medir la visibilidad en IA
Search Console ya da **clics y CTR de las funciones de IA**, grupos de consultas y cuota de impresiones (con qué frecuencia la respuesta enlaza a tu sitio). Antes había que preguntar a mano a cada asistente; para Google, ya no. Para los demás, sigue valiendo [el método manual](@/seo-geo/geo).

## Core Web Vitals
- Los umbrales no cambian: LCP 2,5 s, INP 200 ms, CLS 0,1.
- Las API que miden **LCP e INP están en todos los navegadores principales** desde diciembre de 2025. Tu medición propia ya puede incluir Safari; compárala por navegador antes de alarmarte por un salto.
- **`web-vitals` 6** mide las **navegaciones suaves** (cambios de ruta en una SPA) en Chromium 151 o superior. Hasta ahora, una SPA solo medía la primera carga.
```js
import {onLCP, onINP, onCLS} from 'web-vitals';

const enviar = m => navigator.sendBeacon('/metricas', JSON.stringify({n: m.name, v: m.value, id: m.id}));
onLCP(enviar); onINP(enviar); onCLS(enviar);
```
- **Transiciones entre páginas sin JavaScript**, en los principales navegadores desde diciembre de 2026. Un sitio estático puede sentirse como una app:
```css
@view-transition { navigation: auto; }
```

## Qué hacer esta semana
1. Abre el informe de IA de Search Console y apunta tus cinco páginas con más impresiones.
2. En cada una, añade algo que solo tú puedas contar: una medición, un error que tuviste, una captura.
3. Borra o fusiona las páginas que digan lo mismo que cualquier otra.

> [!AI] Con IA
> Pregunta: «¿Qué hay en esta página que no aparezca ya en la documentación oficial o en los diez primeros resultados?». Si la respuesta es «nada», ese es tu problema de SEO, no las etiquetas.

Fuente: [guía de Google para funciones de IA](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [cambios en la documentación de Search](https://developers.google.com/search/updates), [web-vitals 6](https://github.com/GoogleChrome/web-vitals/blob/main/docs/upgrading-to-v6.md) y [Baseline](https://web.dev/baseline).

=== esquema
# Buscadores con IA
- Guía oficial de Google — es SEO, sin trucos aparte.
- llms.txt — Google lo ignora.
- Contenido no genérico — lo que más pesa a largo plazo.
# Cambios
- FAQ enriquecidas — eliminadas en mayo de 2026.
- Botón Atrás — manipularlo es spam.
# Medición
- Search Console — clics y CTR en funciones de IA.
- web-vitals 6 — navegaciones suaves en Chromium.
=== test
? ¿Qué efecto tiene llms.txt en Google Search?
- Mejora las citas en AI Overviews
* Ninguno: lo ignora
- Penaliza el sitio
! Lo dice su guía; puede servirte para otras herramientas.
? ¿Merece la pena añadir FAQPage para conseguir resultados enriquecidos en Google?
* No, dejaron de mostrarse en mayo de 2026
- Sí, es lo más rápido
- Solo en móvil
! Google retiró también su documentación.
? ¿Dónde ves los clics que llegan desde las funciones de IA de Google?
- En robots.txt
- En Lighthouse
* En Search Console
! Hay informes específicos con clics, CTR y cuota de impresiones.
? Una SPA solo registraba LCP en la primera carga. ¿Qué lo mejora?
* web-vitals 6, con navegaciones suaves en Chromium 151
- Subir el umbral a 4 segundos
- Quitar el router
! En otros navegadores sigue midiéndose solo la carga inicial.
