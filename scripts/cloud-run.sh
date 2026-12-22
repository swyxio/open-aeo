#!/usr/bin/env bash
# Keep the tracker up to date. Cron calls this every hour; most hours it finds nothing to do.
#
#   0 * * * * $HOME/open-aeo/scripts/cloud-run.sh
#
# It starts a new wave every EVERY days, or continues one that a usage limit cut short, then
# extracts, scores and builds (python3 catalog.py tick). When a wave is complete it commits the
# answers, and pushes them if PUSH=1. Output goes to logs/run.log.
set -uo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"
export AEO_WORKERS="${AEO_WORKERS:-6}"   # answers at once; each one is a whole agent CLI
KEYS="${KEYS:-$HOME/.config/keys.env}"   # holds OPENROUTER_API_KEY, used to read the answers
EVERY="${EVERY:-14}"
mkdir -p logs
exec >> logs/run.log 2>&1

# Only one at a time: a wave takes much longer than an hour.
exec 9> logs/run.lock
flock -n 9 || exit 0

echo "== $(date -u +%FT%TZ)"
python3 catalog.py tick --every "$EVERY" --env-file "$KEYS"
status=$?
[ "$status" = 0 ] || exit "$status"   # 75: answers still missing, the next hour continues

git add data/catalog
if ! git diff --cached --quiet; then
  git commit -q -m "Add answers from the latest wave" || exit 1
fi
if [ "${PUSH:-0}" = 1 ] && [ -n "$(git log '@{upstream}..' --oneline)" ]; then
  git pull -q --rebase && git push -q && echo "pushed"
fi
