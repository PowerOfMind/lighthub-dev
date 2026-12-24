---
title: Novedades de Angular 22
desc: Novedades de Angular 22, con Signal Forms estables, OnPush por defecto y el decorador Service, y los cambios que rompen código al actualizar.
pkgs: @angular/core, @angular/cli, @angular/forms, typescript, vitest
---
Revisado en diciembre de 2026. **Angular 22** (3 de junio) cierra la transición a signals: formularios, datos asíncronos y detección de cambios ya tienen su versión estable. La última menor es la 22.3 (18 de noviembre).

## Qué es estable y qué no
| API | Estado |
|---|---|
| Signal Forms (`@angular/forms/signals`) | **Estable** en 22 |
| `resource()` y `httpResource()` | **Estables** en 22 |
| Zoneless | Estable desde 20.2 y por defecto desde 21 |
| `OnPush` | **Por defecto** desde 22 |
| Vitest como ejecutor de pruebas | Estable desde 21; es el principal |
| Angular Aria (componentes accesibles sin estilo) | **Estable** en 22 |
| `@boundary` / `@error` en plantillas | Vista previa para desarrolladores |
| `resourceFromSnapshots` | Experimental |

## Lo nuevo, con código
### `@Service()` en lugar de `@Injectable`
```ts
import {Service, inject} from '@angular/core';
import {HttpClient} from '@angular/common/http';

@Service()
export class PedidosService {
  private http = inject(HttpClient);
}
```
Equivale a `@Injectable({providedIn: 'root'})`, pero no admite inyección por constructor. Desde la 22.1 hay migración automática:
```bash
ng generate @angular/core:service
```

### Datos con `resource`
```ts
usuario = resource({
  params: () => ({id: this.userId()}),
  loader: ({params}) => cargarUsuario(params.id),
});
nombre = computed(() => this.usuario.hasValue() ? this.usuario.value().nombre : '');
```
Comprueba `hasValue()` antes de leer `value()`: si la carga ha fallado, leer el valor lanza un error.

### Aislar fallos con `@boundary` (vista previa)
```html
@boundary {
  <app-grafico />
} @error {
  <p>No se pudo cargar.</p>
  <button (click)="$reset()">Reintentar</button>
}
```

## Qué se rompe al pasar a la 22
| Cambio | Qué hacer |
|---|---|
| Los componentes sin `changeDetection` pasan a `OnPush` | `ng update` añade `ChangeDetectionStrategy.Eager` donde hace falta. Revisa los que mutan objetos |
| TypeScript 5.9 ya no vale | Usa TypeScript **6.0**. Angular 22 aún **no** admite TypeScript 7 |
| `HttpClient` usa `fetch` | Para el progreso de subida, `provideHttpClient(withXhr())`. No lo uses en SSR |
| Los parámetros de ruta se heredan siempre | Para volver atrás, `paramsInheritanceStrategy: 'emptyOnly'` |
| Fuera `ComponentFactoryResolver`, `createNgModuleRef`, `provideRoutes()` y Hammer.js | Usa `createComponent`, `createNgModule`, `provideRouter()` |
| Node | 22.22.3, 24.15 o 26 |

## ¿Actualizo?
```bash
ng update @angular/core@22 @angular/cli@22
```
Sube de versión mayor en mayor, con commit entre cada salto. No migres los formularios reactivos que funcionan: la propia documentación los sigue considerando una buena opción en aplicaciones existentes. Usa Signal Forms en los nuevos.

> [!WARN] Trampa con TypeScript
> `npm install typescript@latest` instala la 7 y rompe el proyecto. Deja que `ng update` elija la versión.

> [!AI] Con IA
> Pide «Angular 22, zoneless, OnPush, Signal Forms y `@Service`». Si te propone `provideZoneChangeDetection`, `ComponentFactoryResolver` o `@Injectable` con constructor, está mezclando versiones.

Fuente: [cambios de Angular](https://github.com/angular/angular/blob/main/CHANGELOG.md), [hoja de ruta](https://angular.dev/roadmap), [compatibilidad de versiones](https://angular.dev/reference/versions) y [Signal Forms](https://angular.dev/guide/forms/signals/overview).

=== esquema
# Estable en 22
- Signal Forms — formularios sobre signals.
- resource y httpResource — datos asíncronos como signals.
- OnPush — nuevo valor por defecto.
# Nuevo
- @Service — atajo de @Injectable en la raíz.
- @boundary — captura errores en la plantilla (vista previa).
# Al actualizar
- TypeScript 6.0 — ni 5.9 ni 7.
- withXhr — solo para el progreso de subida.
=== test
? ¿Qué versión de TypeScript necesita Angular 22?
- La 7, por velocidad
* La 6.0
- Cualquiera desde la 5.0
! La tabla de compatibilidad indica >=6.0.0 <6.1.0.
? Tras actualizar, un componente que muta un objeto deja de repintarse. ¿Por qué?
* Porque ahora es OnPush por defecto
- Porque se eliminó @for
- Porque fetch es asíncrono
! Usa signals o referencias nuevas, o Eager como paso temporal.
? ¿Qué no admite @Service()?
- La función inject()
- Ser un singleton en la raíz
* La inyección por constructor
! Para eso sigue existiendo @Injectable.
? ¿En qué estado está @boundary?
- Estable
* Vista previa para desarrolladores
- Eliminado
! Puede cambiar: no bases en él algo crítico.
