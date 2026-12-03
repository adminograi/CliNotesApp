#!/usr/bin/env bash
# install.sh — put note, notes-sync, task and calendar in ~/.local/bin.
# Safe to run again; it just refreshes the installed copies.
set -euo pipefail
cd "$(dirname "$0")"

BIN="$HOME/.local/bin"
SHARE="$HOME/.local/share/google-cli"
VENV="$SHARE/venv"

mkdir -p "$BIN" "$SHARE" "$HOME/.config/google-cli"

install -m 755 bin/note bin/notes-sync "$BIN/"
install -m 644 lib/google_login.py "$SHARE/"

if [ ! -x "$VENV/bin/python" ]; then
  echo "Setting up Google's libraries (one time)..."
  # Some systems lack python3-venv's pip; fall back to the system pip.
  python3 -m venv "$VENV" >/dev/null 2>&1 || { rm -rf "$VENV"; python3 -m venv --without-pip "$VENV"; }
fi
if "$VENV/bin/python" -m pip --version >/dev/null 2>&1; then
  "$VENV/bin/python" -m pip install -q --upgrade -r requirements.txt
else
  python3 -m pip --python "$VENV/bin/python" install -q --upgrade -r requirements.txt
fi

for cmd in task calendar; do
  sed "1s|.*|#!$VENV/bin/python|" "bin/$cmd" > "$BIN/$cmd"
  chmod 755 "$BIN/$cmd"
done

echo "Installed: note, notes-sync, task, calendar -> $BIN"
[ -f "$HOME/.config/google-cli/credentials.json" ] ||
  echo "Next: put your Google app key at ~/.config/google-cli/credentials.json, then run: task setup"
