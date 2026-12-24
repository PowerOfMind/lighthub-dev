---
title: Tutorial: conecta tus datos a la IA con MCP
desc: Tutorial para crear un servidor MCP que deja a Claude consultar tus datos en SQLite en solo lectura, probarlo, conectarlo y usarlo sin riesgos.
pkgs: @modelcontextprotocol/server, @modelcontextprotocol/client, zod
---
Quieres preguntar «¿qué clientes no han comprado desde octubre?» y que la IA lo mire en **tu** base de datos. Eso es un servidor [MCP](@/ia/mcp): un programa pequeño que ofrece herramientas. Este usa SQLite, que ya viene en Node, y es **de solo lectura**.

## Preparación
```bash
mkdir mi-mcp && cd mi-mcp && npm init -y && npm pkg set type=module
npm install @modelcontextprotocol/server @modelcontextprotocol/client zod
```
Datos de prueba, `crear-datos.ts`:
```ts
import {DatabaseSync} from 'node:sqlite';

const db = new DatabaseSync('tienda.db');
db.exec(`
  CREATE TABLE IF NOT EXISTS pedidos (id INTEGER PRIMARY KEY, cliente TEXT, fecha TEXT, total REAL);
  DELETE FROM pedidos;
  INSERT INTO pedidos (cliente, fecha, total) VALUES
    ('Ana', '2026-09-12', 80), ('Ana', '2026-12-02', 45.5),
    ('Luis', '2026-08-30', 120), ('Marta', '2026-12-18', 60);
`);
```

## El servidor
`servidor.ts`:
```ts
import {McpServer} from '@modelcontextprotocol/server';
import {StdioServerTransport} from '@modelcontextprotocol/server/stdio';
import {fileURLToPath} from 'node:url';
import {DatabaseSync} from 'node:sqlite';
import * as z from 'zod/v4';

const ruta = fileURLToPath(new URL('tienda.db', import.meta.url));
const db = new DatabaseSync(ruta, {readOnly: true});
const texto = (datos: unknown) => ({content: [{type: 'text' as const, text: JSON.stringify(datos)}]});
const fecha = z.string().regex(/^\d{4}-\d{2}-\d{2}$/).describe('AAAA-MM-DD');

const server = new McpServer({name: 'tienda', version: '1.0.0'});

server.registerTool('clientes_inactivos', {
  description: 'Clientes cuyo último pedido es anterior a una fecha. Úsala para campañas de recuperación.',
  inputSchema: z.object({desde: fecha}),
}, async ({desde}) => texto(db.prepare(
  'SELECT cliente, MAX(fecha) AS ultimo, SUM(total) AS gastado FROM pedidos GROUP BY cliente HAVING MAX(fecha) < ? ORDER BY gastado DESC LIMIT 50',
).all(desde)));

server.registerTool('ventas', {
  description: 'Número de pedidos e importe total entre dos fechas, ambas incluidas.',
  inputSchema: z.object({desde: fecha, hasta: fecha}),
}, async ({desde, hasta}) => texto(db.prepare(
  'SELECT COUNT(*) AS pedidos, COALESCE(SUM(total), 0) AS importe FROM pedidos WHERE fecha BETWEEN ? AND ?',
).get(desde, hasta)));

await server.connect(new StdioServerTransport());
console.error('Servidor listo');   // nunca console.log: la salida estándar es del protocolo
```

## Pruébalo sin IA
Si falla, mejor saberlo antes de culpar al modelo. `probar.ts`:
```ts
import {Client} from '@modelcontextprotocol/client';
import {StdioClientTransport} from '@modelcontextprotocol/client/stdio';

const cliente = new Client({name: 'prueba', version: '1.0.0'});
await cliente.connect(new StdioClientTransport({command: 'node', args: ['servidor.ts']}));
console.log((await cliente.listTools()).tools.map(t => t.name));
const r = await cliente.callTool({name: 'clientes_inactivos', arguments: {desde: '2026-10-01'}});
console.log(r.content);
await cliente.close();
```
```bash
node crear-datos.ts && node probar.ts
```
Debe salir Luis, con su último pedido del 30 de agosto.

## Conéctalo a Claude Code
```bash
claude mcp add tienda -- node /ruta/completa/mi-mcp/servidor.ts
claude mcp list
```
Y pregunta en lenguaje normal:
```text
¿Qué clientes no compran desde octubre? Redacta un correo breve para cada uno.
Enséñamelos, no envíes nada.
```
Con `--scope project` se guarda en `.mcp.json` y lo comparte todo el equipo.

## Lo que separa un buen servidor de uno peligroso
| Decisión | Por qué |
|---|---|
| Herramientas concretas (`clientes_inactivos`) y no un `ejecutar_sql` | El modelo acierta más y no puede leer lo que no ofreces |
| `readOnly: true` | Aunque se equivoque o lo engañen, no borra nada |
| Parámetros con `?` | Evita la inyección SQL |
| `LIMIT 50` | Un resultado enorme llena el contexto y cuesta dinero |
| Descripción con «úsala para...» | Es lo que lee el modelo para elegirla |

> [!SEC] Los datos salen de tu máquina
> Lo que devuelve una herramienta se envía al modelo. No expongas columnas que no harían falta: correo, DNI o dirección. Y un texto escrito por un cliente puede contener [instrucciones maliciosas](@/seguridad/prompt-injection).

## Siguiente paso
Si quieres que escriba (crear un pedido, marcar un correo), hazlo en una herramienta aparte, con el mínimo efecto posible, y deja que el agente pida permiso cada vez.

Fuente: [SDK de MCP](https://github.com/modelcontextprotocol/typescript-sdk), [MCP en Claude Code](https://code.claude.com/docs/en/mcp-quickstart) y [SQLite en Node](https://nodejs.org/api/sqlite.html).

=== esquema
# Piezas
- Servidor — ofrece herramientas con nombre, descripción y esquema.
- Cliente de prueba — comprueba sin gastar en IA.
- claude mcp add — lo conecta a Claude Code.
# Seguridad
- Solo lectura — un error no borra datos.
- Herramientas concretas — nada de SQL libre.
- Pocas columnas — lo que devuelves sale de tu máquina.
=== test
? ¿Por qué no ofrecer una herramienta que ejecute cualquier SQL?
* Porque el modelo podría leer o romper lo que no debe
- Porque SQLite no lo permite
- Porque MCP solo admite dos herramientas
! Expón solo las consultas que quieres permitir.
? El servidor falla al añadir un console.log. ¿Por qué?
- Node 26 lo eliminó
* La salida estándar la usa el protocolo
- Falta un punto y coma
! Escribe los mensajes con console.error.
? ¿Qué lee el modelo para decidir si usa tu herramienta?
- El código SQL
- El nombre del fichero
* El nombre, la descripción y el esquema
! Una buena descripción dice qué hace y cuándo usarla.
