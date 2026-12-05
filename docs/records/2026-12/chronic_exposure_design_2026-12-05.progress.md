- Read item 11 of `docs/exploration_queue.md` (lines 768-812): seven questions (propagation round vs physical time;
  the return count on v5; MDL cost of a reading round; exposure-duration models; labels with onset or duration;
  module-support bearing; the extracellular clearance timescale) and the known limit (DRD2 supersensitivity is the
  held account of tardive dyskinesia, not the only one). Item 12 (receptor-number plasticity) is the sister pass.
- Read `docs/records/2026-11/tardive_dyskinesia_construct_2026-11-07.md` sections 3.4, 5, 6 (Q10), 7 and the dated
  addition. 17 of ~20 kept inducers enter at `PROTEIN:DRD2` sign -1 (graph v5, measured 7 Nov 2026); the one
  `relieves` pair is tetrabenazine at `PROTEIN:SLC18A2`; three kept inducers have no DRD2 entry (doxepin,
  fluoxetine, venlafaxine).
- Read `docs/records/2026-10/relation_timescale_ordering_2026-10-26.md` sections 0-3, 5, 6. Key: the fast/slow
  partition is a function of the observation time (2 h, 6 weeks, 1 year), not one list; at 1 year every relation's
  bulk is FAST, "what tardive dyskinesia lacks is the adaptation loop the graph does not hold (3.2), not a
  partition". Relation counts there are v4's. The masked loop is a sketch never built.
  Next: `docs/fixed_point_against_pharmacological_steady_state.md` 1.3, 3.2, 3.4; module support record; ramp pilot.
- Read `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md` status section, 0, 1.1-1.4, 3.2-3.4
  (the timescale record's parent). STATUS: the owner ruled it "not evidence" on 27 October 2026; its numbers from the
  sign check fall; its derivations (one propagation round = one half-life of every node at once, so the state after k
  rounds "is not the state of the physiology at any time", a graph-distance cutoff; the Tikhonov fast/slow nesting;
  label onset table 1.3; "what it lacks for this class is not time but process") stand only as derivations, and whether
  even those stand is the owner's open reading. They were written for the propagation-round encoder (damping 0.5),
  which 9.157 has since replaced. Use as prior derivation, flagged; cite nothing from it as measurement.
  Next: module support record; ramp pilot; decisions 9.153, 9.157, 9.81; amendment item 40; rest ruling; design 5.5.
- Read `docs/records/2026-11/module_support_reduction_2026-11-07.md` sections 1, 2, 5-7 and its dated addition: at the
  time, 398,672 per-node support gates (8 x 49,834, v5 graph, measured 7 Nov 2026), 98.2% of parameters; seven
  questions then unruled. SUPERSEDED: rows 9.119 (supports grown from seeds, 7 Nov) and then 9.158 (re-formed modules,
  adopted 30 Nov 2026; attention reduce (18)(19), 1 Dec) replaced the per-node gates. Under 9.158 a module has no
  support parameters: members come from co-activation profiles "across all perturbations" (training rows), a compound's
  profile columns being the states behind its winning symptom logits (9.158 (5)), rest not counted. A module costs two
  query numbers, a scale, a bias and its open links. So item 11's "how many readings per symptom each option can take
  without the parameter count growing" must be re-asked against 9.158, not against the 7 November options.
- Read rows 9.153 (exposure ramp; registered as amendment item 40; hard max of each symptom's logit over steady states
  at levels k/N of full exposure, k=1..N; rest not read, owner 30 Nov 2026; branch continued from rest alone; fold
  jumps kept and flagged; registered limitation: "the network is taken to settle fast compared with the exposure's
  rise, which is weakest at slow transcriptional and adaptive nodes; a state that only another history reaches (an
  earlier dose, a stressor) is not read") and 9.157 (root-finder with Anderson mixing and implicit differentiation,
  built first on the linear-response encoder; float64; "A round of the iteration is not physical time while the
  relations carry no timescale" is 9.153's own statement). Neither is recorded as built in the rows read (9.153 "not
  built: it is built with 37f's encoder"; 9.157 "not built") - check docs/status.md.
  Next: ramp pilot record; amendment items 37f, 40; 9.81; design 5.5; extracellular pools; status.
- Read `docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md` sections 1-3 (planted networks only; no graph build;
  an engineering measurement, decides nothing): the ramp reads the branch from rest, a fold jump lands on the other
  stable state and is flagged; hysteresis exists in the planted switch (three steady states at rest), i.e. the state
  reached depends on history - the one place the current design already holds "a state another history reaches".
- Read amendment items 37f and 40 of `docs/preregistration.md` (lines 2995-3030, 3822-3898). Item 40: "A round is not
  physical time while the relations carry no timescale (37f). Rest and the steady state are the only points of a
  trajectory that do not depend on timing"; "(3) ... Chronic adaptation (receptor up- or down-regulation over weeks)
  is represented only where the graph holds its edges"; "(5) ... Left out is a state only another history reaches,
  such as an earlier dose or a stressor, which the model does not hold; that is a registered limitation". 37f [R 5]
  answered: per-round readings are not a registered prediction. Gene/allele perturbations: no ramp, lifelong.
- Read design section 5.5 (`docs/experiment_design.md` line 208) and
  `mechanistic_pathway_learning/models/minimum_description_length_selection.py`: total = model cost (active support
  nodes and nonzero links at fixed cost; node cost log N nats) + data cost (each label once, PU likelihood, 9.90).
  Under 9.158 (10)(11) the prices are about log2 N per member and half log2(number of training perturbations) per
  nonzero link (proposed, not ruled).
- Read "Extracellular pools: the ruling of 7 November 2026" in `docs/membrane_potential_constants.md`: weights 0 at
  the steady-state readout; closed-space K+ -0.17 to -0.22 kept for 9.118; clearance time constants 0.9 and 4.2 s
  (Ransom et al. 2000); "no transient is carried".
  Next: docs/status.md; repo grep for onset/time-frame fields in the label data; references.bib holdings; then
  literature (PK/PD time-dependence, tolerance models, TD accounts, FAERS onset fields).
- Read `docs/records/2026-10/steady_state_readout_alternatives.md` section 2.5 (status: also "not evidence", 27 Oct
  2026): the earlier proposal to add adaptation loops as typed edges (receptor-density adaptation "a dozen rows"), with
  a label-free sign check (chronic D2 antagonist raises D2 density, Burt 1977).
- `docs/references.bib` already holds: burt1977antischizophrenic, chouinard2017antipsychotic, gainetdinov2004,
  blier2003role, pippig1995, porchet1988pharmacodynamic (tolerance model, nicotine), vinkers2012mechanisms,
  dayneka1993comparison, jusko1994physiologic, greenblatt1985, correll2008tardive, hendrich2008pharmacological,
  koob2001, nestler1997, baldessarini1999, agid2003delayed, taylor2006early. New entries are proposed only for sources
  not among these.
- Label data: no `data/processed` and no `data/raw/faers` or `data/raw/clinicaltrials` on this container, so no count
  is measured in this pass. Code read: the evidence-report schema has an `onset` column that every medication source
  writes as None (FAERS, ClinicalTrials.gov adverse events and outcomes, OnSIDES, PubTator); only the monogenic
  loaders fill it (HPO age of onset; phenopacket onset in years). `clinical_trial_adverse_events.py` line 246 keeps
  the adverse-event module's `timeFrame` string per study in the parsed record. FAERS is fetched as openFDA *count*
  queries (reaction counts per compound), so no per-report field (onset, start date, dechallenge) is held.

## Step 2 (literature; PubMed connector for abstracts, Europe PMC core records saved by `experiments/read_public_page.py`)

Saved copies: every Europe PMC record is in `data/raw/public_pages/chronic_exposure_2026-12-05/<sha16>.txt` (main
checkout) with its `.json` record of address, time and SHA-256. Fields of each entry below were read from PubMed and
agree with Europe PMC unless a line says otherwise.

Tardive dyskinesia accounts (abstracts read 5 December 2026):
- Teo, Edwards, Bhatia 2012, Mov Disord 27(10):1205-15, PMID 22865512, doi 10.1002/mds.25107 (review, peer-reviewed
  journal; abstract only; saved 728e6991dd173083.txt). "the pathophysiology is only partially understood"; proposes
  "dopamine-receptor sensitization and altered function of the N-methyl-D-aspartate receptor produces maladaptive
  synaptic plasticity, which allows the encoding of abnormal motor programs".
- Takeuchi, Mori, Tsutsumi 2022, Ther Adv Psychopharmacol 12:20451253221117313, PMID 36312846, PMC9597038, doi
  10.1177/20451253221117313 (review; open access; saved e92e5bb64a1d5acc.txt). Abstract: "dopamine hypersensitivity,
  damaged gamma-aminobutyric acidergic neurons and/or increased production of reactive oxygen species may contribute";
  "TD is often irreversible". Full text to be read next.
- Stegmayer, Walther, van Harten 2018, CNS Drugs 32(2):135-147, PMID 29427000, doi 10.1007/s40263-018-0494-8
  (abstract only; saved 4bacf8485288200c.txt): "the pathophysiology of which is currently unknown"; "Theories about
  the etiology of TD include supersensitivity of the dopamine receptors and oxidative stress, but other
  neurotransmitters and factors are probably involved"; risk factors include "the duration of antipsychotic use".
- Ward, Citrome 2018, Neurol Ther 7(2):233-248, PMID 30027457, PMC6283785, doi 10.1007/s40120-018-0105-0 (open
  access; saved 08add67d839605db.txt): DIP "the majority of cases appear within hours to weeks of initiation ... or
  if dosage of the antipsychotic is increased. TD onset is delayed, typically appearing after at least 3 months";
  "DIP often resolves with discontinuation of the causative agent, but TD may be permanent"; "anticholinergic
  medications can make TD worse".
- Kulkarni, Naidu 2003, Drugs Today 39(1):19-49, PMID 12669107, doi 10.1358/dot.2003.39.1.799430 (abstract only;
  saved f49a34131692b896.txt): hypotheses "dopaminergic hypersensitivity, disturbed balance between dopamine and
  cholinergic systems, dysfunctions of striatonigral GABAergic neurons and excitotoxicity"; "oxidative stress and
  structural abnormality".
- Casey 2000, J Clin Psychiatry 61 Suppl 4:5-9, PMID 10739324, no DOI (abstract only; a journal supplement, whose
  review status is not stated in the record: treat as undetermined and never cite alone; saved 4cf98c3cc6d84d97.txt):
  "dopamine receptor hypersensitivity, GABA insufficiency, and/or structural abnormalities. All these hypotheses
  have data both for and against them."
- Aronson, Ferner 2003, BMJ 327(7425):1222-5, PMID 14630763, PMC274067, doi 10.1136/bmj.327.7425.1222 (DoTS: dose,
  time, susceptibility classification of adverse reactions; saved 52660056605b4c36.txt). Full text to be read.
- Takeuchi 2022 FULL TEXT read (PubMed connector's full-text tool, PMC9597038; XML also saved from Europe PMC,
  c0732a70b2c8022e.txt, CC licence stated in the XML). Three hypotheses: dopamine hypersensitivity ("the most widely
  accepted explanation"; D2 upregulation in striatum), GABA (damage to striatal GABAergic neurons, PV fast-spiking
  interneurons), reactive oxygen species (blockade -> "upregulating dopamine synthesis and metabolism" -> H2O2 and
  free radicals -> lipid peroxidation); "not mutually exclusive". KEY QUOTES for the design: "increasing the dose of
  antipsychotics often results in initial improvement of TD symptoms, but the effect is only temporary"; "this
  hypothesis cannot explain why TD is often irreversible, even when antipsychotics are stopped"; discontinuation gave
  complete resolution "in 13% of 108 patients"; "patients may experience a temporary worsening of TD symptoms
  (withdrawal-emergent dyskinesia) immediately following dose reduction, caused by increased dopamine stimulation
  resulting from a decrease in dopamine blockade"; anticholinergics: "animal studies indicate that chronic
  administration may increase dopamine D2 receptor sensitivity"; non-DRBA medications (tricyclics, SSRIs, lithium):
  "the evidence for a causal relationship ... is weak" (bears on the three kept inducers with no DRD2 entry:
  doxepin, fluoxetine, venlafaxine). Caveat: the article says it is part of a journal supplement ("the first article
  of this supplement"); whether supplement articles were refereed is not stated where read, so it is cited with
  Teo 2012 or Stegmayer 2018 beside it.
- Aronson & Ferner 2003 FULL TEXT read at https://pmc.ncbi.nlm.nih.gov/articles/PMC274067/ (reader; robots allowed;
  saved 021dd3b2e9344e6b.html; the PubMed full-text tool returned no text and Europe PMC's fullTextXML answered 500
  twice, a transient). Time-dependent reactions: "rapid, first dose, early, intermediate, late, and delayed". "Early
  reactions occur early in treatment then abate with continuing treatment. These are adverse drug reactions to which
  patients develop tolerance". "Late reactions occur rarely or not at all at the beginning of treatment, but the risk
  increases with continued or repeated exposure. Examples include many of the adverse effects of corticosteroids and
  tardive dyskinesia with dopamine receptor antagonists. Withdrawal reactions are late reactions that occur when a
  drug is withdrawn or its dose is reduced after prolonged treatment." "Delayed reactions are observed some time
  after exposure, even if the drug is withdrawn before the reaction appears." This is the label-side taxonomy the
  candidate readings are mapped onto.
  Next: PK/PD model families (tolerance, feedback, pool, transit); supersensitivity during ongoing treatment (Samaha,
  Kapur); D2 upregulation in humans; FAERS time-to-onset fields and methods.

Exposure-duration models of pharmacology (5 December 2026):
- Mager, Wyska, Jusko 2003, Drug Metab Dispos 31(5):510-8, PMID 12695336, doi 10.1124/dmd.31.5.510 (review; abstract
  only; saved 3299c0b70230e532.txt): "classic as well as contemporary approaches"; MeSH includes Drug Tolerance,
  Signal Transduction. Abstract carries no model list; cite only for the existence of the families, with the primary
  sources beside it.
- Gårdmark, Brynne, Hammarlund-Udenaes, Karlsson 1999, Clin Pharmacokinet 36(2):145-67, PMID 10092960, doi
  10.2165/00003088-199936020-00005 (abstract only; saved f508ccdf547968aa.txt). Seven empirical tolerance models
  ("noncompetitive antagonist model, partial agonist model, reverse agonist model, direct moderator model, indirect
  moderator model, pool model and adaptive pool model"). "The effect-time course of each and every data set could be
  described well by at least 2 different empirical tolerance models ... without additional knowledge or assumptions,
  it is unlikely that reliable mechanistic information can be deduced from the mere fact that 1 (or more) of these
  models can describe the data." => a time course does not identify the tolerance mechanism; the mechanism has to
  come from the physiology the graph holds.
- Gabrielsson, Peletier 2008, AAPS J 10(1):70-83, PMID 18446507, PMC2751452, doi 10.1208/s12248-008-9007-x. FULL
  TEXT read at https://pmc.ncbi.nlm.nih.gov/articles/PMC2751452/ (reader; saved cc654d2c71dc8132.html; Europe PMC
  fullTextXML answered 500). Model: response R with zero-order production k_in and first-order loss k_out; a
  moderator M with "build-up ... k_tol · R and loss ... k_tol · M" that "acts via inhibition of k_in" ("reduce the
  production of R by a factor 1/M") or stimulation of k_out. "Case (i) k_tol << k_out: In this case the moderator
  changes slowly compared to the response. Thus for an initial period M(t) ≈ M0 ... the response quickly rises to a
  level that is almost equal to R_top"; on washout "R_min → R_bottom as k_tol → 0". So the literature's own slow-
  moderator limit has three plateaux: R_top (moderator still at baseline), R_ss (moderator adapted), R_bottom
  (input removed, moderator still adapted): three steady states of sub-systems, no rate needed to place them.
- Gabrielsson, Peletier 2007, Eur J Pharm Sci 32(2):85-104, PMID 17689227, doi 10.1016/j.ejps.2007.06.001 (abstract
  only; saved 64f9accb701d7d37.txt): overshoot and rebound patterns for stimulation/inhibition of production/loss.

Supersensitivity under continued exposure, and receptor number in humans (abstracts read 5 December 2026):
- Samaha, Seeman, Stewart, Rajabi, Kapur 2007, J Neurosci 27(11):2979-86, PMID 17360921, PMC6672560, doi
  10.1523/JNEUROSCI.5416-06.2007 (rat; abstract only; saved 9fbab53a70d6cf78.txt): "during ongoing treatment with
  clinically relevant doses, haloperidol and olanzapine progressively lose their efficacy"; "Treatment failure
  occurred despite high levels of dopamine D2 receptor occupancy ... and was at least temporarily reversible by an
  additional increase in antipsychotic dose"; "tolerance to the ability of haloperidol to increase basal dopamine and
  dopamine turnover on one side, and 20-40% increases in D2 receptor number and 100-160% increases in the proportion
  of D2 receptors in the high-affinity state". => adaptation has at least three arms (presynaptic tolerance, receptor
  number, receptor affinity state); number alone is the smallest.
- Turrone, Remington, Kapur, Nobrega 2003, Neuropsychopharmacology 28(8):1433-9, PMID 12838271, doi
  10.1038/sj.npp.1300233 (rat; abstract only; saved 5c05b9f179160879.txt): 8 weeks haloperidol; minipump occupancies
  57/70/88%; daily injection 83-94% peak, 0-17% trough; "43% of rats given 0.25 and 1 mg/kg/day of HAL via minipump
  developed high VCMs compared to only 8%" by injection; "D2 occupancy levels induced by chronic HAL must be high and
  sustained through the day". => the adaptive state follows time-averaged (sustained) occupancy, not the peak: support
  for "a slow state driven by integrated occupancy" and against a peak-driven one.
- Turrone et al. 2005, Biol Psychiatry 57(4):406-11, PMID 15705357, doi 10.1016/j.biopsych.2004.10.023 (rat; abstract
  only; saved 12b9aaeb8710c386.txt): same for olanzapine: minipump (51% occupancy) gives VCMs, daily injection (94%
  peak) does not.
- Silvestri et al. 2000, Psychopharmacology 152(2):174-80, PMID 11057521, doi 10.1007/s002130000532 (human PET, n=9;
  abstract only; saved 5a109e634f795298.txt): 14 days after withdrawal, D2 binding potential up 34% (37% conventional,
  31% novel) against antipsychotic-naive controls; "the patients showing the highest degree of D2 receptor
  upregulation (98%) developed severe and persistent TD shortly after being started on a new antipsychotic with low
  affinity for D2 receptors". Small sample; the control is between subjects.

Labels with onset or duration (5 December 2026):
- openFDA drug/event field reference, https://open.fda.gov/fields/drugevent.yaml (reader; no robots file served; saved
  996b436e63a25bb4.txt) and https://open.fda.gov/apis/drug/event/searchable-fields/ (saved 1d44ca634861b936.html).
  Per-report fields: `drugstartdate`, `drugenddate`, `drugtreatmentduration` (+ unit), `drugcumulativedosagenumb`
  ("The cumulative dose taken until the first reaction was experienced"), `actiondrug` (1 withdrawn, 2 dose reduced,
  3 dose increased, 4 not changed), `drugadditional` ("Dechallenge outcome information—whether the event abated after
  product use stopped or the dose was reduced"), `drugrecurreadministration` (rechallenge), `reactionoutcome`. No
  reaction-onset date field was found in the YAML. The project's FAERS fetch uses count queries only, so none of
  these is held; licence of openFDA data is already in docs/data_sources.md (not re-verified here).
- Qing, Ye, Wei, Yang 2025, BMC Pharmacol Toxicol 26(1):41, PMID 39985106, PMC11846250, doi
  10.1186/s40360-025-00872-9 (open access; full-text XML saved 43f3421db0aee513.txt; methods read by search): the raw
  FAERS quarterly files hold "therapy timelines (THER)" beside DEMO, REAC, OUTC, DRUG, RPSR, INDI; time to onset
  modelled by Weibull; median 40.5 days for deutetrabenazine reports.
- Cornelius, Sauzet, Evans 2012, Drug Saf 35(7):599-610, PMID 22702641, doi 10.2165/11599740-000000000-00000
  (abstract only; saved 09ceddfa8679c24b.txt): Weibull shape parameter test; "The rate of occurrence of ADRs after
  starting a drug will depend upon the causal mechanism and therefore will often vary with time"; "most powerful at
  detecting signals that occur shortly after starting treatment". Sauzet et al. 2013, Drug Saf 36(10):995-1006, PMID
  23673816, doi 10.1007/s40264-013-0061-7 (abstract only; saved 49e860da75b47517.txt): success "may depend on the
  reporting time accurately reflecting the true event onset time".
- Mao et al. 2025, J Affect Disord 390:120064, PMID 40816367 (abstract only; not saved; not used beyond showing that
  FAERS time-to-onset with the Weibull shape is in current use: "median time-to-onset (TTO) ... 59 days (IQR 1-503)").
- ClinicalTrials.gov: REFUSAL. `https://clinicaltrials.gov/api/v2/studies/NCT02274558?...` was refused by the site's
  robots file for the reader (5 December 2026); respected. Second source: the Clinical Trials connector,
  `get_trial_details` NCT02274558 (KINECT 3): outcome `time_frame` strings "Baseline and Week 6", "Week 6"; design
  "6 weeks ... additional 42 weeks ... Final follow-up assessments will be conducted 4 weeks after the last dose".
  So outcome time frames are free text holding an assessment week, and a post-treatment follow-up window exists in
  some trials. The repository's parser keeps the adverse-event module's `timeFrame` per study
  (`clinical_trial_adverse_events.py`, `study_descriptors`).
  Next: local count of withdrawal/rebound/tolerance terms in SIDER 4.1 and OnSIDES raw files (main checkout);
  references.bib holdings for MDL and adaptation motifs; Burt 1977 abstract; then write the record.
- Burt, Creese, Snyder 1977, Science 196(4287):326-8, PMID 847477, doi 10.1126/science.847477 (already in
  references.bib as burt1977antischizophrenic; abstract re-read through Europe PMC, saved 6cb7f011081e4c6d.txt):
  "Chronic treatment of rats with the neuroleptic drugs haloperidol, fluphenazine, and reserpine elicits a 20 to 25%
  increase in striatal dopamine receptor binding".
- None of the 17 new sources is in docs/references.bib (grep by DOI, 0 hits). Held and reused: burt1977,
  hendrich2008pharmacological, dayneka1993comparison, jusko1994physiologic, porchet1988pharmacodynamic,
  yi2000robust, ma2009defining, kokotovic1986singular, segel1989quasi, rissanen1978modeling, ransom2000activity,
  hubel2014dynamics, cressman2009influence, correll2008tardive.

## Step 3 (local measurements and checks; no graph read)

- `chronic_exposure_design_2026-12-05_sider_time_typed_terms.py` (+ `.txt` output), on the raw SIDER 4.1 file
  `data/raw/sider_4.1/meddra_all_se.tsv.gz` of the main checkout, 5 December 2026: preferred terms naming a time
  course. SIDER-wide: Drug withdrawal syndrome 57 compounds, Withdrawal syndrome 46, Tardive dyskinesia 42, Drug
  dependence 33, Dependence 28, Drug tolerance 16, Drug withdrawal convulsions 5, Withdrawal hypertension 4, Rebound
  effect 2, Tachyphylaxis 2. Among the 110 rows of `configs/centrally_acting_drugs.csv` with verdict `admitted` (a
  stand-in, NOT the 230 compound perturbations of v5): 48 carry at least one such term; Drug withdrawal syndrome 20,
  Withdrawal syndrome 17, Tardive dyskinesia 22. The pattern also caught three terms that are not time courses of
  this kind (Carbohydrate tolerance decreased, Withdrawal bleed, Abnormal withdrawal bleeding).
- `chronic_exposure_design_2026-12-05_three_plateaux_check.py` (+ `.txt`): the Gabrielsson-Peletier moderator model
  integrated with k_tol/k_out about 1e-4 sits within 0.5% of R0*S (acute), R0*sqrt(S) (adapted), R0/sqrt(S)
  (withdrawal) for S = 0.2, 0.5, 2, 4, and returns to baseline; the linear loop with gain kappa gives -x,
  -x/(1+kappa), +kappa*x/(1+kappa). A toy; test values; no graph.
- Code state at this checkout (8d0137fd): `linear_response_encoder.py` still runs the damped iteration (damping 0.5,
  `max_propagation_steps`); `exposure_ramp.py` is the prototype of item 40; no root-finder inside the encoder here.
  So "as built" = damped rounds to a tolerance; "as decided" = root-finder (9.157) and ramp (9.153, with 37f).
  Next: write the record, section by section.

## Step 4 (writing)

- Record sections 0-4 written (the answer in brief; what changed since 7 November; physical time; the owner's proposal
  re-read; the pharmacology families and which sit on the graph). Next: sections 5 (candidate designs and MDL cost),
  6 (labels, module bearing), 7 (the return count, specified not measured), 8 (tardive dyskinesia accounts and the
  extracellular clearance), 9 (recommendation), 10 (owner questions), 11 (sources, refusals), 12 (bibliography).
- Record sections 5-7 written (candidate designs A-G; MDL cost table; labels and the SIDER count; module bearing under 9.158; the return count specified). Next: 8 (tardive dyskinesia accounts; extracellular clearance), 9 (recommendation), 10-12.
- Europe PMC fullTextXML retried at 16:52 UTC for PMC2751452 and PMC274067: HTTP 500 again (transient per the reader);
  both articles had been read at pmc.ncbi.nlm.nih.gov.
- Record sections 8-12 written (accounts of tardive dyskinesia; the extracellular clearance class; recommendation:
  plateau readings in stages; nine questions for the owner; sources, refusals; 18 proposed bibliography entries).
  Two anchored corrections to sections 0 and 3 so the summary matches section 9 (acute family joins the maximum;
  lowered family reported beside it first, then a per-symptom gate).

## State at the end of the pass (5 December 2026)

Complete. Not registered in `configs/documentation_registry.json` (the brief: do not register), not pushed.
`docs/references.bib` untouched. Not done, and why: the return count of item 11 (no built graph on the container);
FAERS field completeness (no per-report fetch exists); the item 12 question of which receptors adapt.
