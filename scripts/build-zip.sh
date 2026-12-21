#!/usr/bin/env bash
# Builds dist/all-year-round.zip: the plugin as one file, for "Upload plugin" in the Claude app.
# The release workflow runs this for every GitHub release. To try it locally: bash scripts/build-zip.sh
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
bash scripts/sync-shared.sh >/dev/null
if ! git diff --quiet -- skills/; then
  echo "skills/ changed after syncing shared/. Commit the synced files first." >&2
  exit 1
fi
mkdir -p dist
rm -f dist/all-year-round.zip
zip -rq -X dist/all-year-round.zip \
  .claude-plugin skills README.md LICENSE LICENSE-CODE ATTRIBUTION.md \
  -x '*.DS_Store' '.claude-plugin/marketplace.json'
echo "built dist/all-year-round.zip"
