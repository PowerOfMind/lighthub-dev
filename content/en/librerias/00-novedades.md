---
title: "What's new in libraries: major version changes"
desc: Latest versions of the most used web libraries, with the changes that break code in Hono 5, Prisma 8, AI SDK 7, Storybook 11 and others.
pkgs: hono, prisma, ai, react-router, storybook, zod, tailwindcss, eslint, @tanstack/react-query, motion, astro, @sveltejs/kit, @nestjs/core, jotai, fastify, web-vitals
---
Reviewed in December 2026 against the npm registry. The table shows **what jumped a major version this year** and whether it affects you. Exact versions are at the end of the page and refresh every week.

## New major versions in 2026
| Library | Major | Since | What to look at |
|---|---|---|---|
| Prisma | 8 | December | Rewritten: **not a normal upgrade** (see below) |
| Hono | 5 | 8 December | ESM only, Node 22.12, adapters in `@hono/*` |
| Motion | 15 | 4 December | Read its changelog before upgrading |
| Storybook | 11 | 1 December | `@storybook/codemod` is gone: use `storybook migrate` |
| SvelteKit | 3 | October | Needs Vite 8 and TypeScript 6 or 7.1 |
| Jotai | 3 | September | Needs Node 22.12 and React 18 |
| Vitest | 5 | September | [Details](@/js-ts/novedades) |
| NestJS | 12 | August | Needs Node 20 |
| web-vitals | 6 | July | Soft navigations; [details](@/seo-geo/novedades) |
| AI SDK (`ai`) | 7 | June | ESM only, renames half the API |
| React Router | 8 | June | [Details](@/react/novedades) |
| Astro | 7 | June | Needs Node 22 |
| ESLint | 10 | February | `.eslintrc` is gone |

**Still on the same major**, upgrade without fear: Zod 4, Tailwind CSS 4, TanStack Query 5, Zustand 5, Express 5, Fastify 5, date-fns 4, Drizzle 0.45 (1.0 is a release candidate).

## Prisma 8: stop before installing
`npm install prisma` already installs 8, which is **not compatible with a Prisma 7 project**: a different schema format, different commands (`npx prisma orm init`) and support for PostgreSQL and MongoDB. Prisma 7 will be maintained for 18 months.
```bash
npm install prisma@7 @prisma/client@7    # existing project: pin 7
npx prisma@7 migrate dev                 # never a bare "npx prisma"
```
For a new PostgreSQL project, 8 makes sense. For one in production, wait and try it on a branch.

## Hono 5
```ts
// before
import { serveStatic } from 'hono/bun';
const body = await c.req.json();                    // any
// now
import { serveStatic } from '@hono/bun';
const body = await c.req.json<{ name: string }>();  // unknown if you do not type it
```
Cookies signed with 4 **stop being valid**: your users will lose their session once. Warn them or deploy off-peak.

## AI SDK 7
`system` becomes `instructions`, `onFinish` becomes `onEnd`, `fullStream` becomes `stream` and `stepCountIs` becomes `isStepCount`. There is a codemod:
```bash
npx @ai-sdk/codemod v7
```

## Tailwind CSS 4.2 and 4.3
No breaking changes. You get scrollbar utilities (`scrollbar-thin`, `scrollbar-thumb-*`), `scrollbar-gutter-*`, `zoom-*`, logical sizes (`inline-*`, `block-*`) and an official webpack plugin.

## Playwright 1.63 to 1.66
Named locks for tests that share a resource (`{lock: 'user'}`), retries based on the error message, one server per project and `locator.visible()` instead of `:visible`.

## How to decide whether to upgrade
1. Is there a security issue in your version? Upgrade now.
2. Is it a minor or a patch? Upgrade and run the tests.
3. Is it a major? Separate branch, one library at a time, migration guide in hand.
4. Did it just come out? Wait for the second or third patch if you do not need it.

> [!AI] With AI
> Before asking for code, run `npm ls --depth=0` and paste the result. Models know the previous version of almost everything in this table better.

Source: [migrating to Hono 5](https://github.com/honojs/hono/blob/main/docs/MIGRATION.md), [Prisma 8](https://github.com/prisma/prisma), [AI SDK 7](https://ai-sdk.dev/docs/migration-guides/migration-guide-7-0), [Tailwind CSS](https://github.com/tailwindlabs/tailwindcss/blob/main/CHANGELOG.md), [Storybook 11](https://github.com/storybookjs/storybook/blob/next/MIGRATION.md) and [Playwright](https://playwright.dev/docs/release-notes).

=== esquema
# With care
- Prisma 8 — pin 7 in existing projects.
- Hono 5 — ESM, separate adapters and new signed cookies.
- AI SDK 7 — renames options; use the codemod.
# No surprises
- Zod 4, Tailwind 4, TanStack Query 5 — same major version.
# Method
- One library at a time — on a branch and with tests.
=== test
? You have a Prisma 7 project and run npm install prisma. What happens?
- It upgrades with no changes
* It installs 8, which is not compatible with your project
- It fails because it does not exist
! Pin prisma@7 and @prisma/client@7.
? What does Hono 5 do to existing signed cookies?
* They stop verifying
- They convert themselves
- They move to localStorage
! The signature now includes the cookie name.
? What is the sensible order with several pending majors?
- All in one commit
- Wait for the AI to do it
* One at a time, with tests in between
! That way you know which change broke what.
