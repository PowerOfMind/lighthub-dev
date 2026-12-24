---
title: What's new in Lit and Web Components
desc: What's new in Lit 3.3, its SSR and testing tools, and which Web Components features now work in every browser without a polyfill in 2026.
pkgs: lit, @lit-labs/ssr, @lit-labs/signals, @lit/react, @web/test-runner
---
Reviewed in December 2026. Lit changes little, and that is a strength: the current line is still **Lit 3** (3.3.3, from 14 May). What has moved a lot is the platform: several pieces that needed a polyfill no longer do.

> [!WARN] There is no Lit 4
> Some blogs describe a "Lit 4" with built-in signals. On npm, `lit` is at 3.3.3 and no 4.x has been published. Check with `npm view lit dist-tags`.

## Lit 3.3
- **`useDefault`** on `@property`: the initial value is not reflected as an attribute, and removing the attribute restores that value.
```ts
@property({reflect: true, useDefault: true}) variant = 'normal';
// <my-button> does not show variant="normal" in the HTML
```
- Fixes for standard decorators on private accessors and for the `ref` directive.

## What the browser already gives you
Status according to Baseline: "widely" means about two and a half years in all major browsers; "newly" means it is in their latest versions.

| Feature | Status | What it gives you |
|---|---|---|
| Declarative Shadow DOM | Widely (August 2026) | Component SSR without a polyfill |
| `<dialog>` | Widely | Modals without a library |
| Popover | Newly (January 2025) | Menus and notices on top of everything |
| Invoker commands (`command`, `commandfor`) | Newly (December 2025) | Open a `<dialog>` from a button without JS |
| Scoped custom element registries | Newly (October 2026) | Two versions of the same element on one page |
| Anchor positioning (CSS) | Newly (December 2026) | Place tooltips without computing coordinates |

```html
<button commandfor="notice" command="show-modal">Open</button>
<dialog id="notice">Hello <button commandfor="notice" command="close">Close</button></dialog>
```

Scoped registries are the big news for design systems: they tackle the classic `customElements.define` `NotSupportedError` when two versions of a library coexist.

## Tooling
- **Vite 8.4.6** (Rolldown 1.6) now transforms **standard decorators**: you can drop the Babel or SWC plugin you used for that. In `.js` files, during development, you have to turn it on with `oxc.include`.
- **`@web/test-runner` 1.0** (July 2026): the change that matters is that it requires Node 22 or later.
- **`@lit-labs/ssr` 4**: faster. It only breaks if you wrote your own `ElementRenderer`. It is still Lit Labs, that is, experimental.
- **`@lit-labs/signals` 0.3**: integrates the TC39 signals proposal. Also experimental: do not put it in a public library.

## Should I upgrade?
From Lit 3.x to 3.3, yes: it is a minor version. From Lit 2, see [the changes in 3](@/lit/ssr-testing-integracion).

> [!AI] With AI
> Ask for "Lit 3.3, `lit` package, decorators from `lit/decorators.js`" and be suspicious if it mentions Lit 4 or `lit-element`.

Source: [Lit changelog](https://github.com/lit/lit/blob/main/packages/lit/CHANGELOG.md), [Lit Signals](https://lit.dev/docs/data/signals/), [Vite migration](https://vite.dev/guide/migration) and [Baseline](https://web.dev/baseline).

=== esquema
# Lit
- Lit 3.3 — current version; there is no Lit 4.
- useDefault — the initial value is not reflected.
- Lit Labs — SSR and signals are still experimental.
# Platform
- Declarative Shadow DOM — widely available.
- Scoped registries — avoid name clashes.
- command and commandfor — open dialogs without JavaScript.
=== test
? What is Lit's current major version?
* 3
- 4
- 5
! npm view lit dist-tags confirms it.
? What does useDefault do on a reflected property?
- It prevents changing it
* It keeps the initial value from appearing as an attribute
- It turns it into a signal
! It keeps the HTML clean and restores the value when the attribute is removed.
? What problem do scoped element registries tackle?
- Slow hydration
- Global styles
* Two libraries defining the same tag
! Each root can have its own registry.
? Should a public library be built on @lit-labs/signals?
* No, it is experimental and may change
- Yes, it is stable since 0.3
- Only if you use React
! Lit Labs is published to gather feedback.
