#!/usr/bin/env python3
"""Serve the tracker locally, with its report API on top.

  python3 catalog.py build && python3 scripts/serve.py [port]                 tracker/ in the Open AEO look
  python3 catalog.py build && python3 scripts/serve.py [port] --latent-space  the same in the Latent Space look
  python3 catalog.py build && python3 scripts/serve.py [port] --site          site/, Rhys' earlier study
  --data <folder>                                                             read another build's data/

The tracker's pages have the same addresses as aeo.latent.space's: /categories?cat=<id>, /models,
/entities, /compare and /methodology. A path with no file gets index.html, which any static host
can do too (scripts/build_tracker.sh puts the files together).

  /api/report?view=categories&cat=<id>&protocol=2   one category, in aeo.latent.space's format

The API is a lookup of a built file (site/data/report/<id>.json), so any static host can offer it
with one rewrite rule. The tracker's other views (home, models, entities, ...) are not served.
"""
import argparse
import functools
import http.server
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE, TRACKER = ROOT / "site", ROOT / "tracker"


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if OPTIONS.site:
            return super().translate_path(path)
        name, look = urlsplit(path).path.lstrip("/"), TRACKER / OPTIONS.look
        for base in [OPTIONS.data.parent] if name.startswith("data/") else [look, TRACKER]:
            file = (base / name).resolve()
            if file.is_file() and file.is_relative_to(base):
                return str(file)
        # A missing data or asset file is a 404; anything else is a page.
        return str(look / ("missing" if "." in name or name.startswith("data/") else "index.html"))

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/api/report":
            return super().do_GET()
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        cat = q.get("cat", "")
        file = OPTIONS.data / "report" / f"{cat}.json"
        if q.get("view") != "categories" or not re.fullmatch(r"[a-z0-9-]+", cat) or not file.is_file():
            return self.reply(404, json.dumps({"error": "only view=categories with a known cat is served"}).encode())
        return self.reply(200, file.read_bytes())

    def reply(self, status: int, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("port", nargs="?", type=int, default=8000)
    ap.add_argument("--latent-space", dest="look", action="store_const", const="latent-space", default="open-aeo")
    ap.add_argument("--site", action="store_true")
    ap.add_argument("--data", type=lambda p: Path(p).resolve(), default=SITE / "data")
    OPTIONS = ap.parse_args()
    handler = functools.partial(Handler, directory=str(SITE))
    print(f"http://localhost:{OPTIONS.port}")
    http.server.ThreadingHTTPServer(("127.0.0.1", OPTIONS.port), handler).serve_forever()
