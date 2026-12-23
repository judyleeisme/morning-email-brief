#!/usr/bin/env bash
# macOS: run the events scout at login and hourly while the Mac is awake.
#   bash install_scout.sh              install
#   bash install_scout.sh --uninstall  remove
set -euo pipefail

LABEL="com.morning-email-brief.events-scout"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
HERE="$(cd "$(dirname "$0")" && pwd)"

if [[ "${1:-}" == "--uninstall" ]]; then
  launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
  rm -f "$PLIST"
  echo "Events scout removed."
  exit 0
fi

if [[ "$(uname)" != "Darwin" ]]; then
  echo "This installer is for macOS. See references/modules/events_scout.md for Windows/Linux."
  exit 1
fi

CLAUDE_BIN="$(command -v claude || true)"
if [[ -z "$CLAUDE_BIN" ]]; then
  echo "Couldn't find the 'claude' command. Install Claude Code first."
  exit 1
fi

xml() { printf '%s' "$1" | sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g'; }
RUN="$(xml "$HERE/run_scout.sh")"
BIN="$(xml "$CLAUDE_BIN")"
BINDIR="$(xml "$(dirname "$CLAUDE_BIN")")"

mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>/bin/bash</string><string>$RUN</string></array>
  <key>EnvironmentVariables</key>
  <dict>
    <key>CLAUDE_BIN</key><string>$BIN</string>
    <key>PATH</key><string>$BINDIR:/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin</string>
  </dict>
  <key>RunAtLoad</key><true/>
  <key>StartInterval</key><integer>3600</integer>
  <key>StandardOutPath</key><string>/dev/null</string>
  <key>StandardErrorPath</key><string>/dev/null</string>
</dict>
</plist>
EOF

launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Events scout installed. It runs at login and hourly while your Mac is awake,"
echo "but only does work when a scout is due. Log: $(dirname "$HERE")/.scout.log"
