# Verification of `ph_optimum_curation_9135_2026-12-08.md` after its correction (decision 9.135, pass S1)

## Round 1, 8 December 2026

Run on Fable 5.2 (claude-fable-5-2), no fallback. This round wrote this report and its progress log
(`ph_optimum_curation_9135_2026-12-08.recheck.progress.md`) and nothing else. Working files are in the session
scratchpad under `fable_queue_1208/S1_recheck_work/`.

**Verdict: sound.** All five blocking findings and all ten minor findings of the earlier check
(`ph_optimum_curation_9135_2026-12-08.check.md`) are resolved in the record, its CSV and its bibliography drafts, and
resolved correctly against the saved sources. The text added by the fix (42 changed passages and the new section 13,
found by a diff against `S1_work/record_round2_copy.md`) was checked in full; nothing blocking was found in it. Nine
minor points are listed in section 3. The record rules nothing, quotes the owner correctly against `origin/main` at
`5a6cd996`, and still asks the five questions its brief requires.

### 1. The earlier findings, one by one

| Finding | Resolved? | What was re-read |
|---|---|---|
| B1, PLA2G15 "no activity at pH 7.4" | Yes | `connector_fulltext_PMC6027918.txt`: the five sentences now quoted in section 12 and the CSV are there, each attributed to the right form (wild type on DOPC "very low at pH 7.4"; D13F on POPC and OPPC; three forms on OMPC, data not shown); the 4.5 stands in the sentence of hypothesis. See minor point 1. |
| B2, tranche rule and transporters | Yes | `S1_work/stage1_deviation_2.1.1.json` and `tranche1.json`: four proteins at a nominal 1.6; POLN and NEU2 stored as 1.6000000000000005 and in; ENPP2 and SLC7A5 stored as 1.5999999999999996 and out; SLC29A3 at 3.5; SLC11A2 at 1.5. Section 2 and question 7 say this. ENPP2's UniProt comment is as quoted (`4acad578245edd69.txt`). |
| B3, GLB1 counted as two papers | Yes | The CSV gives 16 proteins with two or more papers and 13 with one, and the 13 names match section 3, section 9 item 8 and sections 12 and 13. See minor point 5 for one count left behind. |
| B4, localisation on one source for 10 | Yes | The summary and section 5 say so. The ten saved QuickGO answers were parsed and compared with the new table of section 5: every paper count, PMID, assigning group and Reactome statement matches. The abstracts in `dac0e26d578515de.txt` (17 records) hold every quotation as given. The CSV column `localisation_second_source` agrees with the table. See minor points 2 to 4. |
| B5, DAO's curve in text | Yes | `connector_fulltext_PMC5737116.txt`: the Figure 1 legend as quoted; the Methods give the three-dissociation equation with amplitudes a, b, c and d, which are not reported. Reading (d) in section 7, question 4 option (d), section 12 and the CSV row agree. |
| M1, page read outside the reader | Yes | `shell_uniprot_help_license.sidecar.json` exists; its SHA-256 matches the saved copy. Still for the session to tell the owner. |
| M2, release headers not saved | Yes | Section 12 and question 10 say the release number rests on the pass's reading. |
| M3, GCK full text not saved | Yes | `connector_fulltext_PMC6684659.txt` with a sidecar, hash matching. The three quotations, the 100 mM and 200 mM figures, the S0.5 sentence and the absence of "Xu" in the body text are as the record says. See minor point 6. |
| M4, side annotations | Yes | Recounted from `S1_work/stage1_proteins.json`: 52 (52 proteins), 9 (8), 10 (9). |
| M5, Europe PMC answers | Yes | Section 12 now says one timeout and four HTTP 500, for two of the eight. |
| M6, bibliography drafts | Yes | 59 entries. The four new ones agree with the PubMed record (read again through the connector) and with `7523cb749998d2a5.txt`. The key is `malmstrom1982biosynthesis`; the Atkinson note states undetermined review. |
| M7, Orlacchio 2001 | Yes | Listed in section 11 with the works of undetermined review; Europe PMC's record gives publication type "Letter". Liao 1996 stands beside it. |
| M8, the 12 further widths | Yes | `S1_work/tranche1_brenda_human_rows.json`: nine non-tranche percent rows, seven used, the two named ones left out; the six BRENDA optimum rows named are in the tables under those literature ids. |
| M9, the owner's words | Yes | Row 9.135 on `origin/main`: "sourced localization is fine" is the owner's; "Human-GEM's placements of its reactions only where no source localises it" is the row's own sentence, and the record now says so. |
| M10, small wording | Yes | 31 of 35 EC numbers; 228 complete and 21 partial EC numbers (recounted); the mitochondrial and Golgi exceptions; NEU2's second literature id is Martinez-Zorzano et al. 1996 (`e4a1a8640c173c48.html`); HSD17B2's "6.5" assay row is no longer counted. |

The fixer disputed no finding, and I found none it should have disputed.

### 2. The new text, checked in full

- **Quotations.** Every quoted string in the changed passages of the record and in the changed cells of the CSV was
  searched in the saved pages by script (`S1_recheck_work/quotes.py`, `quotes_csv.py`). All source quotations are on
  their pages. The two exceptions are renderings and not quotations (minor point 2).
- **Licence.** The Gene Ontology sentence is on `af4924318ba53bda.html` as quoted. The record says it found no
  separate licence statement for the QuickGO service; that is stated and not hidden.
- **Identifiers.** The 15 DOIs of the location papers in section 13 match Europe PMC's records in
  `dac0e26d578515de.txt`. According to PubMed (connector, 8 December 2026):
  Koncitikova et al. 2019, PMID 30914451, [doi 10.1042/BSR20190558](https://doi.org/10.1042/BSR20190558);
  Korenc et al. 2015, PMID 26306868, [doi 10.1111/febs.13499](https://doi.org/10.1111/febs.13499);
  Malmstrom 1984, PMID 6706927 (PubMed holds no DOI; indexed with "Humans");
  Paciotti et al. 2017, PMID 27814608, [doi 10.2741/4478](https://doi.org/10.2741/4478);
  Hubbes et al. 1992, PMID 1497620, [doi 10.1042/bj2850827](https://doi.org/10.1042/bj2850827);
  Asp 1971, PMID 5117032, [doi 10.1042/bj1210299](https://doi.org/10.1042/bj1210299);
  Zhang et al. 1994, PMID 7998946, [doi 10.1042/bj3040281](https://doi.org/10.1042/bj3040281);
  Monti et al. 2004, PMID 14962670, [doi 10.1016/j.ygeno.2003.08.019](https://doi.org/10.1016/j.ygeno.2003.08.019).
  All are as the record and the drafts give them. The connector keeps no copy.
- **Counts.** Tranche sizes 95, 134 and 149; 43 rows, 25 columns, 29 proteins; 16 and 13; 59 bibliography entries;
  520 files in the pages folder; 17 location records and 10 GLB1 hits in the saved Europe PMC answers. All reproduce.
- **Peer review.** No preprint is cited in the new text. The new sources are journal articles; Paciotti 2017 is
  marked as a review and counts for no measurement; Reactome's statements are named as curator statements.
- **Rules nothing.** The new passages bring their choices as questions (question 4 option (d), question 6 on
  Reactome, question 7 on the two transporters). ENPP2 is named as owed and was not curated.
- **The brief's questions.** Questions 1 to 5 still cover the order and stopping point, the BRENDA archive, the
  width reading, substrate-dependent optima and the width's start and bounds.

### 3. Minor points (none blocking)

1. **PLA2G15, "so the wild type did not".** Section 7 and the CSV's `width_how_read` infer from "The D13F, D13C, and
   ToLCF variants were the only ones that retained activity above pH 6 (Fig. 3)" that the wild type retained none.
   The same cell quotes the paper saying wild-type activity is "very low at pH 7.4" on DOPC and measurable on SOPG
   and SOPA. The inference should be limited to the assay of Fig. 3. Likewise "UniProt's reading of the paper's
   Fig. 3" is the pass's inference: UniProt cites the paper, not a figure.
2. **Two renderings set in quotation marks.** "not located in the lysosome" (section 4 item 13, section 5) and the
   CSV's "NOT located_in lysosome" are the record's wording of the annotation `NOT|located_in GO:0005764` (PMID
   14962670, assigned by UniProt). The annotation is real; the words are not on the page.
3. **HYAL1's one lysosome paper is an uptake experiment in mice.** Gasingirwa et al. 2010 injected recombinant human
   enzyme into mice and followed it in liver fractions. The CSV says "recombinant human enzyme taken up by liver";
   neither it nor section 5 says the animal. The annotations also hold a cytoplasmic-vesicle location from PMID
   18390475, which the table does not mention.
4. **ACER3.** The annotations hold a further experimental "membrane" term from PMID 30575723. It names no
   compartment, so "one; single-source" stands, but the paper is not mentioned.
5. **One count left behind.** Question 1, option (c), still reads "its 12 open second sources"; it is 13 since GLB1
   moved.
6. **GCK, "the paper is not consistent with itself".** The Methods of the saved text also describe mixtures of
   "1 mL of the respective buffer" made up to a "total volume" of 2 mL, which would make a 200 mM buffer 100 mM in
   the mixture. The record should give the two figures and this possible reading, not a verdict on the paper.
7. **GLB1's candidates.** Section 13 says of the three papers that "two are *Biochemical Journal* papers held in
   PMC". All three are (Zhang et al. 1994 is PMC1137483).
8. **Bibliography drafts.** The four new entries write accented names with LaTeX escapes, the earlier 55 with the
   characters themselves. For the session when the entries are filed.
9. **Carried over, as the record says.** M1 and M2 are for the session to tell the owner. The 15 location papers
   have no bibliography draft and their fields are Europe PMC's alone. PNPLA4's and DAO's "two or more papers" rest
   on the annotations' listing, since the abstracts read report no localisation experiment; the record says this.

### 4. Rules on reading sources

No web page was fetched in this round; only saved copies were re-read, and the PubMed connector was asked for eight
records. No robots refusal or human check was met. No permission request was made or left unanswered. No text
addressed to an AI assistant was met. Nothing of the owner's went into a request.
