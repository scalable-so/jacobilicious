# Stage 4: Strategy

Decide what each unit must say and show before anything is generated. Write the plan in `run.md`; gate 2 approves it.

Evidence comes from `product_analysis_get` (review insights) and the claim list. Name the evidence behind each choice. A choice without evidence is a question for gate 2.

## Copy

Read each slot's copy with `slots_get`. Draft 1 revision per slot in `run.md`; after gate 2, save it with `slot_copy_set`:

- 1 message per image. Cut callouts that do not serve it.
- Short and premium. Not crowded.
- Only claims from the claim list.

One revision, then stop. Later text problems are fixed in the review loop.

## Product guidance

Draft the rules every image of the product must follow: how the product, its pack and any prepared result look, and what never to show. Only facts from the photos and the claim list. Gate 2 shows it next to any current product guidance it replaces. Once gate 2 approves the exact text, save it with `product_settings_set` (`product_guidance`) before stage 5.

## Custom slots

Draft a custom slot only when a top review theme or a top objection has no slot that covers it. At most the number in standards.md. Otherwise add none. Create it with `slot_save` before gate 2 and record its product and returned slot ID in `run.md`; then save its picks and run [Photo gaps](3-photos.md#photo-gaps) for that draft only, so gate 2 shows its gaps. Use `remove: true` only on a rejected draft this run created, by its recorded ID, after checking it has no generated images in any view.

## Main angles

Lock the main angles standards.md names:

1. `tos_compliant`: the image for the live listing.
2. The CTR angles for Amazon experiments. Each combines 2 or 3 combinable strategies from `slots_get` (`main_strategies`). Build each for the search results page: what makes a shopper stop and click on this product next to its competitors. The CTR angles must differ in idea, not in styling.

Write each angle as 1 line: the strategies, what the image shows, the evidence.

## Meta ad concepts

Write the number of concepts standards.md names; they differ in idea. Each has a hook (the headline), 1 visual idea, and its evidence. Each concept must be:

- **Unique:** a visual this category's ads do not use.
- **Bold:** 1 idea, understood in 1 second without reading the small print.
- **Creative:** a metaphor, a contrast or an unexpected scene. A product on a background is not a concept.
- **On brand:** the kit's colours and type, polished.

Ads use the format and safe zone in standards.md.

Done when `run.md` holds the copy changes, product guidance, custom slots, main angles and ad concepts per product, and gate 2 is answered.
