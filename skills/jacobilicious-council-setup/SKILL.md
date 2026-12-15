---
name: jacobilicious-council-setup
description: "Start when the user wants to set up, check or change the council: which AI models sit on it, the default target and rounds, screen sizes for page reviews, or the marketing advisors. Start when /jacobilicious-council finds no settings file. Not for running a council: /jacobilicious-council does that."
---

# Jacobilicious council setup

Write the settings file `~/.claude/jacobilicious/council.md` that
`/jacobilicious-council` reads. On a rerun, change only what the user asks
for and keep the rest.

Before your first message, read `~/.claude/jacobilicious/brand.md` and use its
voice in chat. If the file is missing, use a plain, friendly tone.

## Steps

1. Seats. Test every candidate with 1 short call that asks for "OK":
   - every Claude model the subagent tool offers, such as opus, sonnet and haiku
   - other AI tools on this computer: `codex` (OpenAI) and `gemini` (Google).
     Check with `command -v`. Write a command template that reads the
     prompt from a file, with `<brief-file>` where the file path goes, and
     that cannot change files. Test it on a file that asks for "OK".
     Record the template, not the test.

   Show a table: seat, model, works yes or no. Recommend 3 or 4 seats, with
   at least 1 non-Claude tool if one works, because models from different
   makers judge more independently. Never install a tool or sign in for the
   user. If they want a missing tool, explain the steps.
2. Defaults: target 9 out of 10, 4 rounds, 2 when only text changes. Show
   them and change them on request.
3. Page sizes: explore at Desktop 1440×900, finish at Phone 390×844. Ask
   whether to add Laptop 1366×768 or Tablet 820×1180.
4. Advisors, only when the user wants growth mode now:
   - Ask which decisions they face most: positioning, pricing, offer,
     channels, ads, content, launch or sales.
   - Suggest 6 to 8 well-known people with published work, 1 lens each, and
     at least 2 who often disagree with the others. The user picks.
   - Write 1 dossier per pick to
     `<business repo>/skill-data/jacobilicious-council/advisors/<name>.md`,
     using the template below. Without a Repos table, use
     `~/.claude/jacobilicious/council-advisors/`.
   - Build each dossier from published work. Use web search when available.
     Every position names its source and year. List a quote only when you
     read the exact words in that source. Without web search, list no quotes.
5. Show the full settings file. Write it after the user says yes. If you
   wrote dossiers in a repo with `bin/save`, run it.
6. Tell the user to start with `/jacobilicious-council`.

## Settings file

```markdown
# Council settings
Checked: <date>

## Seats
| Seat | Runs as | Call |
|---|---|---|
| <name> | Claude subagent | model: <model> |
| <name> | command | `<command template with <brief-file>>` |

## Defaults
Target: <n> · Rounds: <n>, <n> when only text changes

## Page sizes
Explore: <name> <w>×<h> · Finish: <name> <w>×<h>, …

## Advisors
| Advisor | Lens | Dossier |
|---|---|---|
| <name> | <3-6 words> | <path> |
```

## Dossier template

```markdown
# <Name>
Lens: <3-6 words>
Source for a simulation only. Not the person's view on any business.

## Positions
- <position in plain words>: <source, year>

## Quotes
- "<exact words>": <source, year>

## Questions they ask
- <paraphrased question>

## Disagrees with
- <advisor or common view>: <why>

## Not covered
- <topics their work does not address>
```
