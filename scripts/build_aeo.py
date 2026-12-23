#!/usr/bin/env python3
"""Put the whole website in one folder: what ai.rhyslindmark.com/aeo serves.

  python3 catalog.py build && python3 scripts/build_aeo.py [folder]     folder is dist/ by default
  npx wrangler@<version> deploy                                         publishes dist/ (see wrangler.jsonc)

It holds the tracker in the Open AEO look, one HTML file per question with its own title, description and
sitemap entry, redirects from the first site's addresses, and that first study itself under first/.
Pages use <base href="/">; the website that mounts this at /aeo rewrites it to /aeo/.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER, DATA = ROOT / "tracker", ROOT / "site" / "data"
PUBLIC = "https://ai.rhyslindmark.com/aeo/"
PAGES = {
    "charts": ("Charts", "Where AI models agree on what to buy, where they split, and which ones recommend their own maker."),
    "models": ("Models", "What each AI model recommends first, question by question, and where two models disagree."),
    "entities": ("Products", "Every product AI models recommended, and the questions it leads."),
    "compare": ("Compare products", "Two products side by side: how often each AI model picks one over the other."),
    "methodology": ("Method", "How we ask AI models what to buy and turn their answers into scores."),
}
# The first site's pages that have a new address. Its other pages are kept under first/.
MOVED = {"products": "entities", "method": "methodology", "why": "first/why", "latent-space": "first/latent-space"}


def load(path: Path):
    return json.loads(path.read_text())


def page(template: str, path: str, title: str, desc: str) -> str:
    e = html.escape
    tags = f"""<title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{PUBLIC}{path}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Open AEO">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{PUBLIC}{path}">"""
    out = re.sub(r'<title>.*?</title>\s*<meta name="description"[^>]*>', lambda _: tags, template, count=1, flags=re.S)
    # Text for readers and crawlers that don't run the script.
    return re.sub(r'(<main[^>]*>).*?</main>', lambda m: f"{m[1]}<h1>{e(title)}</h1><p>{e(desc)}</p></main>", out, count=1, flags=re.S)


def redirects(ids: set[str]) -> dict[str, str]:
    """Old address -> new one, for every page of the first site that isn't a page here."""
    new = {p["ours"]: p["official"] for p in load(ROOT / "catalog" / "pairs.json")["pairs"]}
    new |= {c["from"]: c["id"] for c in load(ROOT / "catalog" / "rhys.json")["categories"] if c.get("from")}
    old = [c["slug"] for c in load(DATA / "results.json")["categories"]]
    # An address that is a question here stays that question, even if the first site paired it with another.
    out = {slug: new.get(slug, f"first/{slug}") for slug in old if slug not in ids} | MOVED
    assert all(to in ids or to in PAGES or to.startswith("first/") for to in out.values()), out
    return out


def main(dest: Path) -> int:
    index = load(DATA / "catalog" / "index.json")
    cats, now = index["categories"], index["waves"][-1]
    ids = {c["id"] for c in cats}
    assert not ids & {*PAGES, *MOVED, "first", "data", "c", "index", "categories"}, "a question has the same address as a page"
    if dest.exists():
        if not (dest / ".built-by-build_aeo").exists():
            sys.exit(f"{dest} was not made by this script; choose another folder")
        shutil.rmtree(dest)
    (dest / "data").mkdir(parents=True)
    (dest / ".built-by-build_aeo").touch()
    for f in [*TRACKER.glob("*.*"), TRACKER / "open-aeo" / "look.css"]:
        shutil.copy(f, dest)
    shutil.copytree(DATA / "catalog", dest / "data" / "catalog")
    # Full answers, for the rounds whose answers are public.
    published = {w["id"] for w in index["waves"] if w.get("answers_published")}
    (dest / "data" / "runtime" / "files").mkdir(parents=True)
    for c in cats:
        for wid, w in load(DATA / "catalog" / f"{c['id']}.json")["waves"].items():
            if wid in published:
                shutil.copy(ROOT / "site" / w["detail"], dest / w["detail"])

    template = (TRACKER / "open-aeo" / "index.html").read_text()
    answers = sum(c["waves"].get(now["id"], {}).get("validated", 0) for c in cats)
    models = len(now.get("progress", {})) or "several"
    pages = {"": ("What does AI recommend?", f"Which products do AI models recommend? {len(cats)} buying questions, {answers:,} answers "
                  f"from {models} AI models. Every question, answer and score is open."),
             **{k: (f"{t} · What does AI recommend?", d) for k, (t, d) in PAGES.items()}}
    for c in cats:
        w = c["waves"][max(c["waves"])]
        picks = ", ".join(f"{name} {score:.0f}%" for name, score, *_ in w["top"][:3])
        pages[c["id"]] = (f"{c['name']}: what does AI recommend?", f"AI models' picks: {picks}. From {w['validated']} answers to one buyer's question.")
    for path, (title, desc) in pages.items():
        (dest / f"{path or 'index'}.html").write_text(page(template, path, title, desc))
    shutil.copy(dest / "index.html", dest / "categories.html")  # Latent Space's address for the rankings, and with ?cat= for a question

    # The first study, unchanged apart from its address and a line that points here.
    first = dest / "first"
    first.mkdir()
    for name in ("app.js", "style.css"):
        shutil.copy(ROOT / "site" / name, first)
    old = (ROOT / "site" / "index.html").read_text()
    note = '<p style="max-width:1200px;margin:.75rem auto 0;padding:0 1.25rem">This is our first study, from mid-December 2026. <a href="../">See the current results</a>.</p>'
    assert '<main id="app">' in old
    (first / "index.html").write_text(old.replace('<main id="app">', f'{note}\n  <main id="app">', 1))
    (first / "data").mkdir()
    for name in ("results.json", "why.json"):
        shutil.copy(DATA / name, first / "data")
    shutil.copytree(DATA / "c", first / "data" / "c")
    subprocess.run([sys.executable, ROOT / "scripts" / "build_pages.py", first, "--base", "/first/", "--origin", PUBLIC.rstrip("/")], check=True)

    moved = redirects(ids)
    lines = [f"/{a} /{b} 301" for a, b in sorted(moved.items())]
    lines += [f"/c/{a} /{b} 301" for a, b in sorted(moved.items())] + ["/c/:slug /:slug 301"]  # the first share links
    (dest / "_redirects").write_text("\n".join(lines) + "\n")
    urls = "\n".join(f"  <url><loc>{PUBLIC}{p}</loc><lastmod>{now['built_at'][:10]}</lastmod></url>" for p in pages)
    (dest / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      f"{urls}\n</urlset>\n")
    files = [f for f in dest.rglob("*") if f.is_file()]
    big = max(files, key=lambda f: f.stat().st_size)
    # Cloudflare's limits for one site's files.
    assert len(files) < 20_000 and big.stat().st_size < 25 * 2**20, f"too big for Cloudflare: {len(files)} files, {big}"
    print(f"{dest}: {len(pages)} pages, {len(moved)} old addresses, {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.0f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "dist").resolve()))
