# Mechanical check, round 2, of `settle_integrators_and_conserved_moieties_2026-12-12.md` (pass SETTLE-INTEGRATORS)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)): (a) each cited work exists; (b) each quotation is word for word in the saved source it is cited from, or in
a second rendering of it; (c) each line, section, page, table or file reference points where it says. **Whether a
source supports what it is cited for was not judged**; that is the substance check, on Fable. Nothing but this file
and its progress log (`settle_integrators_and_conserved_moieties_2026-12-12.mech2.progress.md`) was written in the
worktree; the record, its other logs and the folder beside it were not edited, and nothing was committed. Quotations
were compared by script; the transcript shows only record line numbers, the first characters of the record's own
fragments, match levels and file names, and no source text.

**What was checked.** The record as it stands after the fix pass (`.fix.progress.md`): 818 lines, 85,717 bytes,
SHA-256 `06e76d52bafb1d0b...`, uncommitted on top of `3139d1aa` (164 lines inserted, 57 deleted, 32 hunks). The hash
was the same at the start (19:17 UTC) and at the end of this check (19:25 UTC), although a Fable recheck
(`.recheck.progress.md`) was running beside it. The whole record was checked again, with the fix pass's changes read
line by line against the version committed at `3139d1aa` (SHA-256 `43ed2186...`, the version round 1 checked).

**Tools and outputs**, in the scratchpad under `fable_queue_1212/MECH2-SETTLE-INTEGRATORS/`: `tools/resolve2.py`
(identifiers; output `out/resolve2_output.txt`, `out/resolved_ids.json`), `tools/rows7.py` (section 7's metadata),
`tools/files7.py` (section 7's file cells), `tools/quotes3.py` and `tools/quotes3_nochecks.py` (quotations; outputs
`out/quotes3_output.txt`, `out/quotes3_nochecks_output.txt`), `tools/karin_probe.py` (equation labels and the stage
timing in Karin et al. 2020), `out/record_at_3139d1aa.md` and `out/fix_diff.txt`. Europe PMC requests went through
`experiments/read_public_page.py` of this worktree, one a second, saved with address, time and SHA-256 in `pages/`:
`a40f9480cbc21500` (45 PMIDs, core records), `fbc2b72d66691054` (18 PMCIDs), `a14b0fc900a31e38` (33 DOIs), 19:18 to
19:19 UTC.

## 1. Summary

**Blocking: none.** Round 1's one blocking finding (B1, a Czachura and Rasmussen 2000 quotation in a cell cited only
to Le Poul et al. 1995) is fixed: the quotation is now followed by "(Czachura and Rasmussen 2000, ...)" and is word
for word in that work's abstract (PMID 10997729) and not in Le Poul's. Every quotation the fix pass added or moved is
in the work its cell cites, and the four works it added exist as cited.

**Non-blocking, new in this round (4).**

- **N10. The header's account of the corrections is incomplete (lines 17-18).** It says the corrected places "are
  sections 0 (items 3, 4 and 6), 1.1, 2.2 to 2.7, 4, 5 and 7, and each carries the date". Mapped against
  `3139d1aa`: section 6 was also changed (line 723, "six notes" to "seven notes", which is right: section 2.2 now has
  seven notes) and is not in the list; and five changed places carry no date of their own: 2.4 line 336 ("coupling"
  to "response") and line 345 ("Receptor coupling" to "A receptor's response"), 2.5 line 369 (row label
  "autoreceptor coupling (5-HT1A)" to "autoreceptor response (5-HT1A; the site of the change is disputed, section
  2.2)") and line 380 ("the coupling and number" to "the response and number"), and section 6 line 723. Every
  section the header names does carry a "12 December 2026" somewhere. Fix: add section 6 to the list and say that
  the coupling-to-response word changes in 2.4 and 2.5 are part of the substance check's B2 correction, or date them.
- **N11. Section 4 item 9 says Castro et al. 2003 "is not in Europe PMC" (lines 648-649), while section 7 (line 783) cites
  an "EPMC abstract" save for it.** Europe PMC holds the abstract (the save `44ca50cfa6da384e.txt` holds PMID
  12559126; this round's record of it has an abstract) and holds no full text (`inEPMC` N, `inPMC` N). Fix: "its full
  text is not in Europe PMC".
- **N12. A phrase in quotation marks is no one's words (line 325).** "Applying "no ceiling and no bend on the in-flux
  edges" by type ..." is in no source, in neither analysis report, in no row of `docs/open_decisions.md` and not in
  the version at `3139d1aa`. It is close to option A1's own wording at line 424 ("takes no ceiling and no bend on its
  in-flux edges") and to the substance check's paraphrase of A1 (`.check.md` line 134-135, "no ceiling and no bend
  on the in-flux edges, by type"). Fix: point to A1 (line 424) and quote it as written, or drop the marks. (Of the
  same kind as round 1's N2.)
- **N13. Liu et al. 2018's "t1/2" still rests on one rendering.** Europe PMC's full text of PMC5932087 answered
  HTTP 500 three more times (19:22:28, 19:22:42, 19:23:09 UTC), after the ten of round 1. Transient, not a refusal;
  the retry stays owed. It bears only on the typography of lines 365 and 515 (letters and digits match the
  connector's copy).

**Non-blocking, carried from round 1 and still standing (the text they point to is unchanged).** Line numbers are
the record's as it now stands.

- **N1.** "slopes above one" (line 286) and "unbounded or evidence-bounded transform" (line 457) are attributed to open
  choice O3; they are the analysis's words in B2 (`settle_point_as_decided_2026-12-08.md:377`) and B3 (`:399`).
- **N2.** "does the integrator need a node with no ceiling" (line 58), "a loop gain of one on the memory loop" (line
  165) and "at or near one" (line 459) read as quotations and are in no source and no repository file.
- **N3.** "reading (i), "what a node's headroom does"" (line 340) is 9.167 part (1)'s reading (i), while section 1.1
  numbers part (2)'s three kinds (i) to (iii).
- **N4.** K2's output line for e = 0.9 at a 90 per cent loss prints a pool of about 8.1e16 (division by a
  rounding residue) where line 288-289 says there is no steady state; `derivation_checks.py` and its output are
  unchanged, beside the record and in `SETTLE-INTEGRATORS_tools/` (byte-identical).
- **N5.** The recurring pairs of section 3.1's third row (line 496) come from
  `mechanistic_pathway_learning/graph/cofactor_edges.py:16-31`, not from `moiety_presence.py`.
- **N6.** Section 7's Karin et al. 2020 row (line 760) names only the connector full text; "the total functional mass
  of the HPA hormone-secreting glands" (line 227) is in the Europe PMC abstract save `d2630e08e15333e1.txt`, which
  the row does not name. The Ma et al. 2009 row (line 748) does not name its abstract save `dc5eeef2355a29fd.txt`.
- **N7.** Section 8 (lines 807-814) names only the scratch copies of the four computation files; they are also,
  byte for byte and tracked, in `docs/records/2026-12/settle_integrators_and_conserved_moieties_2026-12-12/`.
- **N8.** Typographic differences only, counted as passes: Ma et al. 2009's saturation condition (lines 150, 198;
  U+226B and U+2032 in the source); Liu et al. 2018's "t1/2" (lines 365, 515; see N13); Harrison and May 2009's micro
  sign written "u" (line 537); "one structure serves every perturbation" (line 227) is capitalised in the analysis's
  A11 heading.
- **N9.** Line 30: `data/processed` is absent, not empty, in this worktree and in the main checkout. Lines 26-27 name
  `relation_timescale_ordering_2026-10-26.md` and `exploration_item6_design_2026-11-20.md` by bare file name; they
  are in `docs/records/2026-10/` and `docs/records/2026-11/`. Section 7 (lines 754-756) gives
  `pubmed_connector_abstracts_2026-12-12.md` without saying it is a hand copy with no SHA-256 sidecar; its quotations
  match Europe PMC's records (round 1, and again this round).

**Outside the remit, noted and not judged.** The record's first line says a record is "corrected by a dated
addition, not by an edit"; the fix pass corrected in place, with dates, and its log raises the point for the session
(`.fix.progress.md`, "Answered, not fixed"). **Text addressed to an AI:** the PubMed connector attached its standing
notice asking the reader to attribute PubMed and give each article's DOI as a link, as the record (section 4) already
reports; it is the tool's notice, not text on a page, and was not acted on beyond this report naming the DOIs below.

## 2. (a) Cited works

Every identifier in the record resolves through Europe PMC (core records): **45 of 45 PMIDs, 18 of 18 PMCIDs and 33
of 33 DOIs**, and every PMCID and DOI maps to the PMID the record pairs it with. (This round's DOI extraction keeps
Sheikh and Martin 1998's DOI whole, with its ';' and '<'.) Section 7's 33 rows (round 1's 29 and the fix pass's 4)
agree with Europe PMC on first author, year, volume and first page; the twelve works of "Read and not used" resolve
to the authors and years named. Second route, the PubMed connector: the 18 PMCIDs convert to the same PMIDs and DOIs,
and the metadata of the four added works agrees (authors, year, journal, volume, pages, DOI):

| work (section 7, lines 783-786) | PMID | DOI, as PubMed gives it | Europe PMC | PubMed |
| --- | --- | --- | --- | --- |
| Castro, Diaz, del Olmo, Pazos 2003, Neuropharmacology 44:93 | 12559126 | 10.1016/s0028-3908(02)00340-4 | agrees | agrees |
| Rimvall, Sheikh, Martin 1993, J Neurochem 60:714 | 8419546 | 10.1111/j.1471-4159.1993.tb03206.x | agrees | agrees |
| Rimvall, Martin 1994, J Neurochem 62:1375 | 8133268 | 10.1046/j.1471-4159.1994.62041375.x | agrees | agrees |
| Sheikh, Martin 1998, J Neurosci Res 52:736 | 9669322 | 10.1002/(SICI)1097-4547(19980615)52:6<736::AID-JNR12>3.0.CO;2-X | agrees | agrees |

(PubMed's identifier converter returns no PMID for these four DOIs because none is in PMC; the metadata tool, read by
PMID, gives each DOI above.) Statements about the records hold: Europe PMC marks Slomowitz 2015, Karin 2020,
Haraldsdóttir and Fleming 2016, Dominiak 2022 and Vitvitsky 2024 open access; it holds no abstract for PMIDs 6304261,
6036340, 3880896 and 7356152, as section 4 says; for Castro et al. 2003 see N11.

**Saved copies (section 7's "saved as" cells).** All 35 file cells of the 33 rows name a file that exists; every
sidecar SHA-256 matches its file; every Europe PMC search save holds the row's PMID, including the fix pass's two
saves in `CHECK-SETTLE-INTEGRATORS/pages/` (`44ca50cfa6da384e.txt`: 12559126; `652060b3f5ca7fab.txt`: 8419546,
8133268 and 9669322); each connector save names the row's PMCID. The three hand copies have no sidecar, as before.

## 3. (b) Quotations

157 double-quoted fragments were extracted (round 1: 129). Results with the two check reports removed from the
sources, so that a fragment is credited only to a source or to the repository text it quotes:

- **Third-party works: all in the work cited**, matched per PMID inside multi-record saves: by whitespace
  normalisation alone except the folds of N8. Each abstract quotation also matches this round's independent Europe
  PMC record of the same PMID (a second rendering), so the hand-copied connector abstracts (Hengen, Slomowitz,
  Sharma) are confirmed a second time.
- **The fix pass's added or moved quotations (20), each in the work its cell cites:** Czachura and Rasmussen 2000 (the
  moved "a desensitization of the 5-HT1A receptor", line 225); Le Poul et al. 1995 ("At no time" and "suggesting that
  neither the density nor the coupling ...", line 225); Castro et al. 2003 ("+3.7 vs. +31.2% in vehicle" and
  "fluoxetine-induced desensitization of 5-HT(1A) autoreceptors occurs at G protein level", line 225); Karin et al.
  2020, connector full text ("The mass growth causes a return to baseline ...", "The enlarged functional masses
  result in ...", and the moved "returns to baseline levels but ACTH remains blunted", line 227); Petroff et al. 1996,
  PMID 8628502 ("These observations suggest ..." and "a gradual decrease in brain GABA ...", line 230); Petroff and
  Rothman 1998 ("Increased GABA concentrations appear ...", line 230); Rimvall, Sheikh and Martin 1993 (three, line
  230); Rimvall and Martin 1994 (line 230, and line 370's "after two to four daily injections"); Leinekugel et al.
  1992 ("substrate accumulation rates", line 300). The Karin sentences rest on the connector copy alone (Europe PMC's
  abstract does not hold them).
- **Number tokens of the fix pass's paraphrases** (not quotations; checked as pointers, support not judged) are in
  the abstracts they are given to: Le Poul "approximately 40%" and "60-80%"; Rimvall 1993 "7 days", "2.3-fold",
  "30%", GAD65 unchanged; Castro density unchanged; Petroff 1996 "two patients", "6 g/d", "1 to 2 years"; Karin
  "2-6 weeks" (en dash) just before the cortisol sentence.
- **Repository quotations: all in the file named,** as in round 1 (`docs/open_decisions.md` 9.167, the analysis and
  its two reports, `docs/preregistration.md` item 40 (3), the timescale record, the two 5 December records), except
  N1.
- **The record's quotations of its own earlier wording** (lines 268, 269, 304, 323, 390, 397, 414, 423, 434, 445, 645,
  693, 694, 701) are word for word in the version committed at `3139d1aa`. Line 605's "every carrier family's total
  ..." is the record's own proposed check, present in both versions. Line 325 is N12.
- **The record's own terms in marks** ("integrator", "saturation", "no bend inside the range", "fraction active",
  "EPMC abstract" and the like) read as its own terms, except N2 and N12.

## 4. (c) References

**Into the sources.** Karin et al. 2020 (line 227, "its equations (6) to (10)"): the connector full text holds
equation labels (6), (7), (8), (9) and (10) in sequence in one passage. The row's "the second stage 2 to 6 weeks after
the over-activation has stopped": the quoted cortisol sentence follows two mentions of "over-activation stops"
(written with U+2010) within 421 characters and a "2-6 weeks" just before it. What the equations pin is not judged.

**Into the code and data.** Unchanged since round 1 and still right: `scripts/fetch_raw_sources.sh:127` is
`human_gem_tag="v2.0.1"` and the held branch `humangem-v211-ready` exists (line 33);
`mechanistic_pathway_learning/graph/cofactor_edges.py:48-63` and `tag_currency_metabolites.py:48-63` are the two
name sets (lines 494-495); `redox_pools.py` names `REDOX_GSH_<c>` and `REDOX_NADPH_<c>`; `data/processed` (N9).

**Into the checks and logs the header names.** `.mech.md` holds B1; `.check.md` holds B1 to B4 as its blocking
findings (its section 1); `.fix.progress.md` exists. See N10 for the header's list of corrected places.

**Inside the record.** Every section pointed to exists; the new pointers hold: 2.2 has seven notes (section 6's map
says so); "note 6 below" (line 227) and "2.2, note 4" (line 412) point to those notes; "section 2.3", "section 2.5"
and "2.3's three conditions" point to text that holds them; section 4 items 9, 10 and 11 exist and are what lines
649-653 say; section 7's second table (lines 782-786) and its folder `.../CHECK-SETTLE-INTEGRATORS/pages/` exist. The
biopterin ratio (line 581-582) still recomputes to 0.0022 and 0.0130.

**Files.** The four files beside the record are byte-identical to `SETTLE-INTEGRATORS_tools/` and tracked unchanged;
every file section 8 names is in that folder (with `epmc.py`, `ft.py` and the three search outputs); the outputs
agree with the record except N4.

## 5. Word check

The word the owner asked not to be used does not occur in the record, in this report or in its progress log
(count 0 in each).
