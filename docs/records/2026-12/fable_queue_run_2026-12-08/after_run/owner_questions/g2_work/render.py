"""Append one chunk of owner-question entries to g2.md and keep a combined JSON list (g2_entries.json)."""
import importlib.util
import json
import os
import sys

OUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(OUT_DIR, "g2.md")
JS = os.path.join(OUT_DIR, "g2_work", "g2_entries.json")
RECORD = "item21_9151_transmitter_calcium_changes_2026-12-08"
FIELDS = ["record", "label", "location", "question_verbatim", "context", "record_recommendation", "options",
          "blocks", "blocks_v5_rebuild", "superseded_or_answered"]
ALLOWED = {"yes, stated", "yes, by the decision it blocks", "no", "not stated"}


def load(path):
    spec = importlib.util.spec_from_file_location("chunk", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ENTRIES


def clean(e):
    out = {"record": RECORD}
    for k in FIELDS[1:]:
        v = e[k]
        out[k] = [s.strip() for s in v] if isinstance(v, list) else v.strip()
    assert out["blocks_v5_rebuild"] in ALLOWED, out["label"]
    return out


def main(chunk_path):
    entries = [clean(e) for e in load(chunk_path)]
    allq = json.load(open(JS)) if os.path.exists(JS) else []
    allq.extend(entries)
    json.dump(allq, open(JS, "w"), indent=1, ensure_ascii=False)
    with open(MD, "a") as fh:
        for e in entries:
            fh.write(f"\n### {e['label']}\n\n")
            fh.write(f"- **record:** {e['record']}\n")
            fh.write(f"- **location:** {e['location']}\n")
            fh.write(f"- **question (verbatim):** {e['question_verbatim']}\n")
            fh.write(f"- **context:** {e['context']}\n")
            fh.write(f"- **record's recommendation:** {e['record_recommendation'] or '(none)'}\n")
            if e["options"]:
                fh.write("- **options:**\n")
                for o in e["options"]:
                    fh.write(f"  - {o}\n")
            else:
                fh.write("- **options:** (none given)\n")
            fh.write(f"- **blocks:** {e['blocks']}\n")
            fh.write(f"- **blocks the v5 rebuild:** {e['blocks_v5_rebuild']}\n")
            fh.write(f"- **superseded or answered:** {e['superseded_or_answered'] or '(no)'}\n")
    print(len(entries), "entries appended;", len(allq), "in all")


if __name__ == "__main__":
    main(sys.argv[1])
