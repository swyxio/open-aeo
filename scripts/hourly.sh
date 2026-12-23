#!/usr/bin/env bash
# hourly.sh   Have catalog.EXTRACTOR (Haiku) read the answers collected so far. Cron runs it hourly on the server; it never pushes.
#
# It runs from its own folder: answers are copied to data/catalog here and the reads are kept beside them, so a
# stopped run carries on where it was. Another computer takes both from here with publish_answers.py.
# Reading uses the Claude plan through Claude Code, and stops at AEO_CLAUDE_STOP % of a limit.
set -u
cd "$(dirname "$0")/.." && mkdir -p logs data/catalog
export PATH="$HOME/.local/bin:$PATH" AEO_WORKERS="${AEO_WORKERS:-32}" AEO_CLAUDE_STOP="${AEO_CLAUDE_STOP:-80}"
COLLECTOR=${COLLECTOR:-$HOME/open-aeo/data/catalog}
exec >> logs/hourly.log 2>&1
exec 9> logs/read.lock; flock -n 9 || exit 0   # an earlier run is still reading
echo "== $(date -u '+%F %T') UTC"
rsync -a --include='*/' --include=_wave.json --include='answers/***' --exclude='*' "$COLLECTOR/" data/catalog/
python3 catalog.py extract
echo "finished $(date -u '+%T'), exit $?"
