---
title: What's new in JavaScript, TypeScript and Node
desc: What's new in TypeScript 6 and 7, Node 26, Vite 8, Vitest 5 and npm 12, and the JavaScript features you can now use in every browser.
pkgs: typescript, vite, vitest, @playwright/test, eslint, npm
---
Reviewed in December 2026. It is the busiest year for tooling in a long time: a new TypeScript compiler, a new bundler inside Vite and an npm that blocks scripts. Upgrade **one at a time**, not all at once.

## Quick map
| Tool | Current | What you notice most |
|---|---|---|
| TypeScript | 7.1 | Native compiler; old options are gone |
| Node | 24 and 26 (LTS) | `Temporal` enabled in 26; runs `.ts` without compiling |
| Vite | 8 | Rolldown and Oxc replace Rollup and esbuild |
| Vitest | 5 | Clears mocks before every test |
| ESLint | 10 | Flat config only (`eslint.config.js`) |
| npm | 12 | Does not run dependency scripts without permission |

## TypeScript: go through 6 before 7
6.0 (March) warns; 7.0 (July) removes. What breaks most:

| Change in 6 | Symptom | Fix |
|---|---|---|
| `types` is `[]` | `Cannot find name 'process'` or `'describe'` | `"types": ["node", "vitest/globals"]` depending on what you use |
| `rootDir` is `.` | You get `dist/src/index.js` | `"rootDir": "./src"` |
| `strict` is `true` | New type errors | Fix them, or `"strict": false` while migrating |
| `moduleResolution: node`, `baseUrl`, `target: es5`, `outFile` | Deprecation warning; gone in 7 | `bundler` or `nodenext`; relative paths in `paths` |

`"ignoreDeprecations": "6.0"` silences the warnings in 6 but does not work in 7.

> [!WARN] Not everyone can use 7
> Angular 22 and `typescript-eslint` 8 ask for a version below 6.1. The API for tools changed completely and only came back in 7.1, so many have not adapted yet. You can have both: 7 to check types fast and 6 for everything else.

```json
{ "devDependencies": {
  "@typescript/native": "npm:typescript@^7.1.2",
  "typescript": "npm:@typescript/typescript6@^6.0.2" } }
```
That way `npx tsc` is 7 and `npx tsc6` is 6.

### What 7.1 adds (December)
- `target` and `lib` **`es2026`**: types for `Map.getOrInsert`, `Math.sumPrecise`, `Iterator.concat`.
- Types based on the import attribute, for example `with { type: "css" }`.
- Groundwork for Vue, Svelte or Astro to plug their files into `tsc` itself (*content mappers*): it depends on each project adopting it.

## Node
- **26** has been LTS since 28 October 2026 (use **26.15.1 or later**: earlier ones have a [critical flaw](@/seguridad/novedades)); **24**, since 2025. **22** ends in April 2027 and **20** no longer gets patches.
- **TypeScript without compiling**: `node app.ts` works because Node strips the types (stable since 24.12). It does not check types or read `tsconfig.json`, and does not support `enum` or other syntax that generates code.

```bash
node --watch server.ts     # development
npx tsc --noEmit           # types are checked separately
```

## JavaScript you can use now
| Feature | Baseline |
|---|---|
| `Object.groupBy`, `Promise.withResolvers`, `Set` methods (`union`, `intersection`...) | Widely available |
| Iterator methods (`.map`, `.filter`, `.take`), `Promise.try`, `RegExp.escape` | Newly, since 2025 |
| `Map.getOrInsert`, `Math.sumPrecise`, `Iterator.concat` | Newly, since 2026 |
| **`Temporal`** and `using` (releasing resources) | Newly, since 14 December 2026 |

```js
const today = Temporal.Now.plainDateISO();
const due = today.add({days: 30});
today.until(due).days;                        // 30, no time zone trouble

const byDay = new Map();
byDay.getOrInsert('monday', []).push('task'); // goodbye if (!has) set
```
"Newly" means it is missing on phones that have not been updated: add a polyfill if your audience uses them.

## Vite 8 and Vitest 5
- Vite converts most `esbuild` options to `oxc` on its own. If a plugin uses `transformWithEsbuild`, install `esbuild` separately.
- `import x from` a CommonJS package resolves differently. Temporary way out: `legacy.inconsistentCjsInterop: true`.
- Vitest 5 needs Node 22.12 and Vite 6.4. Typical failures: mock counters back to zero (`clearMocks`), `vi.mock` inside a `describe` (now throws) and `-t 'math adds'`, which becomes `-t 'math > adds'`.

## npm 12
```bash
npm install -g npm@12          # Node 26 still bundles npm 11
npm install-scripts ls         # which packages want to run something
npm install-scripts approve esbuild
```
Unknown flags are now an error, `npm-shrinkwrap.json` is ignored, and dependencies from git or a URL are blocked unless you allow them.

> [!AI] With AI
> Paste your `tsconfig.json` and say "TypeScript 7, moduleResolution bundler". Most models still generate `"moduleResolution": "node"` and `.eslintrc`.

Source: [TypeScript 6.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html), [TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/), [TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/), [TypeScript in Node](https://nodejs.org/api/typescript.html), [Node schedule](https://github.com/nodejs/Release), [Vite 8](https://vite.dev/guide/migration), [Vitest 5](https://vitest.dev/guide/migration), [npm](https://github.com/npm/cli/blob/latest/CHANGELOG.md) and [Baseline](https://web.dev/baseline).

=== esquema
# TypeScript
- 6.0 — changes defaults and warns.
- 7 — native compiler without the old options.
- Empty types — the cause of most "Cannot find name" errors.
# Environment
- Node 24 and 26 — the two recommended LTS lines.
- node app.ts — strips types, does not check them.
- npm 12 — scripts blocked by default.
# Language
- Temporal — dates without a library in recent browsers.
- getOrInsert — default value in a Map.
=== test
? After moving to TypeScript 6 you get "Cannot find name 'process'". What changed?
* types is now empty: add "node"
- Node no longer has process
- You have to use any
! Previously every @types package was loaded.
? What does Node do when running app.ts?
- It compiles and checks types
* It strips the types and runs the JavaScript
- It reads tsconfig.json and generates dist
! Checking is still tsc's job.
? Which way should you go to reach TypeScript 7?
- Straight from 5
- Through Babel
* Through 6, fixing its warnings
! 7 removes what 6 deprecates.
? A native package does not work after installing with npm 12. What do you check first?
* Whether its install script was blocked
- Whether the lockfile is in git
- Whether you use ESM
! npm install-scripts ls shows the pending ones.
