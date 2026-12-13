# S6: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/decision_9166_recount_check_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
Every figure in row 9.166's justification is reproduced by an independent count on the two pinned files (8 December 2026, on the files, not on a built graph). Two points of wording need the owner, and one consequence for the feature turned up while counting.

**Figures, all reproduced under the row's stated rule (HPA counted by symbol, GTEx matched by symbol, several GTEx rows take the largest):** 2,833 turned on; 1,283 in all 11 HPA regions; 1,051 under 1 in all 13 GTEx brain tissues; 232 with no GTEx row under the symbol; 51 of those at 1 or more under the Ensembl id; 20,162 Ensembl ids in HPA's file. Every HPA id has all 11 regions, so the fewer-than-11 case does not arise.

**Examples, all reproduced:**
- NANOG 6.3 against 0.021.
- SHOX 18.9 against 0.045.
- BLTP2 is GTEx's KIAA0100 at 50.904.
- SLC6A4 0.454 in GTEx against 450.4 in HPA.
- SLC6A2 0.021 against 169.3.

**Corrections to the wording:**
- **2,833 against 2,834:** the gene is TMSB15B, which sits on two Ensembl ids in HPA's file (ENSG00000158427, ENSG00000269226). It is counted once by symbol and twice by Ensembl id, so "one gene matching differently" is a counting-unit difference, not a match.
- **The 232 are only partly accounted for in the row:** 51 agree, 15 more are under 1 in GTEx under their Ensembl id, and 166 have no GTEx row under either key. So of the 1,283, 1,066 are disagreements, 51 agree and 166 are undetermined.
- **Ensembl match on the 1,051 side:** all 1,051 also have a GTEx row under their HPA Ensembl id, all under 1, so nothing changes.

**The reading of "not plainly a common monotone transform":** the sentence holds, but the threshold counts alone do not show it.
- Part of the 1,066 is a shift of scale, which a common monotone transform would also give: GTEx's 1 TPM sits at the rank of HPA's 4.4 TPM. With HPA's cut moved there, 242 genes are still at or above it in all 11 regions and under 1 in all 13 GTEx tissues.
- No single HPA cut brings the two calls closer than 1,874 disagreements of 19,706 (9.5%), split 1,163 one way and 711 the other.
- Over the 19,706 genes both files hold by Ensembl id, Spearman's rho is 0.826 for the largest values and 0.852 for the means.
- The same region in both sources gives 0.82 to 0.86, below cortex against cerebellum inside GTEx (0.921) or inside HPA (0.945). The method difference reorders genes more than a real regional difference does.
- The files hold medians only, so they cannot say what causes the gene-specific part; the record asserts no cause.

The ruling ("option a", "record a with the infeasibility justification") is untouched. The record holds a fuller proposed passage and a shorter two-clause correction as drafts.

**Files:** the HPA zip is 2,096,025 bytes, SHA-256 a6cd5e14…, equal to the pin in `scripts/fetch_raw_sources.sh`. The GTEx file is 8,846,936 bytes, SHA-256 b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294; the size matches the recorded one, but no SHA-256 for it is recorded anywhere I found (the fetch script pins none), so the hash could only be recorded, not compared.

No new source was read, no licence is newly relied on, no fetch or permission request was made, and no page carried text addressed to an AI assistant. Nothing was committed and no config, code, decision row or sheet was edited. The three counting scripts and their outputs are in `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/decision_9166_recount_check_2026-12-08/`.

## The pass's next step
The pass is complete. For the session: check the record independently, put the two questions to the owner, and file row 9.166's wording and status only after the owner confirms. Separately, an engineering note: `scripts/fetch_raw_sources.sh` line 155 pins no SHA-256 for the GTEx file; the hash read today is in section 2 of the record.

## Owner questions it raised
1. Which wording goes into row 9.166's justification? (a) The fuller passage in section 6 of the record: 1,066 disagreements, 51 agreeing, 166 undetermined, the scale shift, and the rank correlation as the support for 'not plainly a common monotone transform'. (b) The shorter correction only: 'one gene matching differently' becomes TMSB15B on two Ensembl ids counted once by symbol, and the 15 and 166 are added after the 51. (c) The row as it stands, with only the status changed to say the figures were reproduced on Fable on 8 December 2026. Every figure now in the row is right under its stated rule, so (c) records nothing false; (a) and (b) differ in whether the row says the threshold counts include a shift of scale.
2. Under 9.166 the encoders' value stays GTEx's. Where a gene node is matched by symbol and GTEx v10 holds the gene under an older symbol, the lookup finds no row and the feature becomes log1p(0) although GTEx has a value (BLTP2 would read 0 where GTEx's KIAA0100 row is 50.9). File-wide, 113 HPA Ensembl ids have a GTEx row only under the Ensembl id, 59 of them at 1 TPM or more in a GTEx brain tissue (33 at 10 or more). This was not checked on a built graph, so how many nodes it touches is unknown. Do you want (i) the session to count the affected nodes on the first build with item 37b and bring the number back, (ii) the build to also try the Ensembl id HPA gives for the symbol before reporting a gene as missing from GTEx (still one method for the feature, but a build change), or (iii) nothing, the rows staying missing?

## Refusals
[]

## Independent check: verdict sound, blocking 0
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/decision_9166_recount_check_2026-12-08.check.md

Ran on Fable 5.2 (claude-fable-5-2). Verdict: sound. Nothing is blocking; there are six minor findings, each fixable in the record by a sentence.

What was checked:
- **Scripts:** the record's three scripts, rerun on the two files, give output byte-identical to the saved outputs.
- **Figures:** my own count, written without pandas, reproduces every figure in the row and the record.
  - Per symbol: 2,833 / 1,283 / 1,051 / 232, and the 232 split 51 / 15 / 166, so 1,066 disagree, 51 agree and 166 are undetermined.
  - Per Ensembl id: 2,834, the doubled gene being TMSB15B.
  - All example values (NANOG, SHOX, BLTP2 = KIAA0100 at 50.904, SLC6A4, SLC6A2) are in the files as stated.
  - Spearman 0.826 / 0.852 and the same-region and within-source values match.
  - Best single HPA cut is 3.6 TPM with 1,874 disagreements (1,163 + 711), searched over every distinct HPA value.
  - Quantile cut 4.4 TPM with 242 genes; isotonic fit R^2 0.726 with 269 genes more than ten-fold off.
  - Confirmed by the rerun only, not recounted by me: the other matching rules of section 3, three of the four Kendall values, and the three benchmark isotonic fits.
- **Files:** the HPA hash equals the pin at line 169 of scripts/fetch_raw_sources.sh; the GTEx file has no pin there, as the record says.
- **Quotations:** every quoted phrase of row 9.166 and of the owner is in the row on origin/main (5a6cd996, fetched during the check); the saved row copy is byte-identical.
- **Code and earlier counts:** the record's statements about the loader on item37b-ready (9aa2b720), the Opus recount and the 7 December count hold.
- **Sources:** the record reads no new source, relies on no new licence, curates no value by hand and cites no paper, so there was nothing to verify for licences, second sources or peer review.
- **Brief and rulings:** every question in the brief is answered and no section is missing. The record rules nothing; the owner's ruling of 7 December is carried correctly and not reopened, and the row wording and the renamed-gene lookup go to the owner as two questions with options.

One measurement of mine strengthens the record's reading: the largest cross-source Spearman over all 143 region-by-tissue pairs (0.860) is below the smallest within-source value (0.872 inside GTEx, 0.930 inside HPA).

The minor findings: the GTEx hash is in fact recorded in the item 37a build record of 6 December and matches; option (c) of question 1 should say what it leaves in the row; the benchmark rests on one chosen pair and one phrase says "methods" where "sources" was measured; two points in the proposed row wording; three of the 15 "renamed" genes are unnamed in GTEx; and the record is not yet in the documentation registry.

No page was fetched, no permission request was made, and no text addressed to an AI assistant was met. Nothing was committed. I wrote only the check report and its progress log; the log is at /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/decision_9166_recount_check_2026-12-08.check.progress.md, with the same log at /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S6_9166_recount_check.check.progress.md. My scratch scripts and outputs are in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S6_check_work/.

## Fix after the check (fixed: None, model None)
None

Remaining: None
