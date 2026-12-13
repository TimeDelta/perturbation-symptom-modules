# Mechanical check, round 2: `adcy7_jiang2013_reading_2026-12-12.md` (pass N62, decision 9.97, sheet No. 62)

This round ran on Opus 5.5 (`claude-opus-5-5`) on 12 December 2026, under CLAUDE.md, "Models", item (3). Its progress
log is `adcy7_jiang2013_reading_2026-12-12.mech2.progress.md`, beside this file. It checks the record as it stands after
the fix pass (`.fix.progress.md`) and the recheck (`.recheck.md`), and it covers the whole record, not only the lines
the fix changed. It also covers the record's progress log.

It checked three things:

- (a) that each cited work exists;
- (b) that each quotation is word for word in its saved source, or in a second rendering of that source;
- (c) that each line, section, page, figure, table or file reference points where it says.

It did not judge whether a source supports what it is cited for. That is the substance check, which runs on Fable.

Quotations were compared by script, and no source text, abstract or label text was printed to the transcript. The
work folder is `scratchpad/mech2_n62/`, in the session scratchpad
(`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/`), outside git.

## Result

- **Blocking: none.** Every cited work exists. Every one of the 50 quotations was found in its saved source or in a
  second rendering. Every page, figure, line, section and file reference points where it says.
- **Non-blocking: eight notes** (section 5). Four of them are round 1's notes, which the fix pass left as they were,
  since they were not in its brief.

**What changed since round 1.** The record is not tracked in git, so the change was found by comparing round 1's
quotation list with this round's. The only change is the fix's new sentence in section 7, which adds one quotation
(Q49, line 196). Every later line has moved down by 4, so round 1's Q49 (line 207) is now Q50 (line 211). Q1 to Q48
are on the same lines, with the same wording.

## 1. Copies used

| what | where | check |
| --- | --- | --- |
| Jiang et al. 2013, supplied PDF | `scratchpad/supplied_papers_1208/pmid23229509_jiang2013.pdf` | SHA-256 `57e01b78...e7e2`, as the record gives it; 7 pages. The copies in the `fable-queue-1208` and `record-answers-1208` worktrees have the same hash, and so does the `fable-queue-1208` MANIFEST. The main checkout's `data/raw/supplied_papers/` does not exist, as the record says |
| the pass's text layers and searches | `scratchpad/fable_queue_1212/N62_pages/jiang2013_raw.txt`, `jiang2013_layout.txt`, `pubmed_searches_2026-12-12.md` | the three SHA-256 values match the record's section 8 table |
| licence note | `scratchpad/fable_queue_1212/N62_licence.md` | present. Opus 5.5, 12 December 2026, "No open licence", ASPET |
| this round's text extraction | `mech2_n62/text/p587.txt` to `p593.txt`, each in default and `-raw` mode | a fresh `pdftotext` of the supplied PDF, one file per page |
| Europe PMC answers | `mech2_n62/epmc/a/`, `b/`, `c/` | saved by `experiments/read_public_page.py` with the address, time and SHA-256. All three answered HTTP 200 (16:09:00, 16:09:28 and 16:11:03 UTC) |

## 2. (a) Each cited work exists

Two routes were used, each independent of round 1's:

- **the PubMed connector's ID converter**, for every PMID, DOI and PMCID in the record's section 8 table;
- **Europe PMC's REST search** in `lite` mode, which returns no abstracts, for the bibliographic fields.

| work (record, section 8) | PubMed converter | Europe PMC | fields |
| --- | --- | --- | --- |
| Jiang, Wang and Sternweis 2013 | PMID, DOI and PMC3583495 resolve to one another | found | authors "Jiang LI, Wang JE, Sternweis PC"; title equal to Q10; Mol Pharmacol 83(3):587-593, 2013. The PDF header gives March 2013 and the DOI |
| Jiang et al. 2008 | triple resolves | found | J Biol Chem 283:23429-23439, 2008 |
| Jiang et al. 2007 | PMID and DOI resolve; PMC2526465 also returned | found | J Biol Chem 282:10576-10584, 2007 |
| Yoshimura et al. 1996 | not in PMC (PMID only) | found | Mol Pharmacol 50:43-51, 1996; Yoshimura, Ikeda, Tabakoff |
| Asbóth et al. 2001 | not in PMC | PMID found; DOI resolves to it | Reproduction 121:217-228, 2001 |
| Fan et al. 2009 | triple resolves | found | Mol Pharmacol 76:526-533, 2009 |
| Ostrom et al. 2003 | not in PMC | PMID found; DOI resolves to it | J Biol Chem 278:24461-24468, 2003 |
| Jung et al. 2019 | triple resolves | found | J Cell Sci 132(20), 2019 |
| Yan et al. 2001 | not in PMC | PMID found; DOI resolves to it | J Biol Chem 276:8500-8506, 2001 |
| Qualls-Creekmore et al. 2017 | triple resolves | found | Biochem Biophys Rep 10:157-164, 2017 |

In every row the first author and year match the record.

**Works named without identifiers.** Each was found in Europe PMC under the PMID round 1 gave it. The 2013 paper's
reference list was then counted by script on fresh pages 592-593: it has **26 entries**, as the record says, and holds
each of the works below except Dessauer 2017:

- Sunahara and Taussig 2002 (PMID 14993377);
- Diel et al. 2006 (16275644);
- Duan et al. 2010 (20505140);
- Boran et al. 2011 (21596131);
- Chen et al. 1997 (9122261);
- Jiang et al. 2012 as the paper cites it (23178822). Its entry names Mol Immunol 54:14;
- Dessauer et al. 2017 (28255005). This one is in `docs/references.bib`, not in the 2013 reference list.

## 3. (b) Each quotation is in its source

The script is `mech2_n62/scripts/check_quotes.py`; its results are in `mech2_n62/quote_results.json`. The spans are
numbered Q1 to Q50, in the order of the record's double-quoted spans.

The comparison was made at three levels:

- **Level 0:** whitespace collapsed. A line-end hyphen was accepted either joined or kept. For the paper only, the
  record's Greek was folded to the text layer's Latin letters, as section 2 of the record says it restored them.
- **Level 1:** adds typographic folds.
- **Level 2:** also drops Markdown markup from the source.

PASS means the quotation was found at the place the record cites.

| Q | record line | source | result |
| --- | --- | --- | --- |
| Q1 | 16 | paper (no page cited) | PASS (pp. 587, 589, 591, 592) |
| Q2 | 17-18 | paper p. 589 | PASS |
| Q3 | 19 | filed answer to No. 62 | PASS (its line 672) |
| Q4, Q5 | 30-31 | row 9.97 | PASS (note 5.1) |
| Q6, Q7 | 32-33 | CLAUDE.md | PASS (lines 56 and 57) |
| Q8 | 36-37 | row 9.97 | PASS at level 2: the row's `**` markers dropped, markup only |
| Q9 | 40-42 | filed answer to No. 62 | PASS (its line 670) |
| Q10 | 46-47 | paper p. 587, title | PASS; Europe PMC's title agrees |
| Q11, Q12 | 56 | text layer | PASS (26 hits each) |
| Q13 | 59 | licence note | PASS (its lines 44 and 76). Also on PDF p. 587 once the text layer's U+00AA is read as the copyright sign |
| Q14 | 64-65 | paper p. 588 | PASS at level 1: the en dash falls at a line end, a line-break artefact |
| Q15 to Q19 | 65-72 | paper p. 588 | PASS, all five |
| Q20 to Q23 | 82-92 | paper p. 589 | PASS, all four |
| Q24 | 96 | paper p. 587, abstract | PASS; in reading order it comes before the Introduction heading |
| Q25 | 100-102 | paper p. 589 | PASS |
| Q26 | 104 | paper p. 588 | PASS (note 5.2) |
| Q27 to Q29 | 105-106 | paper p. 592 | PASS, all three |
| Q30 | 106-107 | paper p. 587, abstract | PASS; it comes before the Introduction heading |
| Q31 | 113-114 | paper p. 587, introduction | PASS |
| Q32 | 118 | cyclase record | PASS (its line 265) |
| Q33 | 121-122 | paper p. 587 | PASS |
| Q34 | 122-123 | paper p. 589 | PASS |
| Q35, Q36 | 125-126 | paper p. 587 | PASS |
| Q37 | 127 | paper p. 589 | PASS |
| Q38, Q39 | 130-132 | paper p. 591 | PASS |
| Q40 | 132-134 | paper p. 592 | PASS |
| Q41 | 139-140 | Asbóth et al. 2001, abstract | PASS in the saved search file, and in Europe PMC's abstract as served |
| Q42, Q43 | 146 | paper | PASS |
| Q44 | 148 | text layer | PASS. One hit, on p. 592 after the References heading, inside the Chen 1997 entry |
| Q45 | 155 | paper p. 589 | PASS |
| Q46 | 164 | CLAUDE.md | PASS (line 126) |
| Q47 | 171 | Jung et al. 2019, abstract | **FAIL against the saved search file; PASS on the second rendering** (note 5.3) |
| Q48 | 173-174 | Fan et al. 2009, abstract | PASS in the saved search file, and in Europe PMC's abstract as served |
| **Q49** (new) | 196 | row 9.97 | PASS. Three hits; the third is inside the No. 61 sentence naming the class, "AC4 is the one member of the class ... left with no edge" |
| Q50 | 211 | row 9.97, status cell | PASS (the row's third cell) |

The pass's own checking script, `N62_pages/check_quotes2.py`, holds 23 quotations, which agrees with its log's step 10.

The paper's quotations were matched against the supplied PDF, which is the version of record and the saved source. The
record's section 9 also lists a check against a second rendering as owed. That check is not needed for (b), and this
round did not request Europe PMC's full text for it.

## 4. (c) Each reference points where it says

**Into the paper.** Each was checked by script on this round's fresh pages.

- **Fig. 1 and Fig. 2 legends** (pp. 588 and 589) hold what section 3 gives from them: 10 nM, 50 nM, 4 nM, 120 s, ISO,
  C5a and S1P.
- **Fig. 3 legend** (p. 590) concerns chimeras. **Fig. 4 legend** (p. 591) concerns C1b and replacement mutants. The
  six-residue scan is on p. 591.
- **"20%"** is on p. 589 and on no other page.
- **Grk2 and "PH domain"** each occur once, on p. 587, after the Introduction heading.
- **Supplemental Figs. 1 to 5** are all cited in the text:

  | figure | page cited on |
  | --- | --- |
  | 1 | p. 588 |
  | 2 | pp. 589 and 591 |
  | 3 | p. 590 |
  | 4 | pp. 591-592 |
  | 5 | p. 592 |

  The words near each citation fit the record's list in question 2: Gα13 protein, expression, chimeras, mutants, C1a.
- **The citation after Q36 runs over the page break.** p. 587's sentence ends "(Diel", and p. 588's text opens "et al.,
  2006)", as section 4 says.
- **Subunits.** The text layer numbers no G beta or G gamma subunit. "beta-subunit" occurs once, in the reference list.
  Gq, Gs, Gi, G13, Gα13 and Gα12 are all present.
- **Abstract and introduction.** In reading order, Q24 and Q30 come before the Introduction heading. Q31, Q33, Q35 and
  Q36 come after it, on p. 587.

**Into the repository.**

- **Row 9.97** is line 217 of `docs/open_decisions.md` on this worktree.
  - Q4 and Q5 sit under "Ruled 7 December 2026", in the text cell.
  - Q8 sits under "Added 8 December 2026, later", which matches "as ruled on 8 December 2026".
  - The paraphrase of No. 63's ruling in section 1 matches the row.
  - The status cell holds Q50 in its "On Fable:" list. Its "From the owner:" list names Jiang et al. 2013
    (PMC3583495), as section 7 says.
- **The filed answer** (`answers_cyclase_sheet_2_58_to_65_2026-12-08.md`).
  - No. 62 runs from line 619 to line 686.
  - Its "### 4. Confidence, and what would change the answer" (lines 668-673) holds Q9 and Q3, so "its part 4" is
    right.
  - Q9 sets out three cases: a scavenger, an added subunit, and a ligand taken as a proxy. So "the third of the three
    cases" is right.
- **The cyclase record** (`cyclase_gnb5_and_ac3478_2026-12-08.md`):

  | line | holds |
  | --- | --- |
  | 264 | AC7, Jiang 2008: PH domain, transfected cells |
  | 265 | Jiang 2007, RAW 264.7 |
  | 267 | Yoshimura 1996 (PMID 8700117): HEK 293, Gβ1 and Gγ2 cotransfected. This matches section 6's last paragraph and the fix's sentence in section 7 |
  | 319-321 | the AC7 searches: PubMed, Dessauer 2017's reference list, Consensus, Jiang 2008's reference list |
  | 324 | Diel's citation traced to Yoshimura 1996 |

  The places the progress log names (lines 318-350 and 415-436) open on the AC7 bullets and the AC7 options.
- **CLAUDE.md.** The worktree's copy is identical to the main checkout's. Q6 and Q7 are at lines 56-57, which also give
  "8 December 2026" and "No. 61". Q46 is at line 126.
- **The saved search file.**
  - It has one heading, giving "about 15:31 UTC".
  - Search 1 lists 13 PMIDs (lines 5-6) and search 2 lists 4 (line 9).
  - It has eight abstract entries. None of their PMIDs is in either filed record, which fits "the eight abstracts the
    filed records did not already hold". The six works section 6 cites from it are among the eight.

**Within the record.** Each cross-reference was listed by script and points to the section that holds what it names:

- section 8 from line 5 and from line 213;
- section 6 from line 23;
- section 9 from line 194, the fix's "(by searches of titles and abstracts, section 9)", which matches section 9's
  third bullet;
- section 2 from lines 230 and 249;
- sections 3 to 5, 4, 6 and 7 from section 8's table;
- the progress log from lines 244 and 254 (steps 8, 10 and 11).

The coverage of section 8's "used for" column is taken up in note 5.4.

## 5. Non-blocking notes

1. **Q4 and Q5 are the row's wording, not the owner's** (lines 30-31; round 1's note 1, still there). In row 9.97 they
   are the session's statement of the ruling. The owner's own words, nested in the row, are "D25 only if they can be
   sourced" and "i lean toward transfected-only not counting as sourced here". The date is right, but the parenthesis
   "(the owner, 7 December 2026)" reads as if it quotes the owner.
2. **"From there on" points backwards** (line 104; round 1's note 2). It introduces Q26, which is on p. 588, before
   the p. 589 sentence it is said to follow.
3. **Q47 matches only with markup dropped, in both renderings** (line 171). The saved search file writes the subscript
   i of G alpha i as `_i_`, and Europe PMC serves it as `<sub>i</sub>`. The record's form is the plain text of both.
   The words do not differ.
4. **Section 8's "used for" column is incomplete, not wrong.**
   - Yoshimura et al. 1996 is listed for "section 6, last paragraph" only. Section 4 (line 124) and section 7 (lines
     187-188, and the fix's sentence at lines 195-196) also rest on it.
   - Jiang et al. 2008 is listed for "sections 4 and 7". It is also named in section 6 (lines 159 and 177).
5. **"One transient failure" (line 243) against two HTTP 500 answers.** The progress log records Europe PMC's
   `fullTextXML` for PMC3583495 failing at 15:32:35 and again at 15:35:45 UTC (steps 8 and 11). That is one address
   asked twice, so the count can be read either way. Neither answer could be verified here, because nothing was saved
   from them by design.
6. **The progress log, step 10, says "(Diel et al., 2006)" falls on p. 588** (round 1's note 3). Its opening "(Diel"
   is on p. 587. The record itself is right.
7. **Identifiers the table omits, for whoever builds the bib entries.**
   - Jiang et al. 2007 has PMCID PMC2526465, from both the PubMed converter and Europe PMC.
   - For Yoshimura et al. 1996, Europe PMC gives DOI 10.1016/s0026-895x(25)09152-7. The recheck found that the PubMed
     record holds none.

   Neither omission is a misstatement.
8. **Jiang et al. 2012, as the paper cites it** (inside Q15; round 1's note 4). The paper's entry is Mol Immunol
   54:14-22, which Europe PMC dates 2013 (PMID 23178822). The record quotes the paper faithfully.

Round 1's four observations for the substance check (its section 6) are untouched by the fix and stand as filed. Two
of them were seen again here, without being judged: pertussis is named on pp. 588 and 589, and "Gβγ" appears near the
citations of Supplemental Figs. 4 and 5.
