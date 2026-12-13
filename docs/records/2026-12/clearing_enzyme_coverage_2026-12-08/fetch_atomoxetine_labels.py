"""P5 pass tool (round 2): read further atomoxetine labels from openFDA (the brand and other generic set ids) to find the adult
poor-metaboliser adverse-reaction table that the label read in round 1 (set 0ab8d905...) did not carry in a usable form.
Pages go where fetch_sources.py puts them and are indexed in pages_index.tsv. Run with PYTHONPATH=. from the worktree root."""
import json, re, urllib.parse, importlib.util
from pathlib import Path
from experiments.read_public_page import PublicPageReader
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("fs", HERE / "fetch_sources.py"); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
reader = PublicPageReader(fs.RAW)
out = []
with fs.INDEX.open("a") as index:
    for q in ['openfda.brand_name:"STRATTERA"', 'openfda.generic_name:"atomoxetine" AND _exists_:adverse_reactions_table']:
        for skip in (0, 10):
            payload, rec = fs.read(reader, "https://api.fda.gov/drug/label.json?search=" + urllib.parse.quote(q) + f"&limit=10&skip={skip}", index)
            print(q, skip, rec.get("status_code"), rec.get("read"), rec.get("saved_as"), flush=True)
            for label in (payload or {}).get("results", []):
                ar = " ".join(label.get("adverse_reactions", []))
                tabs = label.get("adverse_reactions_table", [])
                out.append({"set_id": label.get("set_id"), "effective_time": label.get("effective_time"), "brand": label.get("openfda", {}).get("brand_name"),
                            "manufacturer": label.get("openfda", {}).get("manufacturer_name"), "sha256": rec.get("sha256"),
                            "adverse_reactions": ar, "adverse_reactions_table": tabs,
                            "use_in_specific_populations": " ".join(label.get("use_in_specific_populations", []))})
json.dump(out, open(HERE / "atomoxetine_labels_extract.json", "w"))
seen = set()
for o in out:
    if o["set_id"] in seen: continue
    seen.add(o["set_id"])
    pm_tabs = [i for i, t in enumerate(o["adverse_reactions_table"]) if re.search(r"PM|poor", t, re.I)]
    print(o["set_id"], o["effective_time"], o["brand"], o["manufacturer"], "tables", len(o["adverse_reactions_table"]), "with PM/poor:", pm_tabs)
