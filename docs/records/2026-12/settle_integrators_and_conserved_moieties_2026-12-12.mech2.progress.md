# Mechanical check round 2: progress log

Record: `docs/records/2026-12/settle_integrators_and_conserved_moieties_2026-12-12.md` (85,717 bytes at start, 19:14).
Check run on Opus 5.5 (CLAUDE.md, "Models", item (3)), 12 December 2026. Scope: (a) cited works exist, (b) quotations
word for word in saved source, (c) line/section/page/table/file references point where they say. Support not judged.
Report: `settle_integrators_and_conserved_moieties_2026-12-12.mech2.md`.

## Log

- Step 0: started; listed companion files (`.progress.md`, `.mech.md` round 1, `.check.md`, `.fix.progress.md`,
  `.recheck.progress.md`) and the saved-source directory `settle_integrators_and_conserved_moieties_2026-12-12/`.
  Next: read the record and the round-1 mechanical report.
- Step 1: read the record in full (818 lines, 85,717 bytes, SHA-256 `06e76d52bafb1d0b...` at 19:17 UTC; uncommitted
  changes on top of `3139d1aa`, 164 insertions and 57 deletions in 32 hunks, made by the fix pass), round 1's report
  (`.mech.md`, B1 and N1 to N9) and the fix pass's log (`.fix.progress.md`). A recheck on Fable
  (`.recheck.progress.md`) was running in parallel at 19:16; the record's hash is to be compared again at the end.
  Scratch folder for this check: `.../scratchpad/fable_queue_1212/MECH2-SETTLE-INTEGRATORS/`.
  Next: (a) resolve every identifier (Europe PMC, PubMed connector), with the four works the fix pass added.
- Step 2 (a): resolved every identifier through Europe PMC's REST service via `experiments/read_public_page.py`
  (three saves in `MECH2-SETTLE-INTEGRATORS/pages/`: `a40f9480cbc21500` PMIDs, `fbc2b72d66691054` PMCIDs,
  `a14b0fc900a31e38` DOIs, 19:18-19:19 UTC; tool `tools/resolve2.py`, output `out/resolve2_output.txt`). 45 of 45
  PMIDs, 18 of 18 PMCIDs, 33 of 33 DOIs resolve (the DOI extraction now keeps Sheikh and Martin 1998's DOI whole,
  with its ';' and '<'); every PMCID and DOI maps to the PMID the record pairs it with. Section 7's 33 rows
  (29 + the fix pass's 4) agree on first author, year, volume and first page (`tools/rows7.py`); the "Read and not
  used" list (12 works) resolves to the authors and years named. Second route, PubMed connector: metadata of the four
  added works (PMIDs 12559126, 8419546, 8133268, 9669322) agrees (authors, year, journal, volume, pages, DOI); the
  18 PMCIDs convert to the same PMIDs and DOIs. Europe PMC flags for Castro et al. 2003: inEPMC N, inPMC N, abstract
  present (bears on section 4 item 9's "not in Europe PMC"). Next: (b) quotations.
- Step 3 (b): quotation comparison by script (`tools/quotes3.py`, output `out/quotes3_output.txt`; and
  `tools/quotes3_nochecks.py`, the same with the two check reports removed from the sources, output
  `out/quotes3_nochecks_output.txt`). Sources: pass folder, the substance check's pages (the fix pass's four added
  works), round 1's second renderings, this round's Europe PMC core records (a second rendering of every PMID's
  abstract), connector full texts and hand copies, and the repository files quoted. 157 double-quoted fragments.
  Third-party quotations: every one is word for word (whitespace only) in the work cited, matched per PMID inside
  multi-record saves, except typographic folds already known (Ma 2009's condition, L3; Liu 2018's "t1/2", L3 on the
  connector copy; Harrison and May's micro sign, L2). All 20 quotations the fix pass added or moved are in the work
  their cell cites: Czachura 10997729, Le Poul 7477436 ("At no time", "suggesting that neither ..."), Castro 12559126
  (2), Karin full text (2 new, and the moved "returns to baseline ..."), Petroff 1996 8628502 (2), Petroff and
  Rothman 1998 9554704, Rimvall 1993 8419546 (3), Rimvall and Martin 1994 8133268 (2, lines 230 and 370),
  Leinekugel 1348043 ("substrate accumulation rates"). Each also matches this round's independent Europe PMC record
  (second rendering) except the Karin full-text sentences (connector copy only). The record's quotations of its own
  earlier wording (lines 268, 269, 304, 323, 390, 397, 414, 423, 445, 605, 645, 693, 694, 701) are word for word in
  the version committed at `3139d1aa` (SHA-256 `43ed2186...`, as round 1 read it); line 325's "no ceiling and no bend
  on the in-flux edges" is in neither that version nor any source (it is the substance check's paraphrase of option
  A1, line 424 "no ceiling and no bend on its in-flux edges"). Karin pointers: equations labelled (6), (7), (8), (9),
  (10) occur in sequence in the full text; the cortisol sentence follows two mentions of "over-activation stops"
  (U+2010 hyphen) and a "2-6 weeks" (en dash). Next: section 7 file cells, Liu second rendering retry, code and
  record pointers.
- Step 4: Europe PMC full text of PMC5932087 (Liu 2018) answered HTTP 500 three more times (19:22:28, 19:22:42,
  19:23:09 UTC); transient, not a refusal; the retry stays owed (it bears only on the "t1/2" rendering).
  Section 7's "saved as" cells (`tools/files7.py`): all 35 file cells of the 33 rows exist; every sidecar SHA-256
  matches; every search save holds the row's PMID (the fix pass's `44ca50cfa6da384e` holds 12559126 and
  `652060b3f5ca7fab` holds 8419546, 8133268 and 9669322); the connector saves name the row's PMCID; three hand copies
  have no sidecar, as before. Number tokens of the fix pass's paraphrases are in the abstracts they are given to (Le
  Poul "approximately 40%", "60-80%"; Rimvall 1993 "7 days", "2.3-fold", "30%", GAD65 unchanged; Castro density
  unchanged; Petroff 1996 "two patients", "6 g/d", "1 to 2 years").
- Step 5 (c): code pointers unchanged and still right (`scripts/fetch_raw_sources.sh:127` v2.0.1; `cofactor_edges.py`
  and `tag_currency_metabolites.py` 48-63 are the two frozensets; `redox_pools.py` names both pool nodes; held
  branch `humangem-v211-ready` exists; `data/processed` absent in this worktree and the main checkout). Files beside
  the record are byte-identical to `SETTLE-INTEGRATORS_tools/` and tracked unchanged; K2's boundary line unchanged.
  Header's pointers: `.mech.md` B1 and `.check.md` B1 to B4 exist; `.fix.progress.md` exists. Changed lines
  against `3139d1aa` mapped to sections: every section the header lists carries a "12 December 2026" date, but five
  changed places carry none of their own (2.4 lines 336 and 345, 2.5 lines 369 and 380, the coupling-to-response
  word changes; section 6 line 723, "six notes" to "seven notes"), and section 6 is not in the header's list. Inside
  the record: 2.2 now has seven notes (section 6 says so); "note 6 below", "2.2, note 4", "section 2.3", "section
  2.5", "2.3's three conditions" all point to text that exists. Round 1's N1 to N9 re-tested: all still stand
  (unchanged text); round 1's B1 is fixed. Section 4 item 9 says Castro et al. "is not in Europe PMC", while section 7
  cites an "EPMC abstract" save for it (Europe PMC flags: abstract present, inEPMC N). Record hash re-read at the end
  of this step: unchanged. Next: write the report.
- Step 6: report written, `settle_integrators_and_conserved_moieties_2026-12-12.mech2.md`. Blocking: none (round 1's
  B1 fixed). Non-blocking new: N10 (header's list of corrected places omits section 6; five changed places undated:
  lines 336, 345, 369, 380, 723), N11 (section 4 item 9 "not in Europe PMC" against section 7's EPMC abstract for
  Castro 2003), N12 (line 325's quoted phrase is no one's words; near A1 at line 424), N13 (Liu 2018 second rendering
  still owed after three more HTTP 500s). Carried from round 1 and still standing: N1 to N9. Cited line numbers
  re-read against the record. Word check: count 0 in the record, the report and this log. Record hash at the end:
  `06e76d52bafb1d0b...`, unchanged. Finished, 12 December 2026.
