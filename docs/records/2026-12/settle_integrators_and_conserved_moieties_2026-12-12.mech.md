# Mechanical check, round 1, of `settle_integrators_and_conserved_moieties_2026-12-12.md` (pass SETTLE-INTEGRATORS)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)): (a) each cited work exists; (b) each quotation is word for word in the saved source it is cited from, or in
a second rendering of it; (c) each line, section, page, table or file reference points where it says. **Whether a
source supports what it is cited for was not judged**; that is the substance check, on Fable. Nothing but this file
and its progress log (`settle_integrators_and_conserved_moieties_2026-12-12.mech.progress.md`) was written outside the
scratchpad; the record, its log and the folder beside it were not edited, and nothing was committed. Source text was
not printed to the transcript: quotations were compared by script, which printed only the record's line number, the
first characters of the record's own fragment, a match level and a file name.

Checked: the record as committed in `3139d1aa` and unchanged at `cef1675e` (712 lines, 70,941 bytes, SHA-256
`43ed218612185376...`), its progress log (steps 0 to 17), and the folder beside it
(`settle_integrators_and_conserved_moieties_2026-12-12/`: `derivation_checks.py`, `derivation_checks_output.txt`,
`moiety_presence.py`, `moiety_presence_v2.1.1_output.txt`). The pass folder the record names
(`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-INTEGRATORS_pages/`)
holds 36 Europe PMC saves, each with a sidecar whose SHA-256 matches the file (36 of 36), four connector full texts
whose `.meta.json` SHA-256 matches (4 of 4), the hand-copied `pubmed_connector_abstracts_2026-12-12.md` and the
hand-copied `pubmed_connector_fulltext_PMC8778810_extract.md`.

This check's tools and outputs are in the scratchpad, beside the pass folder, under `MECH-SETTLE-INTEGRATORS/`:
`tools/resolve_ids.py` (identifiers, metadata only), `tools/check_quotes.py` and `tools/check_quotes_v2.py` (the
quotation comparison; outputs `quote_check_output.txt` and `quote_check_v2_output.txt`), `tools/check_files.py`
(section 7's file cells and the no-abstract claims), `tools/fetch_second.py` (second renderings), and `pages/`, six
Europe PMC REST requests through `experiments/read_public_page.py` of this checkout, each with its sidecar (address,
time, SHA-256): `7a20e39945738897`, `bac1fc62eb1f489b`, `77a944fed140c572` (identifiers, 18:34-18:35 UTC),
`860a27844c5bae15` (core records of PMIDs 24139038, 25556699, 1059094, 18:37 UTC), `60b64cdf19537e26` (full text of
PMC8778810, 18:39 UTC).

## 1. Summary

**Blocking (1).**

- **B1. A quotation is in a cell whose only citation is another work (line 204, section 2.2, the raphe row, column
  "what stayed moved").** The cell opens with "a desensitization of the 5-HT1A receptor" and closes with the single
  citation "(Le Poul et al. 1995, slices)". Those words are word for word in Czachura and Rasmussen 2000's abstract
  (PMID 10997729, save `bbe969bf3369e57c.txt`) and not in Le Poul et al. 1995's (PMID 7477436, save
  `127a777ad2032940.txt`). The cell's other two quotations ("as early as after a 3-day treatment", "at no time") are in
  Le Poul's abstract. Fix: put "(Czachura and Rasmussen 2000)" after the first quotation.

**Non-blocking (9).**

- **N1. Two of the analysis's phrases are attributed to open choice O3, whose row does not hold them.** Line 379:
  "open choice O3's "unbounded or evidence-bounded transform"" is in the analysis's B3 entry
  (`settle_point_as_decided_2026-12-08.md:399-400`, "Closed by"), while O3's row (`:578`) says "unbounded; bounded by
  evidence". Line 246: "the "slopes above one" that open choice O3 asks about" is the analysis's words in B2's Hill-edge
  bullet (`:377`); O3's row and its question 20 (`:747`, "the physiological range of steady-state slopes") do not use
  them. Fix: cite B3 (`:399`) and B2 (`:377`), or drop the quotation marks.
- **N2. Three phrases in quotation marks are no one's words.** Line 49, "does the integrator need a node with no
  ceiling", rewords Q18 (analysis `:744-745`: "whether its integrator needs a node with no ceiling"). Line 381, "at or
  near one", reads as a quotation of the sources read; it is in none of them and nowhere in `docs/`. Line 144, "a loop
  gain of one on the memory loop", is in no saved source, in no row of `docs/open_decisions.md` and in neither analysis
  report. Fix: quote the actual wording (Q18) or drop the marks. (The record's other phrases in quotation marks, such
  as "integrator", "no bend inside the range", "fraction active" and "EPMC abstract", are its own terms and read as
  such.)
- **N3. "Reading (i)" names two different lists (line 283 against section 1.1).** Section 1.1 labels the three kinds
  of node in 9.167 part (2) as readings (i) to (iii); the row lists those three without numbers. Line 283's "(reading
  (i), "what a node's headroom does")" points to the session's reading (i) of part (1) (37f (3)'s headroom), which is
  the row's own numbering. Both point to real text; a reader of line 283 after section 1.1 will look in the wrong
  list. Fix: write "9.167 part (1), reading (i)".
- **N4. K2's output file does not print what line 248 says it shows.** For e = 0.9 at a 90 per cent loss the record
  says "there is **no steady state** once capacity falls to the inflow"; `derivation_checks_output.txt` (K2, first
  line) prints a pool of "x81064793292668944.00" there, a division by a floating-point residue at the exact boundary.
  Every other K1 to K4 number in the record matches the output (K1's plateau (+0.667, -0.167) and settled states
  (0, -0.500), total 0.60, and (+1.000, 0), total 1.20; K2's 1.12, 2.25, 2.00 and "no steady state" at e = 0.1, -10 per
  cent; K3's x5.00 at 0.80; K4's 0.200, 0.100, 0.020 and 0.333). Fix: test capacity against inflow with a tolerance in
  `derivation_checks.py` and rerun, or say in the record that the boundary prints as divergence.
- **N5. The recurring pairs in section 3.1's third row are not from the file that row names.** The row is headed
  "present in Human-GEM v2.1.1 by name" and the intro names `moiety_presence.py`; "2-oxoglutarate and glutamate, PAPS
  and PAP, aminoacyl-tRNA and tRNA" are not looked up there (its output holds none of them). They and their counts are
  in `mechanistic_pathway_learning/graph/cofactor_edges.py:16-31`, counted on the slice and an earlier full graph. Fix:
  cite those lines.
- **N6. Section 7's "saved as" cells omit two saves that hold quoted words.** Karin et al. 2020: "the total functional
  mass of the HPA hormone-secreting glands" (line 206) is in the Europe PMC abstract save `d2630e08e15333e1.txt`, not
  in the connector full text `pubmed_connector_fulltext_PMC7364861.json` that the row names. Ma et al. 2009's abstract
  save `dc5eeef2355a29fd.txt` is not named either (line 152's quotation is also in the full text, so nothing rests on
  it). Fix: add both files to their rows.
- **N7. Section 8 names only the scratch copies of the computations.** The record says the scratch space "a reboot can
  clear"; the four files are also, byte for byte, in `docs/records/2026-12/settle_integrators_and_conserved_moieties_2026-12-12/`
  (checked with `cmp`), which section 8 and line 26 do not mention. Fix: name that folder.
- **N8. Typographic differences only, counted as passes.** Ma et al. 2009's saturation condition (lines 129 and 177):
  the source has U+226B and U+2032 where the record writes ">>" and "'"; letters, digits and subscripts otherwise
  agree. Liu et al. 2018's "t1/2 15 min to 15 hours" (lines 307, 437): the connector's rendering flattens the subscript
  to "t12"; letters and digits agree, and a check on Europe PMC's rendering is owed (section 3). Harrison and May 2009
  (line 459): "uM" for the micro sign. Two fragments whose first letter is upper case in the source: "at no time"
  (line 204, Le Poul) and "one structure serves every perturbation" (line 206, the analysis's A11 heading).
- **N9. Smaller pointers.** Line 21: `data/processed` is absent, not empty, in this checkout and in the main checkout
  (same consequence). Lines 15-18 name `relation_timescale_ordering_2026-10-26.md` and
  `exploration_item6_design_2026-11-20.md` by bare file name, but they are in `docs/records/2026-10/` and
  `docs/records/2026-11/`, not beside the record. Section 7 lists `pubmed_connector_abstracts_2026-12-12.md` as
  "abstract, connector" without saying it is a hand copy with no SHA-256 sidecar (the progress log, step 8, says so);
  its quotations are now confirmed against Europe PMC (section 3), which the row could cite.

**Outside the remit, noted for the substance check (not judged here).** In the same cell as B1, "with agonist and
antagonist binding unchanged "at no time"" splices the fragment so that, read literally, it says the reverse of
"unchanged"; the fragment itself is word for word.

## 2. (a) Cited works

Every identifier in the record was resolved through Europe PMC's REST service (metadata only): **41 of 41 PMIDs, 18
of 18 PMCIDs and 29 of 29 DOIs resolve**, and every PMCID and DOI maps back to the PMID the record pairs it with. The
18 PMCIDs were resolved a second time through the PubMed connector's identifier converter, with the same PMIDs and
DOIs. For all 30 rows of section 7 the authors, year, journal, volume and first page agree with Europe PMC (Liu et al.
2018 pages 1067-1080.e5; Mattson et al. 1994 Epilepsia 35 Suppl 5:S29-32; Slomowitz et al. 2015 eLife 4, no page).
The works named only in the text or in "Read and not used" also resolve: Blier and de Montigny 1983 (PMID 6304261,
PMC6564602, J Neurosci 3:1270), Bradbury and Kleeman 1967 (PMID 6036340, title as quoted at line 228) and 1969
(PMID 5352043), Hansen 1985 (PMID 3880896), Fukushima and Nixon 1980 (PMID 7356152), Hyland et al. 1993 (PMID
7689195), Rice 2000 (PMID 10782126), Dringen 2000 (PMID 10880854), Go and Jones 2008 (PMID 18267127, PMC2601570),
Petroff et al. 1996 Neurology 47:1567 (PMID 8960747) and 1999 (PMID 10403220), Szabo and Blier 2001
Neuropsychopharmacology (PMID 11750178).

Statements about the saves, checked against them: the four works said to have no abstract at Europe PMC (6304261,
6036340, 3880896, 7356152) have none in their saves; Europe PMC marks Slomowitz 2015, Karin 2020, Haraldsdóttir and
Fleming 2016, Dominiak 2022 and Vitvitsky 2024 open access (`isOpenAccess` Y), as lines 223 and 692-694 say. Each
"saved as" cell of section 7 names a file that exists and holds the row's PMID (Europe PMC saves, including the
multi-record ones: `127a777ad2032940` two records, `defa3bf02710cf8f` five, `96831789c232eb68` three,
`d641858c05ebbf85` two, `bbe969bf3369e57c` two, `ff0ffeead398e81d` two) or names the row's PMCID (connector saves).

## 3. (b) Quotations

129 double-quoted fragments were extracted. **69 quote third-party works; all 69 are in the work cited**, matched per
record (by PMID) inside multi-record saves: 63 after whitespace normalisation alone, 6 only after the typographic
folds of N8. One is in the wrong work's cell (B1). Three fragments rest on hand copies and were checked against a
second rendering fetched by this check: every Hengen et al. 2013, Slomowitz et al. 2015 and Sharma, Klee and Nirenberg
1975 quotation (lines 202, 203, 205, 308) is word for word in Europe PMC's core records (`860a27844c5bae15`), and the
three Dominiak et al. 2022 quotations (line 460: "not detected", "under fully oxidizing conditions", "not describe the
actual level of mQ reduction ...") are word for word in Europe PMC's full text of PMC8778810 (`60b64cdf19537e26`).

29 quote the repository or a tool, and all are in the file named, at the place named, except as N1 and N8 say:
section 4's heading "Needs a Fable pass" (`settle_point_as_decided_2026-12-08.md:708`); Q18's "9.118's queued passes"
(`:745`); "allowed to reach one" (`:130`); B7's remedy (`:446-447`); "Whether an integrator must cross the floor at -1"
(B3, `:401`); "consumer law's inverse" (additions list, `:599`); open choices C5's "a two-pool moiety A + B = T ..."
(`settle_point_as_decided_2026-12-08_open_choices.md:342`, inside C5, 319-351); 9.167's "No saturation at integrator
nodes", "metabolite-kind nodes with an in-edge that consumes them, ..." and "what a node's headroom does"
(`docs/open_decisions.md:277`); item 40 (3)'s "transcriptional and adaptive ones" (`docs/preregistration.md:4026`); the
timescale record's `clears` row (both half-life quotations), [12 of 1.2] ("turnover spanning four orders of
magnitude"), [N22] (`changes_redox_pool` row) and the Reich and Sel'kov sentence in section 5 (lines 177-178); the
receptor-plasticity record's "more receptors that are nearly all blocked restore 9 per cent of the blockade" (section
0, item 4, line 65, as "(that record, 0.4)" says); the chronic-exposure record's "acute against adapted" and "lowered"
reading. "PMC sent no full text" (line 576) is the connector's message, not a source. The remaining 31 fragments are
the record's own terms in quotation marks; three of them read as quotations (N2).

One second rendering could not be read: Europe PMC's full text of PMC5932087 (Liu et al. 2018) answered HTTP 500 to
ten requests in two runs (last at 18:44:29 and 18:53:07 UTC). That is a transient answer, not a refusal, and the
retry is owed; it would settle only the "t1/2" rendering of N8.

## 4. (c) References

**Into the analysis and its reports** (`docs/records/2026-12/settle_point_as_decided_2026-12-08*.md`): sections 0, 1,
2, 4 and 5 exist; A1 (159), A6 (250), A9 (296), A11 (314), A12 (323), A13 (335), B3 (390), B7 (441) and C5 (503) are the
departures the record describes, and B3's worked example is S15 with the numbers the record uses (0.062 at u = 0.3 with
e = 0.9; x/u 0.160 at gain 0.81 and 0.0196 at 0.98; record lines 276 and 383); A13's remainder is +4.0 against +0.8
(`:344-345`); Q16, Q18 and Q19 are where the record says (`:740`, `:744`, `:746`); departures D5 (312), D6 (335), D26
(678); open choices C5 (319), C6 (352), C16 (673). Exceptions: N1.

**Into the decision log and the registration:** rows 9.81 (note (2)'s e = K / (K + S0)), 9.118, 9.157 (item 40 (4)),
9.167, 9.168 and 9.170 ("sourced bounds") exist and hold what the record points to; 9.167 part (2) lists the three kinds
of node of section 1.1, its typed candidates and the session's reading on flux edges and consumers' edges (lines 263-267
of the record). Amendment item 37f (`docs/preregistration.md:3130`) has the clauses (1) soft saturation, (2) floor at
-1, (3) sourced headroom and (4) learned fallback the record cites; item 40 (`:3994`) has (3) and (4). Exception: N3.

**Into the earlier records:** the timescale record (`docs/records/2026-10/relation_timescale_ordering_2026-10-26.md`)
holds [N3], [N4] (4.4 to 4.6 h; turnover time 6.4 to 6.7 h at its line 205), [N5], [N10], [N13], [N17] (MAO-B 40 d),
[N20], [N22] and [12 of 1.2] at the rows the record names, the `product_of` and `clears` rows, and section 5 (structural
lipids, lines 225-226). The receptor-plasticity record holds the D2 half-life of 5.6 to 5.9 days in section 0 (line
48), "20 to 40 per cent" in section 0 and 2.1, open question (vi) (line 87), and "restores 5 to 10 per cent of an 80 per
cent blockade" (9.4, line 962; the record gives no section for it). The chronic-exposure record's section 4.2 holds the
three plateaux x, x / (1 + kappa) and -kappa x / (1 + kappa). The item-6 design record holds 62 total-raising edges
with about 50 misfiled (lines 40 and 57), the omitted forms (THF, polyglutamates, acyl-[ACP], S-acyl-dihydrolipoamide),
the biopterin source SPR with pseudo-reaction sinks only (lines 45, 75-76), and options C0 and C3. Exploration items 6,
11, 12 and 19 exist (`docs/exploration_queue.md:379`, `:777`, `:826`, `:1167`).

**Into the code:** `scripts/fetch_raw_sources.sh:127` is `human_gem_tag="v2.0.1"`, and a held branch
`humangem-v211-ready` exists; `cofactor_edges.py:48-63` is `DEFAULT_CARRIER_METABOLITE_NAMES` with exactly the families
section 3.1 lists (five biopterins, six one-carbon folates and dihydrofolate, plain THF absent), and the "neuronal"
rule (line 66 on) holds biopterin, B6, ascorbate and the folates (and the thioredoxins); `tag_currency_metabolites.py:48-63`
is `DEFAULT_CURRENCY_METABOLITE_NAMES` with the couples listed; `redox_pools.py` defines `REDOX_GSH_<compartment>` and
`REDOX_NADPH_<compartment>`. The Human-GEM v2.1.1 scratch copy the progress log names exists. Exceptions: N5, N9.

**Inside the record:** every section the record points to (1.1 to 1.3, 2.1 to 2.7, 3.1 to 3.5, 4 to 8, "2.2, item 4",
"2.2, row D2", "2.7 A", "2.7 B", question 2) exists, and section 6's map points to sections that hold those headings.
The biopterin ratio at line 504 recomputes from the timescale record's clocks: 0.9 min / 6.7 h = 0.0022 and 5 min /
6.4 h = 0.0130, so 0.987 to 0.998. **Files:** every file section 8 names is in `SETTLE-INTEGRATORS_tools/`; the copies
beside the record are identical (N7); the outputs agree with the record except N4; `moiety_presence_v2.1.1_output.txt`
holds each family 3.1 says it found (creatine, creatine-phosphate and creatinine; L-carnitine and two acylcarnitines;
four cobalamin forms; plain folate; THF).

## 5. Word check

The word the owner asked not to be used does not occur in the record (count 0), nor in this report.
