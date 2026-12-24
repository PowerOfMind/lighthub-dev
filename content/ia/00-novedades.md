---
title: Novedades de IA para programar
desc: Novedades de IA para programar a finales de 2026: modelos de Claude, MCP sin sesiones, SDK nuevos y cambios de Claude Code que te afectan.
pkgs: @anthropic-ai/sdk, @anthropic-ai/claude-agent-sdk, @modelcontextprotocol/server, @modelcontextprotocol/client, openai, @openai/agents, @openai/codex, @google/genai, ai
---
Revisado el 24 de diciembre de 2026. Es la página de este sitio que antes caduca: fíate de la fecha y comprueba lo que vayas a pagar en la web del proveedor.

> [!NOTE] Alcance
> Aquí solo entra lo contrastado en documentación o repositorios oficiales. Por eso hay más detalle de Claude y MCP que de otros proveedores: no es una comparativa ni una recomendación. Para OpenAI y Google, mira sus páginas de [modelos de OpenAI](https://platform.openai.com/docs/models) y [modelos de Gemini](https://ai.google.dev/gemini-api/docs/models).

## Modelos de Claude vigentes
| Modelo | Identificador | Para qué | Entrada / salida por millón |
|---|---|---|---|
| Fable 5.2 | `claude-fable-5-2` | Lo más difícil y de largo recorrido | 8 $ / 40 $ |
| Opus 5.6 | `claude-opus-5-6` | Programar y agentes, punto de partida | 4 $ / 20 $ |
| Sonnet 5.6 | `claude-sonnet-5-6` | Mucho volumen con buena calidad | 2 $ / 10 $ |
| Haiku 5.5 | `claude-haiku-5-5` | Clasificar, extraer, tareas simples | 0,10 $ / 0,50 $ (hasta 100.000 tokens de entrada) |

Todos admiten 1 millón de tokens de contexto. En Opus y Sonnet 5.6 el pensamiento no se puede apagar: se regula con el esfuerzo, que por defecto es medio.

## Si llamas a la API de Claude
La versión `2026-10-21` y el SDK 1.0 rompen código antiguo:
- **`temperature`, `top_p` y `top_k` devuelven error 400.** Quítalos.
- `budget_tokens` ya no vale en los modelos actuales: usa `output_config: {effort: 'high'}`.
- La clave viaja en `Authorization: Bearer`, no en `X-Api-Key`. Afecta a tu proxy si leía esa cabecera.
- Comprueba `stop_reason` antes de leer la respuesta: puede ser `refusal` o `max_tokens`.

En Claude Code, `/claude-api api-version` guía la migración.

## MCP cambia de verdad
La especificación **2026-07-28** simplifica el protocolo:
| Antes | Ahora |
|---|---|
| Saludo inicial y sesión (`Mcp-Session-Id`) | **Sin estado**: cada petición lleva su versión y capacidades |
| El servidor pregunta al cliente (sampling, elicitation) | Devuelve `input_required` y el cliente repite la petición con los datos |
| Roots, Sampling y Logging | Obsoletos, con al menos doce meses de margen |
| Transporte HTTP+SSE | Obsoleto: usa Streamable HTTP |
| `@modelcontextprotocol/sdk` | `@modelcontextprotocol/server` y `@modelcontextprotocol/client` |

La ventaja práctica es que un servidor MCP remoto ya encaja en funciones serverless. El SDK v1 recibe correcciones al menos hasta finales de enero de 2027. Ejemplo mínimo en [MCP](@/ia/mcp).

## Claude Code
- **Los comandos propios son skills.** `.claude/commands/` sigue funcionando; lo nuevo va en `.claude/skills/nombre/SKILL.md`.
- **Esfuerzo**: Opus y Sonnet 5.6 empiezan en medio y no heredan el que guardaste para la 5.5. Cámbialo con `/effort` o Mayús+Flecha arriba o abajo.
- **Permisos (rompe)**: una regla como `Bash(rm *)` ya no cubre ese comando cuando lo lanza `xargs`.
- **Hooks**: los que llaman a una herramienta MCP pueden ejecutarse dos veces si el servidor se reinicia; ponles `"onFailure": "block"` si protegen algo.
- `/code-review` revisa los cambios; `--stack` recorre ramas apiladas.

## Herramientas que ya hablan con agentes
Next.js, Prisma y Angular publican documentación o skills **de la versión que tienes instalada**. Úsalas: es la forma más eficaz de evitar [APIs inventadas](@/atascado/versiones-y-apis-inventadas).
```bash
npx @next/codemod@canary agents-md   # AGENTS.md apunta a la doc de tu Next.js
npx prisma skills sync               # skills de tu Prisma 8
```
**WebMCP**, una API experimental para que una página exponga herramientas a un agente, ya se puede probar con Playwright y Angular. En Chromium hay que activarla con una opción de arranque: experimenta, no la pongas en producción.

> [!TIP] No persigas cada modelo
> Guarda diez tareas reales con su resultado esperado. Cuando salga un modelo, pásalas y decide con datos. Cambiar por un titular cuesta más de lo que ahorra.

Fuente: [precios de Claude](https://platform.claude.com/docs/en/about-claude/pricing), [migrar a 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21), [cambios de MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [SDK de MCP](https://github.com/modelcontextprotocol/typescript-sdk) y [cambios de Claude Code](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md).

=== esquema
# Modelos
- Opus 5.6 — punto de partida para programar.
- Haiku 5.5 — tareas simples y baratas.
- Esfuerzo — sustituye a temperature y al presupuesto fijo.
# MCP 2026-07-28
- Sin estado — desaparecen saludo y sesión.
- Paquetes nuevos — server y client en lugar de sdk.
# Claude Code
- Comandos — ahora son skills.
=== test
? Tu app falla con un 400 tras subir el SDK de Claude a la 1.x. ¿Qué miras primero?
* Si envías temperature, top_p o top_k
- Si usas TypeScript
- Si el prompt está en inglés
! Esos parámetros se han eliminado.
? ¿Qué cambia en MCP con la versión 2026-07-28?
- Solo admite Python
* Desaparecen las sesiones del protocolo
- Las herramientas pasan a ser recursos
! Cada petición lleva todo lo necesario.
? ¿Qué paquete instalas hoy para crear un servidor MCP en TypeScript?
- @modelcontextprotocol/sdk
- mcp-server
* @modelcontextprotocol/server
! El antiguo queda en mantenimiento.
? ¿Cómo decides si cambias de modelo?
* Pasando tus propias tareas y comparando
- Por el titular del lanzamiento
- Por el tamaño del contexto
! Mide coste por tarea terminada, no por petición.
