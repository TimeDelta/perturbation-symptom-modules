# Check of ph_optimum_identifiability_controls_2026-12-07.md: progress log

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Fable; proceeding. Started 8 December 2026.

## Step 0
- Read the brief (S5_records_1207_checks_and_identifiability_record.md) and the S5 progress log whole. Record E is 673 lines; reading it in three parts. No earlier check file or check log exists for E.
- Next: read record lines 1-260.

## Step 1
- Read record lines 1-486 (status, added paragraph, sections 0-6). Saved copies located: label_audit_ph_control_1207/saved (PMC2000971, PMC2447884, PMC6879303 connector texts), saved_verify/ee680673631d593b.txt (Europe PMC XML, Heuett), records_1207/work_E/pages_{epmc,crossref,openalex,fulltext}, fable_queue_1208/S5_work/pages_E.
- Next: read sections 7-9; then own quotation search.

## Step 2 (quotation search, own script)
- Read record whole (673 lines). Work folder: scratchpad/fable_queue_1208/S5E_check_work (repo files exported at f79c98c4, 6c70cdfa, origin/main 5a6cd996; tools/quotes.py is my own search; wieland_own.txt = my pdftotext of the saved arXiv PDF; pacini_own.txt = my tag-strip of the saved MDPI page).
- 200 double quote marks (paired), 84 quotations of 12+ characters. Every quotation from a source or the repository placed, except those resting on Consensus text with no copy (Li and Janson x2; Brocklehurst "Such profiles need not be symmetrical bell-shaped curves"), which are in the check report (verify.md) only.
- By hand: Heuett both sentences in Europe PMC XML (saved_verify/ee68...); Moreno-Sanchez four passages in saved/PMC2447884.txt (double marks around "limiting"; equation (11) set on its own line, as the record says); Wilson both in saved/PMC6879303.txt; Gutenkunst sentence and "collection of 17 systems biology models" in saved/PMC2000971.txt; Wieland three sentences in arXiv v2 PDF (line break "re-/optimisation", as the record says); Pacini two fragments and the licence sentence in the MDPI page; Rothenberg whole sentence in OpenAlex abstract (work_E/pages_openalex/54bc...); Heuett licence sentence in the XML licence element.
- Abstract quotations (Acerenza, Small, Kholodenko, Zakhartsev, Luzia, Brocklehurst abstract, Raue, Kreutz, Vinnakota, Wu): all in the saved Europe PMC records (work_E/pages_epmc, S5_work/pages_E).
- Repository at f79c98c4: every cited line number right (encoder 289-292, 325-326, 745, 1226-1231, 1233, 1250, 1258, 1573-1574; study sheet 192, 194, 196, 345; open_decisions 256; run_main_model 1505, 2140; batch 58-59, 330-338; noisy_or 81-83; resting pH table). Row quotes marked 6c70cdfa are in the row there; quotes marked 5a6cd996 are in the row at origin/main.
- Human-GEM.yml: SHA-256 3b9449... matches; line 289345 "i: Inner mitochondria"; version 2.0.1. Count script rerun (19 s): output identical to the record's block. Arithmetic (table of section 2, -0.386, 1.56, 73.7%/26.3%, 602, 150) recomputed: right. Two-compartment algebra rederived: right.
- eb838355: 2026-12-07T15:25:18Z, on local branch ph-controls-1207. f79c98c4 15:03 UTC; 6c70cdfa 15:48 UTC, one commit after f79c98c4; ebd7f8a2..f79c98c4 two commits, 9 files (none the encoder; open_decisions.md 2 lines).
- Next: row 9.135 at main vs section 7; diff record vs parts; verify.md K/M items; bib; try independent copies of Li and Janson, Brocklehurst; licences of the three "unverified as prose".

## Step 3 (identifiers, bibliography, fresh sources)
- Read E_identifiability_control.verify.md whole (K1-K7, M1-M6) and set each against the record's tables 0.2 and 0.3: every correction and missed item is where the tables say; K5's "third row" of section 5 holds nothing K5 concerns (rows 2, 4 and 6 do) - minor.
- Row 9.135 at origin/main 5a6cd996 read whole (saved S5E_check_work/repo_main/open_decisions.md line 256): the owner's words the record quotes are there as quoted; the open points the 8 December paragraph quotes are the row's status cell word for word.
- Diff of the record against work_E/part1+2+3: three changes only (the refusal sentence; the 8 December paragraph; gap lines + section 9). Record in the worktree is byte-identical to the staging copy; so is the .bib.
- PubMed connector, get_article_metadata for the 15 PMIDs of section 9 plus 4148886, 4830198, 7672373 (8 Dec): every PMID, PMC id, DOI, journal, volume, issue and page range of section 9 agrees; Fell, Kacser and Burns (both records) and Heinrich and Rapoport have no abstract. Saved Europe PMC records (work_E/pages_epmc) agree too. Crossref and OpenAlex saved records agree with the five non-PubMed entries and wu2026pet.
- Bib: 20 entries; every key cited in the record has an entry or is ref32_kacser1973 / ref33_heinrich1974 (both on main); every entry is cited; no key collides with docs/references.bib at 5a6cd996.
- PubMed connector full text PMC1172802 (Brocklehurst): "PMC sent no full text". The excerpt sentence stays resting on Consensus text.
- read_public_page.py, saved in S5E_check_work/pages: Europe PMC fullTextXML PMC2000971 (fbd8caac...), PMC6879303 (dad14d83...), PMC2447884 (timed out once, transient; second request read, ded337e1...); arxiv.org/abs/2409.09951 (a5351369...), arxiv.org/abs/2102.05100v2 (693e2877...), arxiv.org/pdf/2409.09951 (0ee61fb0...).
  - Li and Janson: both quoted sentences word for word in arXiv:2409.09951v1 (16 Sep 2024), introduction (typographic apostrophe in "component's"). The authors' version, not the proceedings text.
  - Gutenkunst, Wilson, Moreno-Sanchez: every quotation of the record found again in these fresh copies. Licence elements: Gutenkunst "This is an open-access article distributed under the terms of the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original author and source are properly credited." (no version stated; the record's "CC BY 4.0" is the connector's); Wilson "This article is distributed under the terms of the Creative Commons Attribution License [link http://creativecommons.org/licenses/by/4.0/], which permits unrestricted use and redistribution provided that the original author and source are credited."; Moreno-Sanchez "This is an open access article distributed under the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited."
  - arXiv 2102.05100v2 abstract page: licence link http://creativecommons.org/licenses/by/4.0/ ("Rights to this article"); related DOI 10.1016/j.coisb.2021.03.005.
- Dated paragraph: branch ph-controls-1207 local; experiments/ph_optimum_planted_controls.py on it; eb838355 = "Skeleton of the planted pH-optimum controls 2 and 3 (9.135), with the criteria stated before the run", 15:25:18 UTC; ph_controls_1207/results.md names controls 2 and 3 = report's C1 and C2 and says the criteria are "not ruled by the owner"; earliest run log in that folder 16:24 UTC. The record states no result of the run.
- Repository searches rerun at f79c98c4: calibrate_ph_sensitivity only at encoder 291 (comment) and 1258 (definition) outside tests; experiments/*.py matching ph_proton|compartment_ph|ph_activity = the four files named; no run_planted_*.py matches; simulate_edge_gate_recovery.py exists. Encoder holds no learned per-edge parameter (edge_weight is a fixed per-edge magnitude).
- No page text addressed to an AI assistant met. No permission request made; none unanswered.
- Next: write the check report.

## Step 4 (last sources; report written)
- Consensus get_full_text, doi 10.1042/bj1550061 (Brocklehurst and Dixon 1976), read 8 Dec; a scan, no file saved. Introduction: "Such profiles need not be symmetrical bell-shaped curves, and will in general provide apparent pKa values composed of free-reactant dissociation constants, ..." Section (3)(a): "eqn. (16) suggests that the pHdependence of kC,1./K, need not conform to a symmetrical bell-shaped curve (see below)." So both the earlier check's string and the pass's string are in the article.
- origin/main 5a6cd996 has no experiments/ph_optimum_planted_controls.py (branch only).
- Saved MDPI page of Pacini 2022, note 3: "As a referee has pointed out, necessary and sufficient conditions for (local) identification require different assumptions." No received/accepted dates found in the tag-stripped text.
- git status of the worktree not changed by this check beyond the two check files.
- REPORT WRITTEN: docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.check.md. Verdict: sound, nothing blocking; minor corrections E1-E8. The record itself was not edited.
- Done (8 December 2026).
