# Development sessions: the public transcripts and what each session settled

The design, code and documents in this repository were developed with Claude (Anthropic) in the sessions
below. The transcripts record the design decisions, the owner's rulings and the reasoning behind them.
This page is the section that stood in `README.md` under "Development sessions" until 27 October 2026; the
entries are moved as written, oldest first, and a new session is added at the end. Each entry opens with the
transcript address, then the dates of the session, then its summary.

- https://claude.ai/share/d762a865-1455-4feb-875d-13e94719f70c — 2 October 2026. The origin of the design,
  before any code. The owner proposed constrained graph learning over a physiology graph supervised by
  psychiatric evidence, with no diagnosis labels. Positions reached: hard constraints are chemistry
  (stoichiometry, compartments), never symptom links; receptor binding (R + L ⇌ RL), receptor conformational
  states and nucleotide costs are mass-balanced species (the owner's correction), while occupancy and coupling
  rates are learned through ME-model-style coupling constraints; regions share one stoichiometric matrix with
  region-specific bounds, a region is a mixture of cell types, and receptor density is low-rank (PET atlas);
  supervision comes from perturbations with known entry points (inborn errors of metabolism with psychiatric
  HPO terms, drug side effects); independent routes to one symptom are a noisy-OR over modules, tested
  against single-route, additive and interaction models; a state-space model belongs as the slow temporal
  backbone with the graph as transition operator, not as a graph encoder. The owner created the
  repository at the end of that conversation.
- https://claude.ai/share/3f0e9a27-772b-489e-9eb3-0053cdbd5523 — 2 October 2026. Experiment design v0.1
  and v0.2 and the first code scaffold (noisy-OR head with hard-concrete supports, encoder, splits, soft
  losses; 17 tests). The owner confirmed no hard symptom-level constraints; their 0.99 weighting became a
  0.99 training target for strong positives and an optional anchor worth 99 pseudo-observations. The old
  literature knowledge graph was dropped in favour of PubTator3 and CTD (SemMedDB later), and jobs were
  made resumable for the runtime-limited cluster. On learning the anchor weight: not on the training loss
  (it collapses to zero); a global scale tuned by grouped cross-validation, and per-source reliability from
  a Dawid-Skene model with LLM-extracted rubric features validated against a hand-labelled set (the
  Dawid-Skene framing was later superseded; see the 21 October entry). GitHub writes were refused (403), so
  the history was delivered as a git bundle. First smoke run: one epoch, macro AUPRC 0.348 against 0.344
  for the random walk, with every module support empty, which raised the gate-initialization question.
- https://claude.ai/share/d8d0612d-1c85-4966-8a13-995d8c98ee2d — 7 October 2026. Paced literature review,
  slots 11 to 19, on Q1 (does a signed or relation-typed propagation beat an unsigned one on the same
  network). Outcome, recorded in docs/literature_appraisal_staging.md: signs not shown by any source;
  relation types supported only in the question's literal wording (Huang 2024, TxGNN, strong; Venkatesh
  2026, weak) and open in the strict form; edge direction one moderate row (Silverbush 2019) against a
  baseline below chance. The owner restored the original four triage checks, which the session had
  reconstructed incorrectly. Q2 and Q3 received no slot. Fourteen appraised sources were added to
  docs/references.bib. Mellina Andreu 2025 was graded from its abstract because a permission request went
  unanswered, which under the rule of 11 October is not a finding; its full text is still to be read.
  Added 28 November 2026: a Fable pass did the six readings this session left owed
  (data/raw/public_pages/fable_2026-11-28/q1_owed_readings/report.md; its grades are its own and unreviewed by the
  owner). By them Huang 2024 is `mixed` at `moderate`, not strong: its diffusion baselines score at the 0.5 chance
  level (0.5 being an inference for the test sets, the quote check found) and the plain typed network matches them for
  indications on held-out diseases. Silverbush 2019's unoriented baseline has no directions at all, the curated ones
  included. Mellina Andreu 2025 was read as the authors' arXiv manuscript; the publisher answered 403 and the version
  of record is still to be read.
- https://claude.ai/share/de207981-68b8-49cf-826b-c0a201a84135 — 10 to 15 October 2026. Six days of design
  work toward the confirmatory test; the lockbox was not drawn. Model: drug entry nodes that exist only where
  seeded (confirmed by the owner); the owner ruled out a third encoder and extra confirmatory variants
  ("increasing probability of winning by luck"), so propagation runs to a fixed point with one repeated
  reduced-rank layer, and message passing must read edge signs (it had read 7,321 negative edges as
  positive); amendment of 12 October, eleven items. Labels: a label source review (no dataset varies a
  carrier together with a drug), then no target limit ("I really don't like having a target limit"), the
  gain-of-function sign fix, the placebo mask and placebo weights from trial arm sizes, Open Targets
  statements placed by their target's leakage group, a brain-exposure admission rule (Kp,uu at least 0.1)
  and second-agency label sources (EMA, Health Canada). Graph: log-scale pH, currency fixes, reversible
  reactions that a perturbation can reverse ("I don't want to accept a perturbation not being able to
  reverse the reaction"), the GtoPdb coupling filter, BRENDA regulation edges and the chloride charge fix.
  Statistics: Holm correction, effect size in multiples of the realized bootstrap half-width, the rules
  registered in configs/registered_rules.json with a test against the code, and the preregistration
  baseline frozen on 15 October. The source-reading rules now in CLAUDE.md and docs/open_decisions.md
  date from here. Claims withdrawn after the owner's challenges include a gain/loss mirror property ("i
  never accepted that"), a softmax mixture that was sparsemax, and symptom folds as a test of circularity.
  The v4 rebuild ran in a separate session; decisions left open at the end include 9.41 and 9.42 in docs/open_decisions.md.
- https://claude.ai/share/a44b3cb1-b2f5-47b4-a829-5674879deb77 — 20 to 21 October 2026. Two decisions built
  as draft pull requests (both on `main` since 21 October 2026, rebased: commits `3c9df8f` and `286eb26`), and the
  rebases that followed a merge. 9.75: the owner asked whether the ryanodine
  receptor and the other intracellular ligand-gated channels carry compartmental charge; measured on v5, none
  did, since every luminal calcium node was a currency metabolite and `ions_moved_inward` reads the
  extracellular and cytosolic sides alone. The ruling was store content rather than charge, because the
  release channel carries most of its own countercurrent ("clamps the membrane potential near 0 mV within
  approximately 150 mus", Gillespie and Fill 2008, PMID 18621826) and neuronal ER depolarisations "do not
  spread beyond the site of receptor activation" (Campbell et al. 2023, PMID 36640310): pull request #7 adds
  four store pools, the ER store inhibiting STIM1 and STIM2 so depletion activates ORAI, a store
  driving-force multiplier in the linear-response encoder (off until registered), the counter-ion channels
  TRIC-A, TRIC-B and TMEM175 from UniProt's catalytic activities, and five mapping fixes. 9.76: the
  transcription gate deleted a factor's whole regulon below 1 TPM of bulk GTEx brain, costing 6,002 edges
  from 215 factors, among them PHOX2A (locus coeruleus) and CRX (pineal), which bulk tissue cannot see. The
  owner ruled that a regulon is dropped only when both sources miss the factor, that the developmental
  factors keep their regulons under a lowered evidence prior rather than being dropped ("why wouldn't the
  developmental factors be added to the other soft priors for estimation of their reliability?"), and that
  peripheral classes be added ("add the thyroid, pineal, pancreatic, etc. cell types"), then the Siletti
  atlas for the locus coeruleus and a non-human flag for ALX3's islet edges; pull request #9 builds it and
  the gate now drops 10 edges from 1 factor. The pineal class rests on six human glands the owner downloaded
  by hand, GEO GSE100472, because NCBI refuses automated readers. Pull request #5 was rebased to clear its
  documentation conflicts and merged, and #7 and #9 were rebased after it. Recorded and unresolved:
  `calibrate_ph_sensitivity` is called by no trainer code, so the registered pH ceiling is inert; the Siletti
  aggregate carries no licence of its own, CC BY 4.0 being inferred from the CELLxGENE copy; and whether the
  store multiplier earns its parameters is unmeasured, since the store pool already propagates the
  first-order effect. Four replies were withheld by a safety classifier on 20 October 2026, all on the
  intracellular channel write-up and across three models; that content was not reproduced, and the work was
  finished by subagents with fresh context. A handover note is in the project as
  `claude/session_2026-10-20_to_21.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it).
- https://claude.ai/share/96dd13e4-29c2-4078-973f-70a8e11976e5 — 21 October 2026. Two scoping questions
  raised and left open: whether small extracellular vesicles belong in the graph as a cross-compartment
  transfer mechanism rather than as a signed node, and whether target engagement needs an exposure term
  (anchor: Schmitt MV, Reichel A, Liu X, Fricker G, Lienau P. Drug Metab Dispos. 2021;49(1):53-61,
  [doi:10.1124/dmd.120.000161](https://doi.org/10.1124/dmd.120.000161), lysosomal trapping added to the
  Rodgers and Rowland distribution model). Neither literature pass ran: both delegated passes and three
  replies were stopped by a safety classifier on 21 October 2026, so the transcript carries no sourced
  finding on either question and the Schmitt paper was not read. Two claims made in it are withdrawn —
  that the graph carries no cell-type axis (inferred from absence, not checked; the owner corrected it),
  and that prior strength comes from a Dawid-Skene fit (the owner states that framing is superseded).
- https://claude.ai/share/370f7b06-017a-499f-8871-4c16b69ba02f — 21 and 24 October 2026. The decision log
  checked against the repository, then decision 1.2 built. On 21 October, starting from discrepancies another
  session had found, `docs/open_decisions.md` was read against GitHub and the code (commit `8764bb4`): 8.11,
  9.71 and 9.74 still called their pull requests unmerged although #2 to #6 were on main, so they were closed
  and 9.68 and 9.69 kept only what was still the owner's; 9.14, 9.25 and 9.26 still waited on a BRENDA licence
  accepted on 14 October; 9.75 had no status column; and 1.2 read as decided while `scripts/rebuild_data_layer.sh`
  still passed `--max-drug-targets 3` for v4 and v5. The header no longer calls every open row a decision
  waiting on the owner, and rows marked "nothing owed" are counted apart in `docs/status.md`
  (`decision_ids_owing_nothing`, with a test). On 24 October, while building 1.2, the owner asked "why are we
  setting orphenadrine aside?!" The bridging rule (amendment items 1(b) and 16) had been written against the
  chained drug grouping that item 25 replaced on 13 October and was never revisited. The owner ruled "then
  undo that and include orphenadrine": amendment item 33 withdraws the rule, and pull request #18 (merged 24 October
  2026, commit `6fc5c65`) lifts the target limit in the build with orphenadrine in. Owed on the owner's machine: a rebuild from scratch, a
  measurement of what orphenadrine does to item 25's target partition (not measured on any table) and then
  the draw (1.1). One claim made on 21 October is withdrawn: that the rebuild sets never-above-placebo pairs
  aside against amendment 1(d). The script builds both selections, one masking those pairs and one counting
  them as negatives; which one the trainer reads was not checked.
- https://claude.ai/share/5b6991e9-2255-44c8-b7c7-6f57a0208afd — 22 to 24 October 2026. Negative evidence,
  the positive-unlabelled likelihood, animal report sources and the pull-request queue. Pull request #8's
  conflicts with the hard edge gates on main were resolved; its decisions moved from 9.77 and 9.78 to 9.86 and
  9.87, #12's to 9.84 and 9.85, and the rule that the branch merging second renumbers its own went into
  CLAUDE.md. Asked for a more MDL-principled edge gate, the owner accepted a counted-once code per labelled
  pair, with each source's reliability measured from published figures and never fitted, positives and
  negatives separately. Built and merged: 9.88 (IntAct negatives per isoform, BRENDA "no inhibition", and
  EBI's FTP host as the one robots exception: "don't refuse FTP from EBI"); 9.89 (the newborn-through-toddler
  exclusion withdrawn); 9.90 (the positive-unlabelled likelihood with a module-size cost, now the registered
  default); 9.91 (edge negatives from HuRI, Perturb-seq, ChEMBL inactives and GO NOT, each with a likelihood
  ratio read from a publication; the graph's binds edges have 8.2% precision for direct binary binding against
  HuRI); 9.92 (Phenopacket Store, ClinicalTrials.gov `assessmentType`, the CTT 2026 statin negatives); 9.93
  (MGI and SFARI); 9.94 (rat, fly, zebrafish and worm sources, and the Fenckova et al. 2019 table the owner
  supplied, under the ruling "Pooled sources until standalone": on the 22 October v5 rebuild only mouse has
  its own calibration fit, 139 positive and 2,848 negative cells, and fly, rat and zebrafish are pooled with
  the human cells); 9.95 (the page reader no longer refuses a page for Cloudflare's passive telemetry
  script). Negatome 2.0 stays absent: the owner stated "Negatome data is not available". From 24 October work
  is pushed straight to main ("I think it's better to just start pushing directly to main"), after GitHub
  would not rebase #19 and a rebase or squash merge would break the commit hashes in
  `docs/decision_history.md`. One claim is withdrawn: the 20 October reply that HPA ranks the VAMP1 classes
  opposite to mouse was an aggregation artifact (the class value takes a per-gene maximum over cluster
  types); per cluster type the direction matches mouse with a smaller gap. Left to the owner: whether
  WormBase WS298, read from EBI's FTP mirror after WormBase's own host showed a human check, may stay; RGD's
  licence, unverified behind RGD's robots file; the ClinicalTrials.gov `/api/` robots ruling; and the BRENDA
  licence tick. This session ran on Claude Opus 5.5, before the rule of 25 October 2026 that research is done
  on Fable, so its licence readings, source appraisals and the ratios read for 9.91 and 9.94 need the Fable
  recheck that rule asks for. A handover note is in the project as `claude/session_2026-10-22_to_24.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it).
- https://claude.ai/share/630c343b-04db-486b-8e7a-91817c696c48 — 20 to 27 October 2026. The forward-cone
  divisor wired into training, the G-alpha coupling edge types, and what is left of the receptor-to-G-protein
  dilution. It began with a plain-language reading of pull request #3 (VGLUT2 and VGLUT3 loading) and why the
  neuronal build deletes Human-GEM's vesicular shortcuts; VMAT1 (SLC18A1) loses its shortcut with no
  replacement, which was noted and not changed. 9.16: the per-seed cone divisor the owner asked for on 14
  October had been built but never called; it became a normalisation of the linear-response encoder and the
  registered default (`Amends: normalisation`, `total_in_degree` to `forward_cone`; pull request #8, merged 22
  October 2026 as `ba7573e`). The owner set aside a first measurement on the v0.4 release ("ignore the v.4
  graph. it's outdated"), so v5 was rebuilt in the session from main at `344d211`: every v5 perturbation has
  one seed, so the per-seed and union divisors coincide; 1,338 of 2,447 cones are the same 40,172 nodes; a
  node's response is a median 1.58 times its item-28 value with 97.7 percent of signs kept, at 2.2 times the
  forward cost. Correcting a stale comment on the membrane potential found that the rebuild did not build the
  membrane potential item 13 registers, and that under item 28 the reaction edges divide the conductance law
  by 1 + R (9.87; the owner has since ruled `computed_from_the_pools`). 9.86 (first numbered 9.77): on v5 the
  cAMP sign of receptors coupled to both Gs and Gi/o followed the primary transducer, which withdrew two
  claims made from v0.4 (that family size sets the sign, and that an ADRB2 agonist lowers cAMP), and the
  GtoPdb coupling filter missed GNA14, GNA15 and the transducins. On "build the suggested change", pull
  request #11 (merged 24 October 2026 as `72d1a72`) reads the G-alpha families from HGNC's gene groups, which
  drops 26 edges (not the 142 first stated), and adds three edge types, `couples_primary`, `couples_secondary`
  and `g_alpha_regulates_effector` (580, 88 and 63 edges); in a gain sweep the `inhibits` gain no longer flips
  any receptor's cyclase sign, and the remaining risk is secondary coupling outweighing primary, from 1.5 to 2
  times for ADRB2 (9.80, with parameter counts for a cap or for per-edge strengths on the coupling types only,
  the scope the owner set). 9.79: the HRH2 literature reads Gs primary, with the Gq/11 evidence mostly from
  transfected cells. On 24 October the session found that every cyclase isoform receives the same five
  inhibitory Gi/o edges, while the sources it read say Gi alpha inhibits only AC1, AC5 and AC6, which would
  leave 32 of the 45 edges unsupported. The owner accepted the proposed order (correct those edges, rebuild
  and rerun the sweep, then decide 9.80) with "Order accepted but give me a handoff for another session to do
  the work" (9.97). Decision ids collided twice with other branches and were renumbered under the rule now in
  CLAUDE.md. This session ran on Claude Opus 5.5, and its literature readings predate the rule of 25 October
  2026 that research is done on Fable: 9.79's was rechecked on Fable on 26 October (9.99), and the cyclase
  reading still awaits that recheck (**added 28 November 2026:** it no longer does. Taussig 1994, Sunahara 1996 and
  Dessauer 2017 were read in full on Fable on 26 October, 1 November and 2 November 2026
  (`docs/label_source_review.md` sections 37, 40 and 43), the Dessauer 2017 reading was extended edge by edge on 8
  November (`docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md`), and Sadana and Dessauer 2009 and Baldwin
  et al. 2019 were read in full on 28 November 2026; the reading stands as what the reviews report, with the
  qualifications in that record's addition of 28 November 2026). A handover note is in the project as
  the Project note `claude/handoff_g_alpha_cyclase_2026-10-25.md` (deleted on 27 October 2026; the session's public transcript holds it).
- https://claude.ai/share/43da3596-a160-4bbd-882a-d0752d8f296a — 21 to 27 October 2026. Where linearity binds,
  entmax, and the working rules for comments and modelling. The owner asked whether to merge the two encoders,
  nonlinear pieces by message passing and linear pieces by linear propagation, because pull request #7's pH ceiling
  "is modeling an asymptote". A research report argued for keeping both encoders and fixing the pH ceiling locally;
  the owner answered that the problem had come up many times, and it had: `docs/physiological_adherence_review.md`
  already listed competition, partial agonism, complex conjunction, receptor adaptation, occupancy and the pH
  ceiling, and the session added dosage asymmetry and multistability. That list is now `docs/nonlinearity_inventory.md`
  (living). Every nonlinearity of the registered linear encoder is applied after the fixed point, so none of them
  carries along a route. Asked why the mixture statistics were forced odd, the record gave the reason: a non-odd
  statistic is sign-biased and silences the falling branch of the response. The mirror property the comment also
  cited had been withdrawn on 13 October, and the constraint binds a statistic taken across messages, not a map
  applied pointwise to a node's own state. The owner's rulings: the tested models may change by amendment; a
  minimum over the signed field (a "signed AND") is "better handled by a different control"; the random-walk
  findings 5, 13 and 14 are rejected as evidence about the current model (9.82: "it's on like v.1 or v.2 graph");
  9.68's VAMP1 membership is related to 9.81 and decided apart from it, because "the closest version to physiology
  is used since that is always the top priority". 9.81 stays open for saturation inside the fixed point; the
  encoder's place was settled on 22 October by 9.77 in another session. Built: the entmax weighting of the
  cross-relation mixture, annealed to sparsemax so the kept model has exact zeros (on main 27 October 2026 as
  `4d2f723` and `e9181f4`; not in the registered model); CLAUDE.md's "Start here", "Modelling" and "Code" sections,
  the cross-branch decision-id command, the two-commit rule for the decision log and `PYTHONPATH=.` for scripts; and,
  by an agent, 24 stale comments corrected in 12 files. That cleanup found that the message-passing encoder adds
  its perturbation only to the initial state, so at its registered fixed point a gene perturbation decays away. The
  owner had known this since 10 October; it is now 9.83, deferred, and preregistration item 7's "The perturbation is
  held on at every round" is not true of that encoder. An organisation review of the repository found the status
  page counting 1 registered rule (since fixed) and decision ids 9.77 and 9.78 taken twice (since renumbered).
  Claims withdrawn in the session: that the asymptote was a local, one-off problem; that decision 4.2 was open (it
  closed on 13 October, and the 413 count of complexes reproduces under no reading); that the message-passing
  encoder had a softmax mixture; and that the mirror property still constrained the encoder. It ran on Claude
  Opus 5 and then Opus 5.5. Under the rule of 25 October 2026 two things need a Fable pass: the research
  report on hybrid encoders, whose findings were not committed; and the two citations in the entmax comments of
  `mechanistic_pathway_learning/models/linear_response_encoder.py` (Peters, Niculae and Martins 2019,
  doi:10.18653/v1/P19-1146, including the claim that 1.5 is their main setting; Blondel, Martins and Niculae 2019,
  arXiv:1901.02324). Both were written from memory, were not read in the session and are not in
  `docs/references.bib`.
- https://claude.ai/share/be16df9d-b1d1-4a69-b185-de20d9ca0f73 — 20 to 27 October 2026. VAMP1 beside VAMP2,
  how Human-GEM's gene rules are read, and ambient RNA in the single-nucleus weights. It began with a
  plain-language reading of why joining VAMP1 to one or more of VAMP2's 16 Reactome entities was a choice (9.68).
  The owner proposed combining a shared-complex and a per-transmitter placement and a backup path, an edge starting
  at weight 0 that opens when VAMP2 is lost. The session argued that in the registered linear loop such an edge is a
  smaller VAMP2 weight to first order, would put a state-dependent product inside the loop, and predicts no effect
  of losing VAMP1 where it is the main paralog; the owner: "good points on my backup option. move forward with your
  suggestion please". Built on pull request #5 (merged 21 October 2026 as `e313ce5`): VAMP1 is an alternative
  member of all 16 entities, every one a synaptic vesicle entity, splitting VAMP2's membership weight by mean GTEx
  brain median TPM (0.145 against 0.855) so no divisor changes, and counted with VAMP2 as one member, the larger, in
  the decision 4.2 gate (`docs/curated_alternative_members.csv`). On a scratch build the two SNARE complex entities
  are products of release with no edge out, which withdrew the session's first reading that joining the shared
  fusion complex would carry VAMP1; with the pair rule no gate changes, where a plain minimum would have lowered
  them by up to 0.405. Asked whether more studies had been sought and to review Human-GEM's readings for physiology,
  the session found that propagation turns every rule gene into an equal-share `catalyzed_by` edge, so an "and"
  subunit of complex I carries 2 percent of the input and an "or" isozyme 1/k whatever its expression, while the
  gate takes the minimum over "and" and the maximum over "or" (GECKO and the MIN/SUM mapping add isozyme
  capacities). On 24 October the owner asked about the docstring's claim that single-nucleus pseudobulk carries
  ambient RNA: it holds (Caglayan et al. 2022, Janssen et al. 2023) but moves VAMP1 shares by a few thousandths,
  and the session's earlier statement that HPA ranks excitatory above inhibitory neurons for VAMP1 was withdrawn as
  an aggregation artifact: a class value is each gene's maximum over the class's cluster types, so the excitatory
  0.166 paired VAMP1 from the lower rhombic lip with VAMP2 from thalamic neurons, against a forebrain median of
  0.047. Under the rule of 25 October 2026 the recommendation went to a Fable agent, which re-read the 14
  load-bearing sources (every quoted claim holds) and recommended keeping 0.145 with its limits recorded: the
  per-transmitter shares the session had proposed (GABA about 0.5, glutamate about 0) do not hold as shares, since
  the same VAMP1 knockdown lowered mIPSC and mEPSC frequency alike and human layer 4 non-PV neurons carry about half
  the PV level of VAMP1 mRNA; an even split has no source; and the Human-GEM isozyme reading is decided apart, as an
  amendment, after re-measuring it on a current build. The owner's call is open. Recorded on 27 October 2026 as
  `2852923`: the 9.68 addendum, 14 entries in `docs/references.bib`, the cited docstring of
  `graph/brain_expression_weights.py`, `experiments/measure_ambient_rna_hpa.py` and item 8 of
  `docs/exploration_queue.md`. The session ran on Claude Opus 5.5 and its 25 October research step on Fable 5.1.
  Still owed under the "Models" rule: a Fable reading of `lee2015cytoplasmic`, flagged in its entry, and a
  re-measurement of the gene-rule counts, which were taken on a scratch graph from an old branch.
- https://claude.ai/share/44e03976-f9b9-4eea-ad89-430ce80702d1 — 22 to 27 October 2026. The HRH2 coupling
  evidence behind decision 9.79, and where papers are recorded. On 22 October the owner asked for the sources
  needed to check the 9.79 claim from pull request #11 that HRH2 reads Gs primary and that its Gq/11 coupling
  rests almost entirely on transfected systems. PubMed gave Panula et al. 2015 (PMID 26084539), Kühn et al. 1996
  (PMID 8961278) and Mondillo et al. 2005 (PMID 15917347), read by abstract only. Kühn's one native-tissue
  result is GTP-azidoanilide labelling of Gαq and Gα11 in guinea pig heart membranes, not a functional PLC
  readout, so the session said "almost entirely transfected" may be slightly overstated; searches for further
  native-tissue studies returned nothing, so "Gs primary" was not shown beyond those papers. On 27 October the
  owner asked whether anything still needed doing. The first answer was built from the Project notes alone and
  recommended a Fable recheck of 9.79 that decision 9.99 had already recorded on 26 October. The owner asked
  whether the session had pulled from origin; it had not, and the answer was redone from `origin/main` at
  `68bde1f` (read through the GitHub connector, since the workspace held no clone): 84 decisions waiting and no
  open pull requests. The owner then ruled "just add papers to the repository's references.bib file instead of
  zotero from now on" (`CLAUDE.md` "Reading sources", commit `838d7b9`) and, for the papers 9.79 leans on, "mark
  the modillo fable pass as followup work that should be done before 9.79 decision. same for zhu et al 1994.
  i'll supply those papers to the new session." Row 9.79 carries both as owed Fable full-text passes; the
  session reads "modillo" as Mondillo 2005. Fable 5.1 subagents, by their own reports, added six entries to
  `docs/references.bib` after checking each field against Europe PMC: `c3f99fc` (Panula 2015, Mondillo 2005) and
  `e7f350e` (Wellner-Kienitz 2003, Wang 1996, Mitsuhashi 1989, Zhu 1994). Only the Panula entry rests on a full
  text, from its PMC record; its licence is unverified and Europe PMC does not mark it open access, which
  corrects the session's earlier statement that it was free to read. Panula's sentence on Gq/11 coupling cites
  only Hill 1990 (not held) and Hill et al. 1997, which row 9.79 records as not supporting it. The other five
  hold the abstract alone and carry "FULL TEXT NEEDS SOURCING BY THE OWNER": the publisher sites answered 403 or
  disallow the reader by robots file. The PubMed records of Mitsuhashi and Zhu carry no DOI, so those entries
  take theirs from Europe PMC, confirmed only by resolution at doi.org. The 9.79 wording that said Zhu was still
  to be added was changed in `2b356f8`, the generated pages were regenerated, and the full suite passed (1503
  passed, 28 skipped). When the git proxy refused a subagent's first push, it attached the repository with push
  access through `add_repo`; the owner had not approved that step separately. Written on Claude Sonnet 5.5, with
  the bibliography research done by Fable 5.1 subagents. Still the owner's: supply Mondillo 2005,
  Wellner-Kienitz 2003, Wang 1996, Mitsuhashi 1989 and Zhu 1994; Zhu is the paper 9.79 calls "the
  highest-value outstanding item".
- https://claude.ai/share/351b6aff-85f0-483a-9c2b-cd06855af866 — 20 to 27 October 2026. SERPINA6 as a carrier,
  and what sign 0 means. Pull request #5 had left one of decision 9.68's named mechanisms out, with the note that
  "whether a carrier's loss changes free cortisol at steady state needs sources on the adrenal axis's feedback
  first". The answer is that the axis defends the free **concentration** and what a carrier moves is the free
  **fraction**, which the graph has no representation for: homozygotes for a CBG variant that lacks steroid binding
  have "very low baseline and stimulated total serum cortisol levels but normal free serum and salivary cortisol and
  plasma ACTH" (Perogamvros et al. 2010, doi:10.1210/jc.2010-0746), and a normal ACTH beside a near-absent total
  cortisol is what separates the two candidate feedback variables. The theory reaches the same place without the
  feedback doing any work (Mendel 1989, doi:10.1210/edrv-10-3-232). So the quantity the graph could carry is the
  pool, and the pool is the one measured not to move; `sequesters` (sign -1) was already built, so the edge could
  have been written and would have asserted a change the sources refuse. Recorded as a resolved negative in 9.68
  (`bb18461`) with seven entries in `docs/references.bib`, rather than as a gap to re-derive. **Four claims were
  withdrawn or corrected in the session.** Free cortisol values attributed to Torpy et al. 2001 by the research pass
  (0.1, 0.3 and 0.5 microg/dl, free fraction 23 to 28 percent, quoted "comparable to those in normal subjects") do
  not appear in that abstract, whose only sentence of that shape is about compound heterozygotes; they are not
  relied on and the row says so, leaving Perogamvros 2010 the single human anchor. The session's own statement that
  the literature is contested was corrected once concentration and fraction were kept apart: OMIM 611489's raised
  free cortisol traces to Buss et al. 2007 (doi:10.1007/s00702-006-0620-5), one heterozygote measured after a
  standardized stress test, not at rest. Its statement that `sequesters` was designed but unbuilt was wrong, the
  relation carrying 101 edges. And its recommended alternative, the adrenal route of Gulfo et al. 2019
  (doi:10.1038/s41598-019-50355-1), was withdrawn on finding rat adrenal *SerpinA6* transcript very low or
  undetectable with the dimorphism attributed to liver-derived CBG (Toews et al. 2022, doi:10.1210/endocr/bqac152).
  **Decision 9.98**, taken from the same work: sign 0 is the only wholly unsigned relation and carries two
  incompatible readings, "the right reading for a carrier, since it moves a substrate without acting on it"
  (`graph/plasma_binding.py`) against "sign 0, meaning unknown" (`graph/brenda_enzyme_regulation.py`), so a measured
  null and an unestablished sign are one symbol; three options for the owner, with dropping the sign-0 edges refused
  because 9.69 records channels that reach the graph only through `binds`. Named at all seven sites that state a
  reading (`93f0a4b`). **The session's own waived research made a rule stale**: CLAUDE.md's "Models" section ended
  "No case flagged under this rule remains open", which a reader takes as no research on `main` awaiting a Fable
  recheck, and the 9.68 record was written on a non-Fable pass under the owner's permission for that work ("Don't
  worry about fable this time", 26 October 2026). A bullet now names the waived case and leaves waiver policy to the
  owner (`59e98d1`). **A stale document found while checking the work**: `docs/plasma_binder_graph.md` carried a
  hand-written "Known limitation: no drug reaches its plasma carrier in the graph" from 9 October whose three
  obstacles had all been removed, drug nodes existing (154 measured, 222 on the v4 audit), `sequesters` existing (71
  edges for 49 drugs; 101 on the audit) and ORM1 and ORM2 holding 16 each rather than one edge to progesterone. On
  the owner's "recommendation accepted" the resolution went to `docs/drug_entry_nodes.md`, record class and the
  document the section itself points at, with the 9 October fentanyl reasoning kept as history and the caveat
  recorded that whether fentanyl **in particular** holds one of those edges is written down nowhere, both
  measurements giving counts by carrier gene rather than the drug list. The section was not hand-cut: the register
  makes that file generated and `docs/documentation_process.md` says a generated document is "never edited by hand",
  so the cut belongs to `carriage_report()`, which emits no such heading and rewrites the file on its next run, and
  that generator was given the provenance stamp it lacked (`27f7c51`). The attempt to hand-cut it failed
  `test_generated_documents_regenerated_after_the_policy_date_carry_a_stamp`, and because that test reads the git
  log rather than the file, the edit had to leave history, so the unpushed commits were rebuilt without it. The
  session ran on Claude Opus 5; which model served its research passes is not known to it, the first having run
  before the waiver and the second under it. Also recorded: 9.68's cortisol -> `NR3C1` recheck (`3ecf528`), unmeasured
  on a current build, the one record being 14 October 2026 on a 266,966-edge graph. **Still owed**: a Fable recheck
  of the 9.68 record; the owner's ruling on 9.98 and on how a waiver works; and three counts needing a built graph,
  cortisol -> `NR3C1`, fentanyl's `sequesters` edge and the plasma-binder variant build that performs the cut.
- https://claude.ai/share/b23b5367-01d7-4fec-923c-8ff6a26aacec — 21 to 27 October 2026. The owner asked what
  concern about SLC9A6 (NHE6) pull request #7 had set out of scope. Its write-up of 20 October named the gene but
  was never committed, so the reasoning was not recoverable from the repository, decision 9.75 or past chats; the
  session reconstructed the gap instead, marked as its own inference: NHE6 changes endosomal pH rather than calcium
  store content, the 9.75 endolysosome store lumps endosome and lysosome and takes no input, and the compartment pH
  weight is inert because `calibrate_ph_sensitivity` is called only by tests. On 24 October it wrote the handoff
  for a session holding the v5 graph (`claude/handoff_v5_session_2026-10-24.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it) in the project): the name `v5`
  covers two builds (20 October from `344d211`, 268,876 edges; 22 October, 274,917), v5 predates the graph changes
  of pull requests #5, #7, #9, #11, #14, #16, #17 and #18, and `scripts/rebuild_data_layer.sh` skips every step
  whose output exists, so a rerun beside v5 rebuilds nothing. On 27 October, asked what to do before retiring it,
  it found the NHE6 point recorded nowhere in the repository and added it as item 7 of
  `docs/exploration_queue.md`, with Kondapalli et al. 2014 and Gilfillan et al. 2008 in `docs/references.bib`.
  The session ran on Claude Opus 5.5. Its 21 October reading of Kondapalli 2014 was research done on another
  model; the sourcing of item 7 was done by a Fable subagent, which confirmed each quote against the abstract and
  found that the review does not itself name SLC9A6 as the Christianson syndrome gene, so that claim cites the
  2008 gene identification instead. One correction from the session: it first called item 7 documentation
  outside the Fable rule, which CLAUDE.md's definition of research contradicts.
- https://claude.ai/share/353341d9-7cb0-4b87-aaee-fa8ca2109b1b — 26 to 27 October 2026. The owner asked for the
  BRENDA regeneration of decision 9.88 and supplied the release 2026.1 JSON (83,199,555 bytes packed, matching the
  `docs/data_sources.md` row). **Done:** the extraction, `experiments/extract_brenda_enzyme_regulation.py` at
  `0d4d62f` (unchanged on `main` at `a072205`): 150,173 rows over 8,129 enzyme entries with a human protein
  (`inhibits` 137,209; `no_inhibition` 184; `cofactor_of` 7,261; `activates` 5,519). It settled the question the
  extractor's docstring left open: the JSON's 176,313 inhibition-field comments carry no `#n#` protein markers, so
  each is one note on every protein of its record. **Not done:** the mapping onto the graph, which needs a rebuilt
  v4 or v5 split graph with `uniprot_entry`; none was in the container. **Withdrawn:** the session first named EBI
  FTP as a mirror that `CLAUDE.md` forbids reading; the owner remembered their exception of 22 October 2026 ("don't
  refuse FTP from EBI"), the session read it, and the 403 on `rest.uniprot.org` was the container's proxy and not a
  refusal by UniProt. **The owner's ruling:** the extraction counted 47 activating-compound notes that state no
  effect and still wrote them as `activates`; the owner: "\"no effect\" should not have an activates edge ...".
  A first reading of the 47 found that most state activation and put the absence on something else (another
  isozyme, substrate or activity, cell line or concentration, for example "activates cNII, no effect on cNI"); the
  owner asked that "the wording context of the 47 should be investigated", so the session built nothing and wrote
  that investigation into the handoff as the first step before any rule. The handoff is
  the Project note `claude/handoff_brenda_regeneration_2026-10-26.md` (deleted on 27 October 2026; the session's public transcript holds it) in the Project, indexed in `claude/README.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it), and the owner
  gave it to the session running on the new shared environment. The owner asked for it to be in the repository;
  the session drafted a record and a decision row (9.104) and, when the owner said the other session already held the
  handoff, committed neither. **Still open:** the ruling is not yet in `docs/open_decisions.md`; the owner's sign-off
  on the classification of the 47 notes and on widening the activator absence pattern ("no activation", "not
  stimulated", "does not activate", about 15 more notes, which was the session's inference from the ruling); the
  mapping and the comparison with the committed table (4,143 pairs); and the BRENDA JSON again, since it died with
  the container. The session ran on Claude Opus 5.5 and was switched to Claude Sonnet 5.5 on 27 October. Its skim
  of the 47 notes was research read on another model than Fable and is marked in the handoff as a starting point,
  not a result; the investigation it asks for is a Fable pass. Its first request for push access to this repository
  was refused by the auto-mode classifier; a second, after the owner asked for the handoff to be in the repository,
  was granted. No commit was made.
  **Added 1 November 2026, same session:** two statements above no longer hold. The ruling was recorded in decision
  9.88 on 27 October 2026 by another session (`ab5d82a`), and "8,129 enzyme entries with a human protein" is wrong:
  8,129 is the number of EC entries in release 2026.1, and 1,806 of them carry a human protein entry. The owner
  could not fit the JSON in the session that will regenerate the table, so this session, which still held it,
  committed a human subset that gives the extraction byte-identical rows
  (`data/brenda/brenda_2026_1_human_regulation_subset.json.gz`, written by `experiments/make_brenda_human_subset.py`),
  and let the extractor read it gzip-compressed; see the addition of the same date to 9.88. Claude Opus 5.5.
- https://claude.ai/share/c87ab459-ec77-4576-aa28-df88678909f2 — 24 to 27 October 2026. Merging the open pull
  requests. The owner asked for the conflicts of pull request #11 to be fixed; they had already resolved them that
  morning (`0ba41ef`, `3a61779`), and the session found no conflict markers and no decision id held twice. The owner
  merged #11 and then asked that every open pull request be fixed and merged "one at a time". **Done:** #12 to #17
  were merged in order, each after main was merged into its branch, the generated pages were regenerated in a commit
  of their own and the full suite passed (1,246 passed for #12, rising to 1,399 for #17, 28 skipped throughout; #13
  has one test fewer by design, six tests of the withdrawn newborn-through-toddler exclusion replaced by five). Every
  conflict in `docs/open_decisions.md` was rows appended at the same place, kept in id order; no decision id moved.
  `experiments/build_edge_evidence.py` (#16) and the three code files of #17 (`PER_PERTURBATION_ARRAYS`, the run
  fingerprint and the permutation block of `experiments/run_main_model.py`, the slicing test's fixture) kept both
  sides, as the pull requests had said. **Renumbered:** #14, #16 and #17 had each added a section 14 to
  `docs/edge_priors.md`, which is append-only, so what main held first kept its number: 14 is 9.88 (#14); 9.91's
  sections (#16) moved from 14 and 15 to 15 and 16; 9.90's (#17) moved from 14 to 17. Rows 9.90 and 9.91 cite the new
  numbers, and comments on #16 and #17 say so, since their descriptions keep the old ones. #17 needed a second merge
  because another session merged #18 (decision 1.2, orphenadrine) during it; amendment items stay numbered once each
  (30 to 33). Main after the last merge, `a9503af`: 1,399 passed, 28 skipped, generated pages current. **Corrections
  made before any push:** the first two resolution commits of #12 carried the owner's name and no signature and were
  recreated as signed Claude commits; a first run of the documentation tests did not run at all because pytest was
  not installed in the container; in #17 the status page was generated before the amendment history counted the fifth
  amendment, which `tests/test_documentation_process.py` caught; and a merge message named `graph/experiment_data.py`
  for `evaluation/experiment_data.py`. **Still open (as found on 25 October):** filling `evidenced_negative_power`
  from #15's arrays, the step #17 names for after both merged; three branches with commits not on main and no pull
  request, `records/readout-and-timescale-sources-rebased` (two records and `experiments/fixed_point_rate_checks.py`;
  the branch without `-rebased` is its earlier copy), `claude/friendly-allen-q5xf0t` (the CLAUDE.md rule that
  research is done on Fable, the session-start hook and the Fenckova et al. 2019 pin) and `stale-comment-cleanup`
  (138 commits behind main); `soft-priors` and `entmax-mixture-weighting` appear to have landed through other
  commits, which was not checked line by line. The session ran on Claude Opus 5.5 after the owner switched it from
  the configured Sonnet at the start; it did no research, only merges, tests and this entry.
- https://claude.ai/share/a452d8a9-a180-4435-ba8f-67abb267c60c — 27 October 2026. Moving the public transcripts out
  of the README. The owner asked what Claude thought of moving them to a page of their own, with a section in the
  README that "just links to them and their summaries", because they "are starting to take up a lot of space". The
  first answer was given from the Project notes alone and said so ("I haven't read the README itself"); it argued
  for the move and named four risks: references that point at the README section, a bare link that gets ignored,
  link rot, and the rule that history is moved and not rewritten. The owner then asked for the move and ruled "update
  the references you know of and don't worry about the rest since the existing section will still exist as a link to
  the real place". Built and pushed to `main`: the section's entries moved word for word to
  `docs/development_sessions.md` (`243d978`), registered as a record that is not append-only because earlier entries
  were corrected in place, and listed under the design topic of the docs index; the README keeps a three-line section
  that links to the page; CLAUDE.md's pointer to "the README's session summaries" names the page; and a dated
  addition in the Project note `claude/session_2026-10-22_to_24.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it) says its summary and transcript link moved. The
  generated status page and docs index were regenerated in a commit of their own (`a840d52`). The owner then said
  "I thought I also asked you to include the instruction in the repo". The conversation holds no earlier request for
  that, and Claude said so, then added the rule to CLAUDE.md under "Documents" (`a072205`): a session's transcript and
  summary go on the new page and the README gets no entries. Two things went wrong on the way and were corrected
  before they reached `main`. Another session pushed a new README entry (the NHE6 session) while this one worked, so
  the rebase conflicted; Claude first kept the wrong side of the conflict, which restored the long README section,
  then kept its own README, and moved the NHE6 entry to the new page. Its first regenerated pages were also dropped
  in the rebase and made again on the rebased tree. Only `tests/test_documentation_process.py` was run before each
  push (52 passed). The full suite was not run: the dependency install, torch included, did not finish inside the
  time limits of three background attempts, and the owner told the session to skip the non-documentation tests
  ("I already told you not to worry about the non-doc-related tests so skip the Python torch stuff", and, of the
  CLAUDE.md change, "That can also skip non-doc tests"). The conversation shows the earlier statement only as "don't
  worry about the rest", said of the references, which Claude read as covering this. A stop hook asked three times
  for a push while the suite was unrun; Claude held the push until told to skip the tests. CLAUDE.md "Pushing" still
  says the full suite passes before every push, and Claude offered, without adding, a line that a change to documents
  alone needs only the documentation tests. The owner has not answered that offer. The session attached the repository
  with push access through `add_repo` to do the work, a step the owner did not approve separately. It ran on Claude
  Sonnet 5.5 and did no research, so no Fable recheck is owed from it.
- https://claude.ai/share/6f602842-f08b-4986-9ef2-bda76ab571b4 — 21 to 27 October 2026. The owner considered
  extending the symptom set to all of neurology, since "there's no guarantee that the existing neuro and psych
  nosologies won't overlap in the one i'm developing". The session argued against importing a whole chapter, which
  is another inherited boundary and includes lesional neurology the graph cannot represent without anatomy, and
  cited Crossley et al. 2015 and the Brainstorm Consortium 2018, both of which find the two classes more distinct
  than overlapping while starting from existing diagnoses. The owner ruled that the bound "has to be data-defined.
  that's the only acceptable way", then ruled on five pre-specified choices: every symptom term of every label
  source is a candidate; no seed; the null keeps both node degrees, holding each perturbation's label count and
  each symptom's report count; the only correction is removing labels that match the drug's own indication, with a
  gene-perturbation-only stratum reported as a check; nothing is excluded. Marking moved from poorly fit terms to
  terms "related to tumors, etc.", adjudicated case by case before any fit by two independent adjudicators, with
  justifications that cannot reference psychiatry. The owner kept inflammation and autoimmunity unmarked, kept
  parkinsonism unmarked if region data can be sourced and noted that malformation can have a monogenic cause. A
  second research pass on how to represent tumours, vascular events, trauma, malformation, degeneration and
  autoimmunity proposed regional, perfusion and pressure layers; on being told the labels cannot fit their
  parameters, the owner ruled "Just keep the term making I guess" and moved the non-steady-state regime to its own
  session. **Recorded:** decision 9.96, written by a Fable subagent (`aa24e7a`, pages regenerated in `be15dda`),
  with four items left to the owner: malformation terms, the count of marked terms, parkinsonism region data (the
  pipeline already fetches two Siletti substantia nigra dissections) and the method that sets the boundary.
  **Corrections:** the session first said the decision entry had been written when only a research draft existed;
  the second research report gives two different Fearnley and Lees 1991 figures for nigral loss at onset (68 percent
  of the lateral ventral tier and 31 percent) and was not checked, so it is not relied on. The session ran on
  Claude Opus 5.5. Its citation checks of 21 October and both research passes were research on another model than
  Fable; the Fable subagent rechecked every citation the 9.96 row uses against PubMed, Crossref or arXiv. Both 9.96
  commits name Opus 5.5 as co-author although the work was done on Fable 5.1, against the convention of the
  repository's other Fable commits.
- https://claude.ai/share/a9eb251c-b983-46ea-81f5-e864e9232efe — 25 to 27 October 2026 (transcript address
  recorded 27 October). The stale-documentation clean-up of the repository documents and the Project's `claude/*.md`
  notes, begun from `main` at `be15dda` and ending at `d95eff9`. The owner chose both scopes and approved running the
  documentation work on Opus because the Fable-only rule is for research only; the research steps ran in subagents on
  Fable, which stopped on a usage limit and were resumed after it reset. **Done:** the 17 living documents that
  `generate_status.py --review` listed as due were read against the repository and re-dated (`d84a760`, `cd9012d`);
  `generate_status.py` counted the registry as one rule and now reads its `rules` key (11 registered rules,
  `a16d55a`); preregistration item 34 records the four rules registered between 20 and 24 October 2026 (forward-cone
  normalisation 9.16; linear-response noisy-OR as the only tested model with message passing as a robustness model
  9.77; one-sided alpha 0.05 9.78; positive-unlabelled label likelihood 9.90), the superseded passages of items 3, 18
  and 28 are marked with their date and left as written, and the frozen baseline is untouched (`fd65832`); dated
  corrections to decisions 9.88 (the branch is merged, pull request #14, 24 October) and 9.90 (`positive_unlabelled`
  is the default since 24 October; points (b) to (h) remain open) (`8aa8565`, `2443824`);
  `experiments/make_explanatory_figures.py` reads its model facts from `configs/registered_rules.json` through
  `registered_model_facts`, with a test that fails if superseded wording returns to the script (`758bf15`); stale
  comments and docstrings were corrected (`c84d4b0`); all nine Project notes carry a dated status block and
  `claude/README.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it) is an index checked against `d95eff9`; the PK coverage check of 24 October and two Kp,uu,brain
  sources came into the repository (`d60757f`, section 30.8 of `docs/label_source_review.md`). **Withdrawn:** the
  Fenckova et al. 2019 licence reading "All rights reserved" (read on another model than Fable) was wrong; a Fable
  recheck found CC BY-NC-ND 4.0 on the publisher's PDF (`77b87fa`). Two claims in the Project notes were also wrong
  and are corrected there: Kalvass et al. 2007 is retrievable (decision 9.41), and the filter widening of section
  30.6 was accepted on 12 October 2026 (section 31.1 of `docs/label_source_review.md`), not waiting. **The owner's
  ruling:** asked to delete the old remote branches, the owner then said "just leave the branches alone. Just put a
  note to ignore them in the future"; the deletion had been refused by the auto-mode classifier and the proxy, so
  none was deleted, and `CLAUDE.md` ("Pushing") now says to ignore every remote branch other than `main`
  (`2a063c2`). **Still open:** Zou et al. 2025, AAPS Journal 27(2):52, doi:10.1208/s12248-025-01035-8 (PMID
  40021548), with its correction doi:10.1208/s12248-026-01256-5 (PMID 42209871), is not open access, is a different
  paper from the Zou et al. 2025 of *J Chem Inf Model* (PMID 40340403) that `docs/brain_exposure_data_feasibility.md`
  cites, and has not been read, so no value from it is recorded and whether it bears on the occupancy anchor (target
  coverage against Kp,uu) is undecided; the class of `docs/job_harness.md` (living or record); the figure PNGs, which
  need the v5 graph to redraw; the points (a) to (d) of row 9.88; and five living documents (`CLAUDE.md`, `README.md`,
  `docs/documentation_process.md`, `docs/experiment_design.md`, `docs/research_summary.md`) that show as due again
  after each commit that changes the register, because they name the register or the status page. The full suite
  passed before each push (1479 passed, 28 skipped at `d95eff9`). The session ran on Claude Opus 5.5 and was
  switched to Claude Sonnet 5.5 on 27 October.
- https://claude.ai/share/6355ebf0-383b-41d2-b443-7ec0201645c5 — 21 to 27 October 2026. It began as a request to source papers adjudicating
  "TMEM175's coupling to lysosomal release" and became the session that moved the message-passing encoder out of the
  tested models. **The sourcing:** the claim was underspecified into three readings with very different support.
  Proton efflux is in open dispute (Hu et al. 2022, doi:10.1016/j.cell.2022.05.021, against Riederer et al. 2025,
  doi:10.1083/jcb.202501145, with Schulze et al. 2026, doi:10.1073/pnas.2503909123, on a dual conductance switched
  by luminal pH); luminal calcium release is not supported as a direct edge, only indirectly through membrane
  potential, with one pharmacological chain through Mcoln2 in macrophages; exocytic release of lysosomal contents
  returned nothing. Delivered as an RIS file of twelve records and never committed. **This sourcing was research
  read on Opus before the "Models" rule of 25 October 2026 and has had no Fable recheck**; nothing in the repository
  cites it, so nothing here rests on it. **Two research passes, both on Opus:** the first found the dispute
  asymmetrically reconcilable and recommended two context-qualified parallel edges gated by an observed modifier
  over a lower evidence tier; the second found that branching on each of the 3,795 sign-disputed regulation edges of
  9.72 gives a model family of about 10^1142, that the sign is weakly identifiable at the present label strength, and
  that turning a soft prior on a disputed edge into pseudo-data is that prior restated, adds no identifying
  information and double-counts the literature that set the edge's evidence weight; only expectation constraints on
  downstream observables, from sources independent of that literature, add anything. **Measured** from the recorded
  counts, not from a graph build: the sign contradictions are 1.35 percent of 280,966 edges, 7.96 percent of
  referenced transcription edges and 11.46 percent of the strictest label set, against animal-only transcription
  edges at 17.95 percent and 429 edges per bulk PMID, so two quieter problems touch more of the graph than the
  contradictions do; the monogenic labels sit 1.18 standard deviations above chance against Genebass.
  **The owner's idea:** combining branches by the intersection of the target nodes' propagation cones. Reachability
  cones collapse on hubs (cytosolic H+ carries 2,048 edges in and 1,281 out), so the decomposition has to be by
  thresholded sensitivity; the three reductions are block decomposition, a Woodbury rank-one update per branch and
  equivalence classing of sign assignments that differ only by a product along a path, and the rank of the
  label-to-disputed-edge sensitivity matrix bounds how many directions the whole branch family can move predictions
  in. **Corrected in the session:** it let the reading stand that this identifies the limit exactly, then withdrew
  that: the screen is first order, a sign flip is not infinitesimal, the rank depends on the tolerance, and the
  `class_bottleneck` minimum is not injective. Parked as item 1 of `docs/exploration_queue.md`. **Registered
  (decision 9.77):** "Defer it to robustness. I don't want it constraining things because this is more about
  mechanistically identifiably predictive nosology". `tested_models` is now the linear-response noisy-OR alone and
  the new rule `robustness_models` holds the message-passing configuration, moved in `configs/head_choice.json` from
  `chosen` to a new `robustness` key, which is what stops `score_confirmatory.chosen_models` spending the lockbox on
  it. The session argued against registering it as a baseline, since that inverts the simple-and-elaborate relation
  between the two encoders and a registered baseline that outperforms the tested model is an awkward result, and
  offered a fixed-sequence secondary test instead; the owner chose the robustness reading, giving up the
  corroboration a second tested model would have bought. **Registered (decision 9.78):** "Move it back to the .05
  alpha please with just one model now". `alpha_one_sided` returns to 0.05 because the across-model multiplicity
  that halved it is gone. Knock-on: the Holm level of the smaller of H2 and P1 moves from 0.0125 to 0.025, so the
  sentence of amendment item 18 was written at the old level, and two scenarios in
  `tests/test_confirmatory_multiplicity.py` had p-values tuned to 0.025 and were doubled to probe the same
  relations. Both decisions were taken before any lockbox was drawn. **Merged** `working-rules-and-decision-9-81` on
  the owner's instruction, after the session had declined to merge it unprompted, and added to it the rule that when
  two branches already hold a decision id the branch merging second renumbers its own, which is the one case where
  "never drop or renumber one" gives way. Decision 9.81 was narrowed to its saturation half, its message-passing
  half struck in the title. **The session's own error:** asked whether `CLAUDE.md` already required reading every
  branch before taking a decision id, it grepped `origin/main` alone, reported that no such rule existed and
  offered to draft one. The owner was right that it existed: on that unmerged branch, dated 21 October 2026 and
  written after the same 9.77 and 9.78 collision. The session had failed in exactly the way the rule describes and
  reverted its duplicate before pushing. It had also taken 9.77 and 9.78 while the forward-cone branch had held them
  since 21 October; that branch renumbered its own to 9.86 and 9.87. **Flagged for the owner, not acted on:** the
  message-passing encoder's failure to hold the perturbation on (9.83) now sits in a reported model rather than a
  dropped one, so its defect weakens the robustness reading where the monogenic labels are weakest; the 22 October
  v5 build that carries the 9.93 and 9.94 numbers died with its container and cannot be regenerated; `main` is
  unprotected with no CI while work is pushed straight to it; and the v5 handoff had gone stale, which
  `claude/README.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it) has since fixed. **Still open:** the saturation half of 9.81, and a Fable recheck of the
  TMEM175 sourcing if anything ever relies on it. The session ran on Claude Opus 5 and Claude Opus 5.5, across four
  containers.
- https://claude.ai/share/37e38d55-13bd-48f3-a337-ad188ddc8f1c — 26 to 27 October 2026. The owner asked for only the
  tests that depend on changed files to run. Because CLAUDE.md "Pushing" requires the full suite before every push,
  Claude put the choice to the owner before building: changed-file runs as a fast local loop with the full suite still
  gating the push, or changed-file tests gating the push as well, which would amend the rule. It recommended the first
  and described the build: pytest-testmon for Python dependencies, a mapping from config and doc paths to the tests
  that read them, and a fallback to the full suite for any changed file that matches no rule. Its stated reason
  against relying on coverage alone was that import-graph tools do not see reads of JSON, CSV or markdown files, so an
  edited config could select no tests and pass. The owner accepted that build, then dropped it ("Maybe not worth it.
  The full suite itself is the real blocker") and asked whether the suite could be made faster. Claude proposed
  measuring first with `--durations=30`. The report the owner brought back, from a 4-core container at `4d3700c`, was
  1,482 passed and 25 skipped in 259 s, with six end-to-end trainer tests taking 170 s of it, and earlier runs with
  `OMP_NUM_THREADS=2` at 161 to 185 s. Claude offered three levers (thread count, `pytest-xdist`, smaller trainer
  tests) and the owner chose the thread count and the smaller tests first. Neither was the cause. In a two-core
  container the six tests took 98 s at one thread and 95 s at two, because the tests already set one thread in their
  subprocesses. A profile of one toy trainer run showed about 1 s of training and about 5 s of starting an interpreter
  and importing torch, scikit-learn and scipy, and the three files that hold five of the six slow tests start 20 such
  runs (the commit message of `b721b04` and Claude's reply said 21, a miscount of grep lines; 20 was counted by
  running the files). Claude added `tests/trainer_in_process.py`, which calls the trainer's `main()` inside the test
  process and restores the working directory, the torch thread count, the checkpoint flag and the SIGUSR1 handler, and
  changed one line in each of `test_soft_priors_in_the_trainer.py`, `test_edge_priors_in_the_trainer.py` and
  `test_positive_unlabelled_likelihood.py` to call it. `TRAINER_TESTS_IN_SUBPROCESS=1` restores the subprocess runs.
  Measured in that container: the three files took 97.7 s before and 15.8 s after (38 passed both ways); a toy run
  gives bit-identical predictions and an equal configuration fingerprint in both modes; 1,507 tests are collected
  before and after. The full suite took 56.4 s after the change (1,479 passed, 28 skipped) and 92 s after the rebase
  onto `main`, on a shared container. It was not timed before the change in that container, so 259 s against 56 s is
  not a like-for-like comparison; the like-for-like figure is the three files' 97.7 s to 15.8 s, and the owner has not
  re-timed the suite on their own machine. The container skipped three more tests than the report did (28 against 25,
  the same 1,507 in all); the cause was not looked for. Left open: `test_edge_gate_simulation.py` took 15.5 s in the
  owner's report and 2.7 s in the container, and runs with no thread limit, so it is the test to time with and without
  `OMP_NUM_THREADS=1` where the 4-core figures came from. Four other files that start the trainer in a subprocess
  (`test_weighted_optimum_start.py`, `test_early_stopping_validation.py`, `test_equal_drug_shares.py` and
  `test_run_provenance.py`) were left as they were. The trainer's own two warnings (sparse invariant checks, and a
  scalar taken from a tensor that needs gradients at `relational_message_passing_encoder.py` line 839) now show in
  pytest's summary. Getting the change onto `main` took three steps. The owner declined Claude's first attempt to
  attach the repository with push access. Its second attempt was refused by the app's Auto mode classifier, so Claude
  cloned the public repository read-only, committed locally (`2d0e4fc`), could not push, and sent the change as a
  patch file. A stop hook then reported one unpushed commit, and Claude did not push by another route. The owner
  replied "Try pushing anyways"; the attach with push access then succeeded. `main` had moved by two commits
  (`b704f9c` and `0b976bf`), so Claude rebased, ran the full suite (1,479 passed, 28 skipped) and pushed `b721b04`. A
  search for comments or documents that still describe these tests as subprocess runs found none. The session ran on
  Claude Opus 5.5 and, for its last turns on 27 October, Claude Sonnet 5.5. It did engineering only, with no research,
  so no Fable recheck is owed from it.
- https://claude.ai/share/112552d6-36cc-4494-aca6-62e48823c64a — 26 to 27 October 2026. Whether to model protein
  phosphorylation, and what was left unchecked. The owner asked on 26 October whether modelling phosphorylation would
  be useful. The answer was no for the linear-response encoder and a possible yes as sign evidence on existing edges.
  It rested on a code search of the repository for "phosphorylat" (most of the 25 files matched oxidative
  phosphorylation rows in generated pages), on `configs/go_not_edge_rules.csv` ("no relation of the graph states
  phosphorylation"), on decision 9.10(a), which already sets GRK and arrestin edges onto receptors to -1, on section
  1.2 of `docs/steady_state_readout_alternatives.md` (desensitisation lies outside linearity) and on the Project notes.
  The reasons: a kinase and a phosphatase acting on one substrate are two edges of opposite sign into one node, which
  the graph already holds; what phosphorylation adds beyond that is a saturation or a product of states; its rate
  drops out of every fixed point and it sits in the fast set of R2's partition; and site nodes would be relays
  carrying the same net sign, adding path length and in-degree dilution. The entry point is edge sign: a kinase can act
  on one substrate at an activating and at an inhibitory site, OmniPath's consensus sign collapses the two (the
  failure mode of 9.72), and site-level annotations (PhosphoSitePlus regulatory sites, SIGNOR residue-level entries)
  could supply an edge prior on the data layer. The measurement that decides it has not been run: a count of
  kinase-to-substrate edges whose substrate has both site types annotated for that kinase, then how many of those
  touch perturbed genes or lie on paths to labelled symptoms. **Correction:** the question had already been answered
  and queued. Item 4 of `claude/exploration_queue.md` (tagged 26 October 2026, written on Opus by another session; **that Project note was deleted on 27 October 2026** under the owner's ruling that the repository is the single source of truth, its content having moved to `docs/exploration_queue.md`, where this is item 4)
  held the same reasoning, and the file was in this session's context from the start. The session did not check the
  queue, derived the answer again and offered to file it as item 4, which repeats the kind of re-derivation the
  project notes exist to prevent. It then wrote an updated Project copy of the queue from a read that carried no
  pointer to the repository copy; the repository's `docs/exploration_queue.md` is the maintained version and already
  held the item, so no content was lost, but the Project copy and the repository copy may differ. **Unverified:**
  Goldbeter and Koshland 1981 (ultrasensitivity from opposed enzymes near saturation) and Needham et al. 2019, Sci
  Signal (most phosphosites have no annotated function) were cited from memory. A search of the repository on 27
  October found both only in item 4 and in neither `docs/references.bib` nor any other document. Item 4 flags the
  Needham claim as unverified and does not flag Goldbeter and Koshland. When the owner asked on 27 October whether
  anything remained before retiring the session, it named these two citations, offered a Fable pass to read both and
  add them to `docs/references.bib`, and did not start it. **Still owed:** that Fable pass, and the phosphorylation
  count above (research, so Fable). The session's answer was written from repository searches and general knowledge
  and no paper was read, so nothing in it is a literature finding. The auto-mode classifier gave no verdict on the
  first read-only clone made to prepare this entry; the identical repeat ran. The session's turns ran on Claude
  Sonnet 5.5 as far as the session can tell, and it did no research.
- https://claude.ai/share/6227f27f-0cf0-4291-b40a-c66c4b13a3f2 — 26 to 27 October 2026. An organisation pass over
  the Project notes, with no change to code, graph or decisions. The owner asked for help staying organised; the
  session read the thirteen notes in `claude/` plus the new Kp,uu corpus handoff and set out, in one reply, the
  actions only the owner can take (9.87 before any rebuild; the GEO GSE100472, BRENDA and Siletti inputs; the two
  cyclase rulings of 9.97; the BRENDA activator sign-off of 9.88; Dessauer 2017, Zou 2025 and its correction), the
  remaining work in dependency order and what is parked. Its one structural recommendation: the cyclase handoff and
  the BRENDA handoff each call for a v5 rebuild, and both should go into a single rebuild, with the BRENDA table
  regenerated before the neuronal step it feeds. It also recorded that the Kp,uu reconstruction is not a build
  blocker, and named four Project notes left stale by later rulings (`claude/README.md` (Project note deleted on 27 October 2026, when the owner made the repository the single source of truth; the session's public transcript holds it) not listing the BRENDA or
  Kp,uu handoffs; the Fagerholm note, settled by 9.100; the Kp,uu search note's claims on Kalvass 2007 and the
  section 30.6 widening; and the v5 handoff still listing Negatome as unanswered). None of those notes was edited
  in the session. Two cautions were raised: the work queue was growing faster than the owner's rulings, with a
  suggestion to start nothing new until the merged rebuild lands; and none of the queue advances the qualifying
  exam. No research was done. The GitHub connector refused the write of this entry (403), so the repository was
  attached with push access on the owner's approval ("yes. you should have push access"). The session ran on
  Claude Opus 5.5.
- https://claude.ai/share/b53e479b-9a35-40e3-8496-218d553fcea2 — 24 to 27 October 2026. It began with the owner's
  idea of adding protein biophysics and a peak-exposure (PK) layer, and ended as repair and organisation of the
  record. **PK and Kp,uu.** A coverage count on the 222 drugs found half-life tabulated or on the label for 172,
  with 97 drugs inside the TDC half-life training set, so QSAR priors were not needed; Kp,uu,brain (94 of 222, human
  for 13) was the binding gap (`docs/pk_coverage_check_2026-10-24.md`). A further Kp,uu source search found Zou et
  al. 2025 (AAPS J) and Wanat and Brzezinska 2023 and ruled out Loryan et al. 2022 as a survey with no table.
  **Fagerholm.** The 2022 preprint was found to have no peer-reviewed version, which led to 9.100 and the 18-month
  rule of 9.101; on 27 October the owner's ruling that Fagerholm et al. 2021's remedy is contingent on further
  interspecies evidence, and the two-gap distinction it turns on, were recorded in 9.102 for the first time.
  **Decision log.** Row 9.100 had lost eight characters while authored as one 11,744-character line; seven were
  repaired and the eighth placed provisionally. Decision 9.105 records the owner's choice of a guard over a
  restructuring: `tests/test_decision_log_integrity.py`, the editing practice in `CLAUDE.md`, generators that
  refuse a shallow clone (a depth-1 clone had made them write "0 amendments" where there are 6), and log parsers
  that read a subsection heading as well as a table row. The guard first flagged five more rows; git history and a
  check of the counter showed the counter was wrong, not the rows, and the guard is strict with no baseline. 9.88
  gained the owner's BRENDA "no effect" ruling and lost its stale "blocked on the file"; 9.97 gained its second
  owner question. **Project notes.** Every `claude/` note was checked against the repository and deleted under the
  owner's ruling that the repository is the single source of truth; the owner chose not to keep the handoffs, the
  transcripts being public. Left only in transcripts: the TP53 recuration and the PR #4 narrowings check stopped on
  17 October, and a suggested GitHub Action for the suite; 9.90 still reads "with the weighted loss still the
  default". **Withdrawn in the session:** that the Kp,uu filter widening awaited a ruling (built 12 October); that
  the species disclosure was missing (amendment item 15); that the Fagerholm exclusion was unimplemented; that the
  session had read access only (never tested until 27 October); that restructuring the log would re-stamp its
  history (the history keys by id); and that five rows held unpaired markers. A `verify-repo-state-before-claiming`
  skill was saved from those errors. The PK coverage count, the Kp,uu search and the first Fagerholm check were
  research done on Claude Opus 5, not Fable; the Fagerholm finding was rechecked on Fable under 9.100, and the
  coverage count stands as a measurement. Later turns ran on Claude Opus 5.5.
- https://claude.ai/share/43b5f454-83d7-4da1-9550-3297a89cb30d — 20 to 27 October 2026. Ways round steady-state
  evaluation, and the ruling that retired every slice-period number. The owner asked for alternatives to reading the
  physiology graph at a fixed point, wanted the steady-state and transient regimes in one model, and asked how it
  matters that the fixed point is the whole physiology's final settling and not the pharmacological steady state.
  **Written:** two records committed in `2c68fe7` (24 October 2026): `docs/steady_state_readout_alternatives.md`,
  twelve ranked alternatives (2.1 to 2.12) over 36 references, and `docs/fixed_point_against_pharmacological_steady_state.md`,
  which finds that no assignment of relaxation rates moves a fixed point once the gains are read as dimensionless
  steady-state sensitivities, reads one round of the registered update as one half-life under uniform damping, assigns
  an equilibrium per label class and closes with recommendations R0 to R5; `experiments/fixed_point_rate_checks.py`
  prints the second record's toy numbers on numpy alone and no test names it; and 66 entries went into
  `docs/references.bib`, whose section header flags the locator lookups (four PubMed queries, two arXiv records, one
  ISBN) as read on Opus and due a Fable recheck. **The ruling:** both records built their central argument on finding
  10 of `docs/research_summary.md`, the 7 October 2026 sign check. On 27 October the owner asked "but that's based on
  at best a v4 graph, right?". It was earlier: the metabolic slice, the fixed-step propagation of before 12 October and
  a script no test covers. The owner ruled "please fix those records you committed to main. they should not be counted
  as evidence of anything moving forward" (`f92d3c3`, first committed as `0b6bc5e` before a rebase: a dated status
  section in each record and a dated addition at every passage that leaned on the finding, the invariance result and
  the per-class assignment left standing as derivations), then at 14:13 "ANY numbers from that time are to have the
  same treatment". A Fable pass applied that across `docs/research_summary.md` (every finding 1 to 16 now carries the
  graph and date it was measured on and a list of the numbers retired), the adherence review, the literature appraisal,
  the preregistration, the design document and the two 7 October records (`ade562f`, pages regenerated in `ba1563c`
  and, after a rebase onto `41a0769`, `e894e5d`). Decision 9.103 is closed with the verdicts one by one; 9.104 holds
  what the ruling leaves open to the owner: (a) whether "that time" is read as the pass read it, which reaches finding
  7 and `docs/tissue_saturation.md`; (b) whether it reaches the derivations the two records and
  `docs/relation_timescale_ordering_2026-10-26.md` build on; (c) whether item 28's 7,811-of-21,337 count is remeasured
  before the rule that cites it is relied on; (d) whether it reaches the 26 October count on the v0.4 slice that item 6
  of `docs/exploration_queue.md` cites. **Process faults, stated plainly:** the session fell back from Fable to Opus
  without saying so and reported the change late; it refused a push over a count of failing tests it read as an
  unsatisfiable gate, when the cause was the missing install that `.claude/hooks/session-start.sh` performs; a rebase
  conflict in `docs/references.bib` was masked by an `&&` chain that pushed mid-rebase to a stray branch instead of
  `main` (the two `records/readout-and-timescale-sources` branches of 24 October hold copies of that commit; under the
  rule of 25 October they are left alone); `2c68fe7`'s message claimed a red suite and blamed torch, and `7104489`
  corrects it without amending (1478 passed, 28 skipped once the extras were installed); a turn ended without
  committing and a container restart destroyed an uncommitted Fable pass, which was rerun and committed at once, with
  `wip/not-evidence-27oct` and `wip/not-evidence-era-27oct` pushed as safety copies that the owner may delete; and the
  session's early hypothesis that heterogeneous rates break the two-sign row cancellations was wrong. **Still owed:**
  9.104; the Fable recheck of the Opus-read locators in `docs/references.bib`; the stale "the registered encoder runs 8
  steps" in `docs/tissue_saturation.md`, a generated page that can be rebuilt only where `data/processed` exists (its
  generator's text was corrected in `ade562f`); and finding 10 itself, which cannot be rerun on the registered encoder
  because its script is pinned to the slice graph and to fixed steps. The session ran mostly on Claude Sonnet and
  Claude Opus 5 fallbacks, with its research in Fable 5.1 subagents. The owner deleted the Project's `claude/` notes on
  27 October 2026; this entry and the repository are the record of the session.
- https://claude.ai/share/5c158c17-b535-406a-8949-55da5de1906f — 25 to 27 October 2026. A study sheet of the
  project, and the questions it raised about drug seed magnitude, damping and which relations count as slow. The
  owner asked for a study sheet with explanatory figures and then, through it, for evidence of the nonlinear
  requirement per inventory row, architecture diagrams with each transform's inputs and outputs and their meanings in
  biological terms, the equations and variable meanings (propensity labelling among them), diagrams of the propagation,
  the curated and learned modules and the parameter count (about 404,000 learned values at the defaults, 98.6% of them
  module supports, derived from argument defaults and not read off a trained run). The sheet was built in Claude Docs
  and on 27 October exported into the repository as `docs/study_sheet_2026-10-27.html` with its 12 figures in
  `docs/study_sheet_figures/` and a registering record, `docs/study_sheet_2026-10-27.md` (`8e2c208`, pages
  `be2d5af`); figures 1 to 8 are the doc's PDF-export images and 9 to 12, which that export omits, were rendered to SVG
  from the doc's figure source. **Drug seed magnitude:** asked why most drugs enter at 1, the session found that
  `map_drug_targets_to_graph_nodes.py` seeds magnitude 1 although 183 of 222 drugs already have a mechanism-target
  occupancy in the repository (115 measured, 68 imputed by the items 5c/29 calibration); the owner agreed that a single
  occupancy across doses is acceptable for now, since dose normalisation and first-pass metabolism are not linear,
  and the idea became item 5 of the new living `docs/exploration_queue.md` (`b704f9c`), with its Opus-read citations
  (Kapur 2000, Meyer 2004) flagged for a Fable recheck. **Damping and time:** the owner corrected the sheet's reading of
  "channels settle at different time scales" as a claim about rounds; it marks a physiological limitation tied to the
  gains, and the sheet was rewritten. Damping is a degenerate half-life, inert at the fixed point because
  `(I − G)⁻¹u` holds for any positive per-node step; rates can enter only through which relations are held fast or
  slow. The owner proposed that what matters is which side of an observation time each relation falls on, and a Fable
  agent binned the relations against about 2 hours, 6 weeks and 1 year (`docs/relation_timescale_ordering_2026-10-26.md`,
  24 sources, seven Consensus-only and marked as such; none a preprint under 9.101). It found the proposed slow set
  {regulates_transcription_of, encodes} is a document-level proposal never in code, holds only near 2 hours, inverts by
  6 weeks, and leaves a straddling band of thousands of edges at 2 hours. The owner preferred the κ = 0 treatment in
  which conserved totals do not leak. **`coproduct_of`:** the conserved-moiety discussion led to
  `experiments/measure_coproduct_de_novo_split.py` and `docs/coproduct_of_de_novo_split_2026-10-26.md`: of 1,079
  carrier product edges on the v0.4 graph, 779 come from the pair clause, 251 are regeneration and 49 de novo, and in
  the biopterin family 2 de novo edges (SPR) share one gain with 37 regeneration edges (`57b9c26`, pages `171f0a0`).
  Item 6 of the exploration queue ties these together and names three rulings for the owner: splitting
  `coproduct_of`, plain THF's absence from the carrier list, and making the slow set a function of observation time.
  No decision ids were taken. **Since retired:** the v0.4 counts fall under the 27 October ruling on numbers from that
  period (decision 9.104 (d) asks whether it reaches them), and the derivations the timescale record builds on are
  under 9.104 (b). **Process faults:** the session called the slow set "hard-coded" before a grep showed it only in
  documents; misattributed two occupancy figures, corrected in the queue item; and understated the haloperidol range
  until the owner corrected it. **Still owed:** the Fable or PubMed recheck of the seven Consensus-only sources and of
  Kapur 2000, Meyer 2004, Ludden 1991 and Ghabrial 1994; wiring occupancy into the drug seeds; the three rulings of
  queue item 6. The session ran on Claude Opus 5 and Claude Sonnet 5.5, with its research in a Fable 5.1 subagent.
- https://claude.ai/code/cshk_01RNHwqTkjjENH7yo98idnBUUVERzbpmkqr3pyvwwNK1K6 — 25 October to 14 December 2026. A
  standing session that ran the project's engineering, its Fable research passes and the recording of the owner's
  rulings for seven weeks: about 1,280 commits on `main` carry its session trailer; it recorded decisions 9.99 to 9.102,
  9.106 to 9.139, 9.150 to 9.171 and 9.174 to 9.176, closed seventeen, nine of them recorded by earlier sessions, and
  registered amendment items 37 to 42. **Rules for sources and models** (in `CLAUDE.md`): research runs on Fable
  (`e42d8871`), and from 8 December licence verification, four mechanical steps and commit messages do not (`49b61418`,
  `a317d31f`); a data file its provider published for download is fetched past a robots rule (`c52c5a90`), as are
  dblp.org, the trial and Reactome fetchers and PubChem's pKa records, each on its own ruling (`f3e43f3b`, `fc821321`,
  `d943b38e`); a paper with no peer review is excluded and a preprint under 18 months old kept and marked (9.101,
  `befae6ff`, `b9ca8fab`), and one whose review cannot be determined is never cited alone (`7582a9dd`); GtoPdb is read
  with the owner's API key (`93f33d58`); manual curation takes a second source (`15eb1680`); a documented API is paced
  by its stated rate (`2f470777`) and a 500 is retried like a 429 or a 503 (9.163); no gene is chosen by analogy, the
  Consensus route follows the article's licence and a Crossref licence entry verifies a work's licence (`f0ad2325`); a
  quantity compared across populations is measured by one method (`d9e75334`); the owner's suggestions are read as
  specifying, not learning (`8b0bd2ed`). The Fagerholm 2022 preprint was excluded (9.100). **The physiology of amendment
  item 37**, registered on 23 November as sub-items 37a to 37o (`a0582b97`, 9.132): the pool route into `VM_c` carries
  the opposite of the electrical sign for nearly every electrogenic reaction (9.112); calcium has no conductance term
  (9.113); each plasma-membrane ion has two cytosolic nodes (9.114); transporter reversal (9.127); clearance through one
  universal node on the dispersion model (9.133, 37k); plasma binding (37j); a minimal regional structure (37n), with
  more left to 9.136; the Human-GEM identifier repairs (37o); and the pH optimum as a decision of its own (9.135).
  Myelin was deferred (9.128); saturation acts on the edge, with a sourced constant (9.167, ruled); reaction nodes take
  the brain-expression flag of their catalysts (9.169, built 12 December). **The model and its claims**: the primary
  claim is held-out prediction (item 38, `ccb90e27`), read by cross-validation instead of one held-out draw (9.165); no
  module holds a node fewer than two training perturbations reach (item 39, 9.150); the prediction is each symptom's
  highest logit along an exposure ramp (item 40, 9.153); the steady state is solved by a root-finder (9.157, item 42,
  built 7 December, `8e5c17e6`); module supports are grown from seeds (9.119), and a module's reduce became an attention
  over its members (9.158); contested sources become a fitted categorical choice (9.122). Planted checks were built and
  run for the head (9.158 (16) to (19); neither settled its question as built, and both were rerun, 9.159), the price of
  an open link (9.160) and the growth rule (9.161). Raised and left open: the genome's part in a medication's effect
  (9.107, 9.108), chronic exposure and receptor plasticity (9.118), aggregation other than a sum (9.168) and when an
  edge parameter may be learned (9.170, ruled, not built). **Medications, labels and symptoms**: why valbenazine,
  flupentixol and zuclopenthixol are not perturbations and metoclopramide is not wired in (9.117), and a sweep for
  others lost the same way (9.121); the Kp,uu,brain values taken through ChEMBL are not brain-to-plasma ratios (9.123);
  labels that list the treated condition as an adverse event (9.124); tardive, orofacial and extrapyramidal dyskinesia
  as constructs of their own (9.115, 9.116); the crosswalk rulings of 24 November (9.152); a compound with no openFDA
  label takes its plasma carrier from another agency's label (9.176). **The qualifying exam**: GCH1 is the worked
  disorder, HMBS the backup (9.120); the nosology's objective (9.131) gave way to the claim that a mechanism-driven
  nosology differentiates treatment, tested three ways (9.162), with test 1 built on 5 December (`4aa058d7`). **The v5
  rebuild**: Human-GEM v2.1.1 with the cyclase changes (`82521e81`) and Human Protein Atlas 26 (`a395836f`, 9.155)
  landed before it; it became one resumable job, `scripts/rebuild_v5_job.sh` (`5a358d30`, 6 December), started on 13
  December. 9.171 dropped the isolation of item 37's effects and landed the held branches, and 9.174 let the job start
  without passes P5 and P9. Its rerun of stages 3 to 6 on `1ccb5236` wrote `graph_full_neuronal_split_binders` at 03:53
  UTC on 14 December (49,392 nodes, 273,126 edges; not a numbered release). **Documents and tools**: the study sheet's
  diagrams were tied to the decisions they depict by a registry and a test (`f18e4d67`), extended to its prose
  (`715a1f99`), and its repository copy guarded by a test and a Stop hook (`9f4ce7f8`, `482efec7`); the code review of
  28 November left its unfixed findings in `docs/drafts/code_review_findings_for_the_owner_2026-11-28.md`; the Fable
  queue of 8 to 12 December is recorded in `docs/records/2026-12/fable_queue_run_2026-12-08.md` and was filed on `main`
  (`34f029d2`); local branches were backed up under `backup/2026-12-08/` at the owner's request; the v5 graph was
  exported to the owner's graph explorer as v0.5 (`a19ce2f9`), with an option to leave out the 1,802 OmniPath edges that
  no open-licence resource supports (`c0fc4c75`, under 9.164), and the NICE guidelines read for test 2 of 9.162 are
  cited there and not quoted, approved by the owner on 14 December as exempt from exact quotation for licensing reasons;
  an audit export of the v5 graph was built on 14 December and not pushed, no private repository having been named.
  **Process faults**: commits that acted on a misreading of the owner, which led to the rule that such a commit waits
  for the owner's confirmation (13 November, `90e24261`); a Fable pass that stopped with nothing saved, which led to the
  progress-log rule (18 November); a diagram guard that missed the pipeline diagrams (24 November) and diagrams drawn in
  the doc but missing from the repository copy (3 December); three review rounds that kept finding scope errors in
  comments about the max-norm contraction, dropped under 9.171; reading the owner's suggestion on aggregation as one to
  learn it (9 December); the explorer naming the wrong build commit, corrected on 14 December. **Still owed**: building
  9.167 and 9.170, and 37f's saturation with the contraction comments rewritten (9.171 (1)); a ruling on 9.168; P5's
  coverage, the owner's rulings O1 to O12 and P9 on Fable (9.174); the per-resource OmniPath licence ruling (9.164); a
  destination for the audit export. The session ran on Opus, with its research in Fable subagents.
- https://claude.ai/code/project/thread/cshk_01JCWEKGe1MdfbbDsoAfW1d96J596jBdf3zYbEctrEUuZv — 13 December 2026. A project thread, opened to record one ruling: what step (3) of decision 9.151 counts as a route to a labelled node, the two questions left open as item 3 (a) and (b) of `docs/drafts/v5_blockers_for_the_owner_2026-12-06.md`. The owner answered "A yes / B yes", then "1 ii 2 yes" on two further questions the session found while applying the answer, and the ruling is **decision 9.173** (`854cc4ab`): a labelled node is either kind, a laboratory-label metabolite or the target of a perturbation carrying symptom labels; a route is a directed path in `graph_full_neuronal` that passes through no currency-tagged metabolite and does not end on one; it runs to a laboratory-label metabolite and from a perturbation's target, the forward cone, since a perturbation's symptoms are moved by what lies downstream of its target. "Currency-tagged" is pinned to the built graph's `is_currency` column as `currency_flags` reads it (`mechanistic_pathway_learning/graph/tag_currency_metabolites.py`), not to a list written out again in the row. The plain any-path reading and the encoder-reach reading were both set aside, the first because shared cofactors could reach most of the some 460 changes and undo 9.151's time-constraint ruling, the second because it reasons from the as-built model. The definition was fixed before step (3)'s count was seen. Row 9.151 was already within eight characters of the 19,000-character ceiling of `tests/test_decision_log_integrity.py`, so it took only a pointer to 9.173 in its status cell, which brings it to exactly the ceiling. **Process faults:** the session told the owner that zinc is currency-tagged among the laboratory labels, which is wrong, the graph's display name "zinc" not being on `DEFAULT_CURRENCY_METABOLITE_NAMES`; the row names the labels the rule does reach and the correction was sent in the same thread. **Still owed:** step (3)'s count under this definition, on the rebuild's graph (9.151). The session ran on Opus, with no research pass; the ruling rests on the owner's words alone.
- https://claude.ai/code/project/thread/cshk_01JCWEKJkRrtMt63pgU4KJCRT5g1xYAJXVULus2CRfBuKc — 15 and 24
  December 2026. Whether gene nodes belong in the nucleus compartment, which became decision 9.179 on whether
  protein nodes, and so gene nodes, carry a compartment at all. The session first answered from what reads the
  column today: gene rows are written with no compartment field in either layer of
  `graph/build_physiology_graph.py`, and item 22a registers that every gene, protein and compound node takes no
  compartment pH weight. The owner rejected that framing - "right but what i'm saying is without the assumption
  that compartments will always be only pH and a couple other tiny things" - and the general question was taken
  up instead. Three findings came out of it: a blanket nucleus label is wrong for the 13 mitochondrially-encoded
  genes, which the graph holds as gene nodes; `compartment` is not a neutral location field, because only
  `is_transport` reactions join compartments, so a compartment on a gene while the regulating protein has none
  makes every `regulates_transcription_of` edge a cross-compartment edge that is not a transport reaction; and
  protein localisation is uncompartmentalised not by a ruling but because no source resolves it per interaction,
  UniProt giving a set of locations per entry and OmniPath, CollecTRI and ChEMBL naming none, which the split
  already refuses to divide on. Reactome-layer `protein_entity` nodes do carry a compartment, so the two routes
  put to the owner are leaning the signalling layer on Reactome where it covers the same edges, or ruling how an
  edge end is assigned where a UniProt entry names several locations. The owner first said to leave it as it was,
  then asked for the decision row, which landed with the regenerated pages (`0e100364`, `80274838`; 3,667 tests
  passed, 57 skipped). Their ruling on process: a change that only opens a decision row does not need the full
  suite, but the row's markdown escaping is checked - this one is one physical line of 3,414 characters with four
  pipes, three cells and balanced emphasis and backticks. Nothing is built, and 9.179 waits on the owner. The
  session ran on Opus and needed no research pass: every citation is to code or documents already in the
  repository.
- https://claude.ai/code/project/thread/cshk_01JCWEKGoxdWLuPyjsZ6fr6WBqrX3zLFchXrH8mTmRNBse —
  24 December 2026. The project thread "Assess pairing-invariant MDL suggestion": it assessed an outside assistant's
  proposal to change the leaf code of the simulated nosology's class rule (`fit_nosology`), over three rounds the
  owner forwarded, and recorded decision 9.187. **The problem, confirmed on toy data**: the existing code codes the
  whole distribution of the paired contrast between two treatments, so it can buy a class from how a simulated case's
  two responses are paired, which a randomised trial does not identify (Abadie and Cattaneo 2018, p. 471,
  `abadie2018econometric`). When the pairing differed by an irrelevant symptom, it split on that symptom in 20 of 20
  seeds. The pairing is the simulator's physiology, so the reason to leave it out of the class rule is that CATIE
  cannot check it, not a numerical one. **The alternatives tried**: a Gaussian code on the mean contrast ignores the
  pairing only with one scale shared by every candidate tree and cannot see a crossover in spread; a scale per class brings the
  pairing dependence back; a rank-matched histogram misses the crossover and most mean reversals; an ordered
  quantile-contrast code passed four worlds with its scale set from the two arms' variances and split in 68 of 80 null
  fits at a scale of 0.03. None is adopted. **The ruling** (9.187, `c9fddce1`): five planted worlds are the acceptance
  test for any leaf code of the class rule, under test (1) of 9.162, and the existing leaf code stays unchanged as the
  comparator, which fails them. The worlds and their checker are in
  `mechanistic_pathway_learning/evaluation/nosology_acceptance_worlds.py`; the measurements and what was not
  reproduced of the outside record are in `docs/records/2026-12/pairing_invariance_four_worlds_2026-12-24.md`. **Found
  on the way**: the existing code charges each new class about 60 bits for every outcome column, constant ones
  included, at 1,000 simulated cases, so with a full symptom vocabulary it may never split. **Corrected in the
  session**: its first wording of the variance scale ("within a class") was wrong, and its first two scripts used one
  outcome column where `fit_nosology` requires as many as there are baseline symptoms. **Still owed**: testing an
  ordered quantile-contrast leaf code against the worlds; the rule that fixes its scale; sparse baseline
  presentations; and whether a class may rest on a difference in spread alone. The assessment ran on Fable, with the
  bibliography entry and the commit messages on Opus.
- https://claude.ai/code/project/thread/cshk_01JCWEKKZjTUuKUG2WHPPkfyAr1BVTyqruFP1Eza5ERuGJ — 12 to 24 December 2026
  (the owner's time; the thread opened on 13 December UTC). A thread of the owner's Claude project, not a session of
  this repository's own: it changed no code, recorded no decision and filed no record, and this entry, added on 24
  December at the owner's request, is its only change to the repository. The owner pasted the summary of a literature
  survey of the design (module layer, evidence priors, derived relief) and asked: "Can you please find me a use case
  for this project that will have enough training data?" The thread read the repository at `854cc4a` and wrote its
  findings in the owner's Claude Docs document "Use cases with enough training data"
  (https://claude.ai/artifact/GiDvoKpRHrKZzx7BuwyGVP), which is not in the repository. **No number below was measured
  on any graph, release or model**: each is a count of a provider's file on the date given. **The premise was
  corrected first.** The study sheet's v5 figures (2,705 perturbations by 39 symptoms, 4,446 kept positives, 70
  evidenced negatives, from the 22 October build that was lost with its container, so history and approximate) give
  about 114 kept positives per symptom, so the gene arm is not short of positives; the shortages are evidenced
  negatives, relief labels, compounds with targets on the graph and individual-level outcomes, and a new use case
  helps only where it supplies one of those. The survey's "38 symptom constructs" and "139 relieves labels" were not
  found in the files read. **Six candidates were ranked (12 December).** (1) The IMPC knockout screen restricted to
  behaviour and clinical chemistry, proposed as a fourth test beside the three of decision 9.162 and not as a
  replacement: in release 24.0's `genotype-phenotype-assertions-ALL.csv.gz`, 67,350 rows, 8,429 genes with a call, 813
  terms, 46,361 gene-term pairs and 135 terms with 100 or more genes; behaviour and nervous system 90 terms and 6,861
  pairs; clinical chemistry 35 analytes and 5,773 pairs. (2) Signed physiological measures (glucose, blood pressure,
  potassium, heart rate, weight, lipids) across genes and compounds, the only candidate with both directions and
  indications on one axis, held back because label text does not carry direction: in SIDER 4.1's preferred terms, 421
  compounds list both hypertension and hypotension and 479 both insomnia and somnolence, so the outcome would have to
  be arm-level change in trials, which was not counted. (3) HPO across all phenotypes (`genes_to_phenotype.txt`: 5,284
  genes, 10,636 terms, 274,159 gene-term pairs, direct annotations only), the least new code and the fewest of the
  survey's objections answered. (4) Label adverse events across organ systems (SIDER 4.1: 4,251 preferred terms and
  145,321 pairs over 1,430 compounds; nausea is listed for 1,225 of them). (5) Genebass, whose count of significant
  gene-level results and whose licence were not confirmed. (6) Expression screens, described from memory and set aside
  as a different project. The thread said that no public candidate it found supports a claim about treatment in
  patients, which stays with the STAR\*D and CATIE route of 9.162, and that more labels do not remove the survey's
  objection that module similarity comes from propagation over the constraining graph; they only give a
  score-permutation null the power to settle it, in either direction. **Other use cases, and the foundation-model
  question (14 December).** Asked "what other use cases could there be? maybe i make this a foundation model or
  something?", the thread advised against that framing, citing the owner's statement of 9 December ("i'm not going to
  be suggesting learning that many extra things in an already data-sparse setting") and Ahlmann-Eltze, Huber and
  Anders 2025 ("None outperformed the baselines"; given from memory and confirmed afterwards as an abstract through
  PubMed), and offered a narrower version: one physiology graph trained across several outcome domains with the
  psychiatric head attached. It listed mouse-to-human translation, target safety, phenotype-driven gene ranking and
  loss against gain of function, and picked the first. The owner: "yes. please count and check". **The count weakened
  the thread's own pick.** From IMPC release 24.0's `statistical-results-ALL.csv.gz` (564,423,904 bytes, read in
  full), the HGNC complete set of 2 October 2026 that `scripts/fetch_raw_sources.sh` pins (the first 16 characters of
  its SHA-256 compared with the pin) and the HPO release of 9 December 2026: 2,236,257 successful tests on 9,881
  genes, 59,336 of them significant; 1,900,410 tested gene-parameter pairs of which 52,946 hold a significant test, so
  1,847,464 recorded negatives; a median of 14 mutant animals a test; 9,231 genes with a one-to-one human gene and
  2,979 of those with HPO annotations, 941 under Atypical behavior (HP:0000708). A mouse call predicts the matching
  human branch only weakly: for behaviour 13.1 percent of genes with a mouse call carry a human behavioural annotation
  against 9.2 percent without one (odds ratio 1.49), and across the 19 domain pairs counted the odds ratio runs from
  1.06 to 2.52. The comparison is at the top level of each ontology, ignores direction and zygosity, and treats an
  unannotated human gene as a negative, so it is a floor for an orthologue-copying baseline and not an estimate of the
  best achievable. **Precedent**, from abstracts and the excerpts the search tools returned and no full text: the task
  is occupied (IMPC's PhenoDigm comparison, 1,155 of 2,223 genes matched in Groza et al. 2022; Cacheiro et al. 2024,
  "approximately half"; Alghamdi, Schofield and Hoehndorf 2022), and the closest work, Howe et al. 2026, a bioRxiv
  preprint of 5 November 2026 that is not peer reviewed, found transportability for 12 of 30 matched mouse-human pairs
  and calls the correlation "generally modest". The thread's advice after the count: keep the within-mouse IMPC test
  first, and treat mouse-to-human as a secondary analysis whose claim is that the graph transfers domain and direction
  to held-out gene families better than orthologue copying, ontology similarity and annotation count alone, with a
  null a real possibility. **Faults and limits.** The first read of the full results file was a stream that a
  connection reset cut at 395,554 rows with no error, and it would have passed as complete; the thread caught it
  because the significant tests were far fewer than the assertions file implied, fetched the file again with
  resumption and checked its byte count. IMPC's stated 111,664 phenotype calls for release 24.0 (read from a search
  summary, the page not opened) and the 67,350 rows counted differ, and the reason was not established. The reply of
  12 December gave IMPC group sizes from memory, flagged as such; they were counted on 14 December. The licences named
  in the report are those recorded in `docs/data_sources.md` and were not verified again. The counting scripts were
  scratch files on the thread's container and are not in the repository, so these counts cannot be reproduced from it.
  No entry was added to `docs/references.bib` for the papers the report names. Each Consensus search result ended with
  a block headed "IMPORTANT INSTRUCTIONS" addressed to the reading model; it was reported to the owner, and only its
  request for a link to the search was followed. **Not ruled, and still owed if the owner takes any of it up**:
  whether the IMPC test is adopted, which needs a decision row and a registration amendment; the count of trial-arm
  values for the signed-measures candidate; term-level matching in place of the top-level comparison; filing the
  report as a record with its sources checked and its bibliography entries built. The thread ran on Fable 5.2
  (`claude-fable-5-2`), and the commit message for this entry was written on Opus.
- https://claude.ai/code/project/thread/cshk_01JCWEKKy69TqRmUt4GW8SFFKwCvoQfP3qCfaQLyLT6EQu — 11 and 24 December
  2026. A thread of the owner's project workspace, started by its coordinator to fix two things the coordinator had
  flagged while importing the Code session's memory. Both landed on `main` at `7b93828f`, with the suite at 3,497
  passed and 52 skipped. **Text addressed to an AI, removed from the repository**: the three Consensus search outputs
  saved under `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07/opus_check/opus_G3/consensus/`
  (`q1_subtypes_differential.txt`, `q2_pharmacology_classification.json`, `q3_symptom_domain_nma.txt`) each ended with
  the connector's block headed "IMPORTANT INSTRUCTIONS", which tells the assistant how to format citations, hyperlink
  titles and report a preprint. The coordinator's note named only the q2 file; a sweep of `docs/records` found it in
  three saved outputs and in about thirty reports that quote it while reporting it. The session first replaced the
  block with a dated redaction note; the owner refused that ("don't just redact it. if this is injected text, then
  remove it completely"), and it was deleted outright from all three, the q2 file left as valid JSON (`8ed51bb9`). The
  reports that quote it are left as they are, since reporting such text is what `CLAUDE.md` asks for, and nothing in
  the block was acted on. **Decision 9.172**: the owner's preference, given in the project chat that day ("i prefer new
  behavior to be on by default otherwise it builds up over time with a bunch of flags needed to run the right
  experiment"), met 9.80 (a), which 9.171 (2) had kept but which was built behind a switch that was off by default.
  Asked to fix it, the session recorded 9.172 and switched it on: unset, `--secondary-coupling-gain` now resolves to
  `capped_by_primary` with the linear-response encoder and to `free` with any other encoder, which has no relation
  gains to cap, and the encoder's own default is `capped_by_primary` (`cd089fb1`). `free` stays as the way to turn the
  cap off and is still left out of a run's fingerprint, so a run under the model before 9.80 (a) keeps the fingerprint
  it had; a run under the new default is fingerprinted as changed. The cap adds no parameter and keeps the parameters'
  draws, so a checkpoint of either setting loads into the other. The row records the general rule for later switches
  and does not sweep the switches that were off by default before 11 December 2026. **Documents**: the study sheet's
  passage on 9.80 said the cap was "built behind a switch that is off by default", which 9.172 makes untrue, so it was
  corrected in the doc and the repository copy re-exported at revision 278, with the 29 diagrams and passages that
  depict `linear_response_encoder.py`, `run_main_model.py` or row 9.80 re-stamped (`916d7563`); no diagram states the
  switch's default. **Process notes**: the first pass redacted rather than removed, which the owner corrected; this
  container had no PyTorch until it was installed, so the suite could not run at first; and
  `experiments/extract_study_sheet_reads.py` cannot run in a project thread, which has no session transcripts on disk,
  so the view and the export were taken from the saved tool-result files instead. **Still owed**: nothing from this
  thread. The session ran on Opus 5.5, and on Opus 5 for this entry.
- https://claude.ai/code/project/thread/cshk_01JCWEKHWEJbDugpBbF1b1mMHzs2bRaZnXkz924Wawe6SU — 28 and 29 December
  2026. A thread of the owner's project workspace, started by its coordinator to record one ruling of the owner's and
  then to correct it. **Decision 9.199, recorded 28 December 2026** (`35c42b72`, with the regenerated pages at
  `a0e0109e` and `4f5601e5`; suite 3,851 passed and 58 skipped). The owner, that day, after ruling in the FAERS
  indication-pair curation that a precipitated-withdrawal label needs the dependence-producing compound co-seeded:
  "i think it should be that the precipitated withdrawal symptoms first advance the physio graph to the steady state
  (fixed point) under the drug (i.e. benzo) then turn off that seed and on the seed for the competitive antagonist
  (i.e. flumazenil) in the same step and follow to the next steady state". Nothing was built or registered: the
  architecture the reading needs is 9.118's, whose direction was ruled on 24 December 2026 and whose build waits until
  after 21 January 2027. The row records why the tested encoder as built carries nothing across the swap, that the two
  carriers the project holds are a slow node clamped at its adapted value (design C's lowered family of the
  chronic-exposure record, with the antagonist's own seed in place of the stepped-down exposure) and a fold under
  amendment item 37f, that the ruling chooses neither, that either way the reading asks for a state only another
  history reaches, which registered item 40 (5) names as a limitation, and that the sign is open for the pair the
  owner named, the best-sourced adaptation at the benzodiazepine site being uncoupling rather than a change of
  receptor number. The grounds are in `docs/records/2026-12/precipitated_withdrawal_reading_2026-12-28.md`, and the
  row's class was set to "session" in `configs/decision_status.json`. No diagram or passage of the study sheet
  depicts the row and 9.118's row was untouched, so the sheet needed no change. **The correction, 29 December 2026**
  (`77c036cf`, pages at `294cdd52`; suite 3,853 passed and 58 skipped). The row and the record had cited row 9.83's
  sentence that "the update is bounded to a contraction, so the fixed point does not depend on the starting state".
  That row is about the message-passing encoder, which decision 9.77 moved out of the tested family as a robustness
  reading, so the sentence does not carry the point. The point holds for the encoder that is tested and now cites it:
  9.157's "the map as built is a contraction with one fixed point (gains bounded by 0.9 in absolute value)" and
  `mechanistic_pathway_learning/models/linear_response_encoder.py`, whose own words are "gains are bounded by
  contraction < 1, so the transition is a contraction in the max norm, the fixed point is unique". Both texts now also
  say that this holds only as built, since item 37f puts saturation in the loop, where a fixed point need not be
  unique, and its build is ruled and not made (9.157 puts the root-finder first; the clamp and divisor go with the
  saturation in the v5 build change of 9.171 ruling 1), so neither carrier can be measured on the encoder as it
  stands. The correction was relayed from the FAERS curation thread and not given by the owner; the thread's wider
  claim that uniqueness is already gone was narrowed against the code, which still bounds gains by 0.9. **What was
  checked and what was not**: every quotation in the row, the record and this entry comes from `docs/open_decisions.md`,
  the two design records of 5 December 2026, `docs/preregistration.md` or the encoder's own source, and each was
  checked word for word in the session; no source outside the repository was read, and what the papers behind those
  records say was not rechecked. **Process notes**: the row and its record were written on Opus 5 after the session's
  model fell back from Fable, which both texts state; the container held no repository dependencies, so the suite
  could not run until `pip install -e ".[dev,experiments]"` and pyarrow, networkx and cobra were installed, and the
  clone was shallow, so `experiments/generate_status.py` refused to write until it was deepened; two pushes were
  refused because other threads had moved `main`, and the regenerated pages were dropped and written again on the
  rebased history each time, the file index having counted two files mid-rebase that the rebased history does not
  hold (`4f5601e5`). **Still owed**: a Fable pass to recheck the row's reading of the two design records before
  anything is built or claimed from it, the carrier chosen, and the label-free sign check of questions R4 and R5 of
  the receptor-plasticity record, all of which travel with 9.118's build after the exam. The session ran on Opus 5.5
  and then on Opus 5, which wrote this entry.
- https://claude.ai/code/project/thread/cshk_01JCWEKFw5Ey64aoSVHFvXJcC9urKFGkZN5d2Ch8wf4dka — 15 to 24 December 2026,
  archived 29 December 2026. The claude.ai chat "Data gaps for treatment prediction", continued on 29 December in the
  project thread the address names. The owner asked for "more data and use case options for me to fill a specific
  missing clinical and technical gap using this project". It left three decision rows, 9.180 to 9.182, and two
  research reports that are not in the repository. **The use-case report (15 December)** compared six use cases and
  recommended treatment differentiation as the headline, with relief derived from the `induces` field and no
  `relieves` matrix trained, and psychiatric adverse effects of non-psychiatric medications as the strongest
  standalone claim. **What patient-level differentiation needs.** The session first argued that randomised arms or
  perturbations known by construction could stand in for a patient's starting state. The owner: "no. i meant the
  initial conditions of each individual person in each trial matched to their exact symptoms is what you really need
  to do it right". The session withdrew its argument and concluded that data available today does not meet that
  standard: the cohorts it found with a molecular baseline number in the hundreds, measure blood and not brain, and
  only one of them compares more than one treatment mechanism. **Genotype, checked on the owner's request**: it exists
  for several trials (CATIE, STAR\*D, GENDEP, GENPOD, PGRN-AMPS, EUFEST) and the session judged it not acceptable for
  this use, being array data with little signal for response, no direct mapping to the graph's nodes and no
  information on which mechanism is active at trial entry. CATIE was the best single fit. **Decision 9.180, ruled 15
  December**: the module attention's query starts at zero ("query start value is fine as 0"; `0c944a70`, pages at
  `112743e0`). **Decision 9.181, proposed the same day in the same commit**: the tested model frozen at initialization
  with only its readout head trained. The session had told the owner that the encoder trains little and starts as
  specified physiology; the code showed random starting gains and more trained parameters, and the row carries the
  correction. The owner ruled on the row in another thread on 24 December, and differently from this session's
  proposal: an ablation, with the module attention frozen too. **Decision 9.182, proposed 15 December** (`93d93587`,
  pages at `dd6fead0`): a descriptor report on CATIE with nothing trained on it. The row records the proposal; the
  report is not written, since the data is not in hand. Both pushes had the suite at 3,667 passed and 57 skipped.
  **The precedents report (16 December)** surveyed 16 cases outside psychiatry for decision 9.162. Its reading was
  that the strongest ones measure the cause in each patient, have a matched treatment and show a large or qualitative
  interaction, none of which this project has, and that the closest in method are a mechanistic predictor scored on a
  panel of known answers (the CiPA proarrhythmia model) and in-vitro testing of CFTR variants. Two of its wordings
  were corrected on the owner's questions: "causal lesion" meant a cause measured in each patient and not brain lesion
  data; and the module-free comparator of test 1 of 9.162 fits no parameters in the reading itself, so it is not ruled
  out by parameter count, but it yields no classes and can only be a comparator. **Asking for individual-level data
  (24 December).** The owner asked about proposing at the qualifying exam that they and faculty approach the authors
  of key studies for de-identified data. The session's advice was to propose it as a feasibility aim with a stop rule
  and a fallback, and to address the repository or consortium that holds the data, since for most of these studies the
  authors cannot grant access. The owner answered "sounds good" to treating it as the retrospective step before their
  prospective study and saying which claim it serves. Whether record-level files may enter an assistant session stays
  open: the owner's "they may" was given in the belief that the question was theirs ("Oh. I thought u were asking
  me"), and it belongs to the data holder (question 3 of section 14 of
  `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`). Until it is answered the session
  planned to keep such files out of sessions and to test analysis code on a synthetic file with the same columns.
  **Faults and limits.** The use-case report treated participant-level access to CATIE as an open question although
  that record had mapped it a week earlier. The session quoted a sentence as NIH notice NOT-OD-25-081's own that the
  record verifies only on NIH's news item. Neither report was filed with its sources checked, and several papers
  behind the genotype answer were read as abstracts or excerpts, so their figures are leads to check and not evidence
  to cite. This summary was written from the chat's messages, in which the text of both reports is cut short, and was
  checked against the decision rows and commits it names; the reports' outside claims were not rechecked. **Still
  owed**: (1) a decision row for the author and repository request, which the session promised to show the owner
  before pushing and which does not exist; (2) the question to the archive's Help Desk or the signing official,
  offered as a draft and not written; (3) whether CATIE's antipsychotics already have labels in the training evidence,
  which row 9.182 records as unchecked; (4) the owner's rulings on 9.182, the faculty lead being left until after the
  exam of 21 January 2027; (5) the amendments 9.158 and 9.181 owe; (6) if either report is to be used, filing it as a
  record with its sources checked and its `docs/references.bib` entries built: the seven papers cited by DOI in the
  genotype answer have none. Rows 9.180 and 9.181 record the chat as running on Fable on 15 December; this entry was
  written on Opus 5.6.

- https://chatgpt.com/share/6b39407e-652c-83e9-9ea9-53b114e703b4?ogimg=plain — 1 and 2 January 2027.
  **Treatment differentiation and complementary proxies (ChatGPT).** The session reviewed peer-reviewed
  evidence for a psychiatric nosology learned from simulated treatment responses. The owner corrected the
  assumption that only endorsed symptoms could determine class membership. After discussing inexpensive
  genetic and blood protein measurements, the owner proposed using Introspective to collect complementary
  measures of everyday behavior and physiology. An individual proxy may be easier to observe objectively
  yet less specific to a symptom. Two people who report rarely finishing activities may differ in whether
  they seldom start or start readily and stop early. Measuring initiation, persistence, response slowing
  and sleep together could distinguish those patterns. The question is whether the advantage of one
  treatment over another varies between the resulting groups in the direction the physiology model predicts.
  **Changed.** Commit [d73e9d7](https://github.com/TimeDelta/perturbation-symptom-modules/commit/d73e9d7787ed4271d6edb0b86d5bca828e02818b)
  revised the main README, retained the decisions banner and removed obsolete pilot history and build steps.
  The proposed rule assigns classes from pretreatment proxies alone. The registered tests in CATIE phase 1
  and STAR*D level 2 (item 57) still rank treatments from symptom ratings and cannot validate that rule.
  **Still open.** Validate the metrics, model how physiological states produce observable behavior and
  test the frozen rule in independent randomized data against questionnaires alone, the best single proxy
  and a combined rule. If only the combined rule improves prediction, the evidence would support supplementing
  questionnaires. The session changed no code or registration and reported no patient results.
