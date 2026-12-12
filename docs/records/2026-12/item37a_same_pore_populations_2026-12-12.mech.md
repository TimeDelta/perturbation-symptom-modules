# Mechanical check, round 1, of `item37a_same_pore_populations_2026-12-12.md` and its CSV (12 December 2026)

Opus 5.5, under CLAUDE.md "Models", item (3). Three checks only: (a) each cited work exists; (b) each quotation is word
for word in its saved source or a second rendering; (c) each line, section, page, table or file reference points where it
says. Whether a source supports what it is cited for was not judged. Quotations were compared by script
(`.../scratchpad/fable_queue_1212/MECH-SAMEPORE_tools/qcheck.py` with `sources.py`; full result in `qcheck_result.json`
there), which printed verdicts only. Progress log: `item37a_same_pore_populations_2026-12-12.mech.progress.md`. Nothing
else was edited. One page was read in this check: Crossref's record for the Cui 2001 DOI, through
`experiments/read_public_page.py` (saved in `.../scratchpad/fable_queue_1212/MECH-SAMEPORE_pages/08a8aaf3...`).

## Verdict

Four blocking findings, all small text fixes. No quotation of the CSV fails, the CSV is reproduced byte for byte by
the script beside it, and every count and table of the record equals a recount from the CSV, except one gene count.

## Blocking

1. **Cui et al. 2001's DOI: the "correction" in section 5 item 11 is wrong, and section 12 item 6 asks that it be
   carried into other files** (lines 266-268; also line 376 and the CSV's Cui labels, CSV lines 7, 63 and 93). The record says
   the DOI "is 10.1073/pnas.011370498 by PubMed's record, where the 27 November table has 10.1073/pnas.98.2.729", and
   heads the item "A wrong identifier". PubMed's own record for PMID 11136227 (PubMed connector, `get_article_metadata`,
   12 December 2026) gives **doi 10.1073/pnas.98.2.729**, with 011370498 as its pii. Only NCBI's PMC ID converter gives
   10.1073/pnas.011370498. Crossref answers `works/10.1073/pnas.011370498` with a 301 to `works/10.1073/pnas.98.2.729`,
   whose record is the Cui paper (title, the four authors, volume 98, pages 729-734). So both DOIs reach the paper, the
   canonical one is the 27 November value, and the 27 November DOI is not a wrong identifier. Fix: keep the PMCID half
   of item 11 (it holds: PMC5599801 is PMID 28784597, Katsyuba and Auwerx, EMBO J 2017;36:2670-2683; PMC5599800 is
   PMID 28790178); replace the DOI half with what the three renderings show; drop the DOI from section 12 item 6. The
   section 10 row and the CSV may use either DOI, but the record should say which is canonical.
2. **Line 47: a rewording presented as 37a's own words.** The record gives "one node per co-assembled population of
   the TRP reaction" among "37a's own words". `docs/preregistration.md` 37a (v) (line 2871) reads "the non-selective
   TRP reaction `RCT_3295579` is split into one node per co-assembled population". The quoted string is in no
   repository document; it occurs only in the 27 November pass report. Fix: quote 37a (v)'s words.
3. **Lines 72-73: "Homotetramer" is attributed to four entries that do not hold it.** "Where UniProt says
   "Homotetramer" and names no partner (KCNA3, KCNA10, KCNC4, KCNH3, KCNH4, KCNH8, KCNJ14)". In the saved UniProt rows,
   "Homotetramer" is in KCNA3 (P22001), KCNA10 (Q16322) and KCNC4 (Q03721) only. KCNH3 (Q9ULD8), KCNH4 (Q9UQ05) and
   KCNH8 (Q96L42) read "homo- or heterotetrameric complex", and KCNJ14 (Q9UNX9) has an empty subunit-structure field
   in both saved copies (`fecc18d2...` of 12 December and `0391c2e1...` of 27 November). The CSV states all four
   correctly (CSV lines 70 and 81-83). Fix: split the sentence the way the CSV has it.
4. **Section 5 item 7 (line 249) counts 19 G beta and gamma genes on `RCT_1013020`; the table holds 17.** Both the CSV
   (`other_catalysts_not_in_a_population`, CSV line 61) and `item37a_pore_reactions_2026-12-06.csv` list GNB1-5, ten GNG
   genes (GNG2, 3, 4, 5, 7, 8, 10, 11, 12, 13) and GNGT1-2, which makes 17. The record's own section 4 row 32 lists the
   same 17. Fix: 17.

## Non-blocking

5. Line 162 (section 4, row 37) and the CSV cell for `RCT_1296045`: "potassium transport channels" is in quotation
   marks, but the Reactome name is "Activation of Potassium transport channels", with a capital P. Only the case differs.
6. Line 314: "mural cells first" is in quotation marks but is the record's own phrase. The recorded reason it is set
   against is "mural cells, then astroglia". Line 358 is proposed wording and not a quotation; it is not counted here.
7. CSV line 99 (`second_source`, Nax): the quoted Noland wording "auxiliary beta3-subunit" spells out the β3 that the
   Nax record's section 1.3 (line 99) prints. The match holds only once the Greek letter is spelled out. The section
   reference holds.
8. Lines 288 and 408, "PMC sent no full text": the connector's reply was not saved, so this check cannot read it
   from the pass's copies. The same phrase is the connector's reply in the Nax record (line 706) and the 28 November
   check. The refusals and transient failures of section 11 and section 6 also left no trace on disk beyond the
   progress log, because the reader saves no refused page. They are recorded as the pass reported them and were not
   checked: jbc.org and cell.com robots refusals at 19:50, the PMC checks that the visitor is human at 19:49 and 19:51,
   and the Europe PMC timeout and the two 500s.
9. Line 13, "`data/processed` is empty on this machine": the directory does not exist, either in the main checkout or
   in this worktree. The conclusion, that no v5 graph exists, is unchanged.
10. Some references point outside the repository and give no path, so a reader of the committed record cannot
    follow them. They all resolve on this machine:
    - "the 7 December sheet": `.../scratchpad/questions1207/owner_question_sheet_2026-12-07.md`. No commit holds it.
      Its Nos. 47-51 (lines 578-622) are as the record describes, and No. 48 option (a) is quoted word for word.
    - "the 27 November report", "the 27 November copy" of UniProt and of the Guide, and the 28 November
      `values.checked.csv`: all under `.../scratchpad/fable_passes_2026-11-27/item37a/`.
    - `data/raw/hpa/...` and `data/raw/owner_supplied`: in the main checkout. This worktree has no `data/`.
    Line 9 already gives the pass folder's full path; the same would close these.
11. Tien et al. 2013 (PMID 23576756), cited in the CSV for ANO1 and ANO6, carries a published correction in PubMed
    (PMID 27621452; PNAS 2016;113:E5775). The record does not mention it. This is information only.
12. For section 12 item 6, a committed file that holds the wrong PMCID is
    `docs/records/2026-11/item37a_pass_check_2026-11-28.md` line 349, which lists PMC5599801 among its Europe PMC
    requests.
13. Seven works are named with no identifier: Bharill et al. 2014, Li et al. 2021, Sukalskaia et al. 2021, Suzuki et
    al. 2013, Yang et al. 2012, Adomaviciene et al. 2013 and Kane Dickson 2014. A ClC-1/ClC-2 heteromer source is
    mentioned without a name. None of these could be resolved under (a). Each is marked not read, and all but the last
    are named by TCDB.
14. CSV line 58 (GABA_A note): the quotation "Rho-1/GBRR1 subunits can also associate with alpha-1/GBRA1" is in
    GABRR1's entry (P24046, and the 28 November cells). It is not in GABRA1's or GABRA2's entry, and the row's
    evidence cites GABRA2. The note does not say which entry it quotes.

## What was checked and held

- **(a) Works.** These were resolved through the PubMed connector (`get_article_metadata`, `convert_article_ids`):
  - All 23 PMIDs of the record and the CSV, plus 38123150 and 28784597. Each resolves to the work named, with the
    authors, journal, year, volume and pages that section 10 gives.
  - All 12 PMCIDs. PMC11339754 is the Concise Guide 2023/24: Ion channels (PMID 38123150, doi 10.1111/bph.16178).
  - Every DOI, either from its PubMed record or from the converter.
  - Every UniProt accession of the record and the CSV, against the saved entries. O00180 is KCNK1, Q4KMQ2 is ANO6,
    P14867 is GABRA1, Q8TE54 is SLC26A7, and every `UniProtKB <accession> (<gene>)` label in the CSV matches.
- **(b) Quotations.** 224 were checked: 54 in the record and 170 distinct ones in the CSV.
  - **Sources.** They were rebuilt from the saved pages themselves, not from the pass's `work/` extractions: HTML and
    XML tags stripped, entities unescaped, whitespace collapsed. UniProt rows came from the raw TSV pages, with evidence
    tags removed. A second, typographic level unified dashes, quotes and Greek letters, and an ellipsis split a
    quotation into pieces that must occur in order.
  - **CSV evidence.** Every quotation was found word for word in the source its label names. The quotations carried
    from 27 and 28 November were found both in the `values.checked.csv` cells and in a saved page of those passes, a
    second rendering.
  - **Record.** Every quotation was found where it is attributed except items 2, 3, 5 and 6 above, and the matches
    below. The rulings draft quotations are at the places the record gives:
    - "Nav, Cav1, ... AMPA" at line 713, in section 12;
    - "52 populations", "65" and "11" in section 11, lines 341-342;
    - "three populations by the same rule" in section 11, ruling 2.
    The ANO6 ruling's words are in section 8 (line 236). TCDB's ANO6 quotations sit in entry 1.A.17.1.4 and the ANO2
    one in 1.A.17.1.3.
- **(c) References.**
  - **Saved pages.** All 26 saved pages of the pass hash to their sidecar SHA-256 and file name, and section 10's hash
    prefixes name the right pages.
  - **Pinned files.** The GTEx and HPA files hash to `b951fd32...` and `b24e46d4...`.
  - **Section 7.** Every HPA value equals the pinned file: 48 cluster types; KCNJ8 90.1 / 15.9 / 13.8 / 5.1 / 3.9
    ... orexinergic 0.0; KCNJ11's top fifteen types are neuronal; the ABCC9 and ABCC8 values; 90.1 / 3.9 = 23.1.
  - **The CSV against its script.** The CSV has 118 rows over 56 reactions. The script beside the record is identical
    to the pass's working copy. Run in scratch with its two output paths redirected, its quotation gate passes and it
    reproduces the CSV byte for byte.
  - **Section 4.** All 56 lines equal a table regenerated from the CSV, cell for cell and in order.
  - **Counts.** These recount from the CSV:
    - 56 / 13 / 74 at the reaction grain and 98 / 14 / 117 at the strict grain;
    - 197 pore genes and 63 others of the 260;
    - 53 empty `brain_median_tpm_max` cells;
    - the 18 populations of section 5 item 9;
    - ENaC's two edges of 24.56 mV.
    The derived 92, 53, 68 and 12 also hold. UniProt coverage is 117 from the 27 November copy plus 144 requested on
    12 December (143 and KCNJ14).
  - **Preregistration.** In `docs/preregistration.md` 37a (line 2854 on), parts (iii) to (v) are in the opening
    paragraph, (vi) is at line 2979 and (vii) at 2982 with "2 to 4 of 47". 37b's any-region rule names HPA (line 2896).
  - **Rulings draft.** Rulings 1 to 4 of 17 November are section 11's list, ruling B is section 3, and D1 is
    section 6.
  - **Other files and commits.**
    - Decision 9.112's moved text (`docs/records/2026-12/decision_9_112_text_moved_2026-12-06.md`) merges the two HCN
      reactions.
    - The Nax record's section 1.3 holds the Noland quotation.
    - Commit `4fc91c9c` exists, dated 6 December 2026.
    - The 6 December record calls the 17 November table "held nowhere".
    - The 28 November check record holds the closings that section 6 carries.
    - `data/raw/owner_supplied` holds two PDFs, both unrelated to Köhler 1993.
    - A saved copy exists in the 27 and 28 November folders for every work section 10 carries.
  - **Cross-references inside the record.** All of them point to the item they name.
