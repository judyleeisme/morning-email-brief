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
if [[ -z "$CLAUDE_BIN" && -x "$HOME/.local/bin/claude" ]]; then CLAUDE_BIN="$HOME/.local/bin/claude"; fi
if [[ -z "$CLAUDE_BIN" ]]; then
  echo "Couldn't find the 'claude' command. The Claude desktop app alone doesn't include it."
  echo "Install Claude Code for the terminal (https://code.claude.com/docs), run 'claude' once to sign in,"
  echo "then run this again. Or skip the scout: the brief still finds events from email and public listings."
  exit 1
fi
if [[ ! -f "$HERE/../brief-config.yaml" ]]; then
  echo "There are no brief settings on this computer yet, so the scout would never run."
  echo "Save your brief-config.yaml in $(dirname "$HERE"), then run this again."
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
