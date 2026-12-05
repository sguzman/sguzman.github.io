#!/usr/bin/env bash
set -euo pipefail
# Verified repository owner ID; fetch current GitHub avatar during build, never from visitor browsers.
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
curl --fail --location --retry 3 --max-time 60 'https://avatars.githubusercontent.com/u/6679733?v=4&s=180' -o "$tmp"
mime=$(file --brief --mime-type "$tmp")
case "$mime" in image/png|image/jpeg|image/webp) ;; *) echo "Unexpected avatar type: $mime" >&2; exit 1;; esac
if command -v magick >/dev/null; then image=magick; else image=convert; fi
mkdir -p static/icons
for size in 16 32 48 180; do
  name="favicon-${size}x${size}.png"
  if [[ "$size" == 180 ]]; then name=apple-touch-icon.png; fi
  if [[ "$size" == 48 ]]; then name=favicon-48.png; fi
  "$image" "$tmp" -auto-orient -thumbnail "${size}x${size}^" -gravity center -extent "${size}x${size}" -strip "PNG:static/icons/$name"
done
"$image" static/icons/favicon-16x16.png static/icons/favicon-32x32.png static/icons/favicon-48.png static/icons/favicon.ico
