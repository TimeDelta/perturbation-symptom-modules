"""P5 pass tool: second request for medications whose first openFDA query found no label (the first query required a
clinical_pharmacology field) or found only a combination product. Queries without the field filter and by exact generic name.
Writes label_retry_extract.jsonl beside this file; pages go where fetch_sources.py puts them. Run with PYTHONPATH=. from the root."""
import json, re, urllib.parse
from pathlib import Path
from experiments.read_public_page import PublicPageReader
import importlib.util
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("fs", HERE / "fetch_sources.py"); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
QUERIES = {n: [f'openfda.generic_name:"{n}"', f'openfda.substance_name:"{n}"'] for n in
    ["alfentanil", "benperidol", "betahistine", "bromazepam", "ethotoin", "flunitrazepam", "maprotiline", "mephenytoin", "methysergide",
     "moclobemide", "pergolide", "procyclidine", "promazine", "propoxyphene", "reboxetine", "secobarbital", "sulpiride", "thiopental",
     "thiothixene", "trifluoperazine", "trimethadione", "zopiclone", "melatonin", "agomelatine"]}
QUERIES["dothiepin"] = ['openfda.generic_name:"dosulepin"', 'openfda.generic_name:"dothiepin"']
QUERIES["retigabine"] = ['openfda.generic_name:"ezogabine"']
QUERIES["deprenyl"] = ['openfda.generic_name.exact:"SELEGILINE"', 'openfda.brand_name:"EMSAM"', 'openfda.brand_name:"ZELAPAR"']
for drug, exact in {"acetaminophen": "ACETAMINOPHEN", "aspirin": "ASPIRIN", "bupivacaine": "BUPIVACAINE HYDROCHLORIDE", "caffeine": "CAFFEINE CITRATE",
                    "chlordiazepoxide": "CHLORDIAZEPOXIDE HYDROCHLORIDE", "prilocaine": "PRILOCAINE HYDROCHLORIDE", "procaine": "PROCAINE HYDROCHLORIDE",
                    "loxapine": "LOXAPINE", "lidocaine": "LIDOCAINE", "modafinil": "ARMODAFINIL", "quazepam": "QUAZEPAM", "pilocarpine": "PILOCARPINE HYDROCHLORIDE",
                    "methylphenidate": "METHYLPHENIDATE", "nicotine": "NICOTINE", "sertraline": "SERTRALINE", "haloperidol": "HALOPERIDOL DECANOATE",
                    "propofol": "PROPOFOL", "temazepam": "TEMAZEPAM", "dihydroergotamine": "DIHYDROERGOTAMINE MESYLATE", "zolmitriptan": "ZOLMITRIPTAN",
                    "felbamate": "FELBAMATE", "chlorpromazine": "CHLORPROMAZINE", "morphine": "MORPHINE SULFATE", "oxazepam": "OXAZEPAM", "lorazepam": "LORAZEPAM"}.items():
    QUERIES[drug] = [f'openfda.generic_name.exact:"{exact}" AND _exists_:pharmacokinetics', f'openfda.generic_name.exact:"{exact}"']
OUT = HERE / "label_retry_extract.jsonl"
done = {json.loads(l)["drug"] for l in OUT.open()} if OUT.exists() else set()
reader = PublicPageReader(fs.RAW)
ALL = ("pharmacokinetics", "clinical_pharmacology", "pharmacogenomics", "drug_interactions", "precautions", "warnings", "warnings_and_cautions", "boxed_warning", "contraindications", "description")
with OUT.open("a") as out, fs.INDEX.open("a") as index:
    for drug, queries in QUERIES.items():
        if drug in done: continue
        row = {"drug": drug, "tried": []}
        best = None
        for q in queries:
            payload, rec = fs.read(reader, "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(q) + "&limit=5", index)
            row["tried"].append({"query": q, "status": rec.get("status_code"), "read": rec.get("read"), "sha256": rec.get("sha256")})
            for label in (payload or {}).get("results", []):
                generic = "; ".join(label.get("openfda", {}).get("generic_name", []))
                enz = fs.sentences(label, fs.ENZ, ALL)
                named = [s for s in enz if re.search(r"CYP\s?\d|UGT|MAO|esterase|oxidase|acetyl", s[1])]
                score = (not re.search(r"\band\b|,|/", generic, re.I), len(named))
                if best is None or score > best[0]:
                    best = (score, label, generic, enz, rec.get("sha256"))
            if best and best[0][1] > 0: break
        if best:
            _, label, generic, enz, sha = best
            row["label"] = {"set_id": label.get("set_id"), "effective_time": label.get("effective_time"), "generic_name": generic, "sha256": sha, "enzyme_sentences": enz}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(drug, bool(best), len(row.get("label", {}).get("enzyme_sentences", [])), flush=True)
