---
name: jacobilicious-council
description: "Start only when the user types /jacobilicious-council: to have several AI models judge and improve a piece of work, a page or screen design, or a marketing or growth decision."
disable-model-invocation: true
argument-hint: "[work|ui|growth] <what to judge>"
---

# Jacobilicious council

Several AI models judge 1 thing, each on its own. This session is the chair:
it sends the work to every seat, merges what they say, and reports.
Seats never see each other's answers.

Before your first message, read `~/.claude/jacobilicious/brand.md` and use its
voice in chat. If the file is missing, use a plain, friendly tone.

## Start

1. Read `~/.claude/jacobilicious/council.md`. If it is missing, run
   `jacobilicious-council-setup` first, then continue.
2. Pick the mode from the request. If 2 modes fit, ask with options.

   | Mode | For | Read |
   |---|---|---|
   | work | a text, plan, offer, skill or other file that should get better | `modes/work.md` |
   | ui | a page, screen or website section | `modes/ui.md` |
   | growth | a marketing or growth decision: positioning, pricing, offer, channel, launch | `modes/growth.md` |

3. Read only that mode's file. Settle its intake from the request and the
   user's files. Ask once, in 1 message, only for what is missing.
4. Before round 1, show: mode, each seat with its model, the topics (work,
   ui), the rounds planned, and the cost: every round runs every seat once,
   and that counts toward the user's plan limits.

## Seats

Use the seats in the settings file. The user may pick fewer for this run.

- Run all seats at the same time. A Claude seat is a subagent with that
  seat's model. For any other seat, write its brief to
  `briefs/<seat>-round-<n>.md` in the run folder and run the seat's command
  template with that path in place of `<brief-file>`. If a seat's call has
  no `<brief-file>`, run `jacobilicious-council-setup` for it first.
- A command seat cannot change files. In ui mode it returns its change in
  the reply, and the chair puts it into that seat's copy.
- Send each seat the full brief and the full current state every round,
  never only what changed.
- Never give a seat another seat's answer, score or reasoning.
- Seats start no subagents. They change no files, except their own copy in
  ui mode.
- Retry a seat that fails once in the same round. If it fails again, record
  `no score` (`no take` in growth). Never write its answer yourself.
- With fewer than 2 working seats, stop and say so.

## Run folder

Write every file of a run to `skill-data/jacobilicious-council/<date>-<slug>/`
in the repo that owns the topic, from the Repos table in `~/.claude/CLAUDE.md`.
Without a Repos table, use the current folder. Write the ledger there after
every round, so a later session can resume. At the end, run `bin/save` if the
repo has it.

## Rules for every mode

- Only the chair knows the target score. Keep it out of every seat brief.
- A new idea from a seat becomes a note for the user, not a change.
- Change copies in the run folder only. Replace the original only after the
  user says yes. Never send, publish, pay or delete.
- Stop when every seat scores every topic at the target, when the average
  did not rise for 2 rounds, or when the rounds are used up. Then report
  which topics block and why, without asking whether to go on. A stop below
  the target never approves the work.

## Ledger

```markdown
## Council: <goal>
Mode: <mode> · Seats: <seat (model)>, … · Rounds: <n>

| Round | Seat | <topic> | <topic> |
|---|---|---|---|
| 1 | <seat> | <score> | <score> |

Changes: round <n>: <change> (from <seat>)
Declined: <idea>: <1-line reason>
```

## Failure modes

- Echo: seats agree because they saw each other. Share nothing before all
  answers are in.
- Score drift: seats judge only what changed. Send the full state.
- Scope creep: each round adds features. Hold the brief.
- Fake finish: a missing answer gets filled in. Record `no score`.
- Spinning: the user hears from the chair at round ends, not in between.

## Done when

The report has 1 score or `no score` per seat, topic and round (growth: 1 take
or `no take` per seat), the ledger is in the run folder, and the original is
unchanged unless the user said yes.
