import json
import re
import sys
from pathlib import Path
from html.parser import HTMLParser

root = Path(sys.argv[1]) if len(sys.argv)>1 else None
data = json.loads(Path("data/portfolio_preview.json").read_text())
assert set(data)=={"version","mode","sections","entries"}
assert data["version"]==1 and data["mode"]=="reviewed-text-preview"
assert [s["id"] for s in data["sections"]]==["software","research","worlds","engineering"]
for section in data["sections"]:
    assert set(section)=={"id","number","title","description"}
    assert all(isinstance(v,str) and v.strip() for v in section.values())
keys={"slug","title","category","tier","homepage_order","summary","approach","limitation","tags","source"}
entries=data["entries"]
assert len(entries)==23
slugs=set()
orders=[]
for e in entries:
    assert set(e)==keys, e.keys()
    slug=e["slug"]
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",slug) and slug not in slugs
    slugs.add(slug)
    assert e["category"] in {s["id"] for s in data["sections"]}
    assert e["tier"] in {"case-study","gallery"}
    for k in ("title","summary","approach","limitation"):
        assert isinstance(e[k],str) and e[k].strip()
    assert e["source"]=="https://github.com/sguzman/"+slug
    assert isinstance(e["tags"],list) and len(e["tags"])>0 and all(isinstance(t,str) and t.strip() for t in e["tags"])
    if e["homepage_order"] is not None:
        assert type(e["homepage_order"]) is int
        orders.append(e["homepage_order"])
assert sorted(orders)==list(range(1,7))
assert {p.stem for p in Path("content/portfolio-preview").glob("*.md") if p.stem!="_index"}==slugs
print("23 entries, six featured, four disciplines, exact schema and routes validated")
if root is None:
    sys.exit(0)
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs=[]
        self.projects=[]
        self.ids=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="a": self.hrefs.append(a.get("href",""))
        if "data-project" in a: self.projects.append(a["data-project"])
        if "id" in a: self.ids.append(a["id"])
def read(route):
    p=Page()
    p.feed((root/route/"index.html").read_text())
    return p
overview=read("portfolio-preview")
assert set(overview.projects)==slugs
assert len(overview.projects)==29
for e in entries:
    slug=e["slug"]
    assert overview.projects.count(slug)==(2 if e["homepage_order"] else 1)
    assert "/portfolio-preview/"+slug+"/" in overview.hrefs
    detail=read("portfolio-preview/"+slug)
    assert "/portfolio-preview/" in detail.hrefs
    assert "/portfolio-preview/#"+e["category"] in detail.hrefs
    assert e["source"] in detail.hrefs
    assert {"pf-approach","pf-limits","pf-evidence"}<=set(detail.ids)
assert all(s["id"] in overview.ids for s in data["sections"])
assert (root/"projects/index.html").is_file() and (root/"index.html").is_file()
print("23 detail routes, 23 forward links, 46 return/category links, 23 source links verified")
