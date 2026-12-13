# Mechanical check, round 1: `adcy7_jiang2013_reading_2026-12-12.md` (pass N62, decision 9.97, sheet No. 62)

On Opus 5.5 (`claude-opus-5-5`), 12 December 2026, under CLAUDE.md, "Models", item (3). Its progress log is
`adcy7_jiang2013_reading_2026-12-12.mech.progress.md` beside this file. This round checked three things: (a) that each
cited work exists, (b) that each quotation is word for word in its saved source or a second rendering, and (c) that
each line, section, page, figure or file reference points where it says. It did not check whether a source supports
what it is cited for; that is the substance check, which runs on Fable. Quotations were compared by script, and no
source text, abstract or label text was printed to the transcript. Quotations are named here by number (Q1 to Q49,
the order of the record's double-quoted spans) and by the record's line.

## Result

- **Blocking: none.** Every cited work exists, every quotation was found, and every reference points where it says.
- **Non-blocking: six notes** (section 5), and four observations handed to the substance check (section 6).

## 1. Copies used

The record's `scratchpad/` is the session scratchpad,
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/`.

| what | where | check |
| --- | --- | --- |
| Jiang et al. 2013, supplied PDF | `scratchpad/supplied_papers_1208/pmid23229509_jiang2013.pdf` | SHA-256 `57e01b78...e7e2`, as the record says; 7 pages. The same hash is in the `fable-queue-1208` and `record-answers-1208` worktrees (`data/raw/supplied_papers/`) and in `data/raw/supplied_papers/MANIFEST.md` of `fable-queue-1208`. The main checkout's `data/raw/supplied_papers/` does not exist, as the record says |
| text layer, reading order | `scratchpad/fable_queue_1212/N62_pages/jiang2013_raw.txt` | SHA-256 matches the record's table |
| text layer, layout | `.../N62_pages/jiang2013_layout.txt` | SHA-256 matches |
| PubMed searches | `.../N62_pages/pubmed_searches_2026-12-12.md` | SHA-256 matches |
| licence note | `scratchpad/fable_queue_1212/N62_licence.md` | present; names Opus, 12 December 2026, PMID 23229509 and no open licence |
| this check's own text extraction | `scratchpad/mech_n62/text/p587.txt` to `p593.txt` (default and `-raw`) | a fresh `pdftotext` of the supplied PDF, one file per page |
| Europe PMC responses | `scratchpad/mech_n62/epmc1/` to `epmc5/` | saved by `experiments/read_public_page.py`, each with its address, time and SHA-256 |

## 2. (a) Each cited work exists

All identifiers were resolved through Europe PMC's REST service (`www.ebi.ac.uk/europepmc/webservices/rest/search`),
using the project reader at about one request a second.

| work (record, section 8) | PMID | DOI | PMCID | journal, volume, pages, year |
| --- | --- | --- | --- | --- |
| Jiang, Wang and Sternweis 2013 | 23229509 found | resolves to 23229509 | PMC3583495 resolves to 23229509 | Mol Pharmacol 83(3):587-593, 2013, month 3: all match |
| Jiang et al. 2008 | 18541530 found | resolves | PMC2516994 resolves | J Biol Chem 283:23429-23439, 2008: match |
| Jiang et al. 2007 | 17283075 found | resolves | (record gives none; Europe PMC has PMC2526465) | J Biol Chem 282:10576-10584, 2007: match |
| Yoshimura et al. 1996 | 8700117 found | (record gives none) | none | Mol Pharmacol 50:43-51, 1996: year matches |
| Asbóth et al. 2001 | 11226046 found | resolves | none | Reproduction 121:217-228, 2001: match |
| Fan et al. 2009 | 19549762 found | resolves | PMC2730385 resolves | Mol Pharmacol 76:526-533, 2009: match |
| Ostrom et al. 2003 | 12711600 found | resolves | none | J Biol Chem 278:24461-24468, 2003: match |
| Jung et al. 2019 | 31562188 found | resolves | PMC6826009 resolves | J Cell Sci 132(20), 2019: match |
| Yan et al. 2001 | 11113152 found | resolves | none | J Biol Chem 276:8500-8506, 2001: match |
| Qualls-Creekmore et al. 2017 | 28955743 found | resolves | PMC5614657 resolves | Biochem Biophys Rep 10:157-164, 2017: match |

Every first author matches too. The record also names works without identifiers. Each was found in the 2013 paper's
reference list (or in `docs/references.bib`) and then in Europe PMC:

| work named in the record | found as |
| --- | --- |
| Sunahara and Taussig 2002 (Q33, Q34) | Mol Interv 2:168-184, PMID 14993377 |
| Diel et al. 2006 (Q34, Q38, section 4) | J Biol Chem 281:288-294, PMID 16275644 |
| Duan et al. 2010 (Q23) | J Immunol 185:335-344, PMID 20505140 |
| Boran et al. 2011 (section 6) | Cell Signal 23:1489-1495, PMID 21596131 |
| Chen et al. 1997 (sections 5 and 6) | Proc Natl Acad Sci USA 94:2711-2714, PMID 9122261; its title names the G protein beta-subunit, as the record says |
| Jiang et al. 2012, as the paper cites it (Q15) | Mol Immunol 54:14-22, PMID 23178822, which Europe PMC dates 2013 (note 5.4) |
| Dessauer et al. 2017 (section 6) | `docs/references.bib`, PMID 28255005; found in Europe PMC, Pharmacol Rev 69:93-139 |

## 3. (b) Each quotation is in its source

The paper's quotations were checked against this round's own per-page `pdftotext` of the supplied PDF, which is the
saved source. The script folds the record's Greek letters to the text layer's Latin ones (β to b, γ to g, α to a), as
the record says it restored them; it collapses whitespace and tries each line-end hyphen both joined and kept. "Page"
means the page the record cites; PASS means the quotation was found on that page.

| Q | record line | source | result |
| --- | --- | --- | --- |
| Q1 | 16 | paper (no page cited) | PASS (pp. 587, 589, 591, 592) |
| Q2 | 17-18 | paper p. 589 | PASS |
| Q3 | 19 | filed answer to No. 62, line 672 | PASS |
| Q4 | 30 | row 9.97 | PASS (note 5.1) |
| Q5 | 30-31 | row 9.97 | PASS (note 5.1) |
| Q6 | 32 | CLAUDE.md line 56 | PASS |
| Q7 | 33 | CLAUDE.md line 57 | PASS |
| Q8 | 36-37 | row 9.97 | PASS once the row's `**` emphasis markers are dropped (markup only) |
| Q9 | 40-42 | filed answer to No. 62, line 670 | PASS |
| Q10 | 46-47 | paper p. 587 (title) | PASS; Europe PMC's title agrees |
| Q11, Q12 | 56 | text-layer strings | PASS (each occurs 26 times in the text layer) |
| Q13 | 59 | licence note, lines 44 and 76 | PASS. Also found on PDF p. 587, where the text layer renders © as "ª" (U+00AA) |
| Q14 | 64-65 | paper p. 588 | PASS. The en dash in the quotation falls at a line end in the text layer; with it joined, the quotation is found. A line-break artefact, no difference in wording |
| Q15 to Q19 | 65-72 | paper p. 588 | PASS, all five |
| Q20 to Q23 | 82-92 | paper p. 589 | PASS, all four |
| Q24 | 96 | paper p. 587, abstract | PASS; it precedes the Introduction heading in reading order |
| Q25 | 100-102 | paper p. 589 | PASS |
| Q26 | 104 | paper p. 588 | PASS (note 5.2) |
| Q27, Q28, Q29 | 105-106 | paper p. 592 | PASS, all three |
| Q30 | 106-107 | paper p. 587, abstract | PASS; it precedes the Introduction heading |
| Q31 | 113-114 | paper p. 587, introduction | PASS; it follows the Introduction heading |
| Q32 | 118 | cyclase record line 265 (Jiang et al. 2007, RAW 264.7) | PASS |
| Q33 | 121-122 | paper p. 587 | PASS |
| Q34 | 122-123 | paper p. 589 | PASS |
| Q35, Q36 | 125-126 | paper p. 587 | PASS |
| Q37 | 127 | paper p. 589 | PASS |
| Q38, Q39 | 130-132 | paper p. 591 | PASS |
| Q40 | 132-134 | paper p. 592 | PASS |
| Q41 | 139-140 | Asbóth et al. 2001, abstract | PASS in the saved search file and in Europe PMC's abstract (second rendering) |
| Q42, Q43 | 146 | paper | PASS |
| Q44 | 148 | text layer, reference list | PASS; the only hit, in Chen et al. 1997's entry |
| Q45 | 155 | paper p. 589 | PASS |
| Q46 | 164 | CLAUDE.md line 126 | PASS |
| Q47 | 171 | Jung et al. 2019, abstract | PASS against Europe PMC's abstract once its `<sub>` tags are dropped. The saved search file writes the subscript as `_i_`; the record's form is the plain text of both |
| Q48 | 173-174 | Fan et al. 2009, abstract | PASS in the saved search file and in Europe PMC's abstract |
| Q49 | 207 | row 9.97, status cell | PASS (the row's third cell) |

All 49 pass. Two had to be checked against a second rendering besides the saved source: Q41 and Q48, against
Europe PMC's abstracts. Section 9 of the record says the second-rendering check of the paper's quotations "was not
possible today"; it is still not done. Europe PMC's full text of PMC3583495 was not requested in this round. The
supplied PDF is the version of record, and the PDF itself is the saved source the paper's quotations were matched
against.

## 4. (c) Each reference points where it says

**Into the paper.**

- Fig. 1's legend (p. 588) and Fig. 2's (p. 589) hold the doses and the time the record gives in section 3.
- Fig. 3's legend (p. 590) concerns chimeras. Fig. 4's (p. 591) concerns C1b, and the six-residue scan is described
  on p. 591.
- "About 20%" is on p. 589 and on no other page.
- Supplemental Figs. 1 to 5 are all cited in the text.
- The reference list has 26 entries, and Diel 2006, Boran 2011, Chen 1997, Sunahara and Taussig 2002 and Duan 2010
  are all in it.
- The Grk2 PH domain appears once, on p. 587, in the introduction.
- No G beta or G gamma subunit is numbered anywhere in the text layer. Gα12 and Gq are present.
- No figure legend names pertussis toxin.
- The citation after Q36 runs over the page break, as the record says: "(Diel" ends p. 587 and "et al., 2006)" opens
  p. 588.
- The record's description of the copy is right: the abstract on p. 587, the reference list on pp. 592-593, seven
  pages, Mol Pharmacol 83, March 2013, and the DOI printed on the PDF.

**Into the repository.**

- Row 9.97: Q4 and Q5 sit under "Ruled 7 December 2026", which matches the record's date. No. 62's ruling sits under
  "Added 8 December 2026, later", matching "as ruled on 8 December 2026". The status cell holds Q49 as owed on Fable,
  and its "From the owner:" list names Jiang et al. 2013 (PMC3583495), as section 7 says.
- The filed answer (`answers_cyclase_sheet_2_58_to_65_2026-12-08.md`): Q3 and Q9 are in No. 62's section "4.
  Confidence, and what would change the answer" (lines 668-673), so "its part 4" is right. No. 62 spans lines 619 to
  686, as the record's progress log says.
- The cyclase record (`cyclase_gnb5_and_ac3478_2026-12-08.md`) holds each item at the place the record's log names:
  - the 2008 Grk2/PH-domain result, with transfected cells, at line 264;
  - the 2007 RAW 264.7 result at line 265;
  - Yoshimura 1996 (PMID 8700117), with HEK 293 and Gβ1, at line 267;
  - Diel traced to Yoshimura at line 324;
  - the AC7 searches (PubMed, Dessauer 2017's reference list, Consensus, Jiang 2008's reference list) at lines
    319-321.

  With the filed answer's "searched PubMed again" (line 643), these make the record's "PubMed twice". The log's table
  rows near line 264, bullets at 318-350 and options at 415-436 all fall on AC7 lines.
- CLAUDE.md: Q6, Q7 and Q46 are at lines 56, 57 and 126.

**Within the record.** Each cross-reference points to the section that holds what is named: sections 2, 6 and 8 from
the opening and the summary; sections 3 to 5, 4 and 7, 4 and 6 (last paragraph) from the table in section 8. In the
saved search file, search 1 lists 13 PMIDs (lines 5-6), search 2 lists 4 (line 9), there are eight abstract entries
(lines 13-27), and the heading gives the time as 15:31.

## 5. Non-blocking notes

1. **Q4 and Q5 are the row's wording, not the owner's own words** (record lines 30-31). The record follows them with
   "(the owner, 7 December 2026)". In row 9.97 these phrases are the session's statement of the ruling. The owner's
   own words are nested in the row: "D25 only if they can be sourced" and "i lean toward transfected-only not counting
   as sourced here". The date is right. As written, the parenthesis can be read as quoting the owner.
2. **"From there on" points backwards** (record line 104). It introduces Q26, which is on p. 588, before the p. 589
   sentence it follows from. The quotation and page are right; only the ordering word is off.
3. **The pass's progress log (step 10) is loose about the page break.** It says the citation "(Diel et al., 2006)"
   falls on p. 588, but its opening "(Diel" is on p. 587. The record itself ("cited for it over the page break") is
   right.
4. **Jiang et al. 2012, as the paper cites it** (in Q15), is the paper's own citation. Europe PMC dates it 2013 (Mol
   Immunol 54:14-22, PMID 23178822). The record quotes the paper faithfully; this is for whoever builds a bib entry.
5. **Missing identifiers in the record's section 8 table.**
   - Jiang et al. 2007 has PMCID PMC2526465, which the table omits.
   - Yoshimura et al. 1996 is given by PMID only (Mol Pharmacol 50:43-51, 1996, in Europe PMC).

   Neither is wrong; both are for the bib entries the record says the session will build.
6. **A transient failure in this round, not a refusal.** Europe PMC's answer to the DOI query at 15:46:18 UTC came
   back unread with no status. The same address answered HTTP 200 at 15:48:31 UTC. Not verifiable here: the two HTTP
   500 answers in the pass's log (steps 8 and 11), since by design nothing was saved from them.

## 6. Observations handed to the substance check (not judged here)

1. Pertussis toxin is named on two pages, pp. 588 and 589, and in no figure legend. Whether the p. 588 mention
   describes an experiment bears on the record's "stated, not shown here" (section 4). That is for Fable.
2. In the text, Supplemental Figs. 4 and 5 are cited within about 250 characters of "Gβγ". The record's question 2
   expects no Gβγ experiment in the supplement.
3. Diel et al. 2006's title names adenylyl cyclase type III as well as type II. The record describes it as "(both
   AC2)" together with Boran et al. 2011 (section 6) and says it "tested AC2" (section 4).
4. A Yoshimura entry in the 2013 reference list is a different work (2006, volume 30:1824-1832), cited four times in
   the body. Its title names neither Gβγ nor AC7, which fits the record's list of the paper's Gβγ references.
