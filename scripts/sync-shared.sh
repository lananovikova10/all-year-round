#!/usr/bin/env bash
# Copies the shared reference files into every skill's references/ folder,
# so each skill folder works on its own when it is copied into an agent's skills directory.
# Edit files in shared/, then run: bash scripts/sync-shared.sh
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
for skill in "$root"/skills/*/; do
  mkdir -p "$skill/references"
  cp "$root"/shared/*.md "$skill/references/"
  echo "synced shared/ -> ${skill#$root/}references/"
done
