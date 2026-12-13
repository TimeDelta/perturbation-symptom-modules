# What the v5 rebuild waits on from the owner (6 December 2026)

A sweep of 6 December 2026 read the decision log and its status entries, the registration, the rebuild scripts
against the data on this container, the held branches and the records, from five sides, and checked each item it
found against the files (workflow run of that day; engineering, Opus). What it found that needs no ruling was built
and landed the same day: the rebuild passes 9.92 (a) to (c) (`scripts/rebuild_data_layer.sh`), the fine stage's
trial-outcome step reads the v5 table, the fine stage writes a v5 carrier table for item 37j, the preflight watches
more inputs, `scripts/rebuild_v5_job.sh` is written and not registered, construction (c) of 9.112 is coded under
`pores_and_clamped_pools`, item 37o's merge is coded on the v2.0.1 pin, and the status of 9.114, the 37a (v) removal
rows and two runbook quotations are corrected. The progress logs of that work are in `docs/drafts/` under
`v5_*_2026-12-06.progress.md`. This page lists what is left for the owner. Questions put before 6 December are named
by where they are written and not repeated in full.

## 1. Gating the rebuild

1. **Starting the rebuild.** May a session register `scripts/rebuild_v5_job.sh` with `scripts/resume_jobs.sh` and
   start it, once the held branches below have landed? Starting it also answers two questions that are open:
   - its stages 1 and 6 query ClinicalTrials.gov's `/api/v2/studies`, which that site's robots file disallows
     (decision 9.92's status: "whether the trial fetcher may keep querying `/api/` against the robots file");
   - its first stage fetches Reactome's SBML exports from `reactome.org/ContentService`, whose robots file disallows
     ClaudeBot and anthropic-ai (`experiments/fetch_reactome_pathways.py`; decision 9.111 and
     `docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md`). The other route is a published Reactome download
     pinned by SHA-256. The release-98 exports fetched on 4 December 2026 are kept, with their SHA-256 values, in
     `data/raw/_held_copies_2026-12-04/` on this container (not in git); nothing points the build at them.
   The job's header names the hosts its stages query.
   **Answered 6 December 2026: "1 go ahead".** Both robots questions are settled with it: the trial and Reactome
   fetchers go past the two robots rules (CLAUDE.md, "Reading sources"; decisions 9.92 and 9.111). The job is
   registered and started once the held branches of item 2 have landed. Asked separately for item 37a, the owner
   answered "list the 56 pore reactions", so the release-98 exports are used for that list.
   **Confirmed again 6 December 2026: "1.1 yes".**
2. **The held branches** wait on the questions already put: the 9.112 switch with 37k's clearance edge
   (worktree-agent-a2e095203a58a21f3), 9.97's cyclase edges, 37a's pore splits, 37b (`item37b-ready`: the HPA
   column, the lanes diagrams, rule 14 (b)), Human-GEM v2.1.1 (`humangem-v211-ready`: 9.151 step (3)), 9.155's
   per-type file and point (15), and the pitavastatin correction under rule 14 (a). Since 6 December that branch's
   9.92 flags are on `main` (cherry-picked); what it still asks is the switch itself (the as-decided
   membrane diagram's "coded, not passed" and the passage's "seven amendments" become untrue when it lands) and
   37k's reading. `humangem-v211-ready` will need `main` merged into it, since 37o's merge landed on `main` first.
3. **Decision 9.151 (3)**, Human-GEM v2.1.1 changes "on a route to a labelled node": (a) which nodes count as
   labelled (the laboratory-label metabolites, the targets of perturbations with symptom labels, or both); (b) what
   counts as a route (any directed path in `graph_full_neuronal`, or only what the encoder reaches from a seed);
   (c) may the count use a scratch build from the 4 December fetches, or wait for the rebuild's own? And for the
   GitHub pages the v2.1.1 pass could not read (the v2.1.0 and v2.1.1 release notes, the threads of pull requests
   1088, 1090, 1104, 1106 and 1116 and issues 1000, 1085 and 1119): (a) you open them; (b) a session attaches the
   repository SysBioChalmers/Human-GEM so that a Fable pass reads them through the API; or (c) step (3) goes ahead
   on the merged pull-request descriptions in git.
   **Answered 13 December 2026: "A yes / B yes"**, then "1 ii 2 yes" on the two questions applying it raised:
   (a) both kinds of labelled node; (b) a directed path in `graph_full_neuronal` through no currency-tagged metabolite,
   ending on none, running to a laboratory-label metabolite and from a perturbation's target. Recorded in decision
   9.173. (c) was answered on 7 December 2026 ("after": the rebuild's own graph, 9.151). The GitHub pages stay open.
4. **The dry run of item 37.** Which graph is the "before" of 37b's counts ([P 2]): the 12 November v5 graph on the
   earlier container's disk, whose counts include every change since then, or a build of `main` from just before
   37b lands, which isolates 37b but takes hours? What does "the measured sensitivity rank" measure (the predictions'
   sensitivity to the parameters, or exploration item 1's label sensitivity to the 3,795 sign-disputed edges), and at
   what tolerance? Does the dry run wait for the other sub-items of 37?
   **Answered 6 December 2026: "isolate 37b. dry run waits for rest of item 37. "measured sensitivity rank" was
   referring to item 1's label sensitivity but both would be nice".** So the "before" of [P 2] is a build of `main`
   from just before 37b lands, which a session may start and register as a job; the item-37 dry run is rebuilt once
   the rest of item 37 is built; and the rank owed is exploration item 1's, the rank of the predictions'
   sensitivities to the parameters being wanted as well and not owed. The tolerance was not answered. The owner
   confirmed these readings on 9 December 2026 ("readings confirmed"). Recorded in decision 9.132, item 37 of
   `docs/preregistration.md` and exploration item 1.
5. **BRENDA.** Is the BRENDA table regenerated only on the v2.1.1 graph, or also on the v2.0.1 graph `main` builds
   today? (The job regenerates it on whatever `main` builds.)
   **Answered 6 December 2026: "only on 2.1.1".** Read as Human-GEM v2.1.1, the reading the owner confirmed on
   9 December 2026 ("readings confirmed"): the table committed on 4 November 2026, regenerated on the v2.0.1 graph,
   stays until the pin's move lands (decisions 9.88 and 9.151). The job is started once the held branches of item 2
   have landed, `humangem-v211-ready` among them, so it regenerates the table on v2.1.1.

## 2. From the work of 6 December, for your information or choice

1. **Row 9.112 is full.** It is 18,962 characters, and `tests/test_decision_log_integrity.py` caps a row at 19,000.
   The dated addition recording that construction (c) is coded is 588 characters. Raise the ceiling, or move part of
   the row into a record as was done on 7 November 2026? The prepared text is in step 4 of
   `docs/drafts/v5_pore_flux_9112c_2026-12-06.progress.md`. The correction to 9.129 (iii) fits and is on `main`.
   **Answered 6 December 2026: "record".** The 5 November reading moved to
   `docs/records/2026-12/decision_9_112_text_moved_2026-12-06.md` and the addition went in (commit `501ceccd`).
2. **9.112 (c) as coded** (`mechanistic_pathway_learning/graph/reactome_import.py`). Choices the build made:
   a Human-GEM pore's own `substrate_of` and `product_of` edges on the currency ions are turned as well as its
   `changes_ion_pool` edges; "classed as a pore" is read as "takes a conductance edge", so a carrier the ion-matched
   test turns away keeps the written direction. The build stops with an error naming the reaction for a reversible
   pore, a pore that moves one ion both ways, and a pore that moves an ion with no registered constants (Mg2+), since
   the ruled text does not say how to orient them. None occurs among the Human-GEM pores that reach the electrical
   pass; the Reactome pores could not be checked here, so the first build would name any.
3. **37o as coded.** Three consequences: H+ keeps Human-GEM's annotation CHEBI:24636 and the guard test exempts it
   for as long as upstream keeps it; coenzyme A's four Reactome edges move onto Human-GEM's CoA, a currency node, so
   they stop sending; and a tenth proton node, MAM02039v (the vesicle lumen), appears through the Reactome import.
   A gap found and not fixed: `mechanistic_pathway_learning/graph/compartment_resting_ph.py` gives compartment `v`
   the lysosome's pH 4.7 and calls it the vacuole, while the importer's `v` is a vesicle lumen; a value for it needs
   a source, which is research (Fable).
4. **The v5 carrier table.** The fine stage now fetches openFDA label sentences for the compounds v5 adds and writes
   `configs/drug_plasma_carriers_v5.csv` by v4's method, which the v5 drug graph reads. Each new row owes a Fable check
   under [P 14] before it is relied on. The table is written into `configs/` so that it is reviewed and committed as
   v4's was; the alternative is a build product under `data/processed/`.
5. **Study sheet** (suggestions; nothing changed): the as-decided diagrams `236f9823-56fb` and `64d7b2e6-81e2`
   list 37o's merge as "not built", which still holds in the sheet's sense (no graph carries it) but could read
   "coded, not built". The Start-here checklist still lists as open [R 2], [R 3], [R 4] and [R 6] (ruled 3 December),
   9.155's classes (ruled 3 and 4 December) and 9.92 (a) to (d) (ruled 4 December). May a session correct those
   lines, and in future correct a checklist line in the turn that records the ruling closing it?
   **Answered 6 December 2026:** "yes, as long as that clearly follows from my intention, which it does in this
   case", now a rule in `CLAUDE.md` (Documents). The "coded, not built" wording of the two diagrams was not asked
   and stays a suggestion.

## 3. Other questions the sweep found open, not gating the rebuild itself

Each is written in full where named.

- **9.99**: five questions on the 215 coupling rows whose cited papers all fail, including whether a failure read
  from the abstract alone counts, and whether the stopped follow-up may be relaunched (row 9.99).
- **Item 37's values and rules**: 37a's TRPV5 and TRPV6 (question 3) and 37c's and 37d's questions in
  `docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md`; 37h (whether its sourcing may resume, and the
  "eight-value" mode rule whose file is lost), 37i (methamphetamine's VMAT2 reversal and the SLC18A2 sign collision
  with 9.127; the floor and line of R2 and R3), 37j (lipoproteins, red-cell splits, clozapine's and clomipramine's
  values, pKa sources under ruling I1), 37k (which quantities [P 15] covers; the dispersion number) and 37l (the
  estimator; the pineal files GSE100472), in item 37 and row 9.132.
- **9.58 and draft item 41** (`docs/drafts/amendment_fine_symptom_list_draft.md`): readings R1 to R12, the
  Hallucinations descriptor, delusion and paranoia, and whether v5 keeps v0.4's literature cache.
- **The preregistration's dated notes** PR1 to PR3 of `docs/drafts/living_document_reviews_owner_drafts_2026-11-27.md`
  (37m's three compound rows held since 20 November; 37o's identifier-cache repair built on 20 November).
- **[R 8]**: the Fable choice on branch `r8-choice` (ambient serotonin 1.4 nM, and the per-peptide band).
- **9.28**: the named stratum's members and part (c) (`docs/records/2026-11/decision_9_28_epar_reading_2026-11-28.md`).
- **Reading rules**: whether retrying HTTP 429 and 503 also covers 500 and a timeout, and whether a publisher's own
  copy of an agency document (JAPIC for PMDA) is not a mirror. **Answered for 500 on 6 December 2026:** "retrying 503
  also counts for 500" (decision 9.163; `CLAUDE.md`, "Reading sources"), and on whether amendment item 38's back-off
  covers a 500: "yes, amend item 38 for 500" (amended the same day). The timeout and the JAPIC question stay open.
- **OmniPath's resources**, if a licence check finds ones under non-commercial terms: dropped before the rebuild, as
  OLIDA was (9.18), or kept and recorded as a constraint? **Answered 6 December 2026:** "omnipath license should matter
  other than for redistribution not for the research", read and confirmed as: such a resource stays in the graph and
  its licence limits only what the repository redistributes (decision 9.164; the per-resource check is owed).
