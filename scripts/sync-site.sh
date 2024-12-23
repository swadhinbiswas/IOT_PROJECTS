#!/usr/bin/env bash
# Refresh the self-contained site's local copies of project assets.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
rm -rf site/assets site/projects site/videos
cp -r assets site/assets
cp -r projects site/projects
cp -r videos site/videos
echo "Site assets synced from repository root."
