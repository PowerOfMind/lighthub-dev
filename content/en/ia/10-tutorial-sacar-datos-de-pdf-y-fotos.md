---
title: Tutorial: get data out of PDFs and photos with AI
desc: Tutorial to turn PDF invoices or photos of receipts into tidy data with the Claude API, with tested code, validation and how to measure the cost.
pkgs: @anthropic-ai/sdk, zod
---
You have a folder of invoices and you want a spreadsheet. Not long ago this took OCR and a template per vendor; today it is **one 50-line file**. The model sees the page, tables and stamps included, and returns data in exactly the shape you ask for.

## Setup
```bash
mkdir invoices && cd invoices && npm init -y && npm pkg set type=module
npm install @anthropic-ai/sdk zod
export ANTHROPIC_API_KEY=...      # create it at platform.claude.com
```
Put two or three PDFs or photos in `input/`.

## The program
Save it as `extract.ts`:
```ts
import Anthropic from '@anthropic-ai/sdk';
import {zodOutputFormat} from '@anthropic-ai/sdk/helpers/zod';
import {readdir, readFile, writeFile} from 'node:fs/promises';
import {extname} from 'node:path';
import {z} from 'zod';

const Invoice = z.object({
  vendor: z.string(),
  number: z.string().nullable().describe('null if not present'),
  date: z.string().nullable().describe('YYYY-MM-DD format'),
  net: z.number().nullable(),
  tax: z.number().nullable(),
  total: z.number().nullable(),
  doubts: z.array(z.string()).describe('illegible or ambiguous fields, and why'),
});

const TYPES = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp'} as const;
const client = new Anthropic();

function block(name: string, data: string): Anthropic.ContentBlockParam {
  const ext = extname(name).toLowerCase();
  if (ext === '.pdf') return {type: 'document', source: {type: 'base64', media_type: 'application/pdf', data}};
  return {type: 'image', source: {type: 'base64', media_type: TYPES[ext as keyof typeof TYPES], data}};
}

const rows: unknown[][] = [['file', 'vendor', 'number', 'date', 'net', 'tax', 'total', 'review']];
for (const f of (await readdir('input')).filter(n => /\.(pdf|jpe?g|png|webp)$/i.test(n))) {
  const r = await client.messages.parse({
    model: 'claude-opus-5-6',
    max_tokens: 16000,
    messages: [{role: 'user', content: [
      block(f, await readFile(`input/${f}`, 'base64')),
      {type: 'text', text: 'Extract the data from this invoice. Do not calculate or guess: if a value cannot be read, use null and explain it in doubts.'},
    ]}],
    output_config: {format: zodOutputFormat(Invoice)},
  });
  const d = r.parsed_output;
  if (r.stop_reason !== 'end_turn' || !d) { rows.push([f, '', '', '', '', '', '', `no data: ${r.stop_reason}`]); continue; }

  const warnings = [...d.doubts];
  if (d.net === null || d.tax === null || d.total === null) warnings.push('an amount is missing');
  else if (Math.abs(d.net + d.tax - d.total) > 0.02) warnings.push('net + tax does not equal the total');
  rows.push([f, d.vendor, d.number, d.date, d.net, d.tax, d.total, warnings.join('; ')]);
  console.log(f, d.total, warnings.length ? 'REVIEW' : 'ok');
}
// The apostrophe stops a text from running as a formula
const cell = (v: unknown) => typeof v === 'number' ? String(v)
  : `"${String(v ?? '').replace(/^(?=[=+@-])/, "'").replaceAll('"', '""')}"`;
await writeFile('invoices.csv', '\ufeff' + rows.map(f => f.map(cell).join(',')).join('\n'));
```
```bash
node extract.ts        # Node 24 runs TypeScript directly
```
Open `invoices.csv` in Excel or LibreOffice and filter by the "review" column.

## Why it works: four decisions
1. **A schema, not "give me JSON".** `zodOutputFormat` forces the fields and types.
2. **Permission not to know.** `null` and `doubts` stop it from filling gaps with invented data. It is the line that removes the most errors.
3. **A check that does not depend on AI.** Adding net and tax catches almost every misreading. Invoices with discounts or withholding will land in "review": add that field if you use them.
4. **A person reviews only what is doubtful**, not everything and not nothing.

## What it costs
It depends on pages and resolution. Do not guess: print `r.usage` on your first ten invoices and multiply by the [current price](@/tokens/novedades). Then try the same with `claude-haiku-5-5`: if it does as well on **your** invoices, it costs a fraction. With hundreds of files and no rush, the batch API halves the price.

## Adapt it
Change the schema and the text; the rest stays the same:
| Input | Fields |
|---|---|
| CVs | name, years of experience, technologies |
| Contracts | parties, end date, automatic renewal, notice period |
| Photos of a whiteboard | task, owner, date |
| Screenshots of a website | element, accessibility problem, severity |

## Limits
- PDF: up to 600 pages and 128 MB per request on the Claude API, no password. Split very dense ones.
- Handwriting and blurry photos: often right, not always. That is why the "review" column exists.

> [!SEC] Personal data
> An invoice contains other people's data. Check that you may send it to an external provider and what retention applies, and do not store the content in logs. And someone else's PDF can carry [hidden instructions](@/seguridad/prompt-injection): this program only extracts data and has no tools, so the possible damage is small. Keep it that way.

Source: [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), [PDF](https://platform.claude.com/docs/en/build-with-claude/pdf-support) and [vision](https://platform.claude.com/docs/en/build-with-claude/vision).

=== esquema
# Input
- PDF or image — the model sees the whole page.
- Zod schema — defines fields and types.
# Reliability
- null and doubts — permission not to invent.
- Checksum — catches misreadings without AI.
- Review column — a person looks only at what is doubtful.
# Cost
- usage — measure with your files before scaling.
- Batches — half price when there is no rush.
=== test
? What reduces invented data the most?
* Allowing null and asking it to explain its doubts
- Writing the prompt in capitals
- Asking for the answer twice
! If it cannot say "I do not know", it will fill the gap.
? What is checking that net + tax = total for?
- Saving tokens
* Catching misreadings without depending on the model
- Making the CSV valid
! A simple rule keeps an eye on the model.
? You want it cheaper. What do you do first?
- Switch to the cheapest model without looking
- Remove the validation
* Try the cheap one on your invoices and compare accuracy
! The saving only counts if it is just as accurate.
