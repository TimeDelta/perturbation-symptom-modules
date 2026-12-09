"""F5 verification: every coarse IMPC row whose MP-name stems tie between two or more fine constructs (no override)."""
from mechanistic_pathway_learning.evidence.symptom_constructs import (COARSE_CROSSWALK_PATH, EXTRA_ROOTS_PATH, IMPC_COARSE_PATH, TERM_OVERRIDES_PATH,
                                                                      fine_constructs_of, read_extra_roots, read_rows, read_term_overrides, stems, with_extra_roots)
coarse = with_extra_roots(read_rows(COARSE_CROSSWALK_PATH), read_extra_roots(EXTRA_ROOTS_PATH))
overrides = read_term_overrides(TERM_OVERRIDES_PATH)
constructs_by_coarse = {row["target_symptom"]: fine_constructs_of(row) for row in coarse}
for impc_row in read_rows(IMPC_COARSE_PATH):
    constructs = constructs_by_coarse[impc_row["target_symptom"]]
    if len(constructs) == 1:
        continue
    mp_term_ids = [term_id.strip().lower() for term_id in impc_row.get("mp_term_ids", "").split(";") if term_id.strip()]
    if any(term_id in overrides for term_id in mp_term_ids):
        continue
    term_stems = stems(impc_row.get("mp_term_names", ""))
    overlaps = {construct.name: len(term_stems & stems(construct.hpo_name)) for construct in constructs}
    best = max(overlaps.values())
    winners = [name for name, overlap in overlaps.items() if overlap == best and best > 0]
    print(impc_row["target_symptom"], impc_row["relation"], repr(impc_row.get("mp_term_names", ""))[:60], impc_row.get("validity"), "->", winners if winners else "namesake (no overlap)",
          "TIE" if len(winners) > 1 else "")
