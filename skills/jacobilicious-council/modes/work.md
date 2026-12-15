# Work mode

Improve 1 piece of work until every seat scores every topic at the target.

## Intake

- Goal: the outcome in 1 sentence.
- Topics: 3 to 6 things to score, each with 1 line on what a 10 means.
  Judge the user's outcome, not a solution the chair already picked.
- Scope: which files or parts may change.
- Target: from the settings file, per topic and seat.
- Anchor, optional: 1 comparable item that never changes, such as a rival's
  version or the old one. Seats score it every round. If its score jumps,
  that round's gain is not real.
- Rounds: from the settings file. "Feedback only" means 1 round and no changes.

Show the topics with the round 1 plan. The user may correct them.

## Rounds

1. Before round 1, copy the work into the run folder as `before/` and
   `current/`. Fix what the user already named as wrong in `current/`.
2. Send every seat the brief below.
3. If a stop rule is met, stop here, so the report's scores match
   `current/`. Otherwise apply the changes that lift the lowest scores.
   When seats ask for the same thing, keep 1 wording. Decline the rest in
   1 line each.
4. Update the ledger and start the next round on the new `current/`.

For feedback only, skip the copies and changes: send the brief once and
report the scores and suggested changes.

## Seat brief

```text
You judge 1 piece of work. Other judges work separately. You will not see them.

Goal: <goal>
Topics, each with what a 10 means:
<topics>
<only with an anchor: Also score this unchanged item the same way: <anchor>>

The work:
<full current state or file paths>

Reply with:
- per topic: a score from 1 to 10 and 1 piece of evidence from the work
- your lowest topic and the 1 change that would raise it most, concrete enough to apply

Change no files. Start no subagents.
```

## End

Report the ledger, what changed, and what still blocks. Show the
difference between `before/` and `current/`, and ask whether to replace the
original.
