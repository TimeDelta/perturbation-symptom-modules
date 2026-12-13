# Progress log: mechanical check, round 2, of `item37a_same_pore_populations_2026-12-12.md` (12 December 2026)

Opus 5.5 (CLAUDE.md, "Models", item (3)). Checks only: (a) each cited work exists; (b) each quotation is word for word
in its saved source or a second rendering; (c) each line, section, page, table or file reference points where it says.
Support is not judged. Quotations are compared by script; no source text is printed to the transcript. Tools and
outputs in `.../scratchpad/fable_queue_1212/MECH2-SAMEPORE_tools/`.

## Steps

1. Started 21:27 UTC. Record as checked: 569 lines, SHA-256 `d08faa02...` (the fix pass's edit of 21:08); CSV
   `7e75a90f...`; build script `576ba0c5...`. Read round 1 (`.mech.md`, `.mech.progress.md`), the fix log
   (`.fix.progress.md`) and the recheck log (`.recheck.progress.md`, a Fable recheck running at the same time, which
   saves into `RECHECK-SAMEPORE_pages/`). Round 1's tools are in `MECH-SAMEPORE_tools/` (qcheck.py, sources.py).
   Next: read the record in full.
2. Read the record in full (569 lines). `git diff HEAD`: only the record changed since round 1 (195 insertions, 60
   deletions); the CSV and the build script equal HEAD, which is what round 1 checked. The fix pass's
   `record.before.md` equals HEAD's record. Next: (a) identifiers.
3. (a) PubMed connector `get_article_metadata`, 24 PMIDs (the 21 of the record, 15591059 and 23576756 of the CSV,
   38123150 for the Guide), 21:28 UTC; saved `MECH2-SAMEPORE_tools/pubmed_meta_1.json` (first 20; the other four read
   in a second call). Every PMID resolves to the work named, authors, journal, year, volume and pages as section 10
   gives. Cui 2001 (11136227): doi 10.1073/pnas.98.2.729, pii 011370498, PMC14656, as section 5 item 11 now says.
   Tien 2013 still carries the correction notice (PMID 27621452). The connector's result carries a notice addressed
   to its user (attribution); reported, not acted on beyond naming PubMed and the DOIs.
   FINDING: Seharaseyon 2000 (10837494): PubMed's pii is S0021-9258(19)83278-7, and the saved Europe PMC record
   (`5f25b06a...`) links `www.jbc.org/article/S0021925819832787/pdf`. Section 11 (line 538) and the pass's progress log
   (line 100) name the refused address as `www.jbc.org/article/S0021-9258(19)83275-0/fulltext`, another pii. Read
   jbc.org's robots file with experiments/read_public_page.py (21:29 UTC, saved `MECH2-SAMEPORE_pages/1efefe44...`)
   and evaluated it with the reader's own `robots_file_allows`: the paper's own address is disallowed as well, so the
   "not read" outcome holds; the address the record gives is not the paper's. Next: PMCIDs and DOIs by the converter.
4. (a) PubMed converter, 12 PMCIDs (21:30 UTC): each is the work the record names; PMC5599801 is PMID 28784597
   (another paper, as section 5 item 11 says); PMC14656's DOI by the converter is 10.1073/pnas.011370498. Every DOI
   of the record and the CSV is the DOI PubMed or the converter gives for its PMID (Kim 2005's differs in case only).
5. (b) Wrote and ran `MECH2-SAMEPORE_tools/qcheck2.py` over the record as it now stands (96 quotations; sources as in
   round 1 plus the record's `.check.md`, `.mech.md`, progress log and the Crossref page). Result in
   `qcheck2_result.json`, printed output in `qcheck2_out.txt`. One not found: line 491, proposed wording in option E
   (b), not a quotation. Every quotation the fix pass added is in the source it is attributed to: the UniProt strings
   in the entry of the gene named (KCNQ4, KCNH2, KCNK9, HCN3, CHRNA7, TRPC4, KCNV1, P2RX4, KCNQ5, SCNN1D, KCNK1,
   KCNK18, KCNJ16, GABRR1, TRPV1, KCNB1, KCNC1, KCNV2, KCNK6, KCNK7, KCNC4); "Homotetramer" in KCNA3 and KCNA10 and not
   in KCNH3/4/8 or KCNJ14; "homo- or heterotetrameric complex of pore-forming alpha subunits" in KCNH3, KCNH4, KCNH8;
   KCNJ14's subunit field empty in both copies (`fecc18d2...`, 27 Nov `0391c2e1...`); Cui in the PMC page `22781e01...`;
   Tien in the 28 Nov PMC copy `760f7037...`; 37a (v) and "2 to 4 of 47 populations" in docs/preregistration.md; the
   rulings-draft strings in section 11 (lines 339, 344-346) and section 12 (line 711). Round 1's non-blocking 5
   ("potassium transport channels", line 237) and 6 ("mural cells first", line 424) are still in the record.
6. (c) GTEx (main checkout, `b951fd32...`, 13 brain tissues) recomputed: SCN4A 0.27, SCN5A 0.80, SCN10A 0.01, SCN11A
   0.41, CACNA1S 0.50, KCNA10 0.00 and the other values of section 5 items 3, 9, 10 hold. 37a parts in
   docs/preregistration.md: (i) and (iv) quotations in the opening paragraph, (v) quotation inside part (v), which
   names alpha-7, TRPC1/4, TRPC1/5, K_ATP, ANO1/2/6 and Nax; (vii) line 2982, "2 to 4 of 47" line 2983. Rulings draft
   section 11: ruling 1 K_ATP (line 345-346), ruling 2 ANO (347), ruling 3 Nax (348). `.check.md` section 2 point 4 is
   the 92 variant ("the check's point 2.4" holds); B1 and B2 exist; `.mech.md` findings 1-4 are its blocking list.
7. (c) `MECH2-SAMEPORE_tools/counts2.py` from the CSV: 98 strict, 14 on more than one reaction (the 14 the same-pore
   rows cover); 56 at the reaction grain; the seven partnerless genes are singletons; subfamily grain 92; range
   95, 94, 91, 90, 89, 88, 87, 86, 85, then 84, 83, 82; 53; the Kv set at 89 holds 20 genes (24 once Kv3.4 and Kv4
   join, the 82 row); every gene-to-reaction cell of the crossing table matches the CSV. FINDING: the five crossing
   rows that span two reactions account for 98 to 93, not 98 to 89; 98 to 89 is all eight unruled crossing rows
   (section 4, the paragraph "The exception this makes", line 302-303).
8. (c) Crossref: requested `api.crossref.org/works/10.1073/pnas.011370498` with the reader (21:33 UTC, saved
   `MECH2-SAMEPORE_pages/08a8aaf3...`, redirect chain in its sidecar): 301 to `works/10.1073/pnas.98.2.729`, the same
   bytes as round 1's page; that record is Cui et al. (four authors, vol 98, pages 729-734). Round 1's sidecar holds
   only the final address. The PMC page `22781e01...` prints 10.1073/pnas.011370498 and not the other form. All 25
   saved pages of the pass hash to their sidecars (round 1 counted 26; the record names 25 in section 11: 8 PMC,
   3 TCDB, 8 UniProt, 5 Europe PMC records and one fullTextXML). Next: CSV quotations against their labels.
9. (b) `MECH2-SAMEPORE_tools/csvcheck2.py`: the 144 distinct (label, quotation) pairs of the CSV's evidence column
   are each found in the source the label names (101 UniProt pairs in the labelled gene's entry, accession matching;
   Guide, TCDB 1.A.17.1/1.A.46/1.A.48, the 28 Nov TCDB 2.A.53.2.6 cells, and each paper's saved copy). The 26
   distinct quotations of the other columns (`csvcheck2b.py`) are all found; the Nax one only at the typographic level
   (round 1's non-blocking 7), the GABA_A note in GABRR1's entry (round 1's non-blocking 14). Re-ran the build script
   in scratch (`MECH2-SAMEPORE_tools/rebuild/`, output paths redirected): it reproduces the CSV byte for byte. Every
   crossing of section 4 is recorded in the CSV from at least one side (partner, note or evidence cell). Next: write
   the report.
10. Wrote `item37a_same_pore_populations_2026-12-12.mech2.md`: 2 blocking (the jbc.org address of section 11 is
    another article's; "five crossing rows ... between 98 and 89" at lines 302-303), 6 non-blocking (Kv set 20 vs 24;
    "native tissue" for ruling 1's "in neurons"; the crossing search not on disk; the Crossref page path and redirect;
    round 1's ten non-blocking findings unchanged; the connector's notice). Record unchanged during the check
    (`d08faa02...` at 21:35 UTC). Check complete.
