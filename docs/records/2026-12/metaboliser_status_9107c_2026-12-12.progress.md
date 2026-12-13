# Progress log: pass P7, decision 9.107 (c), 12 December 2026

Model: Fable 5.2 (claude-fable-5-2), named in the system prompt. Fresh attempt from the abstract brief only.
Wording: no medication and no adverse effect is named here; each is referred to by its row identifier.

- Step 0 (12 Dec 2026): read the abstract brief in full. Next: read row 9.107, `configs/drug_clearing_enzymes.csv`,
  P5's coverage file, the symptom crosswalk.

## STOP (12 December 2026)

Model changed off Fable mid-pass. The system prompt that opened this pass named Fable 5.2 (claude-fable-5-2); a
later system notice stated the model is now Opus 4.8 (claude-opus-4-8). This pass is research (reading CPIC,
PharmGKB and labels, and turning them into the status-for-genotype reading and the subgroup-outcome labels), which
CLAUDE.md "Models" restricts to Fable only: "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model." The abstract brief repeats this: stop and report on a fallback off
Fable.

No source was read and no finding was turned into a claim after the model change. The record file for (c) was not
written. Before the change I read only repository files already on disk (row 9.107, `configs/drug_clearing_enzymes.csv`,
and the sibling P5 record), which is orientation, not research output.

What a restarted Fable pass should know, so nothing is lost:
- Part 2 (the subgroup-outcome labels, "Q4 source the symptoms") has already been done by pass P5 and is on disk at
  `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` section 8 and its
  `clearing_enzyme_coverage_2026-12-08/subgroup_symptoms_q4.csv` (23 rows + vortioxetine). A restarted P7 should
  reconcile with that rather than re-source it; P5 section 8 already notes P7 is to be reconciled when P7's record
  exists.
- Part 1 (the methodological question of (c), whether metaboliser status may stand for a genotype) is the part with
  no record yet and is what a restarted Fable pass should do: CPIC diplotype-to-phenotype definition tables
  (`api.cpicpgx.org`, robots-permitted), a second source (PharmGKB clinical-annotation levels or the activity-score
  literature), read against how `configs/drug_clearing_enzymes.csv`'s subgroup column frames status (it names a
  phenotype, not an allele or diplotype), bringing the owner options (i)/(ii)/(iii) from the brief; rule nothing.

Returning status "stopped". Do not re-queue unchanged other than restarting on Fable.
