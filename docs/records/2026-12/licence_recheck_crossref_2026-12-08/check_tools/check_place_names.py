"""For rows whose DOI is not written beside the place, check the Crossref record's author
family names (or title words) against the place's own text in the repository.
Usage: python3 -I check_place_names.py <scratch> <my_verdicts.json> <places_check.json> <repo> <commit>
"""
import json, re, subprocess, sys, unicodedata

def fold(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return s.replace("‐", "-").replace("’", "'")

scratch, mine_p, pc_p, repo, commit = sys.argv[1:6]
mine = {r["requested_doi"]: r for r in json.load(open(mine_p))["records"].values()}
pc = json.load(open(pc_p))
cache = {}
def text(path):
    if path not in cache:
        cache[path] = subprocess.run(["git", "-C", repo, "show", f"{commit}:{path}"], capture_output=True).stdout.decode("utf-8", "replace").split("\n")
    return cache[path]
flag = []
for kind in ("not_in_file", "not_in_window"):
    for x in pc[kind]:
        num, place, doi, work = x[0], x[1], x[2], x[3]
        path, lns = place.strip("`").split(":")
        t = text(path)
        win = []
        for ln in [int(v) for v in lns.split(",")]:
            win += t[max(0, ln - 4): ln + 3]
        w = fold(" ".join(win))
        r = mine.get(doi)
        if r is None:
            continue
        fams = [fold(f) for f in r["family_names"] if f]
        hit = [f for f in fams if f and (f in w or f.split()[-1] in w or f.split("-")[0] in w)]
        if not hit:
            # title words of length >= 7
            tw = [x for x in re.findall(r"[a-z]{7,}", fold(r["title"]))]
            th = [x for x in tw if x in w]
            flag.append((kind, num, place, doi, work, fams[:3], r["title"][:90], th[:5]))
print(len(flag))
for f in flag: print(f)
