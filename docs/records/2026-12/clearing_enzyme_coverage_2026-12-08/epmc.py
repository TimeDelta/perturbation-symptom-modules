"""P5 pass tool: read Europe PMC core records (REST service on www.ebi.ac.uk, through the project's reader, which paces
one request per two seconds) for PubMed ids or a query; save each response under pages/ and print a compact view.
Usage: PYTHONPATH=. python .../epmc.py [--abstract N] PMID [PMID ...]   or   --query "text" [--n 8]
"""
import json, sys, urllib.parse, argparse
from pathlib import Path
from experiments.read_public_page import PublicPageReader
HERE = Path(__file__).parent
p = argparse.ArgumentParser(); p.add_argument("ids", nargs="*"); p.add_argument("--query"); p.add_argument("--n", type=int, default=8); p.add_argument("--abstract", type=int, default=1500)
a = p.parse_args()
reader = PublicPageReader(HERE / "pages")
queries = [a.query] if a.query else [f"EXT_ID:{i} AND SRC:MED" for i in a.ids]
for q in queries:
    address = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) + f"&resultType=core&format=json&pageSize={a.n if a.query else 1}"
    rec = reader.read(address); rec.pop("text", None)
    if not rec.get("read"):
        print("NOT READ", q, rec.get("status_code"), rec.get("reason")); continue
    data = json.loads(Path(rec["saved_as"]).read_text())
    for r in data.get("resultList", {}).get("result", []):
        j = r.get("journalInfo", {})
        print(f"PMID {r.get('pmid')} | PMCID {r.get('pmcid')} | DOI {r.get('doi')} | {r.get('authorString','')[:120]} | {r.get('title')} | {j.get('journal',{}).get('isoabbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} | OA {r.get('isOpenAccess')} licence {r.get('license')} | types {r.get('pubTypeList',{}).get('pubType')} | saved {Path(rec['saved_as']).name}")
        if a.abstract: print("   ABSTRACT:", (r.get("abstractText") or "")[:a.abstract])
