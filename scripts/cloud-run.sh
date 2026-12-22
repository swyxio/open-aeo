#!/usr/bin/env bash
# Collect the catalog's answers until none are missing. Run inside tmux so it survives a disconnect:
#
#   tmux new -s aeo scripts/cloud-run.sh            all seven models
#   scripts/cloud-run.sh --category ai-sandbox      any catalog.py filters: do a small one first
#
# Finished answers are never asked again, so stopping and restarting is safe.
# AEO_WORKERS sets how many answers run at once (default 6: each one is a whole agent CLI).
set -uo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH" AEO_WORKERS="${AEO_WORKERS:-6}"
WAIT=${WAIT:-1800}       # seconds between tries; subscription limits reset within hours
TRIES=${TRIES:-200}      # about four days at the default wait
mkdir -p logs

for try in $(seq "$TRIES"); do
  echo "== $(date -u +%FT%TZ) try $try" | tee -a logs/run.log
  python3 catalog.py run "$@" 2>&1 | tee -a logs/run.log
  if [ "${PIPESTATUS[0]}" = 0 ]; then echo "All answers collected." | tee -a logs/run.log; exit 0; fi
  echo "Some answers are missing (usage limit, logged out or an error). Trying again in $((WAIT / 60)) minutes."
  sleep "$WAIT"
done
echo "Gave up after $TRIES tries; see logs/run.log" >&2
exit 1
