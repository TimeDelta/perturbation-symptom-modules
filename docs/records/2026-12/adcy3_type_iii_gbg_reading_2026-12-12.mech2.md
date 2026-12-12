# Mechanical check, round 2: `adcy3_type_iii_gbg_reading_2026-12-12.md` (pass N59, sheet No. 59, row 9.97)

Opus 5.5 (claude-opus-5-5), 12 December 2026, about 16:17 to 16:45 UTC. CLAUDE.md, "Models", item (3): this checks
(a) that each cited work exists, (b) that each quotation is word for word in the saved source it is cited from or in a
second rendering of that source, and (c) that each line, section, page, table or file reference points where it says.
It does not judge whether a source supports what it is cited for; that is the substance check, on Fable.

The record checked is the one corrected after the substance check (B1 and B2; fix log
`adcy3_type_iii_gbg_reading_2026-12-12.fix.progress.md`): 410 lines, 45,390 bytes, SHA-256 `526d2e07...a0ef52fa`,
unchanged from the start of this check to its end, as was its progress log (last written 15:39). Every line number
below is a line of that version. Round 1 (`adcy3_type_iii_gbg_reading_2026-12-12.mech.md`) checked the 307-line
version; every quotation is checked again here, old and new. Progress log:
`adcy3_type_iii_gbg_reading_2026-12-12.mech2.progress.md` beside this file. Working files are in the session
scratchpad, `n59mech2/` (not in git): the checker `tools/check2.py`, the quotation list `tools/quotes2.py`, results
`round2_results.tsv` and `ids_results.txt`, and the pages this check fetched under `pages/`.

## Result

**Blocking: one.** Line 135 quotes the pass's second Consensus query as "βγ had no effect on type III (Tang and
Gilman 1991)"; the saved search holds the query "βγ subunits had no effect on type III adenylyl cyclase (Tang and
Gilman 1991)". Two omissions, no ellipsis. It is the pass's own query, not a cited work's sentence, and one edit fixes
it; it is listed as blocking because it is a quotation that is not in its saved source as quoted (section 4, B1).

**Non-blocking: fifteen** (section 4): six new to this round, and round 1's nine, all of which still stand.

Every cited work exists. Every new quotation from Taussig et al. 1994 and Taussig and Gilman 1995 is in the saved
Consensus rendering word for word, apart from the Greek letters, subscripts and roman numerals the record says it
restored from the OCR's marks. The reference numbers (9, 19, 21), (19,21,23) and (31) of Taussig et al. 1994, which
rested on the fix's typed excerpt, are now confirmed by two further renderings of the reference list.

## 1. (a) Cited works: all exist

Resolved through Europe PMC's REST search (documented API, read with `experiments/read_public_page.py`, paced over one
second; one 503 retried after 15 s), saved as `n59mech2/pages/e48911c906c10ce9.txt` (PMIDs) and `a6f259b7ff9cfa87.txt`
(PMCIDs). The PubMed connector's ID converter was asked first for the eight older PMIDs and gave no DOI or PMCID for
any (works older than PubMed Central), so Europe PMC is the route.

| What the record cites | Checked | Result |
|---|---|---|
| 18 PMIDs of the record and log, as in round 1, plus 8119955, 7814360, 8416978, 1429682, 1525824, 8330684, 1633161, 8900209 (26 in all) | each resolves; first author, year, journal, volume and pages as the record gives them | pass |
| 17 PMCIDs (round 1's list) | each resolves to the first author and year the record names | pass |
| 13 DOIs: round 1's eight, and 10.1016/s0021-9258(17)37574-9, 10.1074/jbc.270.1.1, 10.1016/s0021-9258(18)54106-5, 10.1016/s0021-9258(18)50106-x, 10.1016/0092-8674(92)90236-6 | each is the DOI Europe PMC holds on the PMID record the record pairs it with (the DOI-only search answered 502 and was not repeated) | pass |
| Taussig, Tang, Hepler and Gilman 1994, J Biol Chem 269:6093-6100 (lines 177, 334) | Europe PMC: authors "Taussig R, Tang WJ, Hepler JR, Gilman AG", 269(8):6093-6100 | pass |
| Taussig and Gilman 1995, J Biol Chem 270:1-4 (lines 182, 335) | 270(1):1-4; Europe PMC licence "cc by" | pass |
| Taussig, Quarmby and Gilman 1993, J Biol Chem 268:9-12; Iñiguez-Lluhi et al. 1992, J Biol Chem 267:23409-17 (lines 192-194, 403) | 268(1):9-12, authors "Taussig R, Quarmby LM, Gilman AG"; 267(32):23409-23417, "Iñiguez-Lluhi JA, Simon MI, Robishaw JD, Gilman AG" | pass |
| Tang and Gilman 1992, Cell 70:869-72; Iyengar 1993, FASEB J 7:768-775 (lines 152-154) | 70(6):869-872; 7(9):768-775 | pass |
| Author lists named in full (round 1's ten, and "Taussig, Tang, Hepler and Gilman", "Taussig, Quarmby and Gilman") | Europe PMC author strings | pass |
| Sternweis and Robishaw (line 180, as reference 31 of Taussig et al. 1994) | Europe PMC's reference list of 8119955, position 31: Sternweis and Robishaw 1984, J Biol Chem 259:13806-13813 | pass |
| Bibliography keys (lines 338-339) | `sunahara1996complexity` 6443, `taussig1994bidirectional` 6528, `sadana2009physiological` 16984, `tang1991type` 20888, `iniguezlluhi1992g` 25382, `taussig1993regulation` 25463; no entry holds 7814360 or 10.1074/jbc.270.1.1 ("Taussig and Gilman 1995 has no entry") | pass |

## 2. (b) Quotations

Method: `n59mech2/tools/check2.py` normalises Unicode (NFKC), dashes, quote marks, soft hyphens, the OCR's "›"
line-break mark and whitespace, then reports EXACT; or MARKS, where every word is literal and only the Greek-letter,
subscript and roman-numeral tokens are let match at most five characters, which are printed (OCR marks only); or
LOOSE (punctuation and case dropped) or FUZZY (not found). Each of the 140 entries was first found in the record's own
text. No source text was printed by the checker. Sunahara et al. 1996 is a scan: every Sunahara quotation in this
version is identical to, or a substring of, one that round 1 confirmed on the page images, the images still match
`sunahara_png_sha256.txt`, and p. 468 was viewed again for the cells newly quoted in Finding 1.

| Record line | Quotation (by place) | Saved source compared | Result |
|---|---|---|---|
| 17 | No. 59 option (b) wording of row 9.97 | `docs/open_decisions.md` line 217 (byte-identical to round 1's copy) | pass |
| 22 | CLAUDE.md rule name | `CLAUDE.md` | pass |
| 41-51 | Table 2 title and the cells of seven rows | Sunahara p. 468, image (round 1; unchanged) | pass |
| 53, 56-58 | "All"; "ACI", "ACII, IV", "not ACV, VI"; "not ACII", "not ACII, V, VI", "not ACV, VI" | p. 468, image (viewed again in this round) | pass |
| 62, 237, 269, 304 | Gao and Gilman 1991, "unaffected (type III)" / "unaffected" | cyclase record 2.1; `fix_round2_excerpts_2026-12-08.md`; No. 59 answer | pass |
| 65-74 | heading, types I and II/IV sentences, reference 53, "(31, 51–54)", type V/VI sentence, "type I (and perhaps VIII)" sentence | pp. 469, 471, 475, 478, images (round 1) | pass |
| 82, 84, 87, 90 | reconstitution sentence; β and γ combinations sentence; type III Ca2+-CaM sentence; "ACIII requires Gsα or forskolin" | pp. 468, 470, 471, images | pass |
| 95-98 | Figure 3 panel label and "αi/o"; legend; three-category sentence; "type I (and perhaps VIII)" | pp. 474, 473, 475, images (round 1) | pass |
| 103, 104, 115 | Taussig and Gilman 1995, "Inhibition of adenylyl cyclases by βγ is confined for now to the type I enzyme"; "have been studied less extensively" (twice) | `N59_check_pages/taussig1995_consensus.txt` | pass (MARKS: βγ as "(31'"; EXACT) |
| 107, 388-389, 407 | row 9.97 class sentence and fragments | `docs/open_decisions.md` line 217 | pass |
| 108, 110, 408 | p. 469 concentration clause; "and perhaps VIII" | pp. 469, 475, images | pass |
| 110 | "AC1, AC3, AC8" | Dessauer 2017 record; Khanppnavar et al. 2024 full text | pass |
| 125 | the first wording, "none found in any text that could be read" | the fix's `n59fix/apply1.py`, old strings (the record as first written) | pass |
| 131, 133 | Europe PMC search terms of (i) and (iii) | the saved searches' addresses (`0ee1a7eef6192717`, `6f29c57a2c2dca80`, `438dea88b9e0f6a7`) | pass |
| **135** | **Consensus query "βγ had no effect on type III (Tang and Gilman 1991)"** | **`consensus_search_2_no_effect_type_III.txt`, the query in its Consensus link** | **fail: the query reads "βγ subunits had no effect on type III adenylyl cyclase (Tang and Gilman 1991)" (section 4, B1)** |
| 141, 364 | PubMed connector, "PMC sent no full text"; "no full text" | the check's saved connector reply (`pubmed_connector_full_text_PMC11329361_PMC6399577.json`), another article's answer in the same wording | pass for the wording |
| 141 | Sadana and Dessauer 2009, Table 1 cell "Gβγ" | BioC rendering `cb576e8058d6d587.txt` | pass |
| 143 | Boran et al. 2011 sentence | BioC rendering `n59mech/pages/7b387dee039ebf59.txt` | words pass; "[6-12]" and "[12-15]" in no saved rendering (round 1 item 2, still open) |
| 144 | Khanppnavar et al. 2024, "Tang and Gilman, 1991" | `N59_pages/bca6bbbe0179503e.txt` | pass |
| 144 | Khanppnavar et al. 2024, "AC1, AC3, AC8 being inhibited by Gβγ" | same | words pass; the source has "(AC1, AC3, AC8) being"; the ")" is still dropped (round 1 item 1, still open) |
| 146 | "PMC sent no full text for PMC1993906" | not saved (the record says so, line 364); the wording "PMC sent no full text for PMC<id>" is in the check's saved reply for another article | not checkable for this article; wording pass |
| 146, 354 | BioC "No result can be found" | `N59_pages/478f38e0765ee9c4.html` | pass |
| 146-147, 400 | Europe PMC index terms on Birnbaumer 2007 and Halls and Cooper 2011 | addresses of `d11863f4d6f41ed9`, `0b64a319f0d52dc5`, `56f8371fc212e94e` | pass |
| 160 | the first wording, "Not tried at all, as closed journals of 1992 to 1995 with no PMC copy" | `n59fix/apply1.py`, old strings; also quoted as B2's heading in the substance check | pass |
| 171-172 | the OCR marks "P y", "Py", "by", "(31'", "{3y", "G,,", "GB,", "I11", "I1" | the two saved Consensus renderings | each in at least one rendering: pass |
| 177 | Taussig et al. 1994, introduction, βγ sentence with "(9, 19, 21)" | `N59_check_pages/consensus_full_text_taussig1994_and_taussig1995.txt`, lines 1-60 (the 1994 rendering) | pass (MARKS: "P y", "Py", "GB,", "I1") |
| 178 | same, the two Sf9 sentences | same | pass (MARKS: "G,,", "Py") |
| 179 | same, methods, baculovirus sentence "(19,21,23)" | same | pass (MARKS: "11" for II, which the record's "among other marks" covers) |
| 180 | same, methods, βγ purification sentence "(31)" | same | pass (MARKS: "by") |
| 181 | same, discussion, "(Type III is similar to type I ...)" | same | pass (MARKS: "I11") |
| 177, 178, 201, 238, 240, 247-248, 264-265 | the fragments "relatively insensitive", "each isoform", "the other forms", "the other forms of adenylyl cyclase are relatively insensitive to βγ (9, 19, 21)", "other information is incomplete", "forskolin, calmodulin, Gsα, and G protein βγ subunits" | same | pass |
| 182 | Taussig and Gilman 1995, the two consecutive sentences on type I, II and IV | `N59_check_pages/taussig1995_consensus.txt` | pass (MARKS: "(31'", "(3y") |
| 182 | same, "the observation of Tang and Gilman (25), discussed above, that βγ activates type II adenylyl cyclase"; "other isoforms" | same | pass |
| 183 | same, "Types III, IV, and VIII have been omitted from Fig. 2 ..." | same | pass (EXACT) |
| 184 | same, "Regulation of types V and VI adenylyl cyclase by βγ has not been detected." | same | pass (MARKS: "{3y") |
| 240, 265-266 | 1995 fragments "confined for now to the type I enzyme", "studied less extensively" | same | pass |
| 195 | Consensus tool, "no full text: open access, but Consensus holds no text for it" | no saved reply; the words are in the substance check and the fix log only | not checkable (section 4, N4) |
| 216 | Consensus refusal for Tang and Gilman 1991 | `N59_pages/tang_gilman_1991_pubmed_abstract.txt` | pass |
| 217 | OpenAlex "closed" | `N59_pages/93842b8cc3301476.txt` | pass |
| 222, 226-227, 230, 237, 239, 255, 308 | Tang and Gilman 1991 abstract, MeSH terms, and fragments | the abstract file | pass |
| 180 | "Cattle" | the abstract file | pass |
| 237, 239, 278 | Diel et al. 2006, "not neutral" sentence, "(not shown)" clause, "Recombinant bovine Gβ1γ2" | cyclase record; `diel2006_jbc_fulltext_excerpts_2026-12-08.md` (fable-queue-1208 worktree) | pass |
| 255 | Sunahara, "activated Gsα or forskolin" | p. 471, image | pass |
| 279, 303 | tier name "cell-free on membranes" | No. 59-65 answer; row 9.97 | pass |
| 282, 293, 309, 398 | row 9.97 fragments "if neither gives the conditions ...", "neither gives the conditions", "plain negative edges at full weight" | `docs/open_decisions.md` line 217 | pass |
| 325 | Sunahara copyright line | `fable_queue_1212/N62_licence.md`; p. 461, image (round 1) | pass |
| 335 | Europe PMC "cc by" for Taussig and Gilman 1995 | the check's `N59_check_pages/fc8b323ed3a07ab3.txt` | pass |
| 398 | "Tang and Gilman 1991 read" | row 9.97; every file of `docs/` | in no file but this record (section 4, N2) |

The record's proposed row wordings (lines 286, 297, 303-304) are the record's own text and not quotations of a
source; the one source word inside them, "unaffected", passes above.

## 3. (c) References

| Record place | Reference | Result |
|---|---|---|
| 4-5, 344-362 | progress log; the pass folders `fable_queue_1212/N59_pages/`, `N59_check_pages/`, `N59_fix_pages/` | exist; every file section 7 names is present |
| 7, 13, 127, 261 | the substance check and its findings B1 and B2; the fix log | `.check.md` holds B1 (line 34) and B2 (line 62); the fix log exists |
| 9-12 | "section 1, Findings 1 and 5 and the Reading; section 4, point 3"; "(section 2), and two more are named" | each place holds the corrected text and, in section 4 point 3, the dated history; section 2 names the 1993 and 1992 papers (lines 191-198) |
| 28-33 | owner's PDF path and SHA-256 `a11ceaf5...3368b4c`; main checkout has no `data/raw/supplied_papers/`; `N62_licence.md` | file hashes to it; the directory is absent from the main checkout; the licence record exists |
| 41, 65, 73-74, 82, 84, 85, 87, 89, 94-98, 108-111 | pages 468, 469-470, 471, 473, 474, 475; references 53, 57, 66; Table 2; Figure 3; Dessauer 2017 Table 3 | as round 1 found; unchanged |
| 59-60 | "(Taussig et al. 1994 tests types I, II, V and VI; section 2)" | section 2 holds the reading of Taussig et al. 1994 but states no such list (line 179 names viruses for types I, II and V); section 4, N1 |
| 63, 104, 114-116, 231, 238, 249 | "(section 4, point 3)"; "(Taussig and Gilman 1995; section 2)"; "(section 2)"; "the cyclase record, 2.1" | each points where it says |
| 101-102 | Table 2's αi/o inhibition within the group I, III and VIII for type I only | Table 2 on the image: Giα "ACI, V, VI", Gzα "ACI, V", Goα "ACI" | pass |
| 129-135, 141-148 | search times, counts (2, 36, 13; 7; 19, 30, 29) and the full-text table | as round 1 found; the record's text there is unchanged apart from N1-N4 below |
| 152-154 | Tang and Gilman 1992's Crossref entry, tdm only, "the check's saved record" | `N59_check_pages/433ba311c3ec2f6c.txt`: one entry, tdm, start 1992-09-01 | pass |
| 155-157 | "row 9.97's moved text" | `docs/records/2026-12/decision_9_97_text_moved_2026-12-08.md`, which row 9.97 names and which names the owner's PDF of Taussig et al. 1994 | pass |
| 155, 170, 334, 406 | the owner's PDFs of Taussig et al. 1994 and Dessauer et al. 2017 "not on this disk" | no PDF of Taussig et al. 1994 or 1995 or of Dessauer et al. 2017 under `/home/user` or the scratchpad | pass |
| 163-165, 334-336 | Crossref licence entries: 10.1016/s0021-9258(17)37574-9 vor CC BY 4.0 from 2020-10-24; 10.1074/jbc.270.1.1 from 2020-11-10 | `N59_fix_pages/5b3fd312fa73eda1.txt` (and the search `433ba311c3ec2f6c.txt`); `N59_check_pages/04244c314d903c1c.txt` | pass |
| 168-170, 334-335 | the 1994 rendering is 48,461 characters and begins partway through the introduction; the 1995 rendering is 25,999 characters without a reference list; Europe PMC holds no full text of either | the tool's headers in the saved files give "of 48,461" and "of 25,999"; the 1994 text begins mid-sentence with no abstract; the 1995 text has no reference-list heading; Europe PMC's inEPMC flag is N for 8119955 and 7814360 | pass |
| 177, 179, 180, 248-249 | reference 21 of Taussig et al. 1994 is Tang and Gilman 1991; 9 is Gao and Gilman 1991 and 19 Tang, Krupinski and Gilman 1991 "by position"; (19,21,23); (31) | Europe PMC's reference list of 8119955 (`n59mech2/pages/a174acd8fd4ad763.txt`, 50 items) and Crossref's deposited list in `5b3fd312fa73eda1.txt` (keys `_bib9`, `_bib19`, `_bib21`, `_bib23`, `_bib31`) agree: 9 Gao and Gilman 1991, 19 Tang, Krupinski and Gilman 1991, 21 Tang and Gilman 1991, 23 Taussig, Iñiguez-Lluhi and Gilman 1993, 31 Sternweis and Robishaw 1984 | pass, now on two renderings beside the fix's typed excerpt |
| 182 | "(25)" of Taussig and Gilman 1995 is Tang and Gilman | the rendering names it so; Europe PMC's reference list of 7814360 (`0bbc1e912ab054d7.txt`) has Tang and Gilman 1991 at position 25 | pass |
| 186-188 | type III occurs in two sentences of the 1994 rendering and four of the 1995 one | counted by script: two type-III tokens in the 1994 rendering (offsets 1,088 and 25,326), four sentences in the 1995 one | pass |
| 191-196, 336 | 1993 and 1992 papers: volumes, pages, PMIDs, DOIs, licence entries from 2020-10-14 and 2020-11-04; both in `docs/references.bib` by abstract only; the 1993 entry already in the note of `taussig1993regulation` | `863e33cdeb41324b.txt`, `36dcaeeac8f7f65c.txt`; both bib notes say ABSTRACT ONLY; the `taussig1993regulation` note gives the vor CC BY 4.0 entry from 14 October 2020 | pass (section 4, N6) |
| 335 | "by the check, OpenAlex gives `is_oa` true and licence `cc-by` and Europe PMC "cc by"" | `N59_check_pages/8c85bf84f80fb840.txt` (is_oa true, licence cc-by) and `fc8b323ed3a07ab3.txt` ("cc by") | pass (section 4, N5) |
| 358-362 | SHA-256 of the three new files (`7b9d29fb...53d96430`, `100f0d5e...8b486a78`, `cfb71c00...c2d49fbd`); "characters 0 to 39,225 of 48,461 (the file also holds the 1995 rendering after it)"; the Crossref records and what each holds | each file hashes to the value given; the combined file holds the 1994 text under a "chars 0 to 39,225 of 48,461" header and the 1995 text after it; `04244c31` is 10.1074/jbc.270.1.1, `863e33cd` holds 10.1016/s0021-9258(18)54106-5, `433ba311` holds Tang and Gilman 1992 and Taussig et al. 1994, `36dcaeea` holds Iñiguez-Lluhi et al. 1992; every `.json` sidecar's SHA-256 matches | pass |
| 391-410 | section 9's identifiers and journal references; B13 | as section 1 above; B13 in row 9.97 | pass |

## 4. Findings

### Blocking

- **B1. Line 135, the second Consensus query is not quoted word for word.** The record's "What was asked" cell quotes
  "βγ had no effect on type III (Tang and Gilman 1991)". The saved search, `N59_pages/consensus_search_2_no_effect_type_III.txt`
  (listed in section 7), holds in its Consensus link the query "βγ subunits had no effect on type III adenylyl cyclase
  (Tang and Gilman 1991)". One word and a two-word phrase are left out with no ellipsis. Round 1 did not check this
  cell. One edit fixes it: quote the query in full, or drop the quotation marks.

### Non-blocking, new in this round

- **N1. Line 59-60, a pointer that does not hold the statement.** "(Taussig et al. 1994 tests types I, II, V and VI;
  section 2)": section 2 reads Taussig et al. 1994 but states no list of the types it tests; its line 179 names the
  baculoviruses for types I, II and V only. The first writing cited "(its abstract)" here (the fix's old string in
  `n59fix/apply1.py`). Whether the paper tests those four types is for the substance check; the saved rendering
  mentions type VI often, so the fix is either to restore "(its abstract)" or to say it in section 2.
- **N2. Line 398, "Tang and Gilman 1991 read" is in quotation marks and set beside the ruling's quoted words, but it
  is in no file but this record.** Row 9.97's wording is "until the 1991 test of type III is read: Sunahara et al.
  1996, Table 2 (p. 468), first, then Tang and Gilman 1991 (PMID 1962211)". The phrase is not attributed to the ruling,
  so it reads as the record's shorthand; quoting the ruling's own words, or dropping the marks, would leave no doubt.
- **N3. Line 143 and round 1 item 2, retried.** Europe PMC's fullTextXML for PMC3115457 answered 500 again at 16:24:32,
  16:25:14, 16:26:34 and 16:27:53 UTC (transient; a later retry is still owed). The citation markers "[6-12]" and
  "[12-15]" remain checked against no saved rendering.
- **N4. Line 195, an unsaved tool answer that the record does not mark as unsaved.** "no full text: open access, but
  Consensus holds no text for it" is in the substance check and the fix log but in no saved file, and lines 364-365,
  which list the unsaved connector answers, do not name it. It was not asked again here, since repeating a refusal is
  not a check of the record.
- **N5. Section 7 does not list two of the check's files the record relies on**: `N59_check_pages/8c85bf84f80fb840.txt`
  (OpenAlex record of 10.1074/jbc.270.1.1) and `N59_check_pages/fc8b323ed3a07ab3.txt` (Europe PMC record of 7814360),
  the sources of section 6's "by the check" values. Both exist and their sidecars match.
- **N6. Line 336, incomplete but not wrong.** It says the 1993 paper's Crossref entry "is already recorded in the note
  of `taussig1993regulation`"; the note of `iniguezlluhi1992g` also records its entry (vor CC BY 4.0 from 4 November
  2020), which the record does not say.

### Non-blocking, from round 1, all still standing

1. Line 144: the ")" after "AC8" in the Khanppnavar et al. 2024 fragment is still dropped.
2. Line 143: Boran et al. 2011's citation markers; see N3.
3. Line 141: "92 passages" for Sadana and Dessauer 2009; the saved BioC file holds 93 outside the reference list.
4. Line 354: `478f38e0765ee9c4.html` stands for every article BioC did not serve; its sidecar in `N59_pages/` names
   PMC1783842, and the copy in `N59_check_pages/` names PMC3003456. No saved file records PMC1993906's own BioC answer.
5. Lines 146 and 373-377: the three 500 answers for PMC1993906 rest on the pass's word; `n59_ft_run1.log` holds one.
6. Lines 76-78 and 348: OCR text is saved for 4 of the 20 pages (PDF pages 7 to 10); the search of all 20 cannot be
   rerun from the pass's files.
7. Section 7 still omits `a9ff1634cf5da803.txt`, `d6a850ea7fe80aa3.txt` and `db66dcd3e93184e4.txt` in `N59_pages/`
   (cited nowhere); see N5 for two more.
8. Line 217: "no repository copy"; OpenAlex types its PubMed location as "repository", though not open. "No open
   repository copy" would match exactly.
9. The pass's, the check's and the fix's saved pages are in the session scratchpad, and the Sunahara PDF and the
   cyclase record's excerpt files are in the `fable-queue-1208` worktree only. Every reference resolves today; none
   would from a fresh clone.

## 5. Not checked here

- Whether each source supports what it is cited for, the readings of Table 2, Figure 3 and the two Journal of
  Biological Chemistry texts, the OCR marks' restoration as a reading, and the options of section 5: the substance
  check, on Fable (a Fable recheck of the fix was running beside this check).
- Licences: the record names the Journal of Biological Chemistry cells as owed to Opus. This check read the entries
  only to see that the record reports them as saved.
- Replies not saved and not repeated here: the PubMed connector's answers, the first Consensus search, the Consensus
  answer of line 195, and the refusals of `www.jbc.org`, `www.science.org`, `pmc.ncbi.nlm.nih.gov`,
  `cshperspectives.cshlp.org`, `pnas.org` and `www.jneurosci.org`, and Unpaywall's 422.
- Two slips of this check are recorded in its progress log: a command printed five short lines of the Consensus
  renderings, and another about 250 characters of a bibliography note that quotes one sentence of an abstract.
