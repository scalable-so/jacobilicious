# UI mode

Take 1 page or screen to the target with a clickable HTML prototype.
Building the real page is a separate request.

| Phase | Ends with | Who changes the prototype | Sizes |
|---|---|---|---|
| Explore | the user's "freeze" | seats, 1 change each per round | explore size |
| Finish | the user's ok | the chair only | every size |

## Intake

1. Page and states: which page (link, screenshot or files) and which states
   count. Default: every state you find, such as empty, loading, error,
   logged out, and each dialog the page opens.
2. User and job: who is on the page and what they must understand or do.
3. Fixed, change, open: what no seat may touch, what is known to be wrong,
   and open questions for the seats.
4. Sizes: from the settings file.

Derive the topics from answer 2, each with what a 10 means. Focus is always
a topic: every fact once, nothing the state does not need. Removing
something counts as an improvement.

## Prototype

- 1 HTML file in the run folder, plain HTML and CSS, works offline. Use the
  page's real colors, fonts, text and data.
- Switch by URL and arrow keys: state, variant and size. `?chrome=0` hides
  the controls for clean screenshots.
- When answer 3 leaves the structure open, start with up to 3 variants.
  Seats name their pick in round 1. Keep the majority and drop the rest.
- Fix the known-wrong items from answer 3 before round 1.
- If a browser tool is available, check that the file opens without errors
  and take 1 screenshot per state at the round's size. Seats get the paths.
  Without a browser tool, seats read the HTML.
- Tell the user the file path, so they can open it in their browser.

## Explore

Give every seat its own copy and the brief below. Then merge by hand:

- Apply each seat's change. Settle conflicts by the fixed list and Focus.
- Decline scope creep in 1 line each. Note every decision with its reason in
  the ledger.
- A change that adds something the page does not have yet (a feature, new
  data) is marked "needs your call". Show it to the user with before and
  after screenshots.
- A change the user asks for during the run: apply it before the next round.
- A problem that only shows at another size goes to `later.md`. It caps no
  score.

Check the file still opens, take new screenshots, start the next round.
At a stop, report and ask whether to freeze. A later change to structure,
flow or text reopens Explore.

## Finish

The chair works alone on the frozen version.

1. Fit every finish size. On phone and tablet: tap targets at least 44 px,
   nothing reachable only by hover.
2. Clear `later.md`: fix each item or note why it stays.
3. Keep the explore size exactly as frozen. If a size cannot hold the
   design, tell the user. Never redesign on your own.
4. Run scoring-only rounds at every size. A topic that fails at any size
   scores at most 6. Fix what fails and rerun until a stop rule in
   `SKILL.md` is met. In these rounds, seats get the brief below with the
   change line replaced by "each state and size that fails, and what fails",
   and they change no files.

## Seat brief

```text
You judge 1 page design. Other judges work separately. You will not see them.

User and job: <answer 2>
Fixed, do not change: <fixed list>
States to judge: <states>
Size: <size>
Topics, each with what a 10 means:
<topics>

Prototype: <path to your copy>
Screenshots: <paths, if any>

Reply with:
- per topic: a score from 1 to 10 and 1 piece of evidence. A topic that fails in any state scores at most 6.
- your lowest topic
- 1 change that raises it, made in your copy, with a 1-line reason
- problems that only show at another size, each on a line starting with LATER

Change only your copy. If you cannot write files, put the changed HTML in your reply.
Start no subagents.
```

## End

Report the ledger, the prototype path, the screenshots, open "needs your
call" items, and every visible change from the original page.
Offer to build the real page as the next step.
