"""Search Europe PMC's REST service through experiments/read_public_page.py and print the top hits with the sentence
of the abstract that holds a keyword (P2 pass, round 2; one request a second, backoff on transient answers).
Usage: PYTHONPATH=. python europepmc_search.py <out dir> <n> <keyword regex> <query words...>"""
import json, re, subprocess, sys, time, urllib.parse
out, n, kw = sys.argv[1], int(sys.argv[2]), sys.argv[3]
q = urllib.parse.quote(" ".join(sys.argv[4:]) + " AND src:med")
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}&resultType=core&format=json&pageSize={n}"
for wait in (1, 10, 30, 60):
    p = subprocess.run([sys.executable, "experiments/read_public_page.py", "--output-directory", out, url], capture_output=True, text=True)
    rec = json.loads(p.stdout.strip().splitlines()[-1]) if p.stdout.strip() else {}
    if rec.get("read"): break
    time.sleep(wait)
else:
    print("NOT READ", rec); sys.exit()
print("saved", rec["saved_as"].split("/")[-1])
for r in json.load(open(rec["saved_as"]))["resultList"]["result"]:
    j = r.get("journalInfo", {})
    print(f"== PMID {r.get('pmid')} | {r.get('authorString','')[:50]} | {r.get('title')} | {j.get('journal',{}).get('medlineAbbreviation')} {j.get('yearOfPublication')} | pmcid {r.get('pmcid')} | lic {r.get('license')}")
    for s in re.split(r"(?<=[.])\s+", r.get("abstractText") or ""):
        if re.search(kw, s, re.I): print("     >", s[:400])
