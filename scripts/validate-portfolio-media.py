import hashlib,json,re
from pathlib import Path
from html.parser import HTMLParser
data=json.loads(Path("data/portfolio_media.json").read_text())
assert set(data)=={"version","entries"} and data["version"]==1
assert {m["slug"] for m in data["entries"]}=={"collatz-hard","open-city-project","chromalect"}
for m in data["entries"]:
    assert set(m)=={"slug","revision","path","blob","caption","alt","source","notices","image"}
    assert re.fullmatch("[0-9a-f]{40}",m["revision"]) and re.fullmatch("[0-9a-f]{40}",m["blob"])
    base="https://github.com/sguzman/"+m["slug"]+"/blob/"+m["revision"]+"/"
    assert m["source"]==base+m["path"] and m["notices"].startswith(base)
    html=Path("public/portfolio-preview",m["slug"],"index.html").read_text()
    assert m["source"] in html and m["notices"] in html
    if m["image"]:
        assert m["image"] in html
        raw=Path("public"+m["image"]).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==m["blob"]
        assert Path("public/images/portfolio",m["slug"]+".LICENSE.txt").is_file()
    else:
        assert m["slug"]=="chromalect"
print("Three exhibit references; two byte-identical local images and license copies verified")
