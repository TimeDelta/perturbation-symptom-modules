# S5 progress log (checks A to D, write E)

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Fable; proceeding.
Started 8 December 2026. Order: A (continue), B, C, D, then E. Each check file is `<record>.check.md` in
`scratchpad/records_1207/`; copies go to the worktree `docs/records/2026-12/` at the end of each unit.

## Step 0 (8 Dec): read brief, README (both State sections), owner_answers_1208.md
- Brief read whole. README: main at 5a6cd996 per the later State; batch 3 not on main. owner_answers_1208: nothing in
  it touches 9.135 or 9.165 (6) directly (it covers question 14, D1 to D6).
- No earlier S5 log, no check for B, C, D; A's check stopped at step 2 (1,179 bytes). Record E unwritten.
- Next: read A's stopped check, record A, its report and verify.

## Step 1 (record A): read whole; quotation search
- Read record A whole (755 lines), the check report A_compartment_tracking.verify.md whole, the stopped check (steps 0-2, F1).
- Own search script: fable_queue_1208/S5_work/qsearch.py (pairs double quotes, normalises, searches a corpus).
  122 quotations of 20+ chars. Against all saved pages: only internal/repo quotations miss. Against independently
  fetched pages only (connector full texts saved by the check, Europe PMC XML 4f70.., 8e3f.., Persi full text, the
  writing step's Europe PMC batch pages_record_A/7b4504d8643377db.txt): every AB and FT quotation found except
  Talley 2010 (no saved full text, only a pass-written quotes file) and the CX-only ones.
- Talley 2010: PubMed connector full text PMC2911520 read 8 Dec (not saved, in the connector): all 12 record
  quotations word for word. Chan 2009 "R^2 = 0.84": XML has "R<sup>2 </sup>= 0.84", so same.
- Lu 2008 (PMC2295207): connector again "PMC sent no full text"; abstract's two sentences word for word. Europe PMC
  fullTextXML: PMC2911520 HTTP 500, PMC2295207 timed out (8 Dec 05:05-05:07 UTC; transient, not refusals). Body
  stays Consensus-only.
- Internal quotations of the first report: all 10 present in A_compartment_tracking.md.
- Repository: f79c98c4: owner sentence absent from open_decisions.md (0), row's "15 of 31 ... away from it" present,
  rulings draft line 1835, encoder comment line 317 (in 313-324). origin/main 5a6cd996: owner sentence PRESENT in row
  9.135; rulings draft line now 1839; encoder comment now line 413. fac771ef 20 Nov 2026 holds the phrase. ebd7f8a2
  is an ancestor of f79c98c4, no diff in the two files, row 9.135 unchanged between them.
- Next: row 9.135 at origin/main (rulings since), the report vs record table (C1-C14, M1-M7), bib check, licences.

## Step 2 (record A): rest of the check; check file WRITTEN
- Row 9.135 at origin/main saved S5_work/row9135_main.txt; quotes of the 7 Dec rulings read.
- Persi Fig 1b/1c read by eye a second time (persi_fig1_lower.png): agrees with the record's table within 0.1; r = 0.759.
- bibcheck.py (S5_work) against own Europe PMC fetch (S5_work/pages_A): 29/29 PubMed entries agree; two page
  renderings differ (Rogers 14CONTD-17C; Bolivar E3460). Gado: saved Crossref + OpenAlex agree. No key collides with
  main (1,445 entries). All keys cited, all cited keys present.
- Cross-draft: 12 keys recur in A/B/C drafts with different field form (B's style differs); luzia2022ph A=E
  identical; golyshina, qiu A=C identical. -> correction F7 (applies to B and C checks too).
- Licences: Chan CC BY 2.0 (XML 8e3f..), Persi CC BY 4.0 (S5_work/pages_A/836da6fa778d243f.txt), Yoon 2022 CC BY 4.0
  (XML 4f70..), Lowe CC BY-NC-ND (S5_work/pages_A/485c0d3b0a68f936.txt; PubMed says All rights reserved), Talley
  "Copyright 2010 Wiley-Liss, Inc." no licence, Garcia-Moreno "Copyright ©2009 BioMed Central Ltd", Jenkins and Lu
  none given (PubMed copyright tool).
- Europe PMC fullTextXML PMC2911520: HTTP 500 twice; PMC2295207: timed out twice (transient).
- CHECK FILE A DONE: records_1207/ph_optimum_compartment_tracking_2026-12-07.check.md (stopped steps kept above a
  rule; verdict holds with corrections; F1-F9). Stopped copy kept at S5_work/A_check_stopped_copy.md.
- Next: record B (80 kB): read whole, its verify, run qsearch + bibcheck, licences, the listed unconfirmed items.

## Step 3 (record B): read whole, checked; check file WRITTEN
- Read record B whole (758 lines) and B_isozymes_and_brenda.verify.md whole.
- qsearch: 124 quotations; 34 not auto-found, each read by hand (BRENDA HTML cells, UniProt wrapped lines, repo
  lines 18/127 of data_sources at both commits, internal phrases); all fine. Consensus-only: Kornhuber x2, Gado,
  Brown 1970, Loell table.
- Jenkins 2009's two sentences ARE in pages_verify_A/PMC3488588_connector_fulltext.txt (found by qsearch) -> B3.
- BRENDA subset recomputed: 84,060 / 65,066 reproduce (1,364 name both). 3,408/1,633/1,615/619 reproduce only over
  all 5,041 protein entries; exact "Homo sapiens" (4,998): 3,407/1,591/1,586/618 -> B2.
- Europe PMC lite search (S5_work/pages_B): PMC40179 = Van Hove 1996 PNAS PMID 8552676; PMC2838321 = Sun 2010 JBC
  PMID 20089856 -> B4.
- OpenAlex doi:10.1016/0020-711x(70)90080-7 (S5_work/pages_B): Brown 1970 Int J Biochem 1(3):357-360, no abstract.
- degruyter (Kornhuber) via doi.org: HTTP 202, not read, twice. PMC6243250 fullTextXML: HTTP 500 twice. PMC2295207:
  HTTP 500 (third try of the day). sciencedirect.com and elsevier.com guide for authors (Adv Biol Regul): HTTP 403
  refusals, respected.
- bibcheck B: 40/40 agree with Europe PMC; form differs from A/C (no PMCIDs; Pt split) -> B7.
- bioRxiv connector: 10.1101/2023.12.27.573457 v1 posted 2023-12-28, published_doi NA -> exclusion right.
- Licences: Zhou, Gorelik, Roig-Zamboni CC BY 4.0 (XML licence elements in ph_optimum_1207/pages); Zaretckii CC BY 4.0
  (PMC via connector); Escoffier OUP, EPMC cc by; Coant "Copyright © 2016 Elsevier Ltd. All rights reserved.".
- Human-GEM yml spot check (4 rules) reproduces; owner's checkout now at 2961b5a5.
- CHECK FILE B DONE: records_1207/ph_optimum_isozymes_and_brenda_2026-12-07.check.md (holds with corrections, B1-B10).
- Next: record C (63 kB).

## Step 4 (record C): read whole, checked; check file WRITTEN
- Read record C whole (650 lines) and C_predictors.verify.md (sections 1-4 M3).
- qsearch (with ~, +-, >=, <= conventions): 71 quotations; misses read by hand. Gado quotations: Consensus only, no copy.
- Europe PMC XML PMC13619333 (zhou2026caution) FETCHED: S5_work/pages_C/bd8cdae697b748b7.txt; both quotes word for
  word; signs are ≥ ≤; licence CC BY 4.0 sentence.
- nature.com/articles/s42256-025-01026-6: robots disallows (refusal). Europe PMC PPR679815 (EpHod preprint)
  fullTextXML: HTTP 500.
- Recomputed from C_repos/CatOpt (b1484ef) with own script: all overall/sub-range/calibration/human counts agree
  with the record (list in the check file). CatOpt and Seq2pHopt files match test_pH.csv by sequence row for row.
- Shallow clones (S5_work/clones): SizheQiu/Seq2Topt @4753678 LICENSE = GPL v3; zhangliang-sys/Venus-DREAM @6ca05cf
  README says MIT, no LICENSE file. zenodo.org/records/18405148 (S5_work/pages_C): CC BY 4.0 International.
- bibcheck C: 21/21 PubMed entries agree with Europe PMC (0 differences); saved Crossref/OpenAlex agree for 4 others.
- bioRxiv connector: gao2026enzoracle v1 2026-06-06 no published DOI; hu2026acenet v1 2026-03-14 no published DOI.
- CHECK FILE C DONE: records_1207/ph_optimum_predictors_2026-12-07.check.md (holds with corrections, C-1..C-9).
- Next: record D (label_view_audit_9165), then write record E.
- Correction to step 4: Zenodo 18405148 lists three licences under Rights (CC BY 4.0 International, Apache 2.0, MIT); check file C-2 and C-8 wording fixed.

## Step 5 (record D): groundwork
- Exported docs, experiments, tests, configs, mechanistic_pathway_learning, scripts, CLAUDE.md, README.md at
  f79c98c4 to S5_work/tree_f79c98c4 (+ _commit_messages.txt, every commit message reachable from f79c98c4).
- qsearch of record D (QMIN 25) against that tree plus the report and its check: 135 quotations, 1 not found (the
  marker phrase). Tree-only result: see next line of this log.
- Tree-only qsearch (QMIN 20): 140 quotations, 126 in the repository at f79c98c4; 14 are passes' phrases.

## Step 6 (record D): checked; check file WRITTEN
- Read whole: sections 0, 1, 5, 6, 7 (lines 1-200, 493-618). Sections 2-4: headings and status lines of all 45
  entries read; every quotation searched; prose NOT read sentence by sentence (said in the check file).
- Commit dates (UTC) all as the record says, except 6d7d7d61 = 12 Oct 2026 01:27 UTC (record: 11 October) -> D1.
- Row line numbers at f79c98c4 all right (4.6:60 ... 9.165:275). 1,948 commits; ebd7f8a2..f79c98c4 = 2 commits, 9 files.
- origin/main 5a6cd996: row 9.165 (6) unchanged; 65 commits since f79c98c4; subject search (13 matches) = rulings,
  root-finder, test 1 (planted worlds). No file added since mentions AUPRC/AUROC.
- Page neither pass names: docs/generated/special_population_carrier_signal.md (22 Oct 2026, evidence_full_v3;
  AUROC of binding protein, not symptoms) -> D3, lead for list 3 only.
- field2007bootstrapping vs Crossref + OpenAlex (S5_work/pages_D): fields agree; given names in the entry are fuller
  than either index prints.
- CHECK FILE D DONE: records_1207/label_view_audit_9165_2026-12-07.check.md (holds with corrections D1-D4).
- Next: Part 2, record E: read work_E/own_log_E.md, part1-3, the report E_identifiability_control.md, its verify
  (K1-K7, M1-M6), both logs; write section 9; assemble; quotation search; bib check (20 entries in the .bib).

## Step 7 (record E): WRITTEN
- Read work_E/own_log_E.md, part1.md, part2.md, part3.md whole; bib entries' fields.
- bibcheck E: 15/15 PubMed entries agree with Europe PMC (S5_work/pages_E). 20 entries; head comment says 19/14.
- Licences: Heuett CC BY 2.0 (saved XML), Pacini CC BY 4.0 (saved MDPI page); Moreno-Sanchez, Wilson, Gutenkunst via
  the connector's copyright tool only (unverified as prose); Wieland unverified.
- Facts for the dated paragraph verified: branch ph-controls-1207 (local), eb838355 7 Dec 15:25 UTC, results.md
  names controls 2 and 3 = report's C1 and C2. No result stated in the record.
- Section 9 written (S5_work/E_section9.md); record assembled:
  records_1207/ph_optimum_identifiability_controls_2026-12-07.md (673 lines); its working log assembled as
  ...progress.md (pass log + check log + own_log_E.md + this step's part D). One sentence of part1 corrected (the
  refusal by sciencedirect.com), part3's last gap lines rewritten; everything else of the parts unchanged.
- Quotation search of the assembled file: 72 passages; all accounted for (see part D of the record's log).
- RECORD E NEEDS ITS OWN INDEPENDENT CHECK before the session files it; not checked by this pass.
- Copied to the worktree docs/records/2026-12/: the five records, their .bib and .progress.md files, and the four
  check files (A, B, C, D). Staging copies in records_1207/ are the originals.

## Done (8 December 2026). Whole brief carried out. Limits to pass on:
- Check D: sections 2 to 4 (45 list entries) were quotation-searched and their headings/status lines read, not read
  through as prose.
- Still transient at the end: Europe PMC fullTextXML for PMC2911520, PMC2295207, PMC6243250, PPR679815 (HTTP 500 or
  timeouts, several tries each).
- Refusals met and respected: nature.com article page (robots), sciencedirect.com and elsevier.com guide for authors
  (HTTP 403), degruyterbrill.com (HTTP 202 without the article, twice).

## Step 8 (record D, completed): sections 2 to 4 (lines 201-492) READ WHOLE after the searches; nothing further to
correct. Check file D's verdict paragraph and its first "unconfirmed" item rewritten accordingly (the limit on prose
no longer applies); copy in the worktree replaced. The first bullet under "Limits to pass on" above is superseded.
