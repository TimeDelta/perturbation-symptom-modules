# Progress log: corrections to ph_optimum_isozymes_and_brenda_2026-12-07.md after its check (8 December 2026)

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.

- Step 0 (8 Dec 2026). Copied the record, its .bib, .check.md, .progress.md and the three sibling .bib files
  (compartment_tracking, predictors, identifiability_controls) as they stood to
  scratchpad `fable_queue_1208/S5-B_round2_prefix/` before any edit. Next: read the check report.
- Step 1 (07:00 UTC). Read the check report whole (B1 to B10, verdict "Holds with corrections"), the record whole (758
  lines), and the fix logs of the two sibling records (compartment_tracking: its .bib unchanged by its fix step;
  identifiability_controls: two notes of its .bib changed at 06:59 UTC, before my prefix copy). `git fetch`:
  `origin/main` is `5a6cd996`. Rows 9.135 and 9.165 there saved to scratch `fable_queue_1208/S5-B_row9135.txt` (5,173
  bytes) and `S5-B_row9165.txt`, both read whole. The record does not mention the held-out draw, 9.165 or 9.166, so
  9.165 needs no note. B1 stands: row 9.135 carries the 7 December rulings ("curate per protein"; "i prefer different
  species option as first fallback with jointly learned optimum and width across all compartments where that isn't
  available"; "i meant per protein"; "starting value: mean pH across compartments in which it appears"; "sourced
  localization is fine"; "3 yes"; "4 wait for the curation pass"; "Each localisation is checked against a second
  independent source, as every hand-curated value is").
- Step 2 (B2, measured 8 December 2026 on `data/brenda/brenda_2026_1_human_regulation_subset.json.gz`, last changed
  in `e2c503c2`, BRENDA release 2026.1; my own script, inline). Protein entries: 5,041 over six organism strings
  (4,998 "Homo sapiens", 37 "no activity in Homo sapiens", 2 "Homo sapiens neanderthalensis", 2 "Homo sapiens subsp.
  'Denisova'", 1 "Saccharomyces cerevisiae /Homo sapiens", 1 "no ClpB activity in Homo sapiens"). All 5,041: 3,408
  with an accession, 1,633 without; 1,615 EC entries hold an accession-less entry; 619 hold more than one distinct
  accession. The 4,998 exact: 3,407 / 1,591; 1,586 EC entries; 618. Regulation records over the six fields: 84,060
  name only accession-less entries, 65,066 at least one with an accession, 1,364 of those both kinds. Every number of
  B2 reproduces. B2 is real. Next: B3 (Jenkins sentences in the saved full text).
- Step 3 (B3). The saved connector full text of Jenkins, Canals and Hannun 2009 (scratch
  `ph_optimum_1207/pages_verify_A/PMC3488588_connector_fulltext.txt`, 51,584 bytes) holds both sentences of section
  1.1 word for word, consecutive, with "(K_m_)" and "(V_max_)" and the reference marker "[65]" after the first. The
  fix step of record A also saved the PMC page (`fable_queue_1208/S5-A_fix_pages/396e293f355904a0.html`, "Author
  manuscript"). B3 is real.
- Step 4 (B4). The check's saved Europe PMC answer (scratch `fable_queue_1208/S5_work/pages_B/212c01c581169abf.txt`,
  read 2026-12-08T05:17:11Z) gives PMC40179 = PMID 8552676, Van Hove, Yang, Wu, Brady, Chen 1996, Proc Natl Acad Sci
  U S A; PMC2838321 = PMID 20089856, Sun et al. 2010, J Biol Chem. My own read of both PubMed records (connector,
  07:02 UTC): PMID 8552676 has pmc PMC40179, PNAS 93(1):65-70, doi 10.1073/pnas.93.1.65, and its abstract says of the
  recombinant precursor "This enzyme has a pH optimum similar to that of the mature form" (no value); PMID 20089856
  has pmc PMC2838321, J Biol Chem 285(12):8995-9007, doi 10.1074/jbc.M109.069203 (ACER2), which is the PubMed id
  UniProt cites for ACER2's optimum in section 1.2. B4 is real.
- Step 5 (B7, sources). The four drafts compared field by field (script `fable_queue_1208/S5-B_fix_work/bibparse.py`):
  A 30 entries, B 42, C 27, E (identifiability) 20. Keys shared and differing beyond the note: the eleven the check
  names (butor1995colocalization, chan2009evidence, gado2025machine, jenkins2009roles, loell2018marginal,
  schissel1998secretory, sinharoy2026predicting, talley2010ph, yoon2021selective, yoon2022cathepsin,
  zaretckii2024approaching). Three more keys are shared and differ in the note only (golyshina2006ph and
  qiu2026response in A and C; luzia2022ph in A and E); not among the eleven, left as they are. No key of the eleven is
  in E's draft.
  PubMed records of the ten PubMed works read through the connector at about 07:02 UTC, 8 December 2026; the fields
  transcribed to `ph_optimum_isozymes_and_brenda_2026-12-07_pages/fix_step/pubmed_records_as_read_2026-12-08.json`
  (the connector saves nothing). Europe PMC records (REST search, `EXT_ID:<pmid> AND SRC:MED`, resultType core)
  read with `experiments/read_public_page.py` into the same folder, 07:02 to 07:06 UTC: nine read; PMID 19385042
  timed out once (transient), to be repeated.
  Form of `docs/references.bib` at `origin/main` (`5a6cd996`), measured by script on its 1,155 entries with a pmid:
  journal names with capitalised words 847, all lower case after the first word 46, mixed 38; "Pt" kept in `number`
  32, in `volume` 5; every one of the 38 titles with "pH" writes it "{pH}"; 194 entries carry a `pmcid`; author
  fields with LaTeX accents 163 lines, with Unicode letters 26.
  Next: repeat the Jenkins Europe PMC request; Crossref and OpenAlex for Gado et al.; then compare and settle.
- Step 6 (B7, comparison; 07:07 to 07:08 UTC). Europe PMC record of PMID 19385042 read on the repeat (saved
  `fix_step/e7d8aa0a3c0d6cee.txt`). Crossref record of 10.1038/s42256-025-01026-6 (saved `fix_step/c23a0d9c2392f180.txt`,
  the same SHA-256 as the check's copy of 7 December) and OpenAlex W4409952824 (saved `fix_step/00a94118f2d2f098.txt`).
  Compared by script: for all ten PubMed works the title, journal, volume, issue, year, DOI, PMCID and authors of
  PubMed and Europe PMC are the same strings; the only differences are PubMed's short page ends (2213-9, 836-46,
  2738-46, 2699-706). Both print Butor's volume as "108 ( Pt 6)" with no issue; both print the three ACS titles
  (SinhaRoy, Yoon 2021, Yoon 2022, Zaretckii: four) with capitalised words, journals in lower case, initials without
  full stops, and "Clauß", "Künze". PMCIDs: Chan PMC2770037, Jenkins PMC3488588, Loell PMC6243250, SinhaRoy
  PMC13508779, Talley PMC2911520, Yoon 2021 PMC9104225, Yoon 2022 PMC9454093, Zaretckii PMC11421216; Butor and
  Schissel have none. Gado: Crossref and OpenAlex agree (Nature Machine Intelligence 7(5):716-729, 29 April 2025,
  journal-article; Crossref relation has-preprint; neither holds an abstract; OpenAlex spells "Debora Susan Marks"
  and "Nicholas Paul Gauthier"). So no draft holds an error of fact for any of the eleven; they differ in form.
  The entries of commit `8ad304c` (the convention CLAUDE.md names) write journals with capitalised words, titles in
  sentence case with braces round capitals to keep, a full stop after each initial, LaTeX accents; that is draft B's
  form. Settled form: that one, with the `pmcid` PubMed gives (drafts A and C) and the three notes merged.
- Step 7 (B5, B8; 07:07 to 07:11 UTC).
  - `loell2018marginal`: Europe PMC `.../PMC6243250/fullTextXML` HTTP 500 at 07:07:47 and 07:11:01 UTC (transient);
    PubMed connector full-text tool for PMC6243250: "PMC sent no full text for PMC6243250" (abstract returned; it
    holds the abstract sentence of the bib note). Table of compartment pH still unconfirmed.
  - `kornhuber2015secretory`: `https://doi.org/10.1515/hsz-2015-0109` -> www.degruyter.com -> www.degruyterbrill.com,
    HTTP 202, 2,019 bytes, no article, at 07:08:08 and 07:11:30 UTC. Not read; not pursued by another route.
  - Licence sentences (B8) found in the saved XML by my own search: PMC5062611 (`ph_optimum_1207/pages/5f3b0a577f65c89a.txt`)
    and PMC4961792 (`pages/67c3df90a4530612.txt`): "This work is licensed under a Creative Commons Attribution 4.0
    International License."; PMC5653652 (`pages/1b2d257a4afa73e5.txt`): "Open Access This article is licensed under
    a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution
    and reproduction in any medium or format, as long as you give appropriate credit ...". Also, for the merged bib
    notes: PMC2770037 (Chan and Warwicker; `pages_verify_A/8e3fccf35b9dac57.txt`): "This is an Open Access article
    distributed under the terms of the Creative Commons Attribution License
    (http://creativecommons.org/licenses/by/2.0), which permits unrestricted use, distribution, and reproduction in
    any medium, provided the original work is properly cited."; PMC9454093 (Yoon 2022;
    `pages_verify_A/4f705330b860b1da.txt`): "Permits the broadest form of re-use including for commercial purposes,
    provided that author attribution and integrity are maintained (https://creativecommons.org/licenses/by/4.0/)."
  - `escoffier2026wildkcat`: Europe PMC full-text XML of PMC13450424 READ at 07:10:31 UTC (saved
    `fix_step/a17967ac10c9e9b4.txt`, 58,969 bytes); licence sentence and the three quotations checked in it (next
    step). `zaretckii2024approaching`: XML of PMC11421216 timed out at 07:09:27 UTC (transient), repeated.
- Step 8 (B8, B5; 07:10 to 07:15 UTC).
  - `escoffier2026wildkcat`, XML of PMC13450424 (saved `fix_step/a17967ac10c9e9b4.txt`): licence element "This is an
    Open Access article distributed under the terms of the Creative Commons Attribution License
    (https://creativecommons.org/licenses/by/4.0/), which permits unrestricted reuse, distribution, and reproduction
    in any medium, provided the original work is properly cited."; copyright "© The Author(s) 2026. Published by
    Oxford University Press." The record's three quotations are in it word for word (the XML writes "kcat" with the
    subscript as markup; the connector's copy writes "k_cat_"). So B8's "unverified as prose" for this work is now
    verified. No text addressed to an AI assistant (the one match of "language model" is the paper's own subject).
  - `zaretckii2024approaching`, XML of PMC11421216 read on the repeat at 07:11:57 UTC (saved
    `fix_step/69699124f63a983f.txt`, 104,971 bytes): licence element "Permits the broadest form of re-use including
    for commercial purposes, provided that author attribution and integrity are maintained
    (https://creativecommons.org/licenses/by/4.0/)."; copyright "© 2024 The Authors. Published by American Chemical
    Society". The record's fragments are in it ("the mean absolute error of ∼0.7", "a naive model that predicts 7.3
    pH (the median value) for any protein sequence", "5586 (56%) out of 10 031", "from 0.7 to 1.4", "proteins with the
    UniProt identifiers", "in rare cases, the UniProt accession identifier" with the reference marker as a
    superscript 30). So B8's "not read as a sentence" for this work is now read.
  - `loell2018marginal`: third request of `.../PMC6243250/fullTextXML` timed out at 07:15:16 UTC (transient). With the
    check's two, five requests on 8 December, none read. Unconfirmed, as B5 says.
- Step 9 (B7, written). The eleven settled entries are in scratch `fable_queue_1208/S5-B_fix_work/settled_entries.bib`
  and were written by script (each key asserted to occur once; each file asserted unchanged since the prefix copy;
  entry count, key order and brace balance asserted after) into: `ph_optimum_compartment_tracking_2026-12-07.bib` (10
  keys: all but sinharoy2026predicting), `ph_optimum_isozymes_and_brenda_2026-12-07.bib` (11),
  `ph_optimum_predictors_2026-12-07.bib` (6: butor, chan, gado, sinharoy, talley, zaretckii).
  `ph_optimum_identifiability_controls_2026-12-07.bib` holds none of the eleven and is untouched. A dated comment
  block was added at the head of each of the three drafts. Every other entry of the three files is byte for byte as
  it was. Next: the record's edits (B1 to B8), then the corrections section.
- Step 10 (B6, B5; 07:17 UTC).
  - Guide for authors of *Advances in Biological Regulation*, one request at each host through
    `experiments/read_public_page.py`: `https://www.sciencedirect.com/journal/advances-in-biological-regulation/publish/guide-for-authors`
    HTTP 403 (the reader: "the site answered with a refusal or a check that the visitor is human") at 07:17:39 UTC;
    `https://www.elsevier.com/journals/advances-in-biological-regulation/2212-4926/guide-for-authors` redirected to
    `https://www.sciencedirect.com/science/journal/22124926/publish/guide-for-authors`, refused the same way, at
    07:17:43 UTC. Refusals, respected; no other route tried. The check's log names the two hosts and not its exact
    addresses. B6 stands: review status of `coant2017ceramidases` and `monti2010sialidases` undetermined.
  - `brown1970asparaginase`: Europe PMC search by DOI, hitCount 0 (saved `fix_step/19d7050ecb25e4d8.txt`); Crossref
    record (saved `fix_step/34896c0d93b66ddb.txt`): International Journal of Biochemistry 1(3):357-360, 1970, no
    abstract. With OpenAlex (the check, no abstract) and the publisher's refusal of 7 December, no route to the
    abstract is left open to the reader. Unconfirmed, as B5 says.
  Next: apply the record's edits by anchored replacement (script `fable_queue_1208/S5-B_fix_work/apply_record.py`).
- Step 11 (07:18 UTC). Applied 22 uniquely-anchored replacements to the record (script
  `fable_queue_1208/S5-B_fix_work/apply_record.py`, each anchor asserted to occur once): the dated paragraph under
  Status quoting row 9.135 at `5a6cd996` (B1 a); the saved-pages and bibliography sentences (B7); notes in 0.1, 0.2
  point 4, 1.3, 4.3 (two options), 4.4 item 1; the five marks of 4.5 (B1 c), each quoting the row; 2.1's counts
  (B2); 1.1's Jenkins source note and last sentence (B3); section 5 (rows of Jenkins, Escoffier, Zaretckii, Brown;
  a paragraph on the requests of 8 December); section 6 items 3 (B4, B3), 9 (B3, B5), 10 (B6), 11, new item 12 (B8).
  Lines 758 -> 890.
- Step 12 (07:19 UTC). Appended section 7, "Corrections after the check (8 December 2026)": 7.1 the table B1 to B10,
  7.2 the eleven keys and what changed in each draft, 7.3 what stays unconfirmed, 7.4 the check's two questions for
  the owner, carried unanswered. Six paragraphs or list items holding a line over 120 characters were rewrapped by
  script, words asserted unchanged (so the saved-pages paragraph and the 1.1 bullet show as rewrapped in a line
  diff). Word-level diff against the prefix copy: 33 removed runs, each one of the intended replacements.
- Step 13 (07:21 UTC). Three lines added under the check report (B7's form not followed, with the evidence; B1 (c)
  question 2's inference not carried; B8's two licences now read). Quotation search over the eleven settled notes:
  every quotation is in a source read on 8 December 2026 (Europe PMC records and XML under `fix_step/`, the saved
  Jenkins full text, the saved XML of Chan and Yoon 2022) or is carried word for word from a prior draft and marked
  "not re-read on 8 December 2026". Diff of companion files against the prefix copies: the three drafts changed only
  in the settled entries and the dated head comment; the identifiability draft and the record's own `.progress.md`
  are byte-identical. The excluded word for a therapeutic compound appears in no added line.
- DONE. Files written: the record (edited in place, section 7 added); `ph_optimum_isozymes_and_brenda_2026-12-07.bib`,
  `ph_optimum_compartment_tracking_2026-12-07.bib`, `ph_optimum_predictors_2026-12-07.bib` (settled entries);
  `ph_optimum_isozymes_and_brenda_2026-12-07_pages/fix_step/` (33 files, 408 KB: Europe PMC, Crossref and OpenAlex
  records, two CC BY full-text XML files, the reader's records, my transcription of the PubMed fields); the lines
  under the check report; this log. Nothing committed; `docs/open_decisions.md`, `docs/references.bib`, `configs/`,
  code and the study sheet untouched.
  Unanswered permission requests: none (the fetch tool was not used). Text addressed to an AI assistant: none met.
  Refusals met and respected: `www.sciencedirect.com` (guide for authors, HTTP 403, two addresses). Not served:
  `www.degruyterbrill.com` (HTTP 202 without the article, twice). Transient and unread at the end: Europe PMC
  `fullTextXML` for PMC6243250 (500, 500, timeout).
  For the session: (1) the Status paragraph of `ph_optimum_predictors_2026-12-07.md` ("the entry kept at merging is
  the one in this draft") and section 10, F7, of `ph_optimum_compartment_tracking_2026-12-07.md` ("The `.bib` beside
  this record is not changed") were true when written and are dated by the settled entries; not mine to edit.
  (2) golyshina2006ph, qiu2026response, luzia2022ph still have two notes each to merge at landing. (3) The new
  `_pages` folder is not registered anywhere; whether it is committed with the record is the session's. (4) The
  check's two questions for the owner (record, 7.4) are not yet put. (5) These edits have had no independent check.

## Round 2: fix after the recheck of 8 December 2026 (findings R1 to R6)

- Model check: the system prompt of this pass states Fable 5.2 (`claude-fable-5-2`). Proceeding.
- Step R2-1 (08:09 UTC, 8 December 2026). Read the recheck report (`ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`), this log's
  round 1 and the record's line count (992). The folder `fable_queue_1208/S5-B_round2_prefix/` already held the
  copies taken before the first fix (the ones the recheck diffed against); so as not to lose them they were copied
  to `S5-B_round2_prefix/before_first_fix_as_found/`, and the record and its companion files as they stand before
  this round (record, three sibling drafts and this record's draft, check, recheck, logs, the `_pages` folder)
  were copied to `S5-B_round2_prefix/round2/`. The top-level files of the folder are untouched.
  Next: re-check R1 against every log of the record and the recheck's saved pages.
- Step R2-2 (08:09 to 08:13 UTC). R1 re-checked. `grep` for the article's DOI, its PII and the publisher's hosts
  over this record's five logs and the S5 session log: before the recheck, no request of the article page of Brown,
  Chattopadhyay and Matthews 1970 by any step; the only `www.sciencedirect.com` requests of this record are the two
  guide-for-authors addresses of 8 December. R1 is right. The recheck's saved reader record
  (`fable_queue_1208/S5-B_recheck_work/pages/855776d6014f42ce.html.json`) shows the DOI at 07:53:12 UTC leading to
  `https://linkinghub.elsevier.com/retrieve/pii/0020711X70900807` (HTTP 200, 2,664 bytes). My own request with
  `experiments/read_public_page.py` of `https://www.sciencedirect.com/science/article/pii/0020711X70900807` at
  08:09:29 UTC, 8 December 2026: HTTP 403, "the site answered with a refusal or a check that the visitor is human
  (HTTP 403)", nothing saved. A refusal, respected; not requested again, no other route to the page tried.
- Step R2-3. R3 and R4 re-checked with my own requests (reader output kept in scratch
  `fable_queue_1208/S5-B_fix2_work/reader_output.log`, pages in `S5-B_fix2_work/pages/`):
  - Europe PMC search by DOI for Brown et al. 1970: timed out at 08:09:33 and 08:11:30 UTC (transient, unread).
    The fix step's saved copy (`fix_step/19d7050ecb25e4d8.txt`) and the recheck's title search
    (`S5-B_recheck_work/pages/2c8d401f9f9616e1.txt`) are read in the next step instead.
  - Europe PMC search TITLE:"asparaginase" AND PUB_YEAR:1970 AND JOURNAL:"International Journal of Biochemistry",
    08:12:35 UTC: HTTP 200, 257 bytes, saved `S5-B_fix2_work/pages/5b5dfc7f7006d3dc.txt` (content read next step).
  - Europe PMC `fullTextXML` for PMC6243250: HTTP 500 at 08:10:38 and 08:12:42 UTC (transient; unread).
  - `https://doi.org/10.1515/hsz-2015-0109` at 08:10:54 UTC: redirected to `www.degruyterbrill.com` (outcome line
    cut in my capture; requested once more, pending).
  Next: read the saved search answers, then the bibliography counts of R2.
- Step R2-4 (08:13 to 08:20 UTC). Remaining requests and R2, R3, R6 re-checked.
  - `https://doi.org/10.1515/hsz-2015-0109` at 08:13:05 UTC: `www.degruyter.com` -> `www.degruyterbrill.com`, HTTP
    202, 2,019 bytes, not read (the same at 08:10:54 UTC). Seven such answers on 8 December: two for the check, two
    for the first fix step, one for the recheck, two for this step.
  - Europe PMC `fullTextXML` for PMC6243250 on 8 December, all steps: HTTP 500 seven times and one timeout (check 2;
    first fix step 500, 500, timeout; recheck 500 at 07:53:42; this step 500 at 08:10:38 and 08:12:42). Not read.
  - R3: the fix step's saved Europe PMC DOI search (`fix_step/19d7050ecb25e4d8.txt`) reads `"hitCount":0`; the
    recheck's title search (`S5-B_recheck_work/pages/2c8d401f9f9616e1.txt`, TITLE:"asparaginase activity in several
    mammalian species") reads `"hitCount":0`; my own search by title word, year and journal
    (`S5-B_fix2_work/pages/5b5dfc7f7006d3dc.txt`) reads `"hitCount":0`. Europe PMC holds no record. R3 is right.
  - R2: `docs/references.bib` at `5a6cd996` (= `origin/main` after `git fetch`, compared byte for byte) counted with
    my own script, saved as scratch `fable_queue_1208/S5-B_fix2_work/count_bib.py` (the file copied beside it as
    `references_5a6cd996.bib`): 1,445 entries; 1,121 with a `pmid` field (1,164 contain the string); 38 titles with
    "pH", all "{pH}" (37 among the 1,121); "Pt" in `number` 32, in `volume` 6 (the sixth "113 Pt 21"). Journal
    names among the 1,121, small words skipped: 867 of two or more words with every word capitalised, 175 of one
    word, 63 in PubMed's lower-case form (first word capitalised only), 15 mixed, 1 entry with no journal. The
    recheck's script gave 859 / 47 and the first fix step's unsaved one 847 / 46; the split depends on the small
    words skipped and on how one-word and mixed names are classed. R2 is right: 1,155 and 5 do not reproduce.
  - R6: `fix_step/` holds 33 files; ten Europe PMC core records carry `abstractText`. Europe PMC's `license` field
    in them: "cc by" for Chan, Yoon 2022, SinhaRoy, Zaretckii and Schissel, "cc by-nc-nd" for Yoon 2021, none for
    Butor, Loell, Talley, Jenkins. A field is not a licence sentence read as prose, so the recheck's statement
    stands for the works whose sentence was not read. Nothing to edit in the record; for the session.
  - R5: true, the recheck is that check.
  Next: apply the edits by uniquely-anchored replacement (script `fable_queue_1208/S5-B_fix2_work/apply_round2.py`).
- Step R2-5 (08:20 to 08:30 UTC). Edits applied by uniquely-anchored replacement, each anchor asserted to occur once
  (scripts `fable_queue_1208/S5-B_fix2_work/apply_round2.py` and two short inline ones):
  - R1: section 6 item 9 (Brown bullet, with a dated note of the old wording); section 5 (paragraph of 8 December,
    "Also refused, and respected"; the row of `brown1970asparaginase`); the saved-pages paragraph under Status; one
    sentence in the note of `brown1970asparaginase` in `ph_optimum_isozymes_and_brenda_2026-12-07.bib` (braces 524 /
    524; no other entry touched; the key is in no sibling draft).
  - R2: section 7.2's counts; a dated line under the check report (`.check.md`) correcting the same counts.
  - R3: the row of section 5. R4: section 5's paragraph and the Kornhuber and Loell bullets of item 9.
  - R5: dated clause in 7.3 item 6. R6: no edit; reported in 7.5 for the session.
  - New section 7.5, "After the recheck (round 2, 8 December 2026)", inside section 7 "Corrections after the check
    (8 December 2026)": a table R1 to R6 (finding, what was re-read, correction) and what stays unconfirmed.
  Checks: word diff against `S5-B_round2_prefix/round2/`: 20 removed runs, each inside one of the intended
  replacements; two paragraphs' lines rewrapped with words unchanged; no new line over 120 characters outside tables
  (the seven long lines were there before); the excluded word for a therapeutic compound is in no added line; the
  three sibling drafts, the recheck report and the record's first log are byte-identical to the prefix copies.
  Record: 992 -> 1,056 lines. No finding disputed, so no line added under the recheck report.
- DONE (round 2). Files written: the record; `ph_optimum_isozymes_and_brenda_2026-12-07.bib` (one note);
  `ph_optimum_isozymes_and_brenda_2026-12-07.check.md` (one dated line); this log. Nothing committed;
  `docs/open_decisions.md`, `docs/references.bib`, `configs/`, code and the study sheet untouched.
  Unanswered permission requests: none (the fetch tool was not used). Text addressed to an AI assistant: none met.
  Refusal met and respected: `https://www.sciencedirect.com/science/article/pii/0020711X70900807`, HTTP 403 at
  08:09:29 UTC. Not served: `www.degruyterbrill.com` (HTTP 202, twice). Transient and unread at the end: Europe PMC
  `fullTextXML` for PMC6243250 (HTTP 500 twice); Europe PMC search by the DOI of Brown et al. 1970 (timeout twice;
  the earlier step's saved answer, hitCount 0, is held).
  For the session: (1) R6, whether `fix_step/` is committed and registered, with or without the ten Europe PMC
  records that carry abstracts; (2) the first fix step's returned summary and its log line date the Brown refusal 7
  December, which is wrong (8 December, first by the recheck); (3) Loell's XML to be requested again on a later
  day; (4) the two questions of section 7.4 are not yet put to the owner; (5) the edits of this round have had no
  independent check; (6) scratch `S5-B_round2_prefix/` now holds three sets: its top level and
  `before_first_fix_as_found/` (before the first fix) and `round2/` (before this round).
