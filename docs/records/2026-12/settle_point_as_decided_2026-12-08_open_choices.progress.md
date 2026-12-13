# open_choices progress log (Opus, 8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/settle_point_as_decided_2026-12-08_open_choices.md`; the filing note of that file says whether
> the pass finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's scratch
> directory name its working copy, which is not kept.

Pass: open_choices. Read-only on the repository worktree record-answers-1208 (HEAD 666599cc).
Brief: enumerate every design choice the as-decided version leaves open; for each, the registered quote, options in the repo,
the departures each option closes/reduces/leaves (derived here from functional form), and which option is closest in form.
Excluded by the owner: one-gain-per-relation and any parameter- or dimension-count argument.

## Log
- Step 0: created directory; repo HEAD 666599cc; preregistration.md 4181 lines, open_decisions.md 319 lines, study_sheet.md 436 lines.
  Next: read prior reports (definition.md s2, s3.3-3.5; refute_counter s7; refute_evidence).
- Step 1: read prior reports. definition.md s2 (as-decided: five open points 2.1: node/edge, form+slope, gain param+37g reach,
  scaling after forward_cone, place of b and pH) and s3.3-3.5; refute_counter s7 (M1 complete-loss collapse; M5 Millman;
  M2 baseline; M3 rest periodic; M4 unstable rest; M6 gene branch chosen by solver; M7 falling ramp; M8 attention head);
  refute_evidence (withdrawn: unit-dependent amplification for the BUILT model -- becomes meaningful only once units fixed by
  fractional reading/floor/headroom; integrator in a loop gives isolated root; scalar averaging examples; entry-edge exemption
  breaks max-norm contraction on drug-entry graphs; "no divisor" reading of R7 is admitted).
  Next: read registered text directly at HEAD 666599cc (line numbers may have drifted).
- Step 2: read PR 37e (3090-3123), 37f (3125-3165), 37g (3167-3204), 37h (3206-3248), 37k (3355-3397), 38 (3575-3640),
  40 (3989-4073), 42 (4112-4176) at HEAD 666599cc. Line numbers: 37f starts 3125, item 40 3989, item 42 4112 (unchanged from
  definition.md). Key quotes saved in report. Next: OD rows.
- Step 3: read OD:201 (9.81) in full. Key: options (a) map at nodes by mechanism annotation; review (ii) 1-Lipschitz fails for
  gain depending on another state (cases 2,4,6,9,10), two-pass gate or constant-gate; (iii) multistability excluded by
  contraction; 6 Nov (2) MM edge f(x)=e x/(1+(1-e)x), f(-1)=-1, f'(0)=e, ceiling (1-e)/e?? -- row says "rises toward K/S0";
  f'(-1)=1/e; (3) saturation belongs to the edge; candidate relations substrate_of, cofactor_of, metabolite activates/inhibits,
  transport; encodes etc linear; (4) Level 1: e as fixed weight per edge, "only e relative to the node's other inputs would
  survive" through edge_weight share, needs own path after share; Level 2 per-edge nonlinear map, source-side, needs divisor or
  leaving normalisation. "Nothing here is ruled".
  Next: 9.112, 9.118, 9.138, 9.153, 9.157, 9.158, 9.110.
- Step 4: read OD:232 (9.112: VM_c conductance edges g_i|E_i-V|/g_total + pump-clamped pool sensitivities; shunt not
  representable, a gain change of VM_c's other inputs; carrier gap; extracellular pools 0), OD:238 (9.118: chronic
  exposure/receptor plasticity, design open; proposal "slow adaptive state per receptor node driven by integrated occupancy,
  read twice"), OD:259 (9.138 search deferred; stability criterion listed as part of the row), OD:263 (9.153 ramp rulings),
  OD:267 (9.157 (a)-(f), still owed saturation commit withdrawing normalisation + clamp).
  Next: 9.110, 9.158.
- Step 5: read OD:230 (9.110: fractional reading needs input weight fixed at 1 and seed as fraction; option (2) phi(x)=a_up x+ - a_down x-;
  status "the owner's") and OD:268 (9.158: reach threshold 1e-10 on settled h; attention first key |v|; profile columns are the states
  behind winning logits; open: profile representation, etc.).
  Next: study sheet as-decided passages; then code (LRE relation_gain, input weight, bottleneck, pH; exposure_ramp.py).
- Step 6: read SS:26,36,56,62,76,176,217-221,244,256,275,337,345,363-374,378 (as-decided passages) and
  docs/nonlinearity_inventory.md case rows 1, 9, 10; OD:217 (9.97) ruled 8 Nov: G beta gamma conjunction as "plain positive
  edges weighted by resting Gs activity, the linearisation of the conjunction at rest" (fold line 15).
  Next: code: relation_gain, input weight, class_bottleneck, pH weight, entry edges, NORMALISATIONS, exposure_ramp.py.
- Step 7: code read. LRE:1302-1307 relation_gain = maximum_gain * (sigmoid | tanh)(logit); LRE:1486-1487 injection weight
  exp(log_input_weight) learned per channel; LRE:1489-1530 class_bottleneck: b from graph, class weights and WHICH nodes are
  seeded only, "No parameter enters this ... carries no gradient", b in [0,1]; LRE:1404-1430 pH weight w=exp(-(dpH/width)^2),
  dpH=-log10(1+s*delta), a function of the proton node's state, in (0,1]; ER:1-60 prototype docstring.
  Next: item 29 (occupancy as magnitude) and 37h/37k renormalisation "to 1 per drug"; grep input weight rulings.
- Step 8: read PR:2470-2556 (item 29: "occupancy is the magnitude", occupancy=C/(C+Kd)); OD:254 / PR:3367 (37k: "the
  sourced-ratio version renormalised to 1 per drug"); SS:58-62 ("in proportion to their occupancy"). Tension recorded:
  absolute occupancy (item 29) vs share renormalised to 1 per drug (37k) as the ramp's full exposure.
  Derived (to check numerically): MM edge f=e x/(1+(1-e)x): f(-1)=-1, ceiling e/(1-e)=K/S0, so e=H/(1+H); Hill edge n:
  e=n(1-theta), H=(1-theta)/theta, so e=nH/(1+H), floor exactly -1 at x=-1; pilot stand-in S'(0)=nH/(1+H) but S(-1)>-1.
  Next: 37j double counting check; relation timescale doc; then numerics.
- Step 9: read 37j opening (PR:3298-3310: sequestration weight (1-fu) x carrier share, fu an attribute of the drug node);
  found docs/records/2026-10/relation_timescale_ordering_2026-10-26.md (Fable, not registered; "the partition is a function of
  the observation time rather than a list") and docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md
  (status "not evidence", owner 27 Oct; s3.4 fast/slow Tikhonov partition, acute fast layer vs full fixed point; R2 masked loops).
  Planned list of 19 choices (form, place, slope/Level1, floor+complete loss, headroom attachment, gain param, scaling,
  bottleneck, pH, input scale/units, N levels, gene branch, stability rates, settle tolerance, product device, chronic/timescale,
  VM_c, pool, drug node feedback). Next: numerics script.
- Step 10: numerics run: open_choices_checks.py -> open_choices_checks.out (C1-C13), open_choices_checks2.py -> .out (D1-D4).
  Results: MM edge f(-1)=-1, e=H/(1+H), slope<1 always; Hill edge e=nH/(1+H), f(-1)=-1, slope>1 for n>(1+H)/H; stand-in
  S'(0)=nH/(1+H) but S(-1)=-0.462 (H=1,n=1), -1 only asymptotically; node MM has pole at -1/(1-e); product E*g(S): additive
  forms miss the cross term and can flip sign (yE=+0.5,yS=-0.5: exact -0.0625, edge-additive +0.125); multiplicative
  (log-additive) exact; knockout loop e=0.9,d=0.9: hard floor -0.5525 (=linear), stand-in -0.345, exact -1; bottleneck b N(x)
  floor -b; inside-loop compounding 0.16 vs 0.32; stand-in loop bistable at loop gain at rest 0.81 (a=1.2,H=3) because its
  steepest slope is at x=lnH/n>0; MM (concave) loop with stable rest has no second state above rest; unbounded loop a=1.1
  diverges; no divisor unit weights scale with in-degree k; knockout -w with stand-in needs input -5.29 for -0.99; ring bound
  8 / 24.2 rechecked; moiety edge weight -A0/B0 and headroom B0/A0; midrange -0.375 vs mean 0; ||(I-J)^-1|| 10/100/1000;
  occupancy scaled 0.225 vs recomputed 0.692 at k=1/4.
  Next: write report sections.
- Step 11: wrote report s0 (scope, withdrawn claims), s1 (template, departure tags P/MM/L/CT/G>1/BI/PA/S), s2 table of 19 choices. Next: s2.1-2.19.
- Step 12: verified line refs: PR:2488 occupancy, PR:3395 silent clears, PR:3376-3377 clears, PR:4138 fallback, PR:4130 no uniqueness, ER:38 quasi-Newton, LRE:1499 b<=1, LRE:1509 no parameter, LRE:441, run_main_model.py:2046, pilot :46, :86, :146-147, membrane_potential.py:10,15. Derived (no example built): for a cooperative system with a rising input, step-from-rest and ramp both reach the least fixed point above rest; differences need mixed-sign loops or a non-flow solver.
- Step 13: checks3 run: stand-in == Hill edge in log fold change ln(1+x) (max diff 9e-16); Hill inflection above rest iff theta<(n-1)/(2n); Hill loop n=2 theta=0.1 a=0.5: rest stable (0.81) with second stable state 2.0 and unstable 0.5; isozyme loss: no divisor -0.8 for any k, shares -0.8/k. LRE:51-56 read (substrate_of 'mass action'; isozymes as partial redundancy 1/k). Next: write s2.1-2.7.
- Step 14: wrote s2.1-2.7 (C1-C7). Next: s2.8-2.19.
- Step 15: fixed line refs PR:3154, PR:3102, PR:3175-3176.
- Step 16: wrote s2.8-2.14 (C8-C14). Next: s2.15-2.19, then s3-s5.
- Step 17: fixed ER:49-50 and timescale record :24-25; LRE:97, LRE:56 ok (report says LRE:55-56, acceptable span).
- Step 18: checks4: node set by balance against an MM consumer: y_S=(1+y)(1-rho)/(1-rho(1+y))-1, floor -1 exact, slope at rest 1/(1-rho)>1, convex, pole at y=1/rho-1 (no steady state beyond). Not a saturating map; not on the table. To add to C1.
- Step 19: added the consumer-balance form to C1 (report s2.1) and its closest-in-form line. Next: s2.15-2.19.
- Step 20: wrote s2.15-2.19 (C15-C19). Next: s3 (closest-in-form combination; what no option closes), s4 Fable, s5 discrepancies.
- Step 21: wrote s3 (departure-by-choice table, closest-in-form combination and residue, how registered words lean, held-out note), s4 (16 Fable items), s5 (7 discrepancies). Next: final consistency read; then StructuredOutput.
- Step 22: prose check: only quotations keep the word; fixed one prose use (line 726).
- Step 23: relabelled numerical checks K1-K13 (K3b, K5b) in open_choices_checks.py and its .out, and in the report (35 references), to separate them from the choice keys C1-C19. Next: add a note on labels in the header; final read; StructuredOutput.
- Step 24: final read part 1: fixed the 9.135 quote ("an enzyme's pH optimum fixed at ..."), the 37g citation, the PA wording, the monotone-system sentence.
- Step 25: C17: derived and checked full-block exact change g_k(V-E_k)/(g_tot-g_k) vs linear g_k(V-E_k)/g_tot, ratio g_tot/(g_tot-g_k) (1.4286 at share 0.3); report updated.
- Step 26: added s6 (map from brief items to choices). Report complete. Next: StructuredOutput.
- Step 27: reflowed two long lines; fixed PR:4053-4054. Worktree untouched (git status empty, HEAD 666599cc). Calling StructuredOutput.
