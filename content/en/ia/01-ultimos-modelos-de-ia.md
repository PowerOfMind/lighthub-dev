---
title: The latest AI models and what you can do with them
desc: The latest AI models from Anthropic, OpenAI and Google in December 2026: what they can do, what they cost and how to try each capability today.
pkgs: @anthropic-ai/sdk, openai, @google/genai
---
Reviewed on 24 December 2026 on each company's official site. If you read nothing else: to get started, **any** of the three main models will do. What makes the difference is how you use it, and that is what the tutorials at the end are for.

## Who is who
| Model | Price | For | Company |
|---|---|---|---|
| **Claude Fable 5.2** | $8 / $40 | Hardest, longest work | Anthropic |
| **GPT-6.3 Astra** | $8 / $40 | Hardest, longest work | OpenAI |
| **Gemini 4 Carbon** | not verified | Hardest, longest work | Google |
| **Claude Opus 5.6** | $4 / $20 | Everyday work, coding | Anthropic |
| **Claude Sonnet 5.6** | $2 / $10 | Everyday work, cheaper | Anthropic |
| **GPT-6.2 Sol** | $2 / $10 | Everyday work, coding | OpenAI |
| **Gemini Helium** | $1.50 / $7.50 | Everyday work and volume | Google |
| **Claude Haiku 5.5** | $0.10 / $0.50 | High volume | Anthropic |
| **GPT-6 Luna** | $0.10 / $0.50 | High volume | OpenAI |

Price per million input / output tokens, on the API and with short prompts: the GPT models charge more above 272,000 tokens and Haiku 5.5 above 100,000. Carbon prices are missing because I could not verify them. Google also has Gemini 4 Argon, announced in September with limited access; check its status before counting on it.

> [!TIP] Do not choose by the table
> Every company publishes the benchmarks it wins. Run your own ten tasks through two models and compare: it takes an afternoon and is worth more than any leaderboard.

## What they can do today, and how to try it

### Work on their own for hours
It is no longer question and answer: they write code, run it, see the failure and fix it. GPT-6.3 Astra has a persistent mode (beta) that can spend **up to 24 hours** on a single task. Claude Code works until a condition is met.
```text
/goal "npm test" exits without errors and no test has been disabled, or stop after 20 turns
```
**Where it fails**: without a way to check the result, it spends hours on something you did not want. **Do it yourself**: [build an app with an agent](@/ia/tutorial-app-con-agente-de-codigo).

### Read documents, photos and screenshots
Invoices, contracts, whiteboards, charts. All three providers accept images and PDFs. One million tokens hold about 555,000 words (measured on Claude).
**Where it fails**: very small or blurry text. **Do it yourself**: [get data out of PDFs and photos](@/ia/tutorial-sacar-datos-de-pdf-y-fotos).

### Understand video and audio
| You want to | Use |
|---|---|
| Ask about a video | Gemini, or GPT-6.3 Astra (the only OpenAI model that supports it) |
| Analyse audio, including tone | Gemini or GPT-6.3 Astra |
| Transcribe | GPT-Transcribe or Gemini Transcribe 1 |
| Talk live by voice | GPT-Live or Gemini Live |

Claude does not take audio or video: transcribe first, or give it frames.
```text
Watch this recording of someone testing my website. Give me a table with the minute,
what they were trying to do, where they hesitated and what you would change.
Separate what you can see from what you are guessing.
```

### Drive a browser or a computer
They see the screen, click and type. Useful for testing your site, filling in repetitive forms or using a program with no API.
```bash
claude --chrome      # Claude Code uses your browser
```
**Where it fails**: it is slow, and a malicious page can give it orders. Use a session without your accounts and confirm payments and submissions yourself.

### Use your tools and data
Through MCP they query your database, calendar or task manager. **Do it yourself**: [connect your data with MCP](@/ia/tutorial-servidor-mcp-propio).

### Create and edit images
| Model | Good at |
|---|---|
| Nano Banana 3 (Google) | Changing one object without touching the rest, transparent backgrounds, layers, up to 8K |
| GPT-Image-2.6 (OpenAI) | Generating and editing; Flare for fast iteration, Sunburst for detail |

```text
Change only the mug to a glass. Do not alter the light, the background or the hand.
```
Claude does not generate photos, but it does make SVG, charts and pages with code.

### Work as a team
A capable model plans and several cheap ones execute in parallel. Ideal for reviewing many files or researching several sources at once, and it **multiplies the cost**. Start with one.

## The same request on all three APIs
The examples read the key from the environment: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GEMINI_API_KEY`.
```ts
import Anthropic from '@anthropic-ai/sdk';
import OpenAI from 'openai';
import {GoogleGenAI} from '@google/genai';

const question = 'Explain what a database index is with a cooking example.';

const claude = await new Anthropic().messages.create({
  model: 'claude-opus-5-6', max_tokens: 16000,
  output_config: {effort: 'medium'},
  messages: [{role: 'user', content: question}],
});
for (const b of claude.content) if (b.type === 'text') console.log(b.text);

const gpt = await new OpenAI().responses.create({
  model: 'gpt-6.2-sol', reasoning: {effort: 'medium'}, input: question,
});
console.log(gpt.output_text);

const gemini = await new GoogleGenAI({}).interactions.create({
  model: 'gemini-4-hydrogen', generation_config: {thinking_level: 'medium'}, input: question,
});
console.log(gemini.output_text);
```
On all three, the dial that matters is **effort**: low to classify or summarise, medium for almost everything, high only if you measure that it helps.

## What they still do badly
- **They make things up with confidence.** Less than before, but it happens. Ask for literal quotes and check them.
- **They do not know recent events.** GPT-6.3 Astra stops at May 2026 and Opus 5.6 at October. For anything new, turn on search or paste the docs.
- **They are bad at mental arithmetic.** Ask them to do it with code.
- **They agree with you.** Ask "what is the argument against?".
- **They obey other people's text.** A web page or a PDF can carry [hidden instructions](@/seguridad/prompt-injection).

## Where do I start?
1. **You do not code**: open Claude, ChatGPT or Gemini and try three [recipes](@/ia/recetas-utiles-con-ia).
2. **You code**: do the [app tutorial](@/ia/tutorial-app-con-agente-de-codigo) this afternoon.
3. **You run a business**: [put a chat on your site](@/ia/tutorial-chat-con-ia-en-tu-web) or automate reading invoices.

Source: [Claude models](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI models](https://developers.openai.com/api/docs/models), [GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model), [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) and [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/).

=== esquema
# Choosing
- Your ten tasks — the only ranking that matters.
- Effort — raise it only if you measure an improvement.
# Capabilities
- Hours of autonomous work — with a goal that can be checked.
- Documents and images — all three providers.
- Video and audio — Gemini and GPT-6.3 Astra.
- Browser — useful, and vulnerable to malicious pages.
# Limits
- Making things up — ask for quotes and check them.
- Cutoff date — turn on search.
=== test
? You want to ask about the contents of a video. Which model can NOT do it directly?
- Gemini
- GPT-6.3 Astra
* Claude Opus 5.6
! Claude takes text and images; transcribe or extract frames first.
? What does an agent need to work for hours without getting lost?
* A condition that can be checked
- A very long prompt
- The most expensive model
! Without a check it does not know when it is done.
? How do you choose between two models?
- By the latest leaderboard
* By running your own tasks through both
- By the version number
! Public benchmarks rarely look like your work.
