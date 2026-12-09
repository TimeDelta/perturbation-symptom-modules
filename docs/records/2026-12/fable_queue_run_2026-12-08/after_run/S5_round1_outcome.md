# S5: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.md
Model: claude-fable-5-2 (Fable 5.2); complete: True

## The pass's summary
Ran on Fable 5.2 throughout, no fallback. All four checks are written and record E is assembled; nothing was committed and no record under check was edited.

**Where things are.** In `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/`: the five records, their `.bib` drafts and `.progress.md` files, and four `<record>.check.md` files. Originals are in scratch `records_1207/`. My scripts and fetched pages are in scratch `fable_queue_1208/S5_work/`.

**Verdicts: A, B, C and D each hold with corrections.** Every correction and missed item of the 7 December checks is applied where each record says, and every quotation that can be opened is in its source word for word. The corrections that matter:

- **A (compartment tracking), F1 to F9.**
  - F1 proposes the dated wording and marks section 7's six questions against row 9.135 at `5a6cd996`: question 1 ruled, 2 ruled in part, 3 overtaken, 4 to 6 open.
  - Lu 2008's full text was requested again with the same result (connector empty; Europe PMC HTTP 500 or timeout).
  - Persi's Fig. 1c was read a second time by eye and agrees with the table within 0.1.
  - Licences are now quoted for Chan, Persi, Yoon and Lowe; Talley, García-Moreno, Jenkins and Lu stay unverified.
- **B (isozymes and BRENDA), B1 to B10.**
  - B2: the counts 3,408 / 1,633 / 1,615 / 619 reproduce only over all 5,041 protein entries. Over the 4,998 whose organism is exactly "Homo sapiens" they are 3,407 / 1,591 / 1,586 / 618, so the sentence about accession-less "Homo sapiens" entries is not what was counted.
  - The two unchecked counts, 84,060 and 65,066, reproduce.
  - Jenkins 2009's two sentences are confirmed in a saved full text, so they are no longer Consensus-only.
  - PMC40179 is Van Hove 1996 and PMC2838321 is Sun 2010, confirmed on Europe PMC.
  - Martiniuk 2023 is rightly excluded (posted 28 December 2023, no published version).
- **C (predictors), C-1 to C-9.**
  - Seq2pHopt's code is GPL-3.0 (LICENSE at commit `4753678`). Venus-DREAM's README says MIT but the repository has no licence file.
  - pHoptNN's Zenodo deposit lists three licences (CC BY 4.0, Apache 2.0, MIT) without saying which file each covers.
  - The Caution letter is now saved from Europe PMC and both quotations are confirmed.
  - C-4: the count "six in 28" rests on two works of undetermined review alone, which the 2 December rule does not provide for.
  - Every number I recomputed from the CatOpt files reproduces. The prediction files match the test set by sequence, so the swapped sub-range sentences are more likely an error in the paper's text.
  - Both 2026 preprints are confirmed recent and unpublished.
- **D (label-view audit), D1 to D4.**
  - 126 of 140 quoted passages are in the repository at `f79c98c4`; the other 14 are the passes' own phrases.
  - Every absence claim holds as worded on `origin/main`. Among the 65 commits since `f79c98c4`, none adds a scored real-label run; test 1 of 9.162 is planted worlds only.
  - Nothing found bears on "close as none" beyond the record's own section 7, question 1.
  - `6d7d7d61` is 12 October 01:27 UTC, not 11 October.
  - One page neither pass names, `special_population_carrier_signal.md`, reads a label table; its AUROC is of the binding protein, not of symptoms.
  - `field2007bootstrapping` agrees with Crossref and OpenAlex.

**Across A, B and C:** eleven bibliography keys recur with different field form (B's style differs from A's and C's). I propose one entry per key in A's and C's form. No key collides with `docs/references.bib` on main.

**Record E** is assembled from parts 1 to 3, with:
- a new section 9 (sources by key, how each was read, licences, saved pages);
- the paragraph dated 8 December 2026 on the controls' build, which states no result;
- one sentence corrected ("No source refused the reader" was untrue of the writing step);
- its working log assembled from the three existing logs plus mine.

It carries the log's findings: Wieland's two sentences are from the authors' arXiv version 2, Rothenberg's from OpenAlex's abstract, Pacini's from MDPI's page. **Record E is new text and needs its own independent check before the session files it; I did not check it.** Its `.bib` head comment says 19 entries (14 PubMed) but holds 20 (15 PubMed); I left the draft as it is and said so in section 8.

**Refusals met and respected:**
- `www.nature.com` article page of Gado 2025: robots disallows.
- `www.sciencedirect.com` and `www.elsevier.com` guide for authors: HTTP 403.
- `www.degruyterbrill.com` (Kornhuber 2015): HTTP 202 without the article, twice; treated as not served.

**Still transient after several tries:** Europe PMC full-text XML for PMC2911520, PMC2295207, PMC6243250 and PPR679815.

No page text addressed to an AI assistant was found. Nothing of the owner's went into a request.

## The pass's next step
The brief is done. What remains for the session:

1. Start an independent Fable check of record E (`ph_optimum_identifiability_controls_2026-12-07.md`): its section 9, the paragraph dated 8 December 2026 and the assembly are unchecked new text.
2. Apply, or have a later step apply, the proposed corrections in the four `.check.md` files (A: F1 to F9; B: B1 to B10; C: C-1 to C-9; D: D1 to D4). None was applied by this pass.
3. Merge the bibliography drafts to one entry per key (eleven keys differ in form between B and A/C).
4. Put the owner questions to the owner before filing.
5. Retry the Europe PMC full texts that were still answering HTTP 500 or timing out (PMC2911520, PMC2295207, PMC6243250, PPR679815) if the Consensus-only sentences of Lu 2008, Loell and Nanda 2018 and Gado 2025 are to be confirmed.

## Owner questions it raised
1. Record A, section 7: do the proposed marks read row 9.135 as you mean it? In particular, is the first fallback the same protein in another species only (not an EC class or a paralogue), and does pooling the near-neutral compartments now matter only for the starting value?
2. Record A, questions 5 and 6 (measuring the error of 'optimum = compartment pH' on the project's own graph; recounting '15 of 31 non-lysosomal enzyme classes', which row 9.135 still carries): are they still wanted now that the compartment's pH is only a starting value?
3. Record B: the row says 'curate per protein'; the record proposes one row per (protein, reaction or substrate, direction). Is that finer key wanted?
4. Record B: from which species may the 'different species' fallback be taken, and is the species recorded on the row? The record's six comparisons split three agree, two differ, one roughly.
5. Record C: may the count 'six of 28 extreme entries inconsistent' stay in a record when it rests on two letters of undetermined review alone and is flagged as such, or is it dropped until a refereed source carries it (the rule of 2 December 2026)?
6. Record C: does a sequence- or structure-based predictor have any place beside the fallbacks ruled on 7 December 2026 (for example as a starting value), or none? Row 9.135 is silent.
7. Record D: row 9.165 (6) is closed as 'none', and the record lists 14 choices that the repository's own words link to real-label scores of October 2026. Does the row gain a pointer to this record (its option b), or does the closure stand as written?
8. Record A's and B's saved full texts of Talley 2010, García-Moreno 2009, Jenkins 2009 and Coant 2017 carry no open licence. I propose they are not committed with the records; do you want them kept somewhere outside the repository?

## Refusals
[
 "https://www.nature.com/articles/s42256-025-01026-6 (Gado et al. 2025, version of record): the site's robots file disallows the address for automated readers; respected. Address for the owner to open: https://doi.org/10.1038/s42256-025-01026-6",
 "https://www.sciencedirect.com/journal/advances-in-biological-regulation/publish/guide-for-authors: HTTP 403; respected",
 "https://www.elsevier.com/journals/advances-in-biological-regulation/2212-4926/guide-for-authors: HTTP 403; respected",
 "https://doi.org/10.1515/hsz-2015-0109, redirecting to www.degruyterbrill.com (Kornhuber et al. 2015): HTTP 202 with no article, twice; treated as not served and not pursued by another route",
 "www.sciencedirect.com (version of record of Wieland et al. 2021): HTTP 403, met by the writing step on 7 December 2026 and recorded in record E; not requested again"
]

## Independent check: verdict sound, blocking 0
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.check.md

Sound: nothing blocking, eight minor corrections with proposed text in the check file. The record was not edited; only the check report and its progress log (beside it, `...check.progress.md`) were written.

What was checked and held:
- **Quotations:** all 84 quotations (12+ characters) were placed with my own search script. Full-text quotations of Moreno-Sánchez, Wilson and Collins, and Gutenkunst were confirmed in the saved copies and again in Europe PMC XML fetched today; Heuett in the saved XML; Wieland's sentences in the saved arXiv v2 PDF; Pacini on the saved MDPI page; Rothenberg in OpenAlex's abstract. Abstract quotations are in the saved Europe PMC records and in PubMed's abstracts read today.
- **Consensus-only quotations:** the Li and Janson sentences and the Brocklehurst full-text sentence, which had no copy, are now confirmed (arXiv:2409.09951v1, saved; Consensus full text of the Brocklehurst article, not saved as a file). The pass's original Brocklehurst string, which correction K3 treats as not found, is in the article's full text.
- **Repository:** every quotation and line number is right at `f79c98c4`; the quotations marked `6c70cdfa` and `5a6cd996` are in row 9.135 at those commits.
- **Count:** the saved script rerun on `Human-GEM.yml` (2.0.1, SHA-256 matches) gives output identical to the record's block. The arithmetic and the two-compartment algebra recompute.
- **Identifiers and bibliography:** according to PubMed, all 15 PMID-bearing works and the two reused entries carry the PMIDs, PMC ids, DOIs, journals, volumes and pages the record gives; the five others agree with the saved Crossref and OpenAlex records. The draft has 20 entries, every key is cited, and none collides with `docs/references.bib` on `origin/main`.
- **Licences:** the two quoted licence sentences (Heuett, Pacini) are on their pages. The four works the record names unverified were read as sentences today; replacement text is in E1.
- **Peer review:** no preprint is relied on; the workshop paper is cited alone nowhere.
- **Brief and rulings:** every part the brief asks for is present, including the dated paragraph, which states no result of the controls run. The earlier check's K1 to K7 and M1 to M6 are applied where the tables say. The owner's words are as row 9.135 holds them, and the record rules nothing.

Two points for the owner rather than the record: whether an unread journal review policy makes Rothenberg, Pacini and Wieland works of undetermined review under the rule of 2 December 2026 (E6), and section 7's questions 3 and 4, which are in no decision row (E5).

Still unconfirmed: the version-of-record wording of Wieland's two sentences and the proceedings wording of Li and Janson's (both confirmed in authors' arXiv versions only); item M1's gate trade is not traced through the pooling path.

One Europe PMC request timed out and was read on the second request. No refusal was met, no page text addressed to an AI assistant was found, and no permission request was made (unanswered_requests: none).

## Fix after the check (fixed: None, model None)
None

Remaining: None
