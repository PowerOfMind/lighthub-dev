---
title: Novedades que cambian lo que gastas en IA
desc: Novedades de precios, caché, esfuerzo y límites en Claude y Claude Code a finales de 2026, con cuentas sencillas para saber qué te ahorra dinero.
pkgs: @anthropic-ai/sdk, @anthropic-ai/claude-agent-sdk
---
Revisado el 24 de diciembre de 2026 con la página oficial de precios. Tres cambios mueven la factura: **leer de la caché cuesta la mitad que antes** en Opus y Sonnet 5.5 y 5.6, el **esfuerzo por defecto ha bajado a medio** y Haiku 5.5 es muy barato… hasta 100.000 tokens.

## Precios por millón de tokens
| Modelo | Entrada | Leer de caché | Salida | Por lotes (entrada / salida) |
|---|---|---|---|---|
| Fable 5.2 | 8 $ | 0,20 $ | 40 $ | 4 $ / 20 $ |
| Opus 5.6 | 4 $ | 0,20 $ | 20 $ | 2 $ / 10 $ |
| Sonnet 5.6 | 2 $ | 0,10 $ | 10 $ | 1 $ / 5 $ |
| Haiku 5.5, hasta 100.000 | 0,10 $ | 0,01 $ | 0,50 $ | 0,05 $ / 0,25 $ |
| Haiku 5.5, más de 100.000 | 0,50 $ | 0,05 $ | 2,50 $ | 0,25 $ / 1,25 $ |

Escribir en caché cuesta 1,25 veces la entrada (5 minutos) o 2 veces (1 hora). La de 5 minutos compensa con una lectura; la de 1 hora, con dos.

> [!WARN] El salto de Haiku
> Con 101.000 tokens de entrada, Haiku 5.5 cobra **toda** la petición al precio alto: cinco veces más. Cuentan también los tokens leídos de caché. Recorta por debajo de 100.000.

## Una cuenta rápida
Una petición a Opus 5.6 con 100.000 tokens de contexto repetido y 2.000 de respuesta:
| | Entrada | Salida | Total |
|---|---|---|---|
| Sin caché | 0,40 $ | 0,04 $ | 0,44 $ |
| Con todo el contexto en caché | 0,02 $ | 0,04 $ | 0,06 $ |

Son siete veces menos. En una conversación larga, mantener estable el principio del prompt ahorra más que cambiar de modelo.

## Ojo al comparar modelos
Los modelos de Claude 4.7 en adelante usan otro tokenizador, que genera alrededor de un **30 % más de tokens** para el mismo texto. Si vienes de Sonnet 4.6 o anterior, no compares solo el precio por millón: cuenta tus propios textos con la API de conteo.

## Claude Code
- **Esfuerzo**: Opus 5.6, Sonnet 5.6 y Haiku 5.5 empiezan en medio. Súbelo con `/effort` solo si la tarea lo pide. En estos modelos no se puede apagar el pensamiento.
- **`/usage` ahora recomienda**: muestra qué skills, subagentes y servidores MCP consumen más, y propone cambios. Pulsa `f` para que aplique los que pueda.
- **Línea de caché** en `/usage`: porcentaje servido desde caché, fallos y su causa probable.
- **`/clear nombre`** guarda la sesión con ese nombre y empieza limpio; vuelves con `/resume`.
- **`opusplan`**: Opus para planificar y Sonnet para ejecutar.
- **Gasto con la sesión parada**: las tareas programadas y los comandos en segundo plano pueden enviar todo el contexto mientras no miras. Cierra lo que no uses.

Referencia oficial en empresas: unos 13 $ por persona y día activo de media, y menos de 30 $ para el 90 %.

## Qué hacer esta semana
1. Mira `/usage` y aplica la primera recomendación.
2. Si tienes una app con la API, comprueba `cache_read_input_tokens`: si es 0, estás pagando de más ([cómo funciona la caché](@/tokens/prompt-caching-en-la-api)).
3. Pasa a lotes lo que no necesite respuesta inmediata: la mitad de precio.

Fuente: [precios](https://platform.claude.com/docs/en/about-claude/pricing), [costes de Claude Code](https://code.claude.com/docs/en/costs) y [configuración de modelos](https://code.claude.com/docs/en/model-config).

=== esquema
# Precio
- Caché — leer cuesta un 5 % de la entrada en Opus y Sonnet 5.6.
- Lotes — mitad de precio sin prisa.
- Haiku 5.5 — vigila el umbral de 100.000 tokens.
# Claude Code
- /usage — atribuye el gasto y recomienda.
- /effort — medio por defecto en los modelos 5.6.
- opusplan — planifica con Opus, ejecuta con Sonnet.
=== test
? Envías 120.000 tokens a Haiku 5.5. ¿Cómo se cobran?
- Los primeros 100.000 baratos y el resto caros
* Toda la petición al precio alto
- Gratis si están en caché
! Cada petición se tarifica entera según su longitud.
? ¿Qué suele ahorrar más en una conversación larga con el mismo contexto?
* Que el contexto se lea de la caché
- Pedir respuestas en inglés
- Subir max_tokens
! La lectura cuesta una fracción de la entrada.
? Comparas Sonnet 4.6 con Opus 5.6 por precio por millón. ¿Qué olvidas?
- Que Opus no tiene caché
- Que el precio es por palabra
* Que el tokenizador nuevo genera más tokens
! Alrededor de un 30 % más para el mismo texto.
