Model self-report: claude-opus-5-5 (Opus 5.5)

# Mechanical check, round 1: `settle_fixed_quantities_and_pools_2026-12-12.md` (12 December 2026)

Opus work under CLAUDE.md, "Models", item (3). This round checked three things and nothing else:

- (a) each cited work exists;
- (b) each quotation is word for word in the saved source it is cited from, or in a second rendering of it;
- (c) each line, section, page, table or file reference points where it says, in this worktree, in the pass's saved
  pages and in scratch graph H.

Whether a source supports what it is cited for is the substance check, which runs on Fable, and is not judged here.
This report and its progress log (`settle_fixed_quantities_and_pools_2026-12-12.mech.progress.md`) are the only files
written in the repository. Scratch work, including three renderings fetched for (b), is in
`<scratchpad>/mech_settle_fixed_1212/`. Quotations were compared by script. No source text was printed to the
transcript, only match results.

**Result: one blocking finding and ten non-blocking ones.**
- (a) All 71 works in the works table exist, and every identifier agrees.
- (b) Of the 158 quotations, 153 are word for word in a source the record names, or in a second rendering of it. Four
  differ by a word, a sign or a symbol. One is attributed to the owner, but no file holds it as the owner's words.
- (c) Every reference points where it says, apart from three small locator slips.

## 1. Summary

**Blocking (1).**

- **B1. Line 839-840: the record attributes to the owner a sentence that no file attributes to them.** The record
  reads: "(0.5 for two steps at 0.5, where a product gives 0.25; the owner's "five reactions each at 2 percent of
  capacity pass about 2 percent of the flux" is this case)".
  - Where the sentence occurs: in every tracked file of this worktree, the only occurrence is a code comment,
    `mechanistic_pathway_learning/models/linear_response_encoder.py` line 342, in the `"limiting_step"` option's
    justification. The comment does not attribute the words to anyone.
  - Where the owner's own ruling is: the registration's account of that ruling is item 20
    (`docs/preregistration.md` lines 1671-1672, "min along the path makes WAY more sense to me. do that so it aligns
    with the physiology", 13 October 2026). It does not contain the sentence.
  - Other places searched: `docs/open_decisions.md` (row 4.12 included), `docs/cell_state_representation.md`,
    `docs/research_summary.md` and the 26 October adherence review. None holds it.
  - Fix: attribute the words to the encoder's comment (`linear_response_encoder.py`, line 342). Alternatively, cite
    the message in which the owner said them, if one exists outside the repository. Words of the owner must not stand
    on a code comment's paraphrase.

**Non-blocking (10).**

- **N1. Line 823 (Gutknecht et al. 2012) and works-table row 1075: the copy named does not hold the quotation.** The
  quoted sentence begins "was reduced to a much lesser extent" and ends "with a 21.8% reduction".
  - Not in the named copy: the works table names `A:pubmed_connector_fulltext_PMC3422228.json` as the full text read.
    That copy does not contain "21.8" or "reached significance" anywhere. It is an incomplete rendering of the
    article.
  - In a second rendering: the quotation is word for word in Europe PMC's full text of PMC3422228 (`PMC3422228/
    fullTextXML`, read 20:39:20Z, saved by this check as `<scratchpad>/mech_settle_fixed_1212/pages/
    ce4d9b85bef5900b.txt`, SHA-256 `ce4d9b85bef5900b399147b82bbb528ec19b141fb362126c8e1052c0f185694a`).
  - Fix: name that rendering in row 1075 and in section 7, and note that the connector copy is incomplete.
- **N2. Line 199 (Dreyfus et al. 2010).** The quoted phrase "a window component of Ca2+ channels in neurons ..." is
  written in both renderings of the abstract with the ion as "Ca(2+)": the saved Europe PMC page
  `A:3c2bea93fdadee0a` and the PubMed connector's `A:batch1`. The quotation should keep the source's form.
- **N3. Line 411 (Wilson and Kawaguchi 1996).** The record has "from -71 to -40 mV" inside the quotation marks. The
  abstract (`A:batch1`) holds "-71 to -40 mV" but not "from" before it. Move "from" outside the marks.
- **N4. Line 541 (Gu et al. 2017).** The record quotes "... a dissociation constant of approximately 7 uM". Both
  renderings (`A:136748272e0fae52`, `A:batch1`) write "μM". Use "μM", or say that the symbol was transliterated.
- **N5. Line 472, the analysis's premise quoted with a word dropped.** The record quotes "single-site, so an edge
  Michaelis-Menten map is the physiology". The source is `settle_point_as_decided_2026-12-08.md`, line 732 (question
  11), which reads "single-site, so that an edge Michaelis-Menten map is the physiology".
- **N6. Line 826, the quotation "a 59% decrease in EAAT2 protein" comes from Zhou and Danbolt 2013, not Tanaka et
  al. 1997.**
  - The order of the cell's sentence reads as if it were Tanaka's, but it is not in Tanaka's abstract
    (`A:ddf33cf9df207808`).
  - It is word for word in Zhou and Danbolt's full text: Europe PMC `PMC3822327/fullTextXML`, saved by this check as
    `pages/4db32663fb7c0129.txt`, and the pass's `pubmed_connector_inline_quotes.txt`.
  - The cell cites both works, so the quotation is in a cited source. Marking which source each quotation of the cell
    is from would remove the ambiguity.
  - The cell's "lethal spontaneous seizures" is in Tanaka's abstract, as the order suggests.
- **N7. Line 197: "0.47 for native human Cav3.2" is the 37e check's interpolation, not the value of its row.** In
  `docs/records/2026-11/item37e_pass_check_2026-11-28.md` row 19 (line 78), the value is 0.42 (the paper's fit). The
  0.47 is the check's note: interpolating the measured points gives 53% inactivated at -72.6 mV, so 0.47 available.
  Say which of the two is used, and why.
- **N8. Line 455: the row range cited omits the row that holds one of the figures.** The record cites "rows 1 to 8 and
  26 to 29" of the 37e check for, among others, "delta-containing GABA-A receptors at 0.5 to 1.1, with two sources
  disagreeing".
  - Rows 1 and 3 give 0.5 and 0.80.
  - The 1.1 (α4β3δ, Mortensen et al. 2010) is row 37 of `values.checked.csv`, in the check's table of added rows (line
    139).
  - Add row 37. Line 933 (section 6.1) cites rows 37 and 38 already.
- **N9. Line 646-647, `share_extracellular_pool` and `.mean(dim=2)`.** The function is in
  `mechanistic_pathway_learning/models/linear_response_encoder.py` (definition at line 1927, docstring quoted at line
  1928). The record's sentence cites only `experiments/run_main_model.py:412` before it, which suggests the function
  is there. The code reads `.mean(dim=2, keepdim=True)` (line 1931). Name the file, and either complete the fragment
  or mark it as a prefix.
- **N10. Section 7, line 1017-1018: the inline-quotes file lacks three of the sentences read inline.** The record says
  that sentences which came inline through the connector are in `SETTLE-FIXED_pages/pubmed_connector_inline_quotes.txt`.
  The file holds 17 of the 20 inline-read quotations of Zhou and Danbolt 2013 and Attwell and Laughlin 2001. It does
  not hold three:
  - Attwell and Laughlin's two (lines 337-338, "the resting potential" and "and glutamate recycling using only 3%");
  - Zhou and Danbolt's EAAT4/EAAT5 sentence (line 343).

  All three are word for word in Europe PMC renderings saved by this check:
  - Attwell and Laughlin's core record (`EXT_ID:11598490`, 20:34:51Z, `pages/3e6aa29271537a2e.txt`);
  - Zhou and Danbolt's full text (20:33:58Z, `pages/4db32663fb7c0129.txt`).

  Add the three sentences to the file, or name those renderings in the works table rows 1054 and 1123.

## 2. (a) The cited works exist

Each identifier was resolved by two routes.

- **The PubMed connector** (`convert_article_ids`, on all 71 PMIDs). The 39 PMC-held works returned the table's PMCID
  and DOI. The other 32 returned the PMID alone, as the converter does for works outside PMC.
- **Europe PMC REST.** One batched lite query of all 71 PMIDs (`(EXT_ID:... OR ...) AND SRC:MED`), through
  `experiments/read_public_page.py` at 20:31:42Z, status 200. It is saved as `<scratchpad>/mech_settle_fixed_1212/
  pages/105e02f8405bc355.txt`, SHA-256 `105e02f8405bc3553b1aee8623d675f646f2a7ffd014f170da76da2cc172853a`. It returned
  hitCount 71.

Only the metadata fields were compared, by `tools/compare_epmc.py`: PMID, PMCID, DOI, publication year, first author
and journal abbreviation. **All six agree for all 71 rows**, so all 71 works exist, including:

- the two rows the record marks NOT READ (Fell 1992, Heinrich and Rapoport 1974);
- the six marked "not cited in the text" (Colquhoun 1998, Danbolt 2001, Du 2008, Harris 2012, McKinney 2005, Xia
  1998), and Pissadaki 2013, Perez-Reyes 2003 and the Schwanhäusser 2013 corrigendum.

The six works cited through the repository's records and not read in the pass were not resolved. They are Düsterwald
2018, Qiao 2014, Chemin 2002, Jones and Keep 1987, Ransom 2000, and Azevedo 2009, which is cited through
Herculano-Houzel. Their records were checked when those records were filed. Here, only that each is named in the
record cited was confirmed (section 4).

Every author-year citation in sections 0 to 7 is in the works table or in that list. The "Sections" column of the
works table is right for every row. Six rows look wrong to a naive match only because the year wraps to the next line.

## 3. (b) Quotations

The record holds 173 double-quoted spans. 15 are not quotations:

- the three wording words of line 33;
- the gene-rule operators "and" and "or" (lines 764, 865, 894, 899);
- the compartment code "e";
- sub-spans repeated from a longer quotation ("absent", "own current", "receive the response", "held");
- the record's own labels "not cited in the text" and "PubMed connector".

The other 158 were checked.

**153 by script** (`<scratchpad>/mech_settle_fixed_1212/tools/compare_quotes.py`). Each quotation was compared with
its named source after HTML tags were stripped and whitespace normalised. An ellipsis, "[...]" and the two editorial
brackets "[compound]" (line 72) and "[medications]" (line 246) split a quotation into segments that must appear in
order.

| Result | Count | Quotations |
|---|---|---|
| Word for word, whitespace alone, in at least one source named | 144 | all others; line 932 (Zhou and Danbolt) is exact in the pass's inline file and matches the full-text XML as a plain-text rendering of its en dash and subscript K_m |
| Word for word once a code comment's `#` line markers are removed (the comment wraps over lines) | 2 | line 307 (`membrane_potential.py` line 84), line 415 (`membrane_potential.py` line 102) |
| Word for word in the code the sentence names (`linear_response_encoder.py` line 344; the registration's form at `docs/preregistration.md` line 1675 has `w_k(n)`) | 1 | line 760 |
| Word for word in a second rendering, not in the copy named | 1 | line 823 (N1) |
| Word for word in another source the same cell cites | 1 | line 826 (N6) |
| Not word for word: one word, sign or symbol | 3 | lines 199 (N2), 411 (N3), 541 (N4) |
| Not word for word: a word dropped from the repository's own analysis | 1 | line 472 (N5) |

**Five by search or on graph H.**

- **Lines 530 and 534**, the reaction names `RCT_1296024` and `MAR08474`. Both match the `display_name` of those nodes
  in graph H's `nodes.parquet`.
- **Line 580**, the owner's "it should also be consistent with other NTs". It is in `docs/cell_state_representation.md`
  line 112 (13 October 2026) and `tag_currency_metabolites.py` line 26.
- **Line 762**, the owner's "min along the path ...". It is in `docs/preregistration.md` line 1672 (item 20, 13 October
  2026).
- **Line 839**: see B1.

**Where the quotations of the repository's own documents sit.** Each is under the item, row or section the record
names:

- Item 29: line 2488.
- Item 37i: lines 3283 (also 2529 for "a stated limit").
- Item 37j: line 3313.
- Item 37f: lines 3139 (part (3)), 3144 (parts (5) and (6)), 3149, 3156-3157.
- Item 37g: lines 3172-3180.
- Item 37e: line 3099.
- Item 22a: lines 1749 and 1759.
- Item 42 (1): line 4165.
- Rows of `docs/open_decisions.md`: 9.112 (line 232), 9.113 (233), 9.167 (277), 9.168 (278).
- `docs/study_sheet.md` line 371, case 5 of section 3's table.
- The analysis (`settle_point_as_decided_2026-12-08.md`): section 4, "Needs a Fable pass", line 708. Q3 is at line
  717, Q7 at 724, Q8 at 727, Q9 at 728, Q11 at 731 and Q20 at 747, of 28 items. "Under a premise that needs a Fable
  pass" is at line 235.
- The DEPL record: lines 353 and 462.
- The pool-sensitivity record: line 292.
- The encoder: line 38 ("receive the response but do not pass it on") and line 1928 ("by their mean over those
  classes").
- `brain_expression_descriptors.py` lines 72-73: the two HPA cluster-type names.

## 4. (c) References

All of the following point where the record says, except where a finding above is named.

- **Saved pages.** Every A:/B: prefix of the works table names a page that exists in the folder named, and whose record
  (or full-text XML) carries the row's PMID or PMCID. Every saved page's SHA-256 matches its `.json` and its file-name
  prefix: 0 mismatches over 65 pages (50 in A, 15 in B). `pubmed_connector_metadata_batch1.json` and `batch2.json` match their meta
  SHA-256 and hold the PMIDs they are cited for. `SETTLE-FIXED_tools/epmc_manifest.tsv` exists. Step 15 of the pass's
  log names Attwell and Harris as read inline. The log records Jones et al. 1998's full text as answered 500 four
  times (19:52-19:53Z) and three more (19:56-19:57Z). That matches section 7's "seven requests at 19:52 to 19:57 UTC".
- **Arithmetic.** Both check scripts were re-run, and their output is byte-identical to the saved `_checks.txt` and
  `_checks_rest.txt`. Blocks F1 to F5 are in `_checks.py` and F6 to F8 in `_checks_rest.py`. Inputs are marked
  SOURCED, TEST, ASSUMPTION or CONDITIONAL, as section 7 says. Every figure the record attributes to a block is in that
  block's output, rounded where the record rounds. Two cases:
  - F1's "0.013 and 0.034" is the difference of two printed values.
  - The pump coefficient -24.5 mV (line 491) and "35% of the Na+ answer" (line 371) are row 9.112's, where the record
    places them ("already derived in the repository").
- **Graph H** (`<scratchpad>/nax_edge_challenge_1208/chk_H`). It holds 36,896 nodes and 261,059 edges. Head `4c764622`
  is a commit of this repository and is named in `chk_H.py`.
  - Every node identifier the record names is on H: the metabolite, reaction and proton nodes of sections 1.4, 3.1, 4
    and 5.1, and every `GENE:` node of the tables of 3.1 and 5.1.
  - The degrees of `MAM03089c`, `MAM01365c`, `MAM02348c` and `MAM03101c` are 149, 162, 250 and 140, as stated.
  - `MAR02119` and `MAR04537` carry the gene rule `ENSG00000129167 or ENSG00000139287`.
  - The record's other counts on H were not re-taken; they are measurements, not references.
- **Code.**
  - `experiments/run_main_model.py:412` is the pool-node line, with `EXTRACELLULAR_COMPARTMENT = "e"`
    (`brain_expression_weights.py` line 81).
  - `CELL_CLASS_OF_CLUSTER_TYPE` has 17 classes and `CLUSTER_IDS_OF_CLASS` adds `serotonergic_neuron` and
    `medial_habenula_neuron`, making 19. The two HPA medium-spiny-neuron types both map to `medium_spiny_neuron`.
  - `tag_currency_metabolites.py` holds the name list the record paraphrases (lines 48-62), the 0.995 quantile
    (line 96), `NEVER_CURRENCY_NAMES` (line 68) and the `NEURON_` prefix exemption (line 81).
  - `evaluate_gene_rule` is in `brain_expression_descriptors.py` (line 193).
  - `passive_resting_potential_millivolts` is in `membrane_potential.py` (line 125). The module's constants are as
    cited: 0.0995, 0.0035 and 0.833 at line 88; 0.636 and 0.182 at line 120; 1.7 uS/cm2 at line 102; Na+ leak 2.70.
  - `share_extracellular_pool`: see N9.
- **Registration and decisions.**
  - The parts of 37f and 42 cited are where the record says (see section 3).
  - Decision rows 4.2 (a complex's limiting member), 9.81 (3), 9.97 (ADCY4), 9.118, 9.136, 9.155, 9.157 (the
    root-finder), 9.167 (1) and 9.170 exist with the content cited.
  - Row 9.112 holds the ruling dates of 4 and 7 November, part (d), GO:0005216, +7.0 and +10.7 mV per uA/cm2 and
    1/g_total = 9.1.
  - Row 9.168 sets its candidate operators "by type": product, shared denominator, balance at pools.
  - `docs/study_sheet.md` case 2 (line 368) is the partial agonists and modulators.
- **Other records.**
  - The analysis: ids N5, C18, S23, O3, O5, O6, O13, O14, A1 to A12, B1, B3, B7, C5 and C6 exist. The figures cited
    are there: -0.900 and -0.818 (line 187), S23's +0.60 and -0.60 (line 233), the series 0.25 and parallel 0.8 against
    0.4 (lines 235-237), and A5's 90/10 example (line 243).
  - `item37e_pass_check_2026-11-28.md` rows 14-17 (Qiao Table 1 midpoints, slopes and shares), 21-23 (Chemin 0.428,
    0.381, 0.613) and 24-25 (0.894, 0.712, abstract only) are as cited. For row 19 see N7; for the row range of line
    455 see N8.
  - `extracellular_pool_sensitivities_2026-11-07.md`: the matrix is in section 1 (lines 30-32), and the anchors (Jones
    and Keep 3.8, 3.1 and 3.2 mM; Ransom 0.9 and 4.2 s; Larsen) are at lines 208-221.
  - The DEPL record: D4 is its section 5, `NEURON_MAM01442e` is at line 392, and graph H is named with the same head
    and size at lines 15-16.
  - The record's internal cross-references (1.3, 2.1, 2.3, 2.4, 3.2, 5.1, section 4, "items 3 and 5 above", "item 3
    (b)") point to existing sections that hold what is referred to.

## 5. What was run, and what was not

- **Network.**
  - Four Europe PMC requests through `experiments/read_public_page.py`, about a minute or more apart, all answered 200:
    the batched lite query, two full texts (PMC3822327, PMC3422228) and one core record (PMID 11598490).
  - Two PubMed connector `convert_article_ids` calls.
  - Nothing else was fetched. No request failed or waited on a permission.
- **Scripts** (all in `<scratchpad>/mech_settle_fixed_1212/tools/`): `compare_epmc.py`, `check_copies.py`,
  `compare_quotes.py`, `diagnose.py` and `findline.py`. The plan mapping each quotation to its sources is
  `quote_plan.json`, and the per-quotation results are `quote_results.json`.
- **Not judged:** whether any source supports what it is cited for, or whether the arithmetic's inputs are the right
  ones. That is the substance check, on Fable.
- **Not re-taken:** the record's counts on graph H. They are measurements, and they are history for any later graph,
  as the record itself says.
