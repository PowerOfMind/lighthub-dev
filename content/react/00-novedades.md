---
title: Novedades de React y Next.js
desc: Novedades de React 19.2 y 19.3 y de Next.js 16, con los cambios que rompen código, ejemplos listos para copiar y cuándo compensa actualizar.
pkgs: react, react-dom, next, react-router, babel-plugin-react-compiler
---
Revisado en diciembre de 2026. Lo importante: **React 19.3** (9 de septiembre) estabiliza las transiciones de vista, **Next.js 16** cambia el modelo de caché y **React Router 8** elimina `react-router-dom`. Si usas Server Components, comprueba además que tienes los parches de seguridad de más abajo.

## React 19.3: lo que puedes usar ya
### Animar con `<ViewTransition>`
Anima la entrada, salida o cambio de lo que envuelve, siempre que la actualización sea una transición. Un `setState` normal no anima.
```jsx
import {ViewTransition, startTransition, useState} from 'react';

export default function Panel() {
  const [abierto, setAbierto] = useState(false);
  return <>
    <button onClick={() => startTransition(() => setAbierto(a => !a))}>Alternar</button>
    {abierto && <ViewTransition><p>Contenido</p></ViewTransition>}
  </>;
}
```
De momento solo funciona en el DOM, no en React Native.

### Contenido solo de navegador con `browser()`
Sustituye al truco de `useEffect` + `mounted`. En el servidor se pinta el `fallback`; en el cliente, el componente.
```jsx
import {Suspense, use} from 'react';
import {browser} from 'react-dom';

function ZonaHoraria() {
  use(browser());
  return <p>{Intl.DateTimeFormat().resolvedOptions().timeZone}</p>;
}
export default () => <Suspense fallback={<p>Cargando</p>}><ZonaHoraria /></Suspense>;
```

### También en 19.3 y 19.2
| Novedad | Para qué |
|---|---|
| `ref` en `<Fragment>` | Medir o enfocar un grupo de elementos sin un `div` de más |
| Transiciones independientes | Una transición lenta ya no retrasa a las demás |
| `<Activity>` (19.2) | Ocultar una pantalla conservando su estado |
| `useEffectEvent` (19.2) | Leer el último valor en un efecto sin añadirlo a las dependencias |
| React Compiler 1.0 | Memorización automática: menos `useMemo` y `useCallback` a mano |

## Next.js 16: qué se rompe al actualizar
| Antes | Ahora |
|---|---|
| Webpack por defecto | **Turbopack** en `next dev` y `next build`. Si tienes configuración de webpack, `next build` falla: migra o usa `--webpack` |
| `params.slug`, `cookies()` síncronos | Solo asíncronos: `const {slug} = await params` |
| `middleware.ts` | `proxy.ts`, función `proxy`, en Node (sin runtime edge) |
| `experimental.ppr` | `cacheComponents: true` |
| `revalidateTag('posts')` | `revalidateTag('posts', 'max')`; `updateTag` si el usuario debe ver su cambio al instante |
| `next lint` | ESLint directamente |

```bash
npx @next/codemod@canary upgrade latest
npx @next/codemod@canary next-async-request-api .
```
Mínimos: Node 20.9 y TypeScript 5.1.

### La caché, en una regla
Con `cacheComponents: true` nada se cachea si no lo pides:
```tsx
import {cacheLife} from 'next/cache';

export async function getProductos() {
  'use cache';
  cacheLife('hours');
  return db.query('SELECT * FROM productos');
}
```
Lo que deba ser fresco en cada petición va sin `'use cache'` y dentro de `<Suspense>`. `'use cache'` guarda en memoria; `'use cache: remote'` usa una caché compartida entre instancias.

### Next.js 16.5 (2 de diciembre)
- Compilación en frío con Turbopack unas 4 veces más rápida, según las pruebas de Vercel con su panel.
- `'use cache: remote'` conserva las entradas entre despliegues si la función no ha cambiado.
- `next build --analyze` genera el informe de tamaños en la misma compilación.
- `<Link prefetch="navigation">` precarga más contenido en los enlaces que casi seguro se pulsarán.
- **Aviso**: Next.js 17 (principios de 2027) [eliminará webpack](https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack). La rama 16 tendrá parches al menos 18 meses más.
- Experimental: rutas escritas en Go y un modo seguro para optimizar imágenes.

## React Router 8
Exige React 19.2.7, Node 22.22 y Vite 7 o superior, y solo se publica como ESM. Cambia los imports de `react-router-dom` por `react-router` (y `react-router/dom`). En `meta`, usa `loaderData` en vez de `data`.

> [!SEC] Comprueba tu versión hoy
> **CVE-2025-55182** (gravedad 10 sobre 10) permitía ejecutar código en el servidor sin autenticación en apps con React Server Components, incluidas las de Next.js. Después llegaron más parches (el último de esa serie, en enero de 2026). Además, el **15 de diciembre de 2026** Next.js corrigió varios fallos de gravedad alta (fuga de credenciales en redirecciones de Server Actions, caídas por imágenes manipuladas). Necesitas **16.5.2 o 15.5.31, o posterior**.
> No protejas rutas solo en `proxy.ts`: Next.js ya no considera vulnerabilidad saltárselo. Comprueba los permisos junto a los datos.

## ¿Actualizo?
- **React 19.x a 19.3**: sí, es una versión menor.
- **Next 15 a 16**: sí, pero en una rama y con el codemod. Reserva tiempo si tienes webpack personalizado o PPR experimental.
- **React 18**: primero [la migración a 19](@/react/migrar-de-react-18-a-19).

> [!AI] Con IA
> Las IA siguen escribiendo `middleware.ts`, `params` sin `await` y `react-router-dom`. Dile «Next.js 16 con cacheComponents, React 19.3, React Router 8» y ejecuta `npx @next/codemod@canary agents-md` para que tu `AGENTS.md` apunte a la documentación de tu versión.

Fuente: [React 19.3](https://react.dev/blog/2026/09/09/react-19-3), [aviso de seguridad de React](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components), [migrar a Next.js 16](https://nextjs.org/docs/app/guides/upgrading/version-16), [parches de diciembre](https://nextjs.org/blog/december-2026-security-release), [Next.js 16.5](https://nextjs.org/blog/next-16-5) y [cambios de React Router](https://github.com/remix-run/react-router/blob/main/CHANGELOG.md).

=== esquema
# React 19.3
- ViewTransition — anima cambios hechos dentro de una transición.
- browser() — excluye un componente del renderizado en servidor.
- Refs en Fragment — sin div adicional.
# Next.js 16
- Turbopack — por defecto en desarrollo y producción.
- proxy.ts — sustituye a middleware.ts.
- use cache — solo se cachea lo que marcas.
# Seguridad
- CVE-2025-55182 — actualiza si usas Server Components.
=== test
? Envuelves un panel en ViewTransition y no se anima al abrirlo. ¿Qué falta?
- Importarlo de react-dom
* Hacer el cambio de estado dentro de startTransition
- Añadir una key aleatoria
! Las actualizaciones que no son transiciones no se animan.
? En Next.js 16, ¿cómo se lee params en una página?
* Con await, porque es asíncrono
- Directamente, como en Next.js 14
- Con useParams en el servidor
! El acceso síncrono se eliminó en la versión 16.
? Con cacheComponents activado, ¿qué se cachea?
- Todas las peticiones fetch
- Nada, nunca
* Solo lo que marcas con 'use cache'
! Lo demás se resuelve en cada petición, dentro de Suspense.
? ¿Qué paquete desaparece en React Router 8?
- react-router
* react-router-dom
- @react-router/dev
! Se importa todo desde react-router y react-router/dom.
