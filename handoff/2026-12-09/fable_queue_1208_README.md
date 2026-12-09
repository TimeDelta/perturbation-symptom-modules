# Fable research queue for the v5 rebuild (written 7 December 2026, late evening)

The v5 rebuild waits on the research passes below. They are written so each can start the moment Fable is available,
without further briefing. The owner expects Fable back "some time tomorrow" (8 December 2026) after a full reset; the
API's own hard limit is 12 December 2026, 15:00 UTC. **The rebuild waits for the passes** (the owner, 7 December 2026,
answer 15: "the rebuild waits til then"; answer 9: "my rulings" — it waits for each pass and for the owner's rulings
on what the pass proposes). The trigger `trig_01VCS3txigoyiBKpCKUK8dXK` fires 2026-12-08T15:00Z into this session: it
checks Fable with a one-line agent call (no research) and, if Fable is available, starts the passes in this README's
order; if not, it tells the owner in one line and waits.

Each pass is **Fable only** (if the session is not on Fable or falls back off it, stop and report; do not finish on
another model — this is research under CLAUDE.md, "Models"). Each keeps a progress log from its first step and writes
its record as it goes (CLAUDE.md, "Research passes keep their work on disk"). Each verifies every source's licence,
takes two sources for manual curation where possible, treats a failed source as not a finished search, keeps the
robots rule and its exceptions, and never writes the word that names a therapeutic compound in prose. No pass rules a
decision itself: it proposes and brings to the owner (except P3, which the owner ruled is built directly — see its
brief).

## The passes the rebuild waits on (full briefs in this folder)

Each line says whether that pass holds the rebuild or only feeds the graph it builds.

- **P1** — `P1_mar11311_calcium_channels.md`. MAR11311 (sheet question 12): its 15 v2.1.1 genes against amendment
  item 37a, upstream pull request 1033 (and the records' disagreement over which PR added TRPV5 and TRPV6), its
  reversibility and how it would be oriented, and whether its genes double-count the 13 already on the 6 December pore
  list; and question 27 folded in (do TRPV5 or TRPV6 meet 37a (v)'s test, "a pass shows one of them on a central cell
  class"). Both questions are **still the owner's** (the Part C "c12 option c" reading is uncommitted). The rebuild
  stops at MAR11311 (a reversible pore) once the 9.112 switch and the v2.1.1 pin both land, so this gates it.
- **P2** — `P2_9151_transmitter_calcium_changes.md`. The changed transmitter or calcium reactions of 9.151 step (3)
  (sheet question 33 / E.md U1), read one by one, each proposed for the corrections table; the owner rules each before
  the rebuild (answer 9, "my rulings"). "Transmitter" = `NEVER_CURRENCY_NAMES` (27 names); "calcium" = the ions of the
  electrical layer, Na+, K+, Cl- and Ca2+ (`IONS_WITH_A_CONDUCTANCE_TERM`), confirmed by the owner (answer 10), so the
  list runs well past 28 — the pass re-lists the set from the two model files (the 24 November sweep's filter missed
  GABA's four reactions). **Enlarged on 8 December 2026 by two owner rulings** (`../questions1207/owner_answers_1208.md`):
  question 33 (ii) is ruled "yes. All 155", so the pass also adjudicates **all 155 reactions upstream removed** one by
  one (a sensible order, transmitter/ion nodes and routes to labelled nodes first), and question 29's **three shared
  calcium-store steps are merged into one node each** drawing on both sources (SERCA into the ER, SPCA into the Golgi,
  ER release; this pass proposes the merged equation, gene list and where TMCO1 goes). MAR11311 is pointed to P1, the
  Golgi pair to P6, neither read twice.
- **P3** — `P3_nax_scn7a_pore_class.md`. SCN7A (Nax)'s pore class (sheet question 28 (d)): Noland et al. 2022 and a
  second source for Nax's permeability and whether it conducts at resting sodium. The owner ruled "physiology first
  not continuity" (28 (d)) and, uniquely among these passes, that the result is **built directly** (answer 7,
  "built"), so the pass states the single conductance choice its sources support, not options.
- **P4** — `P4_cyclase_edges.md`. The cyclase edges (decision 9.97): GNB5 into ADCY5 (B8; owner's "D24 as recommended"
  / "5 ok" ruled the other three, left GNB5 apart) and G beta gamma edges into ADCY3, ADCY4, ADCY7 and ADCY8 (B10),
  added only where a source names the G beta or G gamma genes, with **transfected-cell-only evidence not counting as
  sourced** (answer 6). ADCY7 is in scope under the same standard. Both subjects are brought to the owner. Whether
  the rebuild waits for this pass's two subjects is not ruled (the brief names it as a question); its edges change the
  graph, so they want to be in before the rebuild or wait for the next one. The three edges already ruled under
  question 24 ("5 ok") are built on held branch B as engineering, not by this pass.
- **P5** — `P5_clearing_enzyme_coverage.md`. Item 24 / amendment item 37k: expand the clearing-enzyme table's coverage
  (the main clearing enzymes the FDA table misses: CYP3A4, CYP1A2, the UGTs), weighing CPIC's 56 pairs as one source,
  keeping the 23 FDA edges, consulting the sources on any FDA row they contradict and then bringing it to the owner
  (answers 13, 14, 16, 18). **9.107 is ruled: (a) admitted and on by default (Q1), (b) the enzymes variant ("i) yes"),
  (c) queued for a Fable pass (P7).** The `clears` edges are live in the on-by-default combined perturbation, and P5
  folds in the combined-perturbation symptom-label sourcing (Q4, shared with P7). Verify CPIC's CC0 again where a value
  is used; the data-usage policy at `www.clinpgx.org` stays the owner's to open.
- **P6** — `P6_golgi_calcium_pair.md`. The Golgi calcium pair MAR20213 and MAR20216 (9.151 step (3), sheet question
  29 / E1): a neuronal full-text read (Lissandron 2010, Pinton 1998, Van Baelen 2004, and a neuron-specific source).
  **P6 is the Golgi pair alone**: question 29's three shared steps were ruled on 8 December 2026 (one merged node per
  step, drawing on both sources; the merge is now read in P2), so only the Golgi pair stays with P6. The Golgi pair is
  still **the owner's** ("D29 ... idk what to do about the golgi pair"); the brief serves either outcome (a Golgi
  store pool, the currency node, or out until a neuronal source is read). Does not hold the landing; the read is best
  done before the rebuild.

## Queued, not gating (in this folder)

- **P7** — `P7_9107c_metaboliser_status.md`. 9.107 (c), whether metaboliser status may stand for a genotype — the
  owner **queued it for a Fable pass** ("queue it for a fable pass"), recording no lean. Context the pass does not
  re-rule: 9.107 (a) is ruled admitted and on by default (Q1) and (b) is the enzymes variant ("i) yes"). The pass also
  sources the combined perturbation's poor-metaboliser-subgroup symptoms (Q4, shared with P5), brings the owner options
  on (c) and does not rule it. **Does not gate the rebuild** (a recording question, not a build input).
- **P8** — `P8_976_region_only_factor_prior.md`. Decision 9.76's lowered prior for a transcription factor that only
  HPA's regional bulk calls brain-expressed and whose regulon the gate keeps on other grounds (sheet question 19, the
  wider case; N1 of `../questions1207/partD_drafts/expression.md`). The owner **accepted the defer on 8 December 2026**
  (`../questions1207/owner_answers_1208.md`, D1): the first 37b build runs without the lowered prior for such factors
  (the branch default), counts the factors and edges, and this Fable pass then reads whether HPA-region-only
  expression, against GTEx's brain tissues and the cell classes, is weak enough evidence to warrant a reduced prior (a
  new tier). It proposes and does not rule. **Runs after that build has counted the factors; does not gate the
  rebuild** — the prior lives in the post-graph edge-evidence table, so no graph rebuild.
- **P9** — `P9_pitavastatin_bbb_evidence.md`. Sheet question 34. The owner, 8 December 2026: "keep pitavastatin. It is
  lipophilic and passes the bbb", then, told the one Kp,uu,bbb on record is 0.242 (monkey) and that a value below 1
  points to limited unbound brain penetration, **"leave to fable"**. The pass reads the measured evidence on this
  compound's passage into the brain (unbound and total brain-to-plasma ratios in any species, efflux-transporter
  substrate status, measured lipophilicity), two sources where possible and each licence verified, and brings the
  owner a short yes/no/unsettled finding with the numbers. It reads its stopped predecessor,
  `docs/records/2026-12/statin_kpuu_search_2026-12-04.progress.md`, first. It does not rule 34 (the owner rules on the
  finding; 35, 37 and 38 follow). **Does not gate the rebuild** (the statin flags place nothing until a statin is a
  perturbation; item G, `../questions1207/G.md`).

## Order (8 December 2026, late; the owner: "Please update and prioritize the fable queue")

Replaces the proposed order of 7 December. P1-P4, P6, P10 and S1-S6 (first tranche) are done, checked and filed on
`main`; the inventory behind this order is `../fable_queue_order_1208/` (sweeps of the queue, the repository and the
session state). Principles: what holds the v5 rebuild first; then what changes the v5 graph's or encoder's physiology
before it is built (the owner, 8 December 2026: "a better fit to the true physiology is what's needed for the task");
then small passes that close an owner question; then the settle-point physiology questions; then large passes that
hold nothing; after the rebuild, what reads its graph. Licences, bib entries, word-for-word quotation checks and the
mechanical half of each check are Opus work (CLAUDE.md, "Models").

**One owner question governs much of this order** (surfaced by the inventory's verify pass, 8 Dec, from the set-aside
Part A question 1 of the 7 December sheet, `../questions1207/owner_question_sheet_2026-12-07_with_status.md:38-50`):
is the v5 rebuild the owner allowed the same as the "dry run" that "waits for rest of item 37" (the owner, 6 Dec)? The
owner set it aside. While it is open, the hold of every pass that sources an item-37 value is **unclear, not "no"**:
option (b) would make the rebuild wait for `[P 1]`, 37a's Reactome splits, 37c, 37d and the pituitary lineages, and
option (c) adds the encoder-side parts (37f, 37g, 37h). So the item-37 sourcing passes below (P1-SAMEPORE, P-SOURCING,
R6, 37H, and SETTLE via 37f) sit in the lower tiers only because that question is unanswered; an owner ruling of (b)
or (c) pulls the named ones into Tier 1. The verify pass also corrected R106, 37H, R6 and SETTLE from holds_v5 "no" to
"unclear" for the same reason.

Tier 1, holds the v5 rebuild:
1. **R9151-ROWS**: the corrections rows for MAR07634 (the exchange), MAR09886 and MAR09873 (inward only), forms ruled
   (sheet Nos. 14-16); row 9.151's status. Small.
2. **P5**: the rest of the clearing-enzyme pass (sections 0, 11 with O1-O10, 12; the eight batch-F rows; build_rows;
   check). Read the record, not the log, for section 9 (it was written under the waiver). Medium.
   - Then, only if the owner answers sheet Nos. 166/167 that waived work is rechecked: a Fable recheck of P5's waived
     parts (section 9, section 6 counts, head paragraph, CSV fold-in).

Tier 2, changes the physiology the v5 build carries (not a recorded hold):
3. **NAX**: the Nax edge reading, restarted at step 9 (seven full texts to retry, `sources.md` never written), then
   its check and settle against option (b) (37a branch at 2605bdda or later). Medium.
4. **DEPL**: whether the encoder's derived depletes_substrate edges through the extracellular Na+ pool
   (NEURON_MAM02519e) match physiology (every sodium pore under option (b)). Medium.

Tier 3, small, each closes an owner question:
5. **N62**: read Jiang et al. 2013 for ADCY7 (row 9.97) from the owner's supplied copy, pinned 8 December 2026 at
   `data/raw/supplied_papers/pmid23229509_jiang2013.pdf` (native, quotable; SHA-256 57e01b78...; see
   `../supplied_papers_1208/MANIFEST.md`). No longer waits on Europe PMC or the owner. Verify its licence first (Opus).
   Small.
6. **P9**: pitavastatin's passage into the brain, steps 2-4 and the yes/no/unsettled finding (sheet No. 34). Small.
7. **N59** (ADCY3, row 9.97): the ruled first step is still owed on Fable (correction found by the inventory's
   verify pass, 8 Dec). Read Sunahara et al. 1996 Table 2 (p. 468) for what it says of type III, G beta gamma and the
   conditions of the 1991 test; the 1 November reading recorded Table 2's isoform coverage, not those conditions, so
   the step is not done (row 9.97, `docs/open_decisions.md:217`; `final.json:109`). The copy is re-pinned at
   `data/raw/supplied_papers/pmid8725398_sunahara1996.pdf` (OCR scan, quotations from the page image), so this can
   start now. Then the full-text search for a later description of that test; then Tang and Gilman 1991 (DOI
   10.1126/science.1962211), which the owner has NOT supplied and which every automated route closed on 8 December
   2026, so N59 stays abstract-only on the 1991 test until that copy arrives. Then the ADCY3 rows go back to the owner.
   Medium.

Tier 4, the settle-point physiology questions (feed 37f's open choices; list finalised from
`../settle_point_decided_1208/report.md` when it is done):
8. **SETTLE**: enzyme-times-substrate form and knockouts in strong reaction-substrate loops (M1); channel blockers at
   occupancies where the linearised conductance weights matter (M5); amplification above 1 in fractional units;
   conserved moieties and integral adaptation; treated populations against the unperturbed reference (M2); nodes that
   cycle at rest (M3). Large; to be split into passes once the as-decided report is in.

Tier 4b, retried with an abstract prompt (the owner, 8 December 2026: "For P7, 9.107 (c): have it try to start a new
agent with just the remaining work and a prompt that doesn't mention specific meds and their negative effects"):
8b. **P7** (9.107 (c)): start one fresh agent from `P7_9107c_metaboliser_status_abstract.md`, which names no specific
   treatment and no adverse effect and has the agent read every such value from the source files. The earlier brief
   stopped ten agents on the safety classifier at the opening reads. If the abstract prompt stops too, report it and
   leave P7 for the owner; do not re-queue it unchanged. It holds nothing (a recording question).

Tier 5, large, hold nothing (any order the budget allows):
9. **S1**: the rest of the 9.135 pH-optimum curation (stages 2 and 4 wait on the owner's answers to Nos. 87, 88, 90,
   92; the eight full texts and second measurements can start).
10. **P25**: 9.154's search for method-comparison studies that would give a half-width (owed before the 37g build).
11. **R9151-LATER**: row 9.151's sourcing owed after the rebuild (MAR07634's gene, MAR00035 beside pull request 1177,
    Rasola 1995, a second source before any KYAT3 row, Mori 2002, methylcobalamin option (b)).
12. **DISP**: whether item 24's narrowing survives the dispersion form (37k).
13. **R6**: 37i's family gates, items 3-5 (stopped twice on the fallback), with [R 6]'s count and second sources.
14. **ANALOGY**: the sweep of curated rows for genes chosen by analogy (the owner: "don't let this block v5 rebuild").
15. **R106**: 9.99's pass over 106 receptors' coupling; **INTERSPECIES**: 9.102 (0) — a Fable report is on disk
    (`fable_passes_2026-11-27/kpuu_9_102/`) answering all three questions; what is owed is its substance check and
    residue, not a new search; **STRATUM**: 38g's per-cell search; **GAPS-MED**: the 6 December research-gaps
    medication lens (stopped twice).

Tier 5b, item-37 sourcing passes (feed the graph; hold is the owner's Part A question 1 above, so unclear not no;
added by the inventory 8 Dec, each resumes from a saved 27 November log and pages):
16. **P1-SAMEPORE** (`[P 1]`, 37a): read the 56 pore reactions of 6 Dec into the same-pore table and population list
    (which catalysts form one population, co-assembly, 47 vs 52 counts), plus the 27 Nov pass's sourcing residue.
    Named by option (b) of Part A question 1; the Nax edge weight waits on it (prereg :2974). Medium.
17. **P-SOURCING**: the `[P n]` values the 27 November passes left for a later Fable pass, by item: 37c (`[P 3/4]`),
    37d (`[P 5/6]`), 37e (`[P 7/8]`), 37g (`[P 9]`), 37j (`[P 14]` sourcing, distinct from the P14 check below), 37n
    (`[P 18]`). ~6 medium passes; each waits only on the owner's answers to its 28 Nov check questions and some owner
    copies; sourcing that needs no answer can start. `[P 13]` (37e headroom) = 9.81-ELASTICITY (owner has not asked).
18. **9123-MAURER**: Maurer et al. 2005 (PMID 15502010) for the unbound fractions behind six Kp,uu values (9.123);
    waits on the owner's copy (paywalled). Small.
19. **928-VALDECOXIB**: the two untried second-agency routes for valdecoxib (Health Canada DPD, archived Bextra label),
    which CLAUDE.md's "a failed source is not a finished search" requires before reporting absence (9.28). Small; can
    start.
20. **9162-TEST23**: further sourcing for tests 2 and 3 of the nosology plan (9.162) — test 3's subscription full
    texts and supplements, test 2's new guidelines under option B; waits partly on the owner's answers to the G3
    record's section 11 and options A-D. Medium.
21. **GAPS-REST**: the research-gaps report's other owed searches (exploration item 25 interaction framing, the
    ML-venue/dblp search behind test 1's novelty caveat, abstract-only full texts), only if the owner takes up the
    report. Medium.

Tier 6, after the rebuild (reads its graph or its counts):
22. **POSTREBUILD**: reading the checks of Nos. 6 and 17, step (3)'s count, 9.4's chloride arithmetic, ATP4A/ATP12A.
23. **P14**: the `[P 14]` carrier check was run on Fable on 7 Dec against a scratch build (six rows confirmed,
    brexanolone single-source; `carriers_v5/p14_carrier_check.md`, scratch only); what stays owed is a Fable check of
    any row the fine stage writes that differs from it. Plus 37i [R 6]'s re-run on the v5 build.
24. **P8**: 9.76's lowered prior, after the first 37b build has counted the region-only factors.

Blocked on the owner, not run until they rule:
- The passes the classifier stopped on 27 November and the session parked: item37h ([P 10], [P 11]), item37m
  ([P 17]), family_spread_p12 ([P 12]). (design_item12 is NOT here: the item 12 design pass was redone and finished on
  Fable on 5 December, record `receptor_plasticity_design_2026-12-05.md`; what remains is the owner's design ruling,
  not Fable work.)
- 9.81's per-edge elasticity list, 9.108's variant reading, 9.130's sources (held until the lockbox is evaluated),
  9.92 (e) (parked by the owner).

## Other Fable work queued (no full brief; fit into the order at the reset)

- **The 9.135 per-protein pH-optimum curation pass.** 9.135's centring was recorded as a defect to be repaired with
  sourced optima per EC number (draft F). The sourcing is research, on Fable.
- **The 9.135 identifiability controls 2 and 3, read against the criteria.** Built and run on three planted worlds on
  7 December 2026 on Opus (branch `ph-controls-1207`, commit `5adfec55`; results
  `../ph_controls_1207/results.md`, log `../ph_controls_1207/build.progress.md`; the criteria were committed before
  the run in `eb838355` and are not yet ruled). The run is engineering; reading what the output-Jacobian/mirror
  control (2) and the planted-recovery control (3) say against the criteria is research and stopped at the Fable
  limit. The pass reads the tables at the three rank tolerances the review added (1e-7, 1e-4, 1e-2) and reports to the
  owner; it does not gate the rebuild.
- **The test-1 reading of the 7 December build** (decisions 9.162 / 9.166): a Fable reading of the test-1 build made
  on 7 December, for the nosology plan.
- **The records of passes G1 to G3** (the pitavastatin questions behind item G): filed into `docs/records/` when
  Fable is back; and an **optional Fable recheck of the G3 check done on Opus under the owner's waiver** (the
  pitavastatin identity and affinity check, workflow `w8w52j12t`). These bear on questions 34 to 38, which are pending
  the owner, so they do not gate the rebuild.
- **Checks A to D and write E of 7 December**: the verification side of the Part A to D passes, and writing up pass E,
  owed on Fable.
- **The HPA per-cluster file's licence row** (`docs/data_sources.md`): verified on Fable before the file is relied on.
- **Huhn 2019's licence**: verified on Fable.
- **Per-edge saturation constants** (draft decision 9.167; the owner's "yes please" of 9 December 2026 to the plan
  that an edge's constant e = K / (K + S0) is sourced, not learned). Three passes, none gating the rebuild until
  37f's saturation is built: (a) mapping BRENDA Km values to the graph's edges, one ligand at one protein, after an
  engineering step extracts them with `experiments/extract_brenda_kinetics.py`, which waits on BRENDA's release 2026.1
  from the owner (not on this machine; the committed human subset drops `km_value`); (b) brain resting concentrations per
  metabolite node, and whether they differ by compartment or cell class; (c) whether a class median predicts Km well
  enough to stand in for a missing pair, with which class, and which edges are single binding steps (9.81 note (3)).
- **The operator table's physiology** (draft decision 9.168, raised by the owner, not ruled): the per-row questions in
  `../aggregators_1209/report.md` section 7 and `../grouped_params_1209/report.md` section 5. Only once the owner
  rules on 9.168.

## Not for the passes (for the session, when Part C lands and the 9.107 row is recorded)

- The **two study-sheet diagram corrections** the clearance draft proposes (box ④ of `a644aab5-1739`, "The 44 FDA
  pharmacogenetic rows are applied in the build", and the as-built line 62 / `a7538790-dcbd`) become untrue once the
  v5 graph holds the sourced `clears` edges. **Do not edit any diagram in these passes**; they are listed here for the
  session, which handles the doc, and they lean on Part C answers ("c8 yes", "c9 yes") that are not yet confirmed.
- Part C (questions 8 to 16) was confirmed by the owner on 8 December 2026 (on the drafts: "1 only if it's unclear /
  2 that's fine / 3 why not add brain_expressed? / 4 I'll start it", then "Wording is good" and "C yes"), so "c12
  option c" (MAR11311 read first, then the owner rules) stands. The texts are landing on `main` with
  `records-partD-1207`; until then `../questions1207/draft_partC_answers_1207.md` sections 2 to 4 hold them.

## State, for a restarted pass

`origin/main` is at `2961b5a5`, with the root-finder landed. A landing is in progress: the fixes first, then the
**unpushed local branch `records-partD-1207`** (the Part D answers of 7 December, commits `a0474292`, `f8858506`)
carrying the 9.107 update and Part C. Until that lands, `partD_drafts/final_wording.md` is the authoritative record of
how the 18 Part D answers are folded in — **except on decision 9.107, where it is stale**: it recorded only answer
17's "what pushback?" and predates the owner's later 7 December words that ruled 9.107 (a) and (b) and queued (c), so
P5 and P7 carry the corrected 9.107 reading and the session drafts the 9.107 row update and the preregistration item
23 amendment. `partD_drafts/` holds the per-topic drafts the passes cite. The reports the passes read are in
`../questions1207/` (`A.md` to `G.md`, `*.verify.md`).

**The owner's answers of 8 December 2026** (second and third batches) are in
`../questions1207/owner_answers_1208.md`, not yet on `main`; their landing waits behind the one in progress because
several touch `docs/open_decisions.md`. They are what P2 (33 (ii) "yes. All 155"; question 29's three steps merged),
P6 (the Golgi pair alone), P8 (9.76 defer, D1) and P9 (pitavastatin, "leave to fable", D6) carry. D4 ("hold out":
MAR01389 held out, MAR02559 and MAR02545 take the GPX1 or GPX2 or GPX4 rows) and D2 ("Option a": row 9.97's "driven
by Gi/o-derived G beta gamma" is a description only, nothing built) are recorded there for P5/the session and P4
respectively.

### State update, 8 December 2026, 01:47 UTC (the session, on the owner's "Start the fable pass queue also please")

- The owner reset all usage on 8 December 2026 and asked for the queue to start now. The 15:00 UTC check-in
  (`trig_01VCS3txigoyiBKpCKUK8dXK`) is disabled so the passes are not started twice.
- Passes write their records into the worktree `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208`
  (branch `fable-queue-1208`, from `origin/main`), under `docs/records/2026-12/`, and keep their progress logs beside
  their briefs here. No pass commits, pushes, or edits `docs/open_decisions.md`, a config, code or the study sheet:
  the session files and commits the records after an independent Fable check of each.
- Landings in progress (the session's, not the passes'): the fixes branch `rows-fixes-1208` (pushing to `main` after
  its full suite); `records-partD-1207` rebased as `land-partD-1208` with the 9.107 update and Part C sections 2 to 4;
  then batch 3, the owner's answers of 8 December, whose questionable wording is with the owner.
- **P10 (new, 8 December 2026):** question 32's rows. The owner ruled "option b" (the gene rule GPX1 or GPX2 or GPX4)
  and "hold out" for MAR01389; the six proposed rows of MAR02559 and MAR02545
  (`docs/records/2026-11/item21_human_gem_proposed_rows_2026-11-24.csv`) go into `configs/human_gem_corrections.csv`
  with the widened rule. The session reads writing those rows as curation (put to the owner on 8 December 2026,
  unanswered), so P10 sources GPX2's part in each reaction and proposes the six rows; it does not write the config.
- **P8 waits:** the first build with item 37b, whose count of region-only factors P8 starts from, has not run.
- **8 December 2026, later:** `records-partD-1207` (the Part D answers, the 9.107 update with item 23's dated note,
  Part C sections 2 to 4) landed on `main` as `14dab53d..5a6cd996`, after an independent review and its fixes. Row
  9.107's status is now class "session" ((c) waits on its Fable pass first); row 9.166's recounted figures (1,283 /
  1,051 / 232 / 51) are owed a Fable check. Batch 3 (the owner's answers of 8 December) is not on `main`.

## State, 8 December 2026, after round 1 (workflow wvob1d9vk, finished)

- Round 1 outcomes, one file per pass: `after_run/<id>_round1_outcome.md`; overview `after_run/queue_result_overview.md`.
- P5, P7 and P9 stopped when their agents fell back from Fable to Opus 4.8; P5's record sections 0 to 5 and data
  products were made on Fable by its own account, and are re-verified in round 2. P7 and P9 did no research.
- Checked and corrected in round 1 (corrections not yet verified): P1, P2, P4, P6, S1, S2, S3, S4 (G3 record).
- Checked sound with minor findings not yet applied: P3, P10, S5 (record E), S6.
- S5 wrote checks of records A to D of 7 December; their corrections are not applied.
- S4 filed G1 and G2 (checked on Fable on 7 December) and wrote the G3 recheck record, which no one has checked.
- Not owed (already done on Fable): the HPA per-cluster licence row; Huhn 2019's licence (residue inside S4).

## Round 2 (8 December 2026), three workflows from one script

- `we0b911q1` (reruns): P5 resumed, P9 resumed, then P7 restarted; each checked, fixed and the fix verified.
- `wv0j4glqe` (verify-fixed): P1, P2, P4, P6, S1, S2, S3, S4-G3 verified after their round-1 fixes; fix and
  re-verify up to twice.
- `wp7p6qh88` (apply-and-check): minor findings applied for P3, P10, S6, S5-E; check corrections applied for S5-A to
  S5-D (with the bib reconciliation of A, B, C, E in S5-B); G1 and G2 confirmed against their 7 December checks; the G3
  recheck record checked fresh. Every change verified.
- Verification reports: `<record>.recheck.md` beside each record. Pre-fix copies: `<id>_round2_prefix/`.
- After round 2 the session files the verified records (registry, bib entries, the session-owed items each pass
  names) and compiles the owner questions.
- **8 December 2026, 07:04 UTC:** `we0b911q1` (reruns) finished with all three passes stopped again on a fallback from
  Fable to Opus 4.8, noticed at about 07:01 to 07:02 UTC by all three at once (round 1's fallbacks were also together,
  about 03:08). P5 did more Fable work first (round-1 products re-verified, atomoxetine adult table, oxazepam UGT
  literature, second sources up to morphine, sections 8 and 10; its CSV lacks the round-2 notes because build_rows.py
  stopped on the key "deprenyl | CYP2C19"); P9 and P7 did no research. All three are owed a third run on Fable.
- **8 December 2026, about 08:00 UTC:** `we355zd7f` (third run, a fresh Fable agent after each stop) ended with every
  agent on P5 (5), P9 (4) and P7 (4) stopped on the same fallback; P7's last agent saw a safety classifier stop a reply
  that was a bare `cd` call, then the switch to Opus 4.8. P5 finished its literature sweep and determined the batch-F
  rows (not yet in the CSV; sections 9, 11, 12 and the round-4/6 bib drafts unwritten). P9 confirmed Sato 2021's
  Supplemental Table 2 (Kp,uu,brain 0.242, Kp,uu,CSF 0.129, efflux ratios MDR1 26 and BCRP 10.0, logD 0.39 calculated)
  and that the US label names no transporter; no record yet. P7 did no research. Put to the owner how to proceed.
- **8 December 2026, about 08:30 UTC:** the owner chose "Waiver for the three" (questions1207/owner_answers_1208.md,
  last section). `wgyfub6im` finishes P5, P9 and P7 on Opus 5.5, each record flagged as waived, with the check, fix and
  verification on Opus 5.5, also flagged. `wp7p6qh88` (apply-and-check) finished with all twelve items sound; with
  `wv0j4glqe` that makes 28 records verified and ready to file.

## State, 8 December 2026, afternoon: P5, P9 and P7 parked

The waived Opus 5.5 run (workflow wgyfub6im, 15 agents) ended with every agent switched to Opus 4.8 by the
classifier fallback, P9 and P7 during their opening reads. The owner then chose "Minimal briefs on Fable"; the
classifier stopped the session's own reply while it wrote those briefs, so no agent was started. Under that option's
own terms the three are parked, unfiled, in the fable-queue-1208 worktree. Owed:

- P5 (docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md): sections 0, 11 (O1-O10, itemised in the progress
  log's round-5 stop note) and 12; the bibliography drafts for the round-4 and round-6 papers; the eight batch-F rows
  (classifier-blocked on both models). Sections 9 and the round-13 edits to the head and section 6 were written on
  Opus 5.5 under the waiver and are flagged so in the record; when P5 is filed, CLAUDE.md "Models" (which says
  nothing written under a waiver awaits a recheck) needs correcting in the same commit.
- P9 (no record file yet): steps 2 (second agency, transporter literature), 3 (measured logD) and 4 (further
  measured values), the finding for the owner, the record and its bibliography. Steps 1 and 2a are on disk, made on
  Fable (progress log).
- P7 (no record file yet): the whole pass (9.107 (c) and the Q4 subgroup-symptom sourcing).
