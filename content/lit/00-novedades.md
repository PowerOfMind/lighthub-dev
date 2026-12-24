---
title: Novedades de Lit y Web Components
desc: Novedades de Lit 3.3, su SSR y las pruebas, y qué funciones de Web Components ya funcionan en todos los navegadores sin polyfill en 2026.
pkgs: lit, @lit-labs/ssr, @lit-labs/signals, @lit/react, @web/test-runner
---
Revisado en diciembre de 2026. Lit cambia poco, y eso es una ventaja: la rama vigente sigue siendo **Lit 3** (3.3.3, del 14 de mayo). Lo que ha avanzado mucho es la plataforma: varias piezas que necesitaban polyfill ya no lo necesitan.

> [!WARN] No existe Lit 4
> Hay blogs que describen un «Lit 4» con signals integradas. En npm, `lit` va por la 3.3.3 y no hay ninguna 4.x publicada. Compruébalo con `npm view lit dist-tags`.

## Lit 3.3
- **`useDefault`** en `@property`: el valor inicial no se refleja como atributo, y si se quita el atributo se recupera ese valor.
```ts
@property({reflect: true, useDefault: true}) variant = 'normal';
// <mi-boton> no aparece con variant="normal" en el HTML
```
- Correcciones con decoradores estándar en accesores privados y en la directiva `ref`.

## Qué trae ya el navegador
Estado según Baseline: «ampliamente» significa unos dos años y medio en todos los principales; «recién», que está en sus últimas versiones.

| Función | Estado | Para qué te sirve |
|---|---|---|
| Declarative Shadow DOM | Ampliamente (agosto de 2026) | SSR de componentes sin polyfill |
| `<dialog>` | Ampliamente | Modales sin librería |
| Popover | Recién (enero de 2025) | Menús y avisos por encima de todo |
| Comandos invocadores (`command`, `commandfor`) | Recién (diciembre de 2025) | Abrir un `<dialog>` desde un botón sin JS |
| Registros de elementos con ámbito | Recién (octubre de 2026) | Dos versiones del mismo elemento en una página |
| Posicionamiento con anclas (CSS) | Recién (diciembre de 2026) | Colocar tooltips sin calcular coordenadas |

```html
<button commandfor="aviso" command="show-modal">Abrir</button>
<dialog id="aviso">Hola <button commandfor="aviso" command="close">Cerrar</button></dialog>
```

Los registros con ámbito son la noticia para sistemas de diseño: atacan el clásico `NotSupportedError` de `customElements.define` cuando conviven dos versiones de una librería.

## Herramientas
- **Vite 8.4.6** (Rolldown 1.6) ya transforma los **decoradores estándar**: puedes retirar el plugin de Babel o SWC que usabas para eso. En ficheros `.js`, en desarrollo, hay que activarlo con `oxc.include`.
- **`@web/test-runner` 1.0** (julio de 2026): el cambio importante es que exige Node 22 o superior.
- **`@lit-labs/ssr` 4**: más rápido. Solo rompe si escribiste tu propio `ElementRenderer`. Sigue siendo Lit Labs, es decir, experimental.
- **`@lit-labs/signals` 0.3**: integra la propuesta de signals de TC39. También es experimental: no la pongas en una librería pública.

## ¿Actualizo?
De Lit 3.x a 3.3, sí: es una versión menor. Desde Lit 2, mira [los cambios de la 3](@/lit/ssr-testing-integracion).

> [!AI] Con IA
> Pide «Lit 3.3, paquete `lit`, decoradores de `lit/decorators.js`» y desconfía si menciona Lit 4 o `lit-element`.

Fuente: [cambios de Lit](https://github.com/lit/lit/blob/main/packages/lit/CHANGELOG.md), [Lit Signals](https://lit.dev/docs/data/signals/), [migración de Vite](https://vite.dev/guide/migration) y [Baseline](https://web.dev/baseline).

=== esquema
# Lit
- Lit 3.3 — versión vigente; no hay Lit 4.
- useDefault — el valor inicial no se refleja.
- Lit Labs — SSR y signals siguen siendo experimentales.
# Plataforma
- Declarative Shadow DOM — ampliamente disponible.
- Registros con ámbito — evitan choques de nombres.
- command y commandfor — abrir diálogos sin JavaScript.
=== test
? ¿Cuál es la versión mayor vigente de Lit?
* La 3
- La 4
- La 5
! npm view lit dist-tags lo confirma.
? ¿Qué hace useDefault en una propiedad reflejada?
- Impide cambiarla
* Evita que el valor inicial aparezca como atributo
- La convierte en signal
! Mantiene limpio el HTML y restaura el valor al quitar el atributo.
? ¿Qué problema atacan los registros de elementos con ámbito?
- La hidratación lenta
- Los estilos globales
* Que dos librerías definan la misma etiqueta
! Cada raíz puede tener su propio registro.
? ¿Conviene basar una librería pública en @lit-labs/signals?
* No, es experimental y puede cambiar
- Sí, es estable desde la 0.3
- Solo si usas React
! Lit Labs se publica para recoger opiniones.
