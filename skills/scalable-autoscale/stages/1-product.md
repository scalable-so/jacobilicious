# Stage 1: Product

Collect everything that exists about the product, then add it to Scalable. Collecting is free, so it runs before gate 1.

## Collect

Run `python3 <skill folder>/scripts/collect.py <ASIN or Amazon URL> --out <run folder>/sources`, where `<skill folder>` is this skill's own folder (usually `~/.claude/skills/scalable-autoscale`), never the working repository. It saves the files under `sources/<ASIN>/` and writes `sources.json`: the listing's title, bullets and description, 1 entry per item with its source, type and URL, and a `missing` list.

It collects from:

- **Amazon listing:** all gallery images at full size, A+ and brand-story images, and the listing's own videos as 1 frame per second. Videos by other creators are left out.
- **The brand's own store:** the product's page on the brand's site: images, description, variants.

Find the store page yourself (search the brand and product title). Take the page only when title and variant match the ASIN's product; otherwise the run records `store: not found`. Brand stores often block scripts, so open the page with your browser tool, save its HTML, and pass both `--store-url` and `--store-html <file>`.

Review images are not on the listing page. After the product is added, read them from `product_reviews_list` (`images` per review) and add them to `sources.json` as type `review`.

Then write the **claim list** in `run.md`: every product claim in the listing bullets, each with its source. A claim found only on the store page is listed as `store only` and stays out of listing images.

## Add

Read the guide's workflow topic. Look the product up with `products_list`. Apply the working repo's product rules first (setup.md). A product those rules do not allow gets no quote and no write; say so at gate 1. For an allowed product, reuse the existing one the repo's brief or the operator names; otherwise quote `product-create` for a new one. Gate 1 shows the existing product ID, or `new` with the ASIN and the quote. After gate 1, create, `job_wait`, and record the returned product ID in `run.md`.

Done when `sources.json` exists for every product and each product's analysis is ready.
