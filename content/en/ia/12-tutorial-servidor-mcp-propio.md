---
title: Tutorial: connect your data to AI with MCP
desc: Tutorial to build an MCP server that lets Claude query your SQLite data in read-only mode, test it, connect it and use it without risks.
pkgs: @modelcontextprotocol/server, @modelcontextprotocol/client, zod
---
You want to ask "which customers have not bought since October?" and have the AI look it up in **your** database. That is an [MCP](@/ia/mcp) server: a small program that offers tools. This one uses SQLite, which ships with Node, and is **read-only**.

## Setup
```bash
mkdir my-mcp && cd my-mcp && npm init -y && npm pkg set type=module
npm install @modelcontextprotocol/server @modelcontextprotocol/client zod
```
Test data, `create-data.ts`:
```ts
import {DatabaseSync} from 'node:sqlite';

const db = new DatabaseSync('shop.db');
db.exec(`
  CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, customer TEXT, date TEXT, total REAL);
  DELETE FROM orders;
  INSERT INTO orders (customer, date, total) VALUES
    ('Ana', '2026-09-12', 80), ('Ana', '2026-12-02', 45.5),
    ('Luis', '2026-08-30', 120), ('Marta', '2026-12-18', 60);
`);
```

## The server
`server.ts`:
```ts
import {McpServer} from '@modelcontextprotocol/server';
import {StdioServerTransport} from '@modelcontextprotocol/server/stdio';
import {fileURLToPath} from 'node:url';
import {DatabaseSync} from 'node:sqlite';
import * as z from 'zod/v4';

const path = fileURLToPath(new URL('shop.db', import.meta.url));
const db = new DatabaseSync(path, {readOnly: true});
const text = (data: unknown) => ({content: [{type: 'text' as const, text: JSON.stringify(data)}]});
const date = z.string().regex(/^\d{4}-\d{2}-\d{2}$/).describe('YYYY-MM-DD');

const server = new McpServer({name: 'shop', version: '1.0.0'});

server.registerTool('inactive_customers', {
  description: 'Customers whose last order is before a date. Use it for win-back campaigns.',
  inputSchema: z.object({since: date}),
}, async ({since}) => text(db.prepare(
  'SELECT customer, MAX(date) AS last_order, SUM(total) AS spent FROM orders GROUP BY customer HAVING MAX(date) < ? ORDER BY spent DESC LIMIT 50',
).all(since)));

server.registerTool('sales', {
  description: 'Number of orders and total amount between two dates, both included.',
  inputSchema: z.object({since: date, until: date}),
}, async ({since, until}) => text(db.prepare(
  'SELECT COUNT(*) AS orders, COALESCE(SUM(total), 0) AS amount FROM orders WHERE date BETWEEN ? AND ?',
).get(since, until)));

await server.connect(new StdioServerTransport());
console.error('Server ready');   // never console.log: standard output belongs to the protocol
```

## Test it without AI
If it fails, better to know before blaming the model. `try.ts`:
```ts
import {Client} from '@modelcontextprotocol/client';
import {StdioClientTransport} from '@modelcontextprotocol/client/stdio';

const client = new Client({name: 'test', version: '1.0.0'});
await client.connect(new StdioClientTransport({command: 'node', args: ['server.ts']}));
console.log((await client.listTools()).tools.map(t => t.name));
const r = await client.callTool({name: 'inactive_customers', arguments: {since: '2026-10-01'}});
console.log(r.content);
await client.close();
```
```bash
node create-data.ts && node try.ts
```
You should see Luis, whose last order was on 30 August.

## Connect it to Claude Code
```bash
claude mcp add shop -- node /full/path/my-mcp/server.ts
claude mcp list
```
And ask in plain language:
```text
Which customers have not bought since October? Draft a short email for each one.
Show them to me, do not send anything.
```
With `--scope project` it is saved in `.mcp.json` and shared with the whole team.

## What separates a good server from a dangerous one
| Decision | Why |
|---|---|
| Specific tools (`inactive_customers`) instead of an `execute_sql` | The model gets it right more often and cannot read what you do not offer |
| `readOnly: true` | Even if it is wrong or tricked, it deletes nothing |
| Parameters with `?` | Prevents SQL injection |
| `LIMIT 50` | A huge result fills the context and costs money |
| A description with "use it for..." | It is what the model reads to choose it |

> [!SEC] The data leaves your machine
> Whatever a tool returns is sent to the model. Do not expose columns it does not need: email, ID number or address. And text written by a customer can contain [malicious instructions](@/seguridad/prompt-injection).

## Next step
If you want it to write (create an order, tag an email), do it in a separate tool, with the smallest possible effect, and let the agent ask for permission every time.

Source: [MCP SDK](https://github.com/modelcontextprotocol/typescript-sdk), [MCP in Claude Code](https://code.claude.com/docs/en/mcp-quickstart) and [SQLite in Node](https://nodejs.org/api/sqlite.html).

=== esquema
# Pieces
- Server — offers tools with a name, description and schema.
- Test client — checks without spending on AI.
- claude mcp add — connects it to Claude Code.
# Security
- Read-only — a mistake does not delete data.
- Specific tools — no free-form SQL.
- Few columns — what you return leaves your machine.
=== test
? Why not offer a tool that runs any SQL?
* Because the model could read or break what it should not
- Because SQLite does not allow it
- Because MCP only supports two tools
! Expose only the queries you want to allow.
? The server breaks when you add a console.log. Why?
- Node 26 removed it
* The protocol uses standard output
- A semicolon is missing
! Write messages with console.error.
? What does the model read to decide whether to use your tool?
- The SQL code
- The file name
* The name, the description and the schema
! A good description says what it does and when to use it.
