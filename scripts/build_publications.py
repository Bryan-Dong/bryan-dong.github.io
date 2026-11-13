#!/usr/bin/env python3
"""Render reviewed publication metadata into static HTML; does not change publication data."""
import json,html,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=json.loads((ROOT/"data"/"publications.json").read_text(encoding="utf-8"))["publications"]
page=ROOT/"site"/"index.html"
text=page.read_text(encoding="utf-8")
def esc(s):return html.escape(str(s),quote=True)
def fmt_author(s):
    escaped=esc(s)
    return '<strong class="self-author">'+escaped+'</strong>' if s=="Bingchen Dong" else escaped
def row(p):
    link="https://doi.org/"+p["doi"] if p.get("doi") else p.get("url","")
    return ('<article class="pub"><div class="pub-date">'+esc(p["year"])+'</div><div class="pub-copy"><h4>'+esc(p["title"])+'</h4><p class="pub-authors">'+", ".join(map(fmt_author,p["authors"]))+'</p><p class="pub-venue"><em>'+esc(p["venue"])+'</em></p><a class="quiet-link" target="_blank" rel="noopener noreferrer" href="'+esc(link)+'">View publication </a></div></article>')
blocks=[]
for kind,label in [("journal","Journal articles"),("conference","Conference papers")]:
    items=sorted([x for x in p if x["type"]==kind],key=lambda x:(-int(x["year"]),x["title"]))
    blocks.append('<div class="pub-group"><div class="pub-header"><h3>'+label+'</h3><span>'+str(len(items)).zfill(2)+'</span></div>'+"\n".join(row(x) for x in items)+'</div>')
new="\n".join(blocks)
text,n=re.subn(r"(?s)(<!-- PUBS:START -->).*?(<!-- PUBS:END -->)",lambda m:m.group(1)+"\n"+new+"\n"+m.group(2),text)
assert n==1,"Publication marker missing"
page.write_text(text,encoding="utf-8")
print("Rendered",len(p),"publications")
