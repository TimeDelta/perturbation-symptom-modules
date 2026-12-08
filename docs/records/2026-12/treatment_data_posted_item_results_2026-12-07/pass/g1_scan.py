"""Pass G1: local scan of the cached outcome modules (ctgov/outcomes_cache, written by the repository's
experiments/fetch_clinicaltrials_outcomes.py) for per-item outcomes of six rating scales. Sends no request."""
import json, re, sys, csv, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
CACHE = HERE / "ctgov" / "outcomes_cache"

SCALE = {
 "HAMD": r"\bHAM[- ]?D|\bHDRS|\bHRSD|\bHAMD|Hamilton (Rating Scale for )?Depression|Hamilton Psychiatric Rating Scale for Depression",
 "MADRS": r"MADRS|Montgomery",
 "PANSS": r"PANSS|Positive and Negative Syndrome",
 "YMRS": r"YMRS|Young Mania",
 "HAMA": r"\bHAM[- ]?A\b|\bHAMA\b|Hamilton (Rating Scale for )?Anxiety",
 "QIDS": r"QIDS|Quick Inventory of Depressive",
}
ITEMS = {
 "HAMD": {"depressed mood": r"depressed mood", "guilt": r"guilt", "suicide": r"suicid", "insomnia early": r"insomnia[ ,:-]*(early|initial)|(early|initial) insomnia|difficulty falling asleep",
          "insomnia middle": r"insomnia[ ,:-]*middle|middle insomnia", "insomnia late": r"insomnia[ ,:-]*(late|delayed)|(late|delayed|terminal) insomnia",
          "work and activities": r"work (and|&) (activit|interest)", "retardation": r"retardation", "agitation": r"agitation", "anxiety psychic": r"anxiety[ ,:(-]*psychic|psychic anxiety",
          "anxiety somatic": r"anxiety[ ,:(-]*somatic|somatic anxiety", "somatic GI": r"gastro-?intestinal", "somatic general": r"(general somatic|somatic symptoms[ ,:(-]*general)",
          "genital": r"genital|libido", "hypochondriasis": r"hypochondria", "weight loss": r"(loss of weight|weight loss)", "insight": r"insight"},
 "MADRS": {"apparent sadness": r"apparent sadness", "reported sadness": r"reported sadness", "inner tension": r"inner tension", "reduced sleep": r"reduced sleep", "reduced appetite": r"reduced appetite",
           "concentration": r"concentration difficult", "lassitude": r"lassitude", "inability to feel": r"inability to feel", "pessimistic thoughts": r"pessimistic thought", "suicidal thoughts": r"suicidal thought"},
 "PANSS": {k: k for k in ["delusions", "conceptual disorgani", "hallucinat", "excitement", "grandiosity", "suspiciousness", "hostility", "blunted affect", "emotional withdrawal", "poor rapport",
           "social withdrawal", "abstract thinking", "lack of spontaneity", "stereotyped thinking", "somatic concern", r"\banxiety", "guilt feelings", r"\btension", "mannerisms", r"\bdepression",
           "motor retardation", "uncooperativeness", "unusual thought content", "disorientation", "poor attention", "lack of judg", "disturbance of volition", "poor impulse control", "preoccupation", "social avoidance"]},
 "YMRS": {k: k for k in ["elevated mood", "motor activity", "sexual interest", r"\bsleep", "irritability", r"\bspeech", "thought disorder", r"\bcontent", "aggressive behavio", "appearance", "insight"]},
 "HAMA": {k: k for k in ["anxious mood", r"\btension", r"\bfears", "insomnia", "intellectual", "depressed mood", "muscular", "sensory", "cardiovascular", "respiratory", "gastrointestinal", "genitourinary", "autonomic", "behaviou?r at interview"]},
 "QIDS": {k: k for k in ["sleep onset|falling asleep", "mid-?nocturnal|sleep during the night", "early morning|waking up too early", "hypersomnia|sleeping too much", "sad", "appetite", "weight", "concentration", "view of (my)?self|self-?(view|outlook|criticism)", "suicid", "interest", "energy", "slowed", "restless"]},
}
ITEMWORD = re.compile(r"(?<![0-9]-)(?<![0-9] )(?<![0-9])\b(single[- ])?items?\b(?!s? (scale|version|questionnaire|self|clinician|inventory))|individual item|each item|per item|item[- ]level|\bitem\s*#?\d", re.I)


def texts(outcome):
    classes = outcome.get("classes", [])
    ct = [c.get("title", "") for c in classes if c.get("title")]
    cat = [k.get("title", "") for c in classes for k in c.get("categories", []) if k.get("title")]
    return ct, cat


def scan():
    seen = {}
    rows = []
    for path in sorted(CACHE.glob("*.json")):
        payload = json.loads(path.read_text())
        for study in payload["studies"]:
            nct = study["protocolSection"]["identificationModule"]["nctId"]
            seen.setdefault(nct, {"study": study, "compounds": set()})["compounds"].add(payload["drug"])
    for nct, entry in seen.items():
        study = entry["study"]
        for index, outcome in enumerate(study.get("resultsSection", {}).get("outcomeMeasuresModule", {}).get("outcomeMeasures", [])):
            title = outcome.get("title", ""); desc = outcome.get("description", "")
            ct, cat = texts(outcome)
            for scale, pattern in SCALE.items():
                if not re.search(pattern, title, re.I):
                    continue
                labels = ct + cat
                hit_rows = {name for name, rx in ITEMS[scale].items() if any(re.search(rx, l, re.I) for l in labels)}
                hit_title = {name for name, rx in ITEMS[scale].items() if re.search(rx, title, re.I)}
                itemword = bool(ITEMWORD.search(title))
                kind = None
                if len(hit_rows) >= 3:
                    kind = "table"
                elif itemword and (hit_title or re.search(r"individual item|each item|per item|item[- ]level|\bitem\s*#?\d|single[- ]item", title, re.I)):
                    kind = "title"
                elif itemword:
                    kind = "itemword"
                if kind:
                    rows.append({"nct": nct, "scale": scale, "kind": kind, "outcome_index": index, "type": outcome.get("type", ""), "title": title, "n_item_rows": len(hit_rows),
                                 "items_rows": ";".join(sorted(hit_rows)), "items_title": ";".join(sorted(hit_title)), "param": outcome.get("paramType", ""), "dispersion": outcome.get("dispersionType", ""),
                                 "unit": outcome.get("unitOfMeasure", ""), "time_frame": outcome.get("timeFrame", ""), "n_groups": len(outcome.get("groups", [])), "n_classes": len(outcome.get("classes", [])),
                                 "n_analyses": len(outcome.get("analyses", [])), "compounds_queried": ";".join(sorted(entry["compounds"]))})
    return seen, rows


if __name__ == "__main__":
    seen, rows = scan()
    with open(HERE / "ctgov" / "scan_candidates.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    print(len(seen), "distinct studies with results;", len(rows), "candidate outcomes in", len({r["nct"] for r in rows}), "studies")
    print(collections.Counter((r["scale"], r["kind"]) for r in rows))
