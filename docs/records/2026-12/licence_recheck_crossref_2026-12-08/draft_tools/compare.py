"""Compare each place's recorded licence wording, and its recorded second source, with the Crossref entry used.

Writes draft_tools/compared.json (joined.json plus a 'cmp' field per DOI) and prints counts.
"""
import json, sys, collections
sys.path.insert(0, sys.argv[1] + "/draft_tools")
from lic import name_url, label, text_mentions, compare

D = sys.argv[1]
P = json.load(open(f"{D}/draft_tools/joined.json"))

cnt = collections.Counter()
for p in P:
    p["cmp"] = {}
    units = []
    if p["members"]:
        for m in p["members"]:
            units.append((m["doi"], m["cur"], m["second"]))
    else:
        for d in p["dois"]:
            units.append((d, p["cur"], p["second"]))
    for d, cur, sec in units:
        c = p["crossref"].get(d)
        if not c or c["verdict"] != "verified_by_crossref":
            continue
        n = name_url(c["entry_used"]["URL"])
        r_cur = compare(n, text_mentions(cur))
        r_sec = compare(n, text_mentions(sec))
        p["cmp"][d] = dict(cr_label=label(n), cr_family=n[0], place=r_cur, second=r_sec)
        cnt[("place", r_cur[0])] += 1
        cnt[("second", r_sec[0])] += 1

json.dump(P, open(f"{D}/draft_tools/compared.json", "w"), indent=1, ensure_ascii=False)
for k, v in sorted(cnt.items()):
    print(v, k)
