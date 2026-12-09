"""Rows B of the untrue sweep: apply the proposed replacements to scratch copies and check them.
Reads the worktree's files, writes nothing there."""
import json, re, hashlib, sys, pathlib
WT = pathlib.Path("/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208")
OUT = pathlib.Path(__file__).parent

R = [
 dict(file="docs/open_decisions.md", decision_id="9.162",
  old="the build's reading on Fable owed;",
  new="the build read on Fable on 8 December 2026 (`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md`), which rules nothing and puts six questions to the owner (its section 8);"),
 dict(file="docs/open_decisions.md", decision_id="9.162",
  old="tests 2 and 3 being sourced |",
  new="tests 2 and 3 being sourced, the records of the treatment-data passes G1 to G3 filed on 8 December 2026 (`docs/records/2026-12/treatment_data_posted_item_results_2026-12-07.md`, `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`, `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md`, and the Fable recheck of the G3 check's Opus part, `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`), none of which rules anything; their questions to the owner are gathered in section 11 of the G3 record |"),
 dict(file="docs/open_decisions.md", decision_id="9.166",
  old="the justification's counts reworded on 8 December 2026 (recounted on Opus) are owed a Fable check before they are relied on",
  new="the justification's counts reworded on 8 December 2026 (recounted on Opus) checked on Fable on 8 December 2026 (`docs/records/2026-12/decision_9166_recount_check_2026-12-08.md`), which reproduces every figure under the recount's matching rule, finds two points inexact (the parenthesis \"one gene matching differently\", and the 181 of the 232 the row leaves to be read as disagreements, of which 15 are and 166 are undetermined) and rules nothing; the owner's: which wording goes into the row, and what is done for gene nodes that GTEx holds under an older symbol (the record's questions 1 and 2)"),
]
STATUS = {
 "9.162": dict(cls="owner", reason="test 1's build of 7 December 2026 read on Fable (docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md) and the records of the treatment-data passes G1 to G3 filed on 8 December 2026 (their questions gathered in section 11 of docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md), none of them ruling anything; the owner's: the construct weighting and the opposition unit, with the reading's four other questions, and the treatment-data records' questions"),
 "9.166": dict(cls="session", reason="ruled 7 December 2026; built on item37b-ready, on main when that branch lands; the justification's counts reworded on 8 December 2026 (recounted on Opus) checked on Fable on 8 December 2026 (docs/records/2026-12/decision_9166_recount_check_2026-12-08.md: every figure reproduced, two points found inexact); open for the owner: which wording goes into the row, and gene nodes that GTEx holds under an older symbol (the record's questions 1 and 2)"),
}

INLINE_CODE = re.compile(r"`[^`]*`"); EXP = re.compile(r"\s\*\*\s"); PIPE = re.compile(r"(?<!\\)\|")
text = (WT / "docs/open_decisions.md").read_text(encoding="utf-8")
ok = True
for r in R:
    n = text.count(r["old"])
    print(r["decision_id"], "old occurs", n)
    if n != 1: ok = False
    text = text.replace(r["old"], r["new"])
for rid in ("9.162", "9.166"):
    rows = [l for l in text.splitlines() if re.match(rf"^\| (?:~~)?{re.escape(rid)}(?:~~)? \|", l)]
    assert len(rows) == 1
    row = rows[0]
    bold = EXP.sub(" ", INLINE_CODE.sub("x", row)).count("**")
    cells = len(PIPE.split(row.strip().strip("|")))
    print(rid, "len", len(row), "bold even", bold % 2 == 0, "cells", cells, "sha", hashlib.sha256(row.encode()).hexdigest())
    for p in re.findall(r"`(docs/records/[^`]+)`", row):
        if not (WT / p).exists(): print("MISSING", p); ok = False
    (OUT / f"row_{rid}_after.txt").write_text(row + "\n", encoding="utf-8")
for rid, s in STATUS.items():
    for p in re.findall(r"docs/records/\S+?\.md", s["reason"]):
        if not (WT / p).exists(): print("MISSING", p); ok = False
json.dump({"replacements": R, "status": STATUS}, open(OUT / "replacements.json", "w"), indent=1, ensure_ascii=False)
print("ALL OK" if ok else "PROBLEM")
