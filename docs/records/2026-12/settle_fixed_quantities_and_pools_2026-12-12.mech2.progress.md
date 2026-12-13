# Progress log: mechanical check, round 2, of `settle_fixed_quantities_and_pools_2026-12-12.md` (12 December 2026)

Model: Opus 5.5 (`claude-opus-5-5`), named in the system prompt. Opus work under CLAUDE.md, "Models", item (3).
Checks (a) existence of cited works, (b) quotations word for word, (c) locators. Support is not judged. Writes this
log and `settle_fixed_quantities_and_pools_2026-12-12.mech2.md` only. Scratch: `<scratchpad>/fable_queue_1212/
MECH2-SETTLE-FIXED_pages/` and `MECH2-SETTLE-FIXED_tools/`. No source text is printed to the transcript.

## Step 0 (start)
Read round 1 (`.mech.md`), the recheck (`.recheck.md`) and the fix log (`.fix.progress.md`). Record last written
21:11 UTC (130306 bytes). Next: read the record in full, extract works table and quotations.

## Step 1. Record read in full (lines 1 to 1284); quotations extracted
- The record is uncommitted in the worktree (modified against HEAD `7aef307d`, which holds the pre-fix text, 1131
  lines). The pre-fix text was saved as `MECH2-SETTLE-FIXED_tools/record_HEAD_7aef307d.md` to check the record's
  quotations of its own first wording ("this item first said ...").
- 195 straight-double-quoted spans (`MECH2-SETTLE-FIXED_tools/extract_quotes.py` -> `quotes2.json`). 172 have the same
  text as a round-1 span; 152 of those have a round-1 source mapping, reused. 23 spans are new or changed by the fix.
- Works table: 73 rows (71 of round 1 plus Ferezou 2002 and Puig 2011, folder C).
Next: build the quote plan, run the comparison; resolve all 73 works.

## Step 2. Quotations compared by script (`compare_quotes2.py`, plan `quote_plan2.json`, results `quote_results2.txt`)
- 195 spans: 11 are not quotations (wording words line 33; gene-rule operators lines 818, 960, 1002, 1007; compartment
  code "e" line 700; the record's labels lines 1199 and 1283); 3 are checked by search (graph H display names lines 584
  and 588; the connector's reply line 1159). 181 compared by script.
- 172 word for word (whitespace only) in the source named. All 23 new or changed spans are among them: Tripathy (451,
  546) in A:batch1; Ferezou (837, 839) in C:66fd265cf0cef8f7; Puig (842) in C:5be5cd300454d27f; Huang and Ferrell
  (1071 to 1074) in A:2a066b2cda4dab5c and A:batch1/2; the encoder ("limiting_step", "five reactions ...", "min along
  the path"; lines 921, 923); `brain_expression_descriptors.py` (two cluster-type names, line 882); the nine quoted
  first wordings (lines 58, 234, 285, 465, 474, 475, 879, 978, 992) all in the pre-fix record at HEAD `7aef307d`.
- 9 not exact in the first source tried; second renderings (`plan2_secondary.json`):
  - line 341 and 455 (`membrane_potential.py` comments): word for word once `#` markers are removed. Not a finding.
  - line 814 ("max over routes ..."): word for word in `linear_response_encoder.py`. Not a finding (as round 1).
  - line 904 (Gutknecht): not in the connector copy; word for word in round 1's Europe PMC full text
    (`mech_settle_fixed_1212/pages/ce4d9b85bef5900b.txt`). Round-1 N1 stands.
  - line 907 ("a 59% decrease in EAAT2 protein"): not in Tanaka's abstract; word for word in Zhou and Danbolt (inline
    file and round 1's Europe PMC full text). Round-1 N6 stands.
  - line 208 (Dreyfus): the source writes the ion "Ca(2+)" (both renderings, probe True). Round-1 N2 stands.
  - line 445 (Wilson and Kawaguchi): the abstract reads "form -71 to -40 mV" (probe True; "from -71 ..." False). The
    quotation silently corrects the source's typo. Round-1 N3 stands, sharpened.
  - line 522 (the analysis's premise): the source has "so that" (probe True). Round-1 N5 stands.
  - line 595 (Gu): both renderings write "μM" (probe True). Round-1 N4 stands.
Next: (a) resolve all 73 works; then (c) locators new to the fix.

## Step 3. (a) All 73 works resolved
- Europe PMC: one batched lite query of the 73 PMIDs through `experiments/read_public_page.py`, 21:36:03Z, status 200,
  saved `MECH2-SETTLE-FIXED_pages/7dd94e0e3940c8d5.txt` (SHA-256 7dd94e0e3940c8d52f50a61be0391b29609426cb5ad25e9a30582cbbe7fcba24).
  hitCount 73. `compare_epmc2.py`: PMID, PMCID, DOI, year, first author and journal agree for all 73 rows.
- PubMed connector `convert_article_ids` on the 73 PMIDs (response 2026-12-12 16:36:40 server time), saved as
  `MECH2-SETTLE-FIXED_tools/pubmed_idconv2.json`: 41 return PMCID and DOI, equal to the table; 32 return the PMID
  alone, and the table holds no PMCID for those 32. 0 disagreements. Ferezou 2002 (PMC6757992) and Puig 2011
  (PMC3282112), the two works added by the fix, agree on both routes.
Next: (c) locators, starting with the saved pages of the works table (folders A, B, C).

## Step 4. (c) Locators
- Saved pages (`check_copies2.py`): every A:, B: and C: prefix of the 73 rows names a page that exists and carries the
  row's PMID; 0 SHA-256 mismatches over 68 pages (A 50, B 15, C 3); batch1 and batch2 match their meta SHA-256.
  Huang 1996 is in batch2, Tripathy 2015 and Wilson 1996 in batch1, as the rows say.
- Code: `linear_response_encoder.py` line 342 holds "five reactions ..."; lines 333-334 the owner's "min along the
  path ..."; `"limiting_step"` at lines 339 and 341; line 38 "receive the response ..."; line 344 "max over routes
  ..."; `share_extracellular_pool` defined at 1927, docstring 1928, `.mean(dim=2, keepdim=True)` at 1931 (N9 stands).
  `brain_expression_descriptors.py` line 71 maps the two interneuron cluster types to `cortical_interneuron`, line 73
  the two MSN types to `medium_spiny_neuron`. `brain_expression_weights.py`: formula at line 15, half-saturation at 1
  nCPM (lines 12-13), `relative_expression_weights` at line 84. `run_main_model.py:412` is the pool-node line.
- configs/ grep (12 December 2026): sulthiame, sultiame, acetazolamide 0 files; topiramate 4, zonisamide 4. Matches
  the record (line 256-257).
- Graph H (`nax_edge_challenge_1208/chk_H`, 36,896 nodes, 261,059 edges): `MAM02897e` `binds` 16 targets incl.
  `GENE:HTR3A`, `GENE:HTR3B`, `GENE:HTR1A`; display names of `RCT_1296024` and `MAR08474` as quoted.
- Probes (booleans): Tripathy abstract names NeuroElectro; Huang and Ferrell abstract names Xenopus and oocyte
  extracts; Avesar abstract holds 84%, 9%, corticopontine.
- Arithmetic: both check scripts re-run, output byte-identical to the saved `_checks.txt` and `_checks_rest.txt`.
- The record's statements of its first wording checked against HEAD `7aef307d`: O-20b held a bound of 5 and option
  (iii) "(0, 5)"; 6.1 held one row with "4 to 5" on `activates`/`inhibits`; 6.3 item 5 held "about 5". All true.
- Section 7, "six blocking findings": `.check.md` B1-B5 plus `.mech.md` B1 = 6. True.
- Section 7, "Each corrected passage is dated and says what it first read": 17 changed blocks (diff against HEAD)
  carry no date; among them 5.2 item 2 (the attribution itself), 6.3 items 1 and 5, O-20e, the lysosome bullet of
  1.4, F4, O-3e, the Tripathy bullet of 2.3, O-7c, O-7e, O-7f, the 6.1 cascade row and section 0's Q3 and Q7 rows.
  Non-blocking finding (the history is listed in section 7's bullet and the fix log).
- Section 7's times for PMC38339 (21:04, 21:05, 21:06, 21:10 UTC) match the fix log's step 9 summary; the 21:06
  answer is itemised nowhere else, and the reader saves nothing for a failed request, so the times rest on the log.
  The connector reply quoted at line 1159-1160 ("PMC sent no full text for PMC38339") has no saved copy; the fix log
  gives the shorter "PMC sent no full text". Not re-queried (a reply could carry the abstract into the transcript).
- Round-1 N7 (row 19: 0.42 fit, 0.47 the check's interpolation) and N8 (row 37, line 139, the 1.1) re-read: stand.
  N10: inline file (unchanged since 18:42) still lacks the quotations at lines 371, 372, 377.
Next: write the report.

## Step 5. Report written
`settle_fixed_quantities_and_pools_2026-12-12.mech2.md`: nothing blocking; N1 to N10 (round 1, standing, at today's
line numbers) and N11, N12 (new). No other file in the repository was edited. Done.
