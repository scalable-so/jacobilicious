---
name: scalable-autoscale
description: "Use when: /scalable-autoscale, autoscale, 'scale it', take Amazon products from ASIN to upload-ready main images, gallery, seamless A+ and Meta ads with the Scalable MCP. Not for: fixing one image or one slot in an existing listing (ask Scalable directly)."
disable-model-invocation: true
argument-hint: "[ASINs or Amazon URLs, max 3] [existing brand kit name]"
allowed-tools: [Read, Write, Bash, Skill]
---

# scalable-autoscale

Take up to 3 Amazon products from ASIN to a finished, reviewed asset set made with the Scalable MCP. The operator answers 3 gates. Everything between them runs without asking.

What a finished set holds, and every count and format, is in [standards.md](standards.md).

## Stages

Run the stages in order, with 1 exception: before gate 1, collect the sources and prepare the product and brand-kit quotes and the inspiration picks (stages 1 and 2). Read a stage's file when you enter it, not before.

| # | Stage | File | Ends when |
|---|---|---|---|
| 1 | Product: collect all source material, add the product | [stages/1-product.md](stages/1-product.md) | sources are saved and the product is analysed |
| 2 | Brand kit: choose inspiration, build, pick | [stages/2-brand-kit.md](stages/2-brand-kit.md) | a kit is built and a board is recommended |
| 3 | Photos: reach full coverage | [stages/3-photos.md](stages/3-photos.md) | every photo need has a photo or is listed as a gap |
| 4 | Strategy: copy, main angles, slots, ad concepts | [stages/4-strategy.md](stages/4-strategy.md) | the plan is written and approved |
| 5 | Generate: versions in rounds | [stages/5-generate.md](stages/5-generate.md) | every unit has its versions or is `blocked` |
| 6 | Review: fidelity and strategy, pick winners | [stages/6-review.md](stages/6-review.md) | every unit has a winner, a below-bar reason or a `blocked` reason |

Stages 5 and 6 alternate: generate a round, review it, generate the next.

The MCP `guide` owns every tool rule: consent, quotes, photo picks, jobs, previews, export. Read topic workflow first, then the topic a stage names. The stage files add only what the guide does not say.

Everything tied to this machine (Scalable connection, run folder, photo uploads, issue report) is in [setup.md](setup.md). Read it before stage 1.

## Gates

Ask only here, each time as one closing block.

1. **Start**, before any spend. Show the workspace; per product, the existing product ID the run writes to, or `new` with its ASIN; the product-create and brand-kit-create quotes; the credit estimate and ceiling from standards.md; and the brand-kit inspiration picks with 1 reason each. One reply approves all of it.
2. **Plan**, after stage 4. Show per product: your recommended brand-kit board (the operator marks the favourite in the app; after a kit retry, once its boards exist), the drafted copy changes and product guidance, the main angles, the ad concepts with their evidence, any drafted custom slot with its ID (rejecting it removes the draft), and each open photo gap once: its view, the slots it blocks with their selected photos and missing detail. Ask by name for each action a gap needs: "Use anyway" on a named set-aside photo, for the whole product, with its quote; generating a slot with that exact gap open. One reply approves all of it; a yes covers only the actions and inputs shown.
3. **Final**, after stage 6. Show the winners, every unit below bar and every `blocked` unit with the photo that would unblock it. The operator decides publication.

Spend and writes stay inside what gate 1 approved:

- **Credits:** a `pre_approved` generate or A+ quote runs with its cost stated, while the run's spend plus jobs in flight stays within the gate 1 ceiling. A batch that would pass the ceiling, a quote that returns `ask_user`, or added scope needs a new yes.
- **Products:** write only to the product IDs gate 1 approved, plus the ID each approved `product-create` returns, in the active workspace.

While a gate waits, do the work that does not depend on its answer.

## Run log

`run.md` in the run folder holds: the sources, the coverage table, the plan, 1 ledger row per generated version (unit, version, image ID, verdict, the change made), the winners, and every MCP event that cost time, credits or quality. Update it after every stage and every round. After a compaction, re-read the guide's workflow topic and resume from `run.md`.

## Deliver

Per product: the winners as the returned `preview.markdown`, each with unit, version and a 1-line reason; for a product with image winners, 1 `export_url` per channel from `product_images_export` (1 call with the main and gallery winners, 1 with the ad winners; skip a channel without winners), naming the images to mark as AI people; the A+ `app_url`; units below bar or `blocked`; credits used against the gate 1 estimate and ceiling. Preview links expire after 24 hours.

Done when every unit in standards.md has a winner, a below-bar reason or a `blocked` reason, and every product with image winners has its export links. Before replying, re-read `run.md`, count the winners against standards.md, and report that count.

## Failure Modes

- **Signed out or MCP missing** — tool calls fail auth. Stop and ask the operator to sign in to Scalable.
- **Uncertain paid job** — a generate call times out. Run `job_get` before any retry, so the job is not billed twice.
- **Spend cap** — `spend_cap_exceeded`. Stop spending, deliver what exists, report the cap and the work that remains.
- **Source blocked** — a listing or store page returns a captcha or nothing. Record the source as missing in `run.md` and continue with the others.
