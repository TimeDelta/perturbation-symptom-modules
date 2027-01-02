# Perturbation-symptom modules: study sheet

The owner's study sheet, exported from Claude Docs (https://claude.ai/artifact/RzVm4LjdeHmzzdSyzJ5j65). The doc is where the sheet is edited; this file is its Markdown copy, the version the owner reads, refreshed in the same turn as every change to the doc (last from revision 345, 2 January 2027). The text is the doc's own Markdown export; the 29 diagrams, which that export leaves out, are rendered as PNG images in [`study_sheet_figures/`](study_sheet_figures/), each followed by its caption. Each image is rendered from that diagram's own source in the doc, saved in [`study_sheet_figures/sources/`](study_sheet_figures/sources/), with a light palette that stands in for the doc's theme, so its colours can differ slightly from the doc while its text and shapes are the doc's; `tests/test_study_sheet_copy_current.py` fails while a registered diagram is missing here or was rendered from another source than the one last checked. From 27 October to 7 November 2026 the copy was a dated record, an export of revision 36 with an HTML page and 12 figures, filed under the date of that export; the owner asked on 7 November 2026 that the date be removed from the file names, and git holds that version.

Jan 2, 2027 · @Bryan Nova

## Start here

The project propagates gene and drug perturbations through a signed physiology graph (about 50,000 nodes and 270,000 edges) to a steady state (as built, the fixed point of a linear operator; as decided in amendment items 37f and 40, the steady states of a saturating update solved from rest as the exposure rises), then scores the predicted symptoms against public labels; its purpose is the basis for a data-defined psychiatric nosology. Work is pushed straight to `main` with no pull requests, and one model is tested. What is current, among it the registered rules and the decisions waiting on you, is in `docs/status.md`.

The v5 rebuild you asked for on 13 December 2026 (`scripts/rebuild_v5_job.sh`) ended on 14 December 2026. Commit e82e890 lists what it wrote into the repository; the carrier table and the compound graph were rebuilt after it under 9.176 (commit 890ce23). Its graph was cut as data release v0.5 on 15 December 2026 (`data/releases/v0.5`; `docs/status.md`). Item 37b's counts were taken by the job and are not committed, and no model result on the rebuilt graph is committed yet. Owed next on it: 9.81's counts, which come before item 37f’s saturation is built (`experiments/measure_saturation_counts.py`, coded and not run; count 3, which you defined on 25 December 2026 on the modules grown from the current encoder, is not coded and waits on the growth code), and under 9.174 the compound graph again, once pass P5 covers the 38 medications v5 adds and you rule its questions O1 to O12.

Of the decisions waiting on you (47 of the 154 open on 25 December 2026, by `docs/status.md`), these gate the most work, judged from what each row says must come before a build on the rebuilt graph or before the lockbox draw, and from how many other open rows wait on it. Suggested order: what is left of 9.158, whose amendment is owed before the lockbox draw.

- [ ] **Saturation · 9.81,** **count 3, defined on the re-formed modules, ruled 25 Dec 2026.** Its four counts and the positive-feedback cycle count are owed on the rebuilt graph before item 37f's saturation is built. No other open row says it waits on it, though eleven name 9.81 (9.68, 9.83, 9.97, 9.108, 9.110, 9.118, 9.153, 9.157, 9.167, 9.168 and 9.171).
- [ ] **Clamps · 9.154, the grouping rule `[R 9]`,** and whether it becomes an amendment of item 37g, with which it is built.
- [ ] **Exposure · 9.156, how the pineal class is read:** at the unbound plasma concentration, at the brain concentration as now, or between; and whether that is an amendment. The reading chosen is built with the occupancy weighting of items 37h and 37i.
- [ ] **Head · 9.90 (b) and (d) to (h), the positive-unlabelled likelihood,** which is both the training objective and the test's score: π₀, the power for evidenced negatives, and whether a test is scored on f or on π·f.
- [ ] **Head · 9.158, what is left after your rulings of 25 December 2026:** m, the weight of the profiles’ moving average, which now sets X of (12) as well; how far above the null the agreement of (12) must stand, where the null’s 95th percentile is proposed and not ruled; and the matching of modules across epochs, still a proposal.
- [ ] **Labels · 9.92, what is left after the flags, the exclusion rule and the minimum ages were ruled on 4 December:** whether an extrapolated statin row may relabel that statin's own label positive; and whether pitavastatin enters at all, which you left to a Fable pass on its blood-brain-barrier evidence that has not finished (9.174).
- [ ] **Labels · 9.124, what is left on the label selection.** You ruled the masking rule on 17 December 2026: a drug-symptom pair whose label lists the condition the drug treats keeps both its rows and is scored as a stratum of its own, with a misread indication still rejected case by case. The stratum went into the preregistration as item 46 on 20 December 2026, on your word, and no scoring code separates it yet. Still open on this row: dementia missing from the cognitive-impairment crosswalk, and SIDER’s fan-out of Parkinson’s disease to parkinsonism.
- [ ] **One physical action.** Keep a copy of the four GEO GSE100472 files outside the container; no session can refetch them.

The cheapest experiment nobody has run is **R0**, the rate-invariance check: minutes on a CPU, no training and no new labels (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md`, section 5).

## The pipeline

A perturbation enters as a signed seed, settles, as built, through one linear operator (as decided in amendment items 37f and 40, registered 23 and 24 November 2026 and not built, through the steady states of a saturating update solved from rest as the exposure rises, each symptom read at its highest logit) and is read out per symptom; only stage 4 holds learned propagation, and the labels meet the predictions only at scoring.

![registered pipeline, as built · 7 stages · from registered_rules.json and the rebuild chain; v5 graph in release v0.5 of 15 Dec 2026, with decisions 9.117, 9.121 and 9.112](study_sheet_figures/01_pipeline.png)

*registered pipeline, as built · 7 stages · from registered_rules.json and the rebuild chain; v5 graph in release v0.5 of 15 Dec 2026, with decisions 9.117, 9.121 and 9.112*

As built: v5 graph in release v0.5 of 15 Dec (49,652 nodes), with 9.117, 9.121 and 9.112\
settled field\
1\. Sources · Signalling and regulation: OmniPath, CollecTRI · Metabolism: Human-GEM. Drug targets: ChEMBL, GtoPdb, curated · Cell classes: HPA, GTEx, Siletti atlas\
2\. Graph build, six steps · full, manganese, neuronal, gene/protein split, · plasma binders, drug entry and neomorphic allele nodes (v5)\
3\. Seeds · Genes: loss or untyped −1, hypermorph +1, neomorph via its allele · Drugs: +1 on the drug's own node; signed targets edges carry it\
4\. Linear-response encoder (the tested model) · Undamped update to a fixed point by a root-finder, forward-cone divisor · After the loop: limiting-step bottleneck, pH weight\
5\. Noisy-OR head · Field to probability · per symptom\
6\. Labels · Drug, monogenic, curated labels · Counted-once PU loss\
7\. Confirmatory score · 1/7 held out; paired bootstrap over groups and seeds · One-sided 0.05, no floor, 4,000 resamples; item 52's folds not built

![registered pipeline, as decided · decisions 9.117 and 9.121 ruled 8 Nov 2026 (targets curated from DrugCentral, GtoPdb, labels and reviews where ChEMBL has none) and the encoder of decision 9.81 and amendment items 37e, 37f and 37g, registered 23 Nov 2026; 9.117 and 9.121 are in the v5 tables of 12 Nov 2026, and of the encoder only item 37f's root-finder is built (decision 9.157)](study_sheet_figures/01b_pipeline_as_decided.png)

*registered pipeline, as decided · decisions 9.117 and 9.121 ruled 8 Nov 2026 (targets curated from DrugCentral, GtoPdb, labels and reviews where ChEMBL has none) and the encoder of decision 9.81 and amendment items 37e, 37f and 37g, registered 23 Nov 2026; 9.117 and 9.121 are in the v5 tables of 12 Nov 2026, and of the encoder only item 37f's root-finder is built (decision 9.157)*

Ruled 8 Nov to 25 Dec, not built.\
Underlined: curated targets and labels, in the v5 tables of 12 Nov\
highest logit along the ramp\
1\. Sources · Signalling and regulation: OmniPath, CollecTRI · Cell classes: HPA, GTEx, Siletti atlas\
2\. Graph build, six steps · full, manganese, neuronal, gene/protein split, · plasma binders, drug entry and neomorphic allele nodes (v5)\
3\. Seeds · Genes: loss or untyped −1, hypermorph +1, neomorph via its allele · Drugs: split over targets by occupancy θ = C/(C+K) (37h)\
4\. Encoder, as decided (9.81; items 37e to 37g, 40) · Steady states along an exposure ramp; no 0.9 gain clamp · Inside it: saturation, headroom, bottleneck, pH ceiling\
5\. Noisy-OR head · Field to probability · per symptom\
6\. Labels · Drug, monogenic, curated labels · Counted-once PU loss\
7\. Confirmatory score · Seven grouped folds, each scored in turn (item 52) · Mean over folds; bootstrap over groups and seeds, 0.05, no floor, 4,000\
Stage 4 is decision 9.81, items 37e to 37g and item 40 (9.153): each symptom's highest logit along · an exposure ramp, branch from rest only (9.138 deferred); forward-cone rule goes with saturation · 25 Dec (9.81, 37f): the owner wants the saturation inside the loop for the January confirmatory test; not built · Also decided in amendment item 37, registered 23 Nov and 7 Dec, not built: the drug seed is split · across its targets by occupancy (item 37h); the screen's relative affinity line (item 37i); an · endogenous drug seeds on its compound (item 37m); plasma carriage weighs a sequesters edge · (item 37j); clearance through one universal node with dose by concentration (item 37k); the clears · edges of queue item 24's sourcing, which is owed (37k's note of 7 Dec); methylphenidate split into · its two enantiomers (item 37m). Its ChEMBL parent fix (9.121 A2) is in the v5 tables of 12 Nov. · Built in release v0.5 of 15 Dec: the clears edges, enzyme → medication, of the 23 FDA pharmacogenetic · rows that give an edge (37k's note of 13 Dec), and H+ merged per compartment (item 37o).

As built, the nonlinearities switched on by default (bottleneck, pH weight) sit after the loop; the in-loop aggregators and edge gates are off, so none of them can change the route a signal takes, only its size at the end. As decided (item 37f, not built), saturation, the bottleneck and the pH ceiling sit inside the loop, where a root-finder solves for the fixed point with them in it.

### How the model is fit and tested

![fit and test · docs/preregistration.md, run_main_model.py, score_confirmatory.py on main on 25 December 2026; as built, with what was ruled on 24 and 25 December 2026, not built, in its footer](study_sheet_figures/02_fit_and_test.png)

*fit and test · docs/preregistration.md, run_main_model.py, score_confirmatory.py on main on 25 December 2026; as built, with what was ruled on 24 and 25 December 2026, not built, in its footer*

docs/preregistration.md, experiments/run\_main\_model.py and score\_confirmatory.py on main, 30 Dec 2026\
only if H1 is confirmed\
1\. Split the perturbations · Lockbox: held out whole by leakage group, on item 25's target partition; not drawn yet (decisions 1.1, 1.2) · Development: the rest; one grouped seventh is the validation set, fold seed % 7 (rotated\_stratified draw) · Five seeds, 0 to 4, each one full run, so folds 0 to 4 serve as validation\
2\. Fit each seed · Start at the weighted optimum; minimise the positive-unlabelled loss + 1e-6 × description length · Select on validation loss: stop after 8 epochs without improvement, 60 epochs at most · Refit on every development perturbation for the chosen number of epochs: that model is scored\
3\. Controls, run for every seed\
Permuted labels · within degree quintiles, · lockbox and development · permuted apart\
Rewired graph · 50 swaps per edge, within · each relation; encodes and · drug entry edges held fixed\
Seven baselines · popularity: plain, by degree, · by type, by type and degree; · random walk with restart, TransE, · study volume (item 38(g)) · best baseline chosen per reading\
4\. Score the lockbox once · Readings: macro and micro AUPRC, both again within degree strata, and the two rewiring differences · Paired bootstrap over groups and seeds, 4,000 resamples, the same rows for every model; one-sided p\
5\. H1: the model beats the best baseline on all four non-rewiring readings · p(H1) = the largest of the four p-values, at one-sided 0.05 (decision 9.78); no magnitude floor · One tested model (tested\_models), so no correction across models\
6\. Then H2 alone, at one-sided 0.05 (item 67) · H2, graph content: H1 and both rewiring readings above zero · P1, the pathway test, left the family on 30 Dec (item 67): a secondary descriptive reading · The two permuted-label readings are reported with their intervals, outside both hypotheses\
Descriptive, outside H1, H2 and P1 (amendment item 38): the equifinality indices and sufficiency test of design 6.5, · the nosology readout (item 26), and the readings by first-report era and by the research available on a pair\
Ruled in full 24 Dec (9.165, amendment item 52): cross-validation over the seven grouped folds; · the mean over folds minus the best baseline is the confirmatory test, at 0.05. None of it is built.\
Ruled 25 Dec (9.169), built 26 Dec but not yet for the split graph the registered model uses: a rewired · run recomputes a reaction's brain value and flag from its rewired catalysts.\
Ruled 25 Dec (9.139), not built: an outside prior on the module-to-symptom links is added as a reading on the fold · being scored, outside the objective; no outside prior is sourced yet.

As built the lockbox is scored once, after every seed and control has run, and it is not drawn (decision 1.1); under amendment item 52 there is no lockbox: every labelled row is scored fold by fold, and the run is scored once, after every fold has been fit.

### What the graph holds

![graph schema, as built · graph_full_neuronal_split_binders_drugs_v5 in release v0.5 of 15 Dec 2026 (49,652 nodes, 274,506 edges), with decision 9.112](study_sheet_figures/03_graph_as_built.png)

*graph schema, as built · graph_full_neuronal_split_binders_drugs_v5 in release v0.5 of 15 Dec 2026 (49,652 nodes, 274,506 edges), with decision 9.112*

Counts are of the v5 graph in release v0.5 of 15 Dec 2026: 49,652 nodes, 274,506 edges. Edge counts are per relation.\
Read from data/releases/v0.5 on 23 Dec 2026. It supersedes the 5 Nov 2026 graph, whose counts this figure carried before.\
protein → protein: activates, inhibits, binds, G-protein coupling (116,095)\
encodes 12,745 · regulates\_transcription\_of 47,622 · member\_of · 6,760 · targets 1,232 · sequesters 121, back · catalyzed\_by 23,919 · metabolite → protein: cofactor\_of 2,186; · activates, inhibits 2,038 · substrate\_of 28,964 · product\_of 28,513 · changes\_ion\_pool 1,029 · driving\_force 61 · targets 4 · voltage\_gates 9: the potential gates channel reactions\
gene · 12,819\
protein · 12,718\
protein\_entity · 1,678 complexes, sets\
drug · 259 entry nodes\
allele · 1: HTT CAG expansion\
reaction · 13,686\
metabolite · 8,490, ion pools among them\
membrane potential · 1 node, VM\_c\
Also: changes\_redox\_pool 321, oxidatively\_modifies 34, produces\_oxidant 26, redox\_capacity 19, regulates\_release 89,\
catalyzes\_reverse\_transport 3, clears 23. The encoder derives 4 more relations from these:\
depletes\_substrate, product\_opposes, cosubstrate\_of and coproduct\_of.\
Limit (9.114, open): BRENDA's Ca2+, Na+ and K+ regulation sits on currency copies that send nothing.

![graph schema, as decided · drawn: the v5 graph in release v0.5 of 15 Dec 2026, decision 9.112 built; in the accent colour below it: what is ruled and not yet built](study_sheet_figures/04_graph_as_decided.png)

*graph schema, as decided · drawn: the v5 graph in release v0.5 of 15 Dec 2026, decision 9.112 built; in the accent colour below it: what is ruled and not yet built*

The built graph above; 9.112's conductance edges and pump weights are now built;\
the other ruled additions are listed below.\
protein → protein: activates, inhibits, binds, G-protein coupling (116,095)\
encodes 12,745 · regulates\_transcription\_of 47,622 · member\_of · 6,760 · targets 1,232 · sequesters 121, back · catalyzed\_by 23,919 · metabolite → protein: cofactor\_of 2,186; · activates, inhibits 2,038 · targets 4 · substrate\_of 28,964 · product\_of 28,513 · changes\_ion\_pool 1,029 · driving\_force 61 · reweighted by · the pumps (9.112) · voltage\_gates 9: the potential gates channel reactions · built (9.112): pore reactions → membrane potential, the conductance term, under driving\_force\
gene · 12,819\
protein · 12,718\
protein\_entity · 1,678 complexes, sets\
drug · 259 entry nodes\
allele (v5) · built in v0.5 · HTT CAG expansion\
reaction · 13,686\
metabolite · 8,490, ion pools among them\
membrane potential · 1 node, VM\_c\
Also: changes\_redox\_pool 321, oxidatively\_modifies 34, produces\_oxidant 26, redox\_capacity 19, regulates\_release 89,\
catalyzes\_reverse\_transport 3, clears 23. The encoder derives 4 more relations from these:\
depletes\_substrate, product\_opposes, cosubstrate\_of and coproduct\_of.\
All drawn edges are built (release v0.5 of 15 Dec). In the accent colour below: ruled, not yet built.\
Also decided, not built: one universal clearance node with dose entering by concentration · (item 37k); in the v5 graph, clears edges, enzyme → medication, from queue item 24's sourcing, which is · owed (37k's note of 7 Dec; 9.107 (b)), beside the 23 built from the FDA pharmacogenetic rows (37k's note · of 13 Dec), all removed once the clearance node is built, as long as they are no longer needed; · an endogenous drug seeds on its own compound (item 37m); the drug-target screen's relative affinity line · (item 37i) and the sequesters weight from the carrier's share (item 37j). All registered as amendment · item 37, on 23 Nov and 7 Dec\
Built in release v0.5 (9.151; item 37o): Human-GEM v2.1.1, its SERCA, SPCA and calcium-release reactions folded into · Reactome's and a curated TMCO1 leak node, its ER Ca2+ placed on the store pool (9.75); one H+ node per compartment\
Ruled 24 Dec as a direction (9.118), not built, the build left until after the exam: a receptor-amount node · driven by a slow edge from the receptor's own activity, acting as a product, with edges for DRD2 and the · beta-adrenoceptors alone and no edge by default

A gene perturbation seeds its gene node (−1 for a loss or untyped allele, +1 for a hypermorph); a drug seeds its own node at +1 and reaches its targets through signed `targets` edges, which skip the divisor. That is as built. As decided in item 37 (not built), a drug's seed is split across its targets by occupancy (37h), and a drug the body makes seeds on the compound it already is (37m).

![drug exposure, occupancy and clearance · items 37h to 37m, 40 (1) and 9.107, as decided, not built but for the 23 clears edges in release v0.5; values illustrative](study_sheet_figures/04b_drug_exposure_as_decided.png)

*drug exposure, occupancy and clearance · items 37h to 37m, 40 (1) and 9.107, as decided, not built but for the 23 clears edges in release v0.5; values illustrative*

Items 37h, 37i, 37j, 37k, 37m (23 Nov) and 40 (1) (24 Nov); 37k's note and 9.107 (7 Dec):\
not built, but for the 23 clears edges in release v0.5 (37k's note of 13 Dec). Values are illustrative.\
clears, v5\
(37k; 9.107)\
D · ① drug at C\
② seed split by θ\
T1 · θ = 0.80 · seed 0.68\
T2 · θ = 0.33 · seed 0.28\
T3 · θ = 0.05 · seed 0.04\
Alb · ③ sequesters\
E · clearing enzyme · CL · ④ clearance node · for D · for X\
⑤ is not drawn; ⑥ is the ramp below\
① Concentration, not a dose scale (37k) · C: the unbound concentration at the target's own · site. Labels are not dose-resolved, so a sweep of · concentration gives the readouts (the ramp, ⑥)\
② Occupancy splits the seed (37h) · θ = C/(C + K) per target, from Ki, Kd, IC50 or · EC50 with no Cheng–Prusoff conversion; shares · renormalised to 1 per drug. An unsourced pair · starts at its class median (GtoPdb family × mode); · receptor ligands get none and go to sourcing\
③ Plasma binding sequesters the drug (37j) · Edge weight (1 − fu) × the carrier's share; fu a · constant (\[R 4\]); share class: ion state at the · compartment's in vivo pH, arterial 7.40 in plasma\
④ One universal clearance node (37k) · An edge from each clearing enzyme to the node for · every substrate it clears (D, X), the enzymes being · shared with endogenous metabolism; dispersion form · of hepatic clearance. The v5 build added clears · edges, enzyme → medication, from the 23 FDA · pharmacogenetic rows that give an edge; those of · queue item 24's pass are owed (37k); drawn dashed · E → D; once ④ is built the clears edges are · removed, as long as they are no longer needed\
⑤ Entry nodes (37m), families (37i) · A drug the body makes seeds on its own compound; · an active metabolite is a node formed from the · parent by its enzyme, weighted by relative · occupancy. A family-level mechanism is one class · annotation at reduced weight; sodium: one gate\
⑥ The exposure ramp (item 40 (1)) · rest, not read · full exposure (37h, 37k) · Levels k/N of the full exposure, k = 1 to N, each solved from the previous level's steady state; · each symptom reads its highest logit over the levels. N is set by measured time (40 (7)).\
Ruled 7 Dec (9.107): (a) a clearing enzyme's allele seeded with a medication, in one example, is\
a perturbation of the study and enters the confirmatory loss by default; (b) the clears edges make\
the registered v5 graph the enzymes variant, once queue item 24's Fable pass has expanded the table.\
As built: a drug seeds its own node at +1 and reaches its targets through signed targets edges;\
release v0.5's graph holds the 23 clears edges, enzyme → medication, and no clearance node or drug-to-metabolite edge.

As decided, a drug's seed lands on its targets in proportion to their occupancy at the drug's concentration, plasma carriers sequester part of it, and every clearing enzyme feeds one clearance node through an edge per substrate. None of this is built: today a drug enters at +1 on its own node.

## Architecture

As built, the model is four learned transforms around one linear loop: input weights and relation gains feed the fixed point, a gated expansion reads it out and a noisy-OR head turns it into symptom probabilities. Everything that is not linear acts after the loop or in the head. As decided (decision 9.81 and amendment items 37e, 37f and 37g, registered 23 November 2026, not built): soft saturation, a floor at −1, a headroom per node, the bottleneck and the pH ceiling move inside the loop; the 0.9 gain clamp goes. Item 40 (registered 24 November 2026, not built) solves it at rising exposure levels from rest and reads each symptom at its highest logit over the levels, in place of a noisy-OR over every stable steady state; the search for other steady states, decision 9.138, is deferred.

![encoder, as built · linear_response_encoder.py, root_finder.py and forward_cone_divisor.py on main with decision 9.157; before decision 9.81 and amendment item 37f](study_sheet_figures/05_encoder_as_built.png)

*encoder, as built · linear_response_encoder.py, root_finder.py and forward_cone_divisor.py on main with decision 9.157; before decision 9.81 and amendment item 37f*

As built on main with decision 9.157; what decision 9.81 and item 37f change is in the next diagram\
Fixed structure: no learned parameters, cached per graph or seed\
Signed normalised adjacency S · Each edge: sign × weight ÷ total weight entering its target · Adds depletes\_substrate, product\_opposes (−1), cosubstrate\_of, coproduct\_of · Currency metabolites receive but do not send · in: graph edges · out: S, sparse \[R·N, N\]\
Forward-cone rescale · Per seed: the nodes it can reach; divisors count in-cone edges only · out: total ÷ cone divisor, per adjacency row and seed column\
Limiting-step bottleneck b · Per class: max over routes of the min of w and b(source) ÷ demand · in: seeds, class weights w \[N, Q\] · out: b in \[0, 1\], \[N, B, Q\]\
S, the cone rescale and b\
Per perturbation: learned\
Sustained input u · Seed sign × magnitude × a · positive weight per channel, · re-added every round · out: u \[B, N, C\]\
Relation gains · One per relation and channel: · 0.9·sigmoid if signed, · 0.9·tanh for binds · learns: logits \[R, C\]\
Fixed-point loop, solved by a root-finder (the only place signals travel) · h ← Σ\_r gain\_r · cone rescale · S\_r h + drug edges + u, with no damping · Drug edges: sign × weight × sigmoid(entry gain) × h, no divisor · Each round: share the extracellular pool; unseeded drug and allele nodes held at 0 · Settles when every node has \|F(h) − h\| ≤ 1e-12·\|h\| + 1e-12, F one round · Anderson mixing from rest, ≤ 60 rounds; fallback: plain iteration, ≤ 300; float64 · Backward: implicit differentiation, no per-round graph kept (decision 9.157) · out: h \[N, B, C\], seed columns summed into their perturbation\
Post-loop multipliers (change size, never route) · h × b, the limiting-step bottleneck from the fixed structure · Unsourced: h × exp(−(ΔpH / width)²), ΔpH = −log10(1 + s · proton deviation) · Learns s, and width in 0.7–2.8 (seed 1.5), per compartment; s uncalibrated, ≈ 1 · Sourced optimum (1,137 reactions): a(rest + ΔpH) ÷ a(rest), 1 at rest (9.135) · a(pH) = 1/(1 + 10^(pKa1−pH) + 10^(pH−pKa2)), constants at optimum ± 1.14 (9.200) · Calcium store multiplier and signed log: off by default\
Channel expansion and node gate · field = (h · W) ⊙ sigmoid(node features · G + g) · W widens C propagation channels to D state channels · At seed rows the gate reads structural columns only (seed\_masked) · learns: W \[C, D\], G \[F, D\], g \[D\] · out: field \[B, N, D\]

![encoder, as decided · decision 9.81 and amendment items 37e, 37f, 37g and 40, registered 23 and 24 Nov 2026, not built except the root-finder (decision 9.157, item 42); the search for other steady states is decision 9.138, deferred](study_sheet_figures/05b_encoder_as_decided.png)

*encoder, as decided · decision 9.81 and amendment items 37e, 37f, 37g and 40, registered 23 and 24 Nov 2026, not built except the root-finder (decision 9.157, item 42); the search for other steady states is decision 9.138, deferred*

Decision 9.81, items 37e, 37f, 37g and 40 (23, 24 Nov 2026); built: root-finder, human pH optima\
Fixed structure: no learned parameters\
Signed normalised adjacency S · Edge signs and weights as in the built encoder · The forward-cone rule is withdrawn in the commit that adds saturation (9.157)\
Upward headroom per node (37e) · (maximum − rest) ÷ rest, each gating curve read at −72.6 mV · Sourced where it can be; no ceiling where the measurements give none · The values are placeholder \[P 13\], filled by measurement\
S and the headroom\
Per perturbation: learned\
Sustained input u · Seed sign × magnitude × a · positive weight per channel, · as built · out: u \[B, N, C\]\
Relation gains, unclamped · The 0.9 gain clamp goes (37f) · A learned parameter is clamped · only by its own evidence (37g), · or stays fixed if it has none · Secondary coupling ≤ primary (9.80)\
Steady state at each exposure level, from rest (37f, 40) · Solves the saturating update at rising exposure levels, each warm-started · Inside: soft saturation (Michaelis-Menten or Hill) on the edges whose binding · step saturates (9.167 (1)); K and S0 sourced, not learned · No saturation at integrator nodes (9.167 (2)); floor at −1 for every node · Inside: headroom, sourced per node, else sourced siblings' median, fixed (item 65) · Inside: the limiting-step bottleneck and the pH ceiling (after the loop as built) · pH: sourced optimum's curve, 1 at rest (9.135): human (9.200, built), else another · vertebrate's (not built), else Gaussian at rest, width learned per compartment (S3a) · The root-finder as built (9.157): Anderson mixing, float64, implicit gradients · Settles when no node moves more than 1e-12·\|h\| + 1e-12 in one round (item 42) · Stable: every eigenvalue of the map's Jacobian has real part below 1 (40 (4)) · Other steady states: decision 9.138, deferred to a robustness reading\
The branch from rest · Only states reached from rest · enter a prediction (40) · a fold jump is kept and flagged\
Unclamped iteration, beside it · Same inputs, saturation inside; · gives a reading at each round · its readings are not a prediction (40)\
Channel expansion and node gate · field = (h · W) ⊙ sigmoid(node features · G + g) · not changed by item 37\
Highest logit over the exposure levels · Each symptom's prediction is its highest logit along the ramp (40) · an oscillating level is read at the centre of its cycle

Key: B perturbations, P seeds per perturbation, N nodes, R relations, Q cell classes, C propagation channels (Q × channels per class), D state channels, F node feature columns, M pathway modules, S symptoms. Under `forward_cone` each seed is propagated as its own column with its own divisor; that is exact only because everything inside the loop is linear in the input. That holds as built. Under item 37f (not built) saturation sits inside the loop, and the forward\_cone rule is withdrawn in the commit that puts saturation inside the loop (decision 9.157).

![models/noisy_or_pathway_module_model.py and configs/registered_rules.json on main at f54e3e9](study_sheet_figures/06_noisy_or_head.png)

*models/noisy_or_pathway_module_model.py and configs/registered_rules.json on main at f54e3e9*

Noisy-OR pathway module head and the training objective\
Encoder field · The settled, gated response · at every node · field \[B, N, D\]\
Module supports z · A hard-concrete gate per · module and node (relaxed L0) · learns: log α \[M, N\]\
Module activation a · a = sigmoid(Σ\_n z\_mn · field\_n · r\_m + c\_m), sum pooling over the support · A support nothing reaches reads zero; a few reached nodes read in full · learns: r \[M, D\], c \[M\] · out: a \[B, M\] in \[0, 1\]\
Noisy-OR combination · P(s) = 1 − (1 − leak\_s) · Π\_m (1 − link\_ms · a\_m) · Any one module can explain a symptom on its own · Links and leaks exist for induces and relieves; only induces is fit · learns: links \[2, M, S\], leaks \[2, S\] · out: P \[B, S\]\
Training objective · Positive-unlabelled likelihood, each kept pair counted once: · positive, unlabelled or evidenced negative, with propensity π · Plus 1e-6 × description length: expected active nodes + Σ links · in: P, labels · out: one scalar loss\
Dashed: 9.158 (adopted 30 Nov, not built) drops these supports: modules grow from response profiles\
Decided (items 37f and 40, not built): the head reads each level of a rising exposure; a symptom takes its highest logit\
Decided (9.158, 1 Dec): an attention reads each module; links can be exactly zero; relieves half goes\
Ruled 25 Dec (9.160), not built: a link is a gate times a strength, not a gate alone\
Ruled 25 Dec (9.158), not built: an even statistic for cognitive impairment alone, one extra link per module\
Ruled 24 Dec (9.118) as a direction, not built, the build after the exam: the readout takes three plateau\
families sharing every parameter, acute, adapted and lowered

Two things in the code are worth knowing for the nonlinearity question. The bottleneck b uses no learned parameter and runs under no gradient, so it cannot be fitted. The pH multiplier has learned parameters, but its sensitivity starts at 1 and `calibrate_ph_sensitivity` is never called, so against deviations of order 1e-11 the weight of every node stays at 1 with a negligible gradient: the Gaussian is centred at rest, and a reaction with sourced ionisation constants takes its enzyme’s curve divided by the curve’s value at rest (9.135, ruled 29 December 2026; 9.200), which is 1 at rest as well.

### Robustness and exploratory arms

![robustness and exploratory arms, as built · registered_rules.json, run_main_model_batch.py, models/edge_gates.py on main; before decision 9.122](study_sheet_figures/07_robustness_arms.png)

*robustness and exploratory arms, as built · registered_rules.json, run_main_model_batch.py, models/edge_gates.py on main; before decision 9.122*

As built: registered\_rules.json and run\_main\_model\_batch.py on main, before 9.122\
Tested model: linear-response encoder and noisy-OR head (tested\_models)\
swap the encoder\
add edge gates\
Message-passing encoder · robustness model (robustness\_models), decision 9.77 · one repeated layer, diagonal plus rank 2 per relation, · repeated to a fixed point (amendment items 7, 8) · sees cell classes only as node descriptors · reported with intervals, outside the tested family; · a disagreement is reported and cannot withdraw · the tested model's result\
Edge-gate arms (decisions 9.57, 9.62) · exploratory: prior strength 1; the registered model is 0 · a presence gate per evidenced edge, prior · π\_e = p, the probability of its evidence tier · hard-concrete samples while training, KL to π\_e; · open when q ≥ ½, then 8 epochs on the gates alone · control: the priors permuted within each relation · no gate on the membrane-potential or ion-pool layers

![robustness, exploratory and ablation arms, as decided · decision 9.122 ruled 8 Nov 2026, not built: one categorical gate per contested pair; decision 9.181 ruled 24 Dec 2026, not built: frozen-encoder arms, an ablation beside the result; decision 9.110 ruled 25 Dec 2026, not built: the loss-gain asymmetry as a robustness reading](study_sheet_figures/07b_robustness_arms_as_decided.png)

*robustness, exploratory and ablation arms, as decided · decision 9.122 ruled 8 Nov 2026, not built: one categorical gate per contested pair; decision 9.181 ruled 24 Dec 2026, not built: frozen-encoder arms, an ablation beside the result; decision 9.110 ruled 25 Dec 2026, not built: the loss-gain asymmetry as a robustness reading*

9.122 ruled 8 Nov, not built; item 37i (23 Nov) puts per-drug gates in the registered model with its gates\
9.181 ruled 24 Dec, not built; 9.110 ruled 25 Dec, not built\
Tested model: linear-response encoder and noisy-OR head (tested\_models)\
swap the encoder\
add edge gates\
Message-passing encoder · robustness model (robustness\_models), decision 9.77 · one repeated layer, diagonal plus rank 2 per relation, · repeated to a fixed point (amendment items 7, 8) · sees cell classes only as node descriptors · reported with intervals, outside the tested family; · a disagreement is reported and cannot withdraw · the tested model's result\
Edge-gate arms (decisions 9.57, 9.62, 9.122) · exploratory: prior strength 1; the registered model is 0 · a presence gate per evidenced edge, prior · π\_e = p, the probability of its evidence tier · a contested pair: one categorical gate, at most · one claim open or none, one choice for all classes · hard-concrete samples while training, KL to π\_e; · open when q ≥ ½, then 8 epochs on the gates alone · control: the priors permuted within each relation · no gate on the membrane-potential or ion-pool layers\
freeze the encoder\
add a two-slope map\
Frozen-encoder arms (decision 9.181) · ruled 24 Dec, not built: an ablation beside the result, · not a null the model must beat; it spends no alpha · the encoder and the module attention are frozen; · a second ablation arm, to be registered with it; · what it freezes is not ruled · both use the same five seeds, paired with the trained fits · the frozen arm is also run on the rewired graph, · as its floor\
Loss-gain asymmetry (decision 9.110) · ruled 25 Dec, not built: stays out of the tested model, · read as a robustness reading · by the thread's reply, not the card: the reading is · option (2), a pointwise map on each node's own state · inside the loop, one slope for a rise, one for a fall

Neither the message-passing arm nor the edge-gate arms can change the confirmatory verdict: the message-passing reading is reported beside it, and the edge-gate arms are not part of the registered model. Two more arms are ruled and not built: the frozen-encoder arms (decision 9.181, ruled 24 December 2026) are read as an ablation beside the result, not as a null the model must beat, and the loss-gain asymmetry (decision 9.110, ruled 25 December 2026) stays out of the tested model and is read as a robustness reading.

### How the propagation works

The block diagram above names the transforms; this one shows what they do to a signal. A knockout enters at one node, and every edge passes a signed share of its source to its target, over and over, until the whole field stops moving. This is the built encoder; what decision 9.81 and item 37f change is at the foot of the diagram.

![linear_response_encoder.py, root_finder.py and forward_cone_divisor.py on main; the toy graph and the convergence curve are illustrative, not measured](study_sheet_figures/08_propagation.png)

*linear_response_encoder.py, root_finder.py and forward_cone_divisor.py on main; the toy graph and the convergence curve are illustrative, not measured*

A knockout travels through reaction nodes as signed shares\
Toy subgraph; each number is that edge's share of its destination's in-weight\
seed −1\
GENE\
deleted\
ENZYME\
protein falls\
R\
reaction: flux falls\
P\
product falls\
S\
substrate rises\
ISO\
an isozyme,\
resting\
R2\
another producer of P, resting\
R0\
makes S, resting\
encodes · catalyzed\_by · +1 · 0.33 · product\_of · +1 · 0.50 · substrate\_of +1 · 0.33 · depletes\_substrate −1 · 0.50 · catalyzed\_by · 0.33 · product\_of · 0.50 · 0.50\
Dashed: resting inputs. They move nothing, but they hold a share of their target, so they dilute the change;\
under forward\_cone, inputs the seed cannot reach leave the divisor and the moved inputs' shares grow.\
Why the graph needs reaction nodes\
An enzyme acts on a reaction, not on a metabolite: the reaction node joins its catalysts, substrates and products.\
Isozymes become partial redundancy: losing one of k catalysts removes 1/k of the reaction's catalytic input.\
One flux change moves its products one way and its substrates the other, through depletes\_substrate (−1).\
A direct enzyme-to-metabolite edge carries one sign, so it could not lower the product and raise the substrate.\
From the module docstring of linear\_response\_encoder.py;\
Human-GEM and Reactome reactions are nodes, 13,803 on the v5 drug graph of 5 Nov 2026.\
Every round, all at once, until nothing moves\
h ← signed shares × gains × h + u, with no damping\
u is re-added every round: the gene stays deleted, so the push never lets go.\
Gains are capped at 0.9 and each row of shares sums to at most 1, so the map contracts to one fixed point;\
a root-finder finds it from rest, stopping when one round moves no node by more than 1e-12·\|h\| + 1e-12.\
size of the change at P (illustrative) · round · settles\
Only then is the settled value scaled\
× b, the weakest expression step on the route · × P's own pH weight in its compartment\
Each multiplies P's own number, so neither can change where the signal went.\
Decided (9.81, items 37f and 40), registered 23 and 24 Nov 2026, not built: the 0.9 cap goes, and the root-finder · solves at each level of a rising exposure, not once at full exposure; a symptom takes its highest logit; · b and the pH weight move inside the loop; the forward\_cone rule is withdrawn with saturation (9.157)

The resting input is the part worth dwelling on. Under the old `total_in_degree` divisor it still took its share, so an input that never moves diluted the one that did. `forward_cone` counts only the edges the seed can reach, which is decision 9.16 and what PR #8 landed on 22 October.

### How the modules work

A module is a set of nodes the fit chooses, through a gate per node pushed toward zero, so most nodes end up in no module. Nothing anchors a module to a known pathway: the 16 curated pathway modules in `docs/curated_pathway_modules.csv` are a comparison table, not the model's starting point. As decided (9.158, adopted 30 November 2026, not built), the gates go: each epoch a module grows from a seed through connected nodes whose responses across the training perturbations match it, so membership has no parameter of its own.

![noisy_or_pathway_module_model.py on main, --num-modules default 8; sufficiency from docs/records/2026-10/physiological_adherence_review.md section 13](study_sheet_figures/09_modules.png)

*noisy_or_pathway_module_model.py on main, --num-modules default 8; sufficiency from docs/records/2026-10/physiological_adherence_review.md section 13*

A module is a learned set of nodes, not a pathway from a database\
As built: 8 modules by default (--num-modules); under 9.158 their number is not fixed.\
Settled field\
Modules\
Symptoms\
49,834 nodes (v5, 5 Nov)\
most in no module\
support z: an L0 gate per node\
link\
P(symptom) = 1 − (1 − leak)·Π(1 − link·a): any one module can explain it alone.\
On the slice pilot of 7 Oct 2026 (pre-v4 graph, history under 9.103) none did; on v5 it is unmeasured.\
Built 20 Nov: drug and allele nodes are never module support; their gates are held at 0

![modules, as decided · decision 9.158, adopted 30 Nov 2026 in place of 9.119's option 2, not built; pruning dropped 4 Dec 2026 (9.161 (h)); the profile, the seeds and the stopping rule ruled 25 Dec 2026; the matching still proposed, m not set](study_sheet_figures/09b_modules_as_decided.png)

*modules, as decided · decision 9.158, adopted 30 Nov 2026 in place of 9.119's option 2, not built; pruning dropped 4 Dec 2026 (9.161 (h)); the profile, the seeds and the stopping rule ruled 25 Dec 2026; the matching still proposed, m not set*

Adopted 30 Nov 2026, replacing 9.119’s seed gates; ruled further 1, 2, 4 and 25 Dec; not built. Each epoch runs top to bottom\
Node profiles: each node’s response h across the training perturbations · From responses only, not descriptors (7); over training rows only (4) · Formed from the settled response, before the channel expansion and before the output gate (20) · A drug’s columns: the states behind its winning symptom logits, weighted (5) · Smoothed by a moving average across epochs (1); no gradient runs through them (5)\
Growth: from each seed, add the most similar connected node, one at a time (9) · Absolute similarity; profiles flipped to agree in sign (8); a module’s own sign kept from its match (9.159) · Stops at the floor s² ≥ 1 − N^(−2/n), n profile columns (10); shared factors removed first (9.161 (g)) · Modules may share nodes and may be one node; their number is not fixed (9) · Seeds at similarity maxima (22): local maxima of a node’s average absolute similarity to its connected neighbours\
Proposed: match each module to last epoch’s · No pruning (dropped 4 Dec, 9.161 (h)): the modules are what growth leaves · Costs: members and open links (11, 16); an open link ln(K S) plus the activation price (9.160 (19)) · plus 9.160 (7)’s remainder for its strength (kept 25 Dec): Jeffreys’ prior with a bound, not smoothed across epochs · A matched module keeps its links and its query\
Each module’s value: an attention over its reached members (18, 19) · Members read through a pointwise layer per node type, no bias (14), and flipped as in (8) (17) · Query of two numbers: one on \|v\| over its type’s RMS (9.159 (18)); one on a learned key per node type, · read from the signed state before the flip (9.159) · Reached: \|h\| exceeds 1e-10, kept with a float64 solve (9.157); none reached reads 0 (3) · Reported per drug: each member’s share of the weight (17). Replaces the five-statistic menu (2)\
Head: module activation, then the noisy-OR links to symptoms · Per module, a scale and a bias (14); each link a gate times a strength, not a gate alone (9.160, 25 Dec); · the gate can be exactly zero (16), started half open (9.159) · Even statistic, for cognitive impairment alone (23): one extra link per module for that symptom, priced by (11); · the members’ spread is left out · Its form is proposed, not ruled: the head reads the absolute value of a module’s output beside its signed value · P(symptom) = 1 − (1 − leak)·Π(1 − link·a); induces only, the relieves links and leaks removed (15)\
Training stops once performance and membership have both settled for X epochs (12) · Stable: the agreement between consecutive epochs’ modules against a null, the random-groups control twice (21) · X is the smoothing span of the profiles’ moving average, so choosing m sets X (21) · Kept: the best validation epoch inside the stable window, with the earlier best epoch reported beside it (21) · A fold that reaches no stable window inside the epoch budget is reported as unsettled (21) · Not set: m, the weight of the moving average (1); how far above the null the agreement must stand\
Blue dashed: ruled in 9.158 to 9.160 (adopted 30 Nov; ruled 1, 2, 4 and 25 Dec), not built. Grey dotted: proposed, not ruled.\
The as-built module diagram above has one L0 gate per module and node; 9.158 replaces 9.119’s seed gates.\
Proposed, not ruled: each fitted module is reported with whether it holds a path from an input to its own signal.\
Ruled 20 Nov, not built: drug and allele nodes are never seeds or members of a module\
Ruled 22 Nov (9.150), not built: a node fewer than two training perturbations can reach is never a seed or member\
Ruled 2 Dec (9.160), not built: each link is reported open, closed or not determinable from these labels\
Ruled 25 Dec (9.160), not built: not determinable is judged by 9.160 (17)’s floor in its tighter form, against a refit of the\
symptom’s other links and its leak; the cut-off is 0.05; the counts under the other form and at 0.25 are reported beside it\
Ruled 25 Dec (9.160), not built: the nosology is built from the determinate links only, the undeterminable set reported beside it\
Ruled 25 Dec (9.160), not built: P for a link is counted in the information form, n\_yes·n\_no/n, not as the smaller label count\
Ruled 25 Dec (9.160), not built: a link’s evidence is the fraction of the module’s members that carry evidence for that symptom\
Not ruled: which sources supply a link’s evidence.

![how a module grows · 9.158 rulings 8 to 10, as decided, not built; values illustrative](study_sheet_figures/09c_module_growth_as_decided.png)

*how a module grows · 9.158 rulings 8 to 10, as decided, not built; values illustrative*

As decided (9.158, rulings 8 to 10), not built. A worked example on 12 nodes; values illustrative, not measured\
A\
B\
C, flipped\
D\
E\
F\
G\
H\
I\
J\
K\
L\
module 1\
module 2\
module 3\
Module 1, from seed A · Floor: \|s\| ≥ 0.65, taking N = 49,834 (v5 nodes, 5 Nov) · and n = 40 profile columns, both illustrative · step · node · \|s\| · result · 1 · B · 0.91 · joins · 2 · C · 0.84 · joins, flipped (s = −0.84) · 3 · D · 0.77 · joins · 4 · G · 0.66 · joins · 5 · E · 0.31 · below the floor: stops · \|s\|: absolute cosine to the module centroid, · recomputed after each join · Each module grows on its own (9)\
Module 2, from seed H: I 0.86, J 0.80, G 0.70, then nothing clears the floor. G sits in both modules (9). · Module 3, seed K alone: its only neighbour, L, scores 0.41, under the floor. A one-node module is allowed (9); · it stays, since the pruning was dropped on 4 December 2026 (9.161 (h)). · F would score 0.88 with module 1 but is never a candidate: its only path to the module runs through E. · C runs opposite to the module, so its profile is flipped to agree in sign before it enters the centroid (8). · Floor (10): a node joins while the bits saved, (n/2)·log2(1/(1 − s²)), reach the bits naming it costs, log2 N, · so s² ≥ 1 − N^(−2/n). Columns sharing common factors have them removed first (9.161 (g), 4 December 2026). · Never seeds or members: drug and allele nodes (20 Nov); nodes fewer than two training perturbations reach (9.150). · Seeds (22, 25 Dec): at similarity maxima, the local maxima of a node’s average absolute similarity to its connected neighbours. · Every member touches the module, so a module stays connected, as a pathway is; a node like E blocks growth past it. · As built, modules are not grown: each module has a gate on every node (the as-built module diagram above).\
seed · member · below the floor, not joined · not in a module

Under 9.158 each module grows on its own: from its seed it takes the most similar connected node, one at a time, until the description-length floor stops it, so a module stays connected, may share nodes with another and may be a single node.

![planted checks · 9.158 (2), (16), (18), 9.159, 9.160, 9.161 and item 40 (7); synthetic worlds only](study_sheet_figures/09d_planted_checks.png)

*planted checks · 9.158 (2), (16), (18), 9.159, 9.160, 9.161 and item 40 (7); synthetic worlds only*

Graph, fields, modules and labels are all synthetic, so what was planted is known\
How a world is built: build\_world in experiments/run\_planted\_module\_readout\_test.py\
1\. A signed graph · Watts–Strogatz ring, 600 nodes · 6 neighbours each, 5% rewired · 30% of edges inhibitory (−) · 4 node types, one per node\
2\. Perturbation fields · Each: 3 signed sources, u · h = Σ (gA)ᵗ u for t = 0 to 5 · 0 beyond 5 hops: not reached · x = sign(h) log(1 + \|h\|/s)\
3\. Planted modules · 12 members grown along edges · from a seed, at random · ≥ 2 members of types 0 and 1 · z: a function of the members\
4\. Planted labels · Activation a = sigmoid(4 (z − q75) / sd), q75 and sd over the perturbations that reach the module · P(yes) = 1 − (1 − leak) Π (1 − link · a), leak 0.05; each label is drawn yes or no from it · 1 Dec: every link 0.9, and a × reach. Rerun: links 0.9 or 0.3 (9.159 (2)), no reach step (9.160 (11))\
the head is fitted to these labels\
What each check asks of the head\
Readout test · 30 Nov · 9.158 (2) · Can a module's pooled value · recover its planted z? · 8 kinds of z: the menu's 5 · statistics and 3 by node type · Run; history since 9.158 (19) · replaced the menu\
Check A: links · 9.158 (16) · 9.159 · 9.160 · Are the open links the · planted ones? · Hard-concrete links; the rerun · adds 9.160's prices as arms · 1 Dec: run, did not settle it · (9.159); rerun 2–3 Dec, read 3 Dec\
Check B: attention · 9.158 (18) · 9.159 · Does the attention over the · members recover z? · Rerun: z planted on unflipped · and on flipped responses · 1 Dec: run, did not settle it · (9.159); rerun 2–3 Dec, read 3 Dec\
Dynamics check, item 40 (7): its planted half built and run. Growth check, 9.161: built and run\
Ramp pilot on a small planted network · Run 27 Nov; the timing half is not yet run (v5 rebuilt 14 Dec) · It holds one branch of a bistable switch and one oscillating loop, and asks whether the exposure ramp, · the fold jump and the oscillation rule behave as written. · It needs a network of its own: build\_world's fields are a finite linear sum and cannot switch or oscillate.\
Growth check (9.161): does 9.158's rule find the modules? · World 1: members share a driver, each with its own sign; tests the flip (8), overlap (9) and floor (10). · World 2: modules coupled more tightly inside, so members co-move by propagation, beside an uncoupled copy. · Run and rerun 3 Dec. Arms: seeds, the floor's n, min-to-members (pre-confirmatory only, (i)); pruning dropped (h). · Ruled 25 Dec (9.161), not built: the one admission rule is chosen on the planted worlds, the centroid rule (9) the default; · the no\_decrease guard is dropped from (g)’s adaptive removal; the stability resamples are drawn without replacement; · what (g)’s ratio R is measured against is settled first, then the World 2 arms; the composed reading is built as an arm; · kept: the 1.25 threshold, its dead band a named limit, and (g) as ruled; precision is taken over recovery throughout.\
Churn: each module is read with 0, 20 or 40% of its members swapped each epoch for neighbours outside it;\
module k stays module k, which assumes that the matching across epochs proposed under 9.158 works.\
The head checks take modules as given, grown at random; only the growth check tests 9.158's rule.\
A result says what an arm recovers in these worlds, not what it does on v5.

The planted checks test the head on synthetic worlds where each module's function and each link are known. They take the modules as given, so the growth rule above gets a planted check of its own, decided as 9.161 and built and run on 3 December 2026, and the dynamics pilot of item 40 (7) needs a network that can switch and oscillate, which these worlds cannot.

This is where the nosology would come from, and also where the clearest negative result sits. Modules overlap, so two symptoms become related when one module explains both. But the sufficiency test found the own-ablation interval excluding zero in 0 of 62 symptom-module rows, so no module yet explains any symptom on its own, which is the premise of the noisy-OR form failing on its own terms. Every symptom is also a monotone function of the same 8 activations, so untrained symptoms rank the perturbations identically, at correlation 1.000000.

### What a module is, biologically

Two different things go by the name, and keeping them apart matters. The **curated** modules are sixteen hand-built pathways used as a yardstick. The **learned** modules are the eight gates the model fits, which is what the nosology would be read from.

The curated set shows what an interpretable module looks like: a metabolic or transmitter route where a gene disorder and a drug act on the same chemistry. The monogenic and drug anchors are what make it a bridge rather than a gene list.

![docs/curated_pathway_modules.csv on main; groupings are mine, the modules and their anchors are the file's](study_sheet_figures/10_curated_modules.png)

*docs/curated_pathway_modules.csv on main; groupings are mine, the modules and their anchors are the file's*

The learned ones are a different story, and this is the part worth knowing before building anything on module interpretation. Across ten development pilots, 400 supports were analysed by a naming rule that asks what a support is made of.

![docs/generated/module_names.md, generated by experiments/measure_module_name_availability.py; ten development pilot runs, which the document does not tie to a graph build](study_sheet_figures/11_learned_module_names.png)

*docs/generated/module_names.md, generated by experiments/measure_module_name_availability.py; ten development pilot runs, which the document does not tie to a graph build*

What the learned modules actually came out as\
400 module supports over ten development pilot runs, 40 each; monogenic slice, pre-v4 graphs, 9 Oct 2026\
Can the support be named from biology?\
Does anything switch it on?\
The two sets do not overlap.\
All 8 biologically named supports are inert: each varies by 0.021 or less, seven of them by exactly 0.000.\
Named ones were sterol/lysosomal lipid (1), urea cycle (2) and heme/porphyrin (5) — cofactor and clearance routes,\
never a transmitter module. 335 of 400 have a link profile indistinguishable from the other modules in their run.

So the honest answer to "what is each module" is that, on the pilots, almost none of them is anything yet. 314 of 400 supports are mixed, with no subsystem holding even a quarter of them. Eight take a curated module's name, and every one of those eight is inert: its activation varies by 0.021 or less across the held-out perturbations, seven of them by exactly 0.000. A module that never changes cannot explain a symptom, so nothing yet occupies the overlap the nosology needs, where a module is both nameable and responsive.

Three caveats on reading that. These are development pilots, and `docs/generated/module_names.md` does not say which graph build they ran on, so under decision 9.82 they are history rather than evidence about the current graph. The naming rule is strict by design, and "mixed support" is a real result rather than a failure to label. And each run had 8 modules, the current default, over 5 folds: 40 supports a run.

### Where the parameters are

Counting the defaults makes the model's shape plain: the physiology is almost parameter-free and the head is almost all of the budget.

![counts derived from the argument defaults in experiments/run_main_model.py and the shapes in models/; not read off a trained run](study_sheet_figures/12_parameter_count_as_built.png)

*counts derived from the argument defaults in experiments/run_main_model.py and the shapes in models/; not read off a trained run*

The registered linear-response model at its defaults, counted from the shapes, not off a trained run\
N 49,834 (v5 drug graph, 5 Nov) · R 28 · C 17 · D 32 · M 8 · S 39 · F 162\
R = 24 graph relations + 4 derived; F = 138 descriptors + 24 structural columns, read from the code\
Learned\
count, log scale\
Module supports z\
M × N = 8 × 49,834\
Node gate G, g\
F × D + D = 162 × 32 + 32\
Links and leaks\
2MS + 2S; the relieves half is never fit\
Channel expansion W\
C × D = 17 × 32\
Relation gains\
R × C = 28 × 17\
Module readout r, c\
M × D + M = 8 × 32 + 8\
Entry gains\
1 entry relation (targets) × C\
Input weights\
C = 17, positive\
Also learned, not counted: pH sensitivity and width, 2 per compartment with a proton node\
Fixed, and deliberately so\
Signed adjacency S and forward-cone divisors: from the graph · Bottleneck b: no gradient reaches it · π₀: set from each cell's labelled share; the propensity slope is off by default · No damping, gain cap 0.9; a root-finder settles every node within 1e-12·\|h\| + 1e-12 (9.157)\
The operator carries 476 numbers: one gain per relation per channel, shared by every edge of that relation.\
Per-node, per-edge and per-relation rates are all unidentifiable at a fixed point, so none is learned.\
As decided (9.158, not built): the supports go; the chart after the next paragraph counts the model as decided\
Decided (items 37f, 37g, 65; not built): the gain cap goes; headroom is sourced per node, else the\
sourced siblings' median, fixed (item 65); affinities are learned inside clamps

Two things follow. The operator's 476 gains (28 relations × 17 channels) are each shared by every edge of their relation, which is the "one global ratio" problem of the adherence review: one elasticity per relation cannot raise one metabolite and lower another through the same relation pair. The module supports are per-node parameters, and 9.135’s pH centres, built on 29 December 2026, are per-node values set from sources rather than learned (9.200); the edge gates of 9.57 are per-edge ones. The design rule that once ruled out every per-node parameter was withdrawn on 7 December 2026 (9.135). The held-out split is over perturbations rather than nodes, so a node's gate is still trained by every other perturbation that reaches it; the owner, withdrawing the rule, said that "proteins get trained by more perturbations than just the gene associated with it". Under 9.158 (adopted 30 November 2026, not built) the supports go; 9.135's pH centres are per-node values, fixed from sources and not learned (9.200).

![parameters, as decided · 9.158 (6) to (19), ruled 30 Nov and 1 Dec 2026, the rulings of 25 Dec 2026 on 9.158 and 9.160, and items 37f to 37h, registered 23 Nov; not built; counted from the shapes at 8 modules on the sizes of the as-built chart](study_sheet_figures/12a_parameter_count_as_decided.png)

*parameters, as decided · 9.158 (6) to (19), ruled 30 Nov and 1 Dec 2026, the rulings of 25 Dec 2026 on 9.158 and 9.160, and items 37f to 37h, registered 23 Nov; not built; counted from the shapes at 8 modules on the sizes of the as-built chart*

Once every ruled decision is built; counted from the shapes, at 8 modules\
Same sizes and log scale as the as-built chart: N 49,834 (v5) · 8 node types · C 17 · D 32 · S 39\
Rulings: 9.158 (6) to (19), 30 Nov and 1 Dec; 9.158 and 9.160, 25 Dec; items 37f to 37h, 23 Nov.\
Not built, but for 37f's root-finder (9.157).\
Learned\
count, log scale\
0 (398,672 as built) · Module supports z · gone: modules grow from profiles (9.158)\
Node gate G, g\
F × D + D = 162 × 32 + 32, unchanged\
Links and leaks\
2K(S + 1) + S = 2 × 8 × 40 + 39; no relieves half\
Channel expansion W\
C × D = 17 × 32, unchanged\
Module attention, readout\
8 types × (32 + 32) + 8 × 4 (14, 18)\
Relation gains\
R × C = 28 × 17; the 0.9 cap goes (37f)\
Headrooms, affinity fallbacks\
at most 22 + 45; the class count is open\
Entry gains\
1 entry relation (targets) × C\
Input weights\
C = 17, positive\
Each further module adds 84: a two-number query, a scale, a bias and 40 two-number links; their number is not fixed (9)\
Ruled 25 Dec, not built: a link is a gate times a strength (9.160); one extra link per module, for cognitive impairment alone (9.158)\
The strength is counted as one more learned number a link, as 9.159 (17) defines that arm;\
9.158 (16)'s form is still to be reconciled with it\
No pH parameter is learned per protein (9.200): a sourced optimum sets two fixed ionisation constants,\
and a protein without one keeps the Gaussian, whose width is learned per compartment\
The node gate is now the largest block. (11) charges only the links whose gate is open (16).\
Assumes the pointwise layer reads the 32-wide node state. The as-built chart still counts on the graph of 5 Nov.\
9.170 (ruled 9 and 25 Dec, not built): an edge parameter of the physiology graph is learned only where a source bounds it\
and its support, taken once over all training perturbations and not per fold, scaled by that bound's width, stays at least X once\
the other members' and the edge gates' changes are projected out (X open). The readout head is outside it.\
It tests 37g's, 37h's and 37j's learned values and removes none automatically: a failure comes back to the owner as a finding.\
9.167's saturation constants stay sourced and unlearned; one sourced only as a range is a candidate like any other.

As decided, the supports go and the head's module part, the attention and the links, comes to 1,223 at 8 modules, with 84 more for each further module; the node gate's 5,216 becomes the largest block, and the total is about 7,560 against 405,908 as built. The count takes in two rulings of 25 December 2026, neither built: a link is a gate times a strength (decision 9.160), counted here as two learned numbers a link, and each module has one extra link, for cognitive impairment alone (decision 9.158).

![effective parameters, as built with the decided changes in its key · counted from the code on main at e170c31f and the v5 graph of 5 Nov 2026; no fitted model; methods from the Fable pass of 17 Nov 2026](study_sheet_figures/12b_effective_parameters.png)

*effective parameters, as built with the decided changes in its key · counted from the code on main at e170c31f and the v5 graph of 5 Nov 2026; no fitted model; methods from the Fable pass of 17 Nov 2026*

Counted from the code at main e170c31f on the v5 graph of 5 Nov 2026, with no fit\
No fitted model exists yet, so each count that needs one is an empty slot\
Upper bounds on the identifiable dimension · today, no fit needed\
count, log scale\
Nominal count · every learned number; the trivial bound\
Structurally reduced · less what nothing can identify, below\
Prediction-space bound · 8 modules × 2,447 perturbations + 351\
not run yet: exploration-queue item 1 · Measured sensitivity rank · no fit needed: 2,447 encoder passes\
What the structural reduction removes, counted from the code\
never read by the likelihood: the head’s relieves half (relation\_index is always 0) · exact symmetries: 32 expansion–readout rescalings, 2 input-weight rescalings · module-support gates on the 7,445 nodes no perturbation reached on v5 of 5 Nov · (7 Nov count, not reproduced), 8 × 7,445\
Needs a fit · empty until one exists, and not comparable with the bounds\
Expected open gates · description length: the count · the model selection charges · start value, not a result: · (Louizos et al. 2018, eq. 12)\
Learning coefficient 2λ · predictive complexity, valid · for singular models like this · estimated by SGLD at a fitted · point (Lau et al. 2025) · empty: no fitted model yet\
MacKay’s γ, for contrast · assumes a regular model and · a Gaussian posterior; it breaks · down below N/k of 3, and N/k · is 0.23 here (MacKay 1992) · zero eigenvalues on symmetries\
Not used, and why\
DIC’s p\_D: not defined for singular models and can be negative (Vehtari et al. 2017) · Fisher effective dimension (Abbas et al. 2021): its large-sample limit is the rank above · Moody’s p\_eff: the same regular, second-order setting as MacKay’s γ · WAIC and PSIS-LOO: valid here, but need a posterior; the left-out unit would be a perturbation\
The bounds and the fitted counts answer different questions: an open gate can be unidentifiable,\
and 2λ can lie far below the identifiable dimension, so they are never compared or averaged.\
Decided, not built: 9.158 drops the supports and the relieves half (1 Dec); registered 23 Nov as\
items 37f, 37g and 37h: learned affinities (45, or 2–3 per family, open), a fallback of ≤ 22, no gain cap\
Built 20 Nov, not counted above: gates on 261 drug and allele nodes held at 0, removing 8 × 261 = 2,088\
Built 24 Nov (9.150, item 39): reach below 2 excludes 8,791 nodes (7,882 unreached),\
v5 rebuild of 12 Nov, fold 0, 22 Nov

The labels reach the encoder only through the module activations, so whatever the parameter values, the predictions can move in at most 19,927 independent directions of the 405,908 nominal parameters. The two counts a fit would give, the open gates and the learning coefficient, wait on a trained run, and they answer a different question from the bounds. The nominal count predates the reach rule switched on 24 November 2026 (decision 9.150, amendment item 39), which holds at 0 the supports of nodes fewer than two training seeds can reach (8 × 8,791 on the v5 training rows of fold 0); the bound of 19,927 does not depend on it, and the nominal count is recounted at the next measurement. Under 9.158 (adopted 30 November 2026, not built) the 398,672 support gates go and the number of modules is no longer fixed, so the nominal count and the bound are both recounted once it is built. Under its rulings of 1 December 2026 a module then costs a query of two numbers, a scale and a bias plus its open links, and the relieves half goes, which is the one part of 9.158 that is built: the head lost one link per module per symptom and one leak per symptom on 26 December 2026, so the nominal count falls by that much and is recounted at the next measurement as above. Under the rulings of 25 December 2026 (9.160 and 9.158, not built) each link is a gate times a strength, and each module has one extra link, for cognitive impairment alone.

### What each quantity means

Read top to bottom, this is the diagrams' data flow. Shapes use the key above; "arbitrary units" means the scale is set by the input magnitude and the learned weights, so only sign and ratios carry meaning. The table describes the built encoder. Under item 37f (not built) the gains lose their 0.9 cap, and b and the pH weight act inside the loop. Under 9.158 (adopted 30 November 2026, not built) z is no longer learned: modules grow each epoch from response profiles, a is read by an attention over the members a perturbation reaches, with a query of two numbers per module (ruled 1 December 2026 in place of a learned mix of five statistics), each link can be exactly zero, and the description length counts members and open links; of these, only the removal of the relieves links and leaks is built, on 26 December 2026.

| Quantity | Meaning | In biological terms | Range or units |
| --- | --- | --- | --- |
| **Inputs** |  |  |  |
| seed index \[B, P\] | The graph nodes a perturbation acts on: a gene's node, or a drug's entry node | The molecule the intervention touches directly: the gene whose dosage a variant changes, or the receptors and enzymes a drug binds | node ids; −1 pads |
| sign and magnitude \[B, P, 2\] | Direction of the change at each seed (+1 gain, −1 loss) and its size | Loss or gain of function and its degree: a deletion against a duplication, an antagonist against an agonist. Most drugs enter at 1, the same size as a complete knockout or full activation, whatever their dose or occupancy | sign ±1; magnitude ≥ 0 |
| graph edges | Directed links with a biological sign and a weight (a conductance share for item 13's edges, else 1) | A known mechanism: a transcription factor regulating a gene, a kinase activating a protein, an enzyme catalysing a reaction, a reaction consuming or producing a metabolite, a receptor coupling to a G protein, a channel conducting ions | sign −1, 0, +1 |
| class weights w \[N, Q\] | Expression of each node in each cell class | How much each cell type (excitatory neurons, astrocytes, locus coeruleus, pineal and the rest) expresses a gene, from HPA, GTEx and the Siletti atlas | \[0, 1\] |
| node features \[N, F\] | Node kind and descriptors; they enter only the output gate, never the propagation | What a node is (gene, protein, metabolite, reaction, ion pool); no biology enters the propagation through it | mixed |
| **Fixed structure** |  |  |  |
| S \[R·N, N\] | Signed share of a target's total incoming weight that each edge carries | How much of a molecule's turnover one mechanism accounts for. A metabolite made by five reactions and used by one rises when production rises; losing one of k isozymes removes 1/k of a reaction's catalysis (partial redundancy) | each row's absolute values sum to ≤ 1 |
| cone rescale | How much larger an edge's share becomes when only edges the seed can reach count in the divisor | Inputs the perturbation never moves sit at their resting level, so they do not dilute the change arriving from the moved ones. Whether resting inputs should dilute it is the 9.16 modelling choice, not an established fact | ≥ 1 |
| b \[N, B, Q\] | Expression level of the weakest step on the best route from the seeds to a node, in one class: a throughput ceiling | The rate-limiting step: a cell type that barely expresses one enzyme or transporter on the route cannot carry the change past it, however well it expresses the rest | \[0, 1\] |
| **Encoder** |  |  |  |
| u \[B, N, C\] | The sustained push applied at each seeded node, held for the whole run; zero elsewhere | A chronic exposure: a lifelong change in gene dosage, or steady drug occupancy at a maintenance dose | arbitrary units |
| gain\_r \[R, C\] | Fraction of a source's change that relation r passes to its target; under the metabolic control reading, an elasticity times a flux share | How sensitive a target is to its input through one kind of mechanism, such as how much a reaction rate moves per change in its substrate. Every edge of one type shares it, though real sensitivities differ edge by edge | (0, 0.9); binds (−0.9, 0.9) |
| entry gain | Strength of a drug's mechanism edge, per channel | How strongly drug engagement changes target activity, per mechanism type (inhibition, agonism and so on). Shared across drugs, so it is not any one drug's potency or affinity | (0, 1) |
| h \[N, B, C\] | Steady-state deviation of each node from its unperturbed state; the unperturbed field is 0, so this is the difference field | The new steady state against baseline: dopamine up, a transcript down, the membrane depolarised. It contains no receptor adaptation, and its size is not calibrated to any measured concentration | arbitrary units; sign = up or down |
| channels C = Q × per-class | Parallel copies of the propagation, one group per cell class, each with its own gains | The same perturbation followed separately in each cell type, with extracellular metabolites shared so a transmitter one cell type releases reaches the others | count |
| w\_pH \[N, B, C\] | A node’s activity relative to rest, given the pH shift in its compartment | An enzyme's pH-activity curve: reactions in an acidified or alkalinised compartment, such as the lysosome, slow down. It sits at ≈ 1 for every node, the proton deviation being of order 1e-11: the Gaussian is centred at rest, and a reaction with sourced ionisation constants takes its enzyme’s curve divided by the curve’s value at rest, so it is 1 at rest, above 1 towards the optimum and below 1 away from it | ≈ 1 as built; (0, 1\] on the Gaussian, and (0, a(optimum)/a(rest)\] where the constants are sourced, which passes 1 when the optimum is not the resting pH |
| node gate \[1, N, D\] | How much of each readout feature a node passes on, by node kind | None directly: it lets the readout weight some kinds of molecule, metabolites over transcripts for example, more than others | (0, 1) |
| field \[B, N, D\] | The deviation re-expressed as D learned features per node: what the head reads, not a physiological quantity | None directly: learned combinations of the steady-state changes | arbitrary units |
| **Head and loss** |  |  |  |
| z \[M, N\] | Membership of node n in pathway module m; sparse by the L0 relaxation | The molecules that make up one mechanism, chosen by the data rather than taken from a pathway database | \[0, 1\] |
| a \[B, M\] | How strongly perturbation b engages module m | How far the perturbation disturbs that mechanism. The pooled sum is signed, so a rise and a fall inside one module can cancel | \[0, 1\] |
| link \[M, S\] | Probability that module m, fully engaged, produces symptom s (a second matrix for relieves) | A penetrance at the level of a mechanism: how often a fully disturbed mechanism shows up as that symptom | (0, 1) |
| leak \[S\] | Probability of symptom s from causes outside every module; starts at the training base rate | Everything the modules leave out: background prevalence, nocebo and reporting effects, and mechanisms not in the graph | (0, 1) |
| P \[B, S\] | Predicted probability that perturbation b produces (or relieves) symptom s | Whether the gene or drug is associated with the symptom: penetrance-like for a variant, an adverse-event association for a drug, a therapeutic effect under relieves. It is not an incidence rate, since the labels are present or absent | (0, 1) |
| π | Labelling propensity: chance a real link would have been reported. π₀ = w + (1 − w)·r, with w = 0.2 and r the cell's labelled share; the Equations table below gives the full form | Ascertainment: well-studied genes and widely used drugs have more of their real effects documented | (0, 1) |
| description length | Expected number of active support nodes plus the sum of link probabilities: the cost of a larger model | None: a parsimony preference for fewer mechanisms, each with fewer molecules | count |
| loss | Negative log-likelihood of the labels plus the description length | None: a fitting criterion | scalar |

The modules are the candidate units of the nosology: a module is a set of nodes (z as built; grown each epoch from response profiles under 9.158) tied to a set of symptoms (link), so two symptoms share a module when the same mechanism explains both. Under 9.160 (ruled 25 December 2026, not built) the nosology is built from the determinate links only, with the undeterminable set reported beside it.

### Equations

Each row gives the formula, what its symbols mean and the file on `main` that defines it. The repository is the authority; these are transcriptions.

| Quantity | Formula | Symbols | Defined in |
| --- | --- | --- | --- |
| Fixed point | h ← Σ\_r g\_r·S\_r·h + u | g\_r relation gain, S\_r signed adjacency, u sustained input; as built, no damping, the fixed point found by a root-finder with implicit differentiation at a per-node settle test (relative and absolute tolerance 1e-12), decision 9.157. Item 37f (not built) puts saturation inside the update | [linear\_response\_encoder.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/linear_response_encoder.py) |
| Contraction bound | \|g\_r\| ≤ 0.9, and each row of Σ\_r \|S\_r\| ≤ 1 | what guarantees one fixed point, as built, under the mean aggregator (the default) on a graph without entry nodes (v0.4 has none); under another aggregator, or where an entry node receives an edge, these bounds alone do not guarantee it. Item 37f (not built) removes the 0.9 clamp, so several steady states are possible; item 40 reads the one reached from rest as the exposure rises, and the search for the others, decision 9.138, is deferred | [linear\_response\_encoder.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/linear_response_encoder.py) |
| Forward-cone divisor | row × (total ÷ cone divisor) | the cone divisor counts only in-edges the seed can reach; the registered normalisation rule as built, withdrawn in the commit that puts item 37f's saturation inside the loop (decision 9.157) | [forward\_cone\_divisor.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/forward_cone_divisor.py) |
| Limiting-step bottleneck | b = max over routes of min over nodes | per cell class, on the unsigned structure, applied after the loop (`class_bottleneck`), as built; item 37f (not built) moves it inside the loop | [linear\_response\_encoder.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/linear_response_encoder.py) |
| Compartment pH weight | ΔpH = −log10(1 + s·δ), w = exp(−(ΔpH/width)²); where constants are sourced, w = a(rest + ΔpH)/a(rest), with a(pH) = 1/(1 + 10^(pKa1−pH) + 10^(pH−pKa2)) on absolute pH | s sensitivity (never calibrated, so ≈ 1), δ proton deviation; applied after the loop as built, inside it under item 37f (not built); centred at rest where no optimum is sourced, with the width learned per compartment; a reaction whose catalyst carries a sourced optimum takes the two-ionisation curve instead, scaled to 1 at rest (9.135, ruled 29 December 2026), its constants fixed at the optimum ± 1.14; 1,877 reaction nodes in release v0.5 carry constants and 1,137 of them are weighed, the other 740 spanning more than one compartment and taking 1; the 10 proteins whose own sourced rows still disagree carry none, BLVRA’s two reactions taking a centre each and ACOX1 its ruled 8.5 since 30 December 2026, and ARG1 its ruled 9.5 since 2 January 2027 (9.205) (decision 9.200, built 29 December 2026) | [compartment\_ph.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/graph/compartment_ph.py) |
| Module activation | a\_m = sigmoid(Σ\_n z\_mn·field\_n·r\_m + c\_m) | z support, r readout vector, c bias | [noisy\_or\_pathway\_module\_model.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py) |
| Noisy-OR | P(s) = 1 − (1 − leak\_s)·Π\_m (1 − link\_ms·a\_m) | leak: causes outside every module; link: module-to-symptom probability | [noisy\_or\_pathway\_module\_model.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py) |
| **Labelling propensity** | π(x,s) = sigmoid(logit(π₀(t,s)) + c·(z(x) − z₀)) | t perturbation type, s symptom, z log(1 + distinct PubMed ids), z₀ its median, c the one learned slope | [positive\_unlabelled\_likelihood.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/positive_unlabelled_likelihood.py) |
| π₀, the fixed part | π₀(t,s) = w + (1 − w)·r(t,s) | w = 0.2 (the old negative weight), r the cell's labelled share on the fit rows. Fixed, not learned: an intercept of π is unidentified against the head's own scale | [positive\_unlabelled\_likelihood.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/positive_unlabelled_likelihood.py) |
| PU likelihood, per pair | positive −log(b + (1−b)·π·f); unlabelled −log(1−b) − log(1−π·f); evidenced negative −log(1 − a·f) | f the noisy-OR P, b the false-report rate of a label row, measured per pair from the placebo-controlled comparisons (item 47), a the power of the assessment that found the pair absent | [positive\_unlabelled\_likelihood.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/positive_unlabelled_likelihood.py) |
| Description length | expected active support nodes + Σ links | the parsimony term added to the likelihood | [minimum\_description\_length\_selection.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/models/minimum_description_length_selection.py) |
| Occupancy (not a model input) | θ = C / (C + K) | C unbound concentration at the target's own site, K the affinity | [occupancy\_calibration.py](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/mechanistic_pathway_learning/perturbation/occupancy_calibration.py) |

Two notes on the propensity, since it is the least self-explanatory. At π = 1, b = 0 and a = 1 the three terms above reduce to plain binary cross-entropy, so π is exactly the knob that separates "not reported" from "not real". And because P(labelled) = π·f ≤ π, a cell's propensity cannot sit below its labelled share: on v5 that share reaches 0.68 for intellectual disability among the genes and 0.87 for somnolence among the drugs, so a flat π = 0.2 is not available for those cells.

A note on the word "time scale", which the encoder's docstring uses of the channels and which is easy to misread. It is not a claim about rounds. The docstring ties it to the gains ("each with its own per-relation gains, so the channels settle at different time scales"), the initialization spreads the gains "so channels start at different time scales", and the project uses the word for a channel throughout, as in `--channels-per-cell-class`. The name has a real referent: in the dimensionless form of the rate-invariance result a gain is coupling divided by relaxation rate, so a channel with larger gains is the image of a slower-relaxing subsystem at the same coupling, and that ratio is precisely what survives at a fixed point once the rates themselves drop out. What the word cannot mean is a duration: no channel settles before another, none carries a clock, and the round index is graph distance rather than time. Read as a marker for processes of different speed, represented the only way a rate-free model can represent them, the phrasing holds.

### Propagation channels

![propagation channels, as built · linear_response_encoder.py and run_main_model.py defaults on main; 27 classes as experiments/build_cell_class_weights.py writes them; item 37 changes it, next diagram](study_sheet_figures/13_propagation_channels_as_built.png)

*propagation channels, as built · linear_response_encoder.py and run_main_model.py defaults on main; 27 classes as experiments/build_cell_class_weights.py writes them; item 37 changes it, next diagram*

As built, with --cell-class-weights, 1 channel per class (the default), so C = Q = 27; item 37 changes it, next diagram\
Sustained input u at each seed, the same push in every channel up to a scale · sign × magnitude × a\_c at each seeded node, held for the whole run · a\_c = exp(free parameter): positive, one per channel, all starting equal (input weights "positive")\
Inside the fixed-point loop: one lane per channel, all on the same graph S\
all\_cells · own relation gains · settles to its h\_c · b = 1 after the loop\
dopaminergic · own relation gains · settles to its h\_c · neuron class\
astrocyte · own relation gains · settles to its h\_c · an HPA brain class\
\+ 24 more lanes · 15 more HPA classes · 4 endocrine glands · 5 atlas-derived\
not in the pool: · the unweighted · reference lane\
Shared extracellular pool, every round · extracellular metabolites take the mean over the 26 expression classes, · so a transmitter released in one class reaches every other\
After the loop: × b, once per class (limiting-step rule) · b = the weakest expression weight on the best route from the seeds to a node, in that class · so expression sets how much of a class's response gets through, never which route it takes\
Channel expansion W \[C, D\]: the second place the channels combine · field = (h · W) ⊙ node gate: the 27 class channels become 32 state channels for the head · each state channel is a learned mix of the class channels\
"Time scale" in the code means a gain ratio, not a duration: a gain is coupling ÷ relaxation rate, so larger\
gains stand for a slower-relaxing subsystem. Without cell-class weights the encoder runs 4 channels on one graph.

![propagation channels, as decided · amendment items 37b, 37f, 37l and 37n, registered 23 Nov 2026; built of them: 37b's region rule and attachment order, 37f's root-finder (decision 9.157); the fuller regional structure is decision 9.136, open](study_sheet_figures/13b_propagation_channels_as_decided.png)

*propagation channels, as decided · amendment items 37b, 37f, 37l and 37n, registered 23 Nov 2026; built of them: 37b's region rule and attachment order, 37f's root-finder (decision 9.157); the fuller regional structure is decision 9.136, open*

Amendment items 37b, 37f, 37l and 37n, registered 23 Nov 2026 (37b amended 7 Dec), and decision 9.155;\
built: 9.155's lanes and atlas-class scaling, 37b's region rule and attachment order, 37f's root-finder (decision 9.157)\
Class weights: which genes count, and on what scale · 37b: a gene counts as brain-expressed when it reaches the threshold in any brain region · of GTEx or of HPA's regional bulk (its TPM column); values attached after the last stage that adds gene nodes · 37l: bulk TPM is converted onto the nuclei nCPM scale with a measured per-gene term\
Inside the loop: one lane per class, 32 as decided, where 27 are built · 32 = 17 earlier + 7 new + 3 forebrain cholinergic + 5 more pituitary; all but the 5 pituitary built 4 Dec\
The 17 earlier lanes · all\_cells, 10 HPA classes, · dopaminergic, LC noradrenergic, · 4 endocrine glands\
Seven new classes · histaminergic, cholinergic, · orexinergic, neurosecretory, · serotonergic, habenula, Purkinje\
Cholinergic and pituitary · forebrain cholinergic: 3 lanes; · pituitary: 6 lanes, one per · HPA lineage, where 1 is built\
Region-by-class channel groups for the regions the labels hold (37n) · Dorsal striatum; ventral striatum and accumbens; prefrontal cortex; hypothalamus; brainstem and · midbrain source nuclei; the histaminergic projection. Presence-only edges, no region weight (9.184) · Monoamine and histaminergic projection edges; regional copies of fast-cleared pools; receptors shared\
Limiting-step bottleneck b, inside the loop (37f) · As built, b multiplies each class's response once, after the loop · Item 37f, part 6: the bottleneck and the pH ceiling go inside the loop\
The shared extracellular pool is as built; the loop is solved to a steady state at each exposure level (the encoder, as decided)\
Channel expansion and node gate · not changed by item 37\
Beyond item 37: the fuller regional structure is decision 9.136, open · Regional pools in general, channel groups beyond these regions, a readout per region (VM\_c at least), · and the connectivity between regions. For the owner after 37n is built; nothing of it is built

As built, under the limiting-step rule expression leaves the loop, so inside it the 27 lanes differ only in their learned gains. One lane's response reaches another only through the shared extracellular pool and the expansion W. As decided and not built: item 37f moves the bottleneck inside the loop, and the five pituitary lineages of item 37b that are not built yet bring the lanes to 32.

### The membrane potential, as built and as decided

![membrane potential, as built · membrane_potential.py and reactome_import.py on main; counts read from data/releases/v0.5 on 22 Dec 2026](study_sheet_figures/14_membrane_potential_as_built.png)

*membrane potential, as built · membrane_potential.py and reactome_import.py on main; counts read from data/releases/v0.5 on 22 Dec 2026*

pores\_and\_clamped\_pools (9.112, 9.113), registered 13 Dec 2026; release v0.5 of 15 Dec, built 14 Dec\
conductance edge, under driving\_force: sign(E\_K − V\_rest) = −, weight g\_K \|E\_K − V\_rest\| / g\_total = 14.3 mV\
K+ pore reaction · flux direction set by · sign(z(V\_rest−E\_K)): out\
−1\
+1\
Na+ inside · Na+ outside · K+ inside · K+ outside · Cl− inside · Cl− outside\
1.306 mV · 0 · 0.094 mV · 0 · 0.896 mV · 0\
VM\_c · membrane potential\
voltage\_gates 9, unchanged\
K+ efflux now hyperpolarises: the conductance edge sets the sign the pool-only build reversed · VM\_c takes 61 driving\_force edges: 3 cytosolic pool edges at the pump-clamped weights and 58 conductance edges · The 58, one per pore reaction: K+ 17, Cl− 11, Ca2+ 7, Na+ 4, and 19 mixed-cation pores at their own E\_rev · (AMPA 4, nicotinic 3, HCN 2, kainate 2, 5-HT3 2, NALCN 2, NMDA, TRPM4, Nav, P2X); 31 edges +, 30 − · No changes\_membrane\_potential edge is made; the v4 graph carried 408 of them · Outside pools weigh 0 (7 Nov); KCC2 and NKCC1 keep the pool route, now with the right signs · Counts read from data/releases/v0.5 on 22 Dec 2026; the next figure shows what is decided and not yet built · Stated limits: electrogenic carriers reach VM\_c at about zero; the shunt (exploration item 10); · the pump's own current, cross-ion chloride shift, volume, transients; Ca2+ a pore at 0.01 mV, thalamic 3.3 mV stated · Superseded: computed\_from\_the\_pools (9.87), the 4 Nov 2026 graph, · where 376 of 382 electrogenic reactions came out opposite in sign

![membrane potential, as decided · decisions 9.112 and 9.113, ruled 4, 7 and 8 Nov 2026, built in release v0.5 of 15 Dec 2026; constants from the Fable reviews of those days](study_sheet_figures/15_membrane_potential_as_decided.png)

*membrane potential, as decided · decisions 9.112 and 9.113, ruled 4, 7 and 8 Nov 2026, built in release v0.5 of 15 Dec 2026; constants from the Fable reviews of those days*

Ruled 4 to 20 Nov, registered 23 Nov; coded, passed 13 Dec. GABA\_A and glycine keep E\_Cl, bicarbonate a limit\
conductance edge, under driving\_force: sign(E\_K − V\_rest) = −, weight g\_K \|E\_K − V\_rest\| / g\_total = 14.3 mV\
K+ pore reaction · flux direction set by · sign(z(V\_rest−E\_K)): out\
−1\
+1\
Na+ inside · Na+ outside · K+ inside · K+ outside · Cl− inside · Cl− outside\
1.306 mV · 0 · 0.094 mV · 0 · 0.896 mV · 0\
VM\_c · membrane potential\
voltage\_gates 9, unchanged\
The conductance edge sets the sign: K+ and Cl− pores hyperpolarise, Na+ pores depolarise · Pool edges in mV like the conductance edges (9.129): S × old coefficient × g\_i \|E\_i − V\_rest\| · KCC2 and NKCC1 keep the pool route, now with the right signs: hyperpolarising and depolarising · Outside pools (7 Nov): 0 from neuronal currents at steady state; kept as inputs; transients kept for 9.118 · Mixed pores: one edge at their own E\_rev (7 Nov); E\_rev from a read permeability ratio, else ideal (Nav +47.9 mV) · Pores (9.129): a catalyst carries the channel term of the ion the reaction moves; carriers get no edge · Pore populations (item 37a): one node and one unit per co-assembled population, from a curated same-pore table · Nax (SCN7A): its own node and one sodium-only unit; form unsourced, no gating edge (37a (v), 8 Dec) · Ca2+ share = own Pf (37c); NMDA Mg2+ block per GluN2 class (37d); GRIN1 glycine site (rulings draft, Matsui M1-M4) · Registered 23 Nov as item 37, which closes 9.129; 9.112 and 9.113 are built, in v0.5 of 15 Dec; what is owed is 9.132 · Stated limits: electrogenic carriers reach VM\_c at about zero; the shunt (exploration item 10); · the pump's own current, cross-ion chloride shift, volume, transients; Ca2+ a pore at 0.01 mV, thalamic 3.3 mV stated

"Gradient" in these two diagrams is the transmembrane ion concentration gradient, not the gradient of the training loss. The pool shares in the decided version are the pump-clamped pool sensitivities, carried in millivolts like the conductance edges and not rescaled to sum to 1 (decision 9.129, ruled 12 November 2026); the outside pools take weight 0 at the steady-state readout (ruled 7 November 2026).

## The registered model on main

One model is tested: the noisy-OR linear-response encoder, at one-sided 0.05, with no magnitude floor. Fifteen rules in `configs/registered_rules.json` are asserted against the code by `tests/test_registration_matches_the_code.py`; twenty amendments (docs/status.md, generated 30 December 2026) follow the frozen 15 October baseline. The four that changed between 20 and 24 October are marked.

| Rule | Value now | Was | Changed |
| --- | --- | --- | --- |
| `tested_models` | linear-response noisy-OR only | that plus message-passing noisy-OR | 22 Oct (9.77) |
| `robustness_models` | message-passing noisy-OR (spends no alpha) | none | 22 Oct (9.77) |
| `alpha_one_sided` | 0.05 | 0.025 per model | 22 Oct (9.78) |
| `normalisation` | `forward_cone`: in-degree counted only over edges the seed can reach | `total_in_degree` | 22 Oct (9.16, PR #8) |
| `label_likelihood` | `positive_unlabelled`, every kept pair counted once | weighted cross-entropy (silent pair at 0.2) | 24 Oct (9.90, PR #17) |
| `floor_rule` | none: paired interval on model minus best baseline | 0.05 fixed and others | 15 Oct |
| `held_out_fraction` | 1/7 of genes and of drugs | — | 24 Dec (item 52): same value, one seventh of each side in each of seven folds |
| `bootstrap_unit` / `num_bootstrap` | leakage group / 4,000 | — | 24 Dec (item 52): same value, groups of the whole labelled set |
| `bootstrap_level` | seed\_and\_row: each replicate draws the leakage groups and, with them, as many seed positions as there are seeds | the groups alone, the seeds averaged | 24 Dec (9.38, item 55) |
| `minimum_positives_to_score` | 5 kept positives | — | — |
| `validation_fold_rule` | `seed % 7` | "fold 0" | 15 Oct; amended 24 Dec (item 52): `seed % 6` over the six training folds of the fold scored, the entry moving when the inner rotation is built |

The registered reason for keeping the linear encoder is that it alone has a closed-form steady state, so the sensitivity of a label to a sign-disputed edge can be read without a training run. Item 37f's root-finder (registered 23 November 2026; the root-finder is built, decision 9.157, the saturation is not) gives up that closed form; decision 9.81 records that changing the tested model goes through an amendment. Your words of 22 October: "Defer it to robustness. I don't want it constraining things because this is more about mechanistically identifiably predictive nosology".

One registered piece is inert: the pH ceiling moves nothing with the proton field, because no trainer calls `calibrate_ph_sensitivity`, so the settled field there is of order 1e-11; a reaction with a sourced optimum is weighed by its enzyme’s curve scaled to 1 at rest (9.135, ruled 29 December 2026; 9.200), so its weight is 1 as well. Separately, decision 9.90's row described the weighted loss as the default until a dated correction on 25 October (`24438249`).

## Timeline, 16 to 25 October

In ten days the project went from draft pull requests awaiting review to one registered model on `main`, with no pull requests left open.

![session notes of 17, 21, 24 and 25 October 2026 (Project notes deleted on 27 October 2026) and the git log of main](study_sheet_figures/16_timeline.png)

*session notes of 17, 21, 24 and 25 October 2026 (Project notes deleted on 27 October 2026) and the git log of main*

16 to 25 October 2026, days placed to scale\
Overnight research; bugs 9.66 and 9.67 fixed\
Drafts #2 to #5: calcium entry, VGLUT2/3, 8.11 narrowing\
\#2 to #4 merged; 9.75 rules on store content\
Organelle calcium stores built as PR #7\
\#5 merged; 9.76 gate rulings, built as PR #9\
Gate drops 10 edges from 1 factor (was 6,002 from 215)\
One tested model; alpha back to 0.05\
9.77 and 9.78: message passing moves to robustness\
\#7 to #21 merged; pushing straight to main\
Forward cone and counted-once likelihood registered\
9.96 symptom bound; 9.97 cyclase order\
Fagerholm checked; research now on Fable only

Two rules changed how work happens: since 24 October work is pushed to `main` once the full suite passes, and since 25 October research runs on Fable only, with engineering on any model.

## Labels and evidence on v5

The v5 label table holds 2,705 perturbations by 39 symptoms; 4,446 positives are kept and 70 pairs are evidenced negatives. Every count here comes from the 22 October build, which was lost with its container, so treat them as approximate until the rebuild.

![session_2026-10-22_to_24.md (Project note deleted on 27 Oct 2026; docs/development_sessions.md lists the transcript that holds it), label table better_v2_full_v5_placebo_negative, 22 Oct v5 build (lost)](study_sheet_figures/17_v5_labels.png)

*session_2026-10-22_to_24.md (Project note deleted on 27 Oct 2026; docs/development_sessions.md lists the transcript that holds it), label table better_v2_full_v5_placebo_negative, 22 Oct v5 build (lost)*

Unlabelled silence (about)\
Kept positives\
Set-aside positives\
Evidenced negatives (drugs)\
Phenopacket negatives\
Label pairs, log scale

Soft reports are priors, never labels. Their absences are dominated by one species, which matters because 9.94 calibrates mouse on its own fit (139 positive and 2,848 negative cells) and pools fly, rat and zebrafish with the human cells.

![session_2026-10-22_to_24.md (Project note deleted on 27 Oct 2026; docs/development_sessions.md lists the transcript that holds it), soft absence reports on the 22 Oct v5 build (lost)](study_sheet_figures/18_soft_absences.png)

*session_2026-10-22_to_24.md (Project note deleted on 27 Oct 2026; docs/development_sessions.md lists the transcript that holds it), soft absence reports on the 22 Oct v5 build (lost)*

positive reports · absence reports · no absences\
Trial arms\
FAERS\
IMPC (mouse)\
RGD (rat)\
ChEMBL rat in vivo\
FlyBase classical\
FlyBase RNAi\
ZFIN mutant\
ZFIN morpholino\
Worm (off by default)\
Fenckova 2019 (off)\
Report counts, log scale

Edges carry their own negatives: HuRI tested-not-detected on 5,218 `binds` edges, Perturb-seq no response on 13,900 (143 with the edge's sign, 171 against), ChEMBL 96 negative against 400 positive, GO NOT on 127 and IntAct on 16. Negatome contributes none; you stated on 24 October that its data is not available.

## Critical paths

Three paths need a rebuilt v5 graph, so ordering them saves work: if the cyclase correction lands before the rebuild, one rebuild serves the cyclase sweep, the lockbox work and the steady-state tests.

![handoff_g_alpha_cyclase_2026-10-25.md, handoff_v5_session_2026-10-24.md, readout_and_timescales_2026-10-24.md (Project notes deleted on 27 Oct 2026; docs/development_sessions.md lists the transcripts that hold the two handoffs)](study_sheet_figures/19_critical_paths.png)

*handoff_g_alpha_cyclase_2026-10-25.md, handoff_v5_session_2026-10-24.md, readout_and_timescales_2026-10-24.md (Project notes deleted on 27 Oct 2026; docs/development_sessions.md lists the transcripts that hold the two handoffs)*

Plan of 25 Oct 2026, a dated record; blue boxes waited on you\
A. Cyclase fix\
B. Lockbox\
C. Steady-state tests\
Fable recheck of the · cyclase isoform table\
You: two questions · under 9.97\
Build correction, · tests, ablation flag\
9.87 ruled 26 Oct; · keep the GEO copy, · BRENDA redone 4 Nov\
Needs a built graph;\
the v5 build was lost\
Rebuild v5 once, into a fresh data/processed · Record node and edge counts and the sha256 of edges.parquet\
Rerun coupling-gain · sweep, before and after\
You decide 9.80: · cap the secondary gain?\
1.2: orphenadrine and · item 25's partition\
You: lockbox · go-ahead\
1.1: draw the · held-out set\
R0: rate-invariance · check, minutes on CPU\
R1 gain ratios, · R5 elasticities\
Score against the · 1,067 HPO pairs

The order is my suggestion, not a ruling: the handoffs of 24 and 25 October 2026 (Project notes deleted on 27 October 2026) listed the rebuild separately under each path. Two traps apply whatever the order. `scripts/rebuild_data_layer.sh` skips every step whose output exists, so it must build into an empty directory. In the coupling sweep, unsigned `binds` must stay at gain 0, because a negative base logit through 0.9 tanh reverses signs across the graph.

After the sweep, 9.80 had four options, from a zero-parameter cap of the secondary gain at the primary gain to 668 per-edge strengths on both coupling types; you ruled the cap on 7 December 2026, and it was built behind a switch; you kept it on 9 December 2026 (decision 9.171 (2)), and the switch has been on by default since 11 December 2026 (decision 9.172). Your scope of 24 October: "I don’t need full per edge coupling strengths though, just on certain relation types, right?"

## Things only you can do

Five items need a human: two are files to keep or open, one is a licence check and two are rulings.

| Item | Why only you | Blocks | Note |
| --- | --- | --- | --- |
| Keep a copy of GEO GSE100472 (four files, 6.1 MB) outside the container | NCBI refuses automated readers | pineal class of 9.76 on every rebuild | `docs/data_sources.md`, the GSE100472 row |
| Open Zou et al. 2025, AAPS J, and its 2026 correction | not open access | the only paper covering this project's drug classes for Kp,uu,brain | [doi](https://doi.org/10.1208/s12248-025-01035-8), [correction](https://doi.org/10.1208/s12248-026-01256-5) |
| Open RGD's citing page | robots-blocked for the reader | 9.94, the rat licence | https://rgd.mcw.edu/wg/citing-rgd/ |
| Rule on WormBase read through EBI's mirror | CLAUDE.md forbids mirrors | worm classes (off by default) | 9.94, source (5) |
| Lockbox go-ahead | your rule: "Don't finalize the lockbox until I've given the go ahead" | 1.1, after 1.2 | do not run `draw_lockbox.py` before it; under item 52 the go-ahead gates drawing the folds and the first fit |

The Siletti cluster aggregate (294 MB) has a fetch line, but it points at a Dropbox address that may rot; keeping a copy is cheap insurance.

## Concepts to study

Five ideas carry most of the recent decisions: the fixed point, why rates drop out of it, where linearity binds, forward-cone normalisation and the counted-once likelihood.

### 1. The fixed point, as built

As built, the linear encoder repeats one update until the state stops moving: no damping, the input re-added every round, a per-node settle test at relative and absolute tolerance 1e-12, the fixed point found by a root-finder with implicit differentiation (decision 9.157). Every relation gain satisfies |gain\_r| ≤ 0.9 and every row of the summed absolute adjacency sums to at most 1, so, under the mean aggregator (the default) and on a graph without entry nodes, the map is a contraction and the fixed point is unique; under another aggregator, or where a medication's entry node receives an edge (sequesters from a carrier, clears from a clearing enzyme), these bounds alone do not guarantee it. As decided (amendment item 37f, registered 23 November 2026, not built): the 0.9 gain clamp goes; soft saturation, a floor at −1 and a headroom sit inside the loop; and an unclamped iteration whose readings at each round are not a prediction (item 40). Uniqueness is then no longer guaranteed: item 40 (registered 24 November 2026, not built) solves the steady states at rising exposure levels from rest and reads each symptom at its highest logit over them; a state that only another history reaches is left out, and the search for other steady states, decision 9.138, is deferred.

```latex
h_{t+1} = \textstyle\sum_r \mathrm{gain}_r S_r h_t + u
```

### 2. Why relaxation rates cannot move it

With D the diagonal of relaxation rates and couplings held dimensionless (G = D⁻¹A), D cancels at steady state. Metabolic control analysis says this is the physical reading: a steady-state gain is an elasticity times a flux share.

```latex
\frac{dh}{dt} = D\,(-h + G h + \tilde u) \;\Rightarrow\; h^* = (I - G)^{-1}\tilde u
```

So the HPO sign failure is a failure of gains, signs and structure, not of time. Rates reappear only in the dosing harmonics, where D⁻¹ multiplies iω.

| Label class | Equilibrium it reads | What is missing |
| --- | --- | --- |
| Germline variant, HPO laboratory abnormality | full fixed point | developmental residue, episodic decompensation |
| Chronic exposure, late adverse event | full fixed point of the mean dose | receptor adaptation loops |
| Single or early dose, acute adverse event | fast-subsystem fixed point, transcription and `encodes` frozen | nodes whose relaxation time is near the observation time |

The partition is by relation, not by node: a protein keeps its fast binding and catalysis while its slow `encodes` edge is frozen.

### 3. Where linearity binds

Eight cases need a nonlinearity; the in-loop aggregators stay safe only because each statistic is odd and positively homogeneous, and saturation breaks exactly that. Item 37f (registered 23 November 2026, not built) puts soft saturation inside the loop all the same, with a floor at −1 for every node. On 25 December 2026 you wrote that you want this saturation inside the loop for the January confirmatory test; it is not built.

| # | Case | Size or status | Evidence it needs a nonlinearity |
| --- | --- | --- | --- |
| 1 | Two drugs competing at one site | 1,184 of 9,908 triples share a site | **Needed.** Occupancy by two ligands at one site is a ratio, so one drug's effect is divided by the other's concentration over its affinity ([Cheng and Prusoff 1973](https://doi.org/10.1016/0006-2952%2873%2990196-2)). Review section 12: "competition is saturable and so cannot be a relation inside a linear propagation". Caveat: with single-drug labels it bites mainly against endogenous ligands. |
| 2 | Partial agonists, PAMs and NAMs | 41 drugs, 33 with no other target kind | **Needed.** Review section 12: the fix is "scaling the endogenous ligand's state rather than adding to it", which "is not linear". Allosteric modulators have "a ceiling level to the allosteric effect" ([Christopoulos and Kenakin 2002](https://doi.org/10.1124/pr.54.2.323)). A pure PAM does nothing without its orthosteric ligand: a product, not a sum. |
| 3 | Complex members: all needed or any one | 542 conjunctions, 238 disjunctions, not told apart | **Needed once marked.** An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither. The message-passing encoder already uses `conjunction_aggregation = "minimum"`, and the review calls the gap "a live difference between the two registered encoders". The data step comes first: the graph does not yet mark which entities are conjunctions. |
| 4 | Receptor adaptation | not represented anywhere as built | **Partly.** Desensitisation scales a receptor's gain by its own occupancy, a product of states. But a linear negative-feedback loop already gives partial adaptation, and integral feedback gives perfect adaptation: "integral control in some form is necessary for a robust implementation of perfect adaptation" ([Yi et al. 2000](https://doi.org/10.1073/pnas.97.9.4649)). Review section 11 calls adaptation "the largest unrepresented piece of pharmacology in the study". Ruled since: the direction (a receptor-amount node driven by a slow edge from the receptor's own activity, acting as a product), with the fractional coordinate of item 37f kept and the build left until after the exam (decision 9.118, 24 December 2026; not built). |
| 5 | Knockout against inhibitor (no occupancy) | 154 of 222 drugs carry total input 1 | **Weak for propagation.** Occupancy C / (C + K) saturates in concentration, but each drug enters at one therapeutic concentration, so occupancy can be a per-drug input weight computed before the loop. The fault is in the input: 154 of 222 drugs enter at 1, the size of a complete knockout or full activation, whatever their dose. |
| 6 | Compartment pH ceiling | registered but inert | **Conditional.** pH is the log of \[H+\], and the registered form ΔpH = −log10(1 + s × deviation) is nonlinear; item 22b exists because it broke evenness. It needs to be inside the loop only if pH feeds back on other nodes, such as lysosomal enzymes. At cytosolic H+ the settled field is of order 1e-11, so the case may be moot (`docs/nonlinearity_inventory.md`, section 8, question 3). Ruled since: inside the loop (item 37f, part 6; not built). |
| 7 | Dosage asymmetry | every gene perturbation | **Strongest.** Loss saturates at zero activity and gain does not, while the linear response is odd by construction. Item 37f registers a floor at −1 for every node (not built), which breaks the mirror on the loss side. Human genetics is not symmetric: according to PubMed, Collins et al. 2022 identify "2,987 haploinsufficient and 1,559 triplosensitive genes", 648 of them uniquely triplosensitive ([doi](https://doi.org/10.1016/j.cell.2022.06.036)), and MECP2 duplication overlaps Rett syndrome rather than mirroring it ([Ramocki et al. 2010](https://doi.org/10.1002/ajmg.a.33184)). Ruled since: the loss-gain asymmetry of decision 9.110 stays out of the tested model and is read as a robustness reading (25 December 2026; not built). |
| 8 | Multistability, hysteresis, oscillation | excluded by the contraction bound as built; item 37f removes the gain clamp (not built) | **Needed if the labels depend on it.** A linear system has one fixed point or a continuum and no isolated limit cycle, so bistable switches and the circadian clock cannot be represented. That is the built encoder. As decided (items 37f and 40, not built), the update saturates, so a switch can hold two steady states; the prediction follows the one reached from rest as the exposure rises, a fold jump carries it to the other, and a sustained oscillation is read at its centre. Clock edges exist in CollecTRI. Whether any label depends on these dynamics is unmeasured. |

### 4. Forward-cone normalisation

Each edge is divided by its destination's in-degree over all relations, counting only edges whose source the seed can reach. The divisor is therefore per seed and computed inside the loop. This is the registered normalisation rule as built; it leaves the registered rules in the commit that puts item 37f's saturation inside the loop (decision 9.157). Two combinations are refused rather than handled: the `softmax_mixture` aggregator and edge gates.

### 5. The counted-once positive-unlabelled likelihood

Every kept pair enters once. With f the probability the link is real, π the labelling propensity (0.2 floor plus the cell's labelled share), b the false-report rate of a label row, 1 - P(excess) from the comparisons that cover the pair and its symptom’s fallback where none does (item 47), and a the power of a never-above-placebo negative:

```latex
\ell_{+} = -\log\!\big(b + (1-b)\,\pi f\big),\quad \ell_{0} = -\log(1-b) - \log(1-\pi f),\quad \ell_{-} = -\log(1 - a f)
```

### 6. Sign disputes

The two CollecTRI releases in OmniPath give opposite signs for 3,795 regulation edges, 1,930 of them labels. A 16-label recuration found the stored sign right on 7 of 11 decidable pairs, too few to set a prior from (decision 9.72).

## Corrected numbers and claims

Seven statements made in earlier sessions were later shown wrong; if you see the left column anywhere, it is stale.

| Stale | Correct | Source |
| --- | --- | --- |
| Sign check 0.615 against 0.806 | **0.593 over 83% of pairs against a 0.757 majority** at convergence; 0.615 was an 8-round transient over 59% of pairs | `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md` section 1.4 |
| Heterogeneous relaxation rates break the zero-row-sum cancellations | They cannot; rates drop out of the fixed point under dimensionless couplings | same, sections 2.4 and 2.5 |
| "HPA ranks the classes opposite to mouse" | Aggregation artifact (per-gene maximum over cluster types); per cluster type HPA follows the mouse direction | `docs/development_sessions.md`, session of 22 to 24 October 2026 |
| Kalvass et al. 2007 still not retrievable | You supplied it on 15 October 2026 (9.41) | `docs/development_sessions.md`, clean-up session of 25 to 27 October 2026 |
| Section 30.6 filter widening waits on a ruling | You accepted it on 12 October 2026 (89 to 94 drugs) | same |
| Message-passing encoder has a softmax mixture | `softmax_mixture` lives in the linear encoder's `CrossRelationAggregator` | `docs/nonlinearity_inventory.md` sections 2 and 3 |
| Fenckova et al. 2019 "all rights reserved" | CC BY-NC-ND 4.0, read on the version of record | commit `77b87fa` |

One interpretive point travels with the Fagerholm exclusion: the preprint's author blames the noisy **human** measurements for the rat-to-human R² of 0.01, not the rat values, while the repository read it the other way. His conclusion: "available human Kp,uu,brain-data are too uncertain to be applicable for validation" (`docs/label_source_review.md` section 38).

## Critique: where the project is weakest

The largest risk is not a missing feature: at convergence the graph's signs predict symptom direction worse than always guessing the majority sign (0.593 against 0.757). Until R1 or R5 moves that number, the operator has not yet shown it carries sign information the labels can see.

1. **No current graph exists.** The only data release is v0.4 (33,964 nodes), which you called outdated on 20 October. The name `graph_full_neuronal_split_binders_drugs_v5` covers two builds, and the 22 October build that every v5 count rests on was lost with its container, from an unrecorded commit. Every number in the label section below is unreproducible until the rebuild.
2. **Mirror symmetry is a nosology problem, not only a physiology one.** The linear operator makes a gain of dosage the exact opposite of a loss (case 7 of `docs/nonlinearity_inventory.md`). Clinical genetics does not behave that way. According to PubMed, MECP2 duplication in males causes hypotonia, severe intellectual disability, autistic features, epilepsy and regression ([Ramocki et al. 2010](https://doi.org/10.1002/ajmg.a.33184)), which overlaps loss-of-function Rett syndrome rather than mirroring it. A nosology built on the registered operator would place such pairs on opposite sides by construction. Whether items 20 and 22 keep the mirror property is still open (inventory open question 4).
3. **The cyclase error is probably not unique.** All nine adenylyl cyclases received the same five inhibitory Gi/o edges, although at least ADCY2, 4, 7, 3, 8 and 9 are reported Gi-insensitive in the 24 October table, which still awaits its Fable recheck. A uniform pattern across isoforms looks like family-level filling; #11 brought whole HGNC G-alpha families into the 9.23 filter, and 9.22 asks the receptor-side version of the same question. Expect the same class of error wherever an effector family was filled in uniformly.
4. **Negative evidence is thin where it counts.** Of the 105,495 pairs on v5 (2,705 perturbations × 39 symptoms), 70 are evidenced negatives (drugs never above placebo), against 4,446 kept positives. The positive-unlabelled likelihood handlesk this honestly, but per-source reliability measured on negatives (your stated preference, 22 October) has little to be measured on.
5. **Exposure rests mostly on rodents.** Kp,uu,brain exists for 94 of 222 drugs and is human for 13. Any occupancy or exposure layer inherits that.
6. **The 8.2% binds-edge precision depends on an open assumption.** It is measured against HuRI, whose sensitivity (2% or 14.1%) is still undecided in 9.91; quote the two together.
7. **The decision log grows faster than it closes.** 90 open against 60 closed, with 80 waiting on you. The nonlinearity inventory itself warns that "the sense that the problem keeps coming back is partly the same analysis being made again" (`docs/nonlinearity_inventory.md`, section 1). A tag in `docs/open_decisions.md` that separates *gates work* from *record only* would cut the list you need to hold in mind to a handful.

## Parked ideas and sources

Three ideas are parked behind the qualifying exam and none is started (`exploration_queue.md`).

| Idea | One line | Cheapest step |
| --- | --- | --- |
| Sensitivity-matrix rank | Rank of label sensitivities to the 3,795 sign-disputed edges bounds how many independent questions the branch multiverse holds | one adjoint solve per labelled outcome on the linear encoder |
| Larger CollecTRI recuration | 11 decidable pairs give a posterior of roughly 0.35 to 0.85 for the stored sign | a larger seeded sample |
| Protein electrostatics | Maps onto cases 1, 2, 4, 5 and 8 of `docs/nonlinearity_inventory.md`; the graph has no rate constants, so no clock to read from | a structure-based affinity prior on `binds` edges |

The PK layer is decided in outline: no QSAR for half-life (172 of 222 drugs already covered, and 97 sit inside the Obach training set), extract FDA label PK instead, and treat Kp,uu,brain as the binding constraint.

### Notes in this Project

Read the repository first: `CLAUDE.md`, then `docs/status.md` and `docs/open_decisions.md`. Of the Project notes, only `handoff_g_alpha_cyclase_2026-10-25.md` is current work; `overnight_2026-10-17.md`, `session_2026-10-20_to_21.md` and `nonlinearity_inventory_2026-10-21.md` are history only (`claude/README.md`).

Repository state read on 25 October 2026 from [docs/status.md](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/docs/status.md) and [configs/registered\_rules.json](https://github.com/TimeDelta/perturbation-symptom-modules/blob/main/configs/registered_rules.json) at `f54e3e9`. No Zotero connector is available in this session, so Ramocki et al. 2010, Zou et al. 2025 with its correction and Dessauer et al. 2017 are not added to your library from here.
