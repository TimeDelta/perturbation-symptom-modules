# Decision 9.99 citation pass, batches 1 to 8, and their checks (27 November 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). This page was written by the filing: it lists what is in the folder
> `decision_9_99_g_alpha_citations_2026-11-27/` beside it and adds nothing to the passes. Scratch copy:
> `fable_passes_2026-11-27/g_alpha_9_99/`.
>
> Row 9.99 of `docs/open_decisions.md` on `main` (8b0bd2ed, read 9 December 2026) still says its citation pass is
> owed. These eight batches are that pass as done on 27 November 2026, on Fable 5.2 (`claude-fable-5-2`): each report
> and each check names that model in its header, no fallback is logged in any of their logs, the session's transcripts
> of the sixteen agents (one per report, one per check) hold Fable 5.2 messages only, and every report and check is
> finished. Nothing was ruled and no row of `configs/admitted_receptor_g_alpha_coupling.csv` was changed.
>
> Each batch has an independent Fable check. Checks 1, 2, 6, 7 and 8 corrected 36, 32, 10, 5 and 14 lines; checks 3, 4
> and 5 corrected none (the table below). The corrections are in the checks and are not applied to the batch reports
> or their CSV tables.
>
> The follow-up on the rows where every citation fails (GtoPdb's own references and full texts) was stopped on 27
> November 2026 and is not here. Its inputs are `all_citations_fail_rows_batches1to8.csv` (544 lines; every line
> matches a line of a batch table by batch, receptor, G alpha, PMID and verdict) and `followup_groups.json` (four
> groups of receptor units), joined from the batch tables after batch 8 (08:47 and 08:50 UTC). The folder does not
> record which model ran that join, a mechanical step.
>
> Saved pages (300 files) are not copied: they are listed with address, time and SHA-256 in
> `decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Text the checks extracted from saved pages is not
> copied either. The passes' own notes kept inside the page folders (attempt logs, indexes, GtoPdb digests and read
> times, and the notes on three nature.com pages that a redirect fetched past their robots rule, moved aside unread
> and later deleted) are filed under the same names in the folder. The reports and checks name their files relative to
> the scratch folder; those names are kept in the folder, so they hold. Absolute paths `/tmp/claude-0/...` in them
> name the session's working copy.

| batch | receptors | lines in `batchN.csv` | report | check (by line) |
|---|---|---|---|---|
| 1 | ADCYAP1R1, ADRA2C, CALCR, FSHR, GPR18, GPR68, HCRTR1, LPAR3, LTB4R2, MTNR1A, NPY2R, PTGER1, S1PR2 | 534 | `batch1_report.md` | `batch1_check.md`: confirmed 312, corrected 36, not found 0 |
| 2 | ADGRG1, ADRB1, CXCR1, FZD6, GPR6, GRM1, LPAR4, MRGPRX2, OPRM1, OXTR, PTAFR, PTGER4, S1PR3 | 534 | `batch2_report.md` | `batch2_check.md`: confirmed 271, corrected 32, not found 0 |
| 3 | ADRA1A, AGTR1, EDNRB, FPR2, FZD7, GHSR, GPER1, LPAR1, LPAR5, PROKR1, PTGIR, PTH1R, RXFP1, TSHR | 460 | `batch3_report.md` | `batch3_check.md`: confirmed 253, corrected 0, not found 0 |
| 4 | ADRA2B, BDKRB1, CNR1, GNRHR, GPR17, GPR39, HTR4, MAS1, MRGPRD, QRFPR, SUCNR1, TACR1, VIPR1 | 420 | `batch4_report.md` | `batch4_check.md`: confirmed 223, corrected 0, not found 0 |
| 5 | ADORA1, ADRB2, CCKAR, CRHR1, FFAR1, GPR4, GRM5, MCHR1, MLNR, NPSR1, NTSR1, P2RY1, S1PR4 | 454 | `batch5_report.md` | `batch5_check.md`: confirmed 214, corrected 0, not found 0 |
| 6 | ADORA2B, CHRM2, CRHR2, FFAR2, GALR2, GPR55, HTR2A, NPY4R, OPN4, P2RY2, PTGER3, RXFP2, S1PR5 | 462 | `batch6_report.md` | `batch6_check.md`: confirmed 249, corrected 10, not found 0 |
| 7 | ADRA2A, BDKRB2, CASR, CYSLTR1, FZD1, HTR2C, HTR5A, HTR6, OPRK1, P2RY11, PROKR2, SMO, TAAR1 | 502 | `batch7_report.md` | `batch7_check.md`: confirmed 283, corrected 5, not found 0 |
| 8 | ADORA2A, ADRB3, C5AR1, CNR2, CYSLTR2, GPR12, HCRTR2, LHCGR, LPAR2, LPAR6, LTB4R, P2RY6, PTGFR, TACR2 | 464 | `batch8_report.md` | `batch8_check.md`: confirmed 222, corrected 14, not found 0 |

Also in the folder: `make_csv.py` (writes `batch1.csv`, as batch 1's report says), `sent.py` and `sent4.py` (print the
sentences of a saved page that match a pattern), and each batch's `batchN_scripts/` and `batchN_check_work/`.
