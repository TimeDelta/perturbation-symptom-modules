"""Flag VERIFIED rows whose 'says now' or second-source text names a Creative Commons variant
other than the one in Crossref's entry, without the row pointing to section 3.
Usage: python3 -I check_second_source.py <scratch> <my_verdicts.json>
"""
import json, re, sys
scratch, mine_p = sys.argv[1:3]
mine = {r["requested_doi"]: r for r in json.load(open(mine_p))["records"].values()}
L = open(f"{scratch}/licence_recheck_crossref_2026-12-08.md").read().split("\n")
def cells(l): return [p.strip() for p in re.split(r"(?<!\\)\|", l)[1:-1]]
def variant_from_url(u):
    m = re.search(r"licenses/([a-z-]+)/", u + "/")
    if m: return m.group(1)
    if "publicdomain/zero" in u: return "zero"
    return None
TOK = re.compile(r"\bCC[ _-]?(BY(?:[ _-](?:NC|SA|ND))*|0)\b|creative commons attribution[- ](noncommercial|non-commercial)?[- ]?(sharealike|share alike|noderivatives|no derivatives|noderivs)?", re.I)
def variants(text):
    out = set()
    for m in TOK.finditer(text):
        if m.group(1):
            v = m.group(1).lower().replace("_", "-").replace(" ", "-")
            out.add("zero" if v == "0" else v)
        else:
            v = "by"
            if m.group(2): v += "-nc"
            if m.group(3):
                g = m.group(3).lower()
                v += "-sa" if "share" in g else "-nd"
            out.add(v)
    return out
flags = []
for i, l in enumerate(L[120:1652], start=121):
    if not re.match(r"^\| \d+ \|", l): continue
    c = cells(l)
    if not c[6].startswith("VERIFIED"): continue
    r = mine[c[3]]
    cv = variant_from_url(r["entry"]["URL"])
    said = variants(c[4]); second = variants(c[7].split("**")[0])
    other = (said | second) - ({cv} if cv else set())
    marked = "DIFFERS" in c[7] or "see 3." in c[7]
    verdict_word = re.search(r"\*\*(.*?)\*\*", c[7])
    vw = verdict_word.group(1) if verdict_word else ""
    if other and not marked:
        flags.append((c[0], c[3], cv, sorted(said), sorted(second), vw[:100]))
    if cv and not (said | second) and "agrees" in vw and "names no licence" not in vw:
        flags.append((c[0], c[3], cv, "agrees with no CC token", c[7][:160]))
    if not cv and "agrees" in vw and (said | second):
        flags.append((c[0], c[3], r["entry"]["URL"], "publisher page marked agrees beside CC tokens", sorted(said|second), vw[:100]))
print(len(flags))
for f in flags: print(f)
