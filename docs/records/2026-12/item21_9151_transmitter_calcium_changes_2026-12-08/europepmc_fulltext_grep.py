"""Fetch a PMC full text (Europe PMC REST fullTextXML) through experiments/read_public_page.py, save it under
pages/europepmc_fulltext/, and print the sentences that match a regex, plus the licence sentence (P2, round 2).
Usage: PYTHONPATH=. python europepmc_fulltext_grep.py <out dir> <PMCID> <regex> [max sentences]"""
import json, re, subprocess, sys, time
out, pmc, kw = sys.argv[1], sys.argv[2], sys.argv[3]; mx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
for wait in (1, 10, 30, 60, 60):
    p = subprocess.run([sys.executable, "experiments/read_public_page.py", "--output-directory", out, url], capture_output=True, text=True)
    rec = json.loads(p.stdout.strip().splitlines()[-1]) if p.stdout.strip() else {}
    if rec.get("read"): break
    print("attempt failed:", rec.get("reason"), file=sys.stderr); time.sleep(wait)
else:
    print("NOT READ", rec); sys.exit()
raw = open(rec["saved_as"], errors="replace").read()
lic = re.search(r"<license[^>]*>(.*?)</license>", raw, re.S)
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw))
print("saved", rec["saved_as"].split("/")[-1], "chars", len(text))
print("LICENCE:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", lic.group(1)))[:400] if lic else "no <license> element")
k = 0
for s in re.split(r"(?<=[.])\s+(?=[A-Z])", text):
    if re.search(kw, s, re.I):
        print("  >", s[:600]); k += 1
        if k >= mx: break
