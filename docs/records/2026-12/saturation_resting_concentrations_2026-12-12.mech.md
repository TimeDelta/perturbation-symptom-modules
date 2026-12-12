# Mechanical check, round 1, of `saturation_resting_concentrations_2026-12-12.md` (pass SAT-B, resting concentrations S0)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). What was checked: (a) each cited work exists; (b) each quotation is word for word in the saved source it is
cited from, or in a second rendering of it; (c) each line, section, page, table, figure or file reference points where
it says. **Whether a source supports what it is cited for was not judged**; that is the substance check, on Fable.
Nothing but this file and its progress log (`saturation_resting_concentrations_2026-12-12.mech.progress.md`) was
written outside the scratchpad's tool folders; the record, its table and its log were not edited, and nothing was
committed. Source text was not printed to the transcript: quotations were compared by script and are reported by
number and record line only.

Checked: the record as it stood at 18:10 on 12 December 2026 (246 lines, 22,193 bytes), the table beside it
(`saturation_resting_concentrations_2026-12-12.tsv`, 63 lines, 18,662 bytes) and the pass's log (`.progress.md`, 13
steps). Tools and outputs, in the scratchpad (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/`):
`satb_mech_tools/` (`check_sidecars.py`, `extract_quotes.py` and `quotes.json`, `build_texts.py` and `texts/`,
`check_quotes.py`, `check_ids.py`, `compare_ids.py`, `meta.py`, `tables.py`, `table_rows.py`, `figs.py`, `vdb.py`).
Page fetched by this check: `satb_mech_pages/39bbb95fc08b6f86.txt` (Europe PMC core records for 25 PMIDs, one request
through `experiments/read_public_page.py` of this worktree at 18:28:55Z, with its sidecar). The PubMed connector's
identifier converter was called twice (25 PMIDs, then PMID 26539081); it returns identifiers only.

## 1. Summary

**Blocking: none.** Every cited work exists and its identifiers agree in Europe PMC and PubMed; every quotation is
word for word in its saved source or in a second rendering; every file, symbol, decision row, section, table and figure
reference resolves.

**Non-blocking (11).**

- **N1. Line 241, "Eight works rest on their abstract alone": the section 10 table lists nine.** Pouwels and Frahm
  1998, Reinstrup et al. 2000, Lerma et al. 1986, Herman and Jahr 2007, Chiu and Jahr 2017, Parsons and Justice 1992,
  Ballarin et al. 1991, Burger et al. 1989 and Iotti et al. 1996 each have "abstract" as their copy read (lines 225,
  227, 229-233, 237, 238). Fix: "Nine".
- **N2. Line 5, "62 rows: 41 with a value, 21 marked not sourced": 21 rows have no value, but 20 carry the marker.** The
  62 rows and the 41 with a value are right. Of the 21 without a value, 20 have a note beginning "NOT SOURCED"; the
  21st, taurine outside cells (tsv line 30), says only that no absolute value was read. Fix: mark that row, or write
  "21 without a value".
- **N3. Line 190, "Erecińska and Silver 1994 (PMIDs 7972852, 7698493)": the second PMID is a different paper.** PMID
  7972852 is Erecińska and Silver 1994, Prog Neurobiol 43:37-71. PMID 7698493 is Erecińska, Nelson, Yudkoff and Silver
  1994, Biochem Soc Trans 22:959-965 (Europe PMC). Neither has an abstract in Europe PMC, as the record says. Fix the
  label for the second PMID. The pass's log (step 9) uses the same label.
- **N4. Q15 (line 120), Herman and Jahr 2007: not in the saved copy the record names, but word for word in a second
  rendering.** The record's copy read is "abstract (PubMed connector)" (line 230), saved as excerpts in
  `SAT-B_pages/connector_excerpts.md`. The Herman and Jahr section of that file does not contain the quotation or
  either of its two segments. Europe PMC's MEDLINE abstract (this check's `39bbb95fc08b6f86.txt`) holds it word for
  word, with the ellipsis standing for 7 words inside one sentence. Suggest adding the passage to the excerpt file,
  or naming the Europe PMC record as the rendering quoted.
- **N5. Q16 (line 139), Emir et al. 2012: the source's capital letter is lowered.** The source has the first word
  capitalised at the start of its sentence; the record lowers it to fit its own sentence. The quotation matches both
  renderings (BioC `560b18093749b8b4.txt` and Europe PMC's abstract) except for that letter. Suggest "[s]ignificant",
  or leave it as a typographic change.
- **N6. Line 111, "both numbers from Ronowska et al. 2018, its Tables 1 and 2": S0 is not a Table 2 entry.** The two
  Km values are in Table 1: 58 in the aspartate N-acetyltransferase row and 4.8 in the citrate synthase row. The S0
  "about 10 µM (mitochondria)" is the review's summary in its text (Q12, lines 102-103, also in its abstract). Table 2
  has no such value. Its mitochondrial rows read 7.5, 17.6, 14.1, 15.7, 28.5, and 10.9 for the SN56 line. Fix: cite
  the text, or the table, for S0. Tsv line 43 already calls "about 10" the review's summary.
- **N7. Tsv line 43, "7.5 to 17.6 across preparations" (cited to Table 2): the table's mitochondrial rows run 7.5 to
  28.5.** There are six mitochondrial rows (row indices 13, 15, 21, 23, 24, 28 of the BioC table), and one, at 28.5,
  falls outside the stated range. If the range is meant for some preparations only, say which ones. Whether that row
  belongs is a question for the substance check. The cytoplasm range on tsv line 44, 6.3 to 13.5, covers all three
  cytoplasm rows. Every other regional and cell-line value the record and table give is in Table 2's row of that
  name: cerebrum 7.0, thalamus 11.8, hippocampus 9.2, striatum 9.0, cerebellum 7.8, N9 15.9, C6 4.5, and SN56 10.9
  (mitochondria) and 7.2 (cytoplasm).
- **N8. Section 10 gives no PMCID for five works that have one.** They are van de Bank et al. 2015 (PMC4339538),
  Hutchinson et al. 2015 (PMC4550654), Ding et al. 2016 (PMC5441687), Ronowska et al. 2018 (PMC6052899) and Koschinski
  and Zaccolo 2017 (PMC5658382). Düsterwald et al. 2018 (PMC6200395) is in the same position in the table. Europe PMC
  and PubMed agree on each, and the saved BioC copies of these works are those PMC texts (their infons carry the same
  PMC numbers). Suggest adding them for the bibliography step.
- **N9. Three works are cited without full identifiers.**
  - Terpstra et al. 2016 (line 188) has none; the pass's log gives PMID 26502373 and PMC4846596, which resolve (doi
    10.1002/mrm.26022).
  - Zhu et al. 2015 (line 184) has only PMC4352772; it is PMID 25730862, doi 10.1073/pnas.1417921112.
  - Raimondo et al. 2015 (tsv lines 39-40) is cited by its key `raimondo2015ion`. The key exists in
    `docs/references.bib` (line 3298), and its PMID 26539081 resolves (PMC4612498, doi 10.3389/fncel.2015.00419).

  None of the three is in section 10's table. That is consistent with the record (nothing rests on Terpstra or Zhu
  2015, and Raimondo is cited from the code). Suggest giving the identifiers inline.
- **N10. Two failures in section 8 cannot be traced from the saved files.**
  - The HTTP 403 from github.com/agudmundson/mrs-database (line 181) has no saved trace, because the reader saves
    only pages it read.
  - Europe PMC's 500s for Zhu et al. 2015 (line 184): the pass folder's `SAT-B_ft1.log` holds eight transient HTTP
    500 answers (two rounds, 17:58:53Z and 18:02:12Z) but does not name the address, so it cannot be tied to
    PMC4352772. BioC's "No result can be found" for PMC4352772 is saved (`478f38e0765ee9c4.html`, Q18).

  Neither is an error. Recording the address beside each failure would make both checkable.
- **N11. One saved copy in the pass folder is unnamed.** `SAT-B_pages/9b37f7b019e81810.txt`, BioC's PubMed abstract
  of PMID 3725192, is named neither in the record nor in the pass's log. The log names its other false hit, PMID
  1656884. Suggest naming this one too, or noting it as a false hit.

For the session (not a defect of the record): the saved copies the record points to (line 7) are in the session's
scratchpad, not in the repository. Today all of them resolve, and every checksum equals its sidecar (section 5). Once
the record is filed on `main`, those pointers hold only while the scratchpad survives.

## 2. Quotations (b)

The record holds 18 double-quoted strings (Q1-Q18) and the table holds 2: Q19 'typical rest' and "assessed", here
Q21. A third string the script picked up in the table (Q20, an apostrophe on tsv line 45) is not a quotation. The
comparison normalises whitespace first. If that fails, it also normalises typography (dashes, quote marks, µ and μ,
NFKC). After that it tries case, and then the segments around an ellipsis in order.

| Q | Record line | Compared with | Result |
|---|---|---|---|
| Q1 | 3 | `docs/open_decisions.md` row 9.167 (line 277) | exact, once; in the row whose title dates the plan to the owner, 9 December 2026 |
| Q2 | 4 | row 9.167 | exact, once, immediately before Q1's text |
| Q3-Q6 | 40-41 | `mechanistic_pathway_learning/graph/membrane_potential.py` | exact; the tuple `IONS_WITH_A_CONDUCTANCE_TERM` is at line 79 as written |
| Q7 | 46 | `mechanistic_pathway_learning/graph/reactome_import.py` | exact, line 11 |
| Q8 | 48 | Human-GEM v2.1.1 `model/Human-GEM.yml` | exact: MAM00970c/e are named so |
| Q9 | 80 | Guo et al. 2024, BioC `de8ec321716b161c.txt`; Europe PMC abstract | exact in both |
| Q10 | 92 | `connector_excerpts.md` (Reinstrup section); Europe PMC abstract | exact in both; the glutamate value is followed by that unit in both renderings |
| Q11 | 95 | `connector_excerpts.md` (Herman and Jahr); Europe PMC abstract | exact in both |
| Q12 | 102-103 | Ronowska et al. 2018, BioC `1dbf6f4771b53ccb.txt`; Europe PMC abstract | exact in both |
| Q13 | 107 | Lerma et al. 1986, BioC `f19a33dbff9b5692.txt`; Europe PMC abstract | exact in both |
| Q14 | 114 | row 9.81 (line 201) | exact, once; it falls inside note (3) of the 6 November 2026 note (after its "(3)", before its "(4)") |
| Q15 | 120 | `connector_excerpts.md`; Europe PMC abstract | not in the excerpt; in Europe PMC's abstract with the ellipsis eliding 7 words inside one sentence (N4) |
| Q16 | 139 | Emir et al. 2012, BioC `560b18093749b8b4.txt`; Europe PMC abstract | matches except the source's initial capital (N5) |
| Q17 | 154-155 | row 9.167 | exact (across the record's line break) |
| Q18 | 185 | BioC answer for PMC4352772, `478f38e0765ee9c4.html` | exact |
| Q19 | tsv 39 | `membrane_potential.py`, the comment above `RESTING_CONCENTRATION_MILLIMOLAR` | exact (Raimondo et al. 2015, Table 1, as the comment cites it) |
| Q21 | tsv 45 | Ronowska et al. 2018, BioC | exact (twice in the text) |

## 3. Works and identifiers (a)

All 25 PMIDs named in the record, the table or the pass's log were checked. Europe PMC's core search returned 25 of
25 (`39bbb95fc08b6f86.txt`, hitCount 25). PubMed's identifier converter returned the same PMCIDs and DOIs for all 25.
PMID 26539081 (Raimondo et al. 2015) was resolved by the converter separately.

- Every PMCID the record gives matches both indexes: PMC8000945, PMC4772768, PMC11190064, PMC2843548, PMC3197892,
  PMC2670936, PMC5388241, PMC10561665 and PMC4352772.
- Every DOI it gives matches, compared without regard to case. That includes Düsterwald et al. 2018's
  10.7554/eLife.39575 in the table.
- Every volume and first page it gives matches: Metabolites 11:145; NMR Biomed 28:1455 and 28:306; Magn Reson Med
  62:868; Neurosurgery 47:701; J Neurosci 27:9736; Cell Rep 18:2576; Science 352:550.
- Every year matches.
- Author names match where the record names them: Ren, Sherry, Malloy; Herman, Jahr; Chiu, Jahr; Parsons, Justice;
  Koschinski, Zaccolo; Pouwels, Frahm. The one exception is PMID 7698493 (N3). Europe PMC writes "Tkác" without the
  háček; this is a diacritic of the index, not a different name.
- Each title is consistent with what the record says the work is. For example, Hutchinson et al. 2015 is the consensus
  statement of the 2014 International Microdialysis Forum.

The saved copies' own fields agree as well. Where the BioC infons carry PMID, volume and first page, these match: van
de Bank 25581510, 28, 306; Tkáč 19591201, 62, 868; Ding 27126038, 352, 550; Hutchinson 26194024, 41, 1517; Emir
21766380, 25, 152. The record says that four saved copies print a licence, and each does: Zhu et al. 2021's XML
`<license>` element links CC BY 4.0, Guo's infon reads CC BY, Ronowska's CC BY, and Koschinski's CC BY 4.0. Ding's
copy is the author manuscript (NIHMS857315), as line 234 says. Whether these licences are verified was not judged
here; that is the Opus licence step.

## 4. References into the worktree, Human-GEM and the sources (c)

**Code and repository.**

- All five files named exist: `mechanistic_pathway_learning/graph/tag_currency_metabolites.py`, `membrane_potential.py`,
  `reactome_import.py`, `experiments/read_public_page.py` and `scripts/fetch_raw_sources.sh`.
- `NEVER_CURRENCY_NAMES` (line 68) holds 27 names for the 16 molecules listed on line 38.
- `RESTING_CONCENTRATION_MILLIMOLAR` (lines 50-59) holds the eight values stated, with the comment's sources. Line
  43's 70 nM is the code's 7.0e-5 mM. The comment also gives Silver and Erecinska's 1.49-1.56 mM and 69-74 nM, as tsv
  lines 39-40 say.
- `reactome_import.py` names the `NEURON_` pools at lines 28 and 390, where the record writes `NEURON_<id>` for the
  code's `NEURON_<base><compartment>`.
- `scripts/fetch_raw_sources.sh` pins `v2.0.1` (line 127).
- Rows 9.167 (line 277), 9.81 (line 201) and 9.112 (line 232) of `docs/open_decisions.md` exist. Row 9.112 records
  that no per-class chloride data was found (lines 127 and tsv 38).
- `docs/references.bib` holds `raimondo2015ion` (line 3298) and `dusterwald2018chloride` (line 3286).

**Human-GEM.** In `/home/user/sysbiochalmers/human-gem`, `git describe` gives v2.1.1 and HEAD is 6812be2a. The
SHA-256 of `model/Human-GEM.yml` is daee00ca...c5a904. Its compartments are c, e, g, i, l, m, n, r and x, with no
vesicle compartment. All 66 distinct id-and-compartment pairs in the table's first column exist in v2.1.1, each with
the name and compartment the row gives (`check_ids.py`). Every row has 12 columns.

**Internal references.** Line 29 points to section 7, line 33 to section 8, line 128 to section 1, line 144 to 4.3
point 3, lines 165-167 to sections 1 and 8, and line 211 to section 6. Each points to what it names.

**Tables and figures in the sources.** Each was checked by booleans and counts, without printing text.

- Ronowska et al. 2018, Tables 1 and 2: N6 and N7.
- van de Bank et al. 2015: the record's "one uniform table" (lines 83-87; tsv lines 11-21) is its Table 3.
  - All 14 grey-matter means sit in the row labelled for the posterior cingulate, and all 14 white-matter means in
    the row labelled for the corona radiata.
  - All 11 SDs of each sit in the SD rows below them. The 14 columns are Asc, Asp, GABA, Gln, Glu, GSH, mI, Lac, PE,
    Scyllo, NAA+NAAG, Cre+PCr, Glc+Tau and GPC+PCh.
  - Suggest naming "Table 3".
- Tkáč et al. 2009, Fig. 4 (line 188; log step 6): its caption describes an occipital profile with SD error bars.
- Ren et al. 2015, Fig. 2b (line 189): the Ren section of `connector_excerpts.md` names Fig. 2, panel 2b and Mg.
- Zhu et al. 2021, Fig. 4 (line 189): the caption of the XML's "Figure 4" names Mg.
- Ding et al. 2016, "figures and table S1" (line 189): the Fig. 3 caption names extracellular Ca2+, the Fig. 4 caption
  names extracellular Mg2+, and the text names table S1 twice.
- Emir et al. 2012 and Terpstra et al. 2016 (line 188, values in figures): their tables (Emir T1 and T2, Terpstra T1)
  name no metabolite, which is consistent with the record.

**Saved-copy pointers.** Each of the 16 file names in section 10 maps, through its sidecar address, to the PMID or PMCID
of the work it is listed under. These are `258c43e229261324` (PMC8000945), `de8ec321716b161c` (PMC11190064),
`42527d9abbebc9d1` (25581510), `ee7cde9ac16586f9` (PMC2843548), `14c19d961ebefcc9` (9438437), `560b18093749b8b4`
(PMC3197892), `0a132cb94e80c180` (26194024), `f19a33dbff9b5692` (3790989), `f35008ab8bcad891` (1727431),
`7d49765df00dca8c` (1877368), `efa1844ec5a8312b` (27126038), `1dbf6f4771b53ccb` (30050410), `c7e8c602fe1ecf4c`
(29074866), `cff7b6aed4ab2d2c` (2577130), `edca69cf92a706c7` (8842030) and `724982e7f1195298` (PMC10561665).
`connector_excerpts.md` has a section for each of the four works the record says were read through the PubMed
connector (Ren, Reinstrup, Herman and Jahr, Chiu and Jahr).

## 5. Saved copies

The SHA-256 and byte count of all 34 saved copies in `SAT-B_pages/` were recomputed. Each equals its `.json` sidecar,
and `connector_excerpts.md` equals its `.sha256`. Every sidecar records status 200.

## 6. Not checked here

- Whether each source supports the claim it is cited for, and the arithmetic of sections 4.2 and 6, is substance; that
  is the Fable check.
- Numbers outside the tables named above were not compared with their sources. Those are Zhu et al. 2021's and Ren
  et al. 2015's values in text, and the microdialysis values.
- The connector's failure to return a full text for PMC4352772 (line 184) was not re-tried.
