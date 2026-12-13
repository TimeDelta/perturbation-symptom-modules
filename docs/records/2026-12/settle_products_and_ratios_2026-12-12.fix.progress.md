# Fix pass progress: `settle_products_and_ratios_2026-12-12.md`

Model: Fable 5.2 (`claude-fable-5-2`), named by the system prompt, checked before any work. 12 December 2026.
Task: apply the six blocking findings (mechanical B1, B2; substance B1 to B4). Edits only the record. No commits.

- Step 1. Read the record in full (718 lines), the substance check (`.check.md`) in full. Next: mechanical check, its
  progress logs, find the saved pages and the check's saved full texts, re-read sources.
- Step 2. Read the mechanical check (`.mech.md`, B1 and B2) and both check logs. Saved pages are in the scratchpad
  `fable_queue_1212/SETTLE-PRODUCTS_pages/pages/`; the check's full texts in scratchpad `check_settle_products/`.
- Step 3. Sources re-read. Saved abstracts (pass folder `pages/`): Hackett 2016 (`8ceee872d8e1faaa.txt`), Park 2016
  (`6acbc71d11f4c3aa.txt`), McShane 2016 (`8ba367ad2809d6ec.txt`), Ishikawa 2017 (`1369ed6c921085dd.txt`), Taggart and
  Li 2018 (`a31c4eda78e9b95d.txt`), Christopoulos and Kenakin 2002 (`271d01f1de72dbf4.txt`), Schwanhäusser 2011
  (`a6bdb2e9838cae20.txt`), Thiele and Palsson 2010 (`c51cfb098bc3566c.txt`), Robinson 2020 (`9c4f699cbc30775a.txt`),
  Sacher 2011 (`653a51b7e1a6d2c8.txt`), Kacser and Burns 1981 (`ef7188ee4c8e2ca5.txt`). All carry abstracts; the three
  the mechanical B2 names were read as abstracts, as section 8 says. Sacher's "raise levels of multiple monoamines" is
  its background sentence; no threshold of inhibition is in it.
- Step 4. The check's three full texts re-read around each sentence the check quotes, in its saved copies
  (`hackett2016_pubmed_connector_PMC5414049.json`, sha256 9ea5e92e...; `park2016_pubmed_connector_PMC4912430.json`,
  sha256 7f2f178e...; `pages/7d55bbf2af67e605.txt.plain`, Ishikawa PMC5266272). Every sentence the check quotes is
  there word for word (the R^2 carries superscript markup in the saved copy). Hackett: the rate law is applied to
  "all reactions" (56 with data), the form is "an extended form of the convenience kinetics rate law"; 17 reactions fit
  without regulation, 29 with. Park: two thirds of sites above Km; cofactors saturating; central carbon near Km;
  degradative enzymes below Km. Ishikawa: 10 per cent against 33 per cent, "other rules"; Rbg1-Tma46 complex level
  moved with TMA46 copy number. Next: `configs/curated_drug_targets.csv` count, then edits.
- Step 5. Counted in this worktree's `configs/curated_drug_targets.csv`: 70 rows with POSITIVE ALLOSTERIC MODULATOR,
  all 70 on GABR genes (the check's figure holds). Draft row 7 of `non_sum_aggregators_2026-12-09.md` reads "ALL-OF
  (min or product) over members" (line 228), so the draft leaves it open. Recomputed the excess-member case with K3's
  law: K = 0.001, rest A = 2, B = 1 gives 0.9990; A = 1, B = 1 gives 0.9689; change -0.030 (product -0.5).
- Step 6. Edits applied to the record by anchored replacement (38 replacements, each anchor matched once; script and a
  copy of the record before the fix in scratchpad `fix_products/`: `apply.py`, `record_before_fix.md`). By finding:
  - **Mechanical B1 (row 10). Fixed.** The bullet now names what section 4.2 holds (Jones 1998; Fritze 2017) and says
    that for monoamine oxidase A section 4 holds only Sacher's occupancy, the threshold being given by no source read.
  - **Mechanical B2 (rows 1 and 5). Fixed.** Both lines now say the three works were read as abstracts and are not
    relied on, pointing to section 8; "full texts not read" kept.
  - **Substance B1 (Hackett). Fixed.** Row 1's bullet relabelled from "Measured" to an assumed form, adequate for half
    of 56 reactions, with the full-text sentences quoted; section 1's table row 1; section 8 "Independence" (rows 1 and
    2 now rest on one source for the form); section 1 "How firm".
  - **Substance B2 (Park, K1). Fixed.** Row 2's bullet rewritten with the four full-text qualifications; a new bullet
    states K1 as conditional (fixed input, one irreversible consumer), withdraws the attribution, states the conflict
    with the Kacser-Burns reading (needs e above 0.5) and the reconciliation as an inference; conditions added in
    section 2, row 10, section 4.2 (heterozygote bullet marked as the record's derivation) and section 5 "Sized".
  - **Substance B3 (complex). Fixed.** Row 7 rewritten: minimum labelled inferred from K3 under tight binding; what
    McShane and Ishikawa measure (orphan degradation, a subset; 10 against 33 per cent; "other rules"); Ishikawa's
    abstract sentence and the Rbg1-Tma46 result quoted; McShane against Taggart-Li recorded as a disagreement; the
    excess-member case derived (-0.03 against -0.5); narrowing bullets of 4.3 and 5 given their condition (complete
    loss, or every member limiting at rest); the case added to "Sized"; section 1 table and prose; option 1 of section
    6; sections 7, 8, 9.
  - **Substance B4 (modulator). Fixed in wording; the channel-class source is recorded as owed, not found.** The two
    headlines (section 1, section 5) reworded to the conditional; row 5 says the source is one abstract of a GPCR
    review, quotes "altered binding and/or signaling properties", and says the 70 held rows sit on GABA-A subunits
    with no source read for that class; sections 6 (options 4 and 7), 7, 8, 9. Reason for not finding the source in
    this pass: the task is to apply the findings; a new source would enter the record unchecked, and the check itself
    lists it as owed.
  - Also: a dated correction note at the head; section 8's table marks the three works whose full text the check read
    and where the copies are; section 9's "No check pass has read this record" replaced by the true state.
- Step 7. Answered, not changed: the substance check's remark under B3 that the fall of the tagged complex on raising
  RBG1 "does not test any law" is kept in the record as the check's inference, marked so, since no source says it. The
  checks' non-blocking findings (mechanical N1 to N8, substance N1 to N15) were not applied, except that the reworded
  sentences of sections 1 and 5 no longer say the draft treats the product as the complex's default (substance N1),
  because the sentence had to be rewritten for B3 and B4 and the draft row was re-read (step 5). `_checks.py` and
  `_checks.txt` were not edited; the -0.030 value is written out in the record and is not in the script.
- Step 8. Verification. Every quotation added (23 fragments) was compared by script (`fix_products/qc3.py`) with the
  saved abstracts, the check's three saved full texts and the draft table: all found word for word (en dash and
  whitespace normalised). Bold markers pair. The record is 865 lines (was 718). No commit made.
  Citations: no work added or removed. Quotations added from Hackett 2016, Park 2016 and Ishikawa 2017 full texts and
  from the abstracts of Ishikawa, McShane (extended), Taggart and Li, Christopoulos and Kenakin (extended); Hackett,
  Park and Ishikawa are now cited to full text as well as abstract. No existing quotation was altered in its words;
  the Taggart-Li and McShane quotations were re-cut longer.
- Done.
