# Mechanical check, round 1: `adcy3_type_iii_gbg_reading_2026-12-12.md` (pass N59, sheet No. 59, row 9.97)

Opus 5.5 (claude-opus-5-5), 12 December 2026, about 15:45 to 16:10 UTC. CLAUDE.md, "Models", item (3): this checks
(a) that each cited work exists, (b) that each quotation is word for word in the saved source it is cited from or in a
second rendering of that source, and (c) that each line, section, page, table, figure or file reference points where
it says. It does not judge whether a source supports what it is cited for; that is the substance check, on Fable.
Progress log: `adcy3_type_iii_gbg_reading_2026-12-12.mech.progress.md` beside this file. Working files are in the
session scratchpad, `n59mech/` (not in git): the checker `check_quotes.py`, the quotation list `quotes.py`, results
`round1_results.tsv` and `ids_results.txt`, pages this check fetched under `pages/`, and page images it rendered under
`img/`. No source text was printed to the transcript; quotations were compared by script and, for the scanned PDF,
on the page images.

## Result

**Blocking: none.** Every cited work exists, every quotation's words are in its source, and every reference points
where it says. **Non-blocking: nine**, listed in section 4; the two that touch quotations are a dropped closing
parenthesis (line 122) and citation markers that no saved rendering carries (line 121).

## 1. (a) Cited works: all exist

Resolved through Europe PMC's REST search (documented API, read with `experiments/read_public_page.py`, paced over one
second, one timeout retried), saved as `n59mech/pages/b545e42e0c2053cf.txt` (PMIDs), `e6c4ea6ec24bd530.txt` (PMCIDs),
`9ff2d15f9132cf70.txt` (DOIs) and seven citation searches.

| What the record cites | Checked | Result |
|---|---|---|
| 16 PMIDs in the record (8725398, 1962211, 17258171, 18948702, 18488142, 21596131, 38351373, 38633617, 21123395, 16275644, 1946437, 23637188, 11549699, 21209212, 11604549, 12711600) and 9751186 from the log | each resolves | pass |
| 16 PMCIDs in the record (PMC1993906, PMC2790773, PMC2688713, PMC3115457, PMC10933263, PMC11021717, PMC3003456, PMC22246, PMC6782385, PMC2855279, PMC8759965, PMC5820540, PMC6399577, PMC49574, PMC2516994, PMC1783842) and PMC5394921 from the log | each resolves to the first author and year the record names (Wittpoth 1999, Baker 1999, Sossin and Abrams 2009, Ostrom 2022, Johnstone 2018, Baldwin 2019, Yoshimura and Cooper 1992, Jiang 2008, Mahadeo 2007, Maghsoudi 2024, Dessauer 2017) | pass |
| 8 DOIs (Sunahara 1996, Tang and Gilman 1991, Sadana and Dessauer 2009, Birnbaumer 2007, Halls and Cooper 2011, Boran et al. 2011, Smrcka 2008, Khanppnavar et al. 2024) | each resolves; every PMID-PMCID-DOI triple in sections 2 and 6 agrees | pass |
| Journal, volume and pages given: Annu Rev Pharmacol Toxicol 36:461-480; Science 254(5037):1500-3; Neurosignals 17:5-22 | as in Europe PMC | pass |
| Author lists named in full ("Sunahara, Dessauer and Gilman", "Boran, Chen and Iyengar", "Sadana and Dessauer", "Halls and Cooper", "Gao and Gilman", "Tang and Gilman", "Sossin and Abrams", "Yoshimura and Cooper", "Zimmermann and Taussig", "Taussig and Gilman") | Europe PMC author strings | pass |
| Works cited without an identifier: Tang and Gilman 1992 (Cell 70:869-72), Iyengar 1993 (FASEB J), Taussig and Gilman 1995 (J Biol Chem 270:1-4), Taussig et al. 1994, Choi, Xia and Storm 1992 (Biochemistry 31:6492-98), Iñiguez-Lluhi et al. 1992; Zimmermann and Taussig 1996 (log) | PMIDs 1525824, 8330684, 7814360, 8119955, 1633161, 1429682, 8900209; volumes and pages as cited | pass |
| The "fission-yeast paper" of search (i) | PMID 11014802, PMC1461262, Genetics 156:513-521 (exists; its subject not judged) | pass |
| Bibliography keys `sunahara1996complexity`, `sadana2009physiological`, `tang1991type` | `docs/references.bib` lines 6443, 16984, 20888 | pass |

## 2. (b) Quotations

Method: `n59mech/check_quotes.py` normalises Unicode (NFKC), dashes, quote marks and whitespace and rejoins words
hyphenated at a line break, then reports a match or not. Each of the 52 entries was first checked against the record's
own text, so a slip in the list could not pass as a finding. Sunahara et al. 1996 is a scan whose text layer garbles
Greek letters, superscripts and "III"; every Sunahara quotation was therefore read on the page image (the pass's PNGs,
whose hashes match `sunahara_png_sha256.txt`; pp. 461, 478 and 479 rendered by this check), and the text layer was used
only to locate the differences, all of which fell on those characters.

| Record line | Quotation (by place) | Saved source compared | Result |
|---|---|---|---|
| 10-12 | No. 59 option (b) wording of row 9.97 | `docs/open_decisions.md` line 217 | pass |
| 14 | CLAUDE.md rule name | `CLAUDE.md` line 56 | pass |
| 33 | Table 2 title | Sunahara p. 468, image | pass |
| 37 | Gsα row, two comment cells | p. 468, image | pass |
| 38 | Giα row, subtype cell and comment cell | p. 468, image | pass |
| 39 | Gzα row, subtype cell | p. 468, image | pass |
| 40 | Goα row, subtype cell and comment cell | p. 468, image | pass |
| 41-42 | the two Gβγ rows, subtype cells and comment cell | p. 468, image | pass |
| 43 | Ca2+-CaM row, subtype cell and comment cell | p. 468, image | pass |
| 51 | Gao and Gilman 1991, type III phrase | cyclase record 2.1; `fix_round2_excerpts_2026-12-08.md` | pass |
| 53 | section heading "Regulation by βγ" | p. 469, image | pass |
| 55-56 | type I inhibition sentence | p. 469, image | pass |
| 57-59 | types II and IV sentence | p. 469, image | pass |
| 59-60 | reference 53 in full | p. 478, image (rendered by this check) | pass |
| 61-62 | type V and VI sentence | p. 471, image | pass |
| 62-63 | "type I (and perhaps VIII)" sentence | p. 475, image | pass |
| 70-71 | reconstitution sentence | p. 468, image | pass |
| 72-73 | β and γ combinations sentence | p. 470, image | pass |
| 75-77 | type III Ca2+-CaM sentence | p. 471, image | pass |
| 78 | Table 2 comment cell, repeated | p. 468, image | pass |
| 83 | Figure 3 panel label and "αi/o" label | p. 474, image | pass |
| 84-85 | Figure 3 legend | p. 474, image | pass |
| 86 | three-category sentence | p. 473, image | pass |
| 87, 95, 305 | "and perhaps VIII" | p. 475, image | pass |
| 92-93 | row 9.97 class sentence with "(Sunahara 1996, p. 469)" | `docs/open_decisions.md` line 217 | pass |
| 93-94 | Gsα versus Gi/Go concentration clause | p. 469, image | pass |
| 121 | Boran et al. 2011 sentence | BioC rendering of PMC3115457, fetched by this check (`n59mech/pages/7b387dee039ebf59.txt`) | **words pass; citation markers not in this rendering** (section 4, item 2) |
| 122 | Khanppnavar et al. 2024, "Tang and Gilman, 1991" | `N59_pages/bca6bbbe0179503e.txt` (byte-identical to the 28 November copy in the main checkout) | pass |
| 122 | Khanppnavar et al. 2024, the inhibition-list fragment | same | **words pass; one ")" dropped** (section 4, item 1) |
| 124 | BioC "No result can be found" | `N59_pages/478f38e0765ee9c4.html` | pass |
| 149 | Consensus refusal sentence | `N59_pages/tang_gilman_1991_pubmed_abstract.txt` | pass |
| 155-158 | Tang and Gilman 1991 abstract, three sentences | same file | pass |
| 159-160 | the three MeSH terms | same file | pass |
| 170 | Diel et al. 2006, "not neutral" sentence | cyclase record; `diel2006_jbc_fulltext_excerpts_2026-12-08.md` (fable-queue-1208 worktree) | pass |
| 170 | Gao and Gilman 1991, "unaffected" | cyclase record 2.1; `fix_round2_excerpts_2026-12-08.md` | pass |
| 170, 181, 225 | Tang and Gilman abstract fragments | abstract file | pass |
| 172 | Diel et al. 2006, "(not shown)" clause | cyclase record; Diel excerpts | pass |
| 172 | Tang and Gilman abstract, Gs alpha clause | abstract file | pass |
| 182 | Sunahara, "activated Gsα or forskolin" | p. 471, image | pass |
| 196 | Diel et al. 2006, the dimer named | cyclase record; Diel excerpts | pass |
| 200, 226, 303-304 | row 9.97 fragments | `docs/open_decisions.md` line 217 | pass |
| 242 | Sunahara copyright line | `fable_queue_1212/N62_licence.md`; p. 461, image (rendered by this check) | pass |

## 3. (c) References

| Record place | Reference | Result |
|---|---|---|
| 4-5, 256-269 | progress log beside the record; pass folder `fable_queue_1212/N59_pages/` | exists; every file section 7 lists is present; every `.json` sidecar's SHA-256 matches its file |
| 22-23, 242 | Sunahara PDF at `.claude/worktrees/fable-queue-1208/data/raw/supplied_papers/pmid8725398_sunahara1996.pdf`, SHA-256 a11ceaf5...3368b4c, "the hash the manifest of 8 December gives" | file hashes to it; `MANIFEST.md` beside it gives it (line 17, 20 pages); the copy in the scratchpad's `supplied_papers_1208/` matches; the main checkout has no `data/raw/supplied_papers/` (section 0's claim holds) |
| 24, 242 | `fable_queue_1212/N62_licence.md` | exists (written 15:29, as the log's step 9 says) |
| 29, 260 | 20 pages, PDF page = printed page minus 460 | 20 pages; holds on every page image read and every page whose number the text layer carries |
| 33, 47 | Table 2 on p. 468 | p. 468 |
| 45 | the other rows of Table 2 are Forskolin, Ca2+, P-site analogues, PKC and PKA | as on the image |
| 54, 64 | "Regulation by βγ" on pp. 469-470; the words "type III" not in it | section runs from p. 469 to p. 470, ending before "Inhibition by Giα/Goα"; no "type III" in it on the images |
| 59-60 | reference 53 cited only in "(31, 51–54)" and "(53, 56)" | text-layer search of PDF pages 1-16 finds only these two, both on p. 469 |
| 73, 77 | ref. 57 is Iñiguez-Lluhi et al. 1992; ref. 66 is Choi, Xia and Storm 1992, Biochemistry 31:6492–98 | pp. 478 and 479 |
| 82 | Figure 3 on p. 474 | p. 474 |
| 96, 174 | Dessauer et al. 2017 Table 3, citing Diel et al. 2006 for AC3 | `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` line 195 (Table 3, p. 112: "AC1, AC3, AC8", Taussig et al. 1993b and Diel et al. 2006) and line 247 |
| 109-111 | Europe PMC searches (i), (ii), (iii) at 15:22: 2, 36 and 13 records; (i) gave Birnbaumer 2007 and one other | saved hitCounts 2, 36, 13 at 15:21:59 to 15:22:52; (i) holds PMIDs 17258171 and 11014802; every candidate section 2 names is in (ii) or (iii) |
| 113, 268 | Consensus searches of 30 and 29 papers | the two saved files hold 30 and 29 numbered results; the first search (19) was not saved, as the record says |
| 119 | Sadana and Dessauer 2009, Table 1, AC3 with "Gβγ" under inhibitory G-protein regulators | BioC table T1: the header "G protein Regulators" spans "Stimulatory" and "Inhibitory", and "Gβγ" in the AC3 row (and the AC1 row) is in the Inhibitory column |
| 124-125 | Europe PMC index says Birnbaumer 2007 holds "Tang and Gilman" and "type III", and Halls and Cooper 2011 holds "Tang and Gilman", "AC3", "Gβγ" and "Diel" | the three saved index queries (`0b64a319f0d52dc5.txt`, `d11863f4d6f41ed9.txt`, `56f8371fc212e94e.txt`) carry those terms and return the one article each (hitCount 1) |
| 143 | Science 254(5037):1500-3 | Europe PMC: volume 254, issue 5037, pages 1500-1503 |
| 150 | OpenAlex `is_oa` false, `oa_status` "closed", locations Science and PubMed | as in `93842b8cc3301476.txt` (see section 4, item 8) |
| 155, 261 | `tang_gilman_1991_pubmed_abstract.txt`, SHA-256 757ea365...528fedc | hashes to it |
| 164, 170 | Gao and Gilman 1991's sentence in the cyclase record, 2.1; "discussion" | `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md` section 2.1 (line 253 on) holds it, with "discussion" beside it |
| 172 | Diel et al. 2006, Fig. 5B (forskolin, calmodulin and Ca2+) | cyclase record and Diel excerpts name Fig. 5B beside forskolin and calmodulin |
| 197 | Li et al. 2013 and GNG13 in the answer to No. 59 | `answers_cyclase_sheet_2_58_to_65_2026-12-08.md` lines 297-426 (the range the pass's log gives) |
| 9, 199, 213, 218, 223, 305 | row 9.97: No. 59 option (b) and (c), No. 61 (ADCY4), No. 63, No. 64 (GNB5 into ADCY1, contradicted, low prior in the evidence family), B13 ("a description only") | all in `docs/open_decisions.md` line 217 (18,678 characters, as the log says) |
| 222 | "the evidence family of 9.57" | row 9.97 rules that the evidence status "enters the edge evidence of 9.57 as a family of its own"; 9.57 exists |
| 196, 220 | tier name "cell-free on membranes" | in the answer to No. 63 |
| 248 | Khanppnavar et al. 2024 CC BY 4.0 "per the cyclase record" | the cyclase record quotes "Creative Commons Attribution 4.0 International License" |
| 252 | the three bibliography keys | present (section 1) |

## 4. Non-blocking findings

1. **Line 122, Khanppnavar et al. 2024.** The saved full text reads "(AC1, AC3, AC8) being inhibited by Gβγ"; the
   record's quoted fragment keeps the words in order but drops the ")" after "AC8". A fix that stays word for word
   is to quote "(AC1, AC3, AC8) being inhibited by Gβγ", or to close the quotation before the parenthesis.
2. **Line 121, Boran et al. 2011.** The sentence's words match the BioC rendering of PMC3115457 exactly, but that
   rendering carries no bracketed citation numbers, so "[6-12]" and "[12-15]" are not checked against any saved
   copy. The copy the record quotes, the PubMed connector's reply, was not saved (lines 271-272 say so), and Europe
   PMC's fullTextXML for PMC3115457 answered 500 at 15:52, 15:56:42, 15:57:29 and 15:58:58 (transient by the rule, so a
   retry is owed). The session can settle it by reading the connector's full text once and saving it.
3. **Line 119, Sadana and Dessauer 2009, "92 passages".** The saved BioC file holds 292 passages, 93 of them outside
   the reference list. Smrcka 2008's "112 passages" is that same non-reference count, so Sadana's is off by one.
4. **Line 266, `478f38e0765ee9c4.html`.** The reader names a file by the hash of its content, so this one file
   stands for every article BioC did not serve, and its `.json` holds the last address that returned it (PMC1783842,
   Mahadeo et al. 2007), not PMC1993906. The record's "same bytes for every article it does not serve" is consistent
   with this, but no saved file records PMC1993906's own BioC answer.
5. **Lines 124 and 279-281, three 500 answers for PMC1993906.** `fable_queue_1212/n59_ft_run1.log` holds one record
   (15:24:30, 500). `n59_ft.py` was modified at 15:28, after the run that wrote that log at 15:25, and as it stands
   makes one attempt, so the count of three requests rests on the pass's word. Section 2 says the waits were 12 and
   24 s; section 8 says "about half a minute apart"; both fit roughly 20 s per request, the time the log's step 7 gives.
6. **Lines 65 and 260, the OCR text files.** Section 7 says OCR text files lie beside the page images, and line 65
   says all 20 pages' OCR text was searched. Only four are saved (PDF pages 7 to 10). The pass's search of the other
   16 pages cannot be rerun from its saved files (this check's own text layer of all 20 pages is in `n59mech/src/`).
7. **Section 7 is not complete.** Three saved files in `N59_pages/` are not listed: `a9ff1634cf5da803.txt`
   (fullTextXML of PMC10996109), `d6a850ea7fe80aa3.txt` (fullTextXML of PMC11021717, Maghsoudi et al. 2024, a second
   copy beside the BioC one) and `db66dcd3e93184e4.txt` (fullTextXML of PMC11854058). The record cites none of them.
8. **Line 150, "no repository copy".** OpenAlex lists two locations, Science and PubMed. It types PubMed's source as
   "repository", but that location is not open and has no PDF, and there is no best open-access location. The
   statement is accurate for open copies; "no open repository copy" would match the record exactly.
9. **Where the cited copies are.** The pass's saved pages, page images and fetch scripts are in the session
   scratchpad (the record says so at lines 4-5), and the Sunahara PDF and the cyclase record's excerpt files
   (`cyclase_gnb5_and_ac3478_2026-12-08_pages/`, which line 249 and section 4 rely on) are in the
   `fable-queue-1208` worktree only. Neither is in this worktree, and the excerpt folder is not on `origin/main`
   (which holds only its `_pages_manifest.tsv`). Every reference resolves today; none would from a fresh clone.

## 5. Not checked here

- Whether each source supports what it is cited for, the reading of Figure 3, the "unaffected" and "not affected"
  readings, and the options of section 5: the substance check, on Fable.
- Licences: the record names them as not verified (section 6), which is Opus work under "A licence is verified" but
  outside this check's brief.
- Replies that were not saved (the PubMed connector's search of seven records and its "no full text" answers; the
  first Consensus search; the `pmc.ncbi.nlm.nih.gov`, `cshperspectives.cshlp.org`, `pnas.org`, `www.jneurosci.org`
  and `www.science.org` refusals; Unpaywall's 422). The record says which are unsaved. They are not repeated here,
  since repeating a refusal is not a check of the record.
