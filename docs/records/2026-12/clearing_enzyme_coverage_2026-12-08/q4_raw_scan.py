"""P5 pass tool (Q4): search the full text of each selected label's adverse-reaction, warning and overdosage sections (not the
sentence extract, which drops long table sentences) for a metaboliser subgroup, and print the context."""
import json, re, glob, sys
from pathlib import Path
HERE = Path(__file__).parent
RAW = "/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_2026-12-08_p5/"
SUB = re.compile(r"poor metaboli[sz]ers?|slow acetylators?|metaboli[sz]er (status|type)", re.I)
SECTIONS = ("adverse_reactions", "adverse_reactions_table", "warnings", "warnings_and_cautions", "boxed_warning", "overdosage", "clinical_studies", "precautions")
for l in (HERE / "label_and_chembl_extract.jsonl").open():
    e = json.loads(l)
    if "label" not in e: continue
    f = [x for x in glob.glob(RAW + e["openfda"]["sha256"][:16] + "*") if not x.endswith(".json")][0]
    lab = next(x for x in json.load(open(f))["results"] if x.get("set_id") == e["label"]["set_id"])
    for sec in SECTIONS:
        text = " ".join(" ".join(v.split()) for v in lab.get(sec, []) if isinstance(v, str))
        text = re.sub(r"<[^>]+>", " ", text)
        ms = list(SUB.finditer(text))
        if ms:
            m = ms[0]
            print(f"### {e['drug']} | {sec} | {len(ms)} mentions | set {e['label']['set_id']}")
            print("   ", text[max(0, m.start() - 200): m.start() + int(sys.argv[1]) if len(sys.argv) > 1 else m.start() + 500])
