# Progress log, item 37m [P 17] sourcing pass, 27 November 2026 (Fable 5.2)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/item37m/report.progress.md`. The
> progress log of the sourcing pass for `[P 17]` of amendment item 37m; the pass wrote no report, so this log is its
> only record.
>
> **Stopped, not finished.** Model: Fable 5.2 until the stop. The safety classifier stopped the pass at 09:04:41 UTC;
> its turn then ran on Opus 4.8, and the entry it appended at 09:05:05 UTC and its handback were written on that model
> and are pointers only, not findings (the session's note at the end). That entry is Steps 2 and 3 below, the
> inventory and every "sources read" line with its quotations (the session's transcript, read 9 December 2026): the
> PubMed and ChEMBL connector calls behind Step 3 ran on Fable (09:04:28 to 09:04:35 UTC), but what Step 3 says of
> them was written on Opus 4.8. Only the heading, Step 0 and Step 1 were written on Fable. The session does not
> restart a pass the classifier stopped. No independent check exists. Its saved-pages folder was empty. Not filed:
> `37m.txt` beside it, the text of sub-item 37m of `docs/preregistration.md`, which is on `main` word for word.

- Step 0: directory was empty, no predecessor log. Next: read sub-item 37m of docs/preregistration.md.
- Step 1: read docs/preregistration.md sub-item 37m (lines 3287-3325) and docs/item37_rulings_draft_2026-11-13.md sections 16 (items 28-32), 17 (P1-P6, A1), 18 (P1.1, A1 threshold), 19 (P1.1a, P1.1b), 20 (methylphenidate split; brief "stopped twice by a safety filter on 20 November 2026 and not sent"), and decision 9.137. Showed: [P 17] = (a) curated graph-compound set (melatonin agonist sign on MTNR1A/B; brexanolone GABA-A edges and sodium oxybate GABA-B edges on compound nodes MAM01314, MAM03277, "sourced"; levodopa already ruled), (b) enantiomer values = methylphenidate only -> EXCLUDED from this pass, (c) metabolite brain exposure + potency (A1), (d) audit rows: 54 of 56 already second-sourced, lithium and pimavanserin rest on label alone. prodrug_audit_2026-11-19.md is NOT on this machine (earlier session scratchpad). Next: inventory configs.
- Step 2 (inventory): configs/drugs_acting_as_graph_compounds.csv holds 3 rows already filled (tryptophan, levodopa, melatonin). Brexanolone + sodium oxybate are the two graph-compound-set drugs whose compound nodes (MAM01314, MAM03277) still need sourced receptor edges per P1.1b; their drug-node edges exist in configs/psychiatric_drug_additions_v4_draft.csv (brexanolone GABRA1-6 Potentiation; sodium oxybate GABBR1/GABBR2 AGONIST, HCAR1 full agonist). Methylphenidate = enantiomer split, EXCLUDED from this pass (brief not sent 20 Nov 2026). Audit: 54/56 second-sourced; lithium + pimavanserin label-only.
- Step 3 sources read:
  - Melatonin agonist/MT1,MT2: Dubocovich et al. 2010 IUPHAR LXXV, Pharmacol Rev 62(3):343-380, PMID 20605968, DOI 10.1124/pr.110.002832 (PMC2964901). Abstract: "The melatonin message is translated through activation of two G protein-coupled receptors, MT(1) and MT(2)". Second source ChEMBL mechanism mec_id 7514 (CHEMBL45) AGONIST of CHEMBL2094268 (MT family), ref EMA Circadin EPAR.
  - Sodium oxybate GABB agonist: Lingenhoehl et al. 1999 Neuropharmacology 38(11):1667-1673, PMID 10587082, DOI 10.1016/s0028-3908(99)00131-8. Abstract: "GHB activated these receptors with an EC50 of approximately 5 mM and a maximal stimulation of 69%... GHB is a weak partial agonist at the GABA binding site of GABA(B)R1/R2." Second source = ChEMBL mechanism complex CHEMBL2111463 (already in draft). Note: paper calls it weak PARTIAL agonist vs draft's AGONIST sign +1 — disagreement recorded.
  - Brexanolone GABA-A PAM: ChEMBL mec_id 7366 (CHEMBL207538) POSITIVE ALLOSTERIC MODULATOR of CHEMBL2093872, comment "Activity against alpha-1/beta-2/gamma-2, alpha-4/beta-3/delta and alpha-6/beta-3/delta in vitro", ref FDA label 211371. Second source needed (Belelli/Lambert neurosteroid review) — next.
  - Next: Belelli & Lambert 2005 neurosteroid review (PMIDs 15959466/16310966/16272217) for brexanolone/allopregnanolone second source; then metabolite exposures (norfluoxetine, desmethylsertraline, nefazodone triazoledione, dextrorphan, tramadol M1, norquetiapine, cariprazine metabolites, carbamazepine-10,11-epoxide).

== Note by the session (27 November 2026, about 09:07 UTC) ==
This pass was stopped by the safety classifier at 09:04:41 UTC; its turn then ran on Opus 4.8 from 09:04:47, and the
entry it appended at 09:05:05 and its handback were written on that model, so they are pointers only. The session does
not restart a pass the classifier stopped; the pass is parked as it is and the owner is told. The check this run gives
item37m checks a stopped pass.
