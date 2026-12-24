---
tipo: error
title: Errors after upgrading dependencies to the latest version
desc: Errors after upgrading npm, TypeScript, Next.js, Vitest, Hono or Prisma: find your message or symptom, see what caused it and how to fix it.
pkgs: npm, typescript, vite, vitest, next, hono, prisma, react-router, eslint
---
**Start here.** See what changed major version with `git diff package.json` and look up the symptom in the table. If you upgraded several at once, go back and do them one by one.

## Find your symptom
| Symptom | Caused by | Fix |
|---|---|---|
| `Cannot find name 'process'`, `'fs'` or `'describe'` | TypeScript 6 | Add `"types": ["node"]` (or your test runner's) |
| Output lands in `dist/src/` | TypeScript 6 | `"rootDir": "./src"` |
| Deprecated option warning: `baseUrl`, `moduleResolution` | TypeScript 6 | `bundler` or `nodenext`; in 7 they no longer exist |
| Angular or `typescript-eslint` fail with the new TypeScript | TypeScript 7 | Go back to 6.0 or [install both](@/js-ts/novedades) |
| The Android app crashes only in the release build | Expo SDK 58 | It enables R8: add ProGuard rules |
| The Expo Router site fails on static hosting | Expo SDK 58 | `web.output: "static"` |
| A native package (sharp, esbuild...) does not start | npm 12 | `npm install-scripts ls` and approve its script |
| An `npm` flag that worked now fails | npm 12 | Unknown flags are now an error: remove it |
| Installing from git or a URL fails | npm 12 | `allow-git` and `allow-remote` default to `none` |
| `next build` fails because of the webpack config | Next.js 16 | Migrate to Turbopack or use `next build --webpack` |
| `params` or `cookies()` do not return what you expect | Next.js 16 | They are promises: `await` |
| `Module not found: react-router-dom` | React Router 8 | Import from `react-router` |
| Mocks count fewer calls | Vitest 5 | `clearMocks` is `true` by default |
| `vi.mock` throws | Vitest 5 | Move it to the top level of the file |
| `hono/bun`, `hono/vercel`... not found | Hono 5 | Install `@hono/bun`, `@hono/vercel`... |
| Users lose their session on deploy | Hono 5 | Cookie signing changed; it happens once |
| `prisma generate` or `migrate dev` do not exist | Prisma 8 | Pin `prisma@7` and `@prisma/client@7` |
| ESLint ignores `.eslintrc` | ESLint 10 | Move to `eslint.config.js` |
| `import x from` a CommonJS package gives `undefined` | Vite 8 | Try `legacy.inconsistentCjsInterop: true` and tell the author |
| 400 error from the Claude API | SDK 1.x | Remove `temperature`, `top_p` and `top_k` |

## Most likely cause
1. A dependency without a pinned version (`latest`, `^` before 1.0) jumped a major.
2. Your Node is old: many now ask for 22.12 or later.
3. A plugin does not support the new version of the main tool yet.

## Fix
1. Go back to the last working state:
```bash
git checkout HEAD -- package.json package-lock.json
npm ci
```
2. See what is pending and move up **one** major:
```bash
npm outdated
npm install vitest@5
```
3. Read the migration guide and run its codemod if there is one.
4. Run the build, types and tests. Commit. Repeat with the next one.

## How to verify the fix
Delete `node_modules`, run `npm ci` and repeat the build with your hosting's Node version. If it only works on your machine, see [environment](@/atascado/entorno-y-red).

## If that was not the cause
| Possible cause | What to check |
|---|---|
| Version conflict | [Dependencies that do not add up](@/atascado/dependencias) |
| Tool cache | Delete `.next`, `node_modules/.vite` |
| The AI wrote code for another version | [Obsolete or invented APIs](@/atascado/versiones-y-apis-inventadas) |

> [!AI] With AI
> Give the before and after versions: "I moved from Vitest 4 to 5 and this fails". With the exact jump, the model looks at the right migration instead of guessing.

Source: [TypeScript 6.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html), [npm](https://github.com/npm/cli/blob/latest/CHANGELOG.md), [Next.js 16](https://nextjs.org/docs/app/guides/upgrading/version-16), [Vitest 5](https://vitest.dev/guide/migration), [Hono 5](https://github.com/honojs/hono/blob/main/docs/MIGRATION.md), [Vite 8](https://vite.dev/guide/migration) and [ESLint 10](https://eslint.org/docs/latest/use/migrate-to-10.0.0).
Related: [what's new in libraries](@/librerias/novedades).

=== esquema
# Method
- Go back — restore package.json and the lockfile.
- One at a time — one major version per commit.
- Codemod — before changing by hand.
# Usual suspects
- TypeScript 6 — empty types and rootDir.
- npm 12 — blocked scripts.
- Prisma 8 — different commands.
=== test
? You upgraded five libraries and it does not compile. What do you do first?
- Upgrade the rest too
* Go back to the previous state and upgrade them one by one
- Delete the failing tests
! That way you know which one breaks.
? Which tool leaves a native package's postinstall unexecuted?
* npm 12
- Vite 8
- ESLint 10
! Approve the package's script if you trust it.
? prisma generate no longer exists. Why?
- Node 26 is missing
- The lockfile is damaged
* Prisma 8 was installed in a Prisma 7 project
! Pin version 7 until you plan the migration.
