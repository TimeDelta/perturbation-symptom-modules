# Independent check of `decision_9166_recount_check_2026-12-08.md` (8 December 2026)

A check on Fable (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`), 8 December 2026, of the record
`docs/records/2026-12/decision_9166_recount_check_2026-12-08.md` before the session files it. The check wrote this
report and its progress log (`decision_9166_recount_check_2026-12-08.check.progress.md` beside it, the same log as `S6_9166_recount_check.check.progress.md` beside the brief in the session's scratchpad)
and nothing else; it committed nothing. Its scratch scripts and outputs are in `S6_check_work/` beside the brief.

**Verdict: sound.** Nothing is blocking. Six minor findings are listed in section 5; each can be fixed in the record
by a sentence.

Every number below is a count or a correlation on the two input files, taken on 8 December 2026, not on a built
graph.

## 1. What was checked, and how

| what | how | result |
| --- | --- | --- |
| the two files | `sha256sum` and size in the main checkout; `scripts/fetch_raw_sources.sh` lines 154, 155, 169; `docs/data_sources.md` lines 28 and 29 | as the record states, with one omission (finding 1) |
| the record's three scripts | rerun on the two files | each output byte-identical to the saved output in the record's folder |
| every figure | a count of my own, written without pandas and without reading the record's code path (`S6_check_work/independent_count.py`), Spearman by my own rank routine, the best cut over every distinct HPA value and not over a grid, the isotonic fit by my own pool-adjacent-violators routine | every figure reproduced (section 2) |
| quotations of row 9.166 and of the owner | each against the row on `origin/main`, fetched during the check and still `5a6cd996`; the saved copy `S6_row9166.txt` is byte-identical to that row | all present as quoted (section 3) |
| the statements about code and earlier counts | `item37b-ready` (`9aa2b720`) `build_physiology_graph.py` and `experiment_data.py`; `verify_1283/count.py`; `questions1207/Dv_tools/recount.py`, `Dv/recount.txt`, `Dv/regions_split.txt`, `D.md`, `partD_drafts/expression.md` | hold (section 4) |
| licences, second sources, peer review | the record reads no new source, relies on no licence newly, curates no value by hand and cites no paper | nothing to verify; the record says so |
| the brief's questions | each of the brief's four tasks and its list of what the record must hold | all answered; no section missing |
| rulings | whether the record rules anything, and whether it carries the owner's words correctly | it rules nothing; the owner's words are the row's |

## 2. The figures

| figure in the record | my count | |
| --- | --- | --- |
| HPA: 221,782 rows, 20,162 Ensembl ids, 20,151 symbols, 11 regions on every id | the same | reproduced |
| GTEx: 59,033 rows, 13 brain tissues among 68, 58,988 ids, 57,853 symbols, 96 symbols and 45 ids on more than one row, the 45 being `_PAR_Y` copies | the same; all 45 carry a `_PAR_Y` row | reproduced |
| per symbol: 2,833; 1,283; 1,051 (3 on a symbol with several GTEx rows); 232 | the same | reproduced |
| per Ensembl id: 2,834; 1,284; 1,052; 232 | the same | reproduced |
| the gene behind 2,833 against 2,834 is TMSB15B (ENSG00000158427, ENSG00000269226) | the only symbol counted twice among the per-id 2,834 is TMSB15B; both ids at 1 or more in all 11 regions; GTEx 0.67 and 0.73 | reproduced |
| of the 232: 51 at 1 or more under the Ensembl id, 15 under 1, 166 with no row under either key | 51, 15, 166. No symbol among the 232 sits on more than one HPA id, so the script's choice of a symbol's first id cannot move these | reproduced |
| the 1,051 by Ensembl id: all found, none at 1 or more | 1,051 found, 0 at 1 or more | reproduced |
| so 1,066 disagree, 51 agree, 166 undetermined | 1,051 + 15 = 1,066; 1,066 + 51 + 166 = 1,283 | reproduced |
| examples: NANOG 2.2 to 6.3 against 0.021; SHOX 3.2 to 18.9 against 0.045 and 0.0; BLTP2 43.2 to 65.6, GTEx's KIAA0100 at 50.904; SLC6A4 450.4 against 0.454, 4 regions; SLC6A2 169.3 against 0.021, 2 regions; GATD3; MIF; GABRP; TBCE | the same in the files | reproduced |
| 19,706 genes in both by Ensembl id; Spearman 0.826, 0.852, 0.760 (17,423), 0.692 (14,798) | 0.8256, 0.8524, 0.7603, 0.6918, the same n | reproduced |
| same region: 0.853, 0.859, 0.860, 0.822 and 0.822, 0.854; inside GTEx 0.996 and 0.921; inside HPA 0.945 | 0.8527, 0.8587, 0.8600, 0.8223, 0.8220, 0.8542; 0.9955, 0.9211; 0.9447 | reproduced |
| Kendall's tau-b 0.646 (first row) | 0.6459 | reproduced; the other three tau values are confirmed by the rerun only |
| 2,489 in HPA only and 136 in GTEx only; 2,625 (13.3%) | the same | reproduced |
| best single HPA cut 3.6 TPM, 1,874 disagreements (1,163 and 711) | the same, searched over every distinct HPA value | reproduced |
| quantile-matched cut 4.4 TPM; 242 genes at or above it in all 11 regions and under 1 in GTEx (305 at 3.6) | the same | reproduced |
| in the 1,051: GTEx maximum 0 for 156, under 0.1 for 339, 0.5 or more for 334; HPA minimum ten times GTEx maximum for 543 | the same | reproduced |
| isotonic fit: 73% of variance, 269 genes more than ten-fold off | R^2 0.7264, 269 | reproduced; the three benchmark fits (84% to 90%, 77%) are confirmed by the rerun only |
| the 166: 134 with ids from ENSG00000250000 up, many with the id in the symbol column | 134; the id stands in the symbol column for 105 of the 166 | reproduced |
| file-wide: 113 ids found in GTEx by Ensembl id only, 59 at 1 or more, 33 at 10 or more | the same | reproduced |
| the other matching rules of section 3 (2,785 and 1,240 with 1,068 and 172; 2,778 and 1,234 with 1,068 and 166) | not recounted by me; they are in the rerun output as stated | confirmed by the rerun only |

One measurement the record does not hold, taken to test whether its benchmark depends on the pair of regions it chose
(cortex against cerebellum): over every pair, Spearman's rho is 0.872 to 0.997 for the 78 pairs of tissues inside
GTEx, 0.930 to 0.986 for the 55 pairs of regions inside HPA, and 0.759 to 0.860 for all 143 pairs of an HPA region
with a GTEx tissue. The largest agreement across the two sources is below the smallest agreement inside either, so
the record's reading does not rest on the pair chosen (finding 3).

## 3. Quotations

Each is in row 9.166 on `origin/main` (`5a6cd996`) as quoted, and the record reports each for what it says:
"20 option a"; "record a with the infeasibility justification"; "reworded on 8 December 2026 (recounted on Opus) are
owed a Fable check before they are relied on"; "one gene matching differently"; "when the two files are matched by
symbol for this split"; "they are not disagreements"; "so the bias is not plainly a common monotone transform";
"each population takes its best evidence"; "not even for the 1,283"; "GTEx and HPA's regional bulk disagree gene by
gene:". The brief's third quotation of the owner ("which principle do you think is more important? i'm leaning
towards option a") is in the row too; the record does not repeat it and does not need to. "59,033 genes, 13 brain
tissues" is in `docs/data_sources.md`, line 28.

## 4. Statements about code and earlier counts

- The loader: `experiment_data.py` on `item37b-ready`, line 750, is log1p of `brain_median_tpm_max` with a missing
  value filled with 0, so a gene node with no GTEx match reads log1p(0), as question 2 of the record says.
- `load_hpa_brain_region_expression` returns one row per Ensembl id; `gene_node_values` matches a gene node by
  Ensembl id when the node has one and by symbol otherwise. Both as the record says.
- The Opus recount (`verify_1283/count.py`) counts HPA's genes by symbol, looks GTEx up by symbol, takes the largest
  of several rows and counts an absent symbol as not brain-expressed; the 7 December count
  (`Dv_tools/recount.py`, output `Dv/recount.txt`) counts by Ensembl id and prints 2,834 by symbol match and 2,785 by
  Ensembl-id match. "Item 37b's count" of 2,834 is that one (`D.md`, line 73: "5,277 of the file's 20,162 genes are
  not brain-expressed on GTEx; HPA turns 2,834 of them"), so the record's account of the difference is right.
- `partD_drafts/expression.md`, lines 276 to 279, asks for the count to be confirmed at commit, as the record's note
  says.

## 5. Findings (all minor)

1. **Section 2 and section 8, the GTEx file's hash.** The record says "no SHA-256 of this file is recorded anywhere
   I found". One is recorded: `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md`, line 39, on `main`,
   gives `b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294` for this file, equal to today's. The
   record should cite it: the file counted today is the one the build of 6 December read. That
   `scripts/fetch_raw_sources.sh` carries no pin for it (line 155) stands.
2. **Section 7, question 1, option (c).** "Every figure now in the row is right as worded under its stated rule, so
   (c) records nothing false" sits against the record's own section 1, which calls "one gene matching differently"
   "not exact", and its section 5.1, which says the row "leaves the reader to take the other 181 as disagreements"
   when 166 are undetermined. The figures are right; the option should say that (c) leaves both of those in the row,
   so the owner chooses knowing it.
3. **Section 5.3, the benchmark and one phrase.** The benchmark is one chosen pair per source (0.92 and 0.94). It
   holds over every pair (section 2 above: across the sources at most 0.860, inside GTEx at least 0.872, inside HPA
   at least 0.930), and the record would be stronger for saying so, with the smaller margin inside GTEx stated. In the
   same paragraph "the difference between the methods reorders genes more than a real difference between brain
   regions does" attributes the reordering to the methods, where the record's own limit two sentences on says the
   files cannot separate the method from the donors and the dissection; "the difference between the two sources" is
   what was measured. The proposed wording of section 6 already says "the two sources".
4. **Section 6, the proposed passage.** The examples "(NANOG 6.3 TPM against 0.02, SHOX 18.9 against 0.05)" follow
   the clause on the 166 undetermined genes; both are among the 1,051 found under their HPA symbol, so they belong
   after the 1,066. And the passage keeps the row's "the pinned files" while the GTEx file has no pin in the fetch
   script; "the two files (hashes in the record)" would be exact. Both are for the owner's draft, not errors of count.
5. **Section 5.1, "renamed".** Of the 15 found only under their Ensembl id and under 1, three (AQP7B, CPHXL2,
   XNDC1N) carry no name in GTEx at all: GTEx's description for them is the Ensembl id. "Renamed or unnamed in GTEx"
   is exact; the counts do not change.
6. **For the session at filing, not a fault of the record.** The record and its folder are not yet in
   `configs/documentation_registry.json`, and its progress log is in the scratchpad and not beside the record, where
   the other records of this month keep theirs.

## 6. On the reading

The record's inference is sound as far as the files go. A common monotone transform between the two sources' values
would leave one cut on HPA reproducing GTEx's call exactly and the ranking unchanged; the least disagreement any cut
reaches is 1,874 of 19,706, on both sides at once, and the ranking agrees less across the sources for one region
than inside either source for two different regions. The record states the limit that matters (medians only, so the
method cannot be separated from the donors and the dissection, and no cause is asserted), marks every number as a
count on the files and not on a built graph with its date, and leaves the row's wording and the lookup of renamed
genes to the owner as two questions with options. It rules nothing, and the ruling of 7 December 2026 is not
reopened.

No page was fetched, no permission request was made, and no text addressed to an AI assistant was met.
