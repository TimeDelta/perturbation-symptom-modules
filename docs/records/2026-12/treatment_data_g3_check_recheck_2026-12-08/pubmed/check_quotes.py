"""S4 (Fable 5.2): match every quotation of a report against the PubMed records saved here (title + abstract).
Usage: python check_quotes.py report.md [more.md] -- records.json [...]"""
import sys, json, re, glob
args = sys.argv[1:]; i = args.index("--"); reports, recs = args[:i], args[i+1:]
def norm(s):
    s = s.replace("\\*", "*").replace("’", "'").replace("·", ".").replace("−", "-").replace("–", "-")
    return re.sub(r"\s+", " ", s).strip().lower()
corpus = {}
for f in recs:
    for a in json.load(open(f))["articles"]:
        corpus[a["identifiers"]["pmid"]] = norm(a.get("title", "") + " " + (a.get("abstract") or ""))
print("records:", len(corpus), sorted(corpus))
for rep in reports:
    text = open(rep).read()
    quotes = re.findall(r'"([^"]{20,})"', re.sub(r"\s+", " ", text))
    print(f"\n== {rep.split('/')[-1]}: {len(quotes)} quotations of 20+ characters")
    for q in quotes:
        parts = [norm(p) for p in re.split(r"\[\.\.\.\]", q) if len(p.strip()) > 8]
        hit = [p for p in corpus if all(x in corpus[p] for x in parts)]
        if not hit: print("  NOT IN SAVED ABSTRACTS:", q[:150])
