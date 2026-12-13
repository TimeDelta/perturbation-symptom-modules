# Progress log: pass DISP (queue item 16), whether the clearance narrowing survives the dispersion form

Pass on Fable 5.2 (the system prompt names it), 12 December 2026. Record:
`docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md`. Saved third-party pages: the session scratchpad,
`fable_queue_1212/DISP_pages/` (not in any worktree). Nothing is edited but the record, this log and files beside them.

## Step 1 (repository files read, read-only, worktree fable-queue-1212 at f586855e)

- `docs/preregistration.md` item 37k (lines 3360-3400): dispersion form registered (owner, 22 November 2026); "whether
  that narrowing's conclusions survive the dispersion form is research owed a pass".
- `experiments/tabulate_drug_routes.py` docstring: the three rows are Benet 2018 (J Clin Pharmacol 58:979, Table 1):
  "Orally dosed; hepatic elimination: No", "IV dosed; low ER: No", "IV dosed; high ER: Yes". They say when a change in
  plasma binding changes UNBOUND exposure, i.e. when a carrier's sequestration edge means what it says.
- `docs/records/2026-10/drug_entry_nodes.md` lines 242-276: the narrowing itself, with Benet 2018, Hochman 2015 Table 2
  and Bohnert and Gan 2013; the session's own inference that routes past the first pass read as the intravenous row.
- `experiments/build_drug_exposure_table.py` and `docs/generated/drug_exposure_table.md` (v4 medication set, history):
  E computed as CL x (1 - fe) / B:P / Q_H with Q_H 20.7 mL/min/kg; cut-offs 0.3 and 0.7; 45 of 62 carrier medications
  with an E; 6 "high extraction and a route past the first pass".
- `docs/open_decisions.md` 9.133 and `docs/records/2026-11/item37k_pass_check_2026-11-28.md`: D_N 0.17 is adopted by
  citation, its likely origin a rat-liver fit (Roberts and Rowland 1986, J Pharm Pharmacol); values read 0.12-0.35;
  no human-liver measurement; Sodhi, Wang and Benet 2020 abstract beside it.
- `docs/exploration_queue.md` items 24 and 25.
- `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` (P5): `grep -i` for "dispersion", "narrow", "stirred"
  and "extraction ratio" finds NOTHING in it. The brief says it has a section on the narrowing and 37k's dispersion
  form "as it stands with the addition of 12 December 2026"; the file in this worktree at f586855e has no such
  section. Reported in the record; the P5 record is read for what a `clears` edge is (next step).

Next: read P5 sections 5-6 for the meaning of a `clears` row; then the algebra and numbers for the three models; then
sources (Pang and Rowland 1977; Roberts and Rowland 1986 parts 1-2 and J Pharm Pharmacol; the perfused-liver binding
experiments; the 2019-2022 exchange between the Benet group and Rowland, Roberts and Pang).

## Step 2 (P5 record sections 5, 6 and the 12 December block read; computation)

- P5: a proposed `clears` row is an enzyme the FDA label names for a medication, with a role (main, contributing,
  minor, none, unknown); the edge is enzyme -> medication, sign -1 (37k's dated note of 7 December). No magnitude, no
  extraction ratio, no liver model enters a row. 420 rows, 336 candidate edges (round 13 count, under the waiver).
- Computation written and run: `clearance_narrowing_dispersion_2026-12-12_elasticities.py` (beside the record;
  standard library; output also saved as `DISP_pages/elasticities_output.txt`). Elasticities of unbound AUC to f_u and
  to CLint, intravenous and oral, at fixed observed E, for well-stirred, dispersion (D_N 0.35, 0.17, 0.12) and
  parallel-tube. Hand checks: parallel-tube intravenous at E 0.7 = 1 + 0.3 ln(0.3)/0.7 = 0.484 (script +0.48);
  parallel-tube oral at E 0.95 (R = 3) = 1 - 3 e^3/(e^3 - 1) = -2.16 (script -2.15). Limit D_N -> 0 of the dispersion
  formula is exp(-R) (a -> 1 + 2 R D_N).
- Result (inference by algebra, no source yet): row "IV; low ER: No" unchanged in every model; row "IV; high ER: Yes"
  holds, a little weaker at a given E (0.55 at E 0.7 for D_N 0.17 against 0.70); row "Oral; hepatic: No" is exact ONLY
  in the well-stirred model: under dispersion the unbound oral AUC FALLS as f_u rises, elasticity -0.13 at E 0.3,
  -0.50 at E 0.7, -1.04 at E 0.9 (D_N 0.17). Sign of every CLint elasticity is negative in every model.

Next: sources. PubMed for Pang and Rowland 1977, Roberts and Rowland 1986 part 2, the perfused-liver binding
experiments, and the 2019-2022 exchange.

## Step 3 (abstracts read: PubMed connector, saved from Europe PMC REST into DISP_pages, each with .json of address, time, SHA-256)

- Roberts and Rowland 1986 part 2, PMID 3783447, doi:10.1007/BF01106707 (df7278ac25ed71d9.txt): abstract only. The
  steady-state form "is developed and explored with respect to changes in blood flow, in binding within blood, and in
  hepatocellular enzyme activity"; two asymptotes are the well-stirred and parallel-tube models; "It is concluded that
  the dispersion model is consistent with the data." MeSH carries "Administration, Oral" and "Injections, Intravenous".
- Part 1, PMID 3783446 (8f1753f5e6b20770.txt): "The experimental data suggest a high degree of dispersion".
- Roberts and Rowland 1986 J Pharm Pharmacol, PMID 2871151 (13db650daeaa6249.txt): rat isolated perfused liver against
  microsomal data, E 0.01 to 0.995; dispersion "described the data better than either".
- MEASURED, binding perturbation in isolated perfused rat liver, the experiment that bears directly on row 1:
  - Jones et al. 1984, PMID 6716274, no DOI in PubMed (15e138f8dfd16b36.txt): a highly cleared beta-blocker, f_u varied
    0.1 to 0.65 (n = 21); "The unbound steady-state [...] concentration in the hepatic venous effluent remained
    unchanged, despite an almost 7-fold increase in the free fraction"; "conform precisely to the predictions of the
    venous equilibrium model and are incompatible with the sinusoidal model, which predicts a 100-fold decrease".
    This IS the oral-row quantity (portal infusion, recirculating: unbound outflow = unbound systemic concentration).
  - Smallwood et al. 1988, PMID 3379592, doi:10.1002/jps.2600770410 (3f07c4721480b6bb.txt): same compound, flow 16
    against 32 mL/min, 8 livers: outflow concentration independent of flow; conforms to venous equilibrium.
  - Rowland et al. 1984, PMID 6491897, doi:10.1007/BF01059274 (0081711ad6f7fd61.txt): a benzodiazepine, single pass,
    albumin varied; E 0.93-0.995 without binding; "more consistent with the 'parallel-tube' model than with the
    'well-stirred' model".
  - Byrne et al. 1985, PMID 3989694, doi:10.1002/jps.2600740221 (0e7ec7a2dc96d9ea.txt): re-analysis of literature
    data; the benzodiazepine data "clearly conformed to the predictions of the sinusoidal perfusion model"; a
    hydantoin (E 0.69) "failed to discriminate".
  - Wang and Benet 2019, PMID 31563869, PMC7042717, doi:10.1124/dmd.119.088872 (7be1b69fe1c95575.txt): repeats the
    benzodiazepine experiment; with low protein added "results that were not consistent with the dispersion and
    parallel-tube models"; equilibrium binding of very highly bound compounds time-dependent.
  - Schulz Pauly et al. 2023, PMID 37188529, doi:10.1124/dmd.123.001326 (f10d8c2f8d415614.txt): the same literature
    datasets; all four models predict poorly unless saturable albumin binding is accounted for; then "the well-stirred
    model best reconciles".
  - Sodhi, Wang and Benet 2020, PMID 32305951, PMC7289046, doi:10.1124/dmd.120.090530 (86deb022b10243d8.txt): "the
    simple but unphysiologic well-stirred model is the only model that can describe all trustworthy published
    available data"; "Although the dispersion model of hepatic elimination more adequately reflects physiologic
    reality, there are no convincing experimental data that unambiguously favor this model."
- So the measured record is split, and it is split exactly on the quantity that decides row 1.

Next: full texts where open (PMC7042717, PMC7289046); the other side (Pang et al. 2019; Rowland, Roberts and Pang
2022; Jusko and Li); Pang and Rowland 1977; Diaz-Garcia 1992 (D_N from binding perturbation); human evidence on oral
unbound AUC against binding.

## Step 4 (more sources; all saved in DISP_pages with address, time, SHA-256)

- Berezhkovskiy 2010, PMID 19827100, doi:10.1002/jps.21958 (9cdee12db3863221.txt, abstract only; found by PubMed
  search): THE STATED SOURCE for the changed row. "Based on the application of the parallel tube or dispersion models
  it is shown that for the most common case of orally administered drugs eliminated mainly by hepatic metabolism the
  increase of protein binding may be beneficial for drug action. In contrary, consideration of this case using the
  well-stirred model suggests that changes in protein binding do not influence drug efficiency." And for nonhepatic
  elimination after oral dosing and for parenteral dosing, "the decrease in protein binding would lead to the increase
  of unbound drug exposure". "supported by experimental data" - which data is in the full text, not read (Wiley,
  closed; not in PMC).
- Measured D_N by perturbing binding, single-pass isolated perfused rat liver:
  - Diaz-Garcia, Evans and Rowland 1992, PMID 1629795, doi:10.1007/BF01071000 (179fd7e8e9dbee7b.txt): a
    benzodiazepine; D_N 0.337 +/- 0.197 from f_u against F; 0.393 +/- 0.128 from flow; 0.251 +/- 0.093 from a bolus.
  - Hussein, Evans and Rowland 1993, PMID 8229684, doi:10.1002/jps.2600820904 (53406fe0fd4ae424.txt): an arylacetic
    acid; dispersion "significantly better" than both others; D_N mean 3.03, range 0.89-7.56, "significantly greater
    than that predicted from considerations of the transverse heterogeneity of blood flow".
  - Chou and Rowland 1997, PMID 9383746 (cc1717c696468b40.txt): D_N 0.35 constant, a barbiturate; Chou et al. 1993,
    PMID 7902258 (7d0e97e2ccb7287e.txt): 0.28-0.39 across a homologous series; Evans et al. 1991, PMID 1682446
    (80b47c37fe102f3b.txt): 0.354 +/- 0.076 and 0.456 +/- 0.078 for albumin.
- Pang and Rowland 1977 part I, PMID 599411, doi:10.1007/BF01059688 (57eeb36c99508f93.txt): no abstract in PubMed;
  title only. Not read. Parts II and III (PMIDs 599412, 599413): no abstracts; titles say the evidence favoured the
  well-stirred model for an amide local anaesthetic in perfused rat liver.
- Pang et al. 2019, PMID 31398312 (0ddc3f7e150a2d66.txt, abstract); Pang, Lu and Mulder 2024, PMID 39013583
  (27b6c1d5322a8b83.txt, abstract): "liver blood flow is dispersive and closer to the DM in nature"; Li and Jusko
  2022, PMID 36195337 (8aeb9da65a6a1dea.txt, abstract): "Drugs with low ER showed no differences as expected"; Li and
  Jusko 2023, PMID 36732075 (5b4f8cbaa02e49a5.txt, abstract): "the dispersion model (DM) is the most physiologically
  sound".
- Benet and Sodhi 2024, PMID 39564109, PMC11574206, doi:10.3389/fphar.2024.1456677: FULL TEXT read (PubMed connector;
  saved from Europe PMC as 715912df0dbaa1de.txt, CC BY 4.0 in its XML): Eq. 6 (the well-stirred form) claimed
  model-independent; "There are no valid experimental studies that unambiguously demonstrate that IPRL data are better
  fit by the parallel tube model (PTM) or dispersion models"; Fig. 1 re-plot of the 1986 correlation after correcting
  IVIVE underprediction.
- Full texts tried and not served: PMC7042717 (Europe PMC fullTextXML HTTP 500 at 20:16 and again at 20:17 UTC after a
  wait, as on 28 November; PubMed connector "PMC sent no full text"); PMC7289046 and PMC12164722 (PubMed connector, the
  same message). Mehvar 2018, PMID 30041730, doi:10.18433/jpps29896 (record 7e9685877f6f9750.txt): the publisher's
  page is disallowed by its robots file (journals.library.ualberta.ca); Consensus marks a full text as available, not
  used, the licence not being verified (Opus work). Hochman 2015 Table 2 (in the repository's record) not re-read.
- Consensus search saved as consensus_search_1_2026-12-12.txt (20 results; used to find Berezhkovskiy 2010, Mehvar
  2018, Dong and Park 2018, Nagar 2024).
- Computation: D_N 3.03 added to the script; limit check at R = 3 (D_N 1e6 gives 0.25 = well-stirred; D_N 1e-4 gives
  0.0498 = parallel-tube). Jones 1984's "100-fold" pins R = 1.1 at f_u 0.1 under the parallel-tube model (my
  inference); with that R the same experiment would show a fall of 7.4-fold at D_N 0.17, 4.0 at 0.35, 1.3 at 3.03 and
  none in the well-stirred model. The experiment observed none.

Next: write the record.

## Step 5 (record written; checks) - pass finished, 12 December 2026

- Record written in nine sections: `clearance_narrowing_dispersion_2026-12-12.md`.
- Mechanical check: 32 quoted fragments of the record compared with the saved pages after stripping markup and
  punctuation; all 32 found. Numbers in the record re-read against `elasticities_output.txt`.
- Verdict: row "IV; low ER: No" holds; row "IV; high ER: Yes" holds with a graded, slightly higher boundary; row
  "Oral; hepatic: No" fails as written at intermediate and high E under the dispersion form (opposite sign), stated
  by PMID 19827100 and derived here; the measured record is split (PMID 6716274 against PMIDs 6491897, 1629795,
  8229684); no `clears` edge of P5 changes sign or existence.
- Owed (not done here): licence checks and `docs/references.bib` entries (Opus; list in record section 8);
  registration of the record in `configs/documentation_registry.json` (the session's); retry of the full texts of
  PMC7042717, PMC7289046, PMC12164722; library copies named in question 6; Mehvar 2018 once its licence is verified;
  Hochman 2015 Table 2 re-read for the model it assumes.
- The brief's reference to a section of the P5 record on the narrowing matches nothing in this worktree (record
  section 1, question 5).
