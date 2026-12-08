P = "`treatment_data_precedent_and_sufficiency_2026-12-07_pages/`"
SCR = "`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_work/huhn_supp_unzipped/mmc1.pdf`"
EDITS = [
# ---- title, model table, marks ----
("(pass G3, 7 December 2026; checked, and the check rechecked on Fable, 8 December 2026)",
 "(pass G3, 7 December 2026; checked, and the check rechecked on Fable, 8 December 2026; corrected after an independent check of this record, 8 December 2026)"),
("| This record | Fable 5.2, no fallback | 8 December 2026 | here |",
 "| This record | Fable 5.2, no fallback | 8 December 2026 | here |\n| The independent check of this record (verdict: fix; four blocking findings, six minor) | Fable 5.2, no fallback | 8 December 2026 | `treatment_data_precedent_and_sufficiency_2026-12-07.check.md` |\n| The corrections after that check (section 0.5) | Fable 5.2, no fallback | 8 December 2026 | here, each marked |"),
("**[added ...]** marks text the pass did not have. Sections 7 to 11 are all additions.",
 "**[added ...]** marks text the pass did not have. Sections 7 to 11 are all additions.\n**[corrected after the check, C-n]** marks text changed after the independent check of this record, by correction n of\nsection 0.5; what the text said before is given in the mark or in that table."),
# ---- section 0.5 ----
("## 1. The answer in short\n",
 """### 0.5 Corrections after the independent check of this record (8 December 2026)

The check (`treatment_data_precedent_and_sufficiency_2026-12-07.check.md`, Fable) made ten findings. Each was checked
again against its source before anything was changed. Nine are real and are corrected below; one (its finding 10) is
shown wrong at two of its three values and is answered in the check report. None changes the answer of section 0.1.

| | What the record said | Corrected to | Check finding | Checked against | Applied in |
|---|---|---|---|---|---|
| C-1 | Of Huhn's 32 compounds the compound list holds 23, "22 of them admitted (fluphenazine `already_admitted` False)", sent to the owner as a difference from the 7 December page | `configs/centrally_acting_drugs.csv` at `origin/main` `5a6cd996` holds two fluphenazine rows: `CID100003372`, `already_admitted` True, "admitted", and `CID100003388`, False, "target only, no measured Kp,uu,brain"; a lookup keeping one row per name returned the second. Thiotixene is listed as "thiothixene" (`CID100005454`, admitted). So 23 are listed under the paper's spelling, 24 by compound, each with a row `already_admitted` True (verdicts of those rows: 15 "admitted", 8 "target only, no measured Kp,uu,brain", 1 "below the Kp,uu,brain threshold"). Absent, 8: clopenthixol, flupentixol, levomepromazine, penfluridol, perazine, sertindole, zotepine, zuclopenthixol. The page's "23 of its 32" needs no correction on admission | 1 (blocking) | a recount of all rows per name, the 32 names taken from the paper's own abbreviation list in the saved article XML | 0.2 row G3-20; 5 D; 9 row 2; 11 question 7; the recheck record (its points 4, 1.1, row P10 and 6.5) |
| C-2 | Three-domain rows "are not "items of one scale in one trial" as test 3 is registered"; "test 3 as registered" | The quoted words are in no source, and test 3 is not registered (nothing on decision 9.162 or test 3 is in `docs/preregistration.md` or `configs/registered_rules.json`; the harness says "Decision 9.162 sets none of these choices"). Replaced by row 9.162's words and the harness docstring's | 2 (blocking) | `git grep` over `origin/main`; row 9.162; `mechanistic_pathway_learning/evaluation/trial_item_effects.py` | 5 D; 11 question 7 (c); the recheck record, row P10 |
| C-3 | "Every work cited is a journal article in a MEDLINE-indexed journal and is taken as peer reviewed on that basis" | 56 of the 62 PubMed records are MEDLINE records; five works in four journals are not (and the erratum record of a sixth). For those four journals a statement of peer review was looked for: read on the journal's and publisher's own pages for one journal, refused for three, with DOAJ's record read for all four. Second sources added where one of the five was a single source | 3 (blocking) | PubMed search (`medline[sb]`); the journals' pages; DOAJ; the five articles' XML at Europe PMC | 2.2 Clementz row; 6; 7.5; 8.2 rows 4, 5, 6 and 13; 10; 11 question 13; the bibliography drafts; the recheck record, section 8 |
| C-4 | Three statements the checks had corrected still stood unmarked: "A known-answer check with 4 to 9 independent answers"; "At 4 or 5 the test needs every one matched" and "Nothing short of a clean sweep can reach 0.05"; "Three items were looked for and not read: [...] Wu et al. 2020, and any CATIE-based subtype-by-treatment analysis" | Each marked and corrected by G3-9, G3-13 and G3-7 | 4 (blocking) | section 0.2 of this record | 4 second observation; 3.3 item 3 and "7 rows"; 6 first bullet; three "Applied in" cells of 0.2 |
| C-5 | The 7 December page quoted as "On the stricter reading, the files stay off assistant sessions" | "On the stricter reading of an NIH notice, the files stay off assistant sessions" | 5 | `treatment_data_summary_for_owner.md`, line 21 | 9 row 8 |
| C-6 | The Opus precedent check quoted as "aggregate meta-analyses [that] tested subtype-by-treatment differences" and "found no interaction" | "aggregate meta-analyses have tested subtype-by-treatment differences"; "found no subtype-by-compound interaction" | 6 | `opus_check/G3_check_opus_precedent.md`, lines 43 and 274 | 7.1; 7.4 |
| C-7 | Huhn 2019 "is the only listed meta-analysis of the clinical effects of many antipsychotics" among McCutcheon 2023's references | the only listed network meta-analysis of the efficacy of many antipsychotics in schizophrenia, by title; the list also holds a network meta-analysis of metabolic effects (Pillinger et al. 2019) and a class comparison (Leucht et al. 2003). The inference ("probably") is unchanged | 7 | the saved Europe PMC reference list (31 entries) | 7.2 |
| C-8 | The Huhn 2019 appendix was quoted and searched with no place or hash given for its copy | the copy is in this record's `_pages` folder, with its hashes and the address it came from | 8 | the scratch copy, opened | 10; Files |
| C-9 | The PubMed copyright statement given as a third route for the licence, without the same record's contrary field | stated: the record's licence field reads "All rights reserved"; the verification rests on the article XML and Crossref | 9 | the connector's copyright tool, re-read | 5 D; 9 row 1; 10 |
| C-10 | (nothing wrong at n = 10 and 11) | a note on how the values were rounded, with the exact tails | 10; shown wrong at n = 10 and 11 by full enumeration | `spearman_exact11.py` in this record's folder | 3.3; the check report |

## 1. The answer in short
"""),
# ---- C-10 ----
("| critical value | 0.83 | 0.71 | 0.60 | 0.56 | 0.54 | 0.42 | 0.31 |\n",
 "| critical value | 0.83 | 0.71 | 0.60 | 0.56 | 0.54 | 0.42 | 0.31 |\n\n**[added after the check, C-10]** The critical value is the smallest attainable correlation whose upper tail is at most\n0.05. By full enumeration (`fix/spearman_exact11.py` in this record's folder): at n = 10, 0.5636 has tail 0.0481 and the\nnext value down, 0.5515, has 0.0524; at n = 11, 0.5364 has 0.0470 and 0.5273 has 0.0502. So 0.56 and 0.54 stand, and the\ncheck's 0.552 and 0.527 are the next values down, which miss the level. At n = 17 a simulation of 4,000,000 permutations\ngives 0.4142 with tail 0.0499, too close to 0.05 for the simulation to settle; the table's 0.42 is that value rounded\nup. The \"exact for n up to 8\" above now holds to n = 11. Nothing rests on the second decimal.\n"),
# ---- C-3: Clementz row ----
("| 2025: journal article. 2024: a review in a book series, **peer review undetermined**, cited here only beside the 2025 article |",
 "| 2025: journal article. 2024: a review in a book series, **peer review undetermined**, cited here only beside the 2025 article. **[corrected after the check, C-3]** The 2025 article's journal is not a MEDLINE journal, and its own statement of review could not be read (refused); DOAJ's record of the journal says peer review (section 10). So neither member of this pair has a review status read from its publisher, and the pair is used for nothing outside this row |"),
# ---- C-3: section 6 bullet ----
("  journal article and nothing rests on it. No preprint is cited.\n- **The contrast count**",
 "  journal article and nothing rests on it. No preprint is cited. **[corrected after the check, C-3]** The first sentence\n  is false for five works in four journals; the corrected statement, with what was read for each journal, is in\n  section 10.\n- **The contrast count**"),
# ---- C-3: 8.2 rows ----
("| 4 | lumateperone, **added to an antidepressant** | yes | MADRS | Thase 2026, table | yes |",
 "| 4 | lumateperone, **added to an antidepressant** | yes | MADRS | Thase 2026, table | yes (also the trial's primary report, Durgam et al. 2025; section 7.5, C-3) |"),
("| 5 | asenapine | yes | YMRS | Cazorla 2013, table | yes |",
 "| 5 | asenapine | yes | YMRS | Cazorla 2013, table | yes (also McIntyre et al. 2009, one of the two pooled trials; section 7.5, C-3) |"),
("| YMRS | Cazorla 2013, table | yes | yes (\"admitted\") |",
 "| YMRS | Cazorla 2013, table | yes (also McIntyre et al. 2009; section 7.5, C-3) | yes (\"admitted\") |"),
("| yes (Bourin et al. 2014: -2.69, p < 0.001) |",
 "| yes (Bourin et al. 2014: -2.69, p < 0.001). **[corrected after the check, C-3]** One article, in a journal whose own review statement could not be read (section 10), beside the registry's posted results; no other report of the trial was found in PubMed |"),
# ---- C-3: 7.5 ----
("quetiapine XR) settle which rows of section 8.2 come from trials that separated from placebo. Cipriani et al. 2018\nshows that the antidepressant counterpart of Huhn 2019 reports response and acceptability only, no symptom domain.\n",
 """quetiapine XR) settle which rows of section 8.2 come from trials that separated from placebo. Cipriani et al. 2018
shows that the antidepressant counterpart of Huhn 2019 reports response and acceptability only, no symptom domain.

**[added after the check, C-3]** Three of those four records (Thase et al. 2026; Cazorla et al. 2013; Bourin et al.
2014) are in journals outside MEDLINE and were each the single source for "separated from placebo" in rows 4, 5, 6 and
13 of section 8.2. Second sources were looked for. According to PubMed (the connector, 8 December 2026; abstracts; both
are MEDLINE records):

- **McIntyre et al. 2009**, Bipolar Disord, PMID 19839993,
  [10.1111/j.1399-5618.2009.00748.x](https://doi.org/10.1111/j.1399-5618.2009.00748.x): one of the two 3-week trials
  Cazorla et al. 2013 pool (its references 2 and 3; trials A7501004 and A7501005, "the two positive trials" in its
  body). 488 randomised to asenapine, placebo or olanzapine; YMRS change at day 21 "-10.8 +/- 0.8 with asenapine, -12.6
  +/- 0.8 with olanzapine; both p < or = 0.0001 versus placebo, -5.5 +/- 1.1". The other pooled trial, McIntyre et al.
  2010, J Affect Disord, PMID 20096936, [10.1016/j.jad.2009.12.028](https://doi.org/10.1016/j.jad.2009.12.028), was found
  by its DOI and not read.
- **Durgam et al. 2025**, J Clin Psychiatry, PMID 40875502,
  [10.4088/JCP.25m15848](https://doi.org/10.4088/JCP.25m15848): the primary report of Study 501 (NCT04985942), the trial
  Thase et al. 2026 analyse item by item (their reference 40). Lumateperone added to an antidepressant against placebo
  added: "MADRS Total score (least squares mean difference [LSMD] vs placebo= -4.9; effect size [ES]= -0.61; P <
  .0001)".
- **Bourin et al. 2014**: no second report. A PubMed search (lithium, quetiapine XR, add-on, acute mania, randomized)
  returns that article alone. Its body, read at Europe PMC for this correction, has "a significant between-group
  difference of −2.69 (95% CI, −4.09 to −1.29; p < 0.001)" for trial D144AC00003, NCT00931723; the other source is the
  registry's posted results, which wait on question 5.

For this correction the bodies of the five works outside MEDLINE were read at Europe PMC (saved in this record's
`_pages` folder; their licences are in section 10), for any statement of review, for which trials they analyse, and for
Bourin's result. Nothing else was taken from them.
"""),
# ---- C-9 / C-8 / C-3 in section 10 ----
("licence field for the version of record (\"http://creativecommons.org/licenses/by/4.0/\", from 2019-08-19) and in the\n  PubMed copyright statement (\"This is an Open Access article under the CC BY 4.0 license\"). The supplementary appendix",
 "licence field for the version of record (\"http://creativecommons.org/licenses/by/4.0/\", from 2019-08-19) and in the\n  PubMed copyright statement (\"This is an Open Access article under the CC BY 4.0 license\"). **[corrected after the\n  check, C-9]** That third reading is not an independent route and is not relied on: the statement in full is\n  \"Copyright © 2019 The Author(s). Published by Elsevier Ltd. This is an Open Access article under the CC BY 4.0\n  license. Published by Elsevier Ltd.. All rights reserved.\", and the same record's licence field reads \"All rights\n  reserved\", with open access false (the connector's copyright tool, re-read 8 December 2026). It is the publisher's\n  sentence repeated beside a field that contradicts it. The verification rests on the article XML and on Crossref's\n  field for the version of record, both re-read for this correction. The supplementary appendix"),
("element, the publisher's page, refused). **No value was extracted.** Details and saved pages are in the recheck\n  record, section 7.",
 "element, the publisher's page, refused). **No value was extracted.** Details and saved pages are in the recheck\n  record, section 7. **[corrected after the check, C-8]** Where the appendix copy is: " + P + "`huhn2019_appendix_mmc1.pdf`\n  beside this record (17,057,746 bytes, 287 pages; SHA-256\n  `06c722f5e6857295fb5bc993faf842b9c2374dbbc370ba619b5f8bd6aca7d5e2`, MD5 `a6461de103cd9e9046d53c8108a10c7a`). It was\n  unpacked from the archive Europe PMC serves at\n  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6891890/supplementaryFiles` (zip, 18,992,965 bytes, SHA-256\n  `f2626b2b234b767e6289cb8dbc6ae735b409bca5063110ec84cb1843a18985c8`, read with `experiments/read_public_page.py` on\n  8 December 2026 at 05:08 UTC; the reader's record of that request is beside the PDF). The first copy is in scratch at\n  " + SCR + ".\n  Its text was searched for licence, Creative Commons and copyright wording: the one match is \"licensed\" in a sentence\n  on trial design. Because the appendix states no terms of its own, the copy is untracked; whether it is committed is\n  for the session to put to the owner, and a script can fetch the archive again from the address above."),
("- **Peer review.** Every work cited is a journal article in a MEDLINE-indexed journal and is taken as peer reviewed on\n  that basis; no journal's review policy was read. Clementz et al. 2024 (a review in a book series) is of undetermined\n  review and is cited only beside the 2025 journal article. No preprint is cited. A congress abstract (McCutcheon 2026)\n  that the Opus notes mention is not used.",
 """- **Peer review.** **[corrected after the check, C-3: this bullet had "Every work cited is a journal article in a
  MEDLINE-indexed journal and is taken as peer reviewed on that basis; no journal's review policy was read."]**
  According to PubMed (the connector's search tool, 8 December 2026: the 62 PMIDs of this record against `medline[sb]`),
  56 of the 62 records are MEDLINE records. Those 56 are taken as peer-reviewed journal articles on that basis, with no
  journal's review policy read; that is an assumption about the journals MEDLINE indexes, not a statement read for each
  (Clementz et al. 2024, the book-series review below, is itself a MEDLINE record). Six records are not MEDLINE
  records. One is the erratum record of Drysdale et al. 2017 (PMID 28170383), whose article (PMID 27918562) is a MEDLINE
  record. The other five are in PubMed through PMC, in four journals. What was read for each journal on 8 December 2026:

  | Journal | Works here | The journal's or publisher's own statement | DOAJ's record of the journal (`editorial.review_process`) |
  |---|---|---|---|
  | Neuropsychiatric Disease and Treatment (Dove Medical Press) | Cazorla et al. 2013; Thase et al. 2026 | **read**: the journal's page, "An international, peer-reviewed journal of clinical therapeutics and pharmacology focusing on concise rapid reporting of clinical or pre-clinical studies on a range of neuropsychiatric and neurological disorders."; the publisher's page, "All manuscripts submitted to Dove Medical Press journals are subject to single-anonymous (previously referred to as single-blind) peer review." ("Updated 14 August 2026") | "Single anonymous peer review" |
  | International Journal of Bipolar Disorders (SpringerOpen) | Bourin et al. 2014 | **not read**: the journal's "about" page and Springer's journal and policy pages are disallowed by the sites' robots files (respected); the journal's older host name answered with a certificate that does not match it | "Single anonymous peer review" |
  | EClinicalMedicine (Elsevier, The Lancet) | Cooper et al. 2019 | **not read**: the guide for authors on ScienceDirect answered HTTP 403 (respected); the journal's pages on thelancet.com are disallowed by robots (respected) | "Single anonymous peer review" |
  | Biomarkers in Neuropsychiatry (Elsevier) | Clementz et al. 2025 | **not read**: the guide for authors on ScienceDirect answered HTTP 403, by both addresses (respected) | "Single anonymous peer review" |

  Limits of these readings. The pages and DOAJ's records describe each journal's process in 2026, not in the year of
  the article (DOAJ's records were created in 2009, 2013, 2018 and 2020 in the order Dove, SpringerOpen, EClinicalMedicine,
  Biomarkers). DOAJ is an index, independent of the publishers; its record is its own statement about the journal, not
  the journal's. No article's own text states that it was peer reviewed: the five articles' XML was read at Europe PMC
  and searched; three carry dates of receipt and acceptance (Thase: 30 January and 29 April 2026; Bourin: 9 June and
  20 October 2014; Cooper: 30 November 2018, revised 10 April 2019, accepted 11 April 2019), two carry none there.

  How each is treated here. *Cazorla 2013 and Thase 2026*: peer reviewed, on the journal's and publisher's own
  statements; a second source of each one's "separated from placebo" was added all the same (section 7.5). *Bourin 2014,
  Cooper 2019 and Clementz 2025*: the journal's own statement could not be read, and DOAJ's record says peer review.
  Whether an index's record settles a work's review status is not said in CLAUDE.md, so it is put to the owner (section
  11, question 13); until it is answered these three are handled as the stricter reading asks, as works whose review
  is undetermined, kept and not cited alone. What that leaves: Cooper 2019 is one of seven biology-based moderators in
  one sentence of section 7.3 that cites six other works, and nothing rests on it alone. Bourin 2014 is the only
  article for row 13 of section 8.2; the second source is the registry's posted results, under question 5; the row says
  so. Clementz 2025 is cited in one row of section 2.2 beside Clementz et al. 2024 (a review in a book series, of
  undetermined review); no independent source of known review was added for that row, the row says so, and nothing
  in sections 0.1, 1, 2.4, 4 or 5 uses it. No preprint is cited. A congress abstract (McCutcheon 2026) that the Opus
  notes mention is not used.
- **Routes for that correction.** Read with `experiments/read_public_page.py` on 8 December 2026 (06:11 to 06:20 UTC),
  saved in """ + P + """: DOAJ's API records for the four journals (`80a285481ba0e836.txt`,
  `571f92938b9957f2.txt`, `1a64320e5c8a9c22.txt`, `7150279f41394d07.txt`); the two Dove pages (`c183cb3d249f75e6.html`,
  `ddb631ffa14bf6c8.html`, the second after a redirect from `/peer_review_guidelines.php`); Europe PMC's REST service
  for the five articles' records and XML (`2689919577f3b2b6.txt`; `0d53dbe78bbdd6f1.txt` Thase 2026, CC BY-NC 4.0;
  `31c35bf65b2a4f2d.txt` Clementz 2025, CC BY-NC-ND 4.0; `b61b96820fe3155a.txt` Cooper 2019, CC BY-NC-ND 4.0;
  `788421e50cc77016.txt` Bourin 2014, CC BY 4.0; `0dc80c34071c9ea7.txt` Cazorla 2013, "an Open Access article which
  permits unrestricted noncommercial use"; each licence as its XML states it) and for the two added works' records
  (`30f4c7aa45fc8fb6.txt`). **Refused and respected**, none read by another route: by robots,
  `journalbipolardisorders.springeropen.com/about`, `link.springer.com/journal/40345` (also reached from
  `www.springer.com/journal/40345`), `link.springer.com/brands/springer/journal-policies` (reached from
  `www.springeropen.com/get-published/editorial-policies`), `www.thelancet.com/journals/eclinm/about` and
  `www.thelancet.com/pb-assets/Lancet/authors/eclinm-info-for-authors.pdf`; by HTTP 403,
  `www.sciencedirect.com/journal/eclinicalmedicine/publish/guide-for-authors`,
  `www.sciencedirect.com/journal/biomarkers-in-neuropsychiatry/publish/guide-for-authors` and
  `www.sciencedirect.com/science/journal/26661446/publish/guide-for-authors`. Not read:
  `www.journalbipolardisorders.com` (its robots file could not be requested: the certificate does not match the host).
  Four web searches came first and returned no journal's own statement. No permission request was made. No page read
  carried text addressed to an assistant; the Dove page's rule against language-model tools is addressed to its
  reviewers."""),
# ---- C-9 in 5 D and 9 ----
("verified by three routes, and the appendix states no terms of its own (section 10); sedation and parkinsonism are",
 "verified by two routes (the article XML and Crossref; the PubMed statement beside them is not independent, section\n10, C-9), and the appendix states no terms of its own (section 10); sedation and parkinsonism are"),
("CC BY 4.0, verified by three routes (and on Fable on 4 December 2026).",
 "CC BY 4.0, verified by two routes, the article XML and Crossref (and on Fable on 4 December 2026); the PubMed statement first counted as a third is not independent (section 10, C-9)."),
# ---- question 13 ----
("For the session, not the owner: the guideline CSV",
 """13. **[added after the check, C-3] Peer review of journal articles outside MEDLINE.** Three works here (Bourin et al.
    2014; Cooper et al. 2019; Clementz et al. 2025) are in journals whose own statement of peer review the reader was
    refused, by robots or by HTTP 403; DOAJ's record of each journal reads "Single anonymous peer review" (section 10).
    Does an index's record settle it? Options the sources support: (a) DOAJ's record is enough, and the three are peer
    reviewed; (b) they stay of undetermined review, kept and never cited alone, until the journal's own statement is
    read (the owner can open `journalbipolardisorders.springeropen.com/about`,
    `www.sciencedirect.com/journal/eclinicalmedicine/publish/guide-for-authors` and
    `www.sciencedirect.com/journal/biomarkers-in-neuropsychiatry/publish/guide-for-authors`); (c) a general line for
    journal articles: which of a MEDLINE record, a DOAJ record and the journal's own statement is needed. The same
    answer would say whether the standing basis for the other 56 works (a MEDLINE record, no journal's policy read) is
    enough. Until then this record treats the three as in (b).

For the session, not the owner: the guideline CSV"""),
# ---- Files ----
("No page was saved by the pass itself (abstracts read in the connector have no saved copy beyond the batches above), so\nthis record has no `_pages` folder of its own; the pages of the recheck are beside the recheck record.",
 "No page was saved by the pass itself (abstracts read in the connector have no saved copy beyond the batches above); the\npages of the recheck are beside the recheck record. **[corrected after the check, C-8 and C-3: this paragraph said the\nrecord has no `_pages` folder]** " + P + " now holds the pages read for the\ncorrections of section 0.5: the Huhn 2019 appendix (`huhn2019_appendix_mmc1.pdf`, 17 MB, with the reader's record of\nthe archive it came from; its own terms are unstated, so whether it is committed is for the session to put to the\nowner), DOAJ's four journal records, the two Dove pages, and the Europe PMC records and XML of the five works outside\nMEDLINE and of the two works added. Each page has the reader's `.json` beside it with its address, time and SHA-256.\nThe scripts of the corrections are in `treatment_data_precedent_and_sufficiency_2026-12-07/fix/`."),
]
