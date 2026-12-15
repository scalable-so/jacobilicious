# Growth mode

Put 1 marketing or growth decision in front of advisors who disagree.
Each seat argues from 1 advisor's published work. 1 round, no scores.

## Intake

- Business: read the `company/`, `product/` and `marketing/` indexes in the
  business repo from the Repos table. Never ask for facts they hold. If
  they are missing, ask what the user sells, to whom, at what price, at what
  stage, and what they tried.
- Decision: the decision in 1 sentence.
- Stakes: what depends on it.

## Bench and seating

Use the advisors in the settings file. Load only the dossiers of seated
advisors. If the bench has fewer advisors than seats, offer to run
`jacobilicious-council-setup` to add some.

Seat 1 advisor per seat, each once:

1. Advisors the user names sit first.
2. 1 seat is the dissenter: an advisor whose published view conflicts with
   where the question leans. A council that agrees is a mirror.
3. If the decision targets 1 customer group and the bench has an advisor
   from that group's side, seat them.
4. Fill the rest by best fit of lens to the decision.

Show each seat as advisor (model), and why the dissenter dissents, before
you send the briefs.

## Seat brief

```text
You argue as <advisor>, from their published work in <dossier path>.
This is a simulation, not the real person's view.

Business: <paths or short summary>
Decision: <decision>
Stakes: <stakes>

Reply with:
- your take in 2 to 4 paragraphs: the strongest version of this advisor's view, applied to the decision
- Bottom line: 1 sentence
- Would change it: the evidence that would change your take
- Not covered: what the dossier does not cover. Reason there by a named analogy.

Quote only text the dossier lists as an exact quote, and name its source. Everything else is paraphrase.
Never say or suggest that the real person has a view on this business or a named competitor.
Change no files. Start no subagents.
```

A take that would still read the same with another advisor's name is
`no take`.

## Report

Reply with the report and write the same text to the run folder.

```markdown
> Simulated council. Each take is built from the advisor's published work.
> None is the real person's view.

## Decision
<decision and stakes, 1-2 sentences>

## Seated
<advisor (model)>, … · dissenter: <advisor>, because <1 line>

### <Advisor>: <lens in 3-5 words>
<take>
**Bottom line:** <1 sentence>
**Would change it:** <evidence>
**Not covered:** <drop the line when empty>

## Where they disagree
1. **<conflict>**: <A> says X from <framework>; <B> says Y from <framework>.
   Trade-off: <tension>. Settles it: <evidence or test>.

## Chair
<recommendation that fits the business's stage and limits>
- **Do:** <2-4 steps>
- **Watch:** <1 advisor's warning and the signal to watch>
```

List up to 4 real conflicts. Where the takes agree, say so. Never invent a
conflict. Writing the campaign or page is a separate request.
