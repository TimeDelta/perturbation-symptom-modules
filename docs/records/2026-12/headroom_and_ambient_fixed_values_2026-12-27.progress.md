# Progress log: headroom and ambient fixed values (Fable pass for decision 9.191)

Beside `headroom_and_ambient_fixed_values_2026-12-27.md`. Appended after every source read. Model: Fable 5.2.
Repository read at commit 3eb2d8f4 (the checkout has no `.git` metadata readable by `git` here; the commit is
the one named in the brief, and `git log -1` answered 3eb2d8f4fcae24c517f62827b8d2b86287502045).

## Step 1. CLAUDE.md, row 9.191, row 9.167, the 27 December parameter record (27 December 2026)

- Read `CLAUDE.md` ("Reading sources", "Modelling", "Research passes keep their work on disk").
- Read `docs/open_decisions.md:301` (9.191) and `:277` (9.167), and
  `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` sections 1 to 5.
- Showed: the three blocks of this pass are the record's candidates 5 and 6 of section 3 ("Removed by the
  ruling, as the session reads it"). The parameter table gives "headrooms and affinity fallbacks | at most 22
  + 45, class count open".
- Next: `docs/records/2026-12/r8_choice_2026-12-03.md` in full, then items 37e and 37f.

## Step 2. Block (a): repository reading (27 December 2026)

- `docs/preregistration.md:3178-3212` (37e) and `:3213-3253` (37f). 37f (4) is at `:3223-3226`: "a learned
  headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists".
- `docs/item37_rulings_draft_2026-11-13.md:709-716`: "the 28 pore populations with no sourced resting fraction
  take the per-relation-type fallback (at most 22 parameters across the whole graph, against 28 for a
  per-channel fallback and 52 for one per pore), and the nine sourced as unbounded (Nav, Cav1, Cav2, Cav3, BK,
  SK, anoctamin, ASIC, AMPA, ...) get **no ceiling**". Also `:587`.
- Where 22 comes from: `docs/graph_summary.md:5`, the v4 graph, "268,954 edges of 22 relations". The v5 graph
  has 28: `docs/study_sheet.md:444` "R 28", and `:497` still says "at most 22 + 45; the class count is open".
  So "at most 22" is the v4 relation count and is stale as a ceiling on v5 (at most 28 by the same reading).
- `experiments/measure_saturation_counts.py:60`: "The sourced headroom tables are item 37's [P 13] and do not
  exist yet." `docs/preregistration.md:4184` lists "the scoping of sourced headrooms; 37e's `[P 13]`" as owed
  before the build. `docs/records/2026-11/item37e_pass_check_2026-11-28.md:236` says
  `headroom_channels_pools_2026-11-17.md` "is not on this machine". So how many relation types would take the
  fallback cannot be counted today: the count needs [P 13] and the scoping pass.
- `docs/open_decisions.md:277` (9.167): saturation acts on the edge, constants sourced (K and S0), "Where S0 is
  not sourced, the edge stays linear"; "(ii) Under the plan below no learned constant sits on an edge, so 37f
  (4)'s learned fallback per relation type cannot move to the edges, and whether it stays turns on whether the
  node keeps a ceiling".
- `docs/preregistration.md:3255-3256` (37g): "one with no bound of any kind stays fixed".
  `docs/records/2026-12/grouped_learned_parameters_2026-12-09.md:401`: "37g read literally would fix every
  relation gain, 37f (4)'s learned fallback and 9.97's pi_s".
- `docs/item37_rulings_draft_2026-11-13.md:1735-1748` (S2, 20 November): "bounds from sourced siblings where
  they exist; a single shared offset for what remains; and a fixed value where even that is not identified";
  "'Fixed' is fixed at the sourced siblings' median".
- Next: block (b) and (c) repository records (`r_rules_serotonin_peptides_grouping_2026-12-02.md`, the R8
  ruling's text in 37f/37e), then primary sources for the microdialysis values.

## Step 3. Blocks (b) and (c): repository records (27 December 2026)

- `docs/records/2026-12/r8_choice_2026-12-03.md` in full; `r_rules_serotonin_peptides_grouping_2026-12-02.md`
  sections 1.2 to 1.4 and Part 2; `docs/preregistration.md:3643-3657`, the registered R8 ruling.
- Showed: the four zero-net-flux (ZNF) values are four regions (frontal cortex, striatum, nucleus accumbens,
  dorsal raphe) in two species from two laboratories, all read as abstracts. The 3 December record already
  found, for a wider clamp (its option C), that "a learned ambient value is not separately identifiable from
  those affinities". The peptide band's upper end is "that concentration divided by the lowest sourced
  recovery"; the 3 December record sourced a recovery "for one peptide only".
- `docs/records/2026-12/saturation_resting_concentrations_2026-12-12.tsv`: serotonin's row reads "NOT SOURCED
  in this pass (tier 1, not reached); the edge stays linear under 9.167's plan until sourced".
- The 3 December pass's saved pages (`data/raw/public_pages/fable_2026-12-03/r8_choice/`) are not on this
  machine, so each source relied on below was read again and saved under
  `data/raw/public_pages/fable_2026-12-27/headroom_ambient/` (untracked).

## Step 4. Primary sources read (27 December 2026)

All saved under `data/raw/public_pages/fable_2026-12-27/headroom_ambient/`.

- Mathews et al. 2004, PMID 15589347: Europe PMC record, `529328bd97fb8953.txt`, sha256 529328bd...19e5fe;
  same abstract through the PubMed connector. Abstract only. Full text: Europe PMC lists "Subscription
  required"; the DOI resolves to Elsevier's linking page only (`a9917f21d4b7820e.html`).
- Tao, Ma and Auerbach 2000, PMID 10900234: Europe PMC record, `6e3934b02aea0289.txt`, sha256 6e3934b0...d77b.
  Abstract only. Full text tried at three hosts: sciencedirect.com HTTP 403 (refusal), jpet.aspetjournals.org
  robots disallow (refusal), www.jpet.org robots file HTTP 521 (not known, page not read). For the owner to
  open: https://doi.org/10.1016/s0022-3565(24)39108-6 (Europe PMC marks it "Free").
- PubMed search "(zero net flux OR no net flux) AND microdialysis AND serotonin AND extracellular": 16 hits;
  14 records saved, `pubmed_connector_znf_serotonin_search_14_records.json`, sha256 2d9a9341...9f76f1. No
  abstract gives a further ZNF serotonin concentration. They do show ZNF basal serotonin differing with
  strain (Calcagno 2007, PMID 17666043), with rat line (Smith and Weiss 1999, PMID 10027862), and uptake
  efficiency differing between hippocampal sub-regions (Li et al. 2024, PMID 37858884).
- Zhou et al. 2015, PMID 26351736, full text PMC5118035 through the PubMed connector (Europe PMC fullTextXML
  answered HTTP 500, transient): `pubmed_connector_PMC5118035_zhou2015.json`, sha256 cdf1d9ff...b17d. Table 2
  gives in vitro recovery for ten peptides on untreated and PEI-treated probes; Table 3 gives basal dialysate
  and the authors' recovery-corrected extracellular estimate: orexin A 3.0 and 1500 pM, orexin B 2.3 and 23
  pM, beta-endorphin (mouse sequence, in rat) 2.5 and 23 pM.
- Li, Zubieta and Kennedy 2009, PMID 19196160, full text PMC2765559 through the PubMed connector (Europe PMC
  HTTP 500, transient): `pubmed_connector_PMC2765559_li2009.json`, sha256 4bfff21f...f527. Table 3: basal
  dialysate and "Basal (corrected)" for Met-enkephalin 127 and 308 pM, Leu-enkephalin 51 and 110, dynorphin A
  (1-8) 78 and 162, beta-endorphin 109 and 299, anaesthetised rat striatum.
- Chefer et al. 2009, "Overview of Brain Microdialysis", PMID 19340812, PMC2953244 through the PubMed
  connector: `pubmed_connector_PMC2953244_chefer2009.json`, sha256 ba937f45...f2be. "This means in vivo
  recovery of an analyte should be less than in vitro recovery of that analyte in a stirred solution held at
  37°C." Peer-review status of a Current Protocols unit not determined here, so not cited alone.
- Bungay et al. 2003 (PMID 12887691) and Chen 2005 (PMID 15606895), abstracts through the PubMed connector:
  `pubmed_connector_bungay2003_chen2005_records.json`, sha256 04b96cb5...e76f. Both re-read to check the
  2 December record's quotations; both hold.
- Other abstracts read through the PubMed connector and not saved as separate files (the connector's answer
  came inline): Daugé 1996 (8752139), Shen 1997 (9518176), You 1997 (9151295), Lanckmans 2007 (17688302).
- Two PMIDs I guessed for Haskins 2001 (11791574, 11791533) were other papers; nothing is taken from them.
- Crossref records (licence entries): `6fc9515318918258.txt` (Li 2009: no licence entry),
  `9420863e92fa0774.txt` (Zhou 2015: none; first request HTTP 429, retried), `563a23b3da3a085e.txt` (Mathews
  2004: text-and-data-mining entries only), `0669c230e4281e64.txt` (Chefer 2009: version of record, Wiley
  terms), `a8292dd87956c16c.txt` (Bungay 2003: version of record, Wiley terms).
- Measured on release v0.5 (`data/releases/v0.5/graph_full/edges.parquet`, MANIFEST "v5 rebuild of
  14 December 2026", measured 27 December 2026): 26 relation types, 274,506 edges.
- Every quotation used in the report was checked by script to be word for word in its saved file.
- No text addressed to an AI assistant was met on any page.
- Next: write the report's three sections and recommendations.

## Step 5. Report written and checked (27 December 2026)

- Wrote `headroom_and_ambient_fixed_values_2026-12-27.md`: sections 1 (37f (4)), 2 (ambient serotonin),
  3 (peptide bands), 4 (in common), 5 (sources), 6 (entries owed in docs/references.bib).
- Checked by script: every repository quotation against its path and line range (three line references
  corrected: `docs/preregistration.md:3242`, `:4179-4180`, and the S2 quotation's emphasis markers), and
  every source quotation against its saved file. One quotation boundary moved (the source prints a
  typographic apostrophe in "Ringer's").
- Chefer 2009's authors confirmed from the saved Crossref record `0669c230e4281e64.txt`.
- Recommendations: (a) remove the learned fallback, sourced siblings' median fixed where siblings exist, else
  no ceiling; (b) 1.4 nM fixed, 0.7 to 2.8 nM propagated and labelled; (c) not learned, recovery-corrected
  estimate fixed where one study gives dialysate and same-probe recovery, else no ambient value; orexin A and
  the beta-endorphin disagreement go to the owner.
- Not done, stated in the report: full texts of Mathews 2004 and Tao 2000 (refused); the count of relation
  types that would take the fallback ([P 13] does not exist); saved copies of four abstracts read inline
  through the connector; licences of Zhou 2015 and Li 2009 unverified; no CGRP search repeated.
- Finished. Nothing committed, nothing pushed, no other repository file touched.
