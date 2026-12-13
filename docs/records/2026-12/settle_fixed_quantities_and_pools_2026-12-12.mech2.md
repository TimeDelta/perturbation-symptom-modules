Model self-report: claude-opus-5-5 (Opus 5.5)

# Mechanical check, round 2: `settle_fixed_quantities_and_pools_2026-12-12.md` (12 December 2026)

Opus work under CLAUDE.md, "Models", item (3). This round checked the record as it stands after the fix pass
(uncommitted in the worktree `fable-queue-1212`, last written 21:11 UTC, 1,284 lines). It checked three things and
nothing else:

- (a) each cited work exists;
- (b) each quotation is word for word in its saved source, or in a second rendering of it;
- (c) each line, section, page, table or file reference points where it says. That covers this worktree, the passes'
  saved pages (folders A, B and C) and scratch graph H.

Whether a source supports what it is cited for is the substance check. That runs on Fable and is not judged here.

This report and its progress log (`settle_fixed_quantities_and_pools_2026-12-12.mech2.progress.md`) are the only files
written in the repository. Scratch work is in `<scratchpad>/fable_queue_1212/MECH2-SETTLE-FIXED_tools/` and
`MECH2-SETTLE-FIXED_pages/`. Quotations were compared by script. No source text was printed to the transcript, only
match results and true-or-false probes.

**Result: nothing blocking. There are twelve non-blocking findings: ten from round 1 that the fix pass left as they
were (its brief covered only the blocking findings), and two new ones.**

- **(a)** All 73 works in the works table exist, and every identifier agrees on two routes. That includes the two
  works the fix added, Férézou et al. 2002 and Puig and Gulledge 2011.
- **(b)** Of the 181 quotations compared by script, 177 are word for word in a source the record names, or in a
  second rendering of it. Four differ by a word, a sign or a symbol, as in round 1. All 23 quotations that are new or
  changed since round 1 are word for word.
  - The corrected attribution (round 1's B1) is word for word in the encoder, at the line the record gives.
  - The nine quotations of the record's own first wording are all in the pre-fix text at HEAD `7aef307d`.
- **(c)** Every reference the fix added points where it says. One sentence of section 7 describes the record itself
  inaccurately (N11).

## 1. Summary

**Blocking: none.**

**Non-blocking.** N1 to N10 are round 1's findings, re-read against the current text and given at today's line
numbers. N11 and N12 are new.

- **N1. Line 904 (Gutknecht et al. 2012), works-table row 1227 and section 7 line 1152: the copy named does not hold
  the quotation.**
  - The quotation begins "was reduced to a much lesser extent". It is not in the copy the row names
    (`A:pubmed_connector_fulltext_PMC3422228.json`).
  - It is word for word in Europe PMC's full text of PMC3422228, which round 1 saved
    (`<scratchpad>/mech_settle_fixed_1212/pages/ce4d9b85bef5900b.txt`, SHA-256 `ce4d9b85...694a`).
  - Fix: name that rendering in row 1227 and in section 7, and note that the connector copy is incomplete.
- **N2. Line 208 (Dreyfus et al. 2010).** The record writes the ion as "Ca2+" inside the quotation. Both renderings
  (`A:3c2bea93fdadee0a` and `A:batch1`) write "Ca(2+)". The quotation should keep the source's form.
- **N3. Line 445 (Wilson and Kawaguchi 1996): the quotation silently corrects a typo in the source.**
  - The abstract (`A:batch1`) reads "form -71 to -40 mV" (probe true). "from -71 to -40 mV", as the record quotes it,
    is not in it (probe false).
  - Fix: quote it as written with "[sic]", or move "from" outside the quotation marks. The record already marks
    Fernstrom and Wurtman's misspellings this way at line 607.
- **N4. Line 595 (Gu et al. 2017).** The record quotes "approximately 7 uM". Both renderings (`A:136748272e0fae52`
  and `A:batch1`) write "μM". Use "μM", or say that the symbol was transliterated.
- **N5. Line 522-523: the analysis's premise is quoted with a word dropped.** The record quotes "single-site, so an
  edge Michaelis-Menten map is the physiology". `settle_point_as_decided_2026-12-08.md` reads "so that an edge ..."
  (probe true).
- **N6. Line 907: the quotation "a 59% decrease in EAAT2 protein" is from Zhou and Danbolt 2013, not Tanaka et al.
  1997.**
  - The order of the cell reads as if it were Tanaka's, but it is not in Tanaka's abstract.
  - It is word for word in Zhou and Danbolt: the pass's inline file, and round 1's Europe PMC full text
    `4db32663fb7c0129`.
  - The cell cites both works, so mark which quotation comes from which.
- **N7. Line 206: "0.47 for native human Cav3.2" is the 37e check's interpolation, not its row's value.** In
  `docs/records/2026-11/item37e_pass_check_2026-11-28.md`, row 19 (line 78) gives 0.42, the paper's fit. The 0.47 is
  the check's interpolated note. Say which of the two is used.
- **N8. Line 505: the row range cited misses the row that holds one figure.** The record cites "rows 1 to 8 and 26 to
  29" for, among others, the 1.1 of delta-containing GABA-A receptors. That figure is row 37, at line 139 of the same
  check. Line 1046 already cites rows 37 and 38.
- **N9. Lines 700-702, `share_extracellular_pool` and `.mean(dim=2)`.**
  - The function is in `mechanistic_pathway_learning/models/linear_response_encoder.py`: it is defined at line 1927,
    with its docstring at 1928.
  - The sentence names only `experiments/run_main_model.py:412` before it, which suggests the function is there.
  - The code reads `.mean(dim=2, keepdim=True)` (line 1931).
  - Fix: name the file, and complete the fragment or mark it as a prefix.
- **N10. Lines 1153-1154: the inline-quotes file lacks three of the quotations read inline.**
  - `SETTLE-FIXED_pages/pubmed_connector_inline_quotes.txt` (unchanged since 18:42) does not hold:
    - Attwell and Laughlin's two quotations (lines 371-372);
    - Zhou and Danbolt's EAAT4/EAAT5 sentence (line 377).
  - All three are word for word in round 1's Europe PMC renderings, `3e6aa29271537a2e` and `4db32663fb7c0129`.
  - Fix: add the three to the file, or name those renderings in rows 1205 and 1276.
- **N11 (new). Section 7, lines 1168-1169: "Each corrected passage is dated and says what it first read" is not true
  of every corrected passage.**
  - The diff against HEAD `7aef307d` has 16 changed blocks of text that carry no date (the 17th undated hunk is the
    works table's header line).
  - Those that replace earlier wording without saying so in place are the following.
    - **5.2 inferred item 2 (lines 918-926).** The attribution corrected for round 1's B1 previously read "the
      owner's". No date and no first wording are given there.
    - **6.3 item 1 (lines 1089-1094).** "4 to 5 through a kinase cascade" was removed from the list.
    - **6.3 item 5 (lines 1106-1112).** "an upper figure of about 5 from one experimental system" was removed. HEAD's
      item 5 holds "about 5".
    - **O-20e (lines 1141-1144).** "Second sources owed: the cascade steepness in a neuronal preparation" was
      replaced.
    - **1.4, the lysosome bullet (lines 263-270).** It earlier said that the study's lipophilic amines "both depend
      on and perturb lysosomal pH".
    - **2.3, the Tripathy bullet (lines 449-453).** It earlier read "once recording conditions are accounted for".
      The dated note of 2.3 at lines 473-475 names the other two first wordings, but not this one.
    - **O-7e (lines 1011-1017).** It earlier read "The two sourced reversals ...".
  - Undated, but with a dated note elsewhere that covers them:
    - the 6.1 cascade row (1047), covered by 6.2's note at 1077-1078;
    - section 0's Q3 and Q7 rows (43-44, 47-48), a summary that by line 38 "adds nothing" to its sections.
  - Undated additions that replace nothing material: F4's test-value marks (275-282), O-3e (323-327), O-7c (1006-1008),
    O-7f (1018-1022), and 6.3's "Not settled" (1117-1122).
  - Every one of these changes is listed by finding in section 7's "Corrections" bullet and in the fix log, so the
    history is kept. Fix: either date the seven blocks of the first group in place, or narrow the sentence to "the
    corrected passages that state a finding are dated".
- **N12 (new). Lines 1159-1161: the connector's reply and the four times have no saved trace beyond the fix log.**
  - The quoted reply "PMC sent no full text for PMC38339" has no saved copy. The fix log (step 2) quotes the shorter
    "PMC sent no full text", with "(abstract only returned)".
  - The four Europe PMC times (timeouts at 21:04 and 21:10, 500 at 21:05 and 21:06 UTC) match the summary at step 9
    of the fix log. The log itemises the 21:04, 21:05 and 21:10 requests. The 21:06 answer appears only in that
    summary.
  - `experiments/read_public_page.py` saves nothing for a failed request, and `FIX-SETTLE-FIXED_pages/` is empty, so
    nothing else holds them.
  - The quotation's words cannot be checked word for word. This check did not query the connector again, since a
    reply could carry the abstract into the transcript. Either quote the reply as the log has it, or drop the
    quotation marks.

## 2. (a) The cited works exist

Each identifier was resolved by two routes.

- **Europe PMC REST.** One batched lite query of all 73 PMIDs (`(EXT_ID:... OR ...) AND SRC:MED`), sent through
  `experiments/read_public_page.py` at 21:36:03Z. Status 200, hitCount 73. Saved as
  `MECH2-SETTLE-FIXED_pages/7dd94e0e3940c8d5.txt`, SHA-256
  `7dd94e0e3940c8d52f50a61be0391b29609426cb5ad25e9a30582cbbe7fcba24`.
  - `compare_epmc2.py` compared PMID, PMCID, DOI, year, first author and journal abbreviation.
  - **All six fields agree for all 73 rows.**
- **The PubMed connector** (`convert_article_ids` on all 73 PMIDs; the reply is saved as
  `MECH2-SETTLE-FIXED_tools/pubmed_idconv2.json`).
  - 41 PMIDs returned a PMCID and a DOI, each equal to the table's.
  - The other 32 returned the PMID alone, and the table holds no PMCID for any of them.
  - 0 disagreements.

The two works the fix added agree on both routes:

| Work | PMID | PMCID | DOI |
|---|---|---|---|
| Férézou 2002, J Neurosci | 12196560 | PMC6757992 | 10.1523/jneurosci.22-17-07389.2002 |
| Puig 2011, Mol Neurobiol | 22076606 | PMC3282112 | 10.1007/s12035-011-8214-0 |

Some works are cited through the repository's own records, or through a source read, and not read in either pass:

- Düsterwald 2018;
- Qiao 2014;
- Chemin 2002;
- Jones and Keep 1987;
- Ransom 2000;
- Azevedo 2009, cited through Herculano-Houzel 2009.

The list is unchanged since round 1. Their records were checked when those records were filed. Round 1 confirmed that
each is named where the record says, and this round did not repeat that.

## 3. (b) Quotations

The record holds 195 straight-double-quoted spans (`extract_quotes.py`, output `quotes2.json`).

- **11 are not quotations:**
  - the three wording words of line 33;
  - the gene-rule operators at lines 818, 960, 1002 and 1007;
  - the compartment code "e" at line 700;
  - the record's own labels at lines 1199 and 1283.
- **3 were checked by search:**
  - lines 584 and 588 match the `display_name` of `RCT_1296024` and `MAR08474` on graph H;
  - line 1159 is the connector's reply (N12).
- **181 were compared by script** (`compare_quotes2.py`; plan `quote_plan2.json`, extended by
  `plan2_secondary.json`).
  - Each quotation was compared with its named source after HTML tags were stripped and whitespace normalised.
  - An ellipsis and the editorial brackets split a quotation into segments that must appear in order.
  - 152 quotations kept round 1's mapping to a source, since their text is unchanged. The other 29 were mapped here.

| Result | Count | Lines |
|---|---|---|
| Word for word, whitespace alone, in the source named | 172 | all others, including the 23 new or changed (below) |
| Word for word once a code comment's `#` markers are removed | 2 | 341, 455 (`membrane_potential.py`) |
| Word for word in the code the sentence names (`linear_response_encoder.py` line 344) | 1 | 814 |
| Word for word in a second rendering, not in the copy named | 1 | 904 (N1) |
| Word for word in the other work the same cell cites | 1 | 907 (N6) |
| Not word for word: one word, sign or symbol | 3 | 208 (N2), 445 (N3), 595 (N4) |
| Not word for word: a word dropped from the repository's own analysis | 1 | 522 (N5) |

**The 23 quotations that are new or changed since round 1, all word for word:**

- Tripathy et al. 2015, lines 451 and 546, in `A:batch1`.
- Férézou et al. 2002, lines 837 and 839, in `C:66fd265cf0cef8f7`.
- Puig and Gulledge 2011, line 842, in `C:5be5cd300454d27f`.
- Huang and Ferrell 1996, lines 1071 to 1074 (four phrases), in `A:2a066b2cda4dab5c` and in `A:batch2`.
- The encoder, `mechanistic_pathway_learning/models/linear_response_encoder.py`:
  - line 921: `"limiting_step"` (lines 339 and 341 of the file) and "five reactions each at 2 percent of capacity
    pass about 2 percent of the flux" (line 342 of the file, as the record says at line 922);
  - line 923: "min along the path", in the owner's ruling. It is at `docs/preregistration.md` and at the comment's
    lines 333-334.
- `brain_expression_descriptors.py` line 71: the two cluster-type names "mge derived interneuron" and "cge derived
  interneurons" (record line 882).
- The record's nine quotations of its own first wording are all in the pre-fix text at HEAD `7aef307d` (saved as
  `MECH2-SETTLE-FIXED_tools/record_HEAD_7aef307d.md`). They are at lines 58, 234, 285, 465, 474, 475, 879, 978 and
  992.
  - Three further statements of first wording, not in quotation marks, were checked there too.
  - Line 1134: O-20b gave regulatory edges a bound of 5, with an option (iii) of "(0, 5)". True at HEAD line 997.
  - Line 1077-1078: 6.1 entered the cascade as one `activates` or `inhibits` edge. True.
  - The recheck's account of 6.3 item 5: it held "about 5". True.

## 4. (c) References

The following were checked for the text the fix added or changed. For the unchanged text, round 1's section 4 stands:
it was re-read where a finding depends on it (N7 to N10).

- **Saved pages** (`check_copies2.py`).
  - Every A:, B: and C: prefix of the 73 rows names a page that exists and whose record carries the row's PMID.
  - Every saved page's SHA-256 matches its `.json` and its file-name prefix: 0 mismatches over 68 pages (A 50, B 15,
    C 3).
  - `pubmed_connector_metadata_batch1.json` and `batch2.json` match their meta SHA-256.
  - Huang 1996 is in batch2; Tripathy 2015 and Wilson 1996 are in batch1, as their rows say.
  - The check of substance (`.check.md` lines 51-55 and 240-241) names `66fd265cf0cef8f7` and `5be5cd300454d27f`, as
    rows 1219 and 1262 say.
- **Code.**
  - `linear_response_encoder.py`: the lines given above. N9's lines (1927, 1928, 1931) are unchanged.
  - `brain_expression_descriptors.py`:
    - `CELL_CLASS_OF_CLUSTER_TYPE` at line 59;
    - the interneuron mapping at line 71;
    - the two medium-spiny-neuron types mapped to `medium_spiny_neuron` at line 73 (record lines 873 and 446).
  - `brain_expression_weights.py`:
    - `w_k(g) = x_k(g) / (max_j x_j(g) + 1)` at line 15;
    - the half-saturation at the 1 nCPM detection threshold at lines 12-13;
    - `relative_expression_weights` at line 84 (record lines 950-951 and 709-710).
  - `experiments/run_main_model.py:412` is the pool-node line.
- **`configs/` grep (12 December 2026).**
  - No file names sulthiame, sultiame or acetazolamide.
  - Topiramate is named in 4 files and zonisamide in 4.
  - This matches lines 256-257, which name no counts.
- **Graph H** (`<scratchpad>/nax_edge_challenge_1208/chk_H`, 36,896 nodes, 261,059 edges).
  - Serotonin `MAM02897e` `binds` 16 targets, among them `GENE:HTR3A`, `GENE:HTR3B` and `GENE:HTR1A` (line 862).
  - `GENE:HTR1A` couples to the Gi and Go alpha subunits.
  - `GENE:HTR2A` couples to `GNAQ` and `GNA14` among four targets, as line 862 lists them.
- **Probes of the sources (true or false only).**
  - Tripathy et al.'s abstract names NeuroElectro (line 484).
  - Huang and Ferrell's abstract names Xenopus and oocyte extracts (line 1074).
  - Avesar and Gulledge's abstract holds 84%, 9% and "corticopontine" (lines 832-834).
- **Internal cross-references the fix added** all point to existing passages that hold what is referred to:
  - "see 2.3" (233);
  - "the -85 mV below" (466, 469);
  - "under 6.2, not here" (1047);
  - "6.2" (1091);
  - "section 7" (1119-1120);
  - "5.1 item 3" and "O-7f" (976);
  - "O-7a's and O-7f's" (1013);
  - "O-8a (ii)" (999);
  - "item 3 (b)" (1008);
  - "the "min along the path" ruling quoted at the head of this section" (923, pointing to 816);
  - "(section 4)" and "(5.2)" in cross-cutting finding 1.
- **Section 7's account of the corrections.**
  - "six blocking findings": true, being `.check.md` B1 to B5 plus `.mech.md` B1.
  - The sections it lists for each correction hold the corrections.
  - The fix log, `settle_fixed_quantities_and_pools_2026-12-12.fix.progress.md`, exists.
  - "Each corrected passage is dated ...": see N11. The times for PMC38339: see N12.
- **Arithmetic.**
  - Both check scripts were re-run, and their output is byte-identical to the saved `_checks.txt` and
    `_checks_rest.txt`.
  - The two figures the fix added are arithmetic stated as such in the text, not in a script: 5 x 5 x 5 = 125, and
    the cube roots of 4 and 5, 1.587 and 1.710 (written "about 1.6 to 1.7").

## 5. What was run, and what was not

- **Network.**
  - One Europe PMC request through `experiments/read_public_page.py` (the batched query, 200).
  - One PubMed connector `convert_article_ids` call.
  - No request failed or waited on a permission.
- **Scripts** (in `MECH2-SETTLE-FIXED_tools/`):
  - `extract_quotes.py`;
  - `compare_quotes2.py`, adapted from round 1's;
  - `diagnose2.py` and `probe.py`;
  - `compare_epmc2.py` and `check_copies2.py`.
  - Per-quotation results are `quote_results2.json`, `quote_results2.txt` and `quote_results2_secondary.json`.
- **Not done.**
  - The PubMed connector's full text of PMC38339 was not requested again (N12).
  - The record's counts on graph H were not re-taken. They are measurements, and the record calls them history for
    any later graph.
- **Not judged:** whether any source supports what it is cited for, or whether the arithmetic's inputs are the right
  ones.
