# Status-cell sweep of the open decisions (5 December 2026)

Draft for the session that applies corrections, and for the owner where marked. Engineering pass on Opus 5.5: only the
repository and its git history were read, at `origin/main` `f7daf230`; no source was read and nothing here rules or
interprets what the owner meant. No row of `docs/open_decisions.md` or entry of `configs/decision_status.json` is
edited by this pass. The working log is `docs/drafts/status_cell_sweep_2026-12-05.progress.md`.

**Scope.** Every unstruck row of `docs/open_decisions.md` whose entry in `configs/decision_status.json` has class
`session` (40) or `owner` (61): 101 rows. For each, every claim in the status cell (the last cell) and in the stored
reason that something is or is not built, run, measured, fetched, registered or read, checked against
`git log origin/main`, the files on `main` and `docs/generated/`. The decision cell was read where the status cell
refers to it. A claim about a build on a container's disk is checked against what the repository records of it
(chiefly `docs/data_layer_rebuild.md`), since the disk itself is not in the repository.

**Counts.** 101 rows checked. 21 claims in 21 rows no longer match `main`: 11 are contradicted by it (part A1) and 10
are true as worded but leave out a later build, run or draft that a reader acting on the row would need (part A2).
Eight of the 21 (in 9.159, 9.158, 9.35, 9.36, 9.28, 9.58, 9.134 and 9.51) also raise a question only the owner can
answer, mostly who the row waits on once the fact is corrected: six questions, part B; one further question for the
owner, on 4.12b and 8.3, comes from no stale claim. The other 80 rows hold;
they are listed at the end.

**How to read an entry.** Each entry gives the row id, the claim quoted, the evidence and a proposed wording. A
proposed wording replaces only the quoted words, by uniquely-anchored replacement (CLAUDE.md, "A long row is edited by
uniquely-anchored replacement"); the rest of the cell stands. Parts A1 and A2 only record what `main` holds, so the
session can apply them after review. Part B is for the owner. Where an entry has both kinds, the factual part is in A
and the question in B, cross-referenced.

## The two leads

### 9.159: "the rerun not built"

The cell means the rerun that was built and run on 2 and 3 December 2026; there is one rerun, not two.

- The cell's words entered at `50e06713` (2 December 2026, 16:13), before any rerun code existed. They survived the
  edits of 4 December (`84a9e320`, `36dbf01a`).
- Row (17) says "The rerun is built after the Fable pass on whether some real links are lost at any price (9.160)
  reports." That pass is `docs/records/2026-12/weak_links_2026-12-02.md`, filed at `5c1029ef` (2 December, 17:52).
  The rerun script `experiments/run_planted_head_checks_rerun.py` came after it, at `805aca1f` (2 December, 19:02),
  and its page is titled "Planted head checks, rerun (decisions 9.159 and 9.160)".
- The run: 347 fits at `71b482f6` (2 December); the full grid of 776 fits at `0e9b7b83` (3 December);
  `docs/generated/planted_head_checks_rerun.md` stamped 2026-12-03 at `384dbcf`. The Fable reading is
  `docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md` (`76b0470e`), with its faults fixed
  (`392ad24b`), layer 1 rerun (`24cd4679`, `bcb61b72`) and a dated addition (`08344812`). Row (18) itself says "The
  planted checks of 1 and 3 December used \|v\| as ruled then."

So the claim is stale (A1.1). Whether the reading settles the two questions the cell lists, so that the row now
waits on the owner rather than on a session, is B1.

### 4.12b and 8.3: the two-channel bottleneck of option (a)

**Verdict: neither 9.157 nor the forward_cone note retires 4.12b, and its "not built" is true; but item 37f (6), which
moves the bottleneck inside the loop, removes the premise 4.12b's design rests on, and no row says whether 4.12b is
still to be built. That is for the owner (B2).**

- **Not built: true.** `class_bottleneck` on `main` (`mechanistic_pathway_learning/models/linear_response_encoder.py`,
  l.1317) is the max-min over every route on the unsigned structure, applied once after the fixed point; the
  study sheet copy says the same (`docs/study_sheet.md` l.225: "per cell class, on the unsigned structure, applied
  after the loop (`class_bottleneck`), as built; item 37f (not built) moves it inside the loop").
- **9.157 does not change it.** 9.157 builds the root-finder "on the linear-response encoder as it stands". On the
  held branch `origin/root-finder-9157-wip` (head `7497271c`, 3 December 2026, not on `main`) the bottleneck is still
  taken after the solve and unsigned (`state * bottleneck.repeat_interleave(...)` after `propagation_steps_taken`).
- **`bae899ea` does not change it.** That commit moves the withdrawal of the registered `normalisation` rule
  (`forward_cone`) from the root-finder commit to the saturation commit, in items 37 and 40 (6). The limiting-step
  rule is a different rule.
- **Item 37f (6) does bear on it.** 37f registers, as a direction not yet built, "(6) the bottleneck and the pH ceiling
  inside the loop (the owner: "17. inside")" (`docs/preregistration.md` l.3009), and item 40 (6) keeps it: "37f (1)
  to (6) stand: ... and the bottleneck and pH ceiling inside the loop" (l.3883). So the limiting-step rule itself is
  still wanted by the current design. But 4.12's accepted fix and 4.12b's design are argued from the after-loop
  placement: 4.12 "the bottleneck is applied after the fixed point, so the settled sign at the target is known ...
  No nonlinearity enters the loop"; 4.12b "the bottleneck is applied **after** the loop, so the iteration count is
  unaffected entirely" and "the contraction is untouched". Inside the loop the settled sign is not known in advance,
  and the selection would be a nonlinearity inside the map.

So 4.12b's build is neither moot nor clearly wanted as written: it would apply to the encoder as built and as the
root-finder keeps it, until 37f (6) replaces that placement, and whether a signed selection carries into the in-loop
bottleneck is ruled nowhere on `main`. The status cells of 4.12b and 8.3 are factually right and omit this.

## A1. Claims contradicted by `main`

### A1.1. 9.159 (session)

- **Claim (status):** "the rerun not built; its planted worlds, its price comparison and two of its arms are set by
  9.160 (11) to (13) and (16)". **Reason:** "the planted-checks rerun, whose worlds and arms 9.160 (11) to (13) and
  (16) set; then the two questions it settles".
- **Evidence:** the lead above.
- **Proposed status wording:** "the rerun built on 2 December 2026 (`experiments/run_planted_head_checks_rerun.py`,
  `805aca1f`), its planted worlds, its price comparison and two of its arms set by 9.160 (11) to (13) and (16), and
  run on 2 and 3 December 2026 (776 fits, `docs/generated/planted_head_checks_rerun.md`); read on Fable on 3 December
  2026, with a dated addition after the layer-1 rerun
  (`docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md`)".
- **Proposed reason:** "the rerun is built, run and read (3 December 2026); the two questions it bears on, which value
  of a link counts and the form of a link, are open". Who they wait on: B1.

### A1.2. 9.35 (session)

- **Claim (status):** "ruled 24 November 2026, not built: the one-standard-error adversary".
- **Evidence:** `2a288514` (27 November 2026, "Unreviewed draft of 9.35's leakage ceiling, its calibration and the
  held-out draw it gates") added `mechanistic_pathway_learning/evaluation/leakage_ceiling.py`,
  `experiments/calibrate_leakage_ceiling.py`, `experiments/draw_held_out_set.py` and `tests/test_leakage_ceiling.py`,
  on top of the leakage-only adversary of 14 October (`816ad03d`). Its message: "Pushed unreviewed at the owner's
  request of 27 November 2026 ("Just merge and push everything. I'll review it later")"; "this commit ... encodes
  readings of 9.35 that the owner has not seen"; nine definitions are left to the caller as required arguments, two
  known defects are named, and "Nothing is run on real data and no held-out set is drawn". `91c7f0e7` (28 November)
  added the draw's M1 and M2 options and `experiments/diagnose_held_out_draw.py`; `c6ea5a0b` fixed the first named
  defect (9.111). The row does not mention any of this.
- **Proposed status wording:** "ruled 24 November 2026; built 27 November 2026 as an unreviewed draft, not run: the
  one-standard-error adversary (`2a288514`: `evaluation/leakage_ceiling.py`, `experiments/calibrate_leakage_ceiling.py`,
  `experiments/draw_held_out_set.py`; the draw's M1 and M2 options `91c7f0e7`), pushed at the owner's request before
  the owner read it, with its open definitions left as required arguments". The rest of the cell, including
  "Registering the rule is an amendment item, owed before the draw", stands. The reason stands. Whether the draft is
  the build of the ruling: B3.

### A1.3. 9.36 (session)

- **Claim (status):** "ruled 24 November 2026, not built: the k=2 reached-node channel enters the adversary of 9.35,
  with k as a sensitivity sweep". **Reason:** "ruled 24 Nov; built with 9.35's adversary".
- **Evidence:** `daef080a` (27 November 2026, "Build 9.36's reached-node channel into the leakage-only adversary, off
  by default"): the channel in `mechanistic_pathway_learning/evaluation/leakage_only_adversary.py`
  (`seen_reached_node_share`, `registered_channel_list`) and `--reached-node-hops` in
  `experiments/measure_leakage_only_adversary.py`, with tests; "which (held-out type, training type) pairs the
  channel covers ... and which edges the walk follows" left as required arguments; "Nothing is run on real data".
- **Proposed status wording:** "ruled 24 November 2026; built 27 November 2026, off by default and not run on any
  graph: the k=2 reached-node channel enters the adversary of 9.35, with k as a sensitivity sweep (`daef080a`; the
  type pairs it covers and the edges it walks are required arguments no ruling fixes)".
- **Proposed reason:** "ruled 24 Nov; built 27 Nov, off by default; measured with 9.35's adversary on the graph of the
  draw". Review of the draft: B3.

### A1.4. 9.22 (session)

- **Claim (status):** "The zero-coupling count was owed before anything was dropped and was not taken: ... and no
  record holds how many annotated receptors were left with no G-alpha edge". **Reason:** "the zero-coupling count
  after 9.23's filter".
- **Evidence:** `docs/records/2026-11/zero_coupling_receptors_2026-11-27.md` with its JSON (`44c1d32d`, 27 November
  2026; `experiments/measure_zero_coupling_receptors.py` at `c1f810e`). From the commit: "Of the 253 annotated
  receptors, 10 have a signed edge into a G alpha before 9.23's filter and none after it: 8 are left with no G-alpha
  edge and 2 (AGTR2, GRM4) with binds edges only." Taken on the filter's inputs, not on a graph, "to be retaken on
  the v5 rebuild and again after 9.99's pass".
- **Proposed status wording:** replace "and no record holds how many annotated receptors were left with no G-alpha
  edge" with "and the count was taken on 27 November 2026 on the filter's inputs, not on a graph
  (`docs/records/2026-11/zero_coupling_receptors_2026-11-27.md`): of 253 annotated receptors, 10 have a signed G-alpha
  edge before the filter and none after it; it is retaken on the v5 rebuild and after 9.99's pass".
- **Proposed reason:** "the zero-coupling count retaken on the v5 rebuild (taken on the filter's inputs on 27 Nov)".

### A1.5. 9.28 (session)

- **Claim (status):** "What remains is work rather than a decision: read the EPARs for the newer drugs that fail (a)
  or lack a Kp,uu, and report the excluded-but-plausible drugs as a named stratum". **Reason:** "the EPAR reading
  (Fable) and the excluded-but-plausible stratum".
- **Evidence:** `docs/records/2026-11/decision_9_28_epar_reading_2026-11-28.md` and its readings table (`264ff284`,
  28 November 2026): "Read on Fable on 28 November 2026, continued from the pass of 27 November 2026", one EMA
  assessment document for each of the 23 drugs of `configs/ema_assessment_reports.csv`, quote-checked, seven
  questions for the owner in its last section, and a proposed dated addition to this row that "waits for the owner's
  confirmation". No stratum is built: "excluded_but_plausible" appears nowhere on `main` but in
  `configs/decision_status.json`.
- **Proposed status wording:** replace "read the EPARs for the newer drugs that fail (a) or lack a Kp,uu, and report"
  with "report" and add before it: "the EPARs were read on Fable on 27 and 28 November 2026
  (`docs/records/2026-11/decision_9_28_epar_reading_2026-11-28.md`), whose questions are for the owner; still to
  build:".
- **Proposed reason:** "the excluded-but-plausible stratum; the questions of the EPAR reading of 28 Nov". Who the row
  waits on: B4.

### A1.6. 9.44 (session)

- **Claim (status):** "The 11 with labels may already be reachable by rebuilding the evidence table, which has not
  been rebuilt since the ruling - `drug_exposure_v4.csv` is dated 12 October and the rebuild of 15 October was the
  graphs stage".
- **Evidence:** `docs/data_layer_rebuild.md`, "The rebuild of 16 October 2026" (the v4 evidence tables built, their
  hashes given) and "The rebuild of 12 November 2026" ("every v5 table"; "every perturbation of
  `configs/atc_code_supplements.csv` (15) and `configs/curated_drug_targets.csv` (11) and all three identity splits
  reach the table"). No record gives how many of the 11 label-carrying drugs of
  `configs/psychiatric_drug_additions_v4_draft.csv` the rebuilt tables admit, which is what the reason owes.
- **Proposed status wording:** after "was the graphs stage" insert "(so on 15 October 2026; the evidence tables were
  rebuilt on 16 October 2026 for v4 and on 12 November 2026 for v5, `docs/data_layer_rebuild.md`, and how many of the
  11 they admit is not recorded)". The reason stands.

### A1.7. 9.51 (session)

- **Claim (status):** "the rebuild". **Reason:** "the rebuild". The row's own open item: "The audits run on the
  rebuilt v4 tables once the rebuild finishes; their findings are the next entries".
- **Evidence:** `a7e46dfd` (16 October 2026, "Record the rebuild of 16 October: the built base graph, the hashes and
  what the audits found"); `docs/generated/physiology_audit.md` stamped 2026-10-17 at `4642a07` from
  `graph_full_neuronal_split_binders_drugs_v4` and `evidence_full_v4`; `docs/generated/technology_audit.md` stamped
  2026-10-16. Their findings are rows 9.52 onward. Neither page has been regenerated on a later build.
- **Proposed status wording:** "the audits ran on the rebuilt v4 tables on 16 and 17 October 2026 (`a7e46dfd`;
  `docs/generated/physiology_audit.md`, `docs/generated/technology_audit.md`), their findings in 9.52 onward; neither
  has run on a later build". The reason, and whether anything is still owed: B7.

### A1.8. 9.134 (session)

- **Claim (status):** "the rule binds from the draw of 1.1 and is owed a place in the sourcing scripts". **Reason:**
  "the rule's place in the sourcing scripts".
- **Evidence:** `f96d985e` (28 November 2026, "Unreviewed draft of decision 9.134's sourcing sampler, drawing item 38
  (g)'s read sample from the training portion"): `mechanistic_pathway_learning/evaluation/sourcing_sample.py`,
  `experiments/draw_sourcing_sample.py`, `tests/test_sourcing_sample.py`. "Nothing is run on real data, no real
  held-out set is read and no sample is drawn. The owner has not reviewed it." Its open definitions (seed, quota unit,
  stratum and era readings, order of draws) are required flags. It serves item 38 (g)'s sample only.
- **Proposed status wording:** "the rule binds from the draw of 1.1; its place in the sourcing scripts for item 38
  (g)'s read sample is built as an unreviewed draft (`f96d985e`, 28 November 2026), not run; a later sampling pass
  has none yet".
- **Proposed reason:** "the owner's review of the sampler draft; a place for any later sampling pass". B6.

### A1.9. 9.156 (owner)

- **Claim (status):** "**Owed**: the Fable recheck named in the row, and entries in `docs/references.bib` for the
  papers the owner keeps, built on Fable".
- **Evidence:** the row's own decision cell: "**Fable recheck (28 November 2026)**: the twelve PubMed records were
  re-fetched through the connector and every quotation ... is in the record as fetched", with five corrections made in
  place (`ca855f79`). The 19 entries were built on Fable the same day and are held as
  `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md` (`0710d866`): "which of the 19 below are added is the owner's to
  say; once the owner names them, each is copied into `docs/references.bib` as it stands".
- **Proposed status wording:** "**Done 28 November 2026**: the Fable recheck named in the row, and the 19 entries
  built on Fable, held in `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md`. **Owed once the owner names the papers
  kept**: copying their entries into `docs/references.bib`". The class stays owner.

### A1.10. 9.158 (owner)

- **Claim (status):** "open: ... the planted checks of (16) and (18), rerun under 9.159".
- **Evidence:** as A1.1: the rerun under 9.159 ran on 2 and 3 December 2026 and was read on Fable on 3 December.
- **Proposed status wording:** "the planted checks of (16) and (18), rerun under 9.159 on 2 and 3 December 2026 and
  read on Fable (`docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md`)". Whether the item stays open:
  B1.

### A1.11. 9.122 (owner)

- **Claim (status):** "20 Nov: to become part of the registered model by an amendment of its own (drafted, not
  registered)". The decision cell: "The amendment is drafted for the owner to read".
- **Evidence:** no such draft is on `main`. Searched: `docs/drafts/` (no file names 9.122's amendment; the one
  mention of 9.122 is in `docs/drafts/code_review_findings_for_the_owner_2026-11-28.md`);
  `docs/item37_rulings_draft_2026-11-13.md` (one mention, l.1246, a reference to "decision 9.122's amendment");
  `docs/preregistration.md` (l.3145, the same reference); `git log --all` for a commit naming it (`fd650197` records
  that it "is drafted" and changes only the row and `configs/study_sheet_diagrams.json`). The triage of 24 November
  2026 lists it as something to "Read and accept" without naming a file. This is an absence after these searches,
  not proof that no draft exists anywhere.
- **Proposed correction:** if a session holds the draft, commit it to `docs/drafts/` and name it in the cell;
  otherwise replace "(drafted, not registered)" with "(not registered; no draft is in the repository)".

## A2. Claims true as worded that leave out a later build, run or draft

### A2.1. 9.58 (session)

- **Claim (status):** "owed by a session before v0.5: the amendment of the registered symptom list (no item of
  `docs/preregistration.md` registers the fine list yet)". **Reason:** "the amendment of the registered symptom list,
  and the literature cache per construct".
- **Evidence:** `docs/drafts/amendment_fine_symptom_list_draft.md`, "Draft amendment item 41: the fine symptom list
  (for the owner; not registered)", added 27 November 2026 in `44629815`; "registering it waits for the owner to
  confirm those readings". 9.154's cell cites it. The literature cache per construct: no commit after `e9037887` (16
  October, which re-keys the table to namesake constructs).
- **Proposed status wording:** after "registers the fine list yet" insert "; drafted 27 November 2026 as draft
  amendment item 41, `docs/drafts/amendment_fine_symptom_list_draft.md`, which waits for the owner to confirm its
  readings". Who the row waits on: B5.

### A2.2. 9.153 (session)

- **Claim (status):** "owed before the build: the pilot of item 40 (7), which proposes the tolerance and the time
  budget for the owner". **Reason:** "the pilot of item 40 (7), then the build with 37f".
- **Evidence:** `docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md` and its JSON (`d6375726`, 27 November 2026;
  `experiments/run_exposure_ramp_pilot.py` at `f5bf64f`): the planted-network half of the pilot, with six results
  "Not as written, recorded and not decided" (among them: Anderson mixing did not make the fold jump, the fallback
  did; at every oscillating level it converged on the unstable equilibrium; the onset of oscillation depends on the
  relaxation's step). "No tolerance or time budget is proposed, no confirmatory-graph timing is taken."
- **Proposed status wording:** after "owed before the build:" insert "the pilot of item 40 (7), whose planted-network
  half ran on 27 November 2026 (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md`, six results not as item 40
  writes them), and whose timing on the confirmatory graph" and continue "proposes the tolerance and the time budget
  for the owner". Reason: "the timing half of item 40 (7)'s pilot, then the build with 37f".

### A2.3. 9.157 (session)

- **Claim (status):** "not built; owed with the build: the amendment of item 7 and the settle tolerance, proposed to
  the owner". True of `main`: no `mechanistic_pathway_learning/models/root_finder.py` or
  `tests/test_linear_response_root_finder.py` there.
- **Evidence:** the build is on the unmerged branch `origin/root-finder-9157-wip` (head `7497271c`, 3 December 2026):
  `ebf4db96` "Decision 9.157: the linear-response encoder's fixed point is found by a root-finder", `b0a7d963` "the
  draft of item 7's amendment and the settle tolerance, registered" (`docs/drafts/root_finder_registration_draft.md`
  on that branch), and review fixes F1 to F9 (`2133660a`, `669cd276`, `7497271c`). Nothing on `main` names the branch
  or says why it is held.
- **Proposed status wording:** "not built on `main`; built on 2 and 3 December 2026 on the unmerged branch
  `root-finder-9157-wip`, held [reason to be stated by the session that holds it]; owed with the build: ...". The
  bracketed reason is not in the repository and is not supplied here.

### A2.4. 4.1 (session)

- **Claim (status):** "amendment item 37d (registered 23 November 2026, not built) changes the pool edges that feed
  `VM_c`".
- **Evidence:** 37d's own text: the pool edges "are coded in the `pores_and_clamped_pools` build alone, so no
  committed graph carries them" (`docs/preregistration.md` l.2931ff.; decision 9.129, `membrane_potential.py`
  l.241-254); its two permeability ratios were set on 27 November 2026 (`2c3696d1`); the magnesium block has no code.
  The registered build is still `computed_from_the_pools` (`configs/registered_rules.json`).
- **Proposed status wording:** replace "(registered 23 November 2026, not built)" with "(registered 23 November 2026;
  its pool edges coded in the `pores_and_clamped_pools` build alone, which the registered build does not use until
  9.112's switch, its two ratios set on 27 November 2026, its magnesium block not built)".

### A2.5. 9.47 (session)

- **Claim (status):** "the pins should be rechecked against the rebuilt table rather than trusted". **Reason:** "the
  pinned name defects rechecked against the rebuilt table".
- **Evidence:** `d829e13d` (16 October 2026) rebuilt `drug_names.csv` from the registered v4 set (222 drugs) and made
  the dronabinol and etonogestrel pins apply only where the table holds them, the two being outside the v4 set
  (`tests/test_drug_name_resolution.py` l.42-50). No recheck on the v5 tables of 12 November 2026 is recorded.
- **Proposed status wording:** append "(16 October 2026: the table was rebuilt from the v4 set and the two pins
  outside it apply only where a table holds them, `d829e13d`; no recheck on the v5 tables of 12 November 2026 is
  recorded)".

### A2.6. 9.88 (owner)

- **Claim (status, last sentence):** "the rebuild of 4 and 5 November 2026 then built
  `graph_full_neuronal_split_binders_drugs_v5` on the regenerated table (9.106), and no other variant's rerun is
  recorded here".
- **Evidence:** `docs/data_layer_rebuild.md`, "The rebuild of 12 November 2026": `graph_full_neuronal` "and every
  variant below it" rebuilt on `452cadb0`, after the regenerated table was committed (`41598f41`, 4 November).
- **Proposed status wording:** append "; the rebuild of 12 November 2026 rebuilt `graph_full_neuronal` and every
  variant below it on that table (`docs/data_layer_rebuild.md`)".

### A2.7. 9.106 (owner)

- **Claim (status, addition of 5 November):** the 4 November rebuild "built `graph_full_neuronal_split_binders_drugs_v5`
  ... 49,834 nodes and 275,006 edges ... so it is rebuilt from `graph_full_neuronal` when 9.112 is built".
- **Evidence:** the same section of `docs/data_layer_rebuild.md`: rebuilt on 12 November 2026, 49,864 nodes and
  275,194 edges, still with `--membrane-potential computed_from_the_pools`.
- **Proposed status wording:** append "**Added [date]:** rebuilt on 12 November 2026 (49,864 nodes, 275,194 edges,
  still the pools build; `docs/data_layer_rebuild.md`), so the counts above are of the 4 November build."

### A2.8. 9.107 (owner)

- **Claim (status):** "the rebuild of 4 November 2026 has since built a v5 graph, and these counts have not been read
  on it".
- **Evidence:** as A2.7.
- **Proposed status wording:** "the rebuilds of 4 and 12 November 2026 have since built a v5 graph, and these counts
  have not been read on either".

### A2.9. 9.117 (owner)

- **Claim (status):** "group (i) wired 8 Nov and group (ii) built 9 Nov, both entering at the batched rebuild".
- **Evidence:** "the batched rebuild" is 1.2's rebuild from scratch, still owed (triage of 24 November 2026, l.44-45).
  But the wiring already reached the v5 tables at the rebuild of 12 November 2026 (`docs/data_layer_rebuild.md`
  l.337 and l.399-407): every perturbation of `configs/atc_code_supplements.csv` (15) and
  `configs/curated_drug_targets.csv` (11) and all three identity splits reach the table; six of the seven curated-label
  drugs arrive, tianeptine's rows being dropped for want of a mechanism target, as the row's own dry run foresaw.
- **Proposed status wording:** "group (i) wired 8 Nov and group (ii) built 9 Nov, both in the v5 tables built on 12
  November 2026 (tianeptine's curated rows dropped, as the dry run found) and entering the confirmatory tables at the
  batched rebuild".

### A2.10. 9.121 (owner)

- **Claim (status):** "A1 to A5, C3, C4 and C5 wired 8 Nov, enter at the batched rebuild".
- **Evidence:** as A2.9 ("Of the 9.117 and 9.121 wiring, every perturbation ... reach[es] the table, and both
  exclusions stay out").
- **Proposed status wording:** "A1 to A5, C3, C4 and C5 wired 8 Nov, in the v5 tables built on 12 November 2026 and
  entering the confirmatory tables at the batched rebuild".

## B. For the owner

These need what the owner meant, or change who a row waits on. Nothing here is proposed as a ruling.

- **B1. 9.159 and 9.158: does the rerun's reading leave the two questions with the owner?** With the rerun built,
  run and read (A1.1, A1.10), 9.159's open items (which value of a link counts, under (16); the form of a link, under
  (17), on which the owner stated a preference on 4 December) and 9.158's "planted checks ... rerun under 9.159" are
  either the owner's to decide on the reading, or wait on a further run. The reading says the two values give the same
  open set in 310 of 324 fits, that the run has one delayed schedule only, and that the gate and the strength were not
  saved apart. Whether 9.159 moves from `session` to `owner` follows from the answer.
- **B2. 4.12b and 8.3: is the signed bottleneck still to be built?** The lead above. The options as the repository
  frames them, none chosen here: build 4.12b's two-channel design on the encoder as it stands (and as the root-finder
  keeps it) until 37f (6) is built; or carry the settled-sign selection into the in-loop bottleneck of 37f (6), which
  is a different design with a nonlinearity inside the map; or record that 37f (6) supersedes 4.12b's placement. The
  two rows would then say which.
- **B3. 9.35 and 9.36: do the drafts of 27 November stand as the build of the rulings?** Both were pushed at the
  owner's request before the owner read them, and `2a288514` says it "encodes readings of 9.35 that the owner has not
  seen"; nine definitions (9.35) and two (9.36) are left open as required arguments. Whether the rows say "built" or
  "drafted" once reviewed is the owner's review.
- **B4. 9.28: the reading's questions.** The EPAR record ends with seven questions for the owner, among them whether
  dextromethorphan's sentence admits it under part (a), whether PET occupancy or a total brain-to-plasma ratio is
  recorded against part (c) for the stratum, and a proposed dated addition to this row awaiting confirmation. With
  the reading done, the row may wait on the owner before the stratum is built.
- **B5. 9.58: the draft amendment.** The draft "rests on my reading of the owner's rulings in several places", so
  registering it waits for the owner's confirmation; the row then waits on the owner before the session's
  registration.
- **B6. 9.134: the sampler draft.** Unreviewed; its open definitions are the owner's or a ruling's.
- **B7. 9.51: is anything still owed?** The audits the row waited on ran on the rebuilt v4 tables in October and their
  findings became 9.52 onward. If a rerun of the audits on a later build is owed, the cell should say so; if not, the
  row may be a record (`record` class). The cell does not say which was meant.

## Noticed outside the status cells, not counted

- 9.132's decision cell: "**Nothing of it is built.**" (23 November 2026). `2c3696d1` (27 November) built 37d's two
  ratios and 37a's ruled member removals.
- 9.36's addition of 8 November 2026: "(neither is built, and the draw script reads only targets, disease clusters
  and labels today)". Both are now drafted (A1.2, A1.3), and `experiments/draw_held_out_set.py` reads the reached-node
  statistic when given it.

## Rows that hold

Every claim checked in these 80 rows matches `main` at `f7daf230`; the working log gives the check for each.

1.1, 1.2, 4.3, 4.12b, 5.2, 6.1, 8.1, 8.3, 8.5, 8.8, 8.10, 9.14, 9.17, 9.20, 9.31, 9.39, 9.40, 9.41, 9.42, 9.48, 9.50,
9.52, 9.53, 9.54, 9.55, 9.59, 9.61, 9.62, 9.63, 9.64, 9.65, 9.68, 9.69, 9.70, 9.72, 9.73, 9.75, 9.76, 9.80, 9.81, 9.85,
9.90, 9.91, 9.92, 9.93, 9.94, 9.96, 9.97, 9.98, 9.99, 9.100, 9.102, 9.104, 9.108, 9.110, 9.111, 9.112, 9.113, 9.114,
9.118, 9.119, 9.123, 9.124, 9.125, 9.127, 9.128, 9.131, 9.132, 9.135, 9.136, 9.137, 9.139, 9.150, 9.151, 9.152, 9.154,
9.155, 9.160, 9.161, 9.162.

4.12b and 8.3 hold as facts; their omission is B2. 6.1's "not sent" can only be checked outside the repository.
