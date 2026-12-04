# Progress log: search for measured Kp,uu,brain of the trial statins (decision 9.92 (e)), 4 December 2026

Pass on Fable 5.2 (claude-fable-5-2), worktree branch `worktree-agent-a55128bf0a446f8a7`, started from `main` at
`6e9b088`. Report: `statin_kpuu_search_2026-12-04.md`. Appended after every source read.

## Step 0 (start)

- Brief: is there a measured Kp,uu,brain for atorvastatin, lovastatin, pravastatin, rosuvastatin, simvastatin
  (cerivastatin noted in passing)? Owner, 4 December 2026: "yes please".
- `configs/centrally_acting_drugs.csv`: pitavastatin admitted at 0.242 (non-human primate, `sato2021.csv`); the five
  and cerivastatin "target only, no measured Kp,uu,brain".
- Next: read `experiments/build_drug_exposure_table.py`, `experiments/apply_central_action_rule.py`, row 9.92 (e).

## Step 1: what the corpus counts as measured (read 4 December 2026)

- `experiments/build_drug_exposure_table.py`, `brain_exposure_summary`: a row counts when its `quantity` matches
  `BRAIN_NOT_CEREBROSPINAL_FLUID` (Kp,uu,brain and its spellings: across the barrier, ISF/ECF, from an AUC ratio or a PET
  volume of distribution, cerebral microdialysis), is not a CSF or regional value (`FLUID_OR_REGIONAL_VALUE`), is from
  wild-type animals (`NOT_WILD_TYPE`), and its value is > 0. Per drug: the median of the best species class (human, then
  non-human primate, then other animal). Dimensionless ratio. Methods in the corpus (label_source_review.md, table near
  line 4615): rat combinatory with brain slice (Friden 2009), steady-state infusion, AUC ratio, microdialysis, monkey
  and human values via Sato 2021.
- `experiments/apply_central_action_rule.py`: admitted needs a measured Kp,uu,brain >= 0.1 (`--minimum-kpuu-brain`).
- **The corpus is not on this machine**: `data/raw/label_review/effect_site_tables/kpuu/` is absent in the worktree and
  in the main checkout, so which rows the corpus files hold for statins cannot be read here; only the committed
  `configs/centrally_acting_drugs.csv` (0 values for the five and cerivastatin).
- Pitavastatin 0.242, method, from the saved full text of Sato et al. 2021 (PMC8175309, Europe PMC fullTextXML, saved
  `data/raw/public_pages/fable_2026-11-28/recheck_prereg_36_40/pages/9593772a1449fcb0.txt` in the main checkout):
  the authors' own cynomolgus monkey measurement. "Daidzein, genistein, and pitavastatin were administered to monkeys in
  cassettes as 6-h, constant-rate, intravenous infusions"; "At the end of the 6-h infusion ... the monkeys were
  anesthetized, and whole blood, CSF, and whole brain were collected"; "After collecting the cerebellum, hippocampus,
  and cerebral cortex from the whole brain, these were ... homogenized"; unbound fractions by equilibrium dialysis of
  plasma and 20% brain homogenate. So: brain homogenate and plasma at the end of a 6-h infusion, times measured
  fu,brain / fu,plasma (the "combinatory" homogenate method), non-human primate. The value 0.242 itself is in
  Supplemental Table 2, which is not on this machine (the owner's supplied copy was pinned in
  `data/raw/supplied_papers/`, absent here).
- Local sweep of `data/raw/public_pages` for the five statins beside Kp,uu: one lead, PMID 24269626 (simvastatin,
  cerebral microdialysis in a mouse ependymoma model; abstract saved under `fable_passes_2026-11-27/kpuu_9_102`).
- Next: PubMed, Consensus and web searches per drug.

## Step 2: first searches (4 December 2026)

Saved pages of this pass: `data/raw/public_pages/fable_2026-12-04/statin_kpuu/pages/` **in the worktree** (not in git;
the worktree isolation refused writes into the main checkout's `data/raw`, so they must be copied before the worktree
is removed).

- PubMed connector, `(rosuvastatin OR atorvastatin OR simvastatin OR pravastatin OR lovastatin OR cerivastatin) AND
  ("Kp,uu" OR "unbound brain" OR "Kpuu" OR "unbound brain-to-plasma")`: 3 hits, all liver Kp,uu (PMIDs 33376106,
  28258068, 30593544). No brain value.
- PubMed connector, statins AND brain AND (microdialysis OR "brain-to-plasma" OR "brain penetration" OR "brain
  distribution"): 8 hits. Leads: **26802130** Patel et al. 2016 DMD (simvastatin acid, tumour ECF by cerebral
  microdialysis in mice, PMC4810761); **17640956** Chen et al. 2007 DMD (acid and lactone forms of atorvastatin,
  lovastatin, simvastatin and pravastatin, total brain/plasma in mdr1a/b knockout and wild-type mice; no PMC copy);
  **19833843** Ose et al. 2010 DMD (rosuvastatin, pravastatin, pitavastatin, Oatp1a4 knockout mice, total Kp,brain
  "close to the capillary volume"); **28456721** Kanamitsu et al. 2017 J Pharm Sci (pravastatin, pitavastatin
  Kp,brain in Mrp4 knockout and wild-type mice, PMC5955602); 24269626 Jacus et al. 2014 (overview of the Patel work).
- Consensus search (40 results, saved by the harness, not in the repository): leads Betterton et al. 2022 DMD
  (doi 10.1124/dmd.121.000781; atorvastatin, pravastatin, rosuvastatin brain uptake in rats), Williams et al.
  (atorvastatin, Oatp in stroke), Loryan et al. 2022 (review, already `loryan2022kpuu`).
- Europe PMC full-text search (reader, `www.ebi.ac.uk`), `"Kp,uu" AND rosuvastatin AND brain` 9 hits (saved
  e0869cd148bd939f.txt); simvastatin 22 hits (740134a627d1eb9b.txt); pravastatin 10 (6d5ff6556eb4a812.txt); lovastatin or
  cerivastatin 10 (dd96ae6eb37ea0fa.txt). The atorvastatin query answered 503 (transient; to repeat).
- **Parvez et al. 2023, Pharmaceutics (PMID 37896233, PMC10610385; full text saved 6c67d26f35821776.txt), Table 3**,
  a compiled table of "reported Kp,uu,brain": row "Rosuvastatin ... 3.97 [157]" in the **Rat** column, mouse, monkey and
  human "NA"; row "Pitavastatin ... 0.24 [104]" in the Monkey column. Ref. 157 = Harati et al. 2013, Mol Pharm
  10:1566-1580, doi 10.1021/mp300334r, PMID 22998451. **A compiled value, to be traced to Harati 2013 before it means
  anything.** Ref. 104 is to be identified (expected Sato 2021).
- Transient failures to repeat: PMC6920949 (Cui et al. 2019, rat muscle-to-brain partitioning; timeout), PMC10842757
  (Ronaldson and Davis 2024; HTTP 500).
- Next: Harati 2013; Patel 2016; Kanamitsu 2017; Betterton 2022; Chen 2007; Ose 2010.

## STOPPED: model fell back from Fable (4 December 2026)

Partway through step 3 (tracing Parvez's compiled values and reading Patel 2016, Harati 2013), the session's model
changed from Fable 5.2 to Opus 4.8 (harness note: exact model id `claude-opus-4-8`). Under CLAUDE.md "Models" ("A
research step whose model falls back from Fable is stopped and reported, not finished on the fallback model") and this
pass's brief ("If your model falls back from Fable, stop and say so"), the pass stops here. No finding below was
interpreted or written on the fallback model beyond this record.

### State at the stop (all saved pages under `data/raw/public_pages/fable_2026-12-04/statin_kpuu/pages/` in THIS
worktree; not yet copied to the main checkout or committed)

- **No measured normal-brain Kp,uu,brain confirmed yet for any of the five statins.** What is in hand:
  - **Pitavastatin 0.242** (the admitted value): the authors' own cynomolgus-monkey measurement, Sato et al. 2021
    (`sato2021translational`, PMC8175309), brain homogenate and plasma at the end of a 6-h IV infusion, unbound
    fractions by equilibrium dialysis of plasma and 20% brain homogenate (fu,brain, fu,plasma). Non-human primate,
    combinatory homogenate method. Value itself in Supplemental Table 2 (not on this machine). Not one of the five,
    but the comparison anchor.
  - **Rosuvastatin "3.97" (rat)** appears only as a compiled cell in Parvez et al. 2023 Table 3 (PMC10610385),
    attributed to their ref 157 = **Harati et al. 2013, Mol Pharm 10:1566-1580 (PMID 22998451, doi
    10.1021/mp300334r)**. Harati 2013's abstract is about BBB-maturation transporter signalling (Wnt/beta-catenin,
    endothelin-1) and does not mention rosuvastatin; the paper is closed (ACS), not yet read. **This compiled value is
    UNTRACED and looks doubtful** (rosuvastatin is a hydrophilic efflux/Oatp substrate; Ose 2010 and Kanamitsu 2017
    report its total Kp,brain near the capillary volume, i.e. very low). Must be traced to Harati 2013 before it is
    believed; do not enter it.
  - **Pitavastatin "0.24" (monkey)** in the same Parvez table (ref 104) is consistent with Sato 2021's 0.242; ref 104
    not yet resolved.
  - **Simvastatin acid** in a brain TUMOUR (mouse ependymoma), Patel et al. 2016 DMD (PMC4810761, open; page saved
    8e81c11217495211.html): "The mean tECF to plasma partition coefficient of SVA (K p,u) ... was 0.084 +/- 0.008",
    defined as "a ratio of the area under unbound tECF to total plasma concentration time profile" after SV 100 mg/kg
    p.o. This is **unbound tumour-ECF to TOTAL plasma (an upper bound, reported as <0.084), in ependymoma tissue, not
    a whole-brain Kp,uu**, and the denominator is total not unbound plasma. Do not treat as Kp,uu,brain.
  - Chen et al. 2007 DMD (PMID 17640956): acid and lactone forms of atorvastatin, lovastatin, simvastatin, pravastatin,
    TOTAL brain/plasma in mdr1a/b knockout and wild-type mice, "brain/plasma ratio was low" - total ratios only, not
    unbound fractions, so no Kp,uu (do not convert). Form-resolved (acid vs lactone), the detail the brief wants.
  - Ose et al. 2010 DMD (PMID 19833843): rosuvastatin, pravastatin, pitavastatin total brain-to-plasma ratio "close to
    the capillary volume" in wild-type mice - total, very low, not Kp,uu.
  - Kanamitsu et al. 2017 J Pharm Sci (PMC5955602): pravastatin, pitavastatin Kp,brain (TOTAL) in Mrp4 knockout and
    wild-type mice - total, not unbound.

### Owed next steps (for a Fable pass to resume)
1. Trace rosuvastatin 3.97 to Harati et al. 2013 (closed ACS; try HAL/author repository, data-availability routes) -
   confirm whether it is a measured Kp,uu,brain at all or a miscitation.
2. Resolve Parvez ref 104 (pitavastatin 0.24 monkey) - expected Sato 2021 or Uchida 2014.
3. Read Betterton et al. 2022 DMD (doi 10.1124/dmd.121.000781; atorvastatin, pravastatin, rosuvastatin brain uptake in
   rats) and Storelli et al. 2021 (PMC8360000, human Kp,uu prediction for P-gp substrates) for any measured statin
   Kp,uu, and Cui et al. 2019 (PMC6920949, rat) once the host stops timing out.
4. Retry the atorvastatin Europe PMC query (answered 503).
5. Full-text of Zhang et al. 2019 (PMC6756291, "Drug Concentration Asymmetry") and Guo et al. 2018 (PMC6197917) for
   compiled statin Kp,uu, each traced to primary.
6. Second independent source per any value; peer-review status per paper; method-dependence note vs pitavastatin's
   monkey homogenate 0.242.
7. Copy this pass's saved pages out of the worktree before it is removed.
