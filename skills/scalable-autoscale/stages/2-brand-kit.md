# Stage 2: Brand kit

Read the guide's brand-kit topic. Its good inputs, bad inputs and "needed for a usable kit" lists decide which images qualify. This stage adds where to look and how to choose among the images that qualify.

## Existing kit

A kit the operator named, or one already attached to the product: use it and skip to Pick.

## Choose the inspiration images

Candidates come from `sources.json`: A+ and brand-story banners, designed gallery images, store hero banners.

Choose 3–5. Rank qualifying images in this order:

1. A designed banner with a headline in the brand's type (A+ or store hero).
2. A designed image with icons or badges.
3. A branded lifestyle image with text on it.

Then check the set:

- **One look.** All images share the same 2–3 colours and the same type. When Amazon and the store differ, take the look most of the newest designed images share, and say which you dropped.
- **Largest files.** Take the full-size file of each.
- **No people, no other brands' logos.**
- **Fewer than 3 qualify:** say so at gate 1 and name what is missing. Do not fill the set with product-on-white images.

Write each pick in `run.md` with 1 reason. Gate 1 shows the picks.

## Build

Use the approved `brand-kit-create` quote, create, `job_wait`. On `warn`: show the feedback and the next-ranked replacements at gate 2, and retry only after the operator approves them there, under the guide's quote rules. When the retry builds a kit, recommend a board again; the operator marks the favourite before the kit is attached. Stage 5 waits for that.

## Pick

The kit returns several boards. Recommend 1 board with a reason: the one closest to the brand's own designed images. The operator marks the favourite in the app at gate 2; the guide keeps that pick with the user. After gate 2, attach the kit with `product_settings_set`. Keep the kit as built: no edits to its colours, frames or type.

Done when every product has a built kit and a recommended board. Stages 3 and 4 run while the kit builds. Stage 5 starts only after the kit is attached.
