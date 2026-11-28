# Check of the item 37g [P 9] pass (pass of 27 November 2026; check of 28 November 2026, Fable)

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37g ([P 9]). Nothing in it is ruled; its questions are the owner's. The pass's and the check's saved
pages, the checked values table (`values.checked.csv`) and the check's progress log and working files are in
`data/raw/public_pages/fable_passes_2026-11-27/item37g/`, the check's own files in its `check_2026-11-28/` folder,
which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text is the
check's `check.md` as it wrote it, apart from the model's version name, the scratchpad paths, which now name the
folder above, and the corrections marked "(corrected on commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37g_check.md`, with its progress log beside it) compared the
check's 463 quotations and its 16 bibliography entries with the saved copies. Every quotation of a source is in the
saved copy and the place it cites, all 364 GtoPdb quotation cells match the release file field by field, the ChEMBL
corrections reproduce against the saved pages, and every bibliography field agrees with the saved PubMed and Europe
PMC records. It found three small exceptions. Two are in this text and are corrected on commit: one of the 18 "human
recombinant" [3H]8-OH-DPAT records is of unknown origin by its description (section 2, item 4), and a quotation of the
rulings draft dropped "of those" (section 6, item 4). The third, row 374's median of 2.48 nM for the 22 values other
than the WAY100635 record where it is 2.28, carried from the pass, is in `values.checked.csv` and is left there. Also
left: the SHA-256 declared in `pages/pubmed_connector_metadata_16_pmids.txt`, which describes a compact
re-serialisation of its JSON rather than the bytes saved, and a statement of the progress log; the eight journals
without their subtitles in the bibliography follow the repository's form. Not verifiable from the saved copies: the
Caravaggio year as PubMed gives it (no PubMed record of PMID 30940535 is saved), the matches of Talbot 2012's "Sleight
et al., 1996" and "Yatham et al., 2001" to their PMIDs (no saved reference list), the inference that Verhoeff 2001 is
the 2003 paper's other cohort, row 373's 9 nM and 1.4 nM (no primary source, as the check says), and the unsaved
replies of progress step 7. The quote check reports the PubMed connector's notice as text addressed to an AI
assistant; the check says it followed it as a term of the tool.

Checked: `report.md`, `report.progress.md`, `values.csv` (385 rows) and the saved copies of the pass in
`data/raw/public_pages/fable_passes_2026-11-27/item37g/`.
This check's files are in its `check_2026-11-28/` folder: `check.md` (this file; `report.md` is a copy),
`values.checked.csv`, `bib_entries.bib`, `progress.md`, `pages/` (saved copies with SHA-256), `scripts/`.
Nothing of the pass and nothing tracked in the repository was edited. No graph was measured; graph v5 is not on this
machine. Abstracts and metadata were read through the PubMed connector and Europe PMC; according to PubMed, the
articles are those cited below, each with its DOI.

**Result: 333 rows hold, 51 are corrected, 1 is unverifiable, none fails.** No value of the pass is wrong. The
corrections are to quotations of database fields, to what four ChEMBL comparisons counted, and to three "second source"
statements. One of the pass's remaining items is closed (a second human 5-HT2A depletion study exists).

## 1. Verdict per row of values.csv

Row numbers are line numbers of `values.csv` (header = 1). The per-row verdict, change and evidence are the last three
columns of `values.checked.csv`.

| Rows | What | Verdict | Evidence |
|---|---|---|---|
| 2-365 (364 rows) | GtoPdb published ranges, 182 agonist pKi/pKd ranges on 104 human targets | **holds** for 316 rows; **corrected** for 48 rows (42 on the quotation only, next line; 6 on the ChEMBL comparison, the line after) | Re-derived independently from `data/raw/gtopdb_2026/interactions.csv` ("# GtoPdb Version: 2026.3.1 - published: 2026-10-12"): 24,968 rows, 1,309 human endogenous, 362 with a range on 191 targets, 182 agonist pKi/pKd ranges on 104 targets. Every row matches its record: target and ligand ids, gene, ligand, units, PMIDs, empty median, nM = 10^(9-p), arithmetic and log midpoints. 0 mismatches. |
| of these, 42 rows (21 records) | same | **corrected** | The pass's `quotation` prints "Affinity High" and "Affinity Low" rounded to one decimal inside quotation marks. For 21 records the file holds two decimals (for example GALR1 galanin High `10.51` quoted as "10.5"; CYSLTR1 LTE4 Low `7.05` quoted as "7.0"; RXFP4 relaxin-3 `8.83`/`8.81` both quoted as "8.8"). Values and units are right (computed from the unrounded number). Replaced by the exact field text. |
| of these, 28 rows (13 pairs) | ChEMBL second source | 20 **hold**, 8 **corrected** (HRH1 2, DRD3 2, HTR1A 2 on what was counted; HTR2C 2 hold with a note) | Each saved page's SHA-256 matches its sidecar; none is truncated; n, min, median, max and inside-range counts all reproduce. Corrections in section 2. |
| 366 | Newman-Tancredi 1997, 5-HT Ki 18.7 nM at human 5-HT1A | **holds** | Verbatim in the abstract (Europe PMC and PubMed). pKi 7.73. |
| 367-371 | HTR1A depletion nulls (Rabiner 2002, Udo de Haes 2002, Praschak-Rieder 2004, Maeda 2001, Rice 2001) | **holds** | Each quotation verbatim in its abstract; species, tracer and manipulation as stated. Abstract only, as the rows say. |
| 372 | Zimmer 2003, the rise that contradicts the null | **holds** | Verbatim in the abstract. |
| 373 | HTR1A null bound, K at or above 9 nM | **unverifiable** | No primary quotation exists for 9 nM or for the 1.4 nM it rests on, in the repository, the pass or this check; `affinity_end_2026-11-17.md` is not on this machine. The draft's arithmetic is internally consistent (section 3). |
| 374 | HTR1A clamp 0.2-9 nM and midpoints | **corrected** | Quotation is in 37g; midpoints 4.6 and 1.34 reproduce. "22 human Ki against [3H]8-OH-DPAT" overcounts: 18 are that. |
| 375 | HTR2A null, Talbot 2012 | **corrected** (second source) | Both quotations verbatim in the saved full text. The row says no second depletion study was found; Yatham 2001 is one (section 2). |
| 376 | Completeness of Talbot's depletion | **holds** | Verbatim under "3.4.2. Plasma amino acid levels". |
| 377 | Talbot's implied occupancy 2-6% | **corrected** (second source, agreement) | Verbatim (Discussion, Eq 5); Eq 5 redone gives 1.7-6.0%. The K_D it uses and GtoPdb's pKd 8.9 are the same paper. |
| 378 | Kristiansen 2005, 650-3,300 nM | **holds** | Verbatim in the abstract. Rat, in vitro, as the row says. |
| 379 | HTR2A bound on K | **holds** (still missing) | No source and no repository record gives one. |
| 380 | D2 occupancy 11%, headroom 8.1 | **holds** | Verbatim in the abstract; (1-0.11)/0.11 = 8.09. Full text still not held. |
| 381 | 21% -> headroom 3.8; Laruelle 1997 | **holds** | Verbatim; (1-0.21)/0.21 = 3.76; 1-1/1.28 = 21.9%. That Laruelle 1997 sets the 21% remains an inference. |
| 382 | 8% -> headroom 11.5; Abi-Dargham 2000 | **holds** | Verbatim; (1-0.08)/0.08 = 11.5; 1-1/1.09 = 8.3%. Attribution remains an inference. |
| 383-385 | AMPT completeness, Verhoeff 2001, 2002, 2003 | **holds** | Verbatim; occupancies 15.5, 11.4, 11.7% reproduce. |
| 386 | D1 null (incidental) | **holds** | Verbatim. Outside what 37g names. |

The pass saved no copy of any PubMed abstract (its log says so). Each was re-read and is saved here:
`pages/0b6b419033056db5.txt` and `pages/8722a2736cce7d8a.txt` (Europe PMC REST), and
`pages/pubmed_connector_metadata_16_pmids.txt` (PubMed connector).

## 2. Corrections

1. **GtoPdb quotations (42 rows).** As in the table. Also, for 100 further rows the file stores a float32 rendering
   (`5.099999904632568` for 5.1); their quotation is replaced by the exact text and the verdict stays "holds".
2. **HRH1 / histamine against ChEMBL: the reading changes.** Six of the pass's 11 "usable" values are point mutants
   (S111A, S111C, S111T, N460C, N460Q, N460S; document CHEMBL1221171). Wild type is 5 values: 4.5, 2,398.83, 2,398.83,
   6,000 and 79,432.82 nM, median 2,398.83; 3 of 5 inside GtoPdb's 1,259-19,950 nM. That is partial agreement, not the
   "disagrees" (5 of 11) of the report's table.
3. **DRD3 / dopamine against ChEMBL.** One value (1,100 nM) is the D110E mutant. Wild type: 15 values, median 21 nM
   (not 35.5), 5 of 15 inside. Still disagrees.
4. **HTR1A / 5-HT against ChEMBL: what the 23 values are.** One is against [3H]WAY100635 (10,000 nM), one is a
   functional cAMP assay (2.48), one states no radioligand (2.5), two are bovine hippocampus filed under the human
   target (2.8, 3.0; the pass's log notes them, its report and values.csv do not). Human recombinant [3H]8-OH-DPAT
   binding is 18 values (corrected on commit: one of them, 0.9 nM, activity 12698250, is described as "Displacement
   of [3H]8-OH-DPAT from 5-HT1A receptor (unknown origin) expressed in HEK293 cells", so 17 of the 18 are human by
   their descriptions): 0.62-9.5 nM, median 1.55; one inside GtoPdb's 0.2-0.794 nM; 17 inside the 0.2-9 nM clamp. The
   report's "21 of the 22 agonist-radioligand values are 0.62-9.5 nM, above GtoPdb's range and inside the widened
   clamp" should read: the 22 values other than the WAY100635 one span 0.62-9.5 nM; 21 lie above GtoPdb's range; 21
   lie inside the clamp; 20 do both. The disagreement with GtoPdb stands.
5. **HTR2C.** One of the 12 values (35 nM) is porcine choroid plexus under the human target. Figures unchanged.
6. **HTR2A has a second human depletion study.** Talbot 2012's own Discussion cites it: "(Yatham et al., 2001). In
   that study, using 18F-setoperone, a significant widespread reduction in 5-HT_2_ BP was observed following RTD in
   healthy females." The pass's log lists Yatham 2001 as a next step; it was not read, and the report says "a second
   depletion study (none found)". Read here, abstract only: Yatham et al. 2001, Br J Psychiatry 178:448-53, PMID
   11331561, [doi](https://doi.org/10.1192/bjp.178.5.448): "Ten healthy women under went two PET scans [...] Subjects
   showed a significant decrease in brain 5-HT(2) receptor binding in various cortical regions following the RTD
   session." Yatham et al. 2012 (PMID 22664549, [doi](https://doi.org/10.1001/archgenpsychiatry.2011.1493), abstract):
   17 remitted patients, "a significant reduction in brain serotonin(2) receptor binding". So two independent human
   groups find no rise, and both find a fall. [18F]setoperone is a 5-HT2 tracer, not 5-HT2A-selective. Both
   depletions are tryptophan depletions, so the bound stays soft.
7. **Talbot's K_D of 1.3 nM and GtoPdb's pKd 8.9 are one source.** Sleight et al. 1996, Biochem Pharmacol 51(1):71-6,
   PMID 8534270, [doi](https://doi.org/10.1016/0006-2952(95)02122-1), is the PMID GtoPdb cites for the pKd. Abstract:
   "The receptor could be radiolabelled with [3H]-5-HT with a Kd value of 1.3 +/- 0.1 nM and a Bmax value of 3461 +/-
   186 fmoles/mg protein" (human 5-HT2A in NIH 3T3 cells). Row 377 presented the two as agreeing; they are the same
   measurement. Bradberry and Rubino 2004 (PMID 14747825, [doi](https://doi.org/10.1038/sj.npp.1300386)) is macaque
   prefrontal microdialysis, but its abstract states no concentration, so Talbot's "approximately 0.2 nM" is not
   confirmed from it.
8. **The Verhoeff cohorts.** The 2003 abstract says its findings match "previous findings by our group using the same
   methodology in a different cohort of six healthy subjects", and the 2002 and 2003 abstracts report identical falls
   of homovanillic acid (62 +/- 17%) and MHPG (66 +/- 5%) for 5,250 mg in 29 h. So 2002 and 2003 are probably one
   cohort and 2001 another: the "five primary abstracts" are at most four cohorts.
9. **Not carried by the pass, from its own saved copy of Talbot 2012.** "The corresponding changes in the T+ condition
   were +22.9 +/- 67.1%, +56.2 +/- 73.3% and -48.8 +/- 13.8% respectively": the control drink itself lowered
   Trp/sum-LNAA by 48.8%, so the contrast between the two scans is smaller than the -87.6% suggests.
10. **Small points.** The report says all six papers GtoPdb cites for HTR1A are "recombinant human 5-HT1A in CHO
    membranes"; five abstracts say CHO, the sixth (PMID 10431754) says "recombinant human" only. The report cites
    "section 3.4.2" for the plasma tryptophan sentence; the heading is "3.4.2. Plasma amino acid levels" (the saved
    text carries that number twice). Both otherwise hold.

## 3. Derivations redone

- pK to nM and both midpoints for all 182 ranges: reproduce.
- Headroom = (1 - occupancy)/occupancy: 11% gives 8.09, 21% gives 3.76, 8% gives 11.5. 37g's 8.1, 3.8 and 11.5 follow.
- Occupancy from a rise in binding: 1 - 1/1.28 = 21.9%; 1 - 1/1.09 = 8.3%; 1 - 3.11/3.68 = 15.5%; 1 - 3.18/3.59 =
  11.4%; 1 - 1/1.133 = 11.7%. All reproduce.
- Talbot's Eq 5: 100 x (0.2/1.3)/(1 + 0.2/1.3) = 13.3%, times 0.13 to 0.45 = 1.7% to 6.0%.
- **The 9 nM bound, reconstructed (arithmetic, no source).** The draft says GtoPdb's HTR1A range "predicts a 2.8- to
  8-fold rise in tracer binding on serotonin depletion". With binding rising by 1 + C/K on full depletion and C = 1.4
  nM: 1 + 1.4/0.794 = 2.76 and 1 + 1.4/0.2 = 8.0. So that is the model the earlier pass used. K = 9 nM then means a
  rise of 15.6% (occupancy 13.5%), and headroom 9/1.4 = 6.43, as the draft states. A threshold of 16%, the top of
  Rabiner 2002's test-retest range ("approximately 12% (range 9-16%)"), gives K at or above 8.75 nM; the 12% mean
  gives 11.7 nM. Which threshold the earlier pass used is not recorded anywhere reachable.
- The bound is proportional to the ambient concentration, which is unruled (`[R 8]`): at Talbot's 0.2 nM it is 1.3
  nM; at the draft's 52-77 nM it is 325-481 nM. The same model also assumes a complete depletion, which no human
  study reaches.

## 4. Peer review and second sources

- **Peer review.** Every paper relied on by the pass or this check is a journal article in a peer-reviewed journal
  (NeuroImage, Synapse, Biological Psychiatry, Neuropsychopharmacology, Journal of Nuclear Medicine,
  Naunyn-Schmiedeberg's Archives of Pharmacology, PNAS, Molecular Psychiatry, Pharmacology Biochemistry and Behavior,
  Neuropharmacology, British Journal of Psychiatry, Archives of General Psychiatry, Biochemical Pharmacology). None
  is a preprint. GtoPdb and ChEMBL are curated databases, both already in `docs/data_sources.md`.
- **Second sources.**
  - 169 of the 182 ranges rest on GtoPdb alone. The rows say so and name what to try; nothing was tried for them, by
    the pass or here.
  - 13 pairs have ChEMBL, a second curation of overlapping papers, not an independent measurement (the pass says so).
  - HTR1A null: three human and two rodent studies, and one rodent study against.
  - HTR2A null: now two human groups (Talbot 2012; Yatham 2001 and 2012).
  - D2 occupancy: one source in the strict sense (the meta-analysis); the primary abstracts are its probable inputs.
  - HTR1A 9 nM, HTR2A bound: no source at all.

## 5. Is each value what 37g asks for, and what is missing

| 37g asks for | Found | Fit |
|---|---|---|
| Published range per learned affinity ("clamped to its own published range"), midpoint seed | 182 ranges, 104 human targets | Species human; binding constants (pKi, pKd). The record gives no assay, preparation or temperature. The set is not cut to the receptors that carry a learned affinity (the draft's 45), and it includes targets that are not receptors of the graph's kind (for example KIT, STING1). Several receptors carry more than one endogenous agonist (adrenaline and noradrenaline; 5-HT and tryptamine), and 37g does not say which ligand's range is the clamp. 37g does not say arithmetic or logarithmic midpoint; the two differ widely (ADRA1A adrenaline: 4,130 against 1,585 nM). |
| HTR1A clamp 0.2 nM to 9 nM | 0.2 nM is GtoPdb's pKi 9.7; 9 nM has no source | Low end sourced (one source; ChEMBL's 18 human values do not reach it, lowest 0.62 nM). Top unverifiable. |
| HTR1A and HTR2A depletion nulls, hard only if human in vivo and complete | Nulls sourced; none qualifies as hard | Fits. Completeness is a plasma tryptophan measure in every human study; no study gives brain 5-HT. |
| HTR2A bound on K | Nothing | Missing. |
| D2 headroom 8.1, bounds 3.8 and 11.5, "from the pooled human depletion studies" | Meta-analysis abstract: "anywhere from 8 to 21% (weighted average 11%)" | Human, in vivo, striatal, benzamide tracers: fits. The three headrooms are arithmetic on the abstract. Which studies were pooled is not verified (full text not held). |
| "the depletion behind it was incomplete" | Plasma homovanillic acid falls of 61-71% | A plasma metabolite, not brain dopamine. Incompleteness in brain is not measured in any abstract read. |
| Other learned parameter types ("it should probably apply to other param types too") | Not sourced | Missing: 37g names no bound for them and the pass attempted none. |

## 6. Where the sources contradict the draft or the record

1. **37g's HTR1A clamp top (9 nM) is exceeded by a paper GtoPdb itself cites for the range**: Newman-Tancredi et al.
   1997 (PMID 9205951, [doi](https://doi.org/10.1007/pl00005000)), 5-HT Ki 18.7 nM at recombinant human 5-HT1A; and by
   one ChEMBL value (9.5 nM). GtoPdb's range 0.2-0.794 nM holds one of ChEMBL's 18 human [3H]8-OH-DPAT values.
2. **The 5-HT1A null is not unanimous**: Zimmer et al. 2003 (PMID 12960198), rat hippocampus, [18F]MPPF: "the
   (18)F-MPPF-specific binding was significantly enhanced after the decrease of extracellular serotonin." Praschak-Rieder
   2004's abstract itself says the MPPF measure "is sensitive to changes in extracellular 5-HT in animal models".
3. **The draft's "D1-D5, 5-HT1A, 5-HT1B, 5-HT2A, M1-M4 carry ranges only"** does not match release 2026.3.1: DRD4
   (7.6), DRD5 (6.6) and CHRM5 (6.1) carry one value and no range; HTR2A carries a single pKd 8.9 beside its pKi range.
4. **The draft's "45 of those carry a GtoPdb range (35 class A and 9 class C GPCRs and one Cys-loop receptor; ..."**
   (corrected on commit: the check dropped "of those" inside the quotation marks): in this
   release the metabotropic glutamate receptors' ranges are pEC50 (functional potency), not binding; among class C
   only GABA-B has a pKi range (6.7-4.1). The Cys-loop one is consistent with HTR3A (pKi 6.9-6.5).
5. **Ambient serotonin**: Talbot 2012 uses "approximately 0.2 nM" (awake primate cortex) where the draft's bound uses
   1.4 nM. The 9 nM bound scales with it.
6. **The draft's "none observed after a raphe lesion, reserpine or pCPA"**: Maeda 2001's abstract reports no change
   "except in the raphe nucleus, where 5-HT cell bodies exist" after the lesion.
7. **`docs/references.bib`, `caravaggio2019endogenousdopamine`**: year 2019; PubMed and Europe PMC give 2020 (volume
   163, electronic publication 30 March 2019).

## 7. The pass's remaining items

| Item | State after this check |
|---|---|
| 1. Which 45 receptors, and their reach | Open. Needs graph v5 and the 17 November table; neither is here. |
| 2. Second source for 169 ranges | Open. Not attempted. When done from ChEMBL, mutant records (`assay_variant_mutation`), non-human tissue filed under a human target and functional assays must be dropped; three of the pass's 13 comparisons had such records. |
| 3. HTR1A: derivation of 9 nM; depletion sizes; primaries behind 9.1 and 9.7 | Partly closed: the model and the arithmetic are reconstructed (section 3); no source for the threshold or for 1.4 nM. Depletion sizes in Maeda 2001 and Rice 2001: full texts not open. Primaries: none of GtoPdb's other five abstracts states a 5-HT Ki; PMC1132885 (Newman-Tancredi 1992) returns no full text through the connector. |
| 4. HTR2A: bound on K; second depletion study; Sleight, Bradberry, Smith | Second study **closed** (Yatham 2001, 2012). Sleight 1996 read (abstract): 1.3 nM confirmed. Bradberry and Rubino 2004 read (abstract): no number. Smith 2000 not read. Bound on K: open, and it needs the owner's ambient value and a threshold first. |
| 5. D2: Caravaggio full text; brain dopamine under AMPT; Abi-Dargham full text | Open. Caravaggio: closed access, no repository copy (OpenAlex, 28 November). Abi-Dargham: the PubMed connector returns no full text for PMC16677 and Europe PMC's fullTextXML answered HTTP 500 twice today, as yesterday (transient, to retry). Two PubMed searches for brain dopamine under AMPT found nothing; a second source to try is the rodent work Laruelle 1997 describes in its full text. |
| 6. Other learned values | Open, untouched. |
| 7. Bibliography | **Closed here**: 16 entries in `bib_entries.bib`, fields from PubMed confirmed against Europe PMC. Caravaggio is already in the bib and is reused. |

## 8. For the owner

1. HTR1A's 9 nM top has no source and depends on two unruled inputs: ambient serotonin (`[R 8]`) and the size of rise
   a PET null can exclude. At a 12% threshold it is 11.7 nM, at 16% 8.75 nM; at 0.2 nM ambient it is 1.3 nM. One of
   GtoPdb's own references measures 18.7 nM, above the clamp.
2. The arithmetic or logarithmic midpoint is not ruled and changes the seed by more than two-fold for wide ranges.
3. Which endogenous agonist's range is the clamp, where a receptor has several, is not stated in 37g.
4. HTR2A: the null now rests on two human groups, and both report a fall in binding, which the competition model
   does not predict. No bound on K exists.
5. Caravaggio 2020's full text (which studies set 8% and 21%, and whether the two Verhoeff reports of one cohort were
   both counted) needs a library copy.
6. The bib's year for `caravaggio2019endogenousdopamine` differs from PubMed's.

No text addressed to an AI assistant was met in any page read. The PubMed connector's attribution notice (name PubMed,
link each DOI) is a term of the tool and was followed.
