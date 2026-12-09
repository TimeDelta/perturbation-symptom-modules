"""Compare a fresh build of the three outputs with the committed files, in the current directory's tree."""
import sys
from pathlib import Path
sys.path.insert(0, ".")
from experiments.build_fine_symptom_crosswalk import build, DEFAULT_OBO, DEFAULT_SIDER_SIDE_EFFECTS
from mechanistic_pathway_learning.evidence.symptom_constructs import FINE_COLUMNS, IMPC_COLUMNS, FINE_CROSSWALK_PATH, IMPC_FINE_PATH, read_rows
fine_rows, assignments, impc_rows, extra_roots = build(DEFAULT_OBO, DEFAULT_SIDER_SIDE_EFFECTS)
fresh_fine = [{c: r.get(c, "") for c in FINE_COLUMNS} for r in fine_rows]
committed_fine = [{c: r.get(c, "") for c in FINE_COLUMNS} for r in read_rows(FINE_CROSSWALK_PATH)]
fresh_impc = [{c: r.get(c, "") for c in IMPC_COLUMNS} for r in impc_rows]
committed_impc = [{c: r.get(c, "") for c in IMPC_COLUMNS} for r in read_rows(IMPC_FINE_PATH)]
print("fine crosswalk equal:", fresh_fine == committed_fine)
print("impc fine crosswalk equal:", fresh_impc == committed_impc)
for fresh_row, committed_row in zip(fresh_impc, committed_impc):
    if fresh_row != committed_row:
        print("fresh    :", {k: fresh_row[k] for k in ("target_symptom", "relation", "mp_term_ids", "validity")})
        print("committed:", {k: committed_row[k] for k in ("target_symptom", "relation", "mp_term_ids", "validity")})
print("row counts fresh/committed:", len(fresh_impc), len(committed_impc))
