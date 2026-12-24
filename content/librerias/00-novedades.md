---
title: Novedades en librerías: qué ha cambiado de versión
desc: Últimas versiones de las librerías web más usadas, con los cambios que rompen código en Hono 5, Prisma 8, AI SDK 7, Storybook 11 y otras.
pkgs: hono, prisma, ai, react-router, storybook, zod, tailwindcss, eslint, @tanstack/react-query, motion, astro, @sveltejs/kit, @nestjs/core, jotai, fastify, web-vitals
---
Revisado en diciembre de 2026 con el registro de npm. La tabla dice **qué ha saltado de versión mayor este año** y si te afecta. Las versiones exactas están al final de la página y se actualizan cada semana.

## Han cambiado de versión mayor en 2026
| Librería | Mayor | Desde | Qué mirar |
|---|---|---|---|
| Prisma | 8 | diciembre | Reescrita: **no es una actualización normal** (ver abajo) |
| Hono | 5 | 8 de diciembre | Solo ESM, Node 22.12, adaptadores en `@hono/*` |
| Motion | 15 | 4 de diciembre | Lee su registro de cambios antes de subir |
| Storybook | 11 | 1 de diciembre | Fuera `@storybook/codemod`: usa `storybook migrate` |
| SvelteKit | 3 | octubre | Pide Vite 8 y TypeScript 6 o 7.1 |
| Jotai | 3 | septiembre | Pide Node 22.12 y React 18 |
| Vitest | 5 | septiembre | [Detalle](@/js-ts/novedades) |
| NestJS | 12 | agosto | Pide Node 20 |
| web-vitals | 6 | julio | Navegaciones suaves; [detalle](@/seo-geo/novedades) |
| AI SDK (`ai`) | 7 | junio | Solo ESM, renombra media API |
| React Router | 8 | junio | [Detalle](@/react/novedades) |
| Astro | 7 | junio | Pide Node 22 |
| ESLint | 10 | febrero | Desaparece `.eslintrc` |

**Siguen en la misma mayor**, actualiza sin miedo: Zod 4, Tailwind CSS 4, TanStack Query 5, Zustand 5, Express 5, Fastify 5, date-fns 4, Drizzle 0.45 (la 1.0 está en candidata).

## Prisma 8: párate antes de instalar
`npm install prisma` ya instala la 8, que **no es compatible con un proyecto de Prisma 7**: otro formato de esquema, otros comandos (`npx prisma orm init`) y soporte para PostgreSQL y MongoDB. Prisma 7 tendrá mantenimiento durante 18 meses.
```bash
npm install prisma@7 @prisma/client@7    # proyecto existente: fija la 7
npx prisma@7 migrate dev                 # nunca «npx prisma» a secas
```
Para un proyecto nuevo con PostgreSQL, la 8 tiene sentido. Para uno en producción, espera y prueba en una rama.

## Hono 5
```ts
// antes
import { serveStatic } from 'hono/bun';
const body = await c.req.json();                    // any
// ahora
import { serveStatic } from '@hono/bun';
const body = await c.req.json<{ name: string }>();  // unknown si no lo tipas
```
Las cookies firmadas con la 4 **dejan de ser válidas**: tus usuarios perderán la sesión una vez. Avisa o despliega en hora valle.

## AI SDK 7
`system` pasa a `instructions`, `onFinish` a `onEnd`, `fullStream` a `stream` y `stepCountIs` a `isStepCount`. Hay codemod:
```bash
npx @ai-sdk/codemod v7
```

## Tailwind CSS 4.2 y 4.3
Sin cambios que rompan. Llegan utilidades de barras de desplazamiento (`scrollbar-thin`, `scrollbar-thumb-*`), `scrollbar-gutter-*`, `zoom-*`, tamaños lógicos (`inline-*`, `block-*`) y plugin oficial de webpack.

## Playwright 1.63 a 1.66
Bloqueos con nombre para pruebas que comparten recurso (`{lock: 'usuario'}`), reintentos según el mensaje de error, un servidor por proyecto y `locator.visible()` en vez de `:visible`.

## Cómo decidir si actualizas
1. ¿Hay un fallo de seguridad en tu versión? Actualiza ya.
2. ¿Es menor o parche? Actualiza y pasa las pruebas.
3. ¿Es mayor? Rama aparte, una librería cada vez, guía de migración delante.
4. ¿Acaba de salir? Espera al segundo o tercer parche si no la necesitas.

> [!AI] Con IA
> Antes de pedir código, ejecuta `npm ls --depth=0` y pega el resultado. Los modelos conocen mejor la versión anterior de casi todo lo de esta tabla.

Fuente: [migrar a Hono 5](https://github.com/honojs/hono/blob/main/docs/MIGRATION.md), [Prisma 8](https://github.com/prisma/prisma), [AI SDK 7](https://ai-sdk.dev/docs/migration-guides/migration-guide-7-0), [Tailwind CSS](https://github.com/tailwindlabs/tailwindcss/blob/main/CHANGELOG.md), [Storybook 11](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md) y [Playwright](https://playwright.dev/docs/release-notes).

=== esquema
# Con cuidado
- Prisma 8 — fija la 7 en proyectos existentes.
- Hono 5 — ESM, adaptadores aparte y cookies firmadas nuevas.
- AI SDK 7 — renombra opciones; usa el codemod.
# Sin sobresaltos
- Zod 4, Tailwind 4, TanStack Query 5 — misma versión mayor.
# Método
- Una librería cada vez — en una rama y con pruebas.
=== test
? Tienes un proyecto con Prisma 7 y ejecutas npm install prisma. ¿Qué pasa?
- Se actualiza sin cambios
* Instala la 8, que no es compatible con tu proyecto
- Falla porque no existe
! Fija prisma@7 y @prisma/client@7.
? ¿Qué efecto tiene Hono 5 en las cookies firmadas existentes?
* Dejan de verificarse
- Se convierten solas
- Pasan a localStorage
! La firma incluye ahora el nombre de la cookie.
? ¿Cuál es el orden sensato con varias versiones mayores pendientes?
- Todas en un commit
- Esperar a que las haga la IA
* De una en una, con pruebas entre medias
! Así sabes qué cambio rompió qué.
