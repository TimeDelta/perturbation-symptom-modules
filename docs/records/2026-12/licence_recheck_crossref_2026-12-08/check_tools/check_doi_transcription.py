"""For each section-2 row, list the DOIs written on the cited line(s) of the repository (exact
line, or the bib entry), and flag rows where that text names DOIs but not the row's DOI, or
names the row's DOI in another spelling (case, encoding, trailing character).
Usage: python3 -I check_doi_transcription.py <scratch> <my_verdicts.json> <repo> <commit>
"""
import json, re, subprocess, sys, urllib.parse
scratch, mine_p, repo, commit = sys.argv[1:5]
mine = {r["requested_doi"]: r for r in json.load(open(mine_p))["records"].values()}
L = open(f"{scratch}/licence_recheck_crossref_2026-12-08.md").read().split("\n")
def cells(l): return [p.strip() for p in re.split(r"(?<!\\)\|", l)[1:-1]]
cache = {}
def text(p):
    if p not in cache:
        cache[p] = subprocess.run(["git", "-C", repo, "show", f"{commit}:{p}"], capture_output=True).stdout.decode("utf-8", "replace").split("\n")
    return cache[p]
DOI = re.compile(r"10\.\d{4,9}/[^\s\"'<>{},;`|\]]+")
def clean(d):
    d = urllib.parse.unquote(d).rstrip(".:)")
    while d.endswith(")") and d.count(")") > d.count("("):
        d = d[:-1]
    return d
flags = []
spell = []
for i, l in enumerate(L[120:1652], start=121):
    if not re.match(r"^\| \d+ \|", l): continue
    c = cells(l)
    doi = c[3]
    if not doi.startswith("10."): continue
    path, lns = c[1].strip("`").split(":")
    t = text(path)
    found = set()
    for ln in [int(x) for x in lns.split(",")]:
        if path.endswith(".bib"):
            a = ln - 1
            while a > 0 and not t[a].lstrip().startswith("@"): a -= 1
            b = ln
            while b < len(t) and not t[b].lstrip().startswith("@"): b += 1
            win = t[a:b]
        else:
            win = [t[ln - 1]]
        for w in win:
            for m in DOI.findall(w):
                found.add(clean(m))
    low = {f.lower() for f in found}
    if found and doi.lower() not in low:
        flags.append((c[0], c[1], doi, c[2][:70], sorted(found)[:6]))
    for f in found:
        if f.lower() == doi.lower() and f != doi:
            spell.append((c[0], c[1], doi, f))
print("rows whose cited text names other DOIs but not the row's:", len(flags))
for f in flags: print(f)
print("rows whose cited text spells the row's DOI differently:", len(spell))
for s in spell: print(s)
