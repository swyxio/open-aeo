#!/usr/bin/env bash
# Put the tracker's page and data in one folder that a static host can serve.
# Usage: python3 catalog.py build && scripts/build_tracker.sh open-aeo|latent-space <empty-or-new-folder> [base]
# base is the address it is served from: / by default, or for example /aeo/.
#
# The host needs two rules: serve index.html for a path with no file, and answer
# /api/report?view=categories&cat=<id> with data/report/<id>.json.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
usage="Usage: scripts/build_tracker.sh open-aeo|latent-space <empty-or-new-folder> [base]"
look="${1:?$usage}" dest="${2:?$usage}" base="${3:-/}"
[ -f "$here/tracker/$look/index.html" ] || { echo "$usage" >&2; exit 1; }
[[ "$base" =~ ^/([A-Za-z0-9_-]+/)*$ ]] || { echo "base must start and end with /, like /aeo/" >&2; exit 1; }
[ -f "$here/site/data/catalog/index.json" ] || { echo "No data yet: run python3 catalog.py build first." >&2; exit 1; }
[ -z "$(ls -A "$dest" 2>/dev/null)" ] || { echo "$dest is not empty." >&2; exit 1; }
mkdir -p "$dest/data"
cp "$here"/tracker/*.* "$here/tracker/$look"/* "$dest/"
sed "s|<base href=\"/\">|<base href=\"$base\">|" "$here/tracker/$look/index.html" > "$dest/index.html"
cp -R "$here/site/data/catalog" "$here/site/data/report" "$here/site/data/runtime" "$dest/data/"
echo "Built $dest ($(du -sh "$dest" | cut -f1 | tr -d ' '))"
