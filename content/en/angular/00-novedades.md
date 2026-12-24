---
title: What's new in Angular 22
desc: What's new in Angular 22, with stable Signal Forms, OnPush by default and the Service decorator, plus the changes that break code on upgrade.
pkgs: @angular/core, @angular/cli, @angular/forms, typescript, vitest
---
Reviewed in December 2026. **Angular 22** (3 June) completes the move to signals: forms, async data and change detection now have a stable version. The latest minor is 22.3 (18 November).

## What is stable and what is not
| API | Status |
|---|---|
| Signal Forms (`@angular/forms/signals`) | **Stable** in 22 |
| `resource()` and `httpResource()` | **Stable** in 22 |
| Zoneless | Stable since 20.2, default since 21 |
| `OnPush` | **Default** since 22 |
| Vitest as test runner | Stable since 21; the primary one |
| Angular Aria (accessible unstyled components) | **Stable** in 22 |
| `@boundary` / `@error` in templates | Developer preview |
| `resourceFromSnapshots` | Experimental |

## What is new, with code
### `@Service()` instead of `@Injectable`
```ts
import {Service, inject} from '@angular/core';
import {HttpClient} from '@angular/common/http';

@Service()
export class OrdersService {
  private http = inject(HttpClient);
}
```
It is equivalent to `@Injectable({providedIn: 'root'})` but does not support constructor injection. Since 22.1 there is an automatic migration:
```bash
ng generate @angular/core:service
```

### Data with `resource`
```ts
user = resource({
  params: () => ({id: this.userId()}),
  loader: ({params}) => loadUser(params.id),
});
name = computed(() => this.user.hasValue() ? this.user.value().name : '');
```
Check `hasValue()` before reading `value()`: if loading failed, reading the value throws.

### Contain failures with `@boundary` (preview)
```html
@boundary {
  <app-chart />
} @error {
  <p>Could not load.</p>
  <button (click)="$reset()">Retry</button>
}
```

## What breaks when moving to 22
| Change | What to do |
|---|---|
| Components without `changeDetection` become `OnPush` | `ng update` adds `ChangeDetectionStrategy.Eager` where needed. Review the ones that mutate objects |
| TypeScript 5.9 no longer works | Use TypeScript **6.0**. Angular 22 does **not** support TypeScript 7 yet |
| `HttpClient` uses `fetch` | For upload progress, `provideHttpClient(withXhr())`. Do not use it in SSR |
| Route parameters are always inherited | To go back, `paramsInheritanceStrategy: 'emptyOnly'` |
| `ComponentFactoryResolver`, `createNgModuleRef`, `provideRoutes()` and Hammer.js are gone | Use `createComponent`, `createNgModule`, `provideRouter()` |
| Node | 22.22.3, 24.15 or 26 |

## Should I upgrade?
```bash
ng update @angular/core@22 @angular/cli@22
```
Go one major at a time, committing between jumps. Do not migrate reactive forms that work: the docs themselves still call them a solid choice for existing apps. Use Signal Forms for new ones.

> [!WARN] TypeScript trap
> `npm install typescript@latest` installs 7 and breaks the project. Let `ng update` pick the version.

> [!AI] With AI
> Ask for "Angular 22, zoneless, OnPush, Signal Forms and `@Service`". If it suggests `provideZoneChangeDetection`, `ComponentFactoryResolver` or `@Injectable` with a constructor, it is mixing versions.

Source: [Angular changelog](https://github.com/angular/angular/blob/main/CHANGELOG.md), [roadmap](https://angular.dev/roadmap), [version compatibility](https://angular.dev/reference/versions) and [Signal Forms](https://angular.dev/guide/forms/signals/overview).

=== esquema
# Stable in 22
- Signal Forms — forms built on signals.
- resource and httpResource — async data as signals.
- OnPush — the new default.
# New
- @Service — shorthand for a root @Injectable.
- @boundary — catches errors in the template (preview).
# When upgrading
- TypeScript 6.0 — neither 5.9 nor 7.
- withXhr — only for upload progress.
=== test
? Which TypeScript version does Angular 22 need?
- 7, for speed
* 6.0
- Any since 5.0
! The compatibility table says >=6.0.0 <6.1.0.
? After upgrading, a component that mutates an object stops repainting. Why?
* Because it is now OnPush by default
- Because @for was removed
- Because fetch is asynchronous
! Use signals or new references, or Eager as a stopgap.
? What does @Service() not support?
- The inject() function
- Being a root singleton
* Constructor injection
! @Injectable still exists for that.
? What is the status of @boundary?
- Stable
* Developer preview
- Removed
! It may change: do not build anything critical on it.
