# Progress log: receptor-number plasticity design pass (item 12, decision 9.118), 5 December 2026

Model: Fable 5.2 (claude-fable-5-2). Worktree `agent-a500ee98123344dfd`. Saved pages:
`data/raw/public_pages/receptor_plasticity_2026-12-05/` of the main checkout.

## Step 1 (start)
- Read row 9.118 of `docs/open_decisions.md` whole. Next: item 12 of the queue, the TD construct record, the item 11
  record in worktree `agent-a0f343b033db06262`, then 9.153, 9.157, 9.81, 9.158 and amendment items 37f and 40.

## Step 2 (repository reading done)
- Read: item 12 and item 11 of the queue; the TD construct record (section 5: 38 compounds on `PROTEIN:DRD2`, 28 at
  sign -1, v5 graph of 5 Nov, measured 7 Nov); the item 11 record whole (plateau readings: acute / adapted / lowered;
  its limit: a linear negative loop cannot overshoot; number alone is 9-28% of blockade in its illustrative sum);
  rows 9.81, 9.153, 9.157, 9.158; amendment items 37f, 37g (D2 headroom 8.1, bounds 3.8-11.5) and 40.
- `docs/nonlinearity_inventory.md` case 4: receptor adaptation "a state-dependent gain, so a product of two states".
  `docs/records/2026-10/missing_physiology_review.md`: 94 of 116 GRK/arrestin edges into GPCR genes at +1; "no closed
  adaptation loop for any psychiatric receptor" (graph_full_neuronal, 14 Oct: history).
- Stand-in for "receptors the perturbations enter at": `configs/centrally_acting_drugs.csv`, 110 admitted rows, 159
  distinct mechanism targets. Counts: DRD2 19, HTR2A 16, HTR2C 10, GABA_A subunits 8-10 each, L-type Ca channels 10,
  DRD3 9, DRD4 9, OPRM1 8, SCN 6, SLC6A4 4, HTR1A 4, SLC6A2 4, HRH1 4, ADRB1 4, ADRA2A-C 3, ADRB2 3, NMDA 2-3,
  adenosine 2, CHRNA4/B2 1. Not the v5 entry table (not on this container).
- Next: literature through the PubMed connector, each confirmed against Europe PMC with the reader.

## Step 3 (first PubMed batch; abstracts through the connector, 5 Dec 2026)
- PMID 18688210 Ginovart et al. 2009 Neuropsychopharmacology 34(3):662-71, doi 10.1038/npp.2008.116. Cat, haloperidol
  4 weeks, [11C]raclopride PET with Scatchard. Continuous 80% occupancy: striatal D2 up 35+/-5% at 1 week of
  withdrawal, 20+/-3% at 2 weeks. Continuous 60% or transient 80%: no upregulation, no tolerance. => a threshold, and
  a decay over about weeks after stopping.
- PMID 32574 Muller & Seeman 1978 Psychopharmacology 60(1):1-11, doi 10.1007/BF00429171 (review). "a single dose of a
  neuroleptic can elicit dopaminergic supersensitivity in animals"; "persists for a period proportional to the lenght
  of the neuroleptic treatment".
- PMID 21402722 Tadokoro et al. 2012 Schizophr Bull 38(5):1012-20, doi 10.1093/schbul/sbr006, PMC3446226. Rat, minipump
  14 d; haloperidol raised striatal D2 density and methamphetamine locomotion, aripiprazole did not differ from vehicle;
  HAL-HAL > HAL-VEH > HAL-ARI > VEH-VEH. => the drive is net signalling, not occupancy.
- PMID 6251550 Peroutka & Snyder 1980 Science 210(4465):88-90, doi 10.1126/science.6251550. Rat frontal cortex;
  "Long-term, but not short-term, antidepressant treatment decreases the numbers of both serotonin and beta-adrenergic
  receptors"; no magnitude in the abstract.
- PMID 11750789 Gray & Roth 2001 Brain Res Bull 56(5):441-51, doi 10.1016/s0361-9230(01)00623-2 (review):
  "the paradoxical phenomenon of 5-HT(2A) receptor down-regulation by chronic treatment with antidepressants and
  antipsychotics"; "antagonist-induced internalization". => 5-HT2A does not follow the homeostatic sign.
- PMID 11136637 Meyer et al. 2001 Am J Psychiatry 158(1):78-85, doi 10.1176/appi.ajp.158.1.78. Human, n=19,
  paroxetine 20 mg 6 weeks, [18F]setoperone PET: 10% decrease in cortical BP at age 20-30, no change at 30-40.
- Next: beta-adrenoceptor, GABA_A, then other entry receptors, turnover half-lives, atlas of receptor densities.

## Step 4 (second PubMed batch: beta-adrenoceptor and GABA_A)
- PMID 197419 Banerjee et al. 1977 Nature 268:455-6, doi 10.1038/268455a0: NO ABSTRACT in PubMed; nothing quoted from
  it. PMID 199185 Glaubiger & Lefkowitz 1977 BBRC 78(2):720-5, doi 10.1016/0006-291x(77)90238-8 (rat myocardium):
  NO ABSTRACT; title only. Need a second source with numbers for the brain beta-receptor decrease.
- PMID 6102572 Aarons et al. 1980 J Clin Invest 65(5):949-57, doi 10.1172/JCI109781, PMC371424. Human lymphocytes,
  propranolol 160 mg/d for 8 d: density up 43+/-4% by day 5; plasma cleared within 24 h of stopping; density "did not
  return to pretreatment level for several days"; orthostatic heart-rate change raised in the first 48 h after
  withdrawal. => the withdrawal case for the lowered reading, in man, peripheral cell.
- PMID 2839660 Miller et al. 1988 JPET 246(1):170-6 (no DOI in PubMed). Mouse, lorazepam by osmotic pump, 14 d.
  Tolerance (rotarod) mostly between days 4 and 7; benzodiazepine-site binding ([3H]Ro15-1788 uptake in vivo) down
  "approximately 50%" in cortex, hypothalamus, hippocampus by day 7; affinity unchanged; muscimol-stimulated chloride
  uptake down at day 7.
- PMID 2455789 Miller et al. 1988 JPET 246(1):177-82 (no DOI). Mouse, lorazepam 2 mg/kg/d 7 d then stopped: binding
  back to control by day 2, ABOVE control at day 4, control by day 7; open-field activity raised at day 4;
  chloride uptake raised at day 4. => an overshoot after withdrawal that a clamp-and-lower reading does not give
  (the receptor passes through control and beyond).
- PMID 6322004 Gallager et al. 1984 Nature 308:74-7, doi 10.1038/308074a0. Rat, diazepam >= 3 weeks: GABA
  subsensitivity (iontophoresis, dorsal raphe), reversed rapidly by Ro15-1788; "without significant changes in
  benzodiazepine binding site density or affinity". DISAGREES with Miller 1988 on number (species, compound, route,
  duration and assay all differ: method-dependent).
- PMID 22536226 Vinkers & Olivier 2012 Adv Pharmacol Sci 2012:416864, doi 10.1155/2012/416864, PMC3321276 (review,
  open access): "there is no convincing evidence..."; "From the large variance in the studies". To read in full text.
- Next: beta-receptor decrease with numbers (Wolfe 1978; Bergstrom & Kellar 1979; Sarai 1978), other entry receptors.

## Step 5 (third PubMed batch: beta numbers, other entry receptors, atlas)
- PMID 213556 Wolfe et al. 1978 JPET 207(2):446-57 (no DOI). Rat cerebral cortex, desipramine 7-21 d: beta-receptor
  density down 35-40% ([125I]IHYP), isoproterenol-stimulated cAMP down 35-45%, EC50 unchanged; "maximal decreases
  being observed within 5 to 7 days"; back to normal "within 7 days after cessation"; blocked by neonatal 6-OHDA;
  propranolol raised density and cAMP response. => both directions, time constant of days, and the drive is the
  transmitter at the receptor (not the compound).
- PMID 220405 Bergstrom & Kellar 1979 JPET 209(2):256-61 (no DOI). Rat, DMI 6 mg/kg/d up to 12 weeks: cortical beta
  density down after 1 week and through 12 weeks; subcortical only after 6 weeks; hippocampus down, striatum not;
  alpha unchanged; "no consistent alteration in the cortical serotonin receptor densities". DISAGREES in wording with
  Peroutka & Snyder 1980 on serotonin receptors (ligand and compound differ; to state beside the row).
- PMID 6283349 Bristow et al. 1982 NEJM 307(4):205-11, doi 10.1056/NEJM198207223070401. Human failing left ventricle
  (n=11 v 6): beta-receptor density down 50-56%, isoproterenol cyclase down 45%. Disease, not a compound; shows the
  agonist-drive direction in human tissue.
- PMID 2982011 Tempel, Gardner, Zukin 1985 JPET 232(2):439-44 (no DOI). Rat, chronic naltrexone: total brain opioid
  receptors up 1.9-fold by day 8, plateau; mu and delta up, kappa and sigma not; back near control in 6 days after
  withdrawal; morphine analgesia enhanced, decaying in parallel.
- PMID 10575045 Benmansour et al. 1999 J Neurosci 19(23):10494-501, doi 10.1523/JNEUROSCI.19-23-10494.1999,
  PMC6782424. Rat, minipump 21 d paroxetine or sertraline: SERT density in CA3 down 80-90% ([3H]CN-IMI
  autoradiography); not with desipramine or phenelzine; SERT mRNA unchanged. => the target of the compound itself
  is lost: an inhibitor that removes its own target (a positive, not a negative, loop on the blockade).
- PMID 3346676 Benwell et al. 1988 J Neurochem 50(4):1243-7, doi 10.1111/j.1471-4159.1988.tb10600.x. Human
  postmortem: smoking raises (-)-[3H]nicotine binding density (no percentage in the abstract). => an AGONIST that
  raises number: the non-homeostatic sign again.
- PMID 36303070 Hansen et al. 2022 Nat Neurosci 25(11):1569-81, doi 10.1038/s41593-022-01186-3, PMC9630096: PET
  atlas of "19 receptors and transporters across nine different neurotransmitter systems", >1,200 people, replicated
  in autoradiography. Baseline density, not plasticity: which nodes have any measurement of number.
- Next: D2 turnover half-life; 5-HT2A turnover; agonist D2 downregulation; human postmortem D2; caffeine/adenosine;
  LSD/5-HT2A agonist; Yatham desipramine PET.

## Step 6 (fourth PubMed batch: turnover, human D2, 5-HT2 second sources, others)
- PMID 2952771 Norman, Battaglia, Creese 1987 J Neurosci 7(5):1484-91, doi 10.1523/JNEUROSCI.07-05-01484.1987,
  PMC6568818. Rat striatum, [3H]spiperone after EEDQ: repopulation fits "a constant rate of receptor production and a
  rate of degradation that was dependent on receptor concentration"; chronic reserpine raised D2 density 21% in mature
  rats with a faster initial recovery. Abstract truncated: the half-life is in the full text (to read).
- PMID 2934516 Battaglia et al. 1986 J Neurochem 46(2):589-93, doi 10.1111/j.1471-4159.1986.tb13008.x. Rat cortex S2
  (5-HT2) after EEDQ 10 mg/kg: about 90% reduction; back to 74% of the original population at 7 days.
- PMID 7808431 Pinto & Battaglia 1994 Mol Pharmacol 46(6):1111-9 (no DOI). Rat cortex after EEDQ: half-lives of
  recovery 124.1 h (5-HT1A) and 212.5 h (5-HT1B); 5-HT2A production and degradation "markedly greater"; control Bmax
  84, 94 fmol/mg (1A, 1B), 79 (agonist-labelled 2A) v 206 (antagonist-labelled 2A).
- PMID 2563750 Kornhuber et al. 1989 J Neural Transm 75(1):1-10, doi 10.1007/BF01250639. Human postmortem putamen, 27 v
  27, [3H]spiperone Scatchard: Bmax and KD raised "only in patients in whom neuroleptic medication had been given
  within a three-month period before death"; KD normal within 2 weeks of withdrawal, Bmax slower; "no difference ...
  between patients with and without movement disorders (tardive dyskinesia or extrapyramidal symptoms)". => in man,
  the number rise does not mark who has TD. Bears on the item 11 record's account 1.
- PMID 10435604 Yatham et al. 1999 Arch Gen Psychiatry 56(8):705-11, doi 10.1001/archpsyc.56.8.705. Human n=10,
  desipramine 3-4 weeks, [18F]setoperone PET: 5-HT2 binding down in all four cortical lobes (no percentage in the
  abstract). Second source, with Meyer 2001, for the human direction.
- PMID 10456233 Shi & Daly 1999 Cell Mol Neurobiol 19(6):719-32, doi 10.1023/a:1006901005925, PMC11545639. Mouse
  cortex, chronic caffeine: A1 adenosine, nicotinic, muscarinic, serotonergic, GABA_A receptors and L-type channels
  all raised (no percentages in the abstract). => adaptation spreads beyond the receptor the compound occupies.
- PMID 1969270 Buckholtz et al. 1990 Neuropsychopharmacology 3(2):137-48 (no DOI). Rat cortex, LSD 5 d: 5-HT2 binding
  down, evident within 3 days, present 48 h and gone 96 h after the last dose; other receptors unchanged.
- PMID 23321159 Williams et al. 2013 Pharmacol Rev 65(1):223-54, doi 10.1124/pr.112.005942, PMC3565916 (review):
  "large gaps in understanding the molecular processes responsible for loss of MOR function after chronic exposure".
- Next: full texts for Norman 1987 (D2 half-life), Tadokoro 2012 (D2 magnitude), Vinkers 2012 (GABA_A); then
  Europe PMC confirmation of every record with the reader.

## Step 7 (full texts tried)
- PMC6568818 (Norman 1987): the connector returned no full text ("PMC sent no full text"). D2 turnover half-life NOT
  read; PMID 6587399 Leff, Gariano, Creese 1984 PNAS 81(12):3910-4, doi 10.1073/pnas.81.12.3910, PMC345332: abstract
  gives no number either (slower turnover with age; protein synthesis needed; reserpine speeds recovery).
- PMC3446226 (Tadokoro 2012) FULL TEXT read through the connector. [3H]raclopride saturation binding on striatal
  homogenate, 7th day after pump removal. Experiment 1b (n=5): HAL Bmax "averaged 153% and 126% higher" than VEH and
  ARI. Experiment 2b (n=4): HAL-HAL "averaged 240% and 97% higher" than VEH-VEH and HAL-ARI; HAL-ARI 49% lower than
  HAL-HAL. Kd no pairwise difference. Locomotion to methamphetamine: HAL about 80% more than VEH. DISAGREES in size
  with Burt 1977 (20-25%), Samaha 2007 (20-40%), Ginovart 2009 (35%), Silvestri 2000 (34%): a 2.5- to 3.4-fold
  number against 1.2- to 1.4-fold. Method-dependent (ligand, homogenate, dose, small n); recorded beside the row.
- Next: Europe PMC confirmation with the reader, one request a second; then write the record.

## Step 8 (code and a count; nothing on a graph)
- `mechanistic_pathway_learning/graph/neurotransmission_regulation.py` docstring: each receptor gene becomes an
  activation node `RCPT_<gene>`; "the gene feeds it (member_of, +1) and so does its endogenous ligand outside the cell
  (activates, +1; the linearisation of occupancy x expression around baseline is the sum of the two)". So the graph
  already takes amount x occupancy as a sum to first order, with the gene as the amount input. An adaptive edge would
  run from `RCPT_<gene>` back to an amount input. Whether a compound's entry node (`PROTEIN:DRD2`) and `RCPT_DRD2` are
  the same state cannot be checked without the built graph.
- SIDER count split by entry receptor class (script and output beside the record,
  `receptor_plasticity_design_2026-12-05_sider_terms_by_entry_receptor.py/.txt`; raw SIDER 4.1 and
  `configs/centrally_acting_drugs.csv`, 110 admitted, 109 in SIDER). Withdrawal or rebound term: DRD2 5 of 19, HTR2A
  7 of 16, GABR* 5 of 9, ADRB 0 of 4, OPRM1 8 of 8, SLC6A4 0 of 4, ADRA2 3 of 3, CHRNA4/B2 1 of 1. Tardive
  dyskinesia: DRD2 16 of 19, HTR2A 13 of 16. The GABR list holds flumazenil and the OPRM1 list naltrexone: antagonists
  whose "withdrawal" is precipitated in a person adapted to another compound, not their own lowered state.
- Arithmetic worked for the record (fractional reading, signal = amount x unblocked share): at 80% blockade and +35%
  amount (Ginovart), adapted signalling is 1.35 x 0.2 - 1 = -0.73, a rescue of 0.07 of 0.80 (9%); the additive
  first-order form gives -0.45 (a rescue of 0.35), five times too much. Lowered to zero exposure: +0.35.
- Europe PMC confirmation running in the background (26 records, about 20 s each under the host's crawl delay).
- Next: write the record section by section.

## Step 9 (STOPPED: model fell back from Fable)
- While writing the record (section 2.4), the session's model changed from Fable 5.2 to Opus 4.8. Per CLAUDE.md and
  the pass brief, research is not continued on the fallback model. The pass stops here.
- On disk: this log; the record through section 2.4 (cut mid-row in the GABA_A table; Miller et al. 1988 PMID 2839660
  is the row); the SIDER-by-receptor script and output; and the Europe PMC confirmation pages in
  data/raw/public_pages/receptor_plasticity_2026-12-05/ (background job bk14dwb4w was still running at the stop).
- A Fable pass resumes from here: finish section 2.4 (GABA_A: Miller 1988 I and II, Gallager 1984, Vinkers 2012),
  then sections 2.5-2.7 (opioid, SERT, nicotinic, adenosine/caffeine; the number x occupancy product arithmetic),
  section 3 (the three designs), 4 (product vs sum), 5 (which nodes have any measurement; priors), 6 (SIDER counts,
  already computed), 7 (saturation 9.81/37f and modules 9.158), 8 (the graph count owed), 9 (recommendation),
  10 (where it disagrees with item 11), 11 (sources + Europe PMC), 12 (bibliography entries). All source readings
  are in this log with PMIDs, DOIs, PMCIDs and quotes.
