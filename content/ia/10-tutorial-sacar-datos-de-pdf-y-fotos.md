---
title: Tutorial: saca datos de PDF y fotos con IA
desc: Tutorial para convertir facturas en PDF o fotos de tiques en datos ordenados con la API de Claude, con código probado, validación y coste real.
pkgs: @anthropic-ai/sdk, zod
---
Tienes una carpeta de facturas y quieres una hoja de cálculo. Hace poco esto exigía un OCR y una plantilla por proveedor; hoy es **un fichero de 50 líneas**. El modelo ve la página, tablas y sellos incluidos, y devuelve datos con la forma exacta que le pidas.

## Preparación
```bash
mkdir facturas && cd facturas && npm init -y && npm pkg set type=module
npm install @anthropic-ai/sdk zod
export ANTHROPIC_API_KEY=...      # créala en platform.claude.com
```
Mete dos o tres PDF o fotos en `entrada/`.

## El programa
Guárdalo como `extraer.ts`:
```ts
import Anthropic from '@anthropic-ai/sdk';
import {zodOutputFormat} from '@anthropic-ai/sdk/helpers/zod';
import {readdir, readFile, writeFile} from 'node:fs/promises';
import {extname} from 'node:path';
import {z} from 'zod';

const Factura = z.object({
  proveedor: z.string(),
  numero: z.string().nullable().describe('null si no aparece'),
  fecha: z.string().nullable().describe('formato AAAA-MM-DD'),
  base: z.number().nullable(),
  iva: z.number().nullable(),
  total: z.number().nullable(),
  dudas: z.array(z.string()).describe('campos ilegibles o ambiguos, y por qué'),
});

const TIPOS = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp'} as const;
const client = new Anthropic();

function bloque(nombre: string, data: string): Anthropic.ContentBlockParam {
  const ext = extname(nombre).toLowerCase();
  if (ext === '.pdf') return {type: 'document', source: {type: 'base64', media_type: 'application/pdf', data}};
  return {type: 'image', source: {type: 'base64', media_type: TIPOS[ext as keyof typeof TIPOS], data}};
}

const filas: unknown[][] = [['fichero', 'proveedor', 'numero', 'fecha', 'base', 'iva', 'total', 'revisar']];
for (const f of (await readdir('entrada')).filter(n => /\.(pdf|jpe?g|png|webp)$/i.test(n))) {
  const r = await client.messages.parse({
    model: 'claude-opus-5-6',
    max_tokens: 16000,
    messages: [{role: 'user', content: [
      bloque(f, await readFile(`entrada/${f}`, 'base64')),
      {type: 'text', text: 'Extrae los datos de esta factura. No calcules ni inventes: si un dato no se lee, usa null y explícalo en dudas.'},
    ]}],
    output_config: {format: zodOutputFormat(Factura)},
  });
  const d = r.parsed_output;
  if (r.stop_reason !== 'end_turn' || !d) { filas.push([f, '', '', '', '', '', '', `sin datos: ${r.stop_reason}`]); continue; }

  const avisos = [...d.dudas];
  if (d.base === null || d.iva === null || d.total === null) avisos.push('falta algún importe');
  else if (Math.abs(d.base + d.iva - d.total) > 0.02) avisos.push('base + IVA no da el total');
  filas.push([f, d.proveedor, d.numero, d.fecha, d.base, d.iva, d.total, avisos.join('; ')]);
  console.log(f, d.total, avisos.length ? 'REVISAR' : 'ok');
}
// Decimales con coma para Excel en español; el apóstrofo evita que un texto se ejecute como fórmula
const celda = (v: unknown) => typeof v === 'number' ? String(v).replace('.', ',')
  : `"${String(v ?? '').replace(/^(?=[=+@-])/, "'").replaceAll('"', '""')}"`;
await writeFile('facturas.csv', '\ufeff' + filas.map(f => f.map(celda).join(';')).join('\n'));
```
```bash
node extraer.ts        # Node 24 ejecuta TypeScript directamente
```
Se abre `facturas.csv` en Excel o LibreOffice y se filtra por la columna «revisar».

## Por qué funciona: cuatro decisiones
1. **Un esquema, no «devuélveme JSON».** `zodOutputFormat` obliga a respetar los campos y tipos.
2. **Permiso para no saber.** `null` y `dudas` evitan que rellene huecos con datos inventados. Es la línea que más errores quita.
3. **Una comprobación que no depende de la IA.** Sumar base e IVA detecta casi todas las lecturas malas. Las facturas con retención de IRPF saldrán en «revisar»: añade ese campo si las usas.
4. **Una persona revisa solo lo dudoso**, no todo ni nada.

## Cuánto cuesta
Depende de las páginas y de la resolución. No lo adivines: imprime `r.usage` en tus primeras diez facturas y multiplica por el [precio vigente](@/tokens/novedades). Después prueba lo mismo con `claude-haiku-5-5`: si acierta igual en **tus** facturas, cuesta una fracción. Con cientos de ficheros y sin prisa, la API de lotes baja el precio a la mitad.

## Adáptalo
Cambia el esquema y el texto; el resto sirve igual:
| Entrada | Campos |
|---|---|
| Currículos | nombre, años de experiencia, tecnologías |
| Contratos | partes, fecha de fin, renovación automática, preaviso |
| Fotos de una pizarra | tarea, responsable, fecha |
| Capturas de una web | elemento, problema de accesibilidad, gravedad |

## Límites
- PDF: hasta 600 páginas y 128 MB por petición en la API de Claude, sin contraseña. Los muy densos conviene partirlos.
- Letra manuscrita y fotos movidas: acierta mucho, no siempre. Por eso existe la columna «revisar».

> [!SEC] Datos personales
> Una factura contiene datos de terceros. Comprueba que puedes enviarla a un proveedor externo, qué retención aplica y no guardes el contenido en los registros. Y un PDF ajeno puede traer [instrucciones ocultas](@/seguridad/prompt-injection): este programa solo extrae datos y no tiene herramientas, así que el daño posible es pequeño. Mantenlo así.

Fuente: [salidas estructuradas](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), [PDF](https://platform.claude.com/docs/en/build-with-claude/pdf-support) y [visión](https://platform.claude.com/docs/en/build-with-claude/vision).

=== esquema
# Entrada
- PDF o imagen — el modelo ve la página completa.
- Esquema Zod — define campos y tipos.
# Fiabilidad
- null y dudas — permiso para no inventar.
- Suma de control — detecta lecturas malas sin IA.
- Columna revisar — la persona mira solo lo dudoso.
# Coste
- usage — mide con tus ficheros antes de escalar.
- Lotes — mitad de precio sin prisa.
=== test
? ¿Qué reduce más los datos inventados?
* Permitir null y pedir que explique las dudas
- Escribir el prompt en mayúsculas
- Pedir la respuesta dos veces
! Si no puede decir «no lo sé», rellenará el hueco.
? ¿Para qué sirve comprobar que base + IVA = total?
- Para ahorrar tokens
* Para detectar lecturas erróneas sin depender del modelo
- Para que el CSV sea válido
! Una regla sencilla vigila al modelo.
? Quieres abaratarlo. ¿Qué haces primero?
- Cambiar al modelo más barato sin mirar
- Quitar la validación
* Probar el barato con tus facturas y comparar aciertos
! El ahorro solo cuenta si acierta igual.
