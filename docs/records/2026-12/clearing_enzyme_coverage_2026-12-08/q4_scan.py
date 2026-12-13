"""P5 pass tool (Q4): label sentences that name a metaboliser subgroup together with a reaction or tolerability statement."""
import json, re
from pathlib import Path
HERE = Path(__file__).parent
SUB = re.compile(r"poor metaboli[sz]|slow acetylat|\bPMs?\b|poor P450", re.I)
RX = re.compile(r"adverse|side effect|toxic|QT|hypotension|bradycardia|sedat|somnolen|insomnia|depress|tremor|dizz|nausea|vomit|constipat|dry mouth|weight|appetite|syncope|seizure|arrhythm|torsade|respiratory|tolerab|heart rate|blood pressure|extrapyramidal|akathisia|agitat|anxiety|fatigue|urinary|erectile|sweat|ataxia|nystagmus|confusion", re.I)
for l in (HERE / "label_and_chembl_extract.jsonl").open():
    r = json.loads(l)
    if "label" not in r: continue
    hits = [(sec, s) for sec, s in r["label"]["pm_sentences"] if SUB.search(s) and RX.search(s) and not re.search(r"Dosage adjustment|maximum recommended|Administer (half|a quarter)", s)]
    if hits:
        print(f"### {r['drug']} | {r['label']['set_id']} | {r['label']['effective_time']}")
        for sec, s in hits[:5]: print(f"   - [{sec}] {s[:520]}")
