#!/usr/bin/env python3
"""Collect a product's source material: its Amazon listing and the brand's own store page.

Writes <out>/<ASIN>/sources.json plus the downloaded files. Standard library only;
video frames need ffmpeg on PATH.
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
ASIN_RE = re.compile(r"\b(B0[A-Z0-9]{8}|[0-9]{9}[0-9X])\b")
APLUS_RE = re.compile(r"https://m\.media-amazon\.com/images/S/aplus-media(?:-library-service-media)?/[^\"'\s)\\]+")


def asin_of(value):
    """Return the ASIN in an ASIN or an Amazon URL, else None."""
    match = re.search(r"/(?:dp|gp/product)/([A-Z0-9]{10})", value) or ASIN_RE.fullmatch(value.strip())
    return match.group(1) if match else None


def text_of(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def json_array_after(text, marker):
    """Parse the JSON array that starts right after marker, or return []."""
    start = text.find(marker)
    if start < 0:
        return []
    start += len(marker) - 1
    depth, in_string, escaped = 0, False, False
    for pos in range(start, len(text)):
        char = text[pos]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(text[start:pos + 1])
                except ValueError:
                    return []
    return []


def parse_listing(page):
    """Extract title, bullets, description, gallery, A+ images and the listing's own videos."""
    blocked = bool(re.search(r"captcha|api-services-support@amazon", page, re.I)) and "productTitle" not in page
    title = re.search(r'id="productTitle"[^>]*>(.*?)</span>', page, re.S)
    bullets_block = re.search(r'id="feature-bullets".*?</ul>', page, re.S)
    bullets = [text_of(b) for b in re.findall(
        r'<span class="a-list-item[^"]*">(.*?)</span>', bullets_block.group(0), re.S)] if bullets_block else []
    description = re.search(r'id="productDescription"[^>]*>(.*?)</div>', page, re.S)

    gallery = []
    block = re.search(r"'colorImages':\s*\{\s*'initial':\s*A\.\$\.parseJSON\('(.*?)'\)\s*\}", page, re.S)
    if block:
        try:
            images = json.loads(block.group(1).replace("\\'", "'"))
        except ValueError:
            images = []
        gallery = [img.get("hiRes") or img.get("large") for img in images if img.get("hiRes") or img.get("large")]
    if not gallery:
        gallery = [img.get("hiRes") or img.get("large") for img in json_array_after(page, '"initial":[')
                   if isinstance(img, dict) and (img.get("hiRes") or img.get("large"))]

    aplus = {}
    for url in APLUS_RE.findall(page):
        url = html.unescape(url)
        aplus.setdefault(url.rsplit("/", 1)[-1].split(".")[0], url)

    videos = [{"title": v.get("title"), "url": v["url"], "seconds": v.get("durationSeconds")}
              for v in json_array_after(page, '"videos":[') if isinstance(v, dict) and v.get("url")]

    return {"blocked": blocked, "title": text_of(title.group(1)) if title else "",
            "bullets": [b for b in bullets if b], "description": text_of(description.group(1)) if description else "",
            "gallery": gallery, "aplus": list(aplus.values()), "videos": videos}


def parse_shopify(data):
    """Extract what a Shopify `<product URL>.json` response holds."""
    product = data.get("product") or {}
    return {"platform": "shopify", "title": product.get("title", ""), "description": text_of(product.get("body_html") or ""),
            "variants": [v.get("title") for v in product.get("variants", []) if v.get("title")],
            "images": [img["src"] for img in product.get("images", []) if img.get("src")]}


def parse_store_page(page):
    """Extract a product from any store page: JSON-LD Product data, then og:image."""
    images, title, description = [], "", ""
    for raw in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
        try:
            data = json.loads(raw)
        except ValueError:
            continue
        nodes = data if isinstance(data, list) else data.get("@graph", [data]) if isinstance(data, dict) else []
        for node in nodes:
            if isinstance(node, dict) and "Product" in str(node.get("@type")):
                title = title or node.get("name", "")
                description = description or text_of(str(node.get("description", "")))
                found = node.get("image")
                found = [found] if isinstance(found, (str, dict)) else found if isinstance(found, list) else []
                images += [i.get("url") if isinstance(i, dict) else i for i in found if isinstance(i, (str, dict))]
    images += re.findall(r'<meta[^>]*property="og:image"[^>]*content="([^"]+)"', page)
    seen = []
    for url in images:
        if url and url not in seen:
            seen.append(html.unescape(url))
    return {"platform": "other", "title": title, "description": description, "variants": [], "images": seen}


def fetch(url, binary=False):
    request = urllib.request.Request(url, headers={
        "User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Accept": "*/*" if binary else "text/html,application/json"})
    with urllib.request.urlopen(request, timeout=40) as response:
        body = response.read()
    return body if binary else body.decode("utf-8", errors="ignore")


def collect_store(store_url):
    clean = store_url.split("?")[0].split("#")[0].rstrip("/")
    try:
        return parse_shopify(json.loads(fetch(clean + ".json")))
    except (urllib.error.URLError, ValueError, TimeoutError):
        pass
    return parse_store_page(fetch(clean))


def download(url, folder, index):
    folder.mkdir(parents=True, exist_ok=True)
    suffix = Path(urllib.parse.urlparse(url).path).suffix.lower()
    target = folder / f"{index:02d}{suffix if suffix in ('.jpg', '.jpeg', '.png', '.webp', '.gif') else '.jpg'}"
    if url.startswith("//"):
        url = "https:" + url
    target.write_bytes(fetch(url, binary=True))
    return target


def video_frames(url, folder):
    """Save 1 frame per second with ffmpeg; return the files or a reason."""
    if not shutil.which("ffmpeg"):
        return [], "ffmpeg not found"
    folder.mkdir(parents=True, exist_ok=True)
    try:
        result = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", url, "-vf", "fps=1", "-q:v", "2",
                                 str(folder / "%03d.jpg")], capture_output=True, text=True, timeout=600)
        reason = (result.stderr.strip().splitlines() or ["no frames"])[-1]
    except subprocess.TimeoutExpired:
        reason = "ffmpeg timed out after 600 s"
    except OSError as error:
        reason = f"ffmpeg failed: {error}"
    files = sorted(folder.glob("*.jpg"))
    return files, None if files else reason


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("product", help="ASIN or Amazon product URL")
    parser.add_argument("--out", required=True, help="folder that receives <ASIN>/")
    parser.add_argument("--store-url", help="the product's page on the brand's own store")
    parser.add_argument("--store-html", help="a saved copy of that store page, for stores that block scripts")
    parser.add_argument("--marketplace", default="www.amazon.com")
    parser.add_argument("--html", help="read the listing from this saved HTML file instead of fetching it")
    parser.add_argument("--no-download", action="store_true", help="write sources.json only")
    parser.add_argument("--no-frames", action="store_true", help="skip video frames")
    args = parser.parse_args(argv)

    asin = asin_of(args.product)
    if not asin:
        parser.error("no ASIN found in: " + args.product)
    root = Path(args.out) / asin
    root.mkdir(parents=True, exist_ok=True)
    listing_url = f"https://{args.marketplace}/dp/{asin}"
    items, missing = [], []
    try:
        page = Path(args.html).read_text(encoding="utf-8", errors="ignore") if args.html else fetch(listing_url)
    except (urllib.error.URLError, OSError, TimeoutError) as error:
        page = ""
        missing.append(f"amazon listing: {error}")
    listing = parse_listing(page)

    def add(kind, source, urls):
        for index, url in enumerate(urls, 1):
            item = {"type": kind, "source": source, "url": url}
            if not args.no_download:
                try:
                    item["file"] = str(download(url, root / kind, index).relative_to(root))
                except (urllib.error.URLError, OSError, TimeoutError) as error:
                    item["error"] = str(error)
            items.append(item)

    if listing["blocked"]:
        missing.append("amazon listing: blocked by a captcha")
    add("gallery", "amazon", listing["gallery"])
    add("aplus", "amazon", listing["aplus"])
    for index, video in enumerate(listing["videos"], 1):
        item = {"type": "video", "source": "amazon", **video}
        if not args.no_download and not args.no_frames:
            frames, reason = video_frames(video["url"], root / "video-frames" / f"{index:02d}")
            item["frames"] = [str(f.relative_to(root)) for f in frames]
            if reason:
                item["frames_error"] = reason
        items.append(item)

    store = None
    if args.store_url or args.store_html:
        try:
            store = (parse_store_page(Path(args.store_html).read_text(encoding="utf-8", errors="ignore"))
                     if args.store_html else collect_store(args.store_url))
            store["url"] = args.store_url
            images = store.pop("images")
            add("store", "store", images)
            if not images:
                missing.append("store: no images on the page")
        except (urllib.error.URLError, ValueError, TimeoutError) as error:
            missing.append(f"store: {error}")
    else:
        missing.append("store: not found")

    for kind in ("gallery", "aplus", "video"):
        if not any(item["type"] == kind for item in items):
            missing.append(f"amazon {kind}: none on the listing")

    result = {"asin": asin, "listing_url": listing_url, "title": listing["title"], "bullets": listing["bullets"],
              "description": listing["description"], "store": store, "missing": missing, "items": items}
    (root / "sources.json").write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    counts = {kind: sum(item["type"] == kind for item in items) for kind in ("gallery", "aplus", "video", "store")}
    print(json.dumps({"asin": asin, "sources": str(root / "sources.json"), **counts, "missing": missing}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
