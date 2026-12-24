---
title: What's new in AI for coding
desc: What's new in AI for coding in late 2026: current Claude models, sessionless MCP, new SDKs and the Claude Code changes that affect you.
pkgs: @anthropic-ai/sdk, @anthropic-ai/claude-agent-sdk, @modelcontextprotocol/server, @modelcontextprotocol/client, openai, @openai/agents, @openai/codex, @google/genai, ai
---
Reviewed on 24 December 2026. This is the page on this site that expires fastest: trust the date and check anything you are going to pay for on the provider's site.

> [!NOTE] Scope
> Only what was checked against official documentation or repositories is here. That is why there is more detail on Claude and MCP than on other providers: this is not a comparison or a recommendation. For OpenAI and Google, see their [OpenAI models](https://platform.openai.com/docs/models) and [Gemini models](https://ai.google.dev/gemini-api/docs/models) pages.

## Current Claude models
| Model | Identifier | For | Input / output per million |
|---|---|---|---|
| Fable 5.2 | `claude-fable-5-2` | The hardest, longest-running work | $8 / $40 |
| Opus 5.6 | `claude-opus-5-6` | Coding and agents, the starting point | $4 / $20 |
| Sonnet 5.6 | `claude-sonnet-5-6` | High volume with good quality | $2 / $10 |
| Haiku 5.5 | `claude-haiku-5-5` | Classifying, extracting, simple tasks | $0.10 / $0.50 (up to 100,000 input tokens) |

All support 1 million tokens of context. On Opus and Sonnet 5.6 thinking cannot be turned off: you control it with effort, which defaults to medium.

## If you call the Claude API
Version `2026-10-21` and SDK 1.0 break old code:
- **`temperature`, `top_p` and `top_k` return a 400 error.** Remove them.
- `budget_tokens` no longer works on current models: use `output_config: {effort: 'high'}`.
- The key travels in `Authorization: Bearer`, not in `X-Api-Key`. This affects your proxy if it read that header.
- Check `stop_reason` before reading the response: it can be `refusal` or `max_tokens`.

In Claude Code, `/claude-api api-version` guides the migration.

## MCP really changes
The **2026-07-28** specification simplifies the protocol:
| Before | Now |
|---|---|
| Initial handshake and session (`Mcp-Session-Id`) | **Stateless**: each request carries its version and capabilities |
| The server asks the client (sampling, elicitation) | It returns `input_required` and the client repeats the request with the data |
| Roots, Sampling and Logging | Deprecated, with at least twelve months' notice |
| HTTP+SSE transport | Deprecated: use Streamable HTTP |
| `@modelcontextprotocol/sdk` | `@modelcontextprotocol/server` and `@modelcontextprotocol/client` |

The practical win is that a remote MCP server now fits serverless functions. SDK v1 gets fixes until at least late January 2027. Minimal example in [MCP](@/ia/mcp).

## Claude Code
- **Custom commands are skills.** `.claude/commands/` still works; new ones go in `.claude/skills/name/SKILL.md`.
- **Effort**: Opus and Sonnet 5.6 start at medium and do not inherit the level you saved for 5.5. Change it with `/effort` or Shift+Up or Down.
- **Permissions (breaking)**: a rule such as `Bash(rm *)` no longer covers that command when `xargs` runs it.
- **Hooks**: those that call an MCP tool may run twice if the server restarts; give them `"onFailure": "block"` if they guard something.
- `/code-review` reviews the changes; `--stack` walks stacked branches.

## Tools that already talk to agents
Next.js, Prisma and Angular publish documentation or skills **for the version you have installed**. Use them: it is the most effective way to avoid [invented APIs](@/atascado/versiones-y-apis-inventadas).
```bash
npx @next/codemod@canary agents-md   # AGENTS.md points to the docs for your Next.js
npx prisma skills sync               # skills for your Prisma 8
```
**WebMCP**, an experimental API for a page to expose tools to an agent, can already be tried with Playwright and Angular. In Chromium it has to be enabled with a launch flag: experiment, do not put it in production.

> [!TIP] Do not chase every model
> Keep ten real tasks with their expected result. When a model comes out, run them and decide with data. Switching because of a headline costs more than it saves.

Source: [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing), [migrating to 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21), [MCP changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [MCP SDK](https://github.com/modelcontextprotocol/typescript-sdk) and [Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md).

=== esquema
# Models
- Opus 5.6 — starting point for coding.
- Haiku 5.5 — simple, cheap tasks.
- Effort — replaces temperature and the fixed budget.
# MCP 2026-07-28
- Stateless — handshake and session are gone.
- New packages — server and client instead of sdk.
# Claude Code
- Commands — are now skills.
=== test
? Your app fails with a 400 after moving the Claude SDK to 1.x. What do you check first?
* Whether you send temperature, top_p or top_k
- Whether you use TypeScript
- Whether the prompt is in English
! Those parameters were removed.
? What changes in MCP with version 2026-07-28?
- It only supports Python
* Protocol sessions disappear
- Tools become resources
! Each request carries everything it needs.
? Which package do you install today to build an MCP server in TypeScript?
- @modelcontextprotocol/sdk
- mcp-server
* @modelcontextprotocol/server
! The old one is in maintenance.
? How do you decide whether to switch models?
* By running your own tasks and comparing
- By the launch headline
- By context size
! Measure cost per finished task, not per request.
