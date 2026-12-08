# Check of the record "Item 21: the glutathione peroxidase rows of sheet question 32" (pass P10)

Independent check, 8 December 2026. Model: Fable 5.2 (`claude-fable-5-2`). Record checked:
`docs/records/2026-12/item21_gpx_rows_question32_2026-12-08.md`, with its rows file and saved pages. Progress log of
this check: `item21_gpx_rows_question32_2026-12-08.check.progress.md` beside this file. This check wrote only these two
files; scratch copies are in the session's scratch folder (`P10_check_figs/`, `P10_check_pages/`).

**Verdict: sound.** Nothing blocking was found. Seven minor points follow; the first four are corrections to wording in
the record, the rest are for the session.

## 1. What was checked and held

- **The owner's rulings.** Section 1 and the `ruling` cell carry "option b" (GPX1 or GPX2 or GPX4) and "hold out" for
  MAR01389 as the brief and `questions1207/owner_answers_1208.md` (D4 and the third batch) give them. The record says
  the cell is the session's reading and not yet on `main`. No MAR01389 row is proposed. The record rules nothing: the
  four choices it meets are put as questions in section 8.
- **Every quotation from Schwarz et al. 2023** (12 passages, the Table 1 name, the licence sentence, the shareholders
  statement) is in the saved Europe PMC XML (`pages/8d56eecd738eac04.txt`, PMC9827380, PMID 36608588, DOI as given),
  word for word, and says what the record says it says.
- **Licences.** Schwarz 2023: the licence element reads "This is an open access article under the CC BY license
  (http://creativecommons.org/licenses/by/4.0/)."; Crossref's saved record gives the version of record
  `http://creativecommons.org/licenses/by/4.0/` from 2022-12-27. Archambault 2018: licence element
  `http://creativecommons.org/licenses/by/4.0/` in the saved XML. UniProt: "Distributed under the Creative Commons
  Attribution (CC BY 4.0) License" in each of the three flat files.
- **UniProt.** Entry versions 251, 216, 236 (04-NOV-2026). RHEA:76699 and RHEA:76707 are on P07203 and P36969 with
  `ECO:0000269|PubMed:36608588` and are absent from P18283, which holds the class reaction and exactly the seven
  specific reactions the record lists.
- **Figures**, re-extracted from the saved zip and read: Fig. 4B draws GPX2's three HpEPE bars in the pale colour
  (about 4, 2 and 1 U/mg); GPX1 about 70, 38, 57 and GPX4 about 15, 8, 19, solid. Fig. 3G: GPX4 lowest, GPX1 next,
  GPX2 on the blank. Fig. S3G: the trace in the blank's colour falls fastest (about 0.98 to 0.77) and GPX1's least.
  Fig. S4D: 26.5 ng against 4.7 ng. All as the record reads them.
- **Abstracts** (PubMed connector): Powell 1995 (PMID 8847485), Sutherland 2001 (PMID 11115402, PMC1221546,
  doi 10.1042/bj3530091) and Chu 1993 (PMID 8428933) exist with the journal, volume and pages given, and their five
  quotations are verbatim. Sethi 1996 and Cepinskas 1994 are as described. All cited works are journal articles; no
  preprint is cited.
- **Identifiers.** ENSG00000233276 = GPX1, ENSG00000176153 = GPX2, ENSG00000167468 = GPX4 on the UniProt flat files,
  HGNC REST and Ensembl REST saved pages (UniProt cites gene versions .9 and .20 where Ensembl now reports 10 and 21;
  the stable identifiers are the same).
- **Supplier inserts.** Item 42210 is 5(S)-HpEPE, "5S-hydroperoxy-6E,8Z,11Z,14Z,17Z-eicosapentaenoic acid"; item 42710
  is the 15(S) compound.
- **The pinned model and the rows.** Names, equations, reversibility, empty gene rules, species formulas and charges
  re-read in 2.0.1 and 2.1.1; the balance recomputed (C40 H61 N6 O16 S2, charge -3 each side). The rows file's header
  equals the table's; its six rows equal the record's block cell for cell and the saved generator reproduces the file
  byte for byte. The format check was rerun: the table with the six rows parses and applies to the pinned SBML, both
  reactions one-way with the corrected participants, names and three genes. Nothing under `configs/` is changed.
- **Absence of a second measurement.** The record's first PubMed query returns the same two papers. One further query
  of this check (29 hits, 10 abstracts read) found no named peroxidase measured on an EPA hydroperoxide.
- **The refusal.** `europepmc.org/articles/PMC9827380/bin/gr4.jpg` is refused by robots when requested again.
- Every question of the brief has its section; the record uses "compound" throughout.

## 2. Findings (all minor)

1. **Archambault quotation is called verbatim but is transliterated** (section 6; source_2 of the MAR02559 equation
   and name rows). The paper prints "dihomo-γ-linolenic acid"; the rows write "dihomo-gamma-linolenic acid" inside the
   quotation marks. The table is ASCII throughout, so the spelling is the table's convention; the record should say
   "verbatim but for the Greek letter".
2. **"That matches the paper's solid and transparent bars for GPX2" is not exact** (section 4, "UniProt, entry by
   entry"). In Fig. 4B the GPX2 bar for 15S-HpEDE is solid, yet UniProt gives GPX2 no eicosadienoate reaction. UniProt's
   omissions follow the paper's sentence ("The activity of GPX2 against all three hydroperoxides derived from
   eicosapentaenoic acid ... eicosadienoic acid (15S-HpEDE) and docosahexaenoic acid (17S-HpDHA) was very low"), not
   the bar colours one for one. The finding on the two EPA substrates is unaffected.
3. **Finding 2 (Fig. S3G) compares raw traces with per-milligram activities without the enzyme amounts.** The traces
   use 10 nM GPX1 against 115 nM GPX2 and 120 nM GPX4 (the Fig. S3 legend, which the progress log quotes and the record
   does not), so a GPX1 trace falling less than the GPX4 trace is expected, as in Fig. 3G. What cannot be squared
   with Fig. 4 is the blank-coloured trace falling fastest and GPX2's falling faster than both others. The record's
   conclusion stands; its sentence and the note of the two MAR02545 rows should state the concentrations.
4. **No licence is quoted for HGNC REST or Ensembl REST.** They are used only to confirm three identifiers. HGNC is
   CC0 in `docs/data_sources.md`; the record should cite that row and say what Ensembl's terms are or that they were
   not read.
5. **The route to the figures is the owner's to rule, and the rows depend on it too.** Question 4 says so for the
   record's findings; the `source_1` and `note` cells of the gene-rule rows also cite Fig. 3G, Fig. 4B, Fig. S3G and
   Fig. S4D, so they would need rewording if the owner reads the route as closed.
6. **Upstream statements are carried from 24 November unchecked** (issue #1173, pull request #1177, the "moderate"
   grade). The record says so. This check could not re-read them either: GitHub access to that repository is not
   enabled in this session.
7. **For the session at filing:** none of the five papers has an entry in `docs/references.bib`; the record, its rows
   file and its pages folder are not in `configs/documentation_registry.json`; the `ruling` cell waits on the owner's
   confirmation of the session's reading. The first of these is in the pass's progress log but not in the record's
   section 9.

## 3. Not done by this check

- Rhea's refusal of the reader, the HTTP 403 from portlandpress.com and the transient 500 on Sutherland's XML were not
  requested again.
- The two Consensus searches were not rerun.
- No permission request went unanswered. No text addressed to an AI assistant was met. Nothing of the owner's went
  into any request.
