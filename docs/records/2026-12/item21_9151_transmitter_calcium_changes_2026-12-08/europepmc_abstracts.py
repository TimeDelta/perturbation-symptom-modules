"""Fetch Europe PMC core records for PMIDs through experiments/read_public_page.py (one request a second, backoff on
429/500/503), save each page under pages/europepmc/, and print the fields a reading needs (P2 pass, 8 Dec 2026).
Usage: PYTHONPATH=. python europepmc_abstracts.py <out dir> <abstract chars> <pmid> [...]"""
import json, subprocess, sys, time
out, nchar = sys.argv[1], int(sys.argv[2])
for pmid in sys.argv[3:]:
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:{pmid}%20AND%20src:med&resultType=core&format=json"
    for wait in (1, 10, 30, 60):
        p = subprocess.run([sys.executable, "experiments/read_public_page.py", "--output-directory", out, url], capture_output=True, text=True)
        rec = json.loads(p.stdout.strip().splitlines()[-1]) if p.stdout.strip() else {}
        if rec.get("read"):
            break
        time.sleep(wait)
    else:
        print(pmid, "NOT READ", rec); continue
    r = json.load(open(rec["saved_as"]))["resultList"]["result"]
    if not r:
        print(pmid, "no Europe PMC record"); continue
    r = r[0]
    j = r.get("journalInfo", {})
    print(f"== PMID {pmid} | {r.get('authorString','')[:80]} | {r.get('title')} | {j.get('journal',{}).get('medlineAbbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} | doi {r.get('doi')} | pmcid {r.get('pmcid')} | OA {r.get('isOpenAccess')} | licence {r.get('license')} | types {r.get('pubTypeList',{}).get('pubType')} | saved {rec['saved_as'].split('/')[-1]}")
    print("   ", (r.get("abstractText") or "")[:nchar])
    time.sleep(1)
