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

## Step 10 (RESUMED on Fable 5.2, 5 December 2026, a new pass; the owner: "resume item 12")
- Read first, as the rule for restarted passes asks: this log, the record through section 2.4, the SIDER output, and
  the saved pages. The item 11 record is now on `main` (`origin/main:docs/records/2026-12/chronic_exposure_design_2026-12-05.md`);
  re-read its sections 0, 4.2-4.3, 5, 6, 8, 9, 10.
- Saved pages checked against the records of steps 3-7: 29 pages, each a Europe PMC core record with hitCount 1, one
  per PMID, all 29 PMIDs of this log present (32574, 197419, 199185, 213556, 220405, 1969270, 2455789, 2563750,
  2839660, 2934516, 2952771, 2982011, 3346676, 6102572, 6251550, 6283349, 6322004, 6587399, 7808431, 10435604,
  10456233, 10575045, 11136637, 11750789, 18688210, 21402722, 22536226, 23321159, 36303070). So the background job
  did finish (last page 17:07:30Z). Authors, journal, year, volume, issue, pages agree with the log for all 29.
  Europe PMC holds no abstract for 197419 and 199185 (as PubMed). Europe PMC gives a DOI where PubMed gave none for the
  six JPET papers and Pinto 1994 (retro-registered 10.1016/s0022-3565(25)... and 10.1016/s0026-895x(25)09858-x);
  none for Buckholtz 1990.
- Every quotation in sections 2.1-2.3 was matched by script against the saved Europe PMC abstracts: all found, except
  those marked in the record as taken from the item 11 record (Burt, Samaha, Silvestri) and from the Tadokoro full
  text (connector; no saved copy).
- Carried over from the stopped pass's transcript (its report was written on Opus after the fallback, so every point is
  a lead to check, not a finding): drive = net signalling; product not sum; amount node + gain in a second pass;
  limits (number not the whole; TD a poor first test; drive+response measured for D2 only; amount proportional to its
  receptor in the adapted linear reading); default for unmeasured nodes not specified.
- Two things in the record's header to correct: "on Fable throughout; no fallback occurred" is false for the first
  pass; and the item 11 record is on `main` now.
- Next: D2 turnover half-life (Norman 1987 and Leff 1984 full texts through Europe PMC with the reader; a second source).

## Step 11 (D2 turnover half-life: full-text routes through the reader, 19:03-19:05Z)
- `www.ebi.ac.uk/europepmc/webservices/rest/PMC6568818/fullTextXML` (Norman 1987): HTTP 500 twice (transient by the
  reader's classing; Europe PMC lists the article as not open access, so its XML service may simply not serve it).
  Same for `.../PMC345332/fullTextXML` (Leff 1984): HTTP 500.
- `europepmc.org/articles/PMC6568818?pdf=render` and `.../PMC345332?pdf=render`: robots file disallows; left unread.
- `www.jneurosci.org/content/jneuro/7/5/1484.full.pdf`: HTTP 403, a refusal; respected.
- Next: the PubMed connector's full text for PMC345332; then a second source with the number in its abstract.

## Step 12 (D2 turnover half-life FOUND in two independent abstracts; connector then Europe PMC, 19:10Z)
- PubMed connector full text for PMC345332 and PMC6568818 again: "PMC sent no full text" for both. So Norman 1987's
  and Leff 1984's own numbers stay unread (routes tried: connector; Europe PMC fullTextXML, 500; Europe PMC PDF render,
  robots; jneurosci.org PDF, 403). Second sources sought and found:
- PMID 3156659 Neve, Loeschen, Marshall 1985 Brain Res 329(1-2):225-31, doi 10.1016/0006-8993(85)90528-1. Rat
  striatum, [3H]spiroperidol after EEDQ 10 mg/kg i.p.: "Recovery ... occurred at a rate of approximately 9% of
  control binding per day"; "the receptor degradation rate constant in the denervated striatum (0.0054/h) was equal
  to that in the intact striatum (0.0052/h). Thus, only the receptor reappearance rate was elevated in the denervated
  striatum (3.8 fmol/mg protein/h) relative to the intact striatum (2.8 fmol/mg protein/h)". => half-life
  ln2/0.0052 = 133 h = 5.6 d (this pass's arithmetic); time constant 1/k = 192 h = 8.0 d. Denervation raises number
  by PRODUCTION (x1.36), degradation unchanged; steady state r/k 538 -> 704 fmol/mg, +31% (arithmetic).
  Saved 3881c01bf5e4bdf8.txt.
- PMID 9863137 Zou, Cai, Jin 1996 Zhongguo Yao Li Xue Bao (Acta Pharmacol Sin) 17(6):485-9, no DOI. Rat striatum,
  EEDQ; vehicle D2: "k = 0.0049.h-1; r = 1.10 pmol.h-1/g protein", half time of recovery 141.4 h (5.9 d); after
  (-)-stepholidine 20 mg/kg/d x 21 d: D2 density +43.7%, k = 0.0082, r = 2.65, half time 84.5 h. D1 vehicle 144.4 h.
  => a second laboratory, same method family, agrees: about 0.005 /h, 5.6-5.9 d. And here the rise is by production
  (x2.4) partly offset by faster degradation (x1.67); r/k ratio 1.44 = the +43.7% (arithmetic). Saved 8c016b526c5dcc2f.txt.
- PMID 9153003 Dewar, Paquet, Reader 1997 Neurochem Int 30(6):613-21, doi 10.1016/s0197-0186(96)00069-1: D1 recovery
  half-life 53 h in controls ([3H]SCH23390); no D2 number in the abstract ("No differences ... D2"). Saved fd32c2711e336f02.txt.
- PMID 3320818 Fuxe et al. 1987 Neurosci Lett 81(1-2):183-7, doi 10.1016/0304-3940(87)90362-4: D1 k 0.0163-0.0315 /h
  by autoradiography; "considerably faster turnover than the D2 receptor". DISAGREES with Zou 1996's D1 (k 0.0048,
  144 h) and Dewar's 53 h: method-dependent (autoradiography v homogenate; ligand). Saved bc1fda6c9588a831.txt.
- PMID 1674586 Levesque & Di Paolo 1991 Mol Pharmacol 39(5):659-65: no number for D2 in the abstract; not used.
- Consistency check: Ginovart's two points (35% at 1 wk, 20% at 2 wk after stopping) give a half-life of about 9 d;
  the EEDQ turnover gives 5.6-5.9 d in rat. Same order; different species and method (method-dependent).
- Next: second sources for the single-source rows (opioid, SERT, nicotinic, adenosine).

## Step 13 (second sources for the single-source rows; abstracts through the PubMed connector, 5 Dec 2026)
- OPIOID. PMID 3020228 Yoburn, Nunes, Adler, Pasternak, Inturrisi 1986 JPET 239(1):132-5. Mouse, naltrexone pellet
  8 d: "a 41% [3H][D-Ala2-D-Leu5]enkephalin and 55% [3H] [D-Ala2-MePhe4-Gly(ol)5]enkephalin increase in radiolabeled
  opioid binding"; morphine analgesic potency and lethality "increased 2.5 times"; "Treatment for 1 day did not
  produce any significant increases". Second laboratory for Tempel 1985's direction and days-scale; size DISAGREES
  (1.4-1.55-fold v 1.9-fold): species, ligand, dose differ; method-dependent.
- ADENOSINE. PMID 3003150 Green & Stiles 1986 J Clin Invest 77(1):222-7, doi 10.1172/JCI112280, PMC423330. Rat cortex,
  0.1% caffeine 28 d: A1 receptors "all ... shifted to the high affinity state" (33% in controls), "a 35% enhancement"
  of A1-mediated cyclase inhibition; beta-receptors 233 -> 190 fmol/mg (-18%, arithmetic). An affinity-state change,
  not number. PMID 2989634 Chou et al. 1985 Life Sci 36(24):2347-58, doi 10.1016/0024-3205(85)90325-x: rat reticular
  formation, 5-10 mg/kg/d 2 wk: "an increase in the number of binding sites for [3H]-CHA ... without any change in
  receptor affinity" (no size). PMID 1846425 Holtzman, Mante, Minneman 1991 JPET 256(1):62-8: rat cortex, 60-75
  mg/kg/d, complete tolerance, "no differences ... in number and affinity of adenosine binding sites"; "up-regulation
  of adenosine receptors is not the mechanism of tolerance". DISAGREES with Shi & Daly 1999 and Chou 1985 on number.
- NICOTINIC. PMID 10336551 Perry, Davila-Garcia, Stockmeier, Kellar 1999 JPET 289(3):1545-52. Human postmortem,
  smokers v non-smokers: [3H]epibatidine and [3H]cytisine binding "significantly higher (250-300%)" in prefrontal and
  temporal cortex homogenates; autoradiography "300 to 400% of control"; hippocampus 160-290% of control. Second
  laboratory for Benwell 1988's direction, with sizes.
- SERT. PMID 8182457 Pineyro, Blier, Dennis, de Montigny 1994 J Neurosci 14(5 Pt 2):3036-47,
  doi 10.1523/JNEUROSCI.14-05-03036.1994, PMC6577511. Rat, paroxetine 10 mg/kg/d 21 d, 48 h washout: [3H]paroxetine
  "Bmax values were reduced by 70% and 60% in hippocampal and cortical membranes", Kd unchanged; [3H]5-HT uptake down
  50% and 60%. Independent laboratory (McGill) for Benmansour 1999 (80-90%, autoradiography). Also PMID 14744474
  Benmansour et al. 2004 Biol Psychiatry 55(3):313-6, doi 10.1016/s0006-3223(03)00676-0: desipramine lowers NET
  binding and uptake, paroxetine does not, NET mRNA unchanged (same laboratory as Benmansour 1999: one source with it).
  PMID 16650830 Gould 2007 (same laboratory again): not used.
- PMID 12242088 Gullapalli & Ramarao 2002: not used (calcium channels).
- Europe PMC confirmation of the seven new records run with the reader (output in the next step).
- Next: finish section 2.4 and write on.

## Step 14 (full texts saved; an alpha-2 look; 19:07-19:12Z)
- Europe PMC confirmations of the seven records of step 13 saved: 3020228 (035aa24e916e83cf), 3003150
  (586cd72a9b2185c1), 2989634 (0b1885138940d704), 1846425 (2591a04d7c0a769b), 10336551 (3e8d2bc5418dd651), 8182457
  (af4c3222e9226c22), 14744474 (dc164426adf722de). Fields agree with PubMed. So 40 Europe PMC records in all.
- Vinkers & Olivier 2012 FULL TEXT (PMC3321276, Europe PMC fullTextXML, saved bda6307e1b2eb505.txt). Quotes:
  "the majority of the studies essentially do not show any significant difference in subunit expression"; "a general
  central downregulation or even consistent region-specific changes in GABA A receptor expression after chronic
  benzodiazepine use are not supported by the literature"; of Gallager 1984: "a 50% decrease in the GABA enhancement
  of benzodiazepine-binding without significant changes in benzodiazepine-binding site density or affinity";
  "the observed uncoupling after chronic benzodiazepine treatment is rapidly reversed by a brief exposure in vivo to
  the benzodiazepine antagonist flumazenil"; "tolerance and withdrawal symptoms may constitute separate entities".
  => the review sides with Gallager, against a general fall in number; the adaptation it holds best supported is
  uncoupling (a change of gain without a change of number).
- Tadokoro 2012 FULL TEXT now saved (PMC3446226, 632eca97d03fe595....txt); the Bmax quotations of step 7 found in it
  ("averaged 153% and 126% higher"; "averaged 240% and 97% higher"; "an average of 49% lower"). **It did not measure
  occupancy** (the word occurs only for Kapur's dosing argument), and it says "it is still controversial whether ARI
  is a D 2 receptor partial agonist". So "aripiprazole occupied D2 and did not raise it" (record 0.3, and the stopped
  pass's lead) overstates: occupancy under aripiprazole is assumed from the dose, not measured there. The stronger
  evidence that signalling drives D2 number is depletion and denervation (Norman 1987, Leff 1984, Neve 1985), where
  no compound sits on the receptor.
- Alpha-2 (the class with a withdrawal term on 3 of 3 admitted compounds): PMID 2176517 Hamilton et al. 1990 Br J Clin
  Pharmacol 30 Suppl 1:131S-134S, doi 10.1111/j.1365-2125.1990.tb05484.x, PMC1368114: rabbit, clonidine 6 d by
  minipump "decreased binding in hindbrain" ([3H]yohimbine); a journal supplement, review status not determined, so
  not cited alone. PMID 2867226 Cerrito & Preziosi 1985 J Neurosci Res 14(4):423-31: yohimbine or mianserin 12 d,
  autoreceptor function up in hypothalamus, [3H]p-aminoclonidine binding "the same as in controls". PMID 2847126 Pilc
  1987 (review): not used. => alpha-2: one usable primary source a side; no edge under the two-source rule.
- Compounds behind two SIDER zeros (read from `configs/centrally_acting_drugs.csv`, admitted rows; this line was first
  written before the output was read and named wrong compounds, corrected at once): ADRB = metoprolol, oxprenolol,
  pindolol, propranolol; SLC6A4 = "Lu" (the file's `drug` field as it parses), amoxapine, trazodone, vilazodone. So
  the SLC6A4 class of the SIDER count holds no selective serotonin reuptake inhibitor.
- Next: correct the header and section 0 at the end; finish 2.4; write 2.5-2.7; arithmetic script.

## Step 15 (record: sections 2.4-2.7 written; arithmetic script; committed locally)
- `receptor_plasticity_design_2026-12-05_product_and_gate_arithmetic.py` and `.txt` beside the record: product v sum
  table; crossing blockade a/(1+a); closed-loop exponent 0.1865 and open-loop 0.229 from +35% at 80%; the same law
  predicts +19% at 60% where Ginovart found none (a threshold, not one gain); the gate read from a first pass gives
  amount 1.446 against the self-consistent 1.35, converging in about 6 passes; turnover half-lives.
- Sections 2.4 (finished), 2.5, 2.6 (turnover; new), 2.7 written. Next: sections 3-12, then correct header and 0-2.3.

## Step 16 (a classifier stop, then a model fallback; STOPPED)
- A safety classifier stopped a turn while it was committing section 2.7 (the arithmetic step). The commit c26108cc
  had already landed, so nothing was lost; per the brief this is not a fallback and the pass logged it and carried on.
- On the very next turn the model changed from Fable 5.2 to Opus 4.8. Per CLAUDE.md ("Fable only ... for research")
  and the pass brief, research is not continued on the fallback model. The pass stops here.
- STATE ON DISK AND COMMITTED (c26108cc on branch worktree-agent-a500ee98123344dfd):
  - record written through section 2.7 (header and sections 0-2.3 NOT yet corrected against the finished body, per the
    brief's note; section 0 still says "on Fable throughout; no fallback occurred", which is now false for both passes,
    and still needs the item-11-on-main correction);
  - the arithmetic script and its output beside the record;
  - the SIDER-by-receptor script and output (from the first pass);
  - 40 Europe PMC confirmation pages and 3 full texts (Vinkers 2012 PMC3321276, Tadokoro 2012 PMC3446226) in
    data/raw/public_pages/receptor_plasticity_2026-12-05/ of the main checkout.
- STILL TO DO (a Fable pass resumes here): sections 3 (three designs), 4 (product v sum), 5 (nodes with a measurement
  and the default), 6 (withdrawal prediction; SIDER counts done), 7 (saturation 9.81/37f, modules 9.158), 8 (graph
  count owed), 9 (recommendation), 10 (where it disagrees with item 11), 11 (sources + Europe PMC), 12 (bibliography).
  Then correct the header and sections 0-2.3. All source readings for sections 3-12 are already in this log (steps
  3-14); sections 3-10 are design/synthesis on the measured numbers and need no new reading, section 11 lists the
  sources in this log, section 12 builds bibliography entries from the Europe PMC records already saved.
- NEW since the first pass (all in this log, confirmed against Europe PMC): D2 turnover half-life 5.6-5.9 d (Neve 1985
  k=0.0052/h; Zou 1996 k=0.0049/h) with the rise coming through production; opioid second source (Yoburn 1986);
  nicotinic second source (Perry 1999, 250-400%); SERT second source (Pineyro 1994, Bmax -60 to -70%); adenosine
  dispute (Green & Stiles 1986 affinity-state not number; Holtzman 1991 no change); Vinkers 2012 full text (number
  disputed, uncoupling best supported); Tadokoro 2012 full text (it did NOT measure occupancy -- the stopped pass's
  "aripiprazole occupied D2 without raising it" overstates; the depletion/denervation studies are the clean evidence
  that signalling, not occupancy, drives D2 number).

## Step 17 (RESUMED on Fable 5.2, 5 December 2026, third pass; the owner: "resume item 12")
- Read first: this log whole, the record through 2.7, both script outputs, the item 11 record on `main`
  (sections 0, 4.2-4.3, 5, 6.3-6.5, 7, 8, 9, 10), item 12 of the queue, amendment items 37f, 37g and 40, rows 9.118,
  9.153, 9.157, 9.158 and the review points of 9.81.
- A classifier stopped one turn during this reading (after the rows were printed, before anything was written). The
  model is still Fable 5.2, so this is not a fallback; logged and carried on. Nothing was lost.
- Next: section 3 (the three designs), then 4.

## Step 18 (sections 3 and 4 written)
- Arithmetic script extended (parts 7-10: number x affinity state; the ceiling under a raised amount; added edge v
  row gain v product; share of a step complete by day) and its `.txt` regenerated.
- Section 3: the three designs, each with needs, parameters and fit to the acute/adapted/lowered families, and a
  side-by-side table. New points found while writing, not in the earlier passes' leads: (i) a gain on the rows into
  a node of a DEVIATION field is not the product: it gives (1+a)x, which is 0 at zero exposure (no rebound) and
  -1.08 at 80% blockade (deeper, below the floor); the product is the added edge PLUS the row gain, a x; (ii) the
  two-pass gate reads the acute state, so the exponent that reproduces a measured rise is the directly measured one
  (0.19), not the self-consistent loop's (0.23), which overshoots to 1.45; (iii) design 3 is the natural form for the
  binding-driven, non-homeostatic cases (5-HT2A internalisation; transporters), not empty.
- The first pass's reading of Tadokoro 2012 ("aripiprazole occupied D2...") is corrected inside section 3.3.
- Section 4: product v sum, what the sum gets wrong, what the product needs, the coordinate (37f (2)'s floor at -1 is
  a fractional floor; the item 11 record's exactness is in logarithms; both cannot hold at one node), and the
  arithmetic with the affinity state (2.4- to 3.6-fold; crossing at 58-73% blockade; one laboratory).
- Next: commit; then sections 5 and 6.

## Step 19 (sections 5 and 6 written)
- Section 5: resting density (Hansen 2022; not needed by a deviation design) kept apart from change under exposure;
  a table of every target class read, with sources, whether the drive was separated from binding, and its standing
  for an edge; the count (2 of 159 targets with a sourced homeostatic sign and the drive separated: DRD2 and the
  beta-adrenoceptors; 1 for blockade only; 3 non-homeostatic; 2 disputed; a size against its drive for D2 only); the
  rest NOT SEARCHED, said as such. Default recommended: no adaptive edge, amount at rest, listed as unmeasured;
  justification written under the physiology-first rule (a homeostatic default asserts a sign the evidence read
  contradicts for 3 of 8 classes; absence errs in the one direction item 40 (3) already registers; two-source rule;
  37g). Prior for a sourced sign with no size (beta): D2's exponent, shared and clamped, marked as an extrapolation.
- Section 6: the withdrawal state is measured directly for four classes (Aarons 1980 the cleanest; Miller 1988 II
  contradicts a one-state lowered reading); on the SIDER counts no label test has power (classes with labels and
  classes with sourced edges barely meet: ADRB 0 of 4 despite the best human measurement; OPRM1 8 of 8 are agonists;
  DRD2 the one class with both); TD is not the test (16 of 19; Kornhuber 1989; months v days). Label-free tests listed.
- Next: commit; sections 7 and 8.

## Step 20 (sections 7 and 8 written)
- Section 7.1 (saturation): on the linear encoder the product needs the two-pass gate (9.81 review (ii)); under 37f
  the product respects the floor by construction, the gate sits OUTSIDE the edge's saturation (review (3)), the
  sourced headroom scales with the amount (D2: 8.1 -> 11.3 at +35%; binds for agonists after a fall, not blockers),
  the amount can be a state inside the solve for a homeostatic loop (single monotone solution), and a
  non-homeostatic edge is a positive loop (folds; adds to item 40 (7)'s cycle count). 7.2 (modules): the amount must
  be a node to have a profile; it joins its receptor's module under (8); the epoch-fixed sign of (17) makes receptor
  and amount ADD in the adapted state and CANCEL in the lowered one (a consequence of the rulings as written; for a
  planted check, not asserted as a result); reach; columns.
- Section 8: nothing measured (no built graph); nine measurements and what each decides; measurement 1 (is the entry
  node the node the transmitter acts on) comes first.
- Next: commit; sections 9 and 10.

## Step 21 (sections 9 and 10 written)
- Section 9: recommendation = amount node + curated slow edge from the receptor's own propagated activity, acting
  as the PRODUCT (added edge + gain on the receptor's other rows read from the amount; two-pass on the linear
  encoder, in-solve under 37f). Edges now: DRD2 and the beta-adrenoceptors only. One exponent, D2's bounds 0.11-0.21
  (soft), threshold recorded not built. Default: no edge. Order: measurement 1 of section 8, planted network,
  label-free checks, then item 11's Q2/Q3. Tables of what each part rests on; the physiology-first justifications
  (six departures, one of them numerical: the two-pass gate); eight limits; nine questions R1-R9.
- Checked against the leads and NOT simply adopted: the lead said "applied as a gain in a second pass"; a gain alone
  is wrong in both families (section 3.1), so the recommendation keeps the added edge too. The lead's Tadokoro
  reading is corrected. The lead did not give a default or the edge list.
- Section 10: eight differences from the item 11 record (coordinate; parameters and passes; where the sign flips,
  17-29% blockade with number alone; how slow, time constant 8 d so a 6-week endpoint is at the adapted plateau, not
  mid-course; sourcing coupling; one sign for every adaptive relation; TD as the proving case; the module sign).
- Next: commit; Europe PMC confirmation of the two alpha-2 records cited in 5.2; sections 11 and 12.

## Step 22 (sections 11 and 12 written)
- Europe PMC confirmation of the two alpha-2 records cited in 5.2, with the reader (19:27Z): 2176517 Hamilton et al.
  1990 (saved 66bfaa066bcc6473.txt) and 2867226 Cerrito and Preziosi 1985 (ba41dea2492830c5.txt; DOI
  10.1002/jnr.490140405). Fields agree with the log's. So 42 Europe PMC records and 2 full texts (the earlier "3 full
  texts" in step 16 named two; two is the count).
- Section 11 generated from the saved records (a table of 42 sources with PMID, PMCID, DOI, where used, how read and
  the saved file), then refusals and routes, what was quoted from the item 11 record, what was read and not used.
  Section 12: 39 bibliography entries generated from the saved Europe PMC records in the 8ad304c convention; none of
  their keys or DOIs is in docs/references.bib; references.bib NOT edited.
- Quote check by script over sections 2.4-10 against the saved abstracts, the two full texts, the item 11 record and
  the repository texts quoted: all found. Corrected on the way: 37g's quotation ("a param with no bound", not
  "parameter"); the Tadokoro quotation's "D2".
- Checking methods cells against abstracts found one cell in 2.3 that the abstract does not support (Bristow 1982's
  ligand is not named in the abstract); to correct with the header and sections 0-2.3.
- Next: commit; correct the header and sections 0-2.3 against the finished body.

## Step 23 (header and sections 0-2.3 corrected against the finished body; the record is complete)
- Header: "on Fable throughout; no fallback occurred" replaced by what happened: three passes, two fallbacks to Opus
  (about 17:08 and 19:15 UTC), nothing of the record written on Opus (only the stop notes of steps 9 and 16, the two
  stop commits and the hand-back reports, treated as leads), two classifier stops that were not fallbacks. The item 11
  record is on `main`. The arithmetic script is named.
- Section 0 rewritten against the body: point 3 no longer rests on aripiprazole (occupancy not measured there) and
  says the drive was separated from binding at two receptors only; point 4 says neither an added edge nor a row gain
  is the product; point 5 is the recommendation as section 9 has it; point 6 the default; point 7 the limits.
- Section 2: "one full text" -> two; 2.1 (v) corrected (the partial-agonist study did not measure occupancy); 2.2's
  "most of them antagonists there" removed (the file's columns read do not give the action; not counted); 2.3's
  Bristow row no longer names a ligand the abstract does not name.
- Not done, by the brief: nothing pushed, nothing registered, `docs/references.bib` not edited. The three
  documentation-process tests that need registration are expected to fail until the session registers the documents.
- Nothing remains of the list in step 16.
