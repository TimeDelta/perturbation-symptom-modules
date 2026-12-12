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
