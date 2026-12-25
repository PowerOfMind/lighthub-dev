---
title: Novedades de JavaScript, TypeScript y Node
desc: Novedades de TypeScript 6 y 7, Node 26, Vite 8, Vitest 5, npm 12 y las funciones de JavaScript que ya puedes usar en todos los navegadores.
pkgs: typescript, vite, vitest, @playwright/test, eslint, npm
---
Revisado en diciembre de 2026. Es el año con más cambios de herramientas en mucho tiempo: compilador de TypeScript nuevo, empaquetador nuevo en Vite y un npm que bloquea scripts. Actualiza **de una en una**, no todo a la vez.

## Mapa rápido
| Herramienta | Vigente | Lo que más se nota |
|---|---|---|
| TypeScript | 7.1 | Compilador nativo; desaparecen opciones antiguas |
| Node | 24 y 26 (LTS) | `Temporal` activado en 26; ejecuta `.ts` sin compilar |
| Vite | 8 | Rolldown y Oxc sustituyen a Rollup y esbuild |
| Vitest | 5 | Limpia los mocks antes de cada prueba |
| ESLint | 10 | Solo configuración plana (`eslint.config.js`) |
| npm | 12 | No ejecuta scripts de dependencias sin permiso |

## TypeScript: pasa por la 6 antes de la 7
La 6.0 (marzo) avisa; la 7.0 (julio) elimina. Lo que más rompe:

| Cambio en la 6 | Síntoma | Arreglo |
|---|---|---|
| `types` vale `[]` | `Cannot find name 'process'` o `'describe'` | `"types": ["node", "vitest/globals"]` según uses |
| `rootDir` vale `.` | Sale `dist/src/index.js` | `"rootDir": "./src"` |
| `strict` vale `true` | Errores de tipos nuevos | Arréglalos, o `"strict": false` mientras migras |
| `moduleResolution: node`, `baseUrl`, `target: es5`, `outFile` | Aviso de obsoleto; en la 7 no existen | `bundler` o `nodenext`; rutas relativas en `paths` |

`"ignoreDeprecations": "6.0"` calla los avisos en la 6, pero no sirve en la 7.

> [!WARN] No todos pueden usar la 7
> Angular 22 y `typescript-eslint` 8 piden una versión anterior a la 6.1. La API para herramientas cambió por completo y volvió en la 7.1, así que muchas aún no se han adaptado. Puedes tener las dos: la 7 para comprobar tipos rápido y la 6 para el resto.

```json
{ "devDependencies": {
  "@typescript/native": "npm:typescript@^7.1.2",
  "typescript": "npm:@typescript/typescript6@^6.0.2" } }
```
Así `npx tsc` es la 7 y `npx tsc6`, la 6.

### Qué añade la 7.1 (diciembre)
- `target` y `lib` **`es2026`**: tipos de `Map.getOrInsert`, `Math.sumPrecise`, `Iterator.concat`.
- Tipos según el atributo de importación, por ejemplo `with { type: "css" }`.
- Base para que Vue, Svelte o Astro integren sus ficheros en el propio `tsc` (*content mappers*): depende de que cada proyecto lo adopte.

## Node
- **26** es LTS desde el 28 de octubre de 2026 (usa **26.15.1 o posterior**: las anteriores tienen un [fallo crítico](@/seguridad/novedades)); **24**, desde 2025. **22** acaba en abril de 2027 y **20** ya no recibe parches.
- **TypeScript sin compilar**: `node app.ts` funciona porque Node borra los tipos (estable desde 24.12). No comprueba tipos ni lee `tsconfig.json`, y no admite `enum` ni otra sintaxis que genere código.

```bash
node --watch servidor.ts   # desarrollo
npx tsc --noEmit           # los tipos se comprueban aparte
```

## JavaScript que ya puedes usar
| Función | Baseline |
|---|---|
| `Object.groupBy`, `Promise.withResolvers`, métodos de `Set` (`union`, `intersection`...) | Ampliamente disponible |
| Métodos de iteradores (`.map`, `.filter`, `.take`), `Promise.try`, `RegExp.escape` | Recién, desde 2025 |
| `Map.getOrInsert`, `Math.sumPrecise`, `Iterator.concat` | Recién, desde 2026 |
| **`Temporal`** y `using` (liberar recursos) | Recién, desde el 14 de diciembre de 2026 |

```js
const hoy = Temporal.Now.plainDateISO();
const entrega = hoy.add({days: 30});
hoy.until(entrega).days;                       // 30, sin líos de zona horaria

const porDia = new Map();
porDia.getOrInsert('lunes', []).push('tarea'); // adiós al if (!has) set
```
«Recién» significa que falta en móviles sin actualizar: añade polyfill si tu público los usa.

## Vite 8 y Vitest 5
- Vite convierte solo la mayoría de opciones de `esbuild` a `oxc`. Si un plugin usa `transformWithEsbuild`, instala `esbuild` aparte.
- El `import x from` de paquetes CommonJS se resuelve distinto. Salida temporal: `legacy.inconsistentCjsInterop: true`.
- Vitest 5 pide Node 22.12 y Vite 6.4. Fallos típicos: contadores de mocks a cero (`clearMocks`), `vi.mock` dentro de un `describe` (ahora lanza) y `-t 'math adds'`, que pasa a ser `-t 'math > adds'`.

## npm 12
```bash
npm install -g npm@12          # Node 26 todavía incluye npm 11
npm install-scripts ls         # qué paquetes quieren ejecutar algo
npm install-scripts approve esbuild
```
Las opciones desconocidas ahora son un error, `npm-shrinkwrap.json` se ignora y las dependencias desde git o una URL están bloqueadas salvo que las permitas.

> [!AI] Con IA
> Pega tu `tsconfig.json` y di «TypeScript 7, moduleResolution bundler». Casi todos los modelos generan aún `"moduleResolution": "node"` y `.eslintrc`.

Fuente: [TypeScript 6.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html), [TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/), [TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/), [TypeScript en Node](https://nodejs.org/api/typescript.html), [calendario de Node](https://github.com/nodejs/Release), [Vite 8](https://vite.dev/guide/migration), [Vitest 5](https://vitest.dev/guide/migration), [npm](https://github.com/npm/cli/blob/latest/CHANGELOG.md) y [Baseline](https://web.dev/baseline).

=== esquema
# TypeScript
- 6.0 — cambia valores por defecto y avisa.
- 7 — compilador nativo sin opciones antiguas.
- types vacío — causa de casi todos los «Cannot find name».
# Entorno
- Node 24 y 26 — las dos LTS recomendables.
- node app.ts — borra tipos, no los comprueba.
- npm 12 — scripts bloqueados por defecto.
# Lenguaje
- Temporal — fechas sin librería en navegadores recientes.
- getOrInsert — valor por defecto en un Map.
=== test
? Tras subir a TypeScript 6 aparece «Cannot find name 'process'». ¿Qué cambia?
* types ahora está vacío: añade "node"
- Node ya no tiene process
- Hay que usar any
! Antes se cargaban todos los paquetes @types.
? ¿Qué hace Node al ejecutar app.ts?
- Compila y comprueba los tipos
* Borra los tipos y ejecuta el JavaScript
- Lee tsconfig.json y genera dist
! La comprobación sigue siendo cosa de tsc.
? ¿Por dónde conviene pasar para llegar a TypeScript 7?
- Directamente desde la 5
- Por Babel
* Por la 6, corrigiendo sus avisos
! La 7 elimina lo que la 6 marca como obsoleto.
? Un paquete nativo no funciona tras instalar con npm 12. ¿Qué revisas primero?
* Si su script de instalación quedó bloqueado
- Si el lockfile está en git
- Si usas ESM
! npm install-scripts ls muestra los pendientes.
