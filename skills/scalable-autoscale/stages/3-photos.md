# Stage 3: Photos

Reach full coverage: every unit in standards.md can be generated from real photos of the product.

Read the guide's listing-set topic. It owns how to pick photos for a slot.

## Needs

Read `slots_get` for the listing view and for the ads view (`as: "ads"`). Write a coverage table in `run.md`: 1 row per photo need (the whole product, each state, each use, each part a slot enlarges), with the units that need it.

## Fill

For each need without a photo, look through `sources.json` in this order: Amazon gallery, A+, the store, video frames, review images. Take a review image only for the product in use, and only when it shows no identifiable person.

A source image may be cropped to the view that is needed. This applies to source material only. An image Scalable generated is never cropped, combined or changed outside Scalable.

Before any upload, apply the working repo's sharing rules (setup.md) and leave out any item that shows an identifiable person, whatever its source. Add each new photo as setup.md says, and wait for the photo check.

A photo check that is wrong: when the photos visibly meet a requirement the check marks missing, save the pick with `evidence_adjustments`, verdict `clear` and the reason.

## Asset board

Build 1 static HTML page per product: every shareable collected item with its source, its link, and the need it covers, under the same upload rule as above. Save it as setup.md says, link it in `run.md`, and share it with the operator only. The board is a working page, not publication: publication stays with the operator at gate 3.

## Pick

Save a photo pick per slot as the guide describes, for the listing view and again for the ads view: ads keep their own selection.

## Photo gaps

After the picks, read `slots_get` with `include: "photo_gap"` per view (listing and ads). Copy every slot in `photo_gap_slots` into the coverage table with its `photo_gap` and selected photos. Then quote each of those slots once: the photo check refuses with `photo_missing` before any spend. Add its `detail.ask`, `detail.covered_by` and `detail.set_aside_photo_ids` to the row.

Close each gap with the first of these that works:

1. Re-pick a photo listed in `covered_by`.
2. Add a source photo or crop, as in Fill.
3. "Use anyway" on a photo in `set_aside_photo_ids` (`product_photos` accept). It applies to the whole product; get its zero-credit quote before gate 2.
4. `accept_photo_gap` for that slot and view.

Steps 3 and 4 need the operator's yes, which gate 2 asks for by name. That yes holds for the run while the product, view, slot, selected photos and missing detail stay the same; a quote or key that expires meanwhile is requested again. After gate 2, apply each approved Use anyway once with a valid quote, wait for the photo re-check, and re-pick any slot the photo now covers. For a gap that remains, pass `accept_photo_gap` and a fresh `photo_gap_key` in that slot's quoted stage 5 generate call.

A slot never moves to a custom slot or another PT slot to get around a gap. A slot still refused, or whose gap or inputs differ from what gate 2 approved, is `blocked`: record the error in `run.md`, finish the other units, and report it at gate 3 with the photo that would unblock it.

Done when every row of the coverage table has a photo or an open gap for gate 2.
