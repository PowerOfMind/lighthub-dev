---
title: Tutorial: crea una app con un agente de código
desc: Tutorial paso a paso para crear y publicar una app con Claude Code o Codex, con los prompts exactos, las comprobaciones y cómo corregir el rumbo.
pkgs: @anthropic-ai/claude-code, @openai/codex, vite, vitest
---
Vas a construir una app pequeña pero real, un **control de gastos** que guarda los datos en el navegador, sin escribir el código a mano. Lo que se aprende aquí no es la app, sino el método: **especificar, planificar, construir por partes, comprobar**. Reserva una hora.

## Qué necesitas
- Node 24, o 26.15.1 en adelante, y git.
- Un agente: **Claude Code** o **Codex**. Los prompts valen para los dos.
```bash
# Claude Code (macOS, Linux, WSL)
curl -fsSL https://claude.ai/install.sh | bash
# Codex
npm install -g @openai/codex
```
En Windows, desde PowerShell: `irm https://claude.ai/install.ps1 | iex`.

## Paso 1: deja que el agente te entreviste
El error más caro es pedir «hazme una app de gastos». Crea la carpeta y empieza por aquí:
```bash
mkdir gastos && cd gastos && git init
claude        # o: codex
```
```text
Quiero una app web para apuntar mis gastos. Antes de escribir código,
hazme de una en una las preguntas que necesites para entender qué quiero.
Cuando lo tengas claro, escribe SPEC.md con: objetivo, pantallas, datos que
se guardan, qué queda fuera y una lista de criterios de aceptación comprobables.
```
Lee `SPEC.md` entero y corrígelo a mano. **Es el fichero más importante del proyecto.** Un buen criterio es «al recargar la página, los gastos siguen ahí»; uno malo, «que sea fácil de usar».

## Paso 2: pide el plan, no el código
En Claude Code, pulsa Mayús+Tab hasta el modo plan. En cualquier agente:
```text
Lee SPEC.md y propón un plan en 4 o 5 pasos, cada uno comprobable por separado.
Usa Vite, TypeScript y Vitest, sin más dependencias. No escribas código todavía.
Dime qué decisión del plan te genera más dudas.
```
La última frase es la que más rinde: saca a la luz lo que el agente iba a decidir por ti.

## Paso 3: construye un paso cada vez
```text
Haz solo el paso 1. Escribe primero las pruebas de la lógica (sumar por mes,
validar importes) y después el código. Termina cuando «npm test» y
«npm run build» pasen, y enséñame la salida.
```
Cuando funcione, guarda el punto:
```bash
git add -A && git commit -m "Paso 1: lógica de gastos con pruebas"
```
Un commit por paso significa que cualquier desastre cuesta un `git restore .`

## Paso 4: que lo compruebe mirando
Las pruebas no ven un botón tapado. Dale ojos:
```text
Arranca la app, ábrela en el navegador, añade tres gastos, recarga y comprueba
cada criterio de SPEC.md. Haz capturas en móvil (390 px) y escritorio.
Dime qué criterio NO se cumple.
```
Claude Code puede usar tu navegador con `claude --chrome`. Con cualquier agente sirve Playwright.

## Paso 5: revisión con ojos nuevos
Abre una **sesión nueva**: quien escribió el código tiende a darlo por bueno.
```text
Revisa este proyecto como si fueras a mantenerlo tú. Busca fallos reales:
datos que se pierden, importes con coma decimal, textos del usuario que acaben
en innerHTML. Ordénalos por gravedad y dime cómo reproducir cada uno.
```

## Paso 6: publica
```text
Prepara el proyecto para publicarlo como sitio estático: README con cómo
arrancarlo y .gitignore correcto. No subas nada: dime qué comandos ejecuto yo.
```
Con el repositorio en GitHub, conéctalo a Vercel, Netlify o Cloudflare Pages. Antes, repasa la [checklist de seguridad](@/seguridad/checklist).

## Si algo se tuerce
| Pasa esto | Haz esto |
|---|---|
| Va por mal camino | Escape para pararlo; en Claude Code, `/rewind` vuelve atrás |
| Dos intentos y sigue fallando | Sesión nueva con el error completo y lo ya descartado ([método](@/atascado/metodo)) |
| Cambia cosas que no pediste | «Solo toca estos ficheros: ...» y revisa `git diff` |
| Dice que funciona y no es cierto | Pide la salida del comando, no su opinión |

## Llévalo más lejos
Cuando confíes en las pruebas, pon una meta y deja que trabaje hasta cumplirla (Claude Code):
```text
/goal todos los criterios de SPEC.md tienen una prueba que pasa y «npm run build» termina sin errores, o para tras 20 turnos
```

> [!WARN] Lo que sigue siendo tuyo
> El agente decide rápido y con seguridad, también cuando se equivoca. Decidir **qué** construir, leer el diff y pulsar publicar son tu trabajo.

Fuente: [inicio rápido de Claude Code](https://code.claude.com/docs/en/quickstart), [buenas prácticas](https://code.claude.com/docs/en/best-practices), [metas](https://code.claude.com/docs/en/goal) y [Codex CLI](https://github.com/openai/codex).

=== esquema
# Antes del código
- Entrevista — el agente pregunta y tú decides.
- SPEC.md — criterios que se pueden comprobar.
- Plan — pasos pequeños y dudas a la vista.
# Construir
- Un paso, un commit — volver atrás cuesta un comando.
- Pruebas primero — el agente sabe cuándo ha terminado.
# Cerrar
- Comprobar en el navegador — lo que las pruebas no ven.
- Revisar en otra sesión — ojos nuevos.
=== test
? ¿Cuál es un buen criterio de aceptación?
- Que sea fácil de usar
* Al recargar la página, los gastos siguen ahí
- Que el código esté limpio
! Se puede comprobar con un sí o un no.
? ¿Por qué revisar en una sesión nueva?
* Porque la que escribió el código tiende a darlo por bueno
- Porque gasta menos batería
- Porque borra los errores
! Sin el historial, el modelo juzga lo que hay, no lo que pretendía.
? El agente afirma que las pruebas pasan. ¿Qué pides?
- Que lo jure
- Nada, seguimos
* La salida del comando
! La evidencia vale más que la afirmación.
