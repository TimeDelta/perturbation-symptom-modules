# The data files of the [R 6] family-gates pass of 2 December 2026

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). This page was written by the filing: it says what the folder holds and
> which model wrote each file, and adds nothing to the pass. The record is
> `docs/records/2026-12/r_rules_37i_family_gates_2026-12-02.md` on `main`, with its progress log; it names these files
> as its own, and its saved pages stay under `data/raw/public_pages/fable_2026-12-02/r_rules_family_gates/`, which git
> does not track. Scratch copy: `fable_R_rules_2026-12-02/family_gates/`.
>
> Which model wrote each file, read from the session's transcripts of the three agents that worked on `[R 6]` that
> day (read 9 December 2026). The first agent ran on Fable 5.2 from 20:47 UTC; the classifier stopped one of its
> responses at 20:55:47 and it ran on Opus 4.8 from 20:56:04.
>
> - Written on Fable 5.2: `build/onsides.log`, `build/onsides_v5.md` and `build/assemble.log` (the scratch evidence
>   build at `0d032be`, 20:51 to 20:53 UTC), `list_family_drugs.py`, `family_rows_raw.csv` and
>   `family_brain_expression_gtex.csv` (20:54 UTC).
> - Written on Opus 4.8, after the fallback: `classification_130.csv` and `classification_130_by_drug.csv`, by a script
>   the first agent wrote and ran at 20:57:01 UTC. The script applies the record's criteria (a) and (b) to
>   `family_rows_raw.csv` and `family_brain_expression_gtex.csv`, including the cut for "members differ in brain
>   expression" (the highest member at least twice the lowest and at least 1 TPM). The record's opening says that
>   "Everything in sections 1-5 was gathered on Fable before the fallback", and its closing paragraph that "what is
>   above was gathered on Fable"; these two files, which its section 3 reports, were not. Its counts (141 rows, 129
>   compounds; 75, 74 and 71 under the criteria) come from them. A dated addition to the record saying so is the
>   session's to make.
> - Written on Opus 4.8: `family_tabulation.txt`, at 21:17:28 UTC by the second restart after its own fallback at
>   21:16:23. The record's addendum calls this "tabulation, not literature", and it is a grouping of
>   `classification_130.csv` by family.
>
> Not copied: the scratch evidence build itself (`build/evidence_full_v5/`, `build/onsides_v5/`; its OnSIDES-derived
> rows carry MedDRA identifiers, which `docs/data_sources.md` says are not redistributed), rebuildable with the flags
> the record names; the record, its progress log and its bibliography drafts, which are on `main` already (the drafts
> inside the record or in `docs/references.bib`). Paths in the files name the session's working copy.
