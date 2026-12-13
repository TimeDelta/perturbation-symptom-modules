# Progress log: applying the check's minor findings to `ph_optimum_identifiability_controls_2026-12-07.md`

Fix pass, 8 December 2026. Model stated by the system prompt: Fable 5.2 (`claude-fable-5-2`), a Fable model, so the
pass proceeds.

- Step 0. No earlier fix log and no `S5-E_round2_prefix` folder existed. Copied the record, its `.bib`, its
  `.progress.md` and the check report as they stood to the session scratch folder
  `fable_queue_1208/S5-E_round2_prefix/` before any edit. Read the check report whole: verdict sound, eight minor
  findings E1 to E8. Next: read the record, then re-check each finding against its source.
- Step 1. Read the record whole (674 lines) and its brief (`S5_records_1207_checks_and_identifiability_record.md`).
- Step 2 (E1, re-read). The check's saved copies in scratch `fable_queue_1208/S5E_check_work/pages/` hold the licence
  elements exactly as E1 quotes them: PMC2000971 (`fbd8caac2ec20b29.txt`: "This is an open-access article distributed
  under the terms of the Creative Commons Attribution License, which permits unrestricted use, distribution, and
  reproduction in any medium, provided the original author and source are properly credited.", no version named);
  PMC2447884 (`ded337e107cd32c2.txt`: "This is an open access article distributed under the Creative Commons
  Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the
  original work is properly cited."); PMC6879303 (`dad14d83e67c77ec.txt`: "This article is distributed under the terms
  of the Creative Commons Attribution License, which permits unrestricted use and redistribution provided that the
  original author and source are credited.", the licence name linked to http://creativecommons.org/licenses/by/4.0/);
  arXiv abs page of 2102.05100v2 (`693e2877ced46a2c.html`): link to licenses/by/4.0/ titled "Rights to this article".
  Own re-fetch with `experiments/read_public_page.py` into
  `ph_optimum_identifiability_controls_2026-12-07_pages/fix_step/`: PMC2000971 XML read 06:53:38Z, SHA-256 fbd8caac...
  (identical to the check's copy); PMC2447884 XML read 06:54:22Z, SHA-256 ded337e1... (identical). PMC6879303 and the
  arXiv page still being fetched (slow host answer); see step 2b. E1 is real.
- Step 3 (E2, Li and Janson). Own text extraction (pdftotext) of the check's saved PDF `0ee61fb02369dc97.pdf`
  (arxiv.org/pdf/2409.09951, SHA-256 0ee61fb0...): both sentences are in the introduction word for word, with a
  typographic apostrophe in "component's". The saved abs page says "Submitted on 16 Sep 2024", [v1], and its licence
  link is arXiv's non-exclusive distribution licence 1.0 (licenses/nonexclusive-distrib/1.0/), which grants no right
  to redistribute: that PDF is therefore NOT copied beside the record (E8); its sidecar with address, time and SHA-256
  is. Next: Brocklehurst and Dixon in Consensus's full text.
- Step 4 (E3). `ph-controls-1207` is a local branch; `experiments/ph_optimum_planted_controls.py` is on it and not on
  `origin/main` (5a6cd996 today). E3 is real: sections 0.1 point 4, 6 (first paragraph and "Order") and 8 say no
  harness exists.
- Step 5 (E5). Row 9.135 at `origin/main` = 5a6cd996: "open: the learned width's start and bounds (after the curation
  pass), whether the weight is rescaled to 1 at rest, whether the deviation term is made live". E5 is real.
- Step 6 (E6). The `.bib` draft's notes of rothenberg1971identification, pacini2022identification and
  wieland2021structural each say "the journal's review policy was not read"; the record's Peer review paragraph does
  not. Pacini's note 3 still to re-read on the saved MDPI page.
- Step 7 (E7). Encoder at f79c98c4, docstring at line 1012: "edge_weight (decision 4.11, built 14 October 2026) is a
  per-edge magnitude, item 13's conductances among them." The encoder's `nn.Parameter`s there (lines 505-976) are per
  node type, per compartment, per channel, per relation; none per edge. E7 is real.
- Step 2b (E1, own re-fetch finished). PMC6879303 XML: first request timed out (transient, 06:54:58Z); repeated on the
  same host, read 06:56:36Z, SHA-256 dad14d83... (identical to the check's copy), licence element as E1 quotes it
  with the link to creativecommons.org/licenses/by/4.0/. arXiv abs page 2102.05100v2 read 06:56:02Z, SHA-256
  693e2877... (identical): `licenses/by/4.0/" title="Rights to this article"`. All four saved with sidecars in
  `..._pages/fix_step/`.
- Step 8 (E2, Brocklehurst and Dixon). Consensus full-text tool by DOI 10.1042/bj1550061 (Consensus id
  w:4d152ffa-...; a scan, 41,431 characters, first 39,948 read): introduction, "Such profiles need not be symmetrical
  bell-shaped curves, and will in general provide apparent pKa values composed of free-reactant dissociation
  constants, ..."; under "(3) The pH-dependence of kcat/Km", "(a) General", last sentence: "One result ofthis analysis
  of Scheme 1 is that eqn. (16) suggests that the pHdependence of kC,1./K, need not conform to a symmetrical
  bell-shaped curve (see below)." (OCR as returned). Both passages saved as returned in
  `..._pages/fix_step/consensus_brocklehurst1976_passages.txt`. E2 is real on both works.
- Step 9 (E6, Pacini). Saved MDPI page `d25a17de0d7a7a15.html`, note 3: "As a referee has pointed out, necessary and
  sufficient conditions for (local) identification require different assumptions." Present word for word. The licence
  sentence is there as the record quotes it. E6 is real; whether an unread journal policy makes a work one of
  undetermined review is a question for the owner, not answered here.
- Step 10 (E4). Section 5's table rows: 1 recovery, 2 information matrix (Rothenberg, Pacini), 3 sloppiness (only
  Wieland's abstract sentence, confirmed by the earlier check), 4 profile likelihood (Wieland sentence not returned),
  5 ITRP, 6 ablation by refit (Wieland's second sentence). K5 concerns rows 2, 4 and 6. E4 is real.
- Step 11 (E8). Copied the saved pages beside the record into
  `ph_optimum_identifiability_controls_2026-12-07_pages/` (99 files, 7.6 MB): `pass_saved/` (3 connector full
  texts), `check_saved_verify/` (Heuett XML), `writing_step/pages_epmc|pages_crossref|pages_openalex|pages_fulltext`
  and `fetch_E.log`, `assembling_step/`, `record_check/` (the check's five pages; its PDF of Li and Janson's arXiv
  version is left in scratch because arXiv's non-exclusive licence grants no redistribution; the sidecar with its
  address, time and SHA-256 is copied), `fix_step/` (this step's four re-reads and the Consensus passages). The
  sidecars' `saved_as` fields still name the scratch paths the files were first written to. Largest file: Wieland's
  arXiv PDF, 4.4 MB, CC BY 4.0. All eight findings re-checked: all real, none disputed. Next: apply E1 to E8 in the
  record by anchored replacement, then write the corrections section.
- Step 12. Applied E1 to E8 to the record by uniquely-anchored replacement (script in scratch `fable_queue_1208/S5E_fix_work/apply.py`, every anchor asserted to occur once) and wrote the section "Corrections after the check (8 December 2026)". Next: the two notes of the .bib, then a verification pass over the edited record (quotation search, forbidden word, diff against the prefix copy).
- Step 13. Read arXiv's licence page (`arxiv.org/licenses/nonexclusive-distrib/1.0/`, redirected to `.../license.html`,
  read 06:58:57Z, SHA-256 1991765e..., saved in `..._pages/fix_step/`): "I grant arXiv.org a perpetual, non-exclusive
  license to distribute this article." Quoted in section 9's licence bullet for `li2024optimal`. Tidied the E3 pointer
  in section 6 (one dated parenthesis at the end of its first paragraph instead of two brackets in a row).
- Step 14. `.bib` draft: a dated sentence added to the notes of `pacini2022identification` and
  `wieland2021structural` (each said the licence "was not verified on the article"); two lines changed, braces
  balanced, 20 entries. No other companion file changed. The `.progress.md` of the record and the check report are
  untouched (no finding is disputed, so no line is added under the report).
- Step 15. Verification of the edited record: diff against `S5-E_round2_prefix/` removes only the lines the eight
  corrections and the three consequent edits replace; quotation marks paired (272); no use of the excluded word for a
  therapeutic compound. Not done: the edits have no independent check; `docs/open_decisions.md`, `configs/`,
  `docs/references.bib`, code and the study sheet untouched; nothing committed.
- Done. For the session: (1) E6's question for the owner (whether an unread review policy of an established journal
  makes a work one of undetermined review; if so Rothenberg plus Pacini needs a third source or a derivation);
  (2) whether the `_pages` folder (7.6 MB, one 4.4 MB CC BY PDF; Europe PMC index records that carry abstracts) is
  committed with the record; (3) the new document and folder are not registered in
  `configs/documentation_registry.json` (not this step's to edit); (4) section 7's questions 3 and 4 have not been
  put to the owner.
- Step 16. Rewrapped two long lines of section 9's "Saved pages" paragraph (no word changed). End of the fix step.
