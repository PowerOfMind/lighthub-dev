---
title: Los últimos modelos de IA y qué puedes hacer con ellos
desc: Los últimos modelos de IA de Anthropic, OpenAI y Google en diciembre de 2026: qué saben hacer, cuánto cuestan y cómo probar cada capacidad hoy.
pkgs: @anthropic-ai/sdk, openai, @google/genai
---
Revisado el 24 de diciembre de 2026 en las webs oficiales de cada empresa. Si no quieres leer más: para empezar sirve **cualquiera** de los tres modelos principales. La diferencia la pone cómo lo uses, y para eso están los tutoriales del final.

## Quién es quién
| Modelo | Precio | Para qué | Empresa |
|---|---|---|---|
| **Claude Fable 5.2** | 8 $ / 40 $ | Lo más difícil y largo | Anthropic |
| **GPT-6.3 Astra** | 8 $ / 40 $ | Lo más difícil y largo | OpenAI |
| **Gemini 4 Carbon** | sin contrastar | Lo más difícil y largo | Google |
| **Claude Opus 5.6** | 4 $ / 20 $ | Día a día, programar | Anthropic |
| **Claude Sonnet 5.6** | 2 $ / 10 $ | Día a día, más barato | Anthropic |
| **GPT-6.2 Sol** | 2 $ / 10 $ | Día a día, programar | OpenAI |
| **Gemini Helium** | 1,50 $ / 7,50 $ | Día a día y volumen | Google |
| **Claude Haiku 5.5** | 0,10 $ / 0,50 $ | Mucho volumen | Anthropic |
| **GPT-6 Luna** | 0,10 $ / 0,50 $ | Mucho volumen | OpenAI |

Precio por millón de tokens de entrada / salida, en la API y con prompts cortos: los GPT cobran más por encima de 272.000 tokens y Haiku 5.5, de 100.000. Los precios de Carbon no aparecen porque no he podido contrastarlos. Google también tiene Gemini 4 Argon, presentado en septiembre con acceso limitado; comprueba su estado antes de contar con él.

> [!TIP] No elijas por la tabla
> Cada empresa publica las pruebas en las que gana. Pasa tus propias diez tareas por dos modelos y compara: es una tarde de trabajo y vale más que cualquier clasificación.

## Qué pueden hacer hoy, y cómo probarlo

### Trabajar solos durante horas
Ya no es preguntar y responder: escriben código, lo ejecutan, ven el fallo y lo corrigen. GPT-6.3 Astra tiene un modo persistente (beta) que puede dedicar **hasta 24 horas** a una sola tarea. Claude Code trabaja hasta cumplir una condición.
```text
/goal «npm test» termina sin errores y no se ha desactivado ninguna prueba, o para tras 20 turnos
```
**Dónde falla**: sin una forma de comprobar el resultado, dedica horas a algo que no querías. **Hazlo tú**: [crea una app con un agente](@/ia/tutorial-app-con-agente-de-codigo).

### Leer documentos, fotos y capturas
Facturas, contratos, pizarras, gráficos. Los tres proveedores aceptan imágenes y PDF. En un millón de tokens caben unas 555.000 palabras (medida de Claude).
**Dónde falla**: letra muy pequeña o borrosa. **Hazlo tú**: [saca datos de PDF y fotos](@/ia/tutorial-sacar-datos-de-pdf-y-fotos).

### Entender vídeo y audio
| Quieres | Usa |
|---|---|
| Preguntar por un vídeo | Gemini, o GPT-6.3 Astra (el único de OpenAI que lo admite) |
| Analizar un audio, incluido el tono | Gemini o GPT-6.3 Astra |
| Transcribir | GPT-Transcribe o Gemini Transcribe 1 |
| Conversar por voz en directo | GPT-Live o Gemini Live |

Claude no recibe audio ni vídeo: transcribe antes, o pásale fotogramas.
```text
Mira esta grabación de un usuario probando mi web. Dame una tabla con el minuto,
qué intentaba hacer, dónde dudó y qué cambiarías. Distingue lo que se ve de lo que supones.
```

### Manejar un navegador o un ordenador
Ven la pantalla, pulsan y escriben. Útil para probar tu web, rellenar formularios repetitivos o usar un programa sin API.
```bash
claude --chrome      # Claude Code usa tu navegador
```
**Dónde falla**: es lento, y una página maliciosa puede darle órdenes. Usa una sesión sin tus cuentas y confirma tú los pagos y envíos.

### Usar tus herramientas y datos
Con MCP consultan tu base de datos, tu calendario o tu gestor de tareas. **Hazlo tú**: [conecta tus datos con MCP](@/ia/tutorial-servidor-mcp-propio).

### Crear y editar imágenes
| Modelo | Destaca en |
|---|---|
| Nano Banana 3 (Google) | Cambiar un objeto sin tocar el resto, fondos transparentes, capas, hasta 8K |
| GPT-Image-2.6 (OpenAI) | Generar y editar; Flare para iterar rápido, Sunburst para el detalle |

```text
Cambia solo la taza por un vaso de cristal. No modifiques la luz, el fondo ni la mano.
```
Claude no genera fotos, pero sí SVG, gráficos y páginas con código.

### Trabajar en equipo
Un modelo capaz planifica y varios baratos ejecutan en paralelo. Es ideal para revisar muchos ficheros o investigar varias fuentes a la vez, y **multiplica el gasto**. Empieza con uno.

## El mismo encargo en las tres API
Los ejemplos leen la clave del entorno: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` y `GEMINI_API_KEY`.
```ts
import Anthropic from '@anthropic-ai/sdk';
import OpenAI from 'openai';
import {GoogleGenAI} from '@google/genai';

const pregunta = 'Explica qué es un índice de base de datos con un ejemplo de cocina.';

const claude = await new Anthropic().messages.create({
  model: 'claude-opus-5-6', max_tokens: 16000,
  output_config: {effort: 'medium'},
  messages: [{role: 'user', content: pregunta}],
});
for (const b of claude.content) if (b.type === 'text') console.log(b.text);

const gpt = await new OpenAI().responses.create({
  model: 'gpt-6.2-sol', reasoning: {effort: 'medium'}, input: pregunta,
});
console.log(gpt.output_text);

const gemini = await new GoogleGenAI({}).interactions.create({
  model: 'gemini-4-hydrogen', generation_config: {thinking_level: 'medium'}, input: pregunta,
});
console.log(gemini.output_text);
```
En los tres, el mando importante es el **esfuerzo**: bajo para clasificar o resumir, medio para casi todo, alto solo si mides que mejora.

## Lo que siguen haciendo mal
- **Inventan con seguridad.** Menos que antes, pero ocurre. Pide citas literales y compruébalas.
- **No conocen lo reciente.** GPT-6.3 Astra llega a mayo de 2026 y Opus 5.6 a octubre. Para lo nuevo, activa la búsqueda o pega la documentación.
- **Calculan mal de cabeza.** Pide que lo hagan con código.
- **Te dan la razón.** Pregunta «¿qué argumento hay en contra?».
- **Obedecen a textos ajenos.** Una web o un PDF pueden traer [instrucciones ocultas](@/seguridad/prompt-injection).

## Por dónde empiezo
1. **No programas**: abre Claude, ChatGPT o Gemini y prueba tres [recetas](@/ia/recetas-utiles-con-ia).
2. **Programas**: haz el [tutorial de la app](@/ia/tutorial-app-con-agente-de-codigo) esta tarde.
3. **Tienes un negocio**: [pon un chat en tu web](@/ia/tutorial-chat-con-ia-en-tu-web) o automatiza la lectura de facturas.

Fuente: [modelos de Claude](https://platform.claude.com/docs/en/about-claude/models/overview), [modelos de OpenAI](https://developers.openai.com/api/docs/models), [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model), [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) y [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/).

=== esquema
# Elegir
- Tus diez tareas — la única clasificación que importa.
- Esfuerzo — súbelo solo si mides que mejora.
# Capacidades
- Horas de trabajo autónomo — con una meta comprobable.
- Documentos e imágenes — los tres proveedores.
- Vídeo y audio — Gemini y GPT-6.3 Astra.
- Navegador — útil y vulnerable a páginas maliciosas.
# Límites
- Invención — pide citas y compruébalas.
- Fecha de corte — activa la búsqueda.
=== test
? Quieres preguntar por el contenido de un vídeo. ¿Qué modelo NO te sirve directamente?
- Gemini
- GPT-6.3 Astra
* Claude Opus 5.6
! Claude recibe texto e imágenes; transcribe o extrae fotogramas antes.
? ¿Qué necesita un agente para trabajar horas sin perderse?
* Una condición que se pueda comprobar
- Un prompt muy largo
- El modelo más caro
! Sin comprobación no sabe cuándo ha terminado.
? ¿Cómo eliges entre dos modelos?
- Por la clasificación más reciente
* Pasando tus propias tareas por ambos
- Por el número de versión
! Las pruebas públicas rara vez se parecen a tu trabajo.
