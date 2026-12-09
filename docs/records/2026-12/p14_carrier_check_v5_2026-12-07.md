# P14 carrier check, 7 new v5 rows (7 December 2026, Fable 5.2)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). **Model.** Fable 5.2 (`claude-fable-5-2`) throughout, as the pass's
> transcript shows (read 9 December 2026); its log ends "DONE. Finished on Fable 5.2; no fallback notice seen."
> **State.** Finished.
>
> **What it checked.** The `[P 14]` second-source check of the seven rows that a scratch build of the v5
> plasma-carrier table added over `configs/drug_plasma_carriers_v4.csv` (mianserin, nitrazepam, phenobarbital,
> prazosin, rotigotine, sertindole, brexanolone), and three rows whose label version changed (modafinil, asenapine,
> brexpiprazole). That build was an engineering step on Opus 5.5 on 6 and 7 December 2026: `main`'s code at `e7dfc488`
> run in a scratch worktree (its log, scratch `carriers_v5/build.progress.md`, is not filed;
> `scripts/rebuild_v5_job.sh` writes the table again in its fine stage). So the rows are those of that scratch table;
> no `configs/drug_plasma_carriers_v5.csv` is on `main` (9 December 2026).
>
> **Independent check: none.** The session's Fable queue of 8 December 2026 records what stays owed: "a Fable check of
> any row the fine stage writes that differs from it". Nothing from this check is applied to any table.
>
> **Paths.** Paths in it to the session's scratch directory
> (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/carriers_v5/`,
> and names relative to it such as `p14_carrier_check.progress.md`, `p14_pages/` and `wt/data/raw/fda_labels/`) name
> the session's working copy. Filed: the report here and its log as `p14_carrier_check_v5_2026-12-07.progress.md`. Not
> filed: the three regulator documents it read (HPRA's Serdolect SmPC, EMA's Neupro scientific discussion and FDA's
> multidisciplinary review of NDA 211371) and the text extracted from them, each listed with address, time read and
> SHA-256 in `p14_carrier_check_v5_2026-12-07_pages_manifest.tsv`; and the scratch build and its label cache under
> `wt/` and `processed/`.

See p14_carrier_check.progress.md for every source, address, hash and quote. Verdicts:
- mianserin orosomucoid: CONFIRMED (database AAG; Shami 1984 PMID 6141257; Torres 1995 PMID 8582434). Note HSA also binds in vitro.
- nitrazepam albumin: CONFIRMED (database HSA; Dargo 2020 PMID 31995375; t'Hart 1986 PMID 3954791).
- phenobarbital albumin: CONFIRMED (database HSA; Chen 1982 PMID 7066170; Cui 2018 PMID 29095046).
- prazosin both: CONFIRMED (database Both; Rubin & Blaschke 1980 PMID 7356906; Dale & Nilsen 1984 PMID 6732841; Sager 1989 PMID 2748545).
- rotigotine albumin: CONFIRMED (SPL sentence; EMA Neupro scientific discussion "mainly mediated by serum albumin (81%)"; Chu 2009 PMID 19691049).
- sertindole both: CONFIRMED (database Both; HPRA Serdolect SmPC section 5.2).
- brexanolone albumin: SINGLE-SOURCE (database HSA, resting on FDA review NDA 211371, read; reviewer: AAG result inconclusive).
No carrier should change. Effective-time rows (modafinil, asenapine, brexpiprazole): sentences unchanged.
