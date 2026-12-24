---
title: Useful AI recipes: 12 things you can do today
desc: Useful AI recipes ready to copy: fixing bugs, reviewing PRs, automating tasks, analysing spreadsheets, researching and checking the answers.
pkgs: @anthropic-ai/claude-code, @openai/codex, @playwright/mcp
---
Twelve short recipes. Each says what to ask, how to know it went well and where it tends to fail. Change whatever is in square brackets.

## Coding
### 1. Fix a bug without breaking something else
```text
[Full error and steps to reproduce it]
First write a test that fails for this reason and show me that it fails.
Then fix it with the smallest change. Do not touch anything else.
```
**It went well if** the test fails before and passes after. **It fails if** it changes the test to make it pass: check the diff.

### 2. Understand a project that is not yours
```text
Explain this repository: what it does, where a request comes in and where data is
stored. Cite file and line for every claim. End with the three things that would
surprise me most if I had to change it.
```

### 3. Turn a screenshot into code
Drag the image into the chat:
```text
Reproduce this screen with [React and Tailwind]. Use the components that already
exist in src/components. When done, take a screenshot at 390 and 1280 px, compare
it with the original and fix the differences.
```

### 4. Let it work until a goal is met
```text
/goal "npm run lint" and "npm test" exit without errors and no rule or test has been disabled, or stop after 15 turns
```
This is Claude Code. The condition must be checkable; the second part stops it from cheating.

### 5. Review every pull request
In Claude Code, run `/install-github-app` and follow the steps. Then just comment on the PR:
```text
@claude review this change. Only failures that affect users, with how to reproduce them.
```
It counts as usage of your plan or the API: set `--max-turns` in the workflow.

## Automating
### 6. Watch something while you do something else
```text
/loop 10m check whether the deployment has finished; if it failed, tell me the first error in the log
```
It lasts as long as the open session. For something permanent, use scheduled tasks in the cloud.

### 7. Use AI inside a script
```bash
git log --since="7 days ago" --oneline \
  | claude -p "Summarise these commits in 5 points for someone who does not code" > summary.md
```
`claude -p` answers and exits. It works in cron, a git hook or GitHub Actions.

### 8. Test your site like a user
```bash
claude mcp add playwright -- npx -y @playwright/mcp@latest
```
```text
Open http://localhost:3000 and buy a product using only the keyboard.
Tell me at which step you got stuck and take a screenshot.
```

## Analysing
### 9. Read a long document without anything made up
```text
Answer only from this document. In every answer copy the literal sentence you rely
on and its page. If it is not there, say "not stated".
When does the contract renew and how much notice is required?
```
Search for the quoted sentence: if it is not in the document, discard the answer.

### 10. Get value from a spreadsheet
```text
Analyse this CSV with code, not by eye. First tell me rows, columns, gaps and odd
values. Then: which [product] explains the drop in [November]? Show me the calculation.
```
"With code" matters: a model doing mental arithmetic is confidently wrong.

### 11. Research before deciding
```text
I have to choose between [Postgres and MongoDB] for [a booking app with 2 people].
Find sources from this year. Give me your recommendation, the strongest argument
AGAINST it and which fact would change your mind.
```

### 12. Have it criticise your idea
```text
This is my plan: [plan]. Play the sceptical investor: the three most likely reasons it
will fail, in order, and the cheapest test to rule out the first one.
Do not congratulate me.
```

## The rule that applies to all of them
A good request has **four parts**: what you want, with what material, what it must not touch and **how it is checked**. If the fourth is missing, you will be the one finding the error.

> [!WARN] Where not to use it unreviewed
> Figures you are going to publish, legal or medical text, anything that deletes, pays or sends. There the AI prepares and you decide.

Related: [full app tutorial](@/ia/tutorial-app-con-agente-de-codigo) and [prompts that work](@/ia/prompts-que-funcionan).

Source: [goals](https://code.claude.com/docs/en/goal), [scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks), [GitHub Actions](https://code.claude.com/docs/en/github-actions) and [MCP](https://code.claude.com/docs/en/mcp-quickstart).

=== esquema
# A complete request
- What — the result, not the task.
- Material — files, error, screenshot.
- Limits — what it must not touch.
- Check — how you know it is right.
# Automating
- /goal — works until a condition is met.
- /loop — repeats every so often.
- claude -p — one step inside a script.
=== test
? What is missing from "fix the login"?
- An emoji
* How to reproduce the failure and how to check it is fixed
- Saying please
! Without a check, you are the one who finds the error.
? You ask it to analyse a CSV. Why add "with code"?
* Because mental arithmetic leads to mistakes
- To make it take longer
- Because the CSV cannot be read
! Code also leaves a calculation you can review.
? What does "no test has been disabled" prevent in a goal?
- Spending tokens
- Using another model
* Meeting the condition by cheating
! It closes the easiest shortcut.
