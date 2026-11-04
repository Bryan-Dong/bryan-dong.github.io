#!/usr/bin/env python3
"""Build a safe static manifest of photography folders; no external dependencies."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PHOTOS=ROOT/"site"/"assets"/"photos"
OUT=ROOT/"site"/"assets"/"gallery-manifest.json"
COUNTRIES=[["Norway","norway",[["Sogndal","sogndal"],["Oslo","oslo"],["Trondheim","trondheim"]]],["China","china",[["Beijing","beijing"],["Chongqing","chongqing"],["Guangzhou","guangzhou"],["Hong Kong","hong-kong"],["Macau","macau"],["Baoshan","baoshan"],["Quanzhou","quanzhou"],["Ulanqab","ulanqab"],["Jianshui","jianshui"]]],["United States","united-states",[["Seattle","seattle"],["Boston","boston"],["Beaverton, Oregon","beaverton"]]],["Italy","italy",[["Milan","milan"],["Florence","florence"]]],["Thailand","thailand",[["Kanchanaburi","kanchanaburi"],["Ayutthaya","ayutthaya"],["Phuket","phuket"],["Hua Hin","hua-hin"]]],["Malaysia","malaysia",[["Kuala Lumpur","kuala-lumpur"],["Penang","penang"]]],["Laos","laos",[["Luang Prabang","luang-prabang"]]]]
EXT={".jpg",".jpeg",".png",".webp",".avif"}
result={"countries":[]}
for country,slug,cities in COUNTRIES:
    group={"name":country,"slug":slug,"cities":[]}
    for name,city_slug in cities:
        folder=PHOTOS/slug/city_slug
        folder.mkdir(parents=True,exist_ok=True)
        if not (folder/".gitkeep").exists():
            (folder/".gitkeep").write_text("Keep this city album directory in Git.\n",encoding="utf-8")
        photos=[]
        for p in sorted(folder.iterdir(),key=lambda x:x.name.lower()):
            if p.is_file() and p.suffix.lower() in EXT and not p.name.startswith("."):
                # Percent-encode filenames to remain usable on static hosting.
                from urllib.parse import quote
                label=p.stem.replace("_"," ").replace("-"," ").strip()
                photos.append({"title":label or "Selected photograph","file":quote(p.relative_to(ROOT/"site").as_posix(),safe="/-._~")})
        group["cities"].append({"name":name,"slug":city_slug,"photos":photos})
    result["countries"].append(group)
# Cycling photos are indexed separately from the geographic albums.
CYCLING=PHOTOS/'cycling'
CYCLING.mkdir(parents=True,exist_ok=True)
if not (CYCLING/'.gitkeep').exists():
    (CYCLING/'.gitkeep').write_text('Keep this cycling album directory in Git.\n',encoding='utf-8')
from urllib.parse import quote
cycling_photos=[]
for p in sorted(CYCLING.iterdir(),key=lambda x:x.name.lower()):
    if p.is_file() and p.suffix.lower() in EXT and not p.name.startswith('.'):
        label=p.stem.replace('_',' ').replace('-',' ').strip()
        cycling_photos.append({'title':label or 'Cycling photograph','file':quote(p.relative_to(ROOT/'site').as_posix(),safe='/-._~')})
result['cycling']={'name':'Cycling','photos':cycling_photos}
OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("Indexed",sum(len(x["photos"]) for c in result["countries"] for x in c["cities"])+len(cycling_photos),"photographs, including",len(cycling_photos),"cycling photos")
