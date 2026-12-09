# usage: python3 -I add.py < entries (one JSON object per line, short keys allowed)
import json, sys
out = "/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/sort_batch2.entries.jsonl"
keys = ["path","line","work","doi","pmid","kind","current_state","state_class","second_source_recorded","kind_of_file"]
n = 0
with open(out, "a", encoding="utf-8") as fh:
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        e = json.loads(line)
        e.setdefault("pmid", ""); e.setdefault("second_source_recorded", ""); e.setdefault("kind_of_file", "dated_record")
        e["doi"] = e.get("doi","").lower()
        assert e["kind"] in ("published_work","dataset_or_database","web_page_or_other"), e
        assert e["state_class"] in ("unverified","tdm_only_recorded","no_crossref_licence_recorded","pending_or_owed","verified_already","not_about_this_work"), e
        fh.write(json.dumps({k: e[k] for k in keys}, ensure_ascii=False) + "\n"); n += 1
print("added", n)
