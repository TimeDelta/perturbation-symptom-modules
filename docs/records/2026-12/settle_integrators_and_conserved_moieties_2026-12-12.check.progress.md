# Progress log: substance check of settle_integrators_and_conserved_moieties_2026-12-12.md

Check pass on Fable (`claude-fable-5-2`), 12 December 2026. Writes only this log and the `.check.md` beside it.

- Step 1. Read the record in full (sections 0 to 8) and `derivation_checks_output.txt`. Next: the mechanical
  check's log (`.mech.progress.md`), the pass's progress log, then the saved pages in the scratch folder.
- Step 2. Read the mechanical check's log (`.mech.progress.md`, Opus, round 1): identifiers and word-for-word
  quotation are its work and are not repeated here; its points taken over as leads (the "a desensitization of the
  5-HT1A receptor" attribution; K2's e = 0.9 line at a 90 per cent loss printing x8.1e16). Pass folder
  `.../scratchpad/fable_queue_1212/SETTLE-INTEGRATORS_pages/` exists with the saves. Checked K1 to K4 by hand
  (algebra): K1 conserved (+0.667, -0.167), loss from A (0, -0.5), loss from B (+1.0, 0) correct for linear
  interconversion with a zero-order source and first-order loss; K2 numbers correct (2.25, 1.125, 2.0); K4 residual
  1/(1 + k/l) correct. Leads so far (to test against the sources): (a) 2.3/A1 "every pool, by type" generalises a
  one-inflow, one-consumer, fixed-supply derivation; (b) GABA "product-inhibition edge on the decarboxylase" may not
  be named by the source; (c) ADRA2A named where the source may say only alpha-2; (d) ubiquinone "mostly oxidised"
  against what the three sources carry; (e) Sharma's "hours" quote used as a clock; (f) biopterin synthesis feedback
  (GFRP) listed as "not read"; (g) C1 hard end of range against Ma's soft approach to the bound. Next: re-read the
  saved abstracts for the 2.2 table (Czachura, Le Poul, Szabo, Hengen, Slomowitz, Sharma, Petroff, Leinekugel).
- Step 3. Re-read the saved abstracts (Europe PMC saves and `pubmed_connector_abstracts_2026-12-12.md`) for the 2.2
  table. Findings:
  - Le Poul 1995 (127a777ad2032940.txt, PMID 7477436): unchanged [3H]8-OH-DPAT and [3H]WAY-100635 binding is read by
    the authors as "suggesting that neither the density nor the coupling of these receptors to G-proteins were
    probably altered". The record's "the moved quantity is receptor coupling" (2.2 row, 2.5, 2.6, A2, the
    `couples_primary` mapping) is therefore not what this source says; it says the opposite about G-protein coupling.
    BLOCKING candidate. Second sources to try: GTP-gamma-S studies after chronic SSRI (Hensler 2002; Castro 2003).
  - Szabo and Blier 2001 (ff0ffeead398e81d.txt, PMID 11422448): 68% at 2 days (2.5 mg/kg), 66% at 7, 80% at 21;
    clonidine effect on NA neurons "unchanged". Supports "no recovery". Says "alpha2-adrenoceptor", no subtype: the
    record's `PROTEIN:ADRA2A` is not named by the source (the record withheld a gene for the opioid row on the same
    ground). Their second 2001 paper (PMID 11750178, same save, listed "read and not used") reports the high-dose
    clonidine effect attenuated in hippocampus (heteroreceptor), low-dose (autoreceptor) not.
  - Sharma 1975: "activating and deactivating neural circuits hours after the initial event" is the abstract's closing
    speculation about memory, not a measured time course; the abstract's own words for the time course are "delayed
    in onset and relatively stable". 2.5's clock "hours" and 0.6's "(hours)" are not measured in what was read. The
    abstract does not say activity or cAMP returns to control, yet 0.3 lists the cyclase under "near-perfect
    adaptation is measured".
  - Petroff 1996/1998: the synthesis reduction is hedged by the authors ("suggest", "may", "appear"); no source read
    names the decarboxylase or product inhibition. 2.3 labels the counter-case "Measured". Two patients' GABA fell
    over 1 to 2 years (not a settled level).
  - Leinekugel 1992: quotation in context; measured is turnover of fed substrate against residual activity in
    fibroblasts; "no settled state below threshold" is the model's (the abstract speaks of "substrate accumulation
    rates"), so 2.6's "measured physiology" for the absence of a steady state is one step past the source.
  - Czachura 2000, Hengen 2013, Slomowitz 2015: support what they are cited for.
- Step 4. Re-read Karin 2020 full text (pubmed_connector_fulltext_PMC7364861.json) around the quotations. The
  model's exactly adapting quantities under a held stressor are CRH and ACTH: "The enlarged functional masses result
  in elevated cortisol levels during the stress period, but in adapted (that is, baseline) levels of CRH, ACTH".
  Equations (6)-(10) give x1 = x2 = 1 at steady state and cortisol x3 raised with u. The record's quotation "cortisol
  returns to baseline levels but ACTH remains blunted" is from the stages AFTER over-activation stops (withdrawal),
  i.e. recovery after a pulse, which 2.2 note 6 itself says is not adaptation. So 0.3 and the 2.2 row "Stress axis,
  cortisol ... under sustained drive" misstate the source. BLOCKING.
- Step 5. Ma 2009 full text: quotations in context (NFBLB, B a fraction, saturation removes B from its own rate).
  Near the ends of B's range the restoring force returns over a scale K, so the source's shape is smooth near the
  ends, not a hard clip; C1 is the K -> 0 idealisation. Harrison and May 2009: quotations in context; the share is
  plasma. Ubiquinone: Aberg says brain and lung are exceptions to "70-100%" reduced (not that brain is mostly
  oxidised; value not read); Dominiak's ratios are "under fully oxidizing conditions" and give heart tissue 0.25 and
  heart mitochondria 0.24, so by that method heart is mostly oxidised too; Vitvitsky is relative (heart against
  brain). "Brain mostly oxidised, unlike heart, liver and kidney, agreed by three sources" overstates; 0.9 says two
  sources, 3.3 says three. Liu 2018: "consumed largely by PARPs and sirtuins" is "In cell lines".
  Next: repository side (row 9.167, analysis A13/B3/C5, timescale record keys, 5 December records on 5-HT1A).
- Step 6. Repository side. Row 9.167 (2), the analysis's A13, B3 and C5, and the timescale record's rows read: the
  record represents them fairly. One omission: the timescale record's glutathione row holds two whole-pool numbers,
  "about 13 h in rat brain [N13]" and "mouse brain half-life 59.5 to 79.1 h [N23]" (its line 116; "13 to 60 h" at
  line 135); the record carries only the 13 h. The 5 December receptor record holds no 5-HT1A coupling evidence
  (binding and recovery half-lives only), so the "coupling" claim has no support there either.
- Step 7. Second sources tried through `experiments/read_public_page.py` on Europe PMC's REST search (five
  searches, 18:57 to 18:58 UTC; saves with address and SHA-256 in
  `.../scratchpad/fable_queue_1212/CHECK-SETTLE-INTEGRATORS/pages/`: 44ca50cfa6da384e.txt, e9dcc666648c1396.txt,
  652060b3f5ca7fab.txt, 8e7c677594e338aa.txt, d5d7410c92e18e98.txt). Abstracts only; none is in a
  `docs/references.bib` entry; all need a full read before use.
  - Castro, Diaz, del Olmo, Pazos 2003, Neuropharmacology 44:93 (PMID 12559126): chronic fluoxetine, 5-HT1A density
    unchanged, 8-OH-DPAT-stimulated GTP-gamma-S binding in dorsal raphe "+3.7 vs. +31.2% in vehicle"; "desensitization
    of 5-HT(1A) autoreceptors occurs at G protein level". Supports "coupling" and disagrees with Le Poul's reading.
  - O'Connor, Porrino, Davies, Childers 2005, JPET 313:510 (PMID 15644432): chronic monoamine-transporter blockade
    reduced D2-, 5-HT1A- and alpha-2-stimulated GTP-gamma-S binding (regions not in the abstract). Bears against
    "the alpha-2 receptor does not adapt" as a statement about the receptor.
  - Rimvall, Sheikh, Martin 1993 (PMID 8419546); Rimvall and Martin 1994 (PMID 8133268); Sheikh and Martin 1998
    (PMID 9669322): raised GABA under the transaminase inhibitor lowers GAD67 PROTEIN by 75 to 80% with mRNA
    unchanged ("decreased translation ... and/or a change in the stability"); "both GABA and GAD67 protein levels
    reached new steady-state levels after two to four daily injections" (rat). So the cap's named mechanism is a
    protein-level route, not product inhibition of the enzyme, and a settled state is measured in rat.
  - Yoneyama and Hatakeyama 2001 (PMID 11274478), Maita et al. 2004 (PMID 15448133), Yoneyama et al. 2001 (PMID
    11361142): GFRP "mediates feedback inhibition of GTP cyclohydrolase I activity by ... BH4". Answers the record's
    not-settled item 7 for biopterin in the affirmative (enzyme level; tissue expression not read).
  - El Mansari, Okamoto, Blier 2026, J Psychopharmacol 40:1997 (PMID 42678081, open access): 14 days of escitalopram,
    then 2 days off: "a marked increase in the suppressed firing rate of NE neurons and a doubling of the normalized
    firing rate of 5-HT neurons". A measured case for the record's unmarked "would be over-active on stopping".
- Step 8. Writing the check report. No fallback from Fable occurred and no reply was stopped.
- Step 9. Report written: `settle_integrators_and_conserved_moieties_2026-12-12.check.md`. Four blocking findings
  (B1 Karin cortisol; B2 5-HT1A "coupling" against Le Poul; B3 GABA cap mechanism; B4 pools "by type"), eleven
  non-blocking (N1 to N11). Finished. Nothing else was edited.
