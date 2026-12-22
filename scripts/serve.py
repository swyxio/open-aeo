#!/usr/bin/env python3
"""Serve site/ locally, with the tracker's report API on top.

  python3 catalog.py build && python3 scripts/serve.py [port]

  /api/report?view=categories&cat=<id>&protocol=2   one category, in aeo.latent.space's format

The API is a lookup of a built file (site/data/report/<id>.json), so any static host can offer it
with one rewrite rule. The tracker's other views (home, models, entities, ...) are not served.
"""
import functools
import http.server
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

SITE = Path(__file__).resolve().parent.parent / "site"


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/api/report":
            return super().do_GET()
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        cat = q.get("cat", "")
        file = SITE / "data" / "report" / f"{cat}.json"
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
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = functools.partial(Handler, directory=str(SITE))
    print(f"http://localhost:{port}")
    http.server.ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()
