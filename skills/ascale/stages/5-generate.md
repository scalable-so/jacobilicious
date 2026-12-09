# Stage 5: Generate

Make the versions standards.md asks for, in rounds. A round is 1 new version of every unit.

## A round

1. Quote each call, skipping units marked `blocked`. Quotes are single-use and tied to product and slot. A slot that returns `photo_missing` follows the after-gate-2 steps in [Photo gaps](3-photos.md#photo-gaps).
2. Submit every quoted, unblocked unit at once with `wait: false`. When job ids return, run 1 `job_wait` over them.
3. Write a ledger row per version in `run.md`.
4. Review the round with [6-review.md](6-review.md).
5. Plan the next round from the verdicts.

## The next version

- The unit's best version fails a check: fix its largest gap.
- It passes: push the idea harder. A closer crop, a bolder composition or a simpler scene.
- Change 1 thing per version and record it.
- **Fix version:** after the last round, give each unblocked unit with no passing version its fix version from standards.md while the ceiling allows. Pick 1 change from the guide's fix-images mode its largest gap matches. Make it only through that call's own inputs or a photo re-pick that opens no gap. A fix that needs a saved change gate 2 did not approve (copy, removed photos, brand kit, guidance) is not made; report it at gate 3.
- The generator ignores negative words ("no eyes", "not a pearl"). Change the composition instead: a shot from behind, a side-by-side, another object.

## By asset

- **Main:** `tos_compliant` as its own strategy. CTR angles with `main_strategies` and the angle line from the plan as `instructions`.
- **Gallery:** the slot's strategy and revised copy. Add `instructions` only from version 2 on, to fix a named gap.
- **A+:** read the guide's aplus topic. Make the versions in standards.md without instructions, so they are Scalable's own design. Its fix version has instructions that name only the fix.
- **Meta ads:** `as: "ads"` with the format in standards.md, the concept as `instructions`. Describe the safe zone in relative words, such as "the top seventh and the bottom two fifths stay empty, the product sits in between"; the generator ignores percentages.

Done when every unit has the number of versions in standards.md, plus its fix version when one was made, each with a verdict, or is `blocked`.
