---
title: Modern Angular
desc: Angular helps developers build modern components with standalone APIs, signals and control flow, with examples and common migration pitfalls.
pkgs: "@angular/core", "@angular/cli"
---
## What changed (and the AI mixes up)
| Before | Now |
|---|---|
| `NgModule` | **Standalone** components (the default) |
| `*ngIf`, `*ngFor` | `@if`, `@for`, `@switch` in the template |
| `@Input()` / `@Output()` | `input()`, `output()`, `model()` |
| Constructor injection | `inject(Service)` |
| `BehaviorSubject` for local state | **Signals**: `signal()`, `computed()`, `effect()` |
| `zone.js` always | Zoneless by default since Angular 21 |
| `Default` change detection | `OnPush` by default since Angular 22 (the old mode is now called `Eager`) |
| `ngModel` / reactive forms | **Signal Forms** (stable in Angular 22) for new apps; reactive forms are still valid |
| `@Injectable({providedIn: 'root'})` | `@Service()` (Angular 22) |

## A current component
```ts
@Component({
  selector: 'app-counter',
  template: `
    <button (click)="inc()">{{ count() }} / {{ double() }}</button>
    @if (count() > 5) { <p>High!</p> }
    @for (n of list(); track n.id) { <li>{{ n.name }}</li> }
  `,
})
export class CounterComponent {
  count = signal(0);
  double = computed(() => this.count() * 2);
  list = input.required<Item[]>();
  inc() { this.count.update(v => v + 1); }
}
```

## Key points
- **Signals**: read with `()`, write with `set`/`update`. `computed` recalculates only if its dependencies change.
- `@for` requires `track` (identity). It is the equivalent of `key`.
- **HTTP**: `provideHttpClient()` and `HttpClient`; `httpResource` / `resource` for reactive data (stable in Angular 22).
- **RxJS** is still useful for event streams; for simple state, signals.
- **Router**: routes with `loadComponent` (lazy loading), functional guards.
- CLI: `ng generate`, `ng update` (guided between versions), `ng build`.

## Typical errors
| Message | What to look at |
|---|---|
| `NG0100 ExpressionChanged...` | A value changes after detection; move the logic or use signals |
| `NG0303/NG0304 not a known element` | The component is not imported in the standalone `imports` |
| `No provider for X` | Missing `@Service()`, `providedIn: 'root'` or the provider |
| Template does not update | `OnPush` (the default since Angular 22) + object mutation |

> [!AI] With AI
> Write "Angular 22 standalone with signals and `@if/@for` control flow, no NgModules". If you see `*ngIf` or `@NgModule`, it is old code. For the latest, see [what's new in Angular](@/angular/novedades).

=== esquema
# Modern
- Standalone — no NgModules.
- Signals — signal, computed, effect.
- Control flow — @if, @for with track, @switch.
- input() and output() — instead of decorators.
- inject() — instead of the constructor.
# Errors
- NG0100 — a value changes after detection.
- Not a known element — the standalone import is missing.
=== test
? What replaces *ngFor?
* @for with track
- v-for
- map in the component
! track gives each element an identity.
? How do you read a signal?
- count.value
* count()
- count.get
! Signals are read by calling them.
? You see @NgModule and *ngIf in an AI answer. What does it indicate?
* Old code; ask for standalone with signals and control flow
- It is what is recommended today
- It is from React
! You must pin the paradigm when you ask.
