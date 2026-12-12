# Mechanical check, round 2, of `saturation_resting_concentrations_2026-12-12.md` (pass SAT-B, resting concentrations S0)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). This round checks the record and table as the fix pass left them (B1 to B4 of the substance check applied).
What was checked: (a) each cited work exists; (b) each quotation is word for word in its saved source or in a second
rendering; (c) each line, section, table, figure, equation or file reference points where it says. **Whether a source
supports what it is cited for was not judged**; that is the substance check, on Fable. Nothing was written but this
file and its progress log (`saturation_resting_concentrations_2026-12-12.mech2.progress.md`); the record, the table and
the other logs were not edited, and nothing was committed. Source text was not printed to the transcript: quotations
were compared by script, and only match results, counts and booleans were printed.

Checked: the record as it stands (299 lines, 28,940 bytes, written by the fix pass at 19:03), the table
(`saturation_resting_concentrations_2026-12-12.tsv`, 63 lines, 12 columns each), and, for the history quotations, the
pre-fix versions at HEAD (`436cf068`, 22,193 and 18,662 bytes). Tools and outputs are in the scratchpad
(`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/satb_mech2_tools/`):
`extract_quotes.py`, `quotes.json`, `build_texts.py`, `texts/`, `check_quotes.py`, `ids.py`, `ids.json`,
`converter.json`, `compare_ids.py`, `granerud_t3.py`, `ren_checks.py`, `misc_checks.py`, `dated_changes.py`,
`eq_cmp.py`, `check_sidecars2.py`. Pages fetched by this round, through `experiments/read_public_page.py` of this
worktree, are in `satb_mech2_pages/` with their sidecars: `ab90b78662bf79ff.txt` (Europe PMC core records for 25
PMIDs, 19:23:54Z) and `37bbfd96b9d39ee3.txt` (NCBI BioC of PMC4772768, Ren et al. 2015, 19:24:39Z). The PubMed
connector's identifier converter was called twice (25 PMIDs, then 2); it returns identifiers only.

## 1. Summary

**Blocking: none.** Every cited work exists and its identifiers agree in PubMed and Europe PMC. Every quotation is word
for word in its saved source or in a second rendering, and the six quotations of the record's own earlier wording are
each in the pre-fix record. Every file, symbol, decision row, section, table and figure reference resolves. The fix
pass's new pointers (Granerud et al. 2025 Table 3, Ren et al. 2015 Table 1 and Fig. 2b, Ballarin et al. 1991, the
substance check's B1 to B4) point where they say.

**Non-blocking (15).** M1 to M11 are round 1's N1 to N11. The fix pass left them alone because they were outside its
brief (its log, step 5), and each still stands; line numbers below are the record's current ones. M12 to M15 are new.

- **M1 (round-1 N1). Line 294, "Eight works rest on their abstract alone": the section 10 table lists nine.** They are
  Pouwels and Frahm (line 277), Reinstrup (279), Lerma (282), Herman and Jahr (283), Chiu and Jahr (284), Parsons and
  Justice (285), Ballarin (286), Burger (290) and Iotti (291). Granerud et al. 2025, the row the fix pass added (280), is
  a BioC full text, so the count is still nine. Fix: "Nine".
- **M2 (round-1 N2). Line 5, "21 marked not sourced": 21 rows have no value, but only 20 carry the marker.** The
  21st, taurine outside cells (tsv line 30), does not begin with "NOT SOURCED". The other counts hold: 62 rows, 41 with
  a value. One of the 41, Pi outside cells (tsv line 5), is now marked not usable as S0 as it stands. That leaves
  "41 with a value" literally true, but a reader may take it to mean 41 usable values.
- **M3 (round-1 N3). Line 232, "Erecińska and Silver 1994 (PMIDs 7972852, 7698493)": the second PMID is a different
  paper.** PMID 7698493 is Erecińska, Nelson, Yudkoff and Silver 1994, Biochem Soc Trans 22:959-965 (Europe PMC, this
  round). PMID 7972852 is Erecińska and Silver 1994, Prog Neurobiol 43:37-71. Europe PMC holds no abstract for either.
- **M4 (round-1 N4). Line 145, Herman and Jahr 2007, "many receptors ... would be activated or desensitized".** The
  copy the record names (line 283, "abstract (PubMed connector)", saved as `connector_excerpts.md`) does not hold
  it. Europe PMC's abstract (this round's `ab90b78662bf79ff.txt`) holds it, with the ellipsis standing for words
  inside one sentence. Suggest adding the passage to the excerpt file, or naming the Europe PMC record.
- **M5 (round-1 N5). Line 176, Emir et al. 2012: the quotation lowers the source's initial capital.** Both renderings
  (BioC `560b18093749b8b4.txt` and Europe PMC's abstract) match except for that letter.
- **M6 (round-1 N6). Line 134, "both numbers from Ronowska et al. 2018, its Tables 1 and 2": S0 is not a Table 2
  entry.** Table 1 holds the two Km values (58 and 4.8). The S0 of "about 10 µM" is the review's summary in its text
  (line 118). Table 2's mitochondrial rows hold 7.5, 17.6, 28.5 and others, but no 10.
- **M7 (round-1 N7). Tsv line 43, "7.5 to 17.6 across preparations" (Table 2): one mitochondrial row of Table 2 is
  28.5.** Rechecked this round: 7.5, 17.6 and 28.5 are all in Table 2. The cytoplasm range on tsv line 44, 6.3 to 13.5,
  is in Table 2 as before.
- **M8 (round-1 N8). Section 10 gives no PMCID for five works that have one.** They are van de Bank et al. 2015,
  PMC4339538 (line 275); Hutchinson et al. 2015, PMC4550654 (281); Ding et al. 2016, PMC5441687 (287); Ronowska et
  al. 2018, PMC6052899 (288); and Koschinski and Zaccolo 2017, PMC5658382 (289). Düsterwald et al. 2018, PMC6200395,
  is in the same position in the table (tsv lines 33-38). PubMed's converter and Europe PMC agree on each. New this
  round: line 280 gives no journal, volume or page for Granerud et al. 2025, though the other rows give them. It is
  Acta Neurochir (Wien) 167:62, and both indexes agree.
- **M9 (round-1 N9). Three works are cited without full identifiers.**
  - Terpstra et al. 2016 (line 230) has none. It is PMID 26502373, PMC4846596, doi 10.1002/mrm.26022 (converter, this
    round).
  - Zhu et al. 2015 (line 226) has only PMC4352772. It is PMID 25730862, doi 10.1073/pnas.1417921112.
  - Raimondo et al. 2015 is cited by the key `raimondo2015ion` (tsv lines 39-40). That is PMID 26539081, PMC4612498,
    doi 10.3389/fncel.2015.00419, and all three resolve.
- **M10 (round-1 N10). Two failures in section 8 cannot be traced from the saved files.** One is the HTTP 403 from
  github.com/agudmundson/mrs-database (line 223). The other is Europe PMC's 500s for Zhu et al. 2015 (line 226). The
  pass folder's `SAT-B_ft1.log` does not name the address.
- **M11 (round-1 N11). One saved copy is named nowhere.** `SAT-B_pages/9b37f7b019e81810.txt` (BioC's abstract of
  PMID 3725192) is named neither in the record nor in the pass's log.
- **M12 (new). Line 9-10, "Each corrected place carries the date": five of the 17 record blocks the fix changed carry
  no date.** A block diff against HEAD finds 17 changed blocks. Twelve carry "12 December 2026". The five that do not:
  - line 25 (section 1: the free Mg2+ entry now points to a derived value in 4.2);
  - line 61 (section 3, the family A row: "for Pi two pool sizes per tissue, not two concentrations");
  - lines 79-86 (4.1: Ren's Pi values now described as pool sizes per tissue);
  - line 153 (4.3 point 4: "a derived one is in 4.2");
  - line 286 (section 10: the Ballarin row now reads 40 to 460 nM).

  In the table, six of the ten rows the fix changed carry no date. They are tsv lines 2 (the ATP note, MgATP share), 4
  (the Pi `c` note), 23 to 25 (Granerud as second source) and 27 (the receptor-current glutamate note). Lines 5, 10, 26
  and 32 are dated. Suggest dating these places, or narrowing the header's sentence to the passages that carry the
  date.
- **M13 (new). The header names one folder of saved copies, and the record now relies on three.** Lines 10-12 name
  `SAT-B_pages/`. Line 280 cites `SAT-B_check_pages/bd9b2b4e6da3c837.txt` ("beside `SAT-B_pages/`"). Line 273 cites
  `SAT-B_fix_pages/ren2015_excerpts.md` without saying where that folder is. Both resolve under the same
  `fable_queue_1212/` folder, and both match their sidecar or `.sha256`. Suggest naming all three folders in the
  header.
- **M14 (new). "Eq. 10" and "Eq. 11" of Ren et al. 2015 (lines 126-130; tsv line 2) rest on one saved rendering.**
  - The equation numbers are in the fix pass's `SAT-B_fix_pages/ren2015_excerpts.md`, which transcribes the
    connector's text. They are not in the BioC rendering of PMC4772768 fetched this round. That rendering drops display
    equations (it has no formula passages) and carries only in-text references to other equations, numbered 6 and 7.
  - The BioC rendering does hold the quantities the record takes from those equations and from Table 1. Its text has
    kd = 0.05 mM and the limiting shifts 10.82 and 8.32. Its Table 1 has −7.56 ± 0.02 and −16.15 ± 0.05, as the record
    says.
  - The record's transcription of the two equations matches the excerpt in every letter and digit. The only
    differences are bracketing symbols and an explicit multiplication sign (`eq_cmp.py`, which printed the record side
    only).
  - The recheck pass read the two equation numbers in the connector's full text (its log, step 5), but did not save
    that text.
  - A second rendering that numbers the equations was sought. Europe PMC's `fullTextXML` for PMC4772768 answered HTTP
    500 five times, between 19:26:35Z and 19:30:36Z, each retried on the same host. The PMC article page answered with
    a check that the visitor is human (19:31:00Z), recorded as a refusal and not read around.
  - Suggest saving the connector's equation passage beside the excerpt, or retrying Europe PMC later.
- **M15 (new; a cross-reference, not judged here). Section 1 contradicts section 5 and tsv line 5 on Pi outside
  cells.** Section 1 (lines 21-22) still lists "Pi (inside and outside cells)" under "reached with a number". Section
  5 (lines 170-171) and tsv line 5 say the outside value is not usable as S0 as it stands, and section 1 has no pointer
  to them. The recheck pass noted the same (its log, step 7). Whether the line should change is for the session.

For the session (not a defect of the record): as in round 1, every saved copy the record points to is in the
session's scratchpad, not in the repository. Today all of them resolve, and every checksum equals its sidecar (section
5).

## 2. Quotations (b)

The record holds 30 double-quoted strings and the table holds 6 single-quoted ones (Q1 to Q36, by `extract_quotes.py`).
Q29 ("Linear", line 244) is the record's own term, not a quotation. The comparison first normalises whitespace. If
that fails, it also normalises typography (dashes, quote marks, µ and μ, NFKC). After that it tries case, and then the
segments around an ellipsis, in order.

| Q | Where | Compared with | Result |
|---|---|---|---|
| Q1, Q2 | lines 3, 4 | `docs/open_decisions.md` row 9.167 (line 277) | exact, once each |
| Q3-Q6 | lines 44-45 | `mechanistic_pathway_learning/graph/membrane_potential.py` | exact; the tuple is at line 79 |
| Q7 | line 50 | `mechanistic_pathway_learning/graph/reactome_import.py` | exact, once (line 11) |
| Q8 | line 52 | Human-GEM v2.1.1 `model/Human-GEM.yml` | exact |
| Q9 | line 86 | Guo et al. 2024, BioC `de8ec321716b161c.txt`; Europe PMC abstract | exact in both |
| Q10 | line 97 | Reinstrup, `connector_excerpts.md`; Europe PMC abstract | exact in both; in both, the glutamate value 16 ± 16 is followed by that unit |
| Q11 | line 97 | the record at HEAD (pre-fix) | exact (history quotation) |
| Q12 | line 99 | Granerud et al. 2025, BioC `SAT-B_check_pages/bd9b2b4e6da3c837.txt` | exact; it is the header of Table 3's glutamate column |
| Q13 | lines 100-101 | Granerud, BioC | exact, once, in a paragraph that names Reinstrup |
| Q14 | lines 105-106 | Granerud, BioC | exact, once, in a paragraph that names Reinstrup |
| Q15 | line 108 | Herman and Jahr, `connector_excerpts.md`; Europe PMC abstract | exact in both |
| Q16 | line 111 | Ballarin et al. 1991, BioC `7d49765df00dca8c.txt`; Europe PMC abstract | exact in both |
| Q17 | line 113 | the record at HEAD | exact (history) |
| Q18 | lines 118-119 | Ronowska et al. 2018, BioC `1dbf6f4771b53ccb.txt`; Europe PMC abstract | exact in both |
| Q19 | line 123 | Lerma et al. 1986, BioC `f19a33dbff9b5692.txt`; Europe PMC abstract | exact in both |
| Q20 | line 137 | row 9.81 (line 201) | exact, once; inside note (3), between its "(3)" and "(4)" |
| Q21 | line 144 | the record at HEAD | exact (history) |
| Q22 | line 145 | Herman and Jahr, `connector_excerpts.md`; Europe PMC abstract | not in the excerpt; in Europe PMC's abstract with the ellipsis (M4) |
| Q23 | lines 166-167 | the record at HEAD | exact (history) |
| Q24 | line 168 | Ren et al. 2015, `SAT-B_fix_pages/ren2015_excerpts.md`; BioC PMC4772768 (this round); `connector_excerpts.md` | exact in all three |
| Q25 | line 176 | Emir et al. 2012, BioC `560b18093749b8b4.txt`; Europe PMC abstract | matches except the initial capital (M5) |
| Q26 | lines 196-197 | row 9.167 | exact, once |
| Q27 | line 227 | BioC answer for PMC4352772, `478f38e0765ee9c4.html` | exact |
| Q28 | lines 243-244 | the record at HEAD | exact (history) |
| Q30 | line 255 | the record at HEAD | exact (history) |
| Q31 | tsv line 5 | Ren, `ren2015_excerpts.md`; BioC PMC4772768 | exact in both (same as Q24) |
| Q32, Q33 | tsv line 26 | Granerud, BioC | exact (same as Q12, Q13) |
| Q34 | tsv line 32 | Ballarin, BioC; Europe PMC abstract | exact in both (same as Q16) |
| Q35 | tsv line 39 | `membrane_potential.py`, the comment above `RESTING_CONCENTRATION_MILLIMOLAR` (line 56) | exact, once |
| Q36 | tsv line 45 | Ronowska, BioC | exact (twice in the text) |

The fix log (step 6) says the record now quotes its own earlier wording six times as dated history. They are Q11,
Q17, Q21, Q23, Q28 and Q30, and all six are found. The table's two history statements also hold against HEAD: tsv line
26, "this read n = 9", matches a HEAD row 26 that held "n = 9"; and tsv line 32, "the row carried 40 alone", matches a
HEAD value cell of "40". Line 193, "ATP stood with NADH in the sentence before", matches HEAD section 6, which holds one
sentence naming both.

## 3. Works and identifiers (a)

The record and table name 24 PMIDs, 10 PMCIDs and 17 DOIs (`ids.py`). With PMID 26539081 for `raimondo2015ion`, 25
PMIDs were resolved by the PubMed connector's converter and by Europe PMC's core search (hitCount 25). Terpstra et al.
2016 and Zhu et al. 2015 were resolved by the converter.

- Every PMCID the record gives matches both indexes: PMC8000945, PMC4772768, PMC11190064, PMC2843548, PMC3197892,
  PMC11889025, PMC2670936, PMC5388241, PMC10561665 and PMC4352772.
- Every DOI matches, compared without regard to case. That includes the table's 10.7554/eLife.39575.
- Every volume and first page matches: Metabolites 11:145; NMR Biomed 28:1455 and 28:306; Magn Reson Med 62:868;
  Neurosurgery 47:701; J Neurosci 27:9736; Cell Rep 18:2576; Science 352:550.
- Every year matches.
- Authors match wherever the record names them. The one exception is PMID 7698493 (M3).
- **New this round: Granerud et al. 2025** is PMID 40055196, PMC11889025, doi 10.1007/s00701-025-06424-8. Both indexes
  agree, and so do the saved BioC copy's infons. Europe PMC titles it "Cerebral microdialysis values in healthy brain
  tissue - a scoping review" and types it a scoping review, as line 280 describes it. Its saved copy's licence infon
  names CC BY-NC-ND with the 4.0 address, as line 280 says. Whether that licence is verified was not judged here; that
  is the Opus licence step.

## 4. References into the worktree, Human-GEM and the sources (c)

**Code and repository.** The worktree's HEAD has not changed these files since round 1. No commit after 18:00 touches
`mechanistic_pathway_learning/graph/`, `docs/open_decisions.md` or `scripts/`, and none is modified in the working
tree.

- `NEVER_CURRENCY_NAMES` holds 27 names.
- `IONS_WITH_A_CONDUCTANCE_TERM` is `("Na+", "K+", "Cl-", "Ca2+")` (line 79).
- `RESTING_CONCENTRATION_MILLIMOLAR` holds the eight values of line 45 (Ca2+ in `c` is 7e-05 mM, that is 70 nM).
- `reactome_import.py` line 11 holds Q7, and lines 28 and 390 name the `NEURON_` pools.
- `scripts/fetch_raw_sources.sh` pins `v2.0.1` (line 127).
- Rows 9.167 (line 277), 9.81 (line 201) and 9.112 (line 232) exist, and 9.112 names chloride and the per-class
  question.

**Human-GEM.** `/home/user/sysbiochalmers/human-gem` is at v2.1.1 (HEAD `6812be2a`), and `model/Human-GEM.yml` still
hashes to `daee00ca...`, as in round 1. The table's id, name and compartment columns are unchanged since round 1. The fix
changed only unit, value, second-source and note cells, on 10 rows. So round 1's finding stands: all 66
id-and-compartment pairs exist with the name and compartment given.

**The record's own cross-references**, each checked against the text it points to:

- line 8: the substance check's B1 to B4 cover Pi in section 5, ATP in option 1, adenosine and the Reinstrup glutamate
  row (`.check.md` lines 29, 40, 53, 58);
- line 10: `.fix.progress.md` exists;
- lines 25-26 and 153 point to 4.2, which holds the free Mg2+ bullet;
- lines 61 and 84 point to section 5, which holds the Pi passage;
- line 125: the substance check holds the derivation's constants (kd 0.05, 10.82, 8.32, MgATP);
- lines 157 and 159 point to point 1 and to 4.2;
- line 181 points to 4.3 point 3;
- lines 193 and 246 point to 4.2;
- line 202's "worked example" is in 4.2;
- lines 208-210 point to section 8;
- line 245's "section 6 says sourced S0 matter most for ATP" is section 6's last bullet;
- line 254 points to 4.1;
- line 264 points to the spreads in section 6.

**Granerud et al. 2025, Table 3** (`granerud_t3.py`; booleans and counts only):

- "Glutamate (µmol/L)" is the header of Table 3's glutamate column.
- Reinstrup's study block has N 9. Its awake row at a flow of 0.3 holds 16 ± 16 (glutamate) and 1.7 ± 0.9, 2.9 ± 0.9
  and 166 ± 47. Those are the glucose, lactate and pyruvate values that both renderings of the Reinstrup abstract
  print, as line 99 says.
- The Kanthan row holds 20.22 ± 3.39, the word SEM, temporal lobe and a flow of 2.
- The Lindvall row holds 1.66 ± 0.70, awake, at a flow of 1.
- The Buchanan rows hold 2.33 ± 1.97 (amygdala row) and 2.84 ± 2.43 (hippocampus row), awake, at a flow of 5.
- Table 3 has seven glutamate values in four study blocks, and the text says "four of glutamate". That matches lines
  102-104 and tsv line 26.

**Reinstrup et al. 2000 abstract.** Both renderings print the glutamate value as 16 ± 16 followed by "mmol/L", the
glucose, lactate and pyruvate values of line 96, LPR 23 ± 4 (tsv line 25) and a flow of 0.3 µl/min.

**Ballarin et al. 1991.** Both renderings hold the resting estimates "40, 110 and 580 nM", in vitro calibration and
the 40-460 nM range, as lines 111-113 and tsv line 32 say.

**Ren et al. 2015** (`ren_checks.py` on BioC PMC4772768, whose infons give PMID 26404723, volume 28, first page 1455
and doi 10.1002/nbm.3384):

- Table 1 holds the six values the record takes from it: −7.56 ± 0.02, −16.15 ± 0.05, 0.30 ± 0.09, 0.85 ± 0.11,
  4.37 ± 0.39 and 0.28 ± 0.13.
- The text holds n = 12, 43 ± 15, pH 6.99 and 7.38, "non-localized", kd 0.05 mM, and the shifts 10.82 and 8.32.
- The Fig. 2 caption has a panel (b) and names Mg after it, as line 131 and tsv line 10 say.
- Equation numbers: M14.

**Unchanged since round 1 and not re-run beyond a spot check:**

- Ronowska Tables 1 and 2 (M6, M7; rechecked, same result).
- van de Bank Table 3.
- Tkáč Fig. 4.
- Zhu 2021 Fig. 4.
- Ding figures and table S1.
- Emir's and Terpstra's tables.
- The sidecar mapping of the 16 file names in section 10.

## 5. Saved copies

- The SHA-256 and byte count of all 36 saved copies with sidecars were recomputed: 34 in `SAT-B_pages/` and 2 in
  `SAT-B_check_pages/`. Each equals its `.json` sidecar, and every sidecar records status 200.
- `connector_excerpts.md` equals its `.sha256`, and so does `SAT-B_fix_pages/ren2015_excerpts.md`.
- This round's two pages have sidecars written by the reader: `ab90b78662bf79ff` (sha256 `ab90b786...`, 172,725 bytes)
  and `37bbfd96b9d39ee3` (sha256 `37bbfd96...`, 72,304 bytes).

## 6. Not checked here

- Whether each source supports the claim it is cited for, and the arithmetic of 4.2 (the free Mg2+ and MgATP share)
  and of section 6, are substance, on Fable. The recheck pass recomputed that arithmetic (its log, step 6).
- Zhu et al. 2021's values in text and van de Bank's values were not compared again, since they are unchanged since
  round 1. Round 1 placed van de Bank's in its Table 3, and did not compare Zhu's.
- The three primary papers Granerud tables (Kanthan 1995, Lindvall 2008, Buchanan 2016) are cited only as Granerud
  tables them. Their identifiers are not in the record and were not resolved.
