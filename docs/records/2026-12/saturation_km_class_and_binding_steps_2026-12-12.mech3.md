# Mechanical check, round 3, of `saturation_km_class_and_binding_steps_2026-12-12.md` (pass SAT-C)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)).

What was checked:

- (a) each cited work exists;
- (b) each quotation is word for word in the saved source it is cited from, or in a second rendering;
- (c) each line, section, table, page and file reference points where it says.

**Whether a source supports what it is cited for was not judged.** Only this file and its progress log
(`saturation_km_class_and_binding_steps_2026-12-12.mech3.progress.md`) were written. Nothing else was edited, and
nothing was committed. Quotations were compared by script, which prints verdicts only. One PubMed connector call
(metadata for 10 PMIDs) returned abstracts along with the fields asked for. After that, records were read from saved
Europe PMC files by script.

**The version checked.** The record has 667 lines and 73,731 bytes, sha256 f21c4c0a.... It is the same blob as in
HEAD `f586855e`.

- Its first 65,174 bytes are byte-identical to the copy the second correction took before it changed anything
  (`scratchpad/satc_record_before_fix2.md`). That copy is the version round 2 checked.
- So lines 1-570 are unchanged since round 2, and the second correction added only section 10 (lines 572-667).
- No repository file that the record cites has changed since 19:00 UTC (git log, `git diff HEAD`, file times).

So this round checks lines 1-570 again by rerunning round 2's tools, and checks section 10 in full. Its tools and
outputs are in `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/satc_mech3_tools/`:
`quotes.json` (73 fragments), `check_quotes2.py` (round 2's comparer), `check_quotes3.py` (section 10), `check_10_2.py`,
`cmp_ids.py`, `build_fix2_texts.py` and the reruns. The pages this check fetched through
`experiments/read_public_page.py` are in `satc_mech3_pages/` beside it, each with a sidecar:

| File | Address | Time (UTC) |
|---|---|---|
| `e2c6969cce995506.txt` | Europe PMC search, lite records for the record's 20 PMIDs | 20:03:43 |
| `d5927bb5845d0bff.txt` | Europe PMC search, lite records for 10 DOIs | 20:04:03 |
| `19a63a36477e224f.txt`, `e05f8f7e2a87e274.txt` | doi.org handle service, 10.11234/gi1990.17.80 and .v | 20:05:03, 20:05:05 |
| `27d58bba8bc1dcbe.txt` | doi.org registration-agency lookup, 10.11234/gi1990.17.80 | 20:05:07 |
| `43d41b529e6cd011.txt`, `d37dbef59005c4ae.txt` | Japan Link Center (JaLC) DOI records, .80 and .v | 20:05:09, 20:05:14 |

Crossref's `api.crossref.org/works/<doi>` answered 404 for both J-STAGE DOIs (20:04:52 and 20:04:55 UTC). No page was
saved for those requests.

## 1. Summary

**Round 2's blocking finding B1 is answered by section 10, and every pointer in section 10 holds.**

- The withdrawn sentence (line 534) is quoted exactly (10.1).
- Borger's abstract matches word for word in all four copies named.
- Kroll's sentence is on line 78 of the plain rendering, as 10.1 says.
- The 10.1 table's line numbers all point to lines that carry the figure.
- The J-STAGE, jsbi.org and Europe PMC pages named in 10.2 hold what 10.2 quotes from them.
- Borger's DOI resolves to Borger et al., 17(1):80-87, 2006. The Preface's DOI resolves to the Preface, p. v, by De
  Lisi, Kanehisa and Heinrich.

Whether the reading of Borger as "peer reviewed at the level of the series" is right is substance. It was not judged.

**Blocking: none.**

**Non-blocking, new in this round (6).**

- **N5. The 10.1 table's "Where" column leaves out five places that use Borger's 1.01, or the 10-fold that comes from
  it.** These are:
  - line 33 (short answer 1, "1.3 to 1.4 times tighter", where the 1.4 is 1.01 / 0.70);
  - line 37 (short answer 2, "(8 to 10-fold)");
  - line 123 (3.2, "1.3 to 1.4 times tighter");
  - line 158 (3.3 reading 3, "8 to 10-fold");
  - lines 161-162 (3.3 reading 4, "a 10-fold error a 100-fold one").

  All five lie inside the sections that 10.3 lists by name, so 10.3's instruction covers them. A reader who follows
  10.1's line numbers misses them.
- **N6. Line 664: the bibliography entry "takes its doi from J-STAGE or Crossref".** Crossref holds no record for
  either J-STAGE DOI (404 on both). doi.org names JaLC as the registration agency for 10.11234/gi1990.17.80, and
  JaLC's records give the bibliographic fields. Neither PubMed (its record for PMID 17503358 carries no DOI) nor
  Europe PMC (no DOI on its record, and neither DOI is found by search) holds the DOI. So the DOI comes from J-STAGE
  or JaLC, not from Crossref.
- **N7. Lines 623-624: Europe PMC's record "gives the publication types 'Comparative Study', 'Validation Study' and
  'Journal Article'".** The saved record `d6e8e946...txt` lists four types. The fourth is "Research Support, Non-U.S.
  Gov't". PubMed's record lists the same four.
- **N8. Lines 666-667 name `...fix2.progress.md` and `...mech2.md` as the files missing from section 9.** Three more
  files beside the record are listed nowhere in it: `...recheck.md`, `...recheck.progress.md` and
  `...mech2.progress.md`.
- **N9. Line 613: "each listed with the affiliation 'Program Committee' (`52bded21...html`, `57353d83...html`)".**
  - The contents page `52bded21` names the three authors of the Preface but holds no "Program Committee".
  - The affiliation appears only on the Preface's article page `57353d83`, three times.

  Both files are needed for the sentence as a whole, but the quotation comes from the second file only.
- **N10. The withdrawn and replaced lines carry no marker where they stand.** These are:
  - line 534, with "each claim cited to it here is also carried by Kroll et al. 2021" and "its review status was not
    checked";
  - line 102, with "review status not determined".

  Only section 10 says that they are superseded. The record chose to be append-only, and line 573 says so. A reader
  of section 3.2 or section 8 alone still meets the old wording.

**Non-blocking, carried from rounds 1 and 2 and still present.** Lines 1-570 are byte-identical, so each of these
is where round 2 found it. Each was confirmed again by grep.

- N1 (line 150): the saved `_e_error.txt` also holds sigma 1.00.
- N2 (lines 94, 117): 0.81 is given as "6.4-fold"; 10^0.81 = 6.46.
- N3 (line 451): "two addresses on github.com". One of the two was on `api.github.com`.
- N4 (line 513): "sha256 7b8ff9b6... at step 18". That hash appears nowhere in the log. The file hashes f5ecb3c7....
- C1 (line 289): the direction of `driving_force`.
- C2 (line 3): "part (c)" of 9.167.
- C3 (line 459): Lagrange is in no row.
- C4 (line 500): "near the floor" is not word for word. The settle-point record has "near their floor" (line 743).
- C5: line 14 says "is empty" where `data/processed` is absent, and line 400's path is not in this worktree. The path
  is in the main checkout.
- C6: identifiers not given, and fields marked "from memory". Section 10.4 now adds Borger's DOI.
- C7: year conventions.
- C8: typography in Q6, Q8, Q12 and Q36.
- C9: three saved files have no sidecar.

## 2. (a) Cited works

**Works.** All 27 works of section 8 exist, and so do the six cited by identifier in section 6.

**Identifiers in lines 1-570.** These are as round 2 found: 20 PMIDs, 20 PMCIDs and 26 DOIs, none added or removed.
Section 10 adds two DOIs, 10.11234/gi1990.17.80 and 10.11234/gi1990.17.v. It also repeats PMID 17503358.

- **PubMed's converter** (service clock 15:03 EST, 20:03 UTC). All 20 PMIDs and all 20 PMCIDs resolve, and PMID,
  PMCID and DOI agree with section 8. The five PMCIDs of section 6 resolve to Simpson 2007, the three Ferrell and Ha
  reviews, and Lagrange 2018. The two J-STAGE DOIs return no PMID.
- **PubMed metadata for 10 PMIDs.**
  - Titles, authors, journals, volumes and pages agree with section 8. Mortensen's year differs (C7).
  - Borger's record: Genome Inform 17(1):80-7, 2006, with no DOI.
- **Europe PMC** (`e2c6969c...`, `d5927bb5...`).
  - It returns 20 MEDLINE records for the 20 PMIDs, and records for Arriza, Verdoorn, Kapoor, Purich, Veitia, Blazey
    and Domingo found by DOI.
  - `cmp_ids.py` compared each row of section 8 and the row of 10.4 with these records. PMID, PMCID, DOI, title,
    year, volume and first page agree. The exceptions are Mortensen's year (C7) and the fields that section 8 leaves
    blank (C6).
  - The eLife DOI with ".3" is again not indexed. The base DOI is (PMID 41532405).
  - Neither J-STAGE DOI is found.
- **The two J-STAGE DOIs, by a second route.** Europe PMC and the PubMed converter do not hold them, so other routes
  were tried.
  - Crossref answered 404 for both.
  - doi.org's handle service resolves .80 to `jstage.jst.go.jp/article/gi1990/17/1/17_1_80/_article` and .v to
    `.../17_1_v/_article`. These are the two article pages the second correction saved.
  - doi.org names JaLC as the registration agency.
  - JaLC's records give:
    - .80: Borger, Liebermeister and Klipp, Genome Informatics 17(1):80-87, 2006, with the title as section 8 has it;
    - .v: "Preface", 17(1):v-v, 2006, by De Lisi, Kanehisa and Heinrich.

  Both agree with 10.2 and 10.4.

## 3. (b) Quotations

**Saved sources unchanged.**

- In `SAT-C_pages/`, the nine files with sidecars hash to the sidecar and to their names.
- The three files without sidecars hash as in rounds 1 and 2.
- In `SAT-C_fix2_pages/`, all 11 pages hash to their sidecars and their names.
- Round 1's second-rendering pages hash to their sidecars.
- Round 1's `build_texts.py` rebuilt 148 texts. All are byte-identical to round 2's.

**Lines 1-570.** `extract_quotes.py` finds 73 double-quoted fragments in the record, all closed. The first 51 are
identical to round 2's. Rerunning round 2's comparer gives round 2's results: all 46 source quotations are in their
saved source, 42 exactly and 4 after typography only (C8). Q47 is exact in row 9.167 (`docs/open_decisions.md`
line 277). Q48 is still not word for word (C4).

**Section 10 (Q52-Q73).** The comparison normalises whitespace and splits at "...".

| Q | Line | Quoted from | Saved copy compared | Result |
|---|---|---|---|---|
| 52 | 579 | the record, section 8 | line 534 | exact |
| 53 | 583-585 | Borger's abstract | excerpts file line 5; round 1's Europe PMC abstract; Europe PMC core record `d6e8e946`; J-STAGE article page `648ffaea` | exact in all four |
| 54 | 586-587 | Kroll | `SAT-C_text/65a1dbc2674b09b9.plain.txt` line 78; saved XML `65a1dbc2` | exact in both |
| 55 | 596 | the record, 3.2 row label | line 98 | exact |
| 56 | 600 | the record, 3.2 | line 102 | exact |
| 57 | 601 | the record, section 8 | line 534 | exact |
| 58 | 604 | J-STAGE page name | `9234e6df`, `74636f6d` | exact |
| 59 | 605 | J-STAGE label | `74636f6d`, `9234e6df` | exact in both; absent from Borger's page `648ffaea`, as 10.2 says |
| 60 | 608-610 | preface to volume 25 | `aad2fab1` | exact |
| 61 | 613 | J-STAGE affiliation | `57353d83` | exact (3 times); not on `52bded21` (N9) |
| 62 | 615 | jsbi.org GIW page | `fdc497b3` | exact |
| 63, 64 | 619 | J-STAGE article pages | `648ffaea`, `57353d83` | exact on both |
| 65-67 | 623-624 | Europe PMC publication types | `d6e8e946` | exact (a fourth type is not named, N7) |
| 68 | 626 | preface to volume 25 | `aad2fab1` | exact |
| 69, 70 | 632 | the record | lines 102, 534 | exact |
| 71, 72 | 643 | the record | lines 37, 103, 124, 155, 158, 197, 466, 476 | exact |
| 73 | 661 | Kroll | as Q54 | exact |

No quotation in section 10 comes through Consensus.

## 4. (c) References

**Section 10's header.**

- Finding B1 of `...mech2.md` exists.
- `...fix2.progress.md` exists.
- The 11 pages in `SAT-C_fix2_pages/` each have a sidecar with address, time and SHA-256, as line 577 says.
- "The lines above are left as they were" holds (byte comparison, as described in the opening section).

**10.1.**

- Line 534 is Borger's row in section 8.
- Each line that the table names carries the figure: 28 ("1.0 (10-fold"), 102, 103, 118, 124, 145, 155, 197, 466
  and 476.
- The 1.16 is at lines 82 and 98.
- Places that the table does not name are listed in N5.
- Arithmetic: 1.01 squared is 1.0201 ("1.02"), and sqrt(1.38) = 1.17.

**10.2, on the saved pages** (counts and booleans only).

- Print ISSN 0919-9454 and the society's name are on both the J-STAGE home and "About" pages.
- "PEER REVIEWED" appears once on each, within 100 characters of "Genome Informatics".
- The issue list page holds volume 25 and 2011, with the preface.
- The 17(1) contents page:
  - holds 24 distinct article DOIs and article paths;
  - its last item, in order of appearance, is `17_1_v`, the Preface;
  - gives Borger's article at 80-87;
  - names De Lisi, Kanehisa and Heinrich;
  - holds "IBSB2006" once.
- On the jsbi.org GIW page, "vol.17-01 / -02" follows "GIW 2006".
- Crossref's search file holds 3 rows, none of them Borger's.
- On the three jsbi.org pages, the Japanese word for peer review occurs once. The passage that holds it is identical
  on all three and starts 25 characters after "Bioinformatics Review", which is the society's other title. Nothing
  found mechanically contradicts "say nothing on the series' refereeing". Its substance is not judged.
- `https://doi.org/10.11234/gi1990.17.v` resolves (section 2).

**10.3.**

- The record's lines that hold "8 to 10-fold" or "0.89 to 1.01" (37, 103, 124, 155, 158, 197, 466 and 476) all lie
  within the sections that 10.3 names.
- No line in sections 4 or 5 uses the figure.
- Item 10 of section 6 is line 449.
- 0.89 / 0.70 = 1.27 and 1.01 / 0.70 = 1.44 ("1.3" and "1.4").
- Table 3.3 has rows at 0.89 and at 1.01 (lines 144 and 145).

**10.4.** PMID 17503358, "Genome Inform 2006;17(1):80-7" and the DOI agree with PubMed, Europe PMC and JaLC.

**Lines 1-570.** No cited repository file has changed since round 2, so round 2's checks of the code, the decision
rows, the preregistration line and the v0.4 data stand. The three scripts beside the record were rerun:

- `_e_error` is byte-identical to its saved `.txt`.
- `_derivation_checks` is byte-identical to its saved `.txt`.
- `_collectri_mutual_repression`, given the main checkout's pinned file, is byte-identical to its saved `.txt`.

## 5. Not checked

- **Support.** Whether a source bears out the sentence that cites it was not checked. This includes the reading in
  10.2 that the publisher's label and the programme committee make Borger peer reviewed, and the claim that the
  1.01 is "a proxy, not a measurement". That is the substance check, on Fable.
- **Fetch outcomes with no saved page.** Three outcomes reported by the record or its log were not checked:
  - that J-STAGE's robots file disallows the `_pdf` addresses;
  - the 404 answers from three jsbi.org addresses;
  - the single web search.
- **Licences and bibliography entries.** These are owed separately on Opus.
