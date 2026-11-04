#!/usr/bin/env python3
"""Suggest newly indexed OpenAlex publications by exact ORCID; curated list is not overwritten."""
import json,os,urllib.request,urllib.parse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/"data"/"publications.json").read_text(encoding="utf-8"))
orcid=data["orcid"]
key=os.environ.get("OPENALEX_API_KEY","").strip()
if not key:
    print("Set OPENALEX_API_KEY to run the suggested-publications check.")
    raise SystemExit(0)
query=urllib.parse.urlencode({"filter":"author.orcid:https://orcid.org/"+orcid,"per-page":"100","api_key":key})
request=urllib.request.Request("https://api.openalex.org/works?"+query,headers={"User-Agent":"AcademicHomepage/1.0"})
with urllib.request.urlopen(request,timeout=25) as resp:
    works=json.load(resp).get("results",[])
known={x.get("doi","").lower().replace("https://doi.org/","") for x in data["publications"]}
suggestions=[]
for work in works:
    doi=(work.get("doi") or "").replace("https://doi.org/","")
    if not doi or doi.lower() in known:continue
    if not any(a.get("author",{}).get("orcid","").lower().endswith(orcid.lower()) for a in work.get("authorships",[])):continue
    suggestions.append({"title":work.get("display_name"),"year":work.get("publication_year"),"doi":doi,"openalex":work.get("id"),"note":"VERIFY author, type, and publication status before adding"})
out=ROOT/"data"/"openalex-suggestions.json"
out.write_text(json.dumps(suggestions,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("Found",len(suggestions),"candidates for manual verification:",out)
