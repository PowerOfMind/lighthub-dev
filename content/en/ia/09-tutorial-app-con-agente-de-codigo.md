---
title: Tutorial: build an app with a coding agent
desc: Step-by-step tutorial to build and publish an app with Claude Code or Codex, with the exact prompts, the checks and how to correct course.
pkgs: @anthropic-ai/claude-code, @openai/codex, vite, vitest
---
You are going to build a small but real app, an **expense tracker** that stores its data in the browser, without writing the code by hand. What you learn here is not the app but the method: **specify, plan, build in parts, check**. Set aside an hour.

## What you need
- Node 24, or 26.15.1 onwards, and git.
- An agent: **Claude Code** or **Codex**. The prompts work for both.
```bash
# Claude Code (macOS, Linux, WSL)
curl -fsSL https://claude.ai/install.sh | bash
# Codex
npm install -g @openai/codex
```
On Windows, from PowerShell: `irm https://claude.ai/install.ps1 | iex`.

## Step 1: let the agent interview you
The most expensive mistake is asking for "an expenses app". Create the folder and start here:
```bash
mkdir expenses && cd expenses && git init
claude        # or: codex
```
```text
I want a web app to track my expenses. Before writing any code, ask me, one at
a time, the questions you need to understand what I want. When it is clear, write
SPEC.md with: goal, screens, data stored, what is out of scope and a list of
acceptance criteria that can be checked.
```
Read all of `SPEC.md` and correct it by hand. **It is the most important file in the project.** A good criterion is "after reloading the page, the expenses are still there"; a bad one, "it should be easy to use".

## Step 2: ask for the plan, not the code
In Claude Code, press Shift+Tab until you reach plan mode. In any agent:
```text
Read SPEC.md and propose a plan in 4 or 5 steps, each checkable on its own.
Use Vite, TypeScript and Vitest, with no other dependencies. Do not write code yet.
Tell me which decision in the plan you are least sure about.
```
The last sentence pays off the most: it surfaces what the agent was going to decide for you.

## Step 3: build one step at a time
```text
Do step 1 only. First write the tests for the logic (totals per month, validating
amounts) and then the code. You are done when "npm test" and "npm run build" pass;
show me the output.
```
When it works, save the point:
```bash
git add -A && git commit -m "Step 1: expense logic with tests"
```
One commit per step means any disaster costs one `git restore .`

## Step 4: have it check by looking
Tests do not see a covered button. Give it eyes:
```text
Start the app, open it in the browser, add three expenses, reload and check every
criterion in SPEC.md. Take screenshots on mobile (390 px) and desktop.
Tell me which criterion is NOT met.
```
Claude Code can use your browser with `claude --chrome`. With any agent, Playwright works.

## Step 5: review with fresh eyes
Open a **new session**: whoever wrote the code tends to approve it.
```text
Review this project as if you had to maintain it. Look for real failures: data that
gets lost, amounts with decimals, user text that ends up in innerHTML. Order them by
severity and tell me how to reproduce each one.
```

## Step 6: publish
```text
Prepare the project to be published as a static site: a README on how to run it and
a correct .gitignore. Do not upload anything: tell me which commands I should run.
```
With the repository on GitHub, connect it to Vercel, Netlify or Cloudflare Pages. First go through the [security checklist](@/seguridad/checklist).

## If something goes wrong
| This happens | Do this |
|---|---|
| It is heading the wrong way | Escape to stop it; in Claude Code, `/rewind` goes back |
| Two attempts and still failing | New session with the full error and what is already ruled out ([method](@/atascado/metodo)) |
| It changes things you did not ask for | "Only touch these files: ..." and check `git diff` |
| It says it works and it does not | Ask for the command output, not its opinion |

## Take it further
Once you trust the tests, set a goal and let it work until it is met (Claude Code):
```text
/goal every criterion in SPEC.md has a passing test and "npm run build" exits without errors, or stop after 20 turns
```

> [!WARN] What is still yours
> The agent decides quickly and confidently, also when it is wrong. Deciding **what** to build, reading the diff and pressing publish are your job.

Source: [Claude Code quickstart](https://code.claude.com/docs/en/quickstart), [best practices](https://code.claude.com/docs/en/best-practices), [goals](https://code.claude.com/docs/en/goal) and [Codex CLI](https://github.com/openai/codex).

=== esquema
# Before the code
- Interview — the agent asks and you decide.
- SPEC.md — criteria that can be checked.
- Plan — small steps and doubts in plain sight.
# Building
- One step, one commit — going back costs one command.
- Tests first — the agent knows when it is done.
# Closing
- Check in the browser — what tests do not see.
- Review in another session — fresh eyes.
=== test
? Which is a good acceptance criterion?
- It should be easy to use
* After reloading the page, the expenses are still there
- The code should be clean
! It can be checked with a yes or a no.
? Why review in a new session?
* Because the one that wrote the code tends to approve it
- Because it uses less battery
- Because it deletes the errors
! Without the history, the model judges what is there, not what it intended.
? The agent claims the tests pass. What do you ask for?
- A promise
- Nothing, move on
* The command output
! Evidence is worth more than a claim.
