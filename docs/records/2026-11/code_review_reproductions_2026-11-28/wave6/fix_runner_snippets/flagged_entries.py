"""Print the study-sheet registry entries that depict experiments/run_main_model_batch.py."""
import json

registry = json.load(open("configs/study_sheet_diagrams.json"))
print(registry["_what_this_is"])
print(registry["doc"])
for section in ("diagrams", "records", "passages"):
    entries = registry[section]
    items = entries.items() if isinstance(entries, dict) else enumerate(entries)
    for key, entry in items:
        if "run_main_model_batch" in json.dumps(entry):
            print("==", section, key)
            print(json.dumps({name: value for name, value in entry.items() if name != "fingerprints"}, indent=1)[:2500])
