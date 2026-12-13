# Recheck of the fixes of 12 December 2026 to the clearing-enzyme coverage record

**Class: record. Written 12 December 2026 by a verification pass on Fable (model stated by the system prompt: Fable
5.2, `claude-fable-5-2`). It rules nothing and changed nothing but this file and its log
(`clearing_enzyme_coverage_2026-12-08.recheck1212.progress.md`).** It checks the fix pass's corrections (log
`clearing_enzyme_coverage_2026-12-08.fix1212.progress.md`) to the block "Added 12 December 2026 (rounds 14 and 15, on
Fable 5.2)" of `clearing_enzyme_coverage_2026-12-08.md` against the four findings B1 to B4 of the check of that block.
Files were read by short scripts printing counts, identifiers and the lines in question. No graph was built or
measured; nothing here is a measurement on any graph. No source outside the repository was read and no search run.

## Result

**All four findings are fixed, and each correction agrees with its source. Nothing is blocking.** Five small points
are left, none changing a count or a question's options (last section).

## B1. Hydroxybutyrate's label names enzymes: fixed

- The saved openFDA response holds both quoted sentences word for word (compared after whitespace normalisation; the
  first once, the second seven times across the labels in the response). File:
  `/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_2026-12-08_p5/f882392ec581fbf9.txt`, SHA-256
  `f882392ec581fbf9cbf991c7b076cb5e740825719b1e6fa1e53e0c2815c57e8d`, which is the hash on line 277 of
  `pages_index.tsv` (request of 2026-12-08T02:43:01Z, generic name "sodium oxybate"; brands in the response: Lumryz,
  Xyrem, Sodium Oxybate).
- No pattern holds a dehydrogenase word: `grep -i dehydrogen` gives nothing in `fetch_sources.py`, `fetch_ema.py` or
  `fetch_label_retries.py`.
- The CSV row is as the block says: line 186, `none named`, `unknown`, "none read", from `curation_batch1.txt` (its
  line 160). The CSV's MD5 is still `43716bfcacdccc8b2856ab41d8619230`, so the fix pass did not touch it.
- Xyrem's EMA entry holds two sentences, one on CYP inhibition by the medication and one on urinary excretion;
  neither names a clearing enzyme, as the block says.
- Hydroxybutyrate is in neither `unsourced_sweep_digest.txt` nor `epmc_unsourced_sweep.py` (no match for the name,
  "oxybate" or "GHB"), so the statement that no literature search was made holds.
- Counts in the block now agree everywhere they occur: section 9.2's groups are ten, two, twenty-three and twelve,
  which sum to the heading's forty-seven; "Family-level attributions" says ten; O11's heading, list and option (b)
  say ten; 12.2 item 6 names the search and the extraction rerun as owed; 12.2 item 12 names the wrong row. No
  "nine" or "three" for these groups is left except inside the dated notes that say what was first written.
- The fix's added statement that succinic semialdehyde dehydrogenase acts on the metabolite and not on the medication
  follows from the quoted sentence.

## B2. Apomorphine has no EMA document: fixed

- `ema_extract.jsonl` (70 entries): of the seventeen `none` medications, nine have `read` true with status 200,
  and they are the nine the block lists (eptinezumab, levetiracetam, memantine, paliperidone, pramipexole,
  pregabalin, varenicline, vigabatrin, ziconotide). Ziconotide (Prialt) has an empty sentence list. Apomorphine's one
  entry is brand "kynmobi", `read` false, status 404, requested 2026-12-08T02:59:38Z. The other seven have no entry.
- Section 9.3, O12's apomorphine bullet and 12.2 item 5 all say nine, state the request as a failed route and say a
  second source is owed and untried. No "ten" for this count is left outside the dated notes.

## B3. Tramadol's committed reason: fixed

- `configs/drug_clearing_enzymes.csv` (44 rows, 21 with `gives_an_edge` False): twelve carry "no direction stated",
  and they are O10's twelve (CYP2D6 with amitriptyline, amoxapine, amphetamine, clomipramine, desipramine,
  donepezil, imipramine, nortriptyline, paroxetine, risperidone and venlafaxine; CYP2C19 with diazepam). Tramadol
  has two rows (ultrarapid and poor metabolisers) with the reason the block quotes, word for word; the string is set
  at line 108 of `experiments/build_drug_clearing_enzymes.py`.
- O10 now says the committed builder already excludes tramadol for that reason, that option (a) for tramadol would
  reverse a committed exclusion and (b) keeps it, and that the lean to (c) stands.

## B4. Batch F is unverified: fixed

- Sections 9.1, 12.2 item 1 and 12.3 (the row for rounds 1 to 7) each carry the caveat.
- The two fragments quoted from round 8's log are in `clearing_enzyme_coverage_2026-12-08.progress.md` (lines 409 and
  416). That rounds 2, 4, 5 and 6 re-verified model-uncertain work is in the log (lines 139, 254, 303 and 337).
- This recheck did not read the batch-F abstracts either. The gene and role cells of section 9.1's table remain
  unchecked, as the block now says.

## Scope of the fix

- `git diff HEAD` on the record shows insertions after line 567 only, so nothing above the block was changed. The
  block holds 14 "Corrected 12 December 2026, fix pass" markers, none above it.

## Left over, none blocking

1. **Section 0 of the block was not touched.** Its "read first" summary says of batch F "the rows were determined in
   round 7 and are not written" with no caveat, and "thirteen committed rows" for O10. It points to section 9.1 and
   O10, which carry the corrections, and the finding named sections 9.1, 12.2 and 12.3 only. One clause in section 0
   ("unverified, section 9.1") would close it.
2. **Round 9's partial views of batch F are not mentioned in section 9.1.** The pass log (line 446) records that
   round 9, on Opus 5.5 under the waiver, viewed sentences for pilocarpine, prilocaine and propoxyphene and marked
   the views MODEL-UNCERTAIN. Section 9.1 names only the stopped attempts of rounds 8 and 13. "No round has
   re-verified them" stays true, since the round's own log does not count those views as verified.
3. **"Thirteen committed rows" in O10's heading is thirteen pairs over fourteen rows**; the correction beneath says
   so.
4. **The saved label's path is given relative** (`data/raw/public_pages/...`). The file is in the main checkout
   and not in the `fable-queue-1212` worktree, as for the pass's other saved pages.
5. **Five prose lines of the block are longer than 120 characters** (the longest outside a table is in 12.2 item 1);
   layout only.

Still owed, as the block itself lists and unchanged by the fix or by this recheck: the CSV row for hydroxybutyrate
(12.2 item 12), its literature search and the extraction rerun with a wider pattern (item 6), a second source for
apomorphine (item 5), and the re-verification of batch F against its saved abstracts (item 1).
