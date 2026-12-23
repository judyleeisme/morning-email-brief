#!/usr/bin/env bash
# Runs the events scout if one is due. Safe to call as often as you like:
# it exits in a fraction of a second when the last scout is still fresh.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
LOCK="${TMPDIR:-/tmp}/morning-email-brief-scout.lock"
LOG="$HERE/../.scout.log"

# One scout at a time. A lock older than 3 hours is left over from a crash or shutdown.
if [[ -n "$(find "$LOCK" -maxdepth 0 -mmin +180 2>/dev/null)" ]]; then rmdir "$LOCK" 2>/dev/null || true; fi
if ! mkdir "$LOCK" 2>/dev/null; then
  exit 0
fi
trap 'rmdir "$LOCK"' EXIT

python3 "$HERE/scout_due.py" >/dev/null || exit 0

# Give Wi-Fi a moment after waking, then make sure we're online.
for _ in 1 2 3 4 5 6; do
  if curl -s --max-time 5 -o /dev/null https://www.google.com; then break; fi
  sleep 10
done

CLAUDE_BIN="${CLAUDE_BIN:-$(command -v claude || echo "$HOME/.local/bin/claude")}"
echo "[$(date '+%Y-%m-%d %H:%M')] scouting" >> "$LOG"
python3 "$HERE/scout_due.py" --mark-tried >/dev/null  # so a failing scout waits before using Claude again
# A smaller model is plenty for reading pages and listing events, and costs far less.
"$CLAUDE_BIN" --chrome --model "${SCOUT_MODEL:-sonnet}" -p "Run the events scout from my morning-email-brief skill." >> "$LOG" 2>&1 || \
  echo "[$(date '+%Y-%m-%d %H:%M')] scout failed; will retry in about 6 hours" >> "$LOG"
