---
tipo: error
title: Errores tras actualizar dependencias a la última versión
desc: Errores tras actualizar npm, TypeScript, Next.js, Vitest, Hono o Prisma: busca tu mensaje o síntoma, mira qué versión lo causa y cómo arreglarlo.
pkgs: npm, typescript, vite, vitest, next, hono, prisma, react-router, eslint
---
**Empieza aquí.** Mira qué cambió de versión mayor con `git diff package.json` y busca el síntoma en la tabla. Si subiste varias a la vez, vuelve atrás y hazlo de una en una.

## Busca tu síntoma
| Síntoma | Lo causa | Arreglo |
|---|---|---|
| `Cannot find name 'process'`, `'fs'` o `'describe'` | TypeScript 6 | Añade `"types": ["node"]` (o el de tu ejecutor de pruebas) |
| El resultado sale en `dist/src/` | TypeScript 6 | `"rootDir": "./src"` |
| Aviso de opción obsoleta: `baseUrl`, `moduleResolution` | TypeScript 6 | `bundler` o `nodenext`; en la 7 dejan de existir |
| Angular o `typescript-eslint` fallan con el TypeScript nuevo | TypeScript 7 | Vuelve a la 6.0 o [instala las dos](@/js-ts/novedades) |
| La app de Android se cierra solo en la versión final | Expo SDK 58 | Activa R8: añade reglas de ProGuard |
| La web de Expo Router no va en alojamiento estático | Expo SDK 58 | `web.output: "static"` |
| Un paquete nativo (sharp, esbuild...) no arranca | npm 12 | `npm install-scripts ls` y aprueba el suyo |
| Una opción de `npm` que funcionaba ahora falla | npm 12 | Las opciones desconocidas ya son error: quítala |
| Falla instalar desde git o desde una URL | npm 12 | `allow-git` y `allow-remote` valen `none` por defecto |
| `next build` falla por la configuración de webpack | Next.js 16 | Migra a Turbopack o usa `next build --webpack` |
| `params` o `cookies()` no devuelven lo esperado | Next.js 16 | Son promesas: `await` |
| `Module not found: react-router-dom` | React Router 8 | Importa de `react-router` |
| Los mocks cuentan menos llamadas | Vitest 5 | `clearMocks` es `true` por defecto |
| `vi.mock` lanza un error | Vitest 5 | Muévelo al nivel superior del fichero |
| No se encuentra `hono/bun`, `hono/vercel`... | Hono 5 | Instala `@hono/bun`, `@hono/vercel`... |
| Los usuarios pierden la sesión al desplegar | Hono 5 | Cambió la firma de las cookies; ocurre una vez |
| `prisma generate` o `migrate dev` no existen | Prisma 8 | Fija `prisma@7` y `@prisma/client@7` |
| ESLint ignora `.eslintrc` | ESLint 10 | Pasa a `eslint.config.js` |
| Un `import x from` de un paquete CommonJS da `undefined` | Vite 8 | Prueba `legacy.inconsistentCjsInterop: true` y avisa al autor |
| Error 400 en la API de Claude | SDK 1.x | Quita `temperature`, `top_p` y `top_k` |

## Causa más probable
1. Una dependencia sin versión fija (`latest`, `^` antes de la 1.0) saltó de mayor.
2. Tu Node es antiguo: muchas piden ya 22.12 o superior.
3. Un plugin aún no admite la versión nueva de la herramienta principal.

## Arreglo
1. Vuelve al último estado que funcionaba:
```bash
git checkout HEAD -- package.json package-lock.json
npm ci
```
2. Mira qué hay pendiente y sube **una** versión mayor:
```bash
npm outdated
npm install vitest@5
```
3. Lee la guía de migración y ejecuta su codemod si existe.
4. Pasa compilación, tipos y pruebas. Haz commit. Repite con la siguiente.

## Cómo comprobar que está arreglado
Borra `node_modules`, ejecuta `npm ci` y repite la build con la versión de Node de tu hosting. Si solo funciona en tu máquina, mira [entorno](@/atascado/entorno-y-red).

## Si no era eso
| Posible causa | Qué revisar |
|---|---|
| Conflicto de versiones | [Dependencias que no cuadran](@/atascado/dependencias) |
| Caché de la herramienta | Borra `.next`, `node_modules/.vite` |
| La IA escribió código de otra versión | [APIs obsoletas o inventadas](@/atascado/versiones-y-apis-inventadas) |

> [!AI] Con IA
> Da la versión de antes y la de después: «subí de Vitest 4 a 5 y falla esto». Con el salto concreto, el modelo busca en la migración correcta en vez de adivinar.

Fuente: [TypeScript 6.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html), [npm](https://github.com/npm/cli/blob/latest/CHANGELOG.md), [Next.js 16](https://nextjs.org/docs/app/guides/upgrading/version-16), [Vitest 5](https://vitest.dev/guide/migration), [Hono 5](https://github.com/honojs/hono/blob/main/docs/MIGRATION.md), [Vite 8](https://vite.dev/guide/migration) y [ESLint 10](https://eslint.org/docs/latest/use/migrate-to-10.0.0).
Relacionado: [novedades en librerías](@/librerias/novedades).

=== esquema
# Método
- Volver atrás — recuperar package.json y lockfile.
- Una cada vez — una versión mayor por commit.
- Codemod — antes que cambiar a mano.
# Sospechosos habituales
- TypeScript 6 — types vacío y rootDir.
- npm 12 — scripts bloqueados.
- Prisma 8 — comandos distintos.
=== test
? Has subido cinco librerías y no compila. ¿Qué haces primero?
- Subir también las demás
* Volver al estado anterior y subirlas de una en una
- Borrar las pruebas que fallan
! Así sabes cuál rompe.
? ¿Qué herramienta deja sin ejecutar el postinstall de un paquete nativo?
* npm 12
- Vite 8
- ESLint 10
! Aprueba el script del paquete si te fías de él.
? prisma generate ha dejado de existir. ¿Por qué?
- Falta Node 26
- El lockfile está dañado
* Se instaló Prisma 8 en un proyecto de Prisma 7
! Fija la versión 7 hasta que planifiques la migración.
