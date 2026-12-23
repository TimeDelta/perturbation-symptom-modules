"""Follow-up queries of the restarted pass (23 December 2026): one Europe PMC REST search per call, through `fetch.py`
(the reader, robots file first; 429, 500 and 503 retried after a wait), one request a second. It prints each hit's
PubMed id, authors, title, journal, year, DOI, PMCID and, with --full, its abstract; it decides nothing.

Run from the checkout root: PYTHONPATH=. python <this file> [--full] [--size N] '<query>' ['<query>' ...]
"""
import json, re, sys, time, urllib.parse
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from fetch import fetch

args = sys.argv[1:]
full = "--full" in args
size = 15
if "--size" in args:
    size = int(args[args.index("--size") + 1]); del args[args.index("--size"):args.index("--size") + 2]
for q in [a for a in args if a != "--full"]:
    address = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q + " AND SRC:MED") +
               "&resultType=core&format=json&pageSize=%d" % size)
    rec = fetch(address)
    print(f"### {q} | read {rec.get('read')} status {rec.get('status_code')} | saved {Path(rec['saved_as']).name if rec.get('saved_as') else None} {rec.get('reason') or ''}")
    if rec.get("read"):
        d = json.loads(Path(rec["saved_as"]).read_text())
        print("  hitCount", d.get("hitCount"))
        for r in d.get("resultList", {}).get("result", []):
            j = r.get("journalInfo", {})
            print(f" PMID {r.get('pmid')} | {(r.get('authorString') or '')[:50]} | {r.get('title')} | {j.get('journal', {}).get('isoabbreviation')} {j.get('yearOfPublication')} | DOI {r.get('doi')} | {r.get('pmcid')} | {(r.get('pubTypeList') or {}).get('pubType')}")
            if full:
                print("    ", re.sub(r"<[^>]+>", " ", r.get("abstractText") or "(no abstract)"))
    time.sleep(1)
