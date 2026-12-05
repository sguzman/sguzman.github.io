#!/usr/bin/env bash
set -euo pipefail
root="${1:-public}"
out="${2:-preview-qa}"
mkdir -p "$out"
browser="$(command -v google-chrome || command -v chromium || command -v chromium-browser)"
"$browser" --version
python3 -m http.server 8765 --bind 127.0.0.1 --directory "$root" >"$out/server.log" 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for attempt in {1..20}; do
  if curl --fail --silent http://127.0.0.1:8765/portfolio-preview/ >/dev/null; then break; fi
  sleep 1
done
base=http://127.0.0.1:8765
python3 scripts/validate-portfolio-preview.py "$root"
node scripts/portfolio-preview-browser.mjs "$browser" "$out" "$base"
