# Progress log: mechanical check, round 1, of `item37a_same_pore_populations_2026-12-12.md` (12 December 2026)

Opus 5.5 (CLAUDE.md, "Models", item (3)). Checks only: (a) each cited work exists; (b) each quotation is word for word
in its saved source or a second rendering; (c) each line, section, page, table or file reference points where it says.
Support is not judged. Quotations are compared by script; no source text is printed to the transcript.

## Steps

1. Read the record (435 lines). Next: list the CSV, the pass's progress log, the build script and the saved pages folder.
2. Listed the pass folder `.../scratchpad/fable_queue_1212/P1-SAMEPORE_pages/`: 26 saved pages, each with a `.json`
   sidecar (8 UniProt TSV batches, 8 PMC article pages, 5 Europe PMC core records, 1 Europe PMC fullTextXML, 3 TCDB
   pages, plus `work/` extractions). Read the pass's progress log, the CSV header (118 rows, 16 columns) and the build
   script (it checks CSV quotations against `work/` extractions and against the 28 Nov `values.checked.csv` cells).
   The 27 Nov pass folder `.../scratchpad/fable_passes_2026-11-27/item37a/` exists (pages/ 112 files,
   check_2026-11-28/ with values.checked.csv, work/concise_guide.txt). Next: (a) identifiers via PubMed connector.
3. (a) PubMed connector, `get_article_metadata` for the 23 PMIDs of the record and CSV, plus 38123150 and 28784597;
   `convert_article_ids` for 10 PMIDs, 12 PMCIDs and 9 DOIs (12 Dec 2026, about 20:20 UTC). Every PMID resolves to the
   work named, with the authors, journal, year, volume and pages the record gives. PMC11339754 is PMID 38123150 (Concise
   Guide 2023/24: Ion channels, doi 10.1111/bph.16178). PMC5599801 is PMID 28784597, Katsyuba and Auwerx, EMBO J 2017
   (as the record says). FINDING: for PMID 11136227 (Cui 2001) PubMed's own record gives doi 10.1073/pnas.98.2.729
   (pii 011370498); the PMC ID converter gives 10.1073/pnas.011370498. Crossref (api.crossref.org/works/..., read with
   experiments/read_public_page.py at 20:24 UTC, saved MECH-SAMEPORE_pages/08a8aaf3...): 10.1073/pnas.011370498
   answers 301 to 10.1073/pnas.98.2.729, the canonical DOI. So section 5 item 11's "by PubMed's record" is wrong and
   the 27 November DOI is not a wrong identifier. Also: Tien 2013 (PMID 23576756) carries a published correction
   (PMID 27621452) in PubMed. Next: UniProt accessions in the record and CSV against the saved UniProt copies.
4. (c) The "7 December sheet" is `.../scratchpad/questions1207/owner_question_sheet_2026-12-07.md` (not in the
   repository; `git log --all -S` finds it in no commit). Its Nos. 47-51 (lines 578-622) are as the record describes
   them, and No. 48 option (a) is there. Next: write the quotation checker (scratchpad
   `fable_queue_1212/MECH-SAMEPORE_tools/qcheck.py`) over the record, the CSV and every saved source.
5. (b) Ran `MECH-SAMEPORE_tools/qcheck.py` (sources rebuilt from the saved pages themselves: tags stripped, entities
   unescaped, whitespace collapsed; UniProt rows from the raw TSV pages; a second, typographic level unifies dashes,
   quotes and Greek letters; "..." splits a quotation into pieces that must occur in order). 224 quotations: 54 in the
   record, 170 distinct in the CSV. Result in `MECH-SAMEPORE_tools/qcheck_result.json`. Every CSV evidence quotation is
   found word for word in the source its label names (UniProt by accession and gene; carried ones both in the 28 Nov
   `values.checked.csv` cells and in a saved page of the 27/28 Nov folders). Record: 3 not found (line 162
   "potassium transport channels": Reactome's name has a capital P; line 314 "mural cells first": the record's own
   phrase in quotation marks; line 358: proposed wording, not a quotation). Record line 47 ("one node per co-assembled
   population of the TRP reaction", given as 37a's own words) is NOT in docs/preregistration.md; found only in the
   27 Nov report. Record lines 72-73: "Homotetramer" is not in the UniProt rows of KCNH3, KCNH4, KCNH8 (they read
   "homo- or heterotetrameric complex") and KCNJ14 has an empty subunit field; the CSV states these correctly.
   "PMC sent no full text" (lines 288, 408): the connector's answer was not saved; the phrase is in other records.
   Next: section, item and file references in the repository.
6. (c) Rulings draft: "Nav, Cav1, ... AMPA" is at line 713, in section 12 (as the record says); "52 populations",
   "65 pore nodes", "11 of them" are in section 11 (line 341-342); rulings 1-4 of 17 Nov are the numbered list of
   section 11 (K_ATP 1, ANO "three populations by the same rule" 2, Nax 3, GIRK 4); ruling B is section 3, D1 section 6;
   ANO6's "on the reading that it is a channel that also scrambles" is section 8 (line 236). docs/preregistration.md
   37a (line 2854 on): parts (i)-(v) in the opening paragraph, (vi) line 2979, (vii) line 2982 with "2 to 4 of 47";
   37b's any-region rule names HPA (line 2896). 37a (v) reads "the non-selective TRP reaction `RCT_3295579` is split
   into one node per co-assembled population": the record's "one node per co-assembled population of the TRP reaction"
   is a rewording inside quotation marks. Decision 9.112's moved text
   (docs/records/2026-12/decision_9_112_text_moved_2026-12-06.md) merges RCT_1296043 and MAR_HCN_CURRENT: holds. Nax
   record section 1.3 line 99 holds the Noland quotation (with the Greek beta). Commit 4fc91c9c exists (6 Dec 2026).
   The 6 Dec record (line 116-117) says the 17 Nov table is "held nowhere"; the 28 Nov check (line 298-300) says
   "nothing on this machine resolves it". data/: absent from the worktree; in the main checkout data/processed does not
   exist (the record says "empty"), data/raw/owner_supplied holds two PDFs, and the HPA and GTEx files hash to
   b24e46d4... and b951fd32... as the record says. Next: saved-page hashes, CSV counts, section 4 against the CSV.
7. (c) All 26 saved pages of the pass hash to their sidecar SHA-256 and file name; section 10's hash prefixes name the
   right pages. CSV recount: 118 rows, 56 reactions; strict 98 / 14 / 117; reaction grain 56 / 13 / 74; 197 pore genes
   (CHRNA9 included) and 63 others of the 260 in the 6 Dec catalyst table; 53 empty `brain_median_tpm_max`; 18 strict
   populations with no pore gene at 1 TPM, the same 18 as section 5 item 9. Section 4's 56 lines equal a table
   regenerated from the CSV, cell for cell. ENaC's two edges are 24.5597 mV on the 6 Dec CSV. FINDING: section 5
   item 7 says "19 G beta and gamma genes" on RCT_1013020; the CSV and the 6 Dec CSV hold 17 (GNB1-5, ten GNG, GNGT1-2).
   Derived counts 92, 53, 68 and 12 recomputed by hand from the table: hold. Next: HPA values of section 7.
8. (c) HPA single-nucleus file (main checkout, read 12 Dec 2026 ~20:35 UTC): every value of section 7 holds (KCNJ8
   pericytes 90.1 ... orexinergic 0.0; KCNJ11 top 6.4, first fifteen types neuronal, pericytes 0.3, astrocytes 0.7;
   ABCC9 468.3/187.6/103.6; ABCC8 152.7, astrocytes 50.1; 48 cluster types; 90.1/3.9 = 23.1). The build script beside
   the record is identical to the pass's work/build_table.py; run in scratch with its two output paths redirected
   (`MECH-SAMEPORE_tools/rebuild/`), its quotation gate passes and it reproduces the CSV byte for byte. TCDB: the ANO6
   quotations sit in entry 1.A.17.1.4 and the ANO2 one in 1.A.17.1.3. Saved copies exist in the 27/28 Nov folders for
   every carried work of section 10. 28 Nov check record holds the closings section 6 carries (Sancho, Hu, Jansen,
   P14867, SLC26 TCDB, Tien). UniProt coverage: 27 Nov copy 117 catalysts; 12 Dec batches 144 requested (143 + KCNJ14).
   Every UniProt accession-gene pair in the CSV and record matches the saved entry. Next: write the .mech.md report.
9. Wrote `item37a_same_pore_populations_2026-12-12.mech.md`: 4 blocking (Cui DOI "correction"; line 47 rewording
   presented as 37a's words; "Homotetramer" attributed to KCNH3/4/8 and KCNJ14; 19 vs 17 G beta/gamma genes) and 10
   non-blocking findings, plus what held. Corrected the report's CSV line numbers after checking them (Cui lines 7, 63,
   93; KCNJ14 line 70; Kv12 lines 81-83; RCT_1013020 line 61). Check complete.
