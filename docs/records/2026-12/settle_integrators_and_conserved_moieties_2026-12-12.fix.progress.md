# Progress log: fix pass on settle_integrators_and_conserved_moieties_2026-12-12.md

Fix pass on Fable (`claude-fable-5-2`), 12 December 2026. It applies the blocking findings of the mechanical check
(`.mech.md`, B1) and of the substance check (`.check.md`, B1 to B4). It edits only the record; no commit.

- Step 1. Read the record in full, `.check.md` and `.mech.md`. The record is registered `append_only: false` ("the
  pass may still revise it"), so corrections are made in place and each corrected place carries the date, as the
  fix pass on `saturation_resting_concentrations_2026-12-12.md` did. Next: re-read the saved sources for each
  finding (Czachura, Le Poul, Karin full text, Petroff and Mattson, Leinekugel, and the check's saves for Castro and
  Rimvall) before editing.
- Step 2. Re-read the saved sources (pass folder `.../fable_queue_1212/SETTLE-INTEGRATORS_pages/`, check folder
  `.../fable_queue_1212/CHECK-SETTLE-INTEGRATORS/pages/`). What each showed:
  - Czachura and Rasmussen 2000 (`bbe969bf3369e57c.txt`, PMID 10997729): holds "indicating a desensitization of the
    5-HT1A receptor during this period", from a shifted dose-response to 8-OH-DPAT; names no site. Mechanical B1
    confirmed.
  - Le Poul et al. 1995 (`127a777ad2032940.txt`, PMID 7477436): holds "as early as after a 3-day treatment", "At no
    time", "approximately 40%" and "60-80%" of recorded neurons, and "suggesting that neither the density nor the
    coupling of these receptors to G-proteins were probably altered". Does not hold Czachura's phrase. Substance B2
    confirmed: the authors infer no change in coupling.
  - Castro et al. 2003 (check save `44ca50cfa6da384e.txt`, PMID 12559126, abstract only): density unchanged;
    8-OH-DPAT-stimulated GTP-gamma-S binding in dorsal raphe "+3.7 vs. +31.2% in vehicle"; "fluoxetine-induced
    desensitization of 5-HT(1A) autoreceptors occurs at G protein level". Disagrees with Le Poul's inference.
  - Karin et al. 2020 full text (`pubmed_connector_fulltext_PMC7364861.json`): "The mass growth causes a return to
    baseline of hypothalamic CRH and ACTH, due to negative feedback by cortisol"; "The enlarged functional masses
    result in elevated cortisol levels during the stress period, but in adapted (that is, baseline) levels of CRH,
    ACTH"; the record's cortisol quotation sits in the passage on the stages "after HPA over-activation stops".
    Substance B1 confirmed.
  - Petroff et al. 1996, Petroff and Rothman 1998, Mattson et al. 1994 (`defa3bf02710cf8f.txt`): plateau measured;
    reduced synthesis hedged ("suggest", "may", "appear"); no enzyme and no product inhibition named; "a gradual
    decrease in brain GABA in two patients over 1 to 2 years". Substance B3 confirmed.
  - Rimvall, Sheikh and Martin 1993; Rimvall and Martin 1994; Sheikh and Martin 1998 (check save
    `652060b3f5ca7fab.txt`, abstracts only): GAD67 protein down 75-80% with mRNA unchanged, GAD65 unchanged, total GAD
    activity down 30% (1993); "both GABA and GAD67 protein levels reached new steady-state levels after two to four
    daily injections" (1994). Not in the check: total decarboxylase activity fell by only 30% in the 1993 abstract, so
    the abstracts do not show that the fall in GAD67 by itself accounts for the plateau; recorded in the row.
  - Leinekugel et al. 1992 (`127a777ad2032940.txt`, PMID 1348043): measured is turnover of fed substrate against
    residual activity in fibroblasts; "substrate accumulation rates" belong to the model's discussion. B4's related
    point confirmed.
  Next: edit the record, one finding at a time, by anchored replacement.
- Step 3. Edited the record by anchored replacement (each anchor matched once; script
  `.../scratchpad/fable_queue_1212/FIX-SETTLE-INTEGRATORS/edits1.py`). Every corrected place carries "12 December
  2026". By finding:
  - **Mechanical B1 (fixed).** Section 2.2, raphe row, "what stayed moved": "(Czachura and Rasmussen 2000 ...)" now
    follows "a desensitization of the 5-HT1A receptor"; Le Poul's citation now covers only its own quotations. The
    spliced "unchanged "at no time"" was rewritten so that the fragment ("At no time") reads as in the source.
  - **Substance B1 (fixed).** Section 0 item 3: the adapting quantities are CRH and ACTH; cortisol stays raised while
    the drive is held. Section 2.2 stress-axis row: title, "what returned" (new quotation: "The mass growth causes a
    return to baseline of hypothalamic CRH and ACTH, due to negative feedback by cortisol") and "what stayed moved"
    (the masses and cortisol; new quotation: "The enlarged functional masses result in elevated cortisol levels
    during the stress period, but in adapted (that is, baseline) levels of CRH, ACTH"); the earlier cortisol
    quotation kept and placed as the stage after the over-activation stops. Note 6 of 2.2 says so; new note 7 gives
    the third pattern (a quantity adapts while the one downstream stays moved). Option A2 and question 1 describe
    the stress axis the same way. Grade unchanged (a model, one source).
  - **Substance B2 (fixed).** Raphe row: states the measured thing (reduced functional response, binding unchanged),
    Le Poul's own inference and Castro et al. 2003's contrary measurement side by side, the disagreement recorded
    and not settled; the `couples_primary` mapping marked as resting on Castro et al. 2003 (abstract only) and not
    proposed until both are read in full; the 40% and 60-80% of neurons kept in the row and added to option B1.
    "Coupling" replaced by "response" in section 0 item 3, 2.4 (two places), 2.5 (row label and closing paragraph),
    2.6 C5 and option A2. 2.6's "within measurement, zero" replaced by "not settled", pointing to 2.2 note 4.
    Section 4 gains item 9 (the site; reads owed).
  - **Substance B3 (fixed).** GABA row: synthesis marked as the authors' hedged inference (Petroff et al. 1996
    sentence added), the two patients whose GABA fell over 1 to 2 years added, "mechanism not named in the human
    sources read", the rat abstracts quoted, and the graph cell changed from the product-inhibition edge to "no edge
    is named"; noted that total decarboxylase activity fell by 30 per cent, so the abstracts do not show GAD67 by
    itself accounts for the plateau. 2.3's counter-case no longer opens "Measured ... inhibits"; its last sentence
    now reads "the cap is whatever a source names". 2.5 gains a days-scale row (GAD67 amount, Rimvall and Martin
    1994) and section 0 item 6 names it. Section 4 item 8 reworded; item 10 added. Section 7 gains a block for
    Castro 2003 and the three Rimvall/Sheikh/Martin abstracts (identifiers, saves, "none read in full").
  - **Substance B4 (fixed).** Section 0 item 4, the 1.1 table row (ii) and the paragraph under it, 2.3 (heading,
    a dated opening paragraph with the three conditions, the "Inferred, for the graph" paragraph), 2.4's pool
    bullet, 2.6 B3 (2), option A1, "the sources favour", and question 1 now carry the conditions (supply independent
    of the level, a single consumer, every sink in the graph), the size of the evidence (one derivation, one
    fibroblast abstract, one counter-case) and the note that A1 applied by type where supply sees the level is the
    less physiological version and needs a recorded justification. Related point: 2.3's Leinekugel paragraph, 2.6 B7
    and question 4 now mark the absence of a settled state as inferred from a measured turnover threshold. Section 4
    gains item 11.
  - Header: a dated paragraph says what was corrected and where. Section 6's map: "six notes" to "seven notes".
- Step 4. Verified after editing: the 20 quotations touched or added are word for word in the saved sources (script
  comparison after whitespace folding; hyphen U+2010 folded for Karin); the word the owner asked not to be used
  occurs 0 times in the record and in this log; new prose lines rewrapped.
- Answered, not fixed:
  - The record's first line says a record is corrected by a dated addition. The record is registered
    `append_only: false` until filed, so the corrections were made in place with the date and, where a conclusion
    changed, the earlier wording named beside it. If the session wants them as an appended section instead, the
    list in step 3 is the content.
  - The checks' non-blocking findings (substance N1 to N11, mechanical N1 to N9) are outside this pass's brief and
    are untouched, except that mechanical "outside the remit" (the "at no time" splice) fell inside the B1 cell and
    was repaired with it. Still standing in the record: Sharma's "hours" clock (N1), `PROTEIN:ADRA2A` and "one
    family" (N2), "would be over-active on stopping" unmarked (N4), the ubiquinone summary (N5), glutathione's
    slower number (N6), the biopterin regulation term (N7, N8), C1's hard clip (N9).
  - `derivation_checks.py` and its output were not changed (K2 is correct for its case; the record now states the
    case's conditions).
- Citations and quotations changed: yes. Added works: Castro et al. 2003 (PMID 12559126), Rimvall, Sheikh and
  Martin 1993 (PMID 8419546), Rimvall and Martin 1994 (PMID 8133268), Sheikh and Martin 1998 (PMID 9669322), all
  abstracts only, no `docs/references.bib` entry, licences not verified. Added quotations: two from Karin et al.
  2020, one from Le Poul et al. 1995, one from Petroff et al. 1996 (two fragments), two from Castro et al. 2003,
  four from the Rimvall abstracts, one from Leinekugel et al. 1992. One citation added to an existing quotation
  (Czachura and Rasmussen 2000). The mechanical check of the new quotations and identifiers is owed (Opus).
- No commit. Nothing but the record and this log was written in the worktree. Model: Fable throughout; no fallback,
  no stopped reply.
