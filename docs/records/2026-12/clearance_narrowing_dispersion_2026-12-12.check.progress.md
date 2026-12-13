# Substance check of pass DISP: progress log

Check on Fable 5.2 (the system prompt names `claude-fable-5-2`), 12 December 2026. Record checked:
`docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md`. Report:
`clearance_narrowing_dispersion_2026-12-12.check.md` beside it. Nothing else is edited.

## Log

- Step 1: read the record (9 sections), the pass's progress log, the mechanical check's log (`.mech.progress.md`,
  Opus, round 1) and the script. Saved pages are at `<scratchpad>/fable_queue_1212/DISP_pages/`. Next: re-run the
  script and recompute the numbers the conclusions rest on; then re-read the saved abstracts in context.
- Step 2: script re-run; output byte-identical to the saved `elasticities_output.txt`; every number of sections 0, 3
  and 5 re-read against it and found there. Formula checked by hand against the closed-boundary form (the script's
  overflow-safe rearrangement is algebraically the same). "0.70 is reached near E 0.83" recomputed: 0.831 at D_N 0.17
  (0.808 at 0.35). Jones inference recomputed: R 1.105 at f_u 0.1 under the parallel-tube form gives a 100-fold fall
  over 6.5-fold f_u; at THAT R the dispersion form gives 7.4 / 4.0 / 1.3 (record's numbers reproduced). But the
  record's own rule (section 3) is to hold the observed E fixed, not R: at the same observed E (0.669) the falls are
  9.8-fold (D_N 0.17), 5.4 (0.35), 1.6 (3.03). Direction of the record's conclusion unchanged, stronger. How Jones
  et al. anchored their "100-fold" is not in the abstract: an assumption of the inference, not stated in the record.
- Step 3: saved abstracts re-read in context (all 25 Europe PMC records + the full text 715912df0dbaa1de.txt).
  Findings so far: (i) the sentence of PMID 36195337 that the record quotes for the low-extraction row ("[...] showed no differences as expected") is about fitted CLint and
  Kp between models, not about binding and unbound exposure; (ii) PMID 36732075 "more remarkable differences" is about
  the number of sub-compartments of a series-compartment model, not about the three models directly; (iii) PMID
  6491897 says parallel-tube against well-stirred and names no dispersion form (section 0 lists it as fitting the
  dispersion form); (iv) PMID 31398312 is 2019 and cannot contest a 2024 position; PMID 39013583's abstract does not
  address the claim; (v) Hussein 1993 (D_N 3.03, range 0.89-7.56) is, on the oral row's quantity, near the
  well-stirred side, so the record's "split" is two compounds near well-stirred, one (contested) near the tracer D_N;
  (vi) Jones is recirculating, the three others single-pass: "the same preparation" is the organ, not the design.
  Next: section 5 counts against the generated table; 37k text and the 28 November check; the 10 October record.
- Step 4: section 5 counts re-read in `docs/generated/drug_exposure_table.md` (lines 48-58): 62 / 45, the route by
  class table and the 6 named medications all as the record says. Item 37k (`docs/preregistration.md` 3360-3400) and
  the check of 28 November re-read: the form, the 0.17 / 0.12 / 0.35 values and "no human measurement" are as the
  record reports them. `docs/records/2026-10/drug_entry_nodes.md` 242-277 re-read: the rows and the session's
  inference are as reported; Benet 2018 was not re-read by the pass or by this check.
- Step 5: sources the pass did not try, searched through the PubMed connector (12 December 2026; abstracts read in
  the connector's answer, nothing saved as a page):
  - Keiding and Steiness 1984, PMID 6747843 (J Pharmacol Exp Ther 230(2):474-7; PubMed holds no DOI): the same
    beta-adrenoceptor antagonist, recirculating perfused rat liver, flow raised from 9 to 14 mL/min, 13 of 14
    experiments: "the data reject the venous equilibration model but are consistent with the sinusoidal perfusion
    model". This is the "different group" that the Smallwood 1988 abstract (which the record cites) names as
    disagreeing. The record does not mention it.
  - Morgan and Smallwood 1990, PMID 2178850, doi:10.2165/00003088-199018010-00004 (Clin Pharmacokinet 18:61-76,
    review): for oral dosing "The greatest differences are seen in predicting the effect [...] of changes of
    hepatic blood flow on blood concentrations, and changes of protein binding on unbound blood concentrations";
    "Until more data on the applicability of the models are obtained in humans, the undistributed sinusoidal and
    venous equilibrium models [...] should both be used". A second, independent statement of the record's main
    conclusion, from the laboratory of the Jones experiment.
  - Lalonde et al. 1990, PMID 2328552, doi:10.1038/clpt.1990.56: humans, oral dosing for 6 days, two enantiomers of
    the same antagonist that differ in binding, and an older group with more alpha-1-acid glycoprotein and a lower
    unbound fraction: "After protein binding was accounted for, the unbound oral clearance of each enantiomer was
    similar in both groups." A human observation on the oral row's quantity (weak: small binding differences).
  - Belpaire et al. 1989, PMID 2722116, doi:10.1111/j.1472-8206.1989.tb00667.x: rat in vivo, inflammation, oral AUC
    up 20-fold against a 4-fold fall of the unbound fraction, read by the authors as a fall of intrinsic clearance:
    confounded, but in-vivo data on the oral quantity exist.
  - Benet and Hoener 2002, PMID 11907485, doi:10.1067/mcp.2002.121829 (no abstract): the paper the three rows come
    from; not tried by the pass for which liver model it derives them in.
  Next: write the report.
- Step 6: report written (`clearance_narrowing_dispersion_2026-12-12.check.md`): verdict, what was recomputed, three
  blocking findings (B1 the omitted contrary flow experiment; B2 two quotations cited for what their sentences do not
  say; B3 absence of human evidence reported without a logged search, and one found), eleven non-blocking (N1-N11),
  the list of sources not tried, and what this check did not do. Check finished, 12 December 2026; not stopped.
