#!/usr/bin/env bash
# Copies the shared files into every skill, so each skill folder works on its own
# when it is copied into an agent's skills directory:
# - shared/*.md goes into the skill's references/ folder
# - shared/print.css goes into the skill's assets/*-print.html pages, between the
#   "shared print styles" markers
# Edit files in shared/, then run: bash scripts/sync-shared.sh
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
css="$root/shared/print.css"
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT

for skill in "$root"/skills/*/; do
  mkdir -p "$skill/references"
  cp "$root"/shared/*.md "$skill/references/"
  for page in "$skill"assets/*-print.html; do
    [ -e "$page" ] || continue
    if ! grep -q 'shared print styles: start' "$page" || ! grep -q 'shared print styles: end' "$page"; then
      echo "${page#"$root"/} has no \"shared print styles\" start and end markers" >&2
      exit 1
    fi
    awk -v css="$css" '
      /shared print styles: start/ { print; while ((getline line < css) > 0) print line; skip = 1; next }
      /shared print styles: end/ { skip = 0 }
      !skip' "$page" > "$tmp"
    cat "$tmp" > "$page"
  done
  echo "synced shared/ -> ${skill#"$root"/}"
done
