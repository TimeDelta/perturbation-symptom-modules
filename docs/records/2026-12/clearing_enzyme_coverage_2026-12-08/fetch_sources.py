"""P5 pass tool: fetch, through experiments/read_public_page.py's reader (robots rule and its limits kept), for each of the
222 study medications of configs/drug_administration_routes_v4.csv: (1) openFDA's labels for the generic name, (2) ChEMBL's
molecule record and its metabolism rows. Writes the raw pages outside the repository (they are large and refetchable) and an
index plus extracted sentences beside the record. Resumable: a medication already in the extract file is skipped.
Run from the worktree root: PYTHONPATH=. python docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/fetch_sources.py
"""
import csv, json, re, sys, time, urllib.parse
from pathlib import Path
from experiments.read_public_page import PublicPageReader

HERE = Path(__file__).parent
RAW = Path("/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_2026-12-08_p5")
RAW.mkdir(parents=True, exist_ok=True)
OUT = HERE / "label_and_chembl_extract.jsonl"
INDEX = HERE / "pages_index.tsv"
OPENFDA_NAME = {"Lu": "vortioxetine", "deprenyl": "selegiline", "dothiepin": "dosulepin", "hydroxybutyrate": "sodium oxybate",
                "retigabine": "ezogabine", "valproate": "valproic acid", "propoxyphene": "propoxyphene",
                "scopolamine": "scopolamine", "Lumateperone": "lumateperone"}
CHEMBL_NAME = {"Lu": "VORTIOXETINE", "deprenyl": "SELEGILINE", "dothiepin": "DOTHIEPIN", "hydroxybutyrate": "SODIUM OXYBATE",
               "retigabine": "EZOGABINE", "valproate": "VALPROIC ACID", "aspirin": "ASPIRIN", "propoxyphene": "DEXTROPROPOXYPHENE"}
ENZ = re.compile(r"CYP\s?-?\d|P-?450|cytochrome|UGT|glucuronid|acetylat|NAT2|\bMAO|monoamine oxidase|esteras|aldehyde oxidase|"
                 r"\bFMO|flavin|sulfat|sulfotransfer|\bCOMT|catechol|carbonyl reductase|aldo-keto|\bAKR|epoxide hydrolase|"
                 r"excreted unchanged|unchanged in (the )?urine|not (appreciably |extensively |significantly )?metaboli|"
                 r"renal(ly)? excret|hydroly[sz]", re.I)
PM = re.compile(r"poor metaboli[sz]|slow acetylat|extensive metaboli[sz]|ultra-?rapid|intermediate metaboli|genotype|polymorphi", re.I)
SPLIT = re.compile(r"(?<=[.;])\s+(?=[A-Z(\[])")
PK_SECTIONS = ("pharmacokinetics", "clinical_pharmacology", "pharmacogenomics", "drug_interactions",
               "use_in_specific_populations", "dosage_and_administration", "warnings_and_cautions", "warnings",
               "precautions", "clinical_pharmacology_table", "adverse_reactions")

def sentences(label, pattern, sections):
    kept, seen = [], set()
    for section in sections:
        for text in label.get(section, []) or []:
            for s in SPLIT.split(text):
                s = " ".join(s.split())
                if pattern.search(s) and 20 < len(s) < 900 and s not in seen:
                    seen.add(s); kept.append([section, s])
    return kept

def read(reader, address, index):
    for wait in (0, 20, 60, 180):
        if wait: time.sleep(wait)
        rec = reader.read(address); rec.pop("text", None)
        if rec.get("read") or not rec.get("transient"):
            break
    index.write("\t".join(str(rec.get(k, "")) for k in ("address", "read", "requested_at", "status_code", "sha256", "saved_as", "reason")) + "\n"); index.flush()
    if rec.get("read"):
        return json.loads(Path(rec["saved_as"]).read_text()), rec
    return None, rec

def main():
    done = set()
    if OUT.exists():
        done = {json.loads(l)["drug"] for l in OUT.open()}
    rows = list(csv.DictReader(open("configs/drug_administration_routes_v4.csv")))
    reader = PublicPageReader(RAW)
    with OUT.open("a") as out, INDEX.open("a") as index:
        for row in rows:
            drug = row["drug"]
            if drug in done: continue
            result = {"drug": drug, "perturbation_id": row["perturbation_id"]}
            name = OPENFDA_NAME.get(drug, drug)
            q = urllib.parse.quote(f'openfda.generic_name:"{name}" AND _exists_:clinical_pharmacology')
            payload, rec = read(reader, f"https://api.fda.gov/drug/label.json?search={q}&limit=4", index)
            result["openfda"] = {"address": rec.get("address"), "status": rec.get("status_code"), "sha256": rec.get("sha256"), "read": rec.get("read"), "reason": rec.get("reason")}
            best = None
            for label in (payload or {}).get("results", []):
                generic = "; ".join(label.get("openfda", {}).get("generic_name", []))
                combo = bool(re.search(r"\band\b|,|/", generic, re.I))
                enz = sentences(label, ENZ, ("pharmacokinetics", "clinical_pharmacology", "pharmacogenomics", "drug_interactions"))
                score = (not combo, len(enz))
                if best is None or score > best[0]:
                    best = (score, label, generic, enz)
            if best:
                _, label, generic, enz = best
                result["label"] = {"set_id": label.get("set_id"), "effective_time": label.get("effective_time"), "generic_name": generic,
                                   "brand": "; ".join(label.get("openfda", {}).get("brand_name", [])),
                                   "enzyme_sentences": enz, "pm_sentences": sentences(label, PM, PK_SECTIONS)}
            cname = CHEMBL_NAME.get(drug, drug).upper()
            payload, rec = read(reader, "https://www.ebi.ac.uk/chembl/api/data/molecule.json?pref_name__iexact=" + urllib.parse.quote(cname) + "&only=molecule_chembl_id,pref_name,molecule_hierarchy", index)
            mols = (payload or {}).get("molecules", [])
            result["chembl"] = {"query": cname, "molecules": [m.get("molecule_chembl_id") for m in mols], "rows": []}
            ids = set()
            for m in mols:
                ids.add(m["molecule_chembl_id"])
                parent = (m.get("molecule_hierarchy") or {}).get("parent_chembl_id")
                if parent: ids.add(parent)
            for cid in sorted(ids):
                payload, rec = read(reader, f"https://www.ebi.ac.uk/chembl/api/data/metabolism.json?drug_chembl_id={cid}&limit=200", index)
                for m in (payload or {}).get("metabolisms", []):
                    result["chembl"]["rows"].append({"drug_chembl_id": cid, "substrate": m.get("substrate_name"), "metabolite": m.get("metabolite_name"),
                        "enzyme": m.get("enzyme_name"), "target": m.get("target_chembl_id"), "conversion": m.get("met_conversion"),
                        "comment": m.get("met_comment"), "organism": m.get("organism"),
                        "refs": [f"{r.get('ref_type')}:{r.get('ref_id')}" for r in m.get("metabolism_refs", [])], "sha256": rec.get("sha256")})
            out.write(json.dumps(result) + "\n"); out.flush()
            print(drug, "label" in result, len(result.get("label", {}).get("enzyme_sentences", [])), len(result["chembl"]["rows"]), flush=True)

if __name__ == "__main__":
    sys.exit(main())
