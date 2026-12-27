# Progress log: pH and store fixed values (Fable pass for decision 9.191)

Class: record. Recorded 27 December 2026. Append only.

Beside `ph_and_store_fixed_values_2026-12-27.md`. Repository read at commit 3eb2d8f4 (as the brief states; the
checkout holds no `.git`, so the hash is the brief's, not checked here).

## Log

1. Read `CLAUDE.md` in full (45,471 bytes). Rules taken: every claim quoted or marked; a failed source is followed by
   a second; licences verified; work written as it goes; the word for a medicine is "compound", "medication" or
   "treatment". Next: rows 9.135, 9.75, 9.170, 9.191 of `docs/open_decisions.md`.
2. Read row 9.135 (`docs/open_decisions.md:256`). It showed: "15 of 31 non-lysosomal enzyme classes have a sourced
   optimum 0.5 pH units or more away from it"; S3a width "seeded at 1.5 and held between 0.7 and 2.8 ... the tenth to
   ninetieth percentile of 71 BRENDA rows over 25 EC numbers"; fallback order ruled 7 December 2026: human measured,
   then "the same protein measured in another species", then "an optimum and a width learned per protein and shared
   across every compartment the protein acts in"; the owner's own doubt "even i'm skeptical of it". Next: rows 9.191,
   9.170, 9.75.
3. Read rows 9.191 (`docs/open_decisions.md:301`), 9.170 (:280) and 9.75 (:195). 9.191 lists under the ruling "9.135's
   pH optimum and width per protein" and "the encoder's per-compartment pH sensitivity and activity width and its
   per-store calcium sensitivity". 9.170: "A parameter outside the set stays at the value it starts from, its sourced
   value where one is sourced." 9.75: "`calibrate_ph_sensitivity` is called by no trainer code, so the registered pH
   ceiling has been inert (sensitivity 1 against deviations of order 1e-11, as its own docstring warns)"; "the store
   calibration is wired on the first batch of a fresh run"; "whether the multiplier earns its parameters is a
   measurement, not a claim, so it ships off". Next: the encoder code.
4. Read `mechanistic_pathway_learning/models/linear_response_encoder.py` lines 415-463 (comment block and constants),
   936-986 (parameter construction), 1466-1552 (weights and the two calibrations), and
   `experiments/run_main_model.py` 2971-2979 (the only caller: the store calibration, on the first training batch,
   `train_indices[: arguments.batch_size]`, under `torch.no_grad()`, no label read). Showed: the sensitivity enters
   only as the product sensitivity x deviation; the pH calibration has no caller ("no trainer code calls it ... so in
   a run the sensitivity keeps its starting value and the ceiling is inert", lines 1504-1506); both docstrings say
   "then let training move it". Next: graph modules.
5. Read `graph/compartment_ph.py` (114 lines), `graph/calcium_stores.py` lines 1-40, `graph/compartment_resting_ph.py`
   (82 lines), and the headings of `docs/membrane_potential_constants.md` (710 lines; it holds the GHK constants and
   nothing on a pH sensitivity, a buffer capacity or a store content: searched for buffer, pH, proton, store, luminal).
   Showed: `compartment_ph.py:53-55` "Converting a deviation to pH units would need the resting proton concentration
   per compartment and a scale from the model's arbitrary units to molar"; `calcium_stores.py:27-28` "this multiplier
   is the second-order term, and whether it is worth its parameters is a measurement for the owner"; resting pH table
   licence "unverified" (BioNumbers 115761, `compartment_resting_ph.py:38-43`). Next: section 3 of the learnable
   parameters record.
6. Read `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` in full (146 lines). Section 3 item 4: "not
   built, so this removes a build rather than a parameter"; item 7: "`log_ph_sensitivity` and
   `ph_activity_width_logit`, two per compartment with a proton node, and `log_store_sensitivity`, one per calcium
   store". Next: the curation record of 8 December.
7. Read `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md` sections 0-2, 6-10. Showed (its section 1,
   measured on the Human-GEM model files, not on a graph build): 262 of 2,862 answered proteins carry a UniProt pH
   comment (9%), 252 with a numeric optimum parsed, 46 with no EC number; "The 2,605 proteins with no UniProt pH
   comment ... can only be reached through BRENDA or the literature"; tranche 1 is 29 proteins; stage 4 (another
   species) "not started"; widths: 9 readings from 4 proteins; the 71 BRENDA rows "Not traceable from what is in the
   repository". Next: the provenance of "15 of 31" and of the 71 rows.
8. Grepped the repository for "15 of 31", "71 BRENDA", "25 EC numbers". "15 of 31" appears as a statement only in
   `docs/item37_rulings_draft_2026-11-13.md:1842` and row 9.135; `ph_optimum_compartment_tracking_2026-12-07.md:487-491`
   already found "Neither pass found a record of how the 15-of-31 was counted ... entered in commit `fac771ef` (20
   November 2026), with no list of the classes". So neither count can be verified from the repository: both are
   reported as the repository's statement. Next: the planted controls' reading and the earlier passes on fallbacks.
9. Read `ph_optimum_controls_reading_2026-12-08.md` sections 0 and 7, and
   `ph_optimum_isozymes_and_brenda_2026-12-07.md` sections 0.2, 3, 4.3. Showed: on the planted worlds (53 proteins;
   "Nothing here is measured on v5") "with the head's gates free, no protein in any arm, world, seed or head has a
   centre located to within 1 pH unit"; on Bernoulli labels "the fit does no better than not moving, in every group";
   in the null world "the centre is taking up the planted gain differences". Isozymes record: orthologue agreement
   six cases, "three agree, two differ, one agrees roughly"; a naive predictor of 7.3 has "mean absolute error" "∼0.9"
   (`zaretckii2024approaching`, as that record quotes it). Next: measure what the other-species route adds (UniProt
   pH comments on non-human reviewed entries, matched to Human-GEM genes without a human comment), then BRENDA.
10. Fetched with `experiments/read_public_page.py` (saved under
    `data/raw/public_pages/ph_and_store_fixed_values_2026-12-27_pages/`, gitignored as `data/raw/` is):
    - Human-GEM v2.0.1 `model/genes.tsv`, `https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.0.1/model/genes.tsv`,
      20:39:35Z, 1,132,097 bytes, SHA-256 `7b37ce037f4f1e2a01d92547145ffadccd792ec4d84a82632c84ed39fa2fb3de`
      (the same first eight hex digits the curation record of 8 December gives for its copy, `7b37ce03...`).
    - UniProt REST stream, reviewed entries with a pH-dependence comment, all organisms: query
      `(cc_bpcp_ph_dependence:*) AND (reviewed:true)`, fields accession, reviewed, gene_primary, organism_name,
      organism_id, ec, ph_dependence; 20:40:10Z; 1,215,280 bytes; SHA-256
      `ed5b25d478a6907d44484541a46af30d7aedbb8520b63fc7b8ecc4f80fadd43f`. 5,734 entries.
    - The same restricted to vertebrates (`taxonomy_id:7742`): 20:40:00Z, 160,964 bytes, SHA-256
      `21cbdfc10607540f549bc5869c001328157acef74259218d4408db782298cfa9`. 850 entries.
    - Two first requests with the field name `cc_bpcp_ph` answered HTTP 400 (my wrong field name, not a refusal).
    - `https://www.uniprot.org/help/license` answered 200 with the site's script fallback page and no licence text
      (SHA-256 `ebc7d19b14d06213...`); UniProt's licence is therefore not re-read here; `docs/data_sources.md:62`
      records "CC BY 4.0" for the UniProt rows.
    Measured (run `run_r2764tx9we9rzmwt2d9s87styw`, Claude Science kernel; on the model file, not a graph build):
    2,848 gene rows, 2,839 distinct UniProt accessions; 262 Human-GEM proteins carry a human pH comment (the curation
    record's 262 reproduces), 253 with "Optimum pH ... <number>" wording. Of the 2,586 symbols without one, a
    non-human reviewed vertebrate entry with the same primary gene symbol and a pH comment exists for 135 (132 with a
    numeric optimum wording; mouse 55, rat 46, bovine 16, pig 8, chicken 7 entries); 120 if restricted to mouse, rat,
    bovine, pig, rabbit; 208 over all organisms (symbol matching outside vertebrates is not a test of "the same
    protein"). Matching by gene symbol is a proxy for orthology, not an orthology call. Hit list:
    `/home/claude/work/ph_store_pass/orthologue_ph_hits.csv` (scratch, not in the repository).
    Next: BRENDA's reach for the rest, by a sample of EC numbers.
11. Fetched UniProt reviewed human entries with an EC number (`(organism_id:9606) AND (reviewed:true) AND (ec:*)`,
    fields accession, gene_primary, ec; 20:41:00Z; 113,276 bytes; SHA-256
    `6560f62413f0d05c418a99716fae7a19eceebd01baa8af3f9cdb6a6b76ba7343`; 4,616 entries). Measured (run
    `run_getvgevrzbp22nejjvf17syaa4`): of 2,839 Human-GEM proteins, 2,149 carry an EC number in UniProt and 2,008 a
    complete one; 2,442 have neither a human pH comment nor a vertebrate same-symbol one, 1,680 of them with a
    complete EC number (988 distinct EC numbers) and 762 without (no BRENDA table can be looked up for those).
    Drew 40 of the 1,680 at random (Python `random.seed(9191)`, proteins sorted by accession; list in scratch
    `brenda_sample.csv`). Next: BRENDA pH Optimum table of each sampled protein's first complete EC number.
12. Fetched 35 BRENDA pH Optimum tables (`https://www.brenda-enzymes.org/all_enzymes.php?ecno=<EC>&table=pH_Optimum`,
    release line on the page "Release 2026.1  (March 2026)"), 2 s apart, 20:42Z to 20:45Z, all HTTP 200, plus one
    test table (EC 3.1.3.2) not in the sample. Each saved with its `.json` (address, time, SHA-256) in the pages
    folder; the fetch log with every address and hash is scratch `brenda_fetch.log`. First parse missed BRENDA's
    hidden sub-rows (rows with class `cell notopborder`); corrected, and the corrected parse matches the count of
    sub-row ids on all 35 pages (run `run_kkctsr61w8dja4nk51ejw6yn03`). Showed, over the 40 sampled proteins:
    a human row of any kind under the protein's EC number for 33; a human row that is not an "assay at" row for 20
    (Wilson 95% 0.35 to 0.65); a human non-assay row carrying the protein's own accession for 7 (0.09 to 0.32); a
    non-assay row of a listed mammal (mouse, rat, bovine, pig, rabbit, sheep, dog, guinea pig, macaques, horse,
    hamster, goat) for 26; human or such a mammal for 27 (0.52 to 0.80); no non-assay row from any organism for 8.
    Over the 35 tables: 1,215 rows, 429 "assay at" (35%), 183 human, 64 human with an accession.
    Scaled to the 1,680 (a sample estimate, not a count): own-accession 294 (147 to 537); human row with the isozyme
    not assigned 840 (591 to 1,089); human or mammal 1,134 (874 to 1,343). Next: one source on what sets a
    compartment's pH change per proton load (buffering), for block (b).
13. PubMed connector, search "intrinsic buffering power intracellular pH neurons" (7 records); a second search for a
    Physiological Reviews review of brain pH by author name returned nothing (my query was too long for PubMed's
    all-terms rule; not a finding of absence). Read the abstracts of PMID 9756546 (Ritucci et al. 1998, Am J Physiol
    275:R1152-63, doi 10.1152/ajpregu.1998.275.4.R1152), PMID 2585301 (Szatkowski and Thomas 1989, J Physiol
    409:89-101, doi 10.1113/jphysiol.1989.sp017486) and PMID 8930837 (Trapp et al. 1996, J Physiol 496(Pt 3):695-710,
    doi 10.1113/jphysiol.1996.sp021720). Saved copy of the connector's answer:
    `data/raw/public_pages/ph_and_store_fixed_values_2026-12-27_pages/pubmed_metadata_9756546_2585301_8930837_14973317.json`,
    SHA-256 `244aa56e46f322ab23f87d88dc1837111cbd5a3b6507f670d0c76db687ad4b13`. Abstracts only; no full text read.
    Showed: "Intrinsic buffering power (betaint) was the same in neurons from all regions (46 mM/pH U)" (rat medulla);
    "Intrinsic intracellular buffering power was 18 mM per pH unit" and activity-evoked falls in pH of "0.05-0.2 pH
    units", "0.3 pH units", "0.33 pH units", "up to 0.5 pH units" (rat dorsal vagal neurons); "the mean value for beta
    i was 10.4 +/- 0.6 mM" (snail neurones). So what sets the pH change per proton load is a measured quantity,
    in mM per pH unit, which the model has no molar proton load to apply it to.
14. Read `linear_response_encoder.py:1168` (the input weight starts at `-0.5 * math.log(propagation_channels)` in the
    log, not at 1), `:1875-1877` (the two weights multiply the state after the settle), row 9.118 (state "a fraction
    of rest", "Keep the fraction", 24 December 2026) and row 9.110 (correction: "with the input weight fixed at 1 and
    the seed given as a fraction of activity (a knockout is -1), the field is a fractional deviation").
    Measured (run `run_9yhwq9wf9ccmw70frgq79swk6x`): script parse of UniProt's human optima for Human-GEM proteins,
    250 of 262 parsed: median 7.50, quartiles 6.50 to 8.00, tenth to ninetieth percentile 5.29 to 8.75, 30% within
    0.5 of 7.2, mean absolute distance from 7.2 of 1.06. Arithmetic: at the calibration target 0.5 the pH shift is
    -0.176 (argument +0.5) or +0.301 (argument -0.5), and the weight at width 1.5 is 0.986 or 0.960.
    Next: write the report's three sections.
15. Wrote the report, `ph_and_store_fixed_values_2026-12-27.md`, sections 0 to 5 and the bibliography section.
    Then checked every `path:line` it cites against the files. Corrections to this log's step 5: the sentence
    "Converting a deviation to pH units ..." is at `graph/compartment_ph.py:50-51`, not 53-55, and "this multiplier is
    the second-order term" is at `graph/calcium_stores.py:28`. The report carries the corrected lines. The authors'
    initials of the three PubMed records were read from the saved connector answer (Ritucci NA, Chambers-Kersh L, Dean
    JB, Putnam RW; Szatkowski MS, Thomas RC; Trapp S, Lückermann M, Brooks PA, Ballanyi K). Neither file uses the
    word the wording rule excludes. Finished. Nothing committed, nothing pushed, no other repository file edited;
    saved pages are under `data/raw/public_pages/` (gitignored).

## Second task, 27 December 2026: the case on 9.135 made to the owner

16. Model check before any step: this pass runs on Fable 5.2 (`claude-fable-5-2`), as its session states; no
    fallback. The coordinator's message: the owner "is not convinced" by block (a)'s recommendation and asks for the
    case to be made directly, five objections to be met head on, a one-sided case being worth nothing. The report and
    this log are now committed and append-only; a new dated section is appended, nothing above it is edited. Next:
    re-read the controls reading's sections on what the worlds do and do not cover, and row 9.191 as it now stands.
17. Read row 9.191 as it stands at `a1f16477` (`docs/open_decisions.md:301`): it records this pass's block (a) as
    "a protein with none takes no pH weight and is flagged rather than frozen at its compartment's resting pH, which
    **departs from 9.170's "stays at the value it starts from" and needs its own ruling**". Re-read
    `ph_optimum_controls_reading_2026-12-08.md` sections 3.4 and 5. Showed: 5.1 "a failure here is informative; a pass
    would not transfer"; 5.4 "The algebraic one (one-value proteins under an inert deviation) holds on any graph,
    being a property of the form"; 5.3 "Not tested at all ... The real graph"; 3.4 "the fitted centres do not help
    held-out prediction, and in two normalised live arms they hurt it". Next: work the two fallbacks (frozen centre
    against no weight) through the code's own form, and count how many proteins the two differ on.
18. Worked the form `w = exp(-((pH - c)/width)^2)` by hand: for an enzyme a distance d from its optimum whose
    compartment shifts by s, the true change in log activity is -(2ds + s^2)/width^2; a curve centred at rest gives
    -s^2/width^2; no weight gives 0. The s^2 term does not depend on the centre. So the rest-centred curve misses
    the first-order term and no weight misses both. This goes against the second half of my own recommendation.
19. Measured (run `run_bc8n3fm23q3qm6hvympv2tre7z`; Human-GEM v2.0.1 `genes.tsv`, saved copy SHA-256 `7b37ce03...`,
    column `compartments`, which is the model file's own annotation (SwissProt, CellAtlas, DeepLoc2) and not the
    sourced localisation row 9.135 rules; resting values from `graph/compartment_resting_ph.py`, "Inner mitochondria"
    read as the letter `i`, "Cell membrane" given no value): of the 2,442 proteins with no human or vertebrate
    UniProt comment, 1,839 sit at one resting value, 442 at two or more, 161 have no mapped compartment. For the 442,
    the frozen mean's weight in the compartment farthest from it has a median of 0.93 at width 1.5; it is below 0.9
    for 197, below 0.7 for 53 and below 0.5 for 53; 57 of the 442 include the lysosome. At width 0.7: median 0.72,
    198 below 0.7, 88 below 0.5. Learned pairs if built for all 2,442: 4,884 parameters. Arithmetic in the same run:
    d = 1.06 and s = +0.3 or -0.3 give a true ratio of 0.724 or 1.275 against 0.961 rest-centred; static factors at
    width 1.5 for d = 2.8, 1.6, 0.4, 1.25 are 0.031, 0.321, 0.931, 0.499; a centre 0.15 to 1.02 from rest is a factor
    of 0.990 to 0.630. Next: append the case to the report.
20. Appended section 6 to the report ("The case on decision 9.135, made to the owner"), sections 6.0 to 6.9. Outcome:
    the first half of the recommendation stands (the learned pair is not built); the second half is withdrawn ("no pH
    weight" for an unsourced protein) in favour of 9.170's start value, flagged, because on the encoder's own formula
    a rest-centred curve is never worse than no weight and a frozen mean is the least discount consistent with one
    optimum per protein. Weakest point named: the case against the learned pair beyond the algebra rests on three
    planted worlds of 53 proteins. Nothing above section 6 was edited; no other repository file touched; nothing
    committed or pushed; no new page fetched. Finished.
