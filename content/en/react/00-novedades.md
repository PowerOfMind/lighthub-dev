---
title: What's new in React and Next.js
desc: What's new in React 19.2 and 19.3 and Next.js 16, with the changes that break code, copy-ready examples and when upgrading is worth it.
pkgs: react, react-dom, next, react-router, babel-plugin-react-compiler
---
Reviewed in December 2026. The essentials: **React 19.3** (9 September) makes view transitions stable, **Next.js 16** changes the caching model and **React Router 8** drops `react-router-dom`. If you use Server Components, also check that you have the security patches below.

## React 19.3: what you can use now
### Animate with `<ViewTransition>`
It animates the entry, exit or change of whatever it wraps, as long as the update is a transition. A plain `setState` does not animate.
```jsx
import {ViewTransition, startTransition, useState} from 'react';

export default function Panel() {
  const [open, setOpen] = useState(false);
  return <>
    <button onClick={() => startTransition(() => setOpen(o => !o))}>Toggle</button>
    {open && <ViewTransition><p>Content</p></ViewTransition>}
  </>;
}
```
For now it only works in the DOM, not in React Native.

### Browser-only content with `browser()`
It replaces the `useEffect` + `mounted` trick. The server renders the `fallback`; the client renders the component.
```jsx
import {Suspense, use} from 'react';
import {browser} from 'react-dom';

function TimeZone() {
  use(browser());
  return <p>{Intl.DateTimeFormat().resolvedOptions().timeZone}</p>;
}
export default () => <Suspense fallback={<p>Loading</p>}><TimeZone /></Suspense>;
```

### Also in 19.3 and 19.2
| New | What for |
|---|---|
| `ref` on `<Fragment>` | Measure or focus a group of elements without an extra `div` |
| Independent transitions | A slow transition no longer holds up the others |
| `<Activity>` (19.2) | Hide a screen while keeping its state |
| `useEffectEvent` (19.2) | Read the latest value in an effect without adding it to the dependencies |
| React Compiler 1.0 | Automatic memoisation: fewer hand-written `useMemo` and `useCallback` |

## Next.js 16: what breaks when you upgrade
| Before | Now |
|---|---|
| Webpack by default | **Turbopack** in `next dev` and `next build`. With a custom webpack config `next build` fails: migrate or use `--webpack` |
| Synchronous `params.slug`, `cookies()` | Asynchronous only: `const {slug} = await params` |
| `middleware.ts` | `proxy.ts`, `proxy` function, on Node (no edge runtime) |
| `experimental.ppr` | `cacheComponents: true` |
| `revalidateTag('posts')` | `revalidateTag('posts', 'max')`; `updateTag` when users must see their change at once |
| `next lint` | ESLint directly |

```bash
npx @next/codemod@canary upgrade latest
npx @next/codemod@canary next-async-request-api .
```
Minimums: Node 20.9 and TypeScript 5.1.

### Caching in one rule
With `cacheComponents: true` nothing is cached unless you ask:
```tsx
import {cacheLife} from 'next/cache';

export async function getProducts() {
  'use cache';
  cacheLife('hours');
  return db.query('SELECT * FROM products');
}
```
Anything that must be fresh on every request goes without `'use cache'` and inside `<Suspense>`. `'use cache'` stores in memory; `'use cache: remote'` uses a cache shared across instances.

### Next.js 16.5 (2 December)
- Cold compilation with Turbopack about 4 times faster, in Vercel's tests on its own dashboard.
- `'use cache: remote'` keeps entries across deployments if the function has not changed.
- `next build --analyze` produces the bundle report in the same build.
- `<Link prefetch="navigation">` preloads more content for links that will almost certainly be clicked.
- **Heads-up**: Next.js 17 (early 2027) [will remove webpack](https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack). The 16 line gets patches for at least 18 more months.
- Experimental: routes written in Go and a safe mode for image optimisation.

## React Router 8
It requires React 19.2.7, Node 22.22 and Vite 7 or later, and ships as ESM only. Change `react-router-dom` imports to `react-router` (and `react-router/dom`). In `meta`, use `loaderData` instead of `data`.

> [!SEC] Check your version today
> **CVE-2025-55182** (severity 10 out of 10) allowed unauthenticated code execution on the server in apps with React Server Components, including Next.js ones. More patches followed (the last of that series in January 2026). Also, on **15 December 2026** Next.js fixed several high-severity flaws (credential disclosure in Server Action redirects, crashes from crafted images). You need **16.5.2 or 15.5.31, or later**.
> Do not protect routes only in `proxy.ts`: Next.js no longer treats bypassing it as a vulnerability. Check permissions next to the data.

## Should I upgrade?
- **React 19.x to 19.3**: yes, it is a minor version.
- **Next 15 to 16**: yes, but on a branch and with the codemod. Allow time if you have custom webpack or experimental PPR.
- **React 18**: first [migrate to 19](@/react/migrar-de-react-18-a-19).

> [!AI] With AI
> AIs still write `middleware.ts`, `params` without `await` and `react-router-dom`. Say "Next.js 16 with cacheComponents, React 19.3, React Router 8" and run `npx @next/codemod@canary agents-md` so your `AGENTS.md` points to the docs for your version.

Source: [React 19.3](https://react.dev/blog/2026/09/09/react-19-3), [React security advisory](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components), [upgrading to Next.js 16](https://nextjs.org/docs/app/guides/upgrading/version-16), [December patches](https://nextjs.org/blog/december-2026-security-release), [Next.js 16.5](https://nextjs.org/blog/next-16-5) and [React Router changelog](https://github.com/remix-run/react-router/blob/main/CHANGELOG.md).

=== esquema
# React 19.3
- ViewTransition — animates changes made inside a transition.
- browser() — opts a component out of server rendering.
- Fragment refs — no extra div.
# Next.js 16
- Turbopack — default in development and production.
- proxy.ts — replaces middleware.ts.
- use cache — only what you mark is cached.
# Security
- CVE-2025-55182 — upgrade if you use Server Components.
=== test
? You wrap a panel in ViewTransition and it does not animate when opened. What is missing?
- Importing it from react-dom
* Changing the state inside startTransition
- Adding a random key
! Updates that are not transitions do not animate.
? In Next.js 16, how do you read params in a page?
* With await, because it is asynchronous
- Directly, as in Next.js 14
- With useParams on the server
! Synchronous access was removed in version 16.
? With cacheComponents on, what is cached?
- Every fetch request
- Nothing, ever
* Only what you mark with 'use cache'
! The rest is resolved per request, inside Suspense.
? Which package disappears in React Router 8?
- react-router
* react-router-dom
- @react-router/dev
! Everything is imported from react-router and react-router/dom.
