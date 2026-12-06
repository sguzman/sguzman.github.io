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
assert len(entries)==114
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
assert not orders, "Featured selection intentionally deferred"
assert {p.stem for p in Path("content/portfolio-preview").glob("*.md") if p.stem!="_index"}==slugs
print(f"{len(entries)} entries, no selected features, four disciplines, exact schema and routes validated")
progress=json.loads(Path("data/portfolio_progress.json").read_text())
assert set(progress)=={"version","entries"} and progress["version"]==1
assert set(progress["entries"])<=slugs
for slug,row in progress["entries"].items():
    assert set(row)=={"percent","scope","status","assessed","evidence","note"}
    assert type(row["percent"]) is int and 0<=row["percent"]<=100
    assert all(isinstance(row[k],str) and row[k].strip() for k in ("scope","status","assessed","evidence","note"))
    assert re.fullmatch(r"https://github.com/sguzman/"+re.escape(slug)+r"/blob/[0-9a-f]{40}/[^\s]+",row["evidence"])
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}",row["assessed"])
if root is None:
    sys.exit(0)
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs=[]
        self.projects=[]
        self.ids=[]
        self.progress=[]
        self.placeholders=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="a": self.hrefs.append(a.get("href",""))
        if "data-project" in a: self.projects.append(a["data-project"])
        if "id" in a: self.ids.append(a["id"])
        if "data-progress" in a: self.progress.append(a["data-progress"])
        if "data-featured-placeholder" in a: self.placeholders.append(a["data-featured-placeholder"])
def read(route):
    p=Page()
    p.feed((root/route/"index.html").read_text())
    return p
overview=read("portfolio-preview")
assert not overview.projects
assert set(overview.placeholders)=={s["id"] for s in data["sections"]}
for e in entries:
    slug=e["slug"]
    detail=read("work/"+slug)
    assert "/projects/" in detail.hrefs
    assert "/projects/#"+e["category"] in detail.hrefs
    assert e["source"] in detail.hrefs
    assert {"pf-approach","pf-limits","pf-evidence","pf-completion"}<=set(detail.ids)
    assert detail.progress==[str(progress["entries"].get(slug,{}).get("percent","unknown"))]
assert all(s["id"] in overview.ids for s in data["sections"])
catalog=read("projects")
homepage=read("")
assert not catalog.projects
assert set(catalog.placeholders)=={s["id"] for s in data["sections"]}
assert homepage.placeholders==["home"]
assert "/search/" in homepage.hrefs
assert all("/search/?discipline="+s["id"] in catalog.hrefs for s in data["sections"])
assert "legacy-projects" not in catalog.ids
assert "/search/" in catalog.hrefs
assert "Earlier project archive" not in (root/"projects/index.html").read_text()
assert all(s["id"] in catalog.ids for s in data["sections"])
featured=[e["slug"] for e in sorted((e for e in entries if e["homepage_order"]),key=lambda e:e["homepage_order"])]
assert homepage.projects==featured
for slug in featured:
    assert "/work/"+slug+"/" in homepage.hrefs
for slug in slugs:
    alias=(root/"portfolio-preview"/slug/"index.html").read_text()
    assert "/work/"+slug+"/" in alias
print(f"Homepage and discipline Coming soon placeholders, archive removed and search link, {len(entries)} compatibility redirects verified")
search=json.loads((root/"index.json").read_text())
expected={ "/work/"+e["slug"]+"/":e for e in entries }
assert len(search)==len(expected)
assert {r["permalink"] for r in search}==set(expected)
for row in search:
    assert set(row)=={"title","summary","permalink","section","discipline","tags","completion"}
    entry=expected[row["permalink"]]
    assert row["completion"]==progress["entries"].get(entry["slug"])
    assert row["discipline"]==entry["category"]
    assert row["section"]==next(s["title"] for s in data["sections"] if s["id"]==entry["category"])
    assert row["title"]==entry["title"] and row["summary"]==entry["summary"] and row["tags"]==entry["tags"]
for size in (16,32):
    icon=(root/"icons"/f"favicon-{size}x{size}.png").read_bytes()
    assert icon.startswith(b"\x89PNG\r\n\x1a\n") and int.from_bytes(icon[16:20],"big")==size and int.from_bytes(icon[20:24],"big")==size
assert not (root/"data/repos.json").exists()
assert not Path("scripts/gh/my-public-repos.full.json").exists()
repo_page=(root/"data/repos/index.html").read_text()
assert "/search/" in repo_page and "/data/repos.json" not in repo_page
print("Approved-only search index, retired raw repository inventory and generated avatar icon dimensions verified")
print(f"{len(entries)} searchable detail routes, {2*len(entries)} return/category links, {len(entries)} source links verified")
