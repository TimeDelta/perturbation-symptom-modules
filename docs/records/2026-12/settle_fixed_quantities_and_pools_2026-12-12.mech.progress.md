# Mechanical check, round 1: settle_fixed_quantities_and_pools_2026-12-12 (progress log)

Opus, 12 December 2026. Under CLAUDE.md "Models", item (3): (a) each cited work exists, (b) each quotation is word for
word in its saved source or a second rendering, (c) each line, section, page, table or file reference points where it
says. Support is not judged. Report: `settle_fixed_quantities_and_pools_2026-12-12.mech.md`.

## Log

- Step 0: log opened. Record is 112,725 bytes; beside it a `.progress.md` and two check scripts with their outputs
  (`_checks.py`/`.txt`, `_checks_rest.py`/`.txt`). Next: read the record.
- Step 1: record read in full (1,132 lines; sections 0 to 8; works table of 71 rows at lines 1051 to 1123). Saved-page
  folders found at `<scratchpad>/fable_queue_1212/SETTLE-FIXED_pages/` (A, 51 pages plus connector files) and
  `SETTLE-FIXED-REST_pages/` (B, 15 pages); tools folder `SETTLE-FIXED_tools/` with `epmc_manifest.tsv`. Next: read
  the page metadata format and build the list of quotations.
- Step 2 (check a, existence). Works table parsed: 71 rows (39 with PMCID, all 71 with DOI). PubMed connector
  `convert_article_ids` on all 71 PMIDs (15:31 UTC by its clock): the 39 PMC-held rows return the table's PMCID and DOI
  (case-insensitive); the other 32 return the PMID alone, as the converter does for works outside PMC. Europe PMC REST,
  one batched lite query of all 71 PMIDs through `experiments/read_public_page.py` (20:31:42Z, 200, saved
  `<scratchpad>/mech_settle_fixed_1212/pages/105e02f8405bc355.txt`, SHA-256 105e02f8405bc355...): hitCount 71; every
  row's PMID, PMCID, DOI, year, first author and journal abbreviation match. Result: all 71 works exist; no identifier
  discrepancy. Next: check each "copy read" pointer (hash prefixes, batch files, inline file) against the saved pages.
- Step 3 (check c, copy pointers). Every A:/B: hash prefix in the works table names a page that exists in the folder
  named and whose Europe PMC record (or full-text XML) carries the row's PMID/PMCID; every saved page's SHA-256 matches
  its `.json` and its file-name prefix (0 mismatches in A and B); `pubmed_connector_metadata_batch1.json` and
  `batch2.json` match their meta SHA-256 and hold the PMIDs cited as A:batch1/A:batch2. Script:
  `<scratchpad>/mech_settle_fixed_1212/tools/check_copies.py`. Next: map the 173 quoted spans to their sources.
- Step 4 (check b, quotations). 173 double-quoted spans extracted; 20 are not quotations (single words, the
  record's own labels, gene-rule operators "and"/"or", the compartment code "e", sub-spans of a longer quotation), 153
  compared by `<scratchpad>/mech_settle_fixed_1212/tools/compare_quotes.py` (whitespace-normalised substring; ellipses
  and the two editorial brackets split into ordered segments; no source text printed). 144 match with whitespace
  alone in a source the record names. Second renderings fetched through the reader: Zhou and Danbolt 2013 full text
  (Europe PMC `PMC3822327/fullTextXML`, 20:33:58Z, `pages/4db32663fb7c0129.txt`), Attwell and Laughlin 2001 core
  record (20:34:51Z, `pages/3e6aa29271537a2e.txt`), Gutknecht et al. 2012 full text (`PMC3422228/fullTextXML`,
  20:39:20Z, `pages/ce4d9b85bef5900b.txt`). Diagnosed (booleans only):
  - 143 Gutknecht: not in the connector copy the table names (that copy lacks "21.8" and "reached significance"
    entirely); word for word in Europe PMC's full text. Non-blocking: name the rendering that holds it.
  - 23 Dreyfus: both renderings write the ion as "Ca(2+)"; the record writes "Ca2+". Non-blocking.
  - 61 Wilson and Kawaguchi: "-71 to -40 mV" is in the abstract, "from" before it is not. Non-blocking.
  - 84 Gu: the source has "μM" where the record has "uM". Non-blocking.
  - 69: the analysis reads "single-site, so that an edge ..."; the record drops "that". Non-blocking.
  - 125: `docs/preregistration.md` line 1675 reads `w_k(n)`; the record has `w(n)`. Non-blocking.
  - 148 "a 59% decrease in EAAT2 protein": in Zhou and Danbolt 2013 (full text and the inline file), not in Tanaka
    et al. 1997's abstract, though the cell reads as if Tanaka's. Both are cited in the cell. Non-blocking.
  - 45, 63: match once the code comment's `#` line markers are removed (comment wrapped over lines). Fine.
  - 160: match as a plain-text rendering (en dash and subscript K_m); exact in the pass's inline file. Fine.
  Next: check the repository references (items, rows, rows of the 37e check, code lines, check-script blocks).
- Step 5 (correction to step 4). Quote 125 is word for word in `linear_response_encoder.py` line 344 (the
  `"limiting_step"` comment), which the record's sentence names ("read from the code and the registration"): not a
  finding. Quote 152, "five reactions each at 2 percent of capacity pass about 2 percent of the flux", called "the
  owner's" at record line 839: its only occurrence in any tracked file is the same comment (line 342), unattributed;
  item 20 (prereg 1671-1672) holds the owner's own words of 13 October. BLOCKING (misattribution to the owner).
- Step 6 (check c, references). Held: every registration quotation is in the item named (29 at 2488; 37i 3283; 37j
  3313; 37f 3139/3144/3149/3156-3157 with parts (3), (5), (6) where cited; 37g 3172-3180; 37e 3099; 22a 1749/1759;
  42 (1) at 4165); decision rows 9.112 (232), 9.113 (233), 9.167 (277), 9.168 (278) hold their quotations; 4.2, 9.81,
  9.118, 9.136, 9.155, 9.157, 9.170, 9.97 exist with the content cited; -24.5 mV and "35% of the Na+ answer" are in
  9.112. Study sheet case 5 (line 371) and case 2 (line 368). Analysis: section 4 at line 708 with 28 items; Q3 717,
  Q7 724, Q8 727, Q9 728, Q11 731, Q20 747; ids N5, C18, S23, O3, O5, O13, O14, A1-A12, B1, B3, B7, C5, C6 exist;
  figures -0.900/-0.818 (187), S23 +0.60/-0.60 (233), series 0.25 and parallel 0.8/0.4 (235-237), A5's 90/10 (243).
  37e check: rows 14-17, 21-23, 24-25 as cited; row 19 is 0.42 with 0.47 as the check's interpolation (non-blocking);
  section 2.4's "rows 1 to 8 and 26 to 29" omits row 37, which holds the 1.1 (non-blocking). Pool-sensitivity record:
  matrix at lines 30-32 (section 1), anchors at 208-221. DEPL: D4 is section 5, `NEURON_MAM01442e` at 392, graph H
  named at 15-16. Code: `run_main_model.py:412` pool nodes; `EXTRACELLULAR_COMPARTMENT = "e"`; `share_extracellular_pool`
  at encoder 1927 with `.mean(dim=2, keepdim=True)` at 1931 (the record writes `.mean(dim=2)`, non-blocking); 17
  classes + 2 = 19; tagger quantile 0.995 and `NEURON_` prefix; constants of `membrane_potential.py` (0.0995, 0.0035,
  0.833 at 88; 0.636, 0.182 at 120; 1.7 uS/cm2 at 102; `passive_resting_potential_millivolts` at 125). Graph H: 36,896
  nodes, 261,059 edges, head 4c764622 a commit of this repository; every named identifier and gene node present;
  degrees 149, 162, 250, 140 and the TPH gene rule as stated; quotes 77 and 82 (reaction names) match H. Check
  scripts: both rerun to output identical to the saved `.txt`; blocks F1-F8 present; every block figure found
  (rounded where the record rounds). Works table Sections column right for all 71 rows; every author-year citation
  in the text is in the table or the "cited through the repository" list. Pass log: step 15 names Attwell and Harris;
  Jones 1998 full-text 500s are 4 + 3 tries, 19:52-19:57Z. Inline-quotes file lacks Attwell's two sentences and
  Zhou's EAAT4/5 sentence (non-blocking). Next: write the report.
- Step 7. Report written (`settle_fixed_quantities_and_pools_2026-12-12.mech.md`): 1 blocking (B1, line 839, a code
  comment's sentence attributed to the owner), 10 non-blocking (N1-N10). Corrections made to the report before closing:
  tally (153 word for word, 4 differing, 1 misattributed, of 158; line 932 counted within the 144), record line 491 for
  -24.5 mV, name list at tagger lines 48-62, 65 saved pages (50 A, 15 B). Done; nothing else edited.
