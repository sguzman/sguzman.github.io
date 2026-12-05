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
node scripts/portfolio-preview-browser.mjs "$browser" "$out" "$base"
