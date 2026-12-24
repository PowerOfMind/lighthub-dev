---
title: What's new that changes your AI spending
desc: New prices, caching, effort levels and limits in Claude and Claude Code in late 2026, with simple sums to see what actually saves you money.
pkgs: @anthropic-ai/sdk, @anthropic-ai/claude-agent-sdk
---
Reviewed on 24 December 2026 against the official pricing page. Three changes move the bill: **reading from cache costs half what it did** on Opus and Sonnet 5.5 and 5.6, **default effort has dropped to medium**, and Haiku 5.5 is very cheap… up to 100,000 tokens.

## Prices per million tokens
| Model | Input | Cache read | Output | Batch (input / output) |
|---|---|---|---|---|
| Fable 5.2 | $8 | $0.20 | $40 | $4 / $20 |
| Opus 5.6 | $4 | $0.20 | $20 | $2 / $10 |
| Sonnet 5.6 | $2 | $0.10 | $10 | $1 / $5 |
| Haiku 5.5, up to 100,000 | $0.10 | $0.01 | $0.50 | $0.05 / $0.25 |
| Haiku 5.5, over 100,000 | $0.50 | $0.05 | $2.50 | $0.25 / $1.25 |

Writing to cache costs 1.25 times the input (5 minutes) or 2 times (1 hour). The 5-minute one pays off after one read; the 1-hour one, after two.

> [!WARN] The Haiku jump
> With 101,000 input tokens, Haiku 5.5 charges the **whole** request at the higher price: five times more. Tokens read from cache count too. Trim below 100,000.

## A quick sum
One Opus 5.6 request with 100,000 tokens of repeated context and a 2,000-token answer:
| | Input | Output | Total |
|---|---|---|---|
| No cache | $0.40 | $0.04 | $0.44 |
| All the context in cache | $0.02 | $0.04 | $0.06 |

That is seven times less. In a long conversation, keeping the start of the prompt stable saves more than switching models.

## Careful when comparing models
Claude 4.7 and later models use a different tokenizer, which produces about **30% more tokens** for the same text. If you come from Sonnet 4.6 or earlier, do not compare only the price per million: count your own texts with the counting API.

## Claude Code
- **Effort**: Opus 5.6, Sonnet 5.6 and Haiku 5.5 start at medium. Raise it with `/effort` only if the task calls for it. Thinking cannot be turned off on these models.
- **`/usage` now recommends**: it shows which skills, subagents and MCP servers use the most and suggests changes. Press `f` to have it apply the ones it can.
- **Cache line** in `/usage`: share served from cache, misses and their likely cause.
- **`/clear name`** saves the session under that name and starts fresh; go back with `/resume`.
- **`opusplan`**: Opus to plan and Sonnet to execute.
- **Spending while idle**: scheduled tasks and background commands can send the full context while you are not looking. Close what you do not use.

Official reference for companies: about $13 per person per active day on average, and under $30 for 90%.

## What to do this week
1. Open `/usage` and apply the first recommendation.
2. If you have an app on the API, check `cache_read_input_tokens`: if it is 0, you are overpaying ([how caching works](@/tokens/prompt-caching-en-la-api)).
3. Move anything that does not need an immediate answer to batches: half the price.

Source: [pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Claude Code costs](https://code.claude.com/docs/en/costs) and [model configuration](https://code.claude.com/docs/en/model-config).

=== esquema
# Price
- Cache — reading costs 5% of the input on Opus and Sonnet 5.6.
- Batches — half price when there is no rush.
- Haiku 5.5 — watch the 100,000-token threshold.
# Claude Code
- /usage — attributes spending and recommends.
- /effort — medium by default on the 5.6 models.
- opusplan — plan with Opus, execute with Sonnet.
=== test
? You send 120,000 tokens to Haiku 5.5. How are they charged?
- The first 100,000 cheap and the rest expensive
* The whole request at the higher price
- Free if they are cached
! Each request is priced as a whole by its length.
? What usually saves the most in a long conversation with the same context?
* Having the context read from cache
- Asking for answers in English
- Raising max_tokens
! Reading costs a fraction of the input.
? You compare Sonnet 4.6 with Opus 5.6 by price per million. What are you forgetting?
- That Opus has no cache
- That the price is per word
* That the new tokenizer produces more tokens
! About 30% more for the same text.
