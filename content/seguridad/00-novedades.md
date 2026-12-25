---
title: Novedades de seguridad web en 2026
desc: Novedades de seguridad web para revisar tu proyecto: OWASP Top 10:2025, fallo crítico de React, scripts bloqueados en npm 12 y cambios en MCP.
pkgs: npm, next, react, dompurify, @modelcontextprotocol/server
---
Revisado en diciembre de 2026. Si solo haces una cosa, que sea esta: **comprueba que tu Node 26, tu React y tu Next.js están parcheados**. Lo demás puede esperar a mañana.

## Haz esto hoy
```bash
node -v      # si es 26.x, debe ser 26.15.1 o posterior
npm ls react-server-dom-webpack react-server-dom-turbopack next react-router
npm audit
```
**CVE-2025-55182** tiene la gravedad máxima (10 sobre 10): ejecución de código en el servidor sin iniciar sesión, en apps con React Server Components. Afecta a los paquetes `react-server-dom-*` 19.0, 19.1.0, 19.1.1 y 19.2.0, y a los frameworks que los incluyen (Next.js, React Router, Waku...). La app es vulnerable aunque no hayas escrito ninguna Server Function. Después se publicaron más fallos, de denegación de servicio y fuga de código fuente, el último en enero de 2026: no te quedes en el primer parche, ve a la última versión de tu rama.

Si tu React no usa servidor, este fallo no te afecta.

**Next.js** publicó el 15 de diciembre de 2026 otra tanda de parches de gravedad alta: instala **16.5.2 o 15.5.31, o posterior**. En el mismo anuncio avisa de que saltarse `proxy.ts` (antes `middleware.ts`) **ya no cuenta como vulnerabilidad**: no es un límite de seguridad. Comprueba los permisos en la página, la acción o la capa de datos.

**Node.js 26 anterior a 26.15.1** tiene un fallo crítico en `JSON.parse` (CVE-2026-143945, publicado el 17 de diciembre de 2026): quien pueda enviar JSON a tu servidor puede tirarlo o ejecutar código. Un `try/catch` **no protege**. Node 24 y 22 no están afectados. Mira también la versión de tu hosting, de tus imágenes de Docker y de CI. [Aviso oficial](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability).

## OWASP Top 10:2025
| Puesto | Riesgo | Qué cambia para ti |
|---|---|---|
| A01 | Control de acceso roto | Sigue siendo el primero: comprueba la propiedad de cada recurso |
| A02 | Mala configuración | Sube: reglas de base de datos abiertas, depuración activada |
| A03 | **Fallos en la cadena de suministro** | Amplía «componentes desactualizados» a paquetes, CI y cuentas |
| A04 | Fallos criptográficos | |
| A05 | Inyección | Baja de puesto, no de importancia |
| A06 | Diseño inseguro | |
| A07 | Fallos de autenticación | |
| A08 | Fallos de integridad | |
| A09 | Registro y alertas insuficientes | |
| A10 | **Mala gestión de condiciones excepcionales** | Nuevo: errores que filtran datos o que dejan pasar («fail open») |

El A10 es el favorito del código generado con IA:
```ts
// mal: si falla la comprobación, deja pasar
try { await comprobarPermiso(user, doc); } catch (e) { console.error(e); }
return doc;
// bien: ante la duda, no
if (!(await puedeVer(user, doc).catch(() => false))) return res.status(403).end();
```

## npm 12: los scripts, bloqueados
Los `postinstall` son la vía habitual del código malicioso. Desde npm 12 (8 de julio de 2026) no se ejecutan sin permiso:
```bash
npm install -g npm@12
npm install-scripts ls                # pendientes de revisar
npm install-scripts approve sharp     # aprueba esa versión concreta
npm install-scripts deny paquete-raro
```
La lista queda en `allowScripts` de tu `package.json`: súbela a git y revísala como código. Evita `approve --all`, que anula la protección.

## Navegador
| Defensa | Estado |
|---|---|
| **Trusted Types**: bloquea `innerHTML` con cadenas sin tratar | En los principales navegadores desde febrero de 2026; React 19.3 lo admite |
| **Sanitizer API** nativa | Chrome 159, Edge 159 y Firefox 158; falta Safari. Sigue con DOMPurify |

Prueba Trusted Types sin romper nada, en modo informe:
```text
Content-Security-Policy-Report-Only: require-trusted-types-for 'script'
```

## Si usas MCP
La especificación **2026-07-28** endurece la autorización: el cliente debe validar el emisor (`iss`) y no puede reutilizar credenciales con otro servidor de autorización. También elimina las sesiones del protocolo: si tu servidor confiaba en `Mcp-Session-Id` para saber quién llama, cámbialo. Más en [novedades de IA](@/ia/novedades).

> [!AI] Con IA
> «Busca en este código los `catch` que continúan la ejecución después de fallar una comprobación de permisos o de pago.» Es una revisión de cinco minutos que encuentra fallos del A10.

Fuente: [aviso de React](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components), [parches de Next.js](https://nextjs.org/blog/december-2026-security-release), [OWASP Top 10:2025](https://owasp.org/Top10/2025/), [scripts en npm](https://docs.npmjs.com/cli/commands/npm-install-scripts) y [cambios de MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

=== esquema
# Urgente
- Node 26 — sube a 26.15.1 o posterior.
- CVE-2025-55182 — actualiza React y tu framework si usas servidor.
# OWASP 2025
- A03 — cadena de suministro: paquetes, CI y cuentas.
- A10 — errores que filtran datos o dejan pasar.
# Defensas nuevas
- npm 12 — aprueba scripts uno a uno.
- Trusted Types — corta XSS por innerHTML.
=== test
? ¿A quién afecta CVE-2025-55182?
- A cualquier página con React
* A apps con React Server Components sin parchear
- Solo a quien escribió Server Functions
! Basta con que la app admita Server Components.
? ¿Qué categoría es nueva en OWASP Top 10:2025?
* Mala gestión de condiciones excepcionales
- Inyección
- Control de acceso roto
! Incluye los fallos que dejan pasar.
? ¿Por qué evitar npm install-scripts approve --all?
- Porque borra el lockfile
- Porque es más lento
* Porque aprueba sin revisar justo lo que se quería filtrar
! Aprueba solo los paquetes que lo necesitan.
? ¿Puedes sustituir DOMPurify por la Sanitizer API en una web pública?
* Todavía no: falta Safari
- Sí, está en todos
- Solo en modo oscuro
! Compruébalo de nuevo cuando sea Baseline.
