"""P5 pass tool: print the label sentences about metaboliser subgroups (poor metaboli*, slow acetylat*, genotype) that also
name an adverse reaction or exposure change, for named medications. Usage: pm_digest.py name [name ...] (or ALL)"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).parent
rows = {json.loads(l)["drug"]: json.loads(l) for l in (HERE / "label_and_chembl_extract.jsonl").open()}
SUB = re.compile(r"poor metaboli[sz]|slow acetylat|PMs?\b|intermediate metaboli", re.I)
names = list(rows) if sys.argv[1:] == ["ALL"] else sys.argv[1:]
for n in names:
    r = rows.get(n)
    if not r or "label" not in r: print("###", n, "no label"); continue
    s = [(sec, x) for sec, x in r["label"]["pm_sentences"] if SUB.search(x)]
    if not s: continue
    print(f"### {n} | {r['label']['set_id']} | {r['label']['effective_time']} | {len(s)} sentences")
    for sec, x in s[:7]: print(f"   - [{sec}] {x[:420]}")
