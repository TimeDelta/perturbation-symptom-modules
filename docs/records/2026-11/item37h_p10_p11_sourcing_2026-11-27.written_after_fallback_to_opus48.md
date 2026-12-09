# Item 37h sourcing pass ([P 10], [P 11]) — STOPPED at model fallback

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy:
> `fable_passes_2026-11-27/item37h/report.written_after_fallback_to_opus48.md`. The sourcing pass for `[P 10]` and
> `[P 11]` of amendment item 37h.
>
> **Stopped, not finished, and this text was written on Opus 4.8, not on Fable; it is not relied on** (CLAUDE.md,
> "Models"). The pass ran on Fable 5.2 to its log's step 5 and fell back to Opus 4.8 at 08:45:42 UTC (the session's
> notes in the log; a safety-classifier message preceded the stop). After the fallback it wrote the STOP entry and
> this text; the session renamed the file to say so. What was gathered on Fable before the stop is listed in the log's
> STOP entry: the reconstructed pair universe (not the v5 list, which was not on the machine), the ChEMBL_37 reads,
> the GtoPdb join and the consolidation script's outputs. Not done on Fable: the non-human harvest
> (`work/step8_nonhuman.py`, its output partial), the per-pair sourcing judgements and the class statistics. One
> source, PMC1448202 (Han and Gu 2006), was read on the fallback model and must be re-read on Fable. No independent
> check of this pass exists.
>
> Filed in the folder `item37h_p10_p11_sourcing_2026-11-27/`: `pairs_summary.csv`,
> `censored_or_unstandardised_records.csv`, and from `work/` the scripts, logs, `values_database.csv`,
> `gtopdb_rows.csv`, `pairs_reconstructed.csv` and the compound-set files. Not copied: `work/activities_all.json`,
> `work/documents.json` and `work/targets.json` (ChEMBL REST downloads a script fetches again), and the saved pages
> (`pages/`, with `pages/chembl/INDEX.tsv`), listed in `item37h_p10_p11_sourcing_2026-11-27_pages_manifest.tsv`. Paths
> in the text are relative to the scratch folder and name the session's working copy; the log is filed as
> `item37h_p10_p11_sourcing_2026-11-27.progress.md`.

Date 2026-11-27. Started on Fable 5.2; STOPPED when the model fell back to Opus 4.8 mid-pass (see report.progress.md "STOP"). This is a research pass, so under CLAUDE.md it is not finished on the fallback model. Everything below was read ON FABLE and is saved to disk; the final interpretation into values is NOT Fable-complete and needs a Fable recheck.

## What [P 10] and [P 11] hold (from the rule)

Sub-item 37h of docs/preregistration.md (l.3073-3115), resting on item37_rulings_draft_2026-11-13.md sections 13 (l.800-832), 14 (l.965-1000) and 19 (l.1600-1645), and decisions 9.134, and the action rows in configs/chembl_action_conflict_resolutions.csv:

- **[P 10] = the drug-target affinities and the pairs that have none.** Four admitted quantity types: Ki, Kd, IC50, EC50 (a positive modulator's potentiation EC50 among them, with the receptor assembly recorded). No Cheng-Prusoff conversion. The quantity type stays on each row; a drug whose shares mix types is marked method-dependent under 37e. Everything sourceable is sourced; the list of pairs with no source is what goes to the learned fallback (and receptor-ligand pairs with no value go to sourcing, never the fallback). Preparation/species/temperature: the uniform-method rule (prereg l.2977) governs — one method per quantity across the populations compared, else recorded method-dependent; the expected quantity family for a class statistic is binding Ki (s.19 round-2 scope).
- **[P 11] = the class statistics the learned fallback needs.** Per class = GtoPdb family of the protein (pinned release 2026.3.1) x mode (the ChEMBL_37 eight-value rule over action type and protein class): the median and the sourced range in log space, taken over sourced measurements of the class's expected quantity family where at least k = 3 exist, otherwise pooled with the mix recorded (option b). Back-off below k = 3: GtoPdb type x mode, then mode alone, never below mode. iGluR split by ChEMBL level 4 (AMPA/kainate/NMDA); sibling-subtype centre for muscarinic only. Not used for receptor ligands.

**Owed to v5.** The exact 465-pair list (259 sourced, 206 none; measured 18 Nov 2026 on build graph_full_neuronal_split_binders_drugs_v5, files of 12 Nov, not the registered v5) is NOT on this machine, and v5 is not on this machine. The pair universe here was RE-DERIVED from decision 9.117's rule over the OnSIDES v3.1.1 bridge and SIDER 4.1 (as item14 did); it is an approximation, not the v5 list. The eight-value mode definition (in the absent fallback_class_definition_2026-11-18.md) is also not on this machine, so [P 11] cannot be computed to its registered definition here.

## What was gathered on Fable (inputs for a Fable pass to finish)

- work/pairs_summary.csv — 1,397 reconstructed drug-gene pairs with, per pair: ChEMBL mechanism target(s) and type, GtoPdb family/type, per-quantity human subunit-specific median/min/max/n (pKi, pKd, pIC50, pEC50), ChEMBL-vs-GtoPdb median gap, spread, number of distinct primary documents, and a status (two+ documents / one document / only complex-or-nonhuman / no value).
- work/values_database.csv — 4,528 value rows (one per measurement x source) in the brief's columns.
- censored_or_unstandardised_records.csv — 331 records dropped from counting (relation not '=', not nM, or no pChEMBL).
- pages/chembl/ (ChEMBL_37 REST, INDEX.tsv with sha256), work/gtopdb_rows.csv and pages/9e91ae4eed1e147f.txt (GtoPdb 2026.3.1).

See report.progress.md for the full method and the STOP note.
