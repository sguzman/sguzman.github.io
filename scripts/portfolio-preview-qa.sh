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
# Test the actual generated HTML, not a hand-authored mock.
python3 - "$root" <<'PY'
from pathlib import Path
from html.parser import HTMLParser
import sys
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs=[]
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.hrefs.append(dict(attrs).get('href',''))
root=Path(sys.argv[1])
parser=Links()
parser.feed((root/'portfolio-preview/index.html').read_text())
for slug in ('brazen','rando','flatfekt','backster'):
    route=f'/portfolio-preview/{slug}/'
    assert route in parser.hrefs, route
    detail=Links()
    detail.feed((root/route.lstrip('/')/'index.html').read_text())
    assert '/portfolio-preview/' in detail.hrefs, slug
print('Four forward and four return links verified')
PY
capture() {
  local name="$1" size="$2" route="$3"
  local profile
  profile="$(mktemp -d)"
  "$browser" --headless --no-sandbox --disable-dev-shm-usage --disable-gpu \
    --user-data-dir="$profile" --window-size="$size" --force-device-scale-factor=1 \
    --screenshot="$(realpath "$out")/$name.png" \
    --timeout=15000 "$base$route" >"$out/$name.log" 2>&1
  rm -rf "$profile"
  test -s "$out/$name.png"
}
capture overview-desktop 1440,1000 /portfolio-preview/
capture overview-mobile 390,844 /portfolio-preview/
capture detail-desktop 1440,1000 /portfolio-preview/brazen/
# Render copies with a small diagnostic injected, leaving the published build untouched.
qa_root="$(mktemp -d)"
cp -a "$root/." "$qa_root/"
for file in "$qa_root"/portfolio-preview/index.html "$qa_root"/portfolio-preview/{brazen,rando,flatfekt,backster}/index.html; do
  python3 - "$file" <<'PY'
import sys
from pathlib import Path
p=Path(sys.argv[1])
s=p.read_text()
s += '<script>window.addEventListener("load",()=>{document.documentElement.dataset.previewOverflow=String(document.documentElement.scrollWidth>innerWidth);document.documentElement.dataset.previewWidth=String(innerWidth);});</script>'
p.write_text(s)
PY
done
python3 -m http.server 8766 --bind 127.0.0.1 --directory "$qa_root" >"$out/diagnostic-server.log" 2>&1 &
qa_server=$!
trap 'kill "$server" "$qa_server" 2>/dev/null || true; rm -rf "$qa_root"' EXIT
for attempt in {1..20}; do
  if curl --fail --silent http://127.0.0.1:8766/portfolio-preview/ >/dev/null; then break; fi
  sleep 1
done
for size in 1440,1000 390,844; do
  for slug in overview brazen rando flatfekt backster; do
    route=/portfolio-preview/
    if [[ "$slug" != overview ]]; then route+="${slug}/"; fi
    profile="$(mktemp -d)"
    dom="$out/dom-${size%,*}-$slug.html"
    "$browser" --headless --no-sandbox --disable-dev-shm-usage --disable-gpu \
      --user-data-dir="$profile" --window-size="$size" --force-device-scale-factor=1 \
      --dump-dom --timeout=15000 "http://127.0.0.1:8766$route" >"$dom" 2>"$out/dom-${size%,*}-$slug.log"
    rm -rf "$profile"
    grep -q 'data-preview-overflow="false"' "$dom"
    echo "$size $slug: no horizontal overflow"
  done
done
