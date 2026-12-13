# Independent check of the item 37a [P 1] pass (same-pore table and population list)

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37a ([P 1]). Nothing in it is ruled; its questions are the owner's. The pass's and the check's saved
pages, the checked values table (`values.checked.csv`) and the check's progress log and working files are in
`data/raw/public_pages/fable_passes_2026-11-27/item37a/`, the check's own files in its `check_2026-11-28/` folder,
which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text is the
check's `check.md` as it wrote it, apart from the model's version name and the corrections marked "(corrected on
commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37a_check.md`, with its progress log beside it) compared the
check's 185 quotations and its 11 bibliography entries with the saved copies. 184 of the 185 quotations are verbatim
in the copy and the place cited, every SHA-256 matches its record, and every bibliography field agrees with the saved
Europe PMC records. It found four faults. Two are in this text and are corrected on commit: a verb changed inside a
quotation of 37a (section 8, question 3); and a published erratum to Tien et al. 2013 (Proc Natl Acad Sci U S A
2016;113(39):E5775, PMID 27621452), shown in both saved records of the paper and mentioned in none of the check's
files, on which the ANO1/ANO2 contradiction and question 1 rest (recorded in sections 1 and 8; what the erratum
corrects is in no saved copy and has not been read, which is for a Fable pass). Two are in the bibliography file: its
header names the check's pages for two records that are the pass's copies of 27 November (the header is not carried
into `docs/references.bib`), and the note of `tien2013identification` called a failed Europe PMC request "no XML"
(corrected in `docs/references.bib`, where the note also names the erratum). Not verifiable from the saved copies: the
PubMed records behind the bibliography (read through the connector and not saved), the Dong et al. 2012 full text (the
check's transcription of connector output, its quotations verbatim in it), the "nested" RT-PCR and the recording
temperature of added row new10, and the replies and refusals of sections 9 and 10.

Checked 28 November 2026 on Fable throughout. The pass checked is the one of 27 November 2026 in the
folder above this one (`report.md`, `report.progress.md`, `values.csv`, `pages/`, `work/`). None of its files was
edited. This folder holds `values.checked.csv` (the 99 rows with a verdict and a change column, then 19 rows the check
added), `bib_entries.bib` (11 new entries), `progress.md`, `scripts/` and `pages/` (every page read by the check, with
address, time and SHA-256). According to PubMed, the records and DOIs of the papers are as cited here and in the CSV.

## 1. Outcome in brief

- **Quotations: 99 of 99 hold.** Every quotation in `values.csv` is in the saved copy the row names, in the entry and
  field named, and every saved copy's SHA-256 equals its record. Every quotation embedded in a `second_source` or
  `note` cell that could be tested (ten UniProt lines, six Guide strings, three claimed absences) is also there.
  The Guide's XML was fetched again today and has the same SHA-256 as the pass's copy.
- **Rows: 77 hold, 22 corrected, none fails, none unverifiable.** The corrections are to what a row concludes or
  cites beside its quotation, not to a quotation.
- **Three of the pass's statements are contradicted by sources read today**, each bearing on a ruling:
  1. *ANO1 and ANO2.* The pass: "No source read states an ANO1/ANO2 heterodimer" (it had only the abstract of Tien
     et al. 2013). The full text of that paper: "We found that TMEM16A coimmunoprecipitated with the more closely
     related homolog, TMEM16B, but not the more distant homolog, TMEM16F ( Fig. 1 D ). Similarly, TMEM16B
     coimmunoprecipitated with TMEM16A but not TMEM16F ( Fig. 1 E ). Moreover, TMEM16F did not coimmunoprecipitate
     with either TMEM16A or TMEM16B ( Fig. 1 F )." (Results, "TMEM16 Family Proteins Form Dimeric Protein Complexes";
     mouse clones in HEK 293 cells.) Ruling 2 of the 17 November table made ANO1, ANO2 and ANO6 three populations "by
     the same rule" (co-assembly). ANO6 apart is supported; ANO1 and ANO2 apart is not what this source shows.
     (Corrected on commit: both saved records of this paper, the pass's Europe PMC record
     `../pages/6333cb4d89af7ba7.txt` and the check's PMC page `pages/760f7037284ccd8d.html`, show a published
     erratum, Proc Natl Acad Sci U S A 2016;113(39):E5775, doi 10.1073/pnas.1613906113, PMID 27621452 (PMC5047208),
     which the check did not record. What it corrects is in no saved copy and has not been read.)
  2. *Which kainate form is calcium-permeable.* The pass left Köhler et al. 1993 against the Guide "not settled".
     Egebjerg and Heinemann 1993: "The unedited version of GluR6, GluR6Q ... exhibits a Ca2+/monovalent ion
     permeability ratio of 1.2, while the edited version of GluR6, GluR6R ... exhibits a permeability ratio of 0.47."
     Burnashev, Zhou, Neher and Sakmann 1995, from Köhler's own laboratory: "Pf values were largest for the Q-form
     (1.55-2.0%) and lowest for R-form channels (< 0.2%), suggesting that Q/R site editing also decreases Ca2+ inflow
     through KAR channels." (Abstracts.) Two laboratories and the Guide give unedited (Q) as the calcium-permeable
     form; the abstract of Köhler 1993 is the outlier. The rulings draft, section 11, set "Reactome and the Concise
     Guide against UniProt and Köhler et al. 1993": on what was read, the first side is right about direction.
  3. *TRPV5 and TRPV6, "no second laboratory found".* Two exist. Dong et al. 2012 (full text, mouse): "TRPV5 was the
     only TRP channel mRNA not detected" in olfactory bulb tissue, TRPV6 mRNA was in tissue of 4-5 of 6 bulbs, and in
     identified neurons no TRPV member but TRPV4 was found (granule cells: "TRPV subfamily members were not
     detected"). That disagrees with Kumar et al. 2018 ("Trpv1-6 mRNA expression was observed in the olfactory
     bulb ... of mouse") for Trpv5. Jeong et al. 2024 (abstract, mouse): "modulation of TRPV6 expression resulted in a
     change in axonal formation in cultured hippocampal neurons".
- **Closed today with one more source each:** Kir6.1 on central mural cells (Sancho et al. 2022, a second and
  functional source); Kir6.1 on astroglia (Hu et al. 2019, Jansen et al. 2005); TCDB's entry text for the four SLC26
  genes of `MAR06534` (all four agree with UniProt on channel or carrier); second sources for the GABA_A, ORAI, Nav and
  Cav rows (already in the pass's own saved pages).
- **Not closed, and not closable by reading:** the table itself. No same-pore row and no complete population list
  exists, because the 56 pore reactions and their 267 catalyst genes are on the v5 graph and the item-37 dry-run
  build, neither on this machine, and Reactome refused the reader again today. `[P 1]` is not filled.

## 2. How each of the five checks was done

1. **Values and quotations against saved copies.** `scripts/verify.py` finds the saved page each row names, compares
   the file's SHA-256 with its `.json` record, and tests the quotation as a substring: for UniProt, of the line of the
   accession the row cites and of the field named, after removing evidence tags and PubMed brackets; for the Guide, of
   the tag-stripped XML; for abstracts, of `abstractText`, with the record's PMID and DOI compared with the row's.
   Then each row's value, method, preparation and species was read against its quotation, and for the 22 abstract rows
   against the whole saved abstract. No source needed re-reading for a missing copy.
2. **Derivations and conversions.** Every value is categorical; there is no unit conversion. Two derivations were
   redone: Human-GEM's gene rules are Ensembl ids on disk, and mapped through
   `data/raw/hgnc/hgnc_complete_set.txt` they are the symbols the pass reports (`MAR05433`: ABCC8, KCNJ8, ABCC9,
   KCNJ11 in the four pairs; `MAR06534`: SLC26A8, SLC26A7, SLC26A2, SLC26A9; stoichiometry 1 `MAM01442` to 2
   `MAM02046` confirmed); and 3 + 16 + 11 + 7 = 37 single-ion reactions, 56 - 37 = 19 mixed, from decision 9.129's
   count, as the report says.
3. **Peer review and second sources.** Every paper cited is a journal article indexed in MEDLINE (publication types
   in the saved records: "Journal Article"; none is a preprint; the Guide is a Br J Pharmacol supplement). UniProt and
   TCDB are curated databases and are cited as such. No source is excluded under the no-peer-review rule. Second
   sources: section 5.
4. **Whether each value is what 37a asks.** Section 6.
5. **The pass's remaining items.** Section 7.

## 3. Verdict per row

"Quotation found" means: verbatim in the saved copy the row names, in the place cited, SHA-256 of the copy matching.
Row numbers are the order of `values.csv` (the `row` column of `values.checked.csv`).

| Row | Entity (short) | Source | Verdict | Evidence, and change if any |
|---|---|---|---|---|
| 1 | nAChR, heteromeric neuronal (CHRNA2-6 with CHRNB2-4); reac | Concise Guide | holds | Quotation found. |
| 2 | nAChR, heteromeric neuronal (CHRNA2-6 with CHRNB2-4); reac | UniProt P17787 | holds | Quotation found. |
| 3 | nAChR, heteromeric neuronal (CHRNA2-6 with CHRNB2-4); reac | UniProt P30926 | holds | Quotation found. |
| 4 | nAChR alpha7 homomeric (CHRNA7); split of RCT_629595 | Concise Guide | holds | Quotation found. |
| 5 | nAChR alpha7 homomeric (CHRNA7); split of RCT_629595 | UniProt P36544 | holds | Quotation found. |
| 6 | nAChR muscle-type (CHRNA1, CHRNB1, CHRND, CHRNE, CHRNG) | Concise Guide | holds | Quotation found. |
| 7 | nAChR muscle-type (CHRNA1, CHRNB1, CHRND, CHRNE, CHRNG) | UniProt P02708 | holds | Quotation found. |
| 8 | nAChR alpha9/alpha10 (CHRNA9, CHRNA10) | Concise Guide | holds | Quotation found. |
| 9 | TRP split of RCT_3295579: TRPC1/4 and TRPC1/5 heteromers | UniProt P48995 | holds | Quotation found. |
| 10 | TRP split of RCT_3295579: TRPC1/4 and TRPC1/5 heteromers | Concise Guide | holds | Quotation found. quotation: the first three words ('TRPC1/C4/C5 subgroup') are the section title run into the sentence under it; both are in the saved text as cited. |
| 11 | TRP split of RCT_3295579: TRPC1/4 heteromer (and TRPC4 hom | UniProt Q9UBN4 | holds | Quotation found. |
| 12 | TRP split of RCT_3295579: TRPC1/5 heteromer (and TRPC5 hom | UniProt Q9UL62 | holds | Quotation found. |
| 13 | TRPC4AP | UniProt Q8TEL6 | holds | Quotation found. |
| 14 | TRP split of RCT_3295579: TRPC3/6(/7) | Concise Guide | holds | Quotation found. |
| 15 | TRP split of RCT_3295579: TRPM6/7 | UniProt Q9BX84 | holds | Quotation found. |
| 16 | TRP split of RCT_3295579: TRPM6/7 | UniProt Q96QT4 | holds | Quotation found. |
| 17 | TRP split of RCT_3295579: TRPM6/7 | Concise Guide | holds | Quotation found. |
| 18 | TRP split of RCT_3295579: TRPM2 | UniProt O94759 | holds | Quotation found. |
| 19 | TRP split of RCT_3295579: TRPV1 | UniProt Q8NER1 | holds | Quotation found. |
| 20 | TRP split of RCT_3295579: TRPV3 | UniProt Q8NET8 | holds | Quotation found. |
| 21 | TRP split of RCT_3295579: TRPA1 | UniProt O75762 | holds | Quotation found. |
| 22 | RCT_3295580: TRPM4 | UniProt Q8TD43 | holds | Quotation found. |
| 23 | RCT_3295580: TRPM5 | UniProt Q9NZQ8 | holds | Quotation found. |
| 24 | TRP split of RCT_3295579: TRPM3 | UniProt Q9HCF6 | holds | Quotation found. |
| 25 | TRPV5/TRPV6 | UniProt Q9NQA5 | holds | Quotation found. one source (two UniProt entries), as the row says; no second source sought by the check because the row decides nothing while TRPV5 and TRPV6 stay out. |
| 26 | GIRK (KCNJ3, KCNJ5, KCNJ6, KCNJ9); Reactome GIRK complex | Concise Guide | holds | Quotation found. |
| 27 | GIRK (KCNJ3, KCNJ5, KCNJ6, KCNJ9); Reactome GIRK complex | UniProt P48549 | holds | Quotation found. |
| 28 | KCNJ2, KCNJ4, KCNJ12, KCNJ14 (Kir2.x); KCNJ10, KCNJ15 (Kir | Concise Guide | holds | Quotation found. |
| 29 | KCNJ2 | UniProt P63252 | holds | Quotation found. |
| 30 | KCNJ4 | UniProt P48050 | holds | Quotation found. |
| 31 | KCNJ12 | UniProt Q14500 | holds | Quotation found. |
| 32 | KCNJ10 | UniProt P78508 | holds | Quotation found. |
| 33 | KCNJ15 | UniProt Q99712 | holds | Quotation found. |
| 34 | KCNJ16 | UniProt Q9NPI9 | holds | Quotation found. |
| 35 | K_ATP Kir6.2 (KCNJ11 with ABCC8/ABCC9); MAR05433 and two R | UniProt Q14654 | holds | Quotation found. |
| 36 | K_ATP Kir6.1 (KCNJ8 with ABCC9/ABCC8); MAR05433 and two Re | UniProt Q15842 | holds | Quotation found. |
| 37 | K_ATP (Kir6.1, Kir6.2) | Concise Guide | holds | Quotation found. |
| 38 | ANO split of RCT_2684901: ANO1 | UniProt Q5XXA6 | corrected | Quotation found. second_source/agreement: 'Sheridan et al. 2011' was cited as a primary row that the pass neither saved nor tabulated (now read, abstract, check pages/8cf01a3f64c7ee20.txt: Ano1 dimer only). 'no heterodimer' is contradicted by the full text of Tien et al. 2013 (check pages/760f7037284ccd8d.html): TMEM16A and TMEM16B co-immunoprecipitate. |
| 39 | ANO split of RCT_2684901: ANO2 | UniProt Q9NQ90 | corrected | Quotation found. second_source/agreement: 'Sheridan et al. 2011' was cited as a primary row that the pass neither saved nor tabulated (now read, abstract, check pages/8cf01a3f64c7ee20.txt: Ano1 dimer only). 'no heterodimer' is contradicted by the full text of Tien et al. 2013 (check pages/760f7037284ccd8d.html): TMEM16A and TMEM16B co-immunoprecipitate. |
| 40 | ANO split of RCT_2684901: ANO6 | UniProt Q4KMQ2 | corrected | Quotation found. second_source: 'Sheridan et al. 2011' does not concern ANO6 and was not saved by the pass; replaced by the full text of Tien 2013, which supports ANO6 standing apart. |
| 41 | ANO split of RCT_2684901: ANO1, ANO2 | Concise Guide | holds | Quotation found. |
| 42 | NALCN channelosome; RCT_2730664 and MAR_SODIUM_LEAK (NALCN | UniProt Q8IZF0 | holds | Quotation found. |
| 43 | NALCN channelosome; RCT_2730664 and MAR_SODIUM_LEAK (NALCN | Concise Guide | holds | Quotation found. |
| 44 | Nax (SCN7A); split of MAR_SODIUM_LEAK | UniProt Q01118 | holds | Quotation found. still one source: Noland et al. 2022 (PMC8931054) was not read by the check either. |
| 45 | HCN (HCN1-4); RCT_1296043 and MAR_HCN_CURRENT | Concise Guide | holds | Quotation found. |
| 46 | HCN (HCN1-4); RCT_1296043 and MAR_HCN_CURRENT | UniProt O60741 | holds | Quotation found. |
| 47 | 5-HT3 (HTR3A-E); RCT_975311, RCT_9648983 | Concise Guide | holds | Quotation found. |
| 48 | 5-HT3 (HTR3A-E); RCT_975311, RCT_9648983 | UniProt P46098 | holds | Quotation found. |
| 49 | P2X (P2RX1-7); MAR_P2X_CATION_ENTRY | Concise Guide | holds | Quotation found. |
| 50 | P2X (P2RX1-7); MAR_P2X_CATION_ENTRY | UniProt Q99572 | holds | Quotation found. |
| 51 | P2X (P2RX1-7); MAR_P2X_CATION_ENTRY | UniProt O15547 | holds | Quotation found. |
| 52 | AMPA (GRIA1-4); RCT_399712 and the other AMPA reactions on | Concise Guide | holds | Quotation found. |
| 53 | AMPA (GRIA1-4); RCT_399712 and the other AMPA reactions on | UniProt P42261 | holds | Quotation found. |
| 54 | kainate (GRIK1-5); RCT_451311 and the other kainate reacti | Concise Guide | holds | Quotation found. |
| 55 | kainate (GRIK1-5); RCT_451311 and the other kainate reacti | UniProt Q16478 | holds | Quotation found. |
| 56 | kainate (GRIK1, GRIK2 Q/R editing) | Concise Guide | holds | Quotation found. second_source: two primary sources read by the check agree with the Guide on direction (rows added below). |
| 57 | NMDA (GRIN1 with GRIN2A-D, GRIN3A-B); RCT_432164, split pe | Concise Guide | holds | Quotation found. |
| 58 | NMDA (GRIN1 with GRIN2A-D, GRIN3A-B); RCT_432164, split pe | UniProt Q05586 | holds | Quotation found. |
| 59 | GABA_A-rho (GABRR1-3); RCT_975449 | Concise Guide | holds | Quotation found. |
| 60 | GABA_A-rho (GABRR1-3); RCT_975449 | UniProt P24046 | holds | Quotation found. |
| 61 | GABA_A heteropentamers; RCT_975340 | Concise Guide | corrected | Quotation found. second_source: was 'not taken'; UniProt P14867 (GABRA1), already in the pass's saved page 5a46f3d3bca413fc.txt, quoted by the check (row added). Two sources. |
| 62 | glycine receptor (GLRA1-3, GLRB); RCT_975389 | Concise Guide | holds | Quotation found. |
| 63 | glycine receptor (GLRA1-3, GLRB); RCT_975389 | UniProt P23415 | holds | Quotation found. |
| 64 | ASIC (ASIC1-4); RCT_2671885 | Concise Guide | holds | Quotation found. |
| 65 | ASIC (ASIC1-4); RCT_2671885 | UniProt P78348 | holds | Quotation found. |
| 66 | ENaC (SCNN1A, B, G, D); MAR_ENAC_SODIUM | Concise Guide | holds | Quotation found. |
| 67 | ENaC (SCNN1A, B, G, D); MAR_ENAC_SODIUM | UniProt P51172 | holds | Quotation found. |
| 68 | ORAI (ORAI1-3); MAR_ORAI_CALCIUM | UniProt Q96D31 | corrected | Quotation found. second_source: was 'none in this pass (time)'; the Guide's Orai section, in the pass's saved page, quoted by the check (row added). Two sources. |
| 69 | Nav (SCN1A-5A, 8A-11A); MAR_NAV_SODIUM | UniProt P35498 | corrected | Quotation found. second_source: was 'not taken'; the Guide's NaV overview, in the pass's saved page, quoted by the check (row added). Two sources. |
| 70 | Cav2 (CACNA1A, CACNA1B, CACNA1E); RCT_210420; and Cav1 MAR | UniProt O00555 | corrected | Quotation found. second_source: was UniProt only; the Guide's CaV overview, in the pass's saved page, quoted by the check (row added). Two sources. |
| 71 | K_ATP Kir6.1 (KCNJ8) and Kir6.2 (KCNJ11) | PMID 10837494 | corrected | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. note: Teramoto et al. 2009 (PMID 18945825), saved by the pass (pages/94ed4073ff8ad44b.txt) but left out of the table, reports native Kir6.1/Kir6.2 heteromultimers in pig urethral smooth muscle; row added. Still no neuron or central cell. |
| 72 | K_ATP Kir6.1 (KCNJ8) and Kir6.2 (KCNJ11) | PMID 11448141 | corrected | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. note: Teramoto et al. 2009 (PMID 18945825), saved by the pass (pages/94ed4073ff8ad44b.txt) but left out of the table, reports native Kir6.1/Kir6.2 heteromultimers in pig urethral smooth muscle; row added. Still no neuron or central cell. |
| 73 | K_ATP Kir6.2 (KCNJ11) | PMID 15739238 | holds | Quotation found. |
| 74 | K_ATP Kir6.2 (KCNJ11) | PMID 9838037 | holds | Quotation found. |
| 75 | K_ATP Kir6.1 (KCNJ8) | PMID 15739238 | corrected | Quotation found. second_source/agreement: two further laboratories for the astroglial location found by the check (Hu et al. 2019, PMID 31288070; Jansen et al. 2005, PMID 16393152), and one report of Kir6.1 channels in a central neuron class (Parsons & Hirasawa 2010, PMID 20554857); rows added. |
| 76 | Nax (SCN7A) | PMID 16223844 | corrected | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. |
| 77 | Nax (SCN7A) | PMID 17408578 | corrected | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. |
| 78 | K_ATP Kir6.1 (KCNJ8) and Kir6.2 (KCNJ11) | PMID 11136227 | holds | Quotation found. note: Teramoto et al. 2009 (PMID 18945825), saved by the pass (pages/94ed4073ff8ad44b.txt) but left out of the table, reports native Kir6.1/Kir6.2 heteromultimers in pig urethral smooth muscle; row added. Still no neuron or central cell. |
| 79 | TRP split of RCT_3295579: TRPC1/5 heteromer | PMID 11301024 | corrected | Quotation found. method: 'native complex biochemistry' is not in the abstract (the abstract states overlapping hippocampal distributions and HEK293 co-expression); replaced by what the abstract states. |
| 80 | TRP split of RCT_3295579: TRPC1/4 and TRPC1/5 heteromers | PMID 28790178 | corrected | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. |
| 81 | TRP split of RCT_3295579: TRPC1/4/5 and TRPC3/6/7 | PMID 12032305 | holds | Quotation found. |
| 82 | ANO split of RCT_2684901: ANO1, ANO2, ANO6 as three popula | PMID 23576756 | corrected | Quotation found. agreement and note: the abstract quotation holds, but 'no source read states an ANO1/ANO2 heterodimer' fails against this paper's own full text, read by the check (pmc.ncbi.nlm.nih.gov, check pages/760f7037284ccd8d.html, Results, 'TMEM16 Family Proteins Form Dimeric Protein Complexes'): "We found that TMEM16A coimmunoprecipitated with the more closely related homolog, TMEM16B, but not the more distant homolog, TMEM16F ( Fig. 1 D ). Similarly, TMEM16B coimmunoprecipitated with TMEM16A but not TMEM16F ( Fig. 1 E ). Moreover, TMEM16F did not coimmunoprecipitate with either TMEM16A or TMEM16B ( Fig. 1 F )." species and preparation filled from the full text. |
| 83 | ANO split of RCT_2684901: ANO6 (TMEM16F) | PMID 23576756 | holds | Quotation found. species filled from the full text read by the check (mouse clones in HEK 293); the quoted sentence is background in the abstract and Introduction, not a measurement of this paper. |
| 84 | ANO split of RCT_2684901: ANO6 (TMEM16F) | UniProt Q4KMQ2 | holds | Quotation found. note: TCDB read by the check at family level only (1.A.17, check pages/9f748108d573f51c.html); its family text has 'only ANO1, 2, 6, and 7 produced Ca 2+ -activated Cl - conductance' (citing Schreiber et al. 2010) and 'phospholipid scramblases (such as TMEM16F)'; the per-protein ANO6 entry was not read. |
| 85 | TRP split of RCT_3295579: TRPC1 heteromers (TRPC1/4, TRPC1 | PMID 22157757 | holds | Quotation found. |
| 86 | kainate (GRIK2, Q/R and TM1 editing) | PMID 7681676 | corrected | Quotation found. agreement: the quotation holds verbatim, but 'DISAGREE in direction ... not settled' can be settled. Two further sources read by the check give the opposite direction to this abstract: Egebjerg & Heinemann 1993 (PMID 7678465) and Burnashev et al. 1995 (PMID 7666365), the latter from the same laboratory two years later. |
| 87 | K_ATP Kir6.1 (KCNJ8) | PMID 16807374 | corrected | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. second_source/agreement: a second, independent laboratory for brain mural cells was found by the check (Sancho et al. 2022, PMID 35349300, row added). |
| 88 | Nax (SCN7A; Na-G) | PMID 11241741 | holds | Quotation found. source_citation: author list was cut at 80 characters; restored from the saved Europe PMC record. note: the quoted sentence on the CNS is the abstract's background (it precedes 'In the present report, we show'); what this paper itself shows is Na-G mRNA regulation in cultured astrocytes and Schwann cells. It still places the transcript in astroglia from a second laboratory. |
| 89 | Nax (SCN7A) | UniProt Q01118 | holds | Quotation found. |
| 90 | TRPV5 | PMID 28235149 | corrected | Quotation found. second_source/agreement: 'no independent laboratory found' is no longer so. Dong et al. 2012 (PMID 22820212, full text, Ennis laboratory): TRPV5 mRNA not detected in mouse olfactory bulb; TRPV6 mRNA in bulb tissue but no TRPV member other than TRPV4 in mitral, external tufted or granule cells. Jeong et al. 2024 (PMID 37940780, abstract): TRPV6 in mouse hippocampus and cultured hippocampal neurons. Rows added. |
| 91 | TRPV6 | PMID 28039038 | corrected | Quotation found. second_source/agreement: 'no independent laboratory found' is no longer so. Dong et al. 2012 (PMID 22820212, full text, Ennis laboratory): TRPV5 mRNA not detected in mouse olfactory bulb; TRPV6 mRNA in bulb tissue but no TRPV member other than TRPV4 in mitral, external tufted or granule cells. Jeong et al. 2024 (PMID 37940780, abstract): TRPV6 in mouse hippocampus and cultured hippocampal neurons. Rows added. |
| 92 | TRPV5, TRPV6 | PMID 30194920 | corrected | Quotation found. second_source/agreement: 'no independent laboratory found' is no longer so. Dong et al. 2012 (PMID 22820212, full text, Ennis laboratory): TRPV5 mRNA not detected in mouse olfactory bulb; TRPV6 mRNA in bulb tissue but no TRPV member other than TRPV4 in mitral, external tufted or granule cells. Jeong et al. 2024 (PMID 37940780, abstract): TRPV6 in mouse hippocampus and cultured hippocampal neurons. Rows added. |
| 93 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | PMID 15591059 | holds | Quotation found. |
| 94 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | UniProt Q8TE54 | holds | Quotation found. note: TCDB entry 2.A.53.2.6 read by the check (row added): "permease or channel ... May function as a channel". |
| 95 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | UniProt Q7LBE3 | holds | Quotation found. note: TCDB entry 2.A.53.2.10 (mouse Slc26a9) read by the check (row added): "The anion exchanger, channel and Na+-transporter". |
| 96 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | PMID 21809345 | holds | Quotation found. |
| 97 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | UniProt Q7LBE3 | holds | Quotation found. TCDB's family text (2.A.53, check pages/b47094d7c3c8a546.html) adds 'All SulPs appear to be assembled as dimers composed of two identical subunits', a second source for homodimers and against an SLC26A7/SLC26A9 heteromer. |
| 98 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | UniProt Q96RN1 | corrected | Quotation found. second_source: TCDB entry text now read by the check (2.A.53.2.14, row added); two sources. |
| 99 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SL | UniProt P50443 | corrected | Quotation found. second_source: TCDB entry text now read by the check (2.A.53.2.1, row added); two sources. |

## 4. The corrections

All are applied in `values.checked.csv`, each named in its `check_change` cell.

1. **Rows 38, 39, 40, 82 (anoctamins).** Rows 38 to 40 cite "Sheridan et al. 2011" as a "primary row"; the pass has
   no such row and saved no copy. Read today (abstract, `pages/8cf01a3f64c7ee20.txt`): "revealed that Ano1 exists as
   a dimer", tagged Ano1 with Ano1 only. The agreement cells "UniProt states homodimers and no heterodimer" and
   "no source read states an ANO1/ANO2 heterodimer" are replaced: the full text of Tien et al. 2013 states the
   heterodimer (section 1, item 1). Row 82's species and preparation are filled from the full text.
2. **Rows 86 and 56 (kainate).** The quotation of Köhler 1993 is exact. The agreement cell "DISAGREE in direction"
   now names the two further sources and which side they take (section 1, item 2).
3. **Rows 87 and 75 (Kir6.1 location).** "none read for mural cells" and "one source" are replaced by the sources of
   section 5. Row 75 also gains Parsons and Hirasawa 2010: orexin neurons carry "ATP-sensitive potassium channels
   composed of Kir6.1 and SUR1 subunits", a central neuron class with Kir6.1.
4. **Rows 90, 91, 92 (TRPV5, TRPV6).** "no independent laboratory found" replaced (section 1, item 3).
5. **Rows 98, 99 (SLC26A8, SLC26A2).** "one source read in this pass" replaced: TCDB's entry text was read today and
   agrees.
6. **Rows 61, 68, 69, 70.** "not taken" or "one source" replaced by a second source quoted from the pass's own saved
   pages (UniProt P14867 for GABA_A; the Guide's Orai, NaV and CaV sections).
7. **Row 79 (Strübing 2001).** The method cell said "native complex biochemistry"; the abstract does not say how the
   native channel was shown. Replaced by what the abstract states.
8. **Rows 71, 72, 76, 77, 80, 87, 88.** The author list in `source_citation` was cut at 80 characters in the middle
   of a name ("Marbán J Biol Chem", "Ka", "Oba", "O", "Guzm", "Betshol", "Dos Santo"). Restored from the saved records.
9. **Rows 71, 72, 78, and report 3.3 item 1 (K_ATP).** The pass saved Teramoto et al. 2009 and left it out. It is the
   only native-tissue case read: "the predominant K(ATP) channel expressed in pig urethral smooth muscle possesses a
   unique, heteromeric pore structure" of Kir6.1 with Kir6.2 (abstract; inferred from a conductance match). The
   report's sentence "None is a neuron or any central cell" still holds with it; the balance it describes (two
   recombinant studies for, one recombinant-plus-native against) does not: there is native evidence on both sides.

Caveats added without a change of verdict: row 10 (the quotation runs a section title into the sentence under it);
row 83 (the quoted clause is the paper's background, not its measurement); row 88 (the CNS sentence in Gautron 2001
is the abstract's background, before "In the present report, we show"); row 97 (TCDB's family text adds "All SulPs
appear to be assembled as dimers composed of two identical subunits").

Report statements that need the same corrections: 3.1 "No source read states an ANO1/ANO2 heterodimer"; 3.3 item 5
"The two disagree in direction" (true, and now resolvable); 3.4 "no second laboratory found by the search run";
3.2 "Kir6.1 on mural cells: Bondjers et al. 2006" as the only source; section 6 items 9, 10, 11, 12 (section 7 below).

## 5. Rows the check added (19)

| Row | Entity | Source | Value | Held | Agreement |
|---|---|---|---|---|---|
| new1 | kainate (GRIK2, Q/R editing) | PMID 7678465 | unedited GluR6(Q) Ca2+/monovalent permeability ratio 1.2; edited GluR6(R) 0.47 | abstract | agree: unedited (Q) is the more calcium-permeable form. DISAGREES with the abstract of Kohler et al. 1993 |
| new2 | kainate (GRIK2, Q/R and TM1 editing) | PMID 7666365 | fractional Ca2+ current: Q-form 1.55-2.0%, R-form < 0.2%, co-expressed 0.58% | abstract | agree. Same laboratory as Kohler et al. 1993 (Burnashev, Sakmann), two years later, opposite direction to that paper's abstract |
| new3 | ANO split of RCT_2684901: ANO1 with ANO2; ANO6 apart | PMID 23576756 | TMEM16A and TMEM16B co-immunoprecipitate with each other; TMEM16F with neither | full text | one source for the ANO1/ANO2 heterodimer; DISAGREES with the reading that nothing joins ANO1 and ANO2 |
| new4 | ANO split of RCT_2684901: ANO1 | PMID 21056985 | Ano1 is a dimer | abstract | agree: homodimer |
| new5 | K_ATP Kir6.1 (KCNJ8) and Kir6.2 (KCNJ11) | PMID 18945825 | native heteromeric Kir6.1/Kir6.2 pore in a smooth muscle | abstract | agrees with Cui and Pountney that the two can form one pore, and is the only native-tissue case read; not a neuron or central cell |
| new6 | K_ATP Kir6.1 (KCNJ8) | PMID 35349300 | functional K_ATP channels in brain capillary pericytes and capillary endothelial cells | abstract | agree on pericytes; adds capillary endothelial cells |
| new7 | K_ATP Kir6.1 (KCNJ8) | PMID 31288070 | astrocytes (statement of premise; astrocyte-specific Kir6.1 knockout mice used) | abstract | agree |
| new8 | K_ATP Kir6.1 (KCNJ8) | PMID 16393152 | Kir6.1 protein in cultured astrocytes; Kir6.1 mRNA in astrocytes microdissected from neocortex | abstract | agree: astrocytes (third laboratory) |
| new9 | K_ATP Kir6.1 (KCNJ8) | PMID 20554857 | K_ATP channels of orexin neurons are Kir6.1 with SUR1 | abstract | agree that some central neurons carry Kir6.1 |
| new10 | TRPV5, TRPV6 | PMID 22820212 | TRPV5 mRNA not detected in olfactory bulb; TRPV6 mRNA in bulb tissue (4-5 of 6) but in none of three identified neuron types (mitral and external tufted cells: TRPV4 only of the TRPV family; granule cells: no TRPV) | full text | DISAGREES with Kumar 2018 for Trpv5 in mouse olfactory bulb; agrees for Trpv6 in bulb tissue, and does not find it in neurons |
| new11 | TRPV6 | PMID 37940780 | TRPV6 expression manipulated in cultured hippocampal neurons changes axon formation; TRPV6 in hippocampal mossy fibre projection | abstract | agree: TRPV6 in hippocampus (two laboratories, both mouse); no current recorded in either |
| new12 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SLC2 | TCDB 2.A.53.2.14 | anion exchanger (carrier) | database record | agree |
| new13 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SLC2 | TCDB 2.A.53.2.1 | electroneutral anion exchange (carrier) | database record | agree |
| new14 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SLC2 | TCDB 2.A.53.2.6 | permease or channel; may function as a channel | database record | agree, with the same hedge UniProt records |
| new15 | MAR06534 pore node (SLC26A7, SLC26A9) and carrier node (SLC2 | TCDB 2.A.53.2.10 | anion exchanger, channel and Na+ transporter (mouse orthologue entry) | database record | TCDB names exchanger first where UniProt says 'Mainly acts as a chloride channel'; a difference of emphasis, recorded beside the gene as 37a (vi) asks |
| new16 | GABA_A heteropentamers; RCT_975340 | UniProt P14867 | heteropentamer drawn from alpha, beta, gamma, delta, epsilon, rho, pi, theta | database record | agree |
| new17 | ORAI (ORAI1-3); MAR_ORAI_CALCIUM | PMC11339754 | ORAI1 and ORAI2 form heteromeric CRAC pores | full text | agree |
| new18 | Nav (SCN1A-5A, 8A-11A); MAR_NAV_SODIUM | PMC11339754 | one pore-forming alpha subunit per channel | full text | agree |
| new19 | Cav2 (CACNA1A, CACNA1B, CACNA1E); RCT_210420; and Cav1 MAR_C | PMC11339754 | the alpha-1 subunit is the pore; hetero-oligomeric with auxiliary subunits | full text | agree |

Second sources after the check, for the hand-curated values the pass left on one:

| Value | First source | Second source now | State |
|---|---|---|---|
| Kir6.1 on brain mural cells | Bondjers 2006 (Betsholtz), mRNA, mouse | Sancho 2022 (Nelson), functional, mouse | two laboratories |
| Kir6.1 on astroglia | Thomzig 2005, protein, rat | Hu 2019 (premise and astrocytic knockout), Jansen 2005 (protein, mRNA), mouse | three laboratories |
| The ranking "mural cells, then astroglia" | none | none | **still no quotation behind the ranking** |
| SLC26A8, SLC26A2 carriers | UniProt | TCDB 2.A.53.2.14, 2.A.53.2.1 | two sources, agree |
| SLC26A7, SLC26A9 channels | UniProt, Kim 2005, Ousingsawat 2012 | TCDB 2.A.53.2.6, 2.A.53.2.10 | agree; TCDB names SLC26A9 "exchanger, channel and Na+-transporter" |
| GABA_A, ORAI, Nav, Cav assemblies | one of UniProt or the Guide | the other | two sources, agree |
| Nax's own subunit composition | UniProt Q01118 | none (Guide has no entry; Noland 2022 not read) | **one source** |
| TRPV5/TRPV6 heterotetramer | UniProt (two entries) | none sought | one source; decides nothing while both stay out |
| ANO1/ANO2 heterodimer | Tien 2013 full text | none found (UniProt silent; Sheridan 2011 tests Ano1 only) | **one source**, recombinant |
| TRPV6 in central neurons | Kumar 2017 (immunoreactivity, mouse) | Jeong 2024 (hippocampal neurons, mouse); Dong 2012 finds none in three bulb neuron types | two laboratories for, one partly against |
| TRPV5 in brain | Kumar 2017 (rat), Kumar 2018 (mouse) | Dong 2012 does not detect it in mouse olfactory bulb | one laboratory for, one against |

## 6. Is each value what 37a asks, and what 37a needs that was not found

37a's `[P 1]` is "The same-pore table and the population list". It asks for categorical rows, not measurements, so
species, preparation and temperature are context and not selection criteria; the pass says so and that reading holds
against the sub-item's text. Against 37a's clauses:

- **(i), (ii) co-assembly from the catalysts.** The rows are the right kind (which subunits assemble). They are
  human UniProt entries and a mammalian review, with rodent or recombinant primary papers; none is native human
  tissue. What is missing is the other half: each Reactome reaction's catalysts. Without them no row says which
  reaction holds which population.
- **(iii) central cell class.** Rows 73 to 77, 87 to 92 and the added rows are the right measure (a cell class in the
  central nervous system). All are rodent. **ENaC was not examined** (the pass says so). TRPA1's three-laboratory
  evidence was not re-read by either pass.
- **(iv) the same-pore table.** Not produced. Report 3.5 is a list of candidates, each "owed".
- **(v) the populations the rulings set apart.** Sourced, with the three contradictions of section 1 and the
  disagreements the pass recorded (TRPC1 partners; TRPC1/4/5 not disjoint in native brain; ANO6's ion).
- **(vi) TCDB's entry text and UniProt.** UniProt was read for 130 genes; TCDB was read by neither pass until today,
  and today only for the four SLC26 genes and, at family level, the anoctamins. The 267-gene screen of 13 November is
  still not in the repository as data.
- **(vii) the count.** 47 (37a vii, from the conductance pass of 16 November; rulings draft line 316) against 52
  (rulings draft section 11, line 337, the table of 17 November). The pass reports the discrepancy correctly; nothing
  on this machine resolves it.

## 7. The pass's remaining items (its section 6), one by one

| Item | State after the check |
|---|---|
| 1. The 56 pore reactions and catalysts | Open. Needs the v5 graph or the dry-run build. Reactome refused again today (robots). |
| 2. 47 or 52 | Open. For the owner or the session holding the 17 November table. |
| 3. Which six Kir2/4/5 genes | Open (needs the graph). The Guide tabulates seven; KCNJ14 has an empty UniProt subunit comment. |
| 4. Members of the TRP set on v5 | Open (needs the graph). |
| 5. The 16 potassium and 11 chloride single-ion reactions | Open (needs the graph). Kv, K2P, BK, SK, bestrophin, TTYH, ClC not sourced by either pass. |
| 6. The two Reactome K_ATP reactions, the sodium-written kainate and AMPA reactions | Open (needs the graph). The kainate direction is settled as far as sources go (section 1, item 2). |
| 7. Full texts | **Tien 2013: done** (PMC article page), and it changed a finding. Cui 2001, Hofmann 2002, Storch 2012, Bröker-Lai 2017: Europe PMC's XML answered 500 or timed out today; not yet tried on the PMC article pages, which worked for Tien. Open, one request each. |
| 8. Köhler 1993 in full | Open, but no longer decisive: two other sources fix the direction. Still worth reading for why its abstract says the opposite (it conditions on TM1 editing). |
| 9. Second source for Kir6.1 on mural cells and astroglia; the ranking | **Closed** for both locations. **Open** for the ranking "mural cells, then astroglia". |
| 10. TCDB entry text for SLC26 and ANO6 | **Closed** for SLC26A2, A7, A8, A9. ANO6: family text only; the per-protein entry is one request (1.A.17.1 listing). |
| 11. Second laboratory, recording or human evidence for TRPV5/6 | Second laboratories **found**, and they split (section 1, item 3). No current, no human tissue. The decision is the owner's. |
| 12. Second sources for ORAI, Nav, Cav, GABA_A | **Closed** from the pass's own pages. |

Also open: bibliography entries for the pass's own 20 papers (it wrote none; this check wrote entries only for the 11
it read through PubMed's records); a second source for the ANO1/ANO2 heterodimer; Burnashev 1995 in full (PMC1158001),
whose indexed abstract is cut at 400 words.

## 8. For the owner

1. **ANO1 and ANO2.** Ruling 2 of the 17 November table split them by the co-assembly rule. One peer-reviewed source
   (Tien et al. 2013, full text, recombinant, mouse clones in HEK 293) shows they co-immunoprecipitate with each
   other and that ANO6 joins neither. By 37a (i) as worded ("those whose defining subunits can assemble from its
   catalysts") that points to ANO1 and ANO2 as one population and ANO6 as another. It is one source, in vitro, with
   no native tissue, and it carries a published erratum whose content has not been read (section 1, item 1;
   corrected on commit). Keep three, or two?
2. **Kainate.** The calcium-permeable form is the unedited (Q) one by two laboratories and the Guide. Question 6 of
   the 17 November table can be closed on that reading; which Reactome reaction it maps to still needs the catalysts.
3. **TRPV5 and TRPV6.** Still one laboratory for TRPV5, contradicted for mouse olfactory bulb. TRPV6 now has two
   laboratories in mouse hippocampus, neither with a current. Does that meet 37a (v)'s "until a pass shows one of
   them on a central cell class" (corrected on commit: the check quoted it as "show one of them on a central cell
   class", changing the verb inside the quotation marks)?
4. **Kir6.1's reason.** "mostly non-neuronal (mural cells, then astroglia)": both locations now have two or more
   laboratories; the ranking has none; and one paper reports Kir6.1/SUR1 channels in orexin neurons.
5. **K_ATP co-assembly.** Still nothing in a neuron either way. Native co-assembly exists in one smooth muscle.
6. **The table.** It cannot be rebuilt from sources alone. It needs the v5 graph or the dry-run build on this machine,
   or the 17 November session's scratchpad copy, and the owner's word on whether a build-time fetch of Reactome's
   exports stands beside the robots rule for this purpose.

## 9. Routes, refusals and failures (28 November 2026)

- `reactome.org/ContentService/data/query/R-HSA-1296046`: refused by the site's robots file. Respected.
- `www.pnas.org/doi/full/10.1073/pnas.1303672110`: HTTP 403, a refusal or a check that the visitor is human.
  Respected; the paper was read on its PMC article page instead, which the robots file allows.
- Europe PMC `fullTextXML` for PMC3631655, PMC3857022, PMC3271006, PMC5599801, PMC14656, PMC124253: HTTP 500 or a
  timeout (transient by the reader's wording; two were tried twice). The Guide's XML answered 200.
- PubMed connector full-text tool: PMC3631655 returned no text ("Some publishers do not let PMC give out their full
  text as XML"); PMC3857022 returned the full text.
- TCDB (`www.tcdb.org`): three pages read, robots allowing.
- Three search results were false positives and are unused (PMIDs 16998181, 9681446, 17299139); Vanlandewijck et al.
  2018 was read and not used (its abstract does not name Kcnj8, and it is the same laboratory as Bondjers 2006).
- GtoPdb's API, PubChem and DrugBank: not requested.

## 10. Text addressed to an AI assistant

The PubMed connector's metadata and full-text results carry a notice addressed to the tool's user: that PubMed be
named and each article's DOI be linked whenever its information is used, and that requests to omit this be declined.
It is the connector's attribution condition and is reported as the brief asks; PubMed and the DOIs are cited here
because citing sources is this check's task. No saved web page carried text addressed to an AI assistant.

## Added 28 November 2026: the erratum to Tien et al. 2013 has been read, and it does not touch Fig. 1 D-F

A Fable pass of 28 November 2026 (`data/raw/public_pages/fable_2026-11-28/item37a_tien_erratum/`, with `report.md`,
`progress.md` and `pages/`) read the erratum in full: "Correction for Tien et al., Identification of a dimerization
domain in the TMEM16A calcium-activated chloride channel (CaCC)", Proc Natl Acad Sci U S A 2016;113(39):E5775, doi
10.1073/pnas.1613906113, PMID 27621452, PMC5047208. Full text, read on the PMC article page with
`experiments/read_public_page.py` (saved
`data/raw/public_pages/fable_2026-11-28/item37a_tien_erratum/pages/e5f987cecd8592cd.html`, SHA-256
`e5f987cecd8592cd7e9f635c744ec123707b2c3c9788a07a7106aabaa2dee7b8`; the path is written from the repository root,
corrected on commit: the pass wrote `pages/e5f987cecd8592cd.html`, which by this record's rule for relative paths
points into the check's folder, where the file is not). According to PubMed it is a "Published Erratum"; Europe PMC
gives "Erratum for" PMID 23576756; Crossref gives update-to 10.1073/pnas.1303672110, type "correction", source
"publisher"; OpenAlex gives type "erratum", `is_retracted` false. It is not a retraction.

The whole of its statement: 'The authors wish to note, "The bottom two panels appearing in Fig. 4 D showing
expression controls for the immunoprecipitation were inadvertently duplicated during the preparation of the
manuscript. The correct panels have been placed in the current figure. We sincerely regret the error." The corrected
Fig. 4 and its legend appear below.' The legend of the corrected figure opens "Residues 117–179 are sufficient for a
homotypic dimer interaction." and gives panel D as "( D ) GFP-tagged TMEM16A truncation mutants were coexpressed in
HEK 293 cells with mCherry-tagged versions of the same mutants."

So it corrects one panel, Fig. 4 D, and in it the two expression-control blots; it changes no sentence, number or
conclusion, and "Fig. 1" does not occur in it. Fig. 4 D is a different experiment from Fig. 1 D-F: the original's Fig.
1 legend reads "( D – F ) GFP (Vector), mTMEM16A-GFP, mTMEM16B-GFP, or mTMEM16F-GFP was coexpressed in HEK 293 cells
with mTMEM16A-mCherry ( D ), mTMEM16B-mCherry ( E ), or mTMEM16F-mCherry ( F )" (full-length proteins across the
family), while Fig. 4 D is cited in Results for "it also bound to itself ( Fig. 4 D )", the self-association of
TMEM16A N-terminal fragments, with no TMEM16B or TMEM16F in it (the check's saved copy
`pages/760f7037284ccd8d.html`, full text).

What this changes in the text above. In the header, in section 1, item 1 and in section 8, question 1, the words
that the erratum's content "has not been read" are superseded: it has been read, and it does not correct the
co-immunoprecipitation result of Fig. 1 D-F. The finding of section 1, item 1 stands as quoted, and question 1 is
unchanged in substance: one peer-reviewed source, recombinant mouse clones in HEK 293 cells, no native tissue, no
second source for the ANO1/ANO2 heterodimer (still open, section 7). Keep three, or two, is still the owner's.

Limits. The erratum is not evidence for the Fig. 1 result; it only leaves it uncorrected. Its wording was read in
one rendering (PMC): `www.pnas.org` refused the page and the PDF (HTTP 403), the PubMed connector returned no full
text ("PMC sent no full text for PMC5047208"), Europe PMC's `fullTextXML` answered HTTP 500 four times (its
`supplementaryFiles` endpoint says "Article with id PMC5047208 is not open access one"), `europepmc.org`'s render
addresses are disallowed by robots, and Consensus "holds no text for it". The PMC page answered the first request
with a check that the visitor is human, which was left unsolved, and served the page to a second request four
minutes later. The corrected figure's image was not examined, only the statement and the legend. A bibliography
entry for the erratum, `tien2016correction`, is in the pass's
`data/raw/public_pages/fable_2026-11-28/item37a_tien_erratum/bib_entries.bib` (from the repository root; corrected on
commit: by this record's rule for relative paths the bare name is the check's own `bib_entries.bib`, which does not
hold it), with a proposed replacement for the
last sentence of the note of `tien2013identification`.

**Added 6 December 2026: item 1 of section 7 is done.** The owner asked "for 37a, list the 56 pore reactions" from the
Reactome release-98 exports of 4 December 2026. The list, with each reaction's class, conductance edge and catalyst
genes, is `docs/records/2026-12/item37a_pore_reactions_2026-12-06.md`, from a scratch build at commit `4fc91c9c` (56
reactions, 260 catalyst genes after the 37a (iii) and (v) removals, against 267 before). Items 3 to 6 of section 7 can
now be read against it; this record's text above is unchanged.
