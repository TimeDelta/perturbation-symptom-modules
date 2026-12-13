"""P5 pass tool: print a compact digest of label_and_chembl_extract.jsonl for curation. Usage: digest.py START END [--pm]"""
import json, re, sys, csv, html
from pathlib import Path
HERE = Path(__file__).parent
rows = [json.loads(l) for l in (HERE / "label_and_chembl_extract.jsonl").open()]
NAME = re.compile(r"CYP\s?-?\d[A-Z]?\d*(?:/\d+)?|UGT\s?\d[AB]\d+|UGT\b|MAO-?[AB]?\b|monoamine oxidase|NAT2|N-acetyltransferase|aldehyde oxidase|FMO\d?|flavin[- ]containing|COMT|catechol-O-methyl|carboxylesterase|CES\d|esterase|carbonyl reductase|aldo-keto|AKR\d\w+|epoxide hydrolase|sulfotransferase|SULT\w+|alcohol dehydrogenase|P-?450|xanthine oxidase|butyrylcholinesterase|pseudocholinesterase|cholinesterase", re.I)
KEY = re.compile(r"metaboli|primar|major|main|responsible|substrate|eliminat|clearance|cataly|mediat|unchanged|excret|hydroly|predominant|extensive", re.I)
a, b = int(sys.argv[1]), int(sys.argv[2]); pm = "--pm" in sys.argv
for r in rows[a:b]:
    lab = r.get("label")
    print(f"### {r['drug']} ({r['perturbation_id']})")
    if not lab:
        print("  NO LABEL:", r["openfda"].get("status"), r["openfda"].get("reason"))
    else:
        print(f"  label: {lab['generic_name'][:60]} | set {lab['set_id']} | {lab['effective_time']}")
        sents = lab["pm_sentences"] if pm else lab["enzyme_sentences"]
        scored = []
        for sec, s in sents:
            names = NAME.findall(s)
            score = 3 * bool(names) + len(set(n.upper() for n in names)) + 2 * bool(KEY.search(s)) + (2 if re.search(r"primar|major|main|predominant|responsible|principal", s, re.I) else 0)
            if not pm and re.search(r"inhibit|induc|substrates? (of|for) CYP|\(e\.g\.", s, re.I) and not re.search(r"metaboli[sz]ed (primarily |mainly |extensively |predominantly )?(by|via|through)|is a substrate|primar|responsible for|cataly|mediated by", s, re.I):
                score -= 6
            scored.append((score, s))
        seen = []
        for score, s in sorted(scored, key=lambda x: -x[0])[: (6 if pm else 3)]:
            if score < 3 and not pm: continue
            print("   -", s[:(330 if pm else 270)])
    if not pm:
        ch = {}
        for m in r["chembl"]["rows"]:
            if m["enzyme"]:
                ch.setdefault(m["enzyme"], set()).update(x.split(":")[0] + ":" + x.split(":")[1][:12] for x in m["refs"])
        print("  chembl:", r["chembl"]["molecules"], "; ".join(f"{e} [{','.join(sorted(v))[:60]}]" for e, v in ch.items()) or f"no enzyme-named row ({len(r['chembl']['rows'])} rows)")
