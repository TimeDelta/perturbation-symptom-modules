# Progress log: pass SETTLE-INTEGRATORS (queue item 10), 12 December 2026

Record: `docs/records/2026-12/settle_integrators_and_conserved_moieties_2026-12-12.md`. Pass folder for saved
third-party pages: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-INTEGRATORS_pages/`.
Model check: the system prompt names Fable 5.2 (claude-fable-5-2). Research may proceed.

## Log

- Step 0 (12 Dec 2026). No predecessor record, log or pass folder found; this is a first run. Created the pass folder and this log.
  Next: read section 0, 1, 2 and 4 of `settle_point_as_decided_2026-12-08.md`.
- Step 1. Read `settle_point_as_decided_2026-12-08.md` header, section 0, departures A13 (lines 335-349), B3 (390-402), B7 (441-448),
  C5 (503-510), section 2 (569-611, choices O2, O3, O11, O15 and the "additions" list: moiety node, explicit adaptive state), section 4
  (Q16, Q18 wording at lines 740, 744-745), section 5. Read `_departures.md` section 1 (decided update), D5 (312-333), D6 (335-355),
  D26 (678-689). Read `_open_choices.md` C5 (319-350), C6 (352-380), C16 (673-701).
  What they show: A13 = a two-form conserved cycle has decided-form G with eigenvalue exactly 1, refused by the strict test; leaky
  edges give the share-weighted answer to first order; the remainder is nonlinear in the shares. B3 = exact adaptation needs gain 1
  and a linear integrator (two-node loop z<->w since self-loops are skipped). C5 = full steady state only; acute and adapted can
  differ in sign. All of it is Opus mathematics, no physiology; my pass supplies the physiology.
  Next: decisions 9.157, 9.167, 9.168, 9.170, 9.81, 9.118 in open_decisions.md; amendment item 37f; exploration queue items 11, 12 and 453-456.
- Step 2. Read `docs/open_decisions.md` rows 9.167 (line 277), 9.168 (278), 9.170 (280), 9.157 (267), 9.118 (238), 9.81 (201);
  `docs/preregistration.md` item 37f (3130-3160); `docs/exploration_queue.md` item 6 (379-470, the conserved-moiety half and the
  20 Nov Opus design pass: reduced coordinates with a total node per moiety; resting shares need sourcing; Haraldsdottir & Fleming
  2016 "requires data on reaction atom mappings"), items 11 and 12 (777-853).
  What they show: 9.167 (2) names three candidate readings of "integrator node": (i) a node on a loop of gain exactly one;
  (ii) a pool whose every sink is in the graph; (iii) 9.118's slow adaptive state per receptor. It asks which the owner meant and
  whether the acceptance covers the loop gain reaching one. 9.118's two passes are NOT merely queued: both ran on Fable on
  5 Dec 2026 (`chronic_exposure_design_2026-12-05.md`, `receptor_plasticity_design_2026-12-05.md`). So Q18's "9.118's queued
  passes" is stale wording; I read both records and build on them rather than repeat them.
  Next: read those two records, the timescale-ordering record, the item-6 design record, coproduct record, steady_state_readout_alternatives 1.1,
  nonlinearity_inventory case 4, study sheet case 4.
- Step 3. Read `docs/records/2026-12/chronic_exposure_design_2026-12-05.md` header, section 0 and section 4 (Fable, 5 Dec 2026).
  What it shows, relevant to Q18: the moderator model of tolerance (Gabrielsson & Peletier 2008) sits on the signed graph as one slow
  node and two edges, with plateaux x (acute), x/(1+kappa) (adapted), -kappa x/(1+kappa) (withdrawal). NOTE for my Q18: that is
  proportional feedback, adaptation only partial for finite kappa; exact adaptation (x -> 0) needs an integral controller, which the
  5 Dec record does not treat. Gardmark 1999: a time course does not identify the tolerance mechanism. Its table 4.3 already says
  "cumulative irreversible damage: an integrator without decay has no steady state under a held input".
  Next: code read (carrier families, currency rule, node kinds, relation types), then item-6 design record, item 12 record sections 2 and 5.
- Step 4. Code read (read-only, worktree `fable-queue-1212`): `mechanistic_pathway_learning/graph/cofactor_edges.py` (carrier name list,
  lines 48-63: biopterins, ubiquinone/ubiquinol, cytochromes c and b5, thioredoxins, ferredoxins, ascorbate forms, lipoamide forms,
  [ACP], PLP/PMP, six folate forms and dihydrofolate; plain THF is not on it); `tag_currency_metabolites.py` (currency list, lines 48-63:
  adenylates and other nucleotides, NAD(H), NADP(H), FAD(H2), FMN, CoA and acetyl-CoA, ions, SAM/SAH, THF, GSH/GSSG; currency nodes
  receive and do not send); `redox_pools.py` (REDOX_GSH_<c>, REDOX_NADPH_<c> pool nodes); `calcium_stores.py` (store pools).
  Read `docs/records/2026-11/exploration_item6_design_2026-11-20.md` 1.1 and 2.3-5 (Opus, unconfirmed): constraint weights are resting
  shares w_i = n_i x_i / T, "No resting form share was looked up for any moiety"; C3 = total node per moiety; BH4 total has a source (SPR)
  and no physiological sink on v5 files of 12 Nov 2026 (history).
- Step 5. Computation (read-only): `SETTLE-INTEGRATORS_tools/moiety_presence.py` on Human-GEM **v2.1.1** `Human-GEM.yml` (scratch copy
  `scratchpad/hg_update/v2.1.1/model/`; NOTE the worktree's `scripts/fetch_raw_sources.sh:127` still pins v2.0.1, the v2.1.1 pin is on a
  held branch; the brief names v2.1.1). Output saved beside the script (`moiety_presence_v2.1.1_output.txt`). 8,374 metabolites, 12,748
  reactions. Present, with reaction counts per compartment copy: every carrier-list family; plain THF (22 cytosolic reactions) and folate;
  creatine and creatine-phosphate (c, e, m), creatinine; L-carnitine (249 cytosolic) and acylcarnitines; cobalamin forms; the currency
  couples. GABA is absent under that display name (it is "4-aminobutanoate"-style naming; not chased, not needed).
  Next: sources. Q18 first (integral feedback theory; measured adaptation in brain systems), then Q16 shares and turnover.
- Step 6. Read `receptor_plasticity_design_2026-12-05.md` section 0 (Fable, 5 Dec): receptor number moves by tens of per cent and "restores 5
  to 10 per cent of an 80 per cent blockade"; sign not always homeostatic. So a receptor-number node is NOT a near-perfect adapter. Read
  `relation_timescale_ordering_2026-10-26.md` table (section 2) and section 5 (Fable 5.1, 26 Oct; Consensus-only sources re-read 6 Nov):
  BH4 total half-life 4.4-4.6 h (Kapatos), qBH2 0.9-5 min, brain proteins mean lifetime 9.0 d, GSH whole-pool time constant about 13 h.
- Step 7. Sources, Q18 theory. Europe PMC REST through `experiments/read_public_page.py` (helper `SETTLE-INTEGRATORS_tools/epmc.py`, one request a second).
  Yi, Huang, Simon, Doyle 2000 PNAS 97:4649 (PMID 10781070, PMC18287), abstract, saved `2f3bcc8a822f260d.txt`: "integral control in some
  form is necessary for a robust implementation of perfect adaptation". Ferrell 2016 Cell Syst 2:62 (PMID 27135159), abstract, saved
  `8c136bcbde07becb.txt`: three circuit types plus antithetic integral feedback. Ma et al. 2009 Cell 138:760 (PMID 19703401, PMC3068210),
  abstract, saved `dc5eeef2355a29fd.txt`: negative feedback loop with a buffering node; incoherent feedforward with a proportioner node.
  Europe PMC `fullTextXML` timed out twice (PMC3068210, PMC4311497), a transient answer, to be retried; second route is the PubMed connector's full-text tool.
- Step 8. Sources, Q18 measured adaptation, through the PubMed connector (abstracts; saved by hand in `pubmed_connector_abstracts_2026-12-12.md`):
  Hengen et al. 2013 Neuron (PMID 24139038): V1 firing "suppressed over the first 2 day of MD but then rebounded to baseline over the next
  2-3 days despite continued MD"; Slomowitz et al. 2015 eLife (PMID 25556699): population firing rate under "accurate homeostatic control"
  after increased inhibition, "without achieving local homeostasis at the single-neuron level"; Sharma, Klee, Nirenberg 1975 PNAS (PMID 1059094):
  "a compensatory increase in enzyme activity which is delayed in onset and relatively stable" counteracts morphine's inhibition of adenylate cyclase.
  Next: 5-HT neuron firing recovery under SSRIs; LC contrast; integrators: O'Leary 2014, Karin 2020, Qian & Del Vecchio 2018 (leaky integration), Ni 2009, Briat 2016;
  pools: Conzelmann & Sandhoff; vigabatrin GABA; then Q16.
- Step 9. Europe PMC abstracts (each saved in the pass folder by SHA name; addresses in the `.json` beside each):
  O'Leary, Williams, Franci, Marder 2014 Neuron 82:809 (PMID 24853940, PMC4109293), `00cfeee167db5924.txt`: a model from channel-expression
  assumptions "encodes an 'activity set point' in single neurons"; "in some cases, loss of specific ion channels can be compensated; in
  others, the homeostatic mechanism itself causes pathological loss of function". A model, not a measurement.
  Karin et al. 2020 Mol Syst Biol 16:e9510 (PMID 32672906, PMC7364861, open access), `d2630e08e15333e1.txt`: "gland masses adjust over weeks to buffer
  variation in physiological parameters" (dynamical compensation). A model fitted to clinical findings.
  Qian & Del Vecchio 2018 J R Soc Interface 15:20170902 (PMID 29436515, PMC5832733), `21dac4cf2b959c70.txt`: dilution gives "a 'leaky' memory ...
  As a consequence, the adaptation property is lost"; "if the reactions implementing the integral controller are all much faster than
  dilution, then the adaptation error due to integration leakiness becomes negligible".
  Ni, Drengstig, Ruoff 2009 Biophys J 97:1244 (PMID 19720012, PMC2749762), `a86a4628b5802ea6.txt`: integral control "is associated with a control
  species that has to work under zero-order flux conditions"; the classes "arise due to the fact that concentrations must have positive values".
  Briat, Gupta, Khammash 2016 Cell Syst 2:15 (PMID 27136686), `cbf537d9d6ce0a24.txt`; Aoki et al. 2019 Nature 570:533 (PMID 31217585), `beaaa6d46a48f55d.txt`.
  Czachura & Rasmussen 2000 Naunyn-Schmiedeberg's 362:266 (PMID 10997729), `bbe969bf3369e57c.txt`: under chronic fluoxetine "the activity of serotonergic
  neurons gradually recovered to baseline levels over the course of 14-21 days"; dose (5, 10, 20 mg/kg/day) made no significant difference to the time course.
  Le Poul et al. 1995 Naunyn-Schmiedeberg's 352:141 (PMID 7477436), `127a777ad2032940.txt`: 5-HT1A autoreceptor desensitisation from day 3, with no change in
  agonist or antagonist binding "at no time" up to 21 days. So the adapting quantity is not receptor number.
  Szabo & Blier 2001 Eur J Neurosci 13:2077 (PMID 11422448), `ff0ffeead398e81d.txt`: locus coeruleus firing down 66% at 7 days and 80% at 21 days of reboxetine;
  the alpha2 autoreceptor's sensitivity "unchanged". The contrast case: no adaptation.
  Conzelmann & Sandhoff 1983 Dev Neurosci 6:58 (PMID 6421563), abstract only and uninformative, `f8ea2c320e60ca07.txt`; Leinekugel et al. 1992 Hum Genet 88:513
  (PMID 1348043), `127a777ad2032940.txt`: turnover "increased steeply with residual activity, to reach the control level at a residual activity of
  approximately 10-15% of normal. All cells with an activity above this critical threshold had a normal turnover."
  Petroff et al. 1996 Neurology 46:1459 (PMID 8628502) and Petroff & Rothman 1998 Mol Neurobiol 16:97 (PMID 9554704), `defa3bf02710cf8f.txt`: brain GABA
  "elevated twofold" at 3-4 g/day; "Doubling the dose from 3 to 6 g/d failed to increase brain GABA further"; "Increased GABA concentrations appear to
  reduce GABA synthesis in humans as it does in animals". Mattson et al. 1994 (PMID 8039467): 2-3 times control at 3 g/day.
  Failures: Europe PMC `fullTextXML` answered a timeout then HTTP 500 three times for PMC3068210 (17:58-18:02 UTC), transient, retry owed; one search answered 502
  (Petroff query) and was repeated successfully by PMID. Blier & de Montigny 1983 J Neurosci 3:1270 (PMID 6304261, PMC6564602) has no abstract at Europe PMC; not yet read.
  Next: ion homeostasis (pump-leak; CSF K+), then Q16 shares/turnover.
- Step 10. More sources. Europe PMC `fullTextXML` failed for every article tried (timeouts and HTTP 500, 17:58-18:16 UTC; transient, not a refusal). Second route used:
  the PubMed connector's full-text tool (a permitted route, CLAUDE.md). Its results are persisted by the harness and copied into the pass folder as
  `pubmed_connector_fulltext_<PMCID>.json` with a `.meta.json` (SHA-256, time) by `SETTLE-INTEGRATORS_tools/ft.py`.
  * Ma et al. 2009 Cell (PMC3068210, author manuscript), full text: "the two enzymes acting on node B must approach saturation to achieve adaptation";
    "Under saturation conditions, i.e., (1-B) >> K_CB and B >> K_F_B_B' ..."; "the buffer node B integrates the difference between the output activity C and its
    input-independent steady-state value"; perfect adaptation is reached "by the key regulations on the control node B approaching the appropriate limits (saturation
    or linear)". KEY for Q18: the integrator B is a bounded fraction (0..1); adaptation needs the enzymes acting on it saturated (so B's rate does not depend on B) and
    B away from both of its bounds. Also the second class: incoherent feedforward with a proportioner node (no feedback, no integrator).
  * Karin et al. 2020 Mol Syst Biol (PMC7364861), full text: "Exact adaptation is a robust feature of this circuit due to ... integral feedback"; "The changes in
    functional mass take weeks, due to the slow turnover time of cell mass"; cortisol normal while ACTH blunted 2-6 weeks after. The integrator is gland cell mass.
  * Liu et al. 2018 Cell Metab (PMC5932087), full text: "NAD fluxes vary widely across tissues (t1/2 15 min to 15 hours)"; cell-culture turnover half-time 6-12 h;
    the brain's own turnover is not stated in the text (figure only), so no brain number is taken.
  * Harrison & May 2009 Free Radic Biol Med (PMC2649700), full text: total brain ascorbate "about 1-3 mM", neurons "up to 10 mM"; DHA "very unstable, having a
    half-life in blood and physiologic buffers of 2-6 minutes"; plasma DHA "2 uM or less, whereas ascorbate concentrations are 40-60 uM"; scorbutic guinea pig brain
    "still about 25% of normal"; "difficult if not impossible to increase levels for more than a short period above those set by uptake and recycling".
  * No full text served (PMC "sent no full text"): Go & Jones 2008 (PMC2601570), Zhu et al. 2015 (PMC4352772), Ni et al. 2009 (PMC2749762). Abstracts only for these.
  * Abstracts (Europe PMC): Zhu 2015 PNAS (PMID 25730862), `a2cc02bb4af5b737.txt`, no numbers in the abstract; Hofmeyr, Kacser, van der Merwe 1986 Eur J Biochem 155:631
    (PMID 3956502), `2db825987e716cb9.txt`: "the sum of these forms remains constant"; "The conserved sum is seen to be an 'external' parameter"; "All cycle coefficients
    can be written in terms of elasticities and concentrations of cycle metabolites"; Haraldsdottir & Fleming 2016 (PMID 27870845, PMC5117560, open access), `51ae57d696a01c3d.txt`;
    Aberg et al. 1992 Arch Biochem Biophys 295:230 (PMID 1586151), `730d12294df1b62d.txt`: "High levels of reduction, 70-100%, could be observed in human tissues, with the
    exception of brain and lung"; Bradbury & Kleeman 1967 (PMID 6036340) and Hansen 1985 (PMID 3880896) have no abstract at Europe PMC: unread, nothing taken from them.
    Rice 2000 (PMID 10782126), Dringen 2000 (PMID 10880854), Fukushima & Nixon 1980 (PMID 7356152, no abstract): no share numbers in what was read.
  Next: targeted searches for resting shares with numbers in abstracts (BH4:BH2, GSH:GSSG, PCr:Cr, PLP:PMP, folate forms, ubiquinol share in brain).
- Step 11. Free-text Europe PMC searches for resting shares with numbers (saved: `613d7ed70bb86cae.txt` Hyland 1993 CSF pterins, abstract without values;
  `96831789c232eb68.txt` biopterin search, where Crabtree et al. 2008 Am J Physiol Heart Circ Physiol 294:H1530 (PMID 18192221) gives, for murine ENDOTHELIAL cells,
  BH2 rising "from undetectable to 40% of total biopterin" with the total "unaffected": not brain, used only as an illustration; `0b830d9ba7ee1b4f.txt` glutathione
  search, nothing usable; `d641858c05ebbf85.txt` CoQ: Vitvitsky 2024 (PMID 38641068) "CoQ levels are higher and more reduced in murine heart versus brain", Dominiak 2022;
  `af393b38e3814782.txt` creatine search, nothing usable). Dominiak et al. 2022 Int J Mol Sci 23:896 (PMC8778810) read in full through the PubMed connector (returned
  inline, so sentences copied by hand to `pubmed_connector_fulltext_PMC8778810_extract.md`): brain mitochondria QH2/Q 0.17, tissue QH2 not detected in control brain,
  both "under fully oxidizing conditions" (a method limit the authors state).
  Decision: stop the share search here. Free-text search returns mostly irrelevant recent papers and the abstracts of the classic sources carry no numbers; the full
  texts that would carry them are not served. So most resting shares stay NOT SETTLED in this pass, each with the source to try next (record section 3.3).
- Step 12. Computation: `SETTLE-INTEGRATORS_tools/derivation_checks.py` -> `derivation_checks_output.txt` (test values, no graph, no physiology). K1: a two-form moiety
  with a slow source and a slow loss: after redistribution the conserved-total answer holds (yA +0.667, yB -0.167 at shares 0.2/0.8, forward enzyme halved), but the
  settled state depends on which form the loss acts on, however small the loss: loss from A pins A (yA 0, yB -0.5, total down 40%); loss from B pins B (yA +1.0, total
  up 20%); equal loss rates from both keep the total. K2: a pool between a fixed inflow and a Michaelis-Menten consumer: flux adapts exactly, the pool follows the
  inverse law and has no steady state once capacity falls to the inflow. K3: number needed to offset a blockade f is 1/(1-f) (x5 at 0.8). K4: leak and bound on an integrator.
  Next: write the record, section by section.
- Step 13. Record: header, sections 0, 1 and 2.1-2.5 written.
- Step 14. Record: sections 2.6, 2.7 written; two unsourced asides corrected in 2.2 (opioid receptor type in the 1975 cells; HPA node names), since neither was in a source read.
- Step 15. Record: section 3 (3.1-3.5) written.
- Step 16. Record: sections 4-8 written (not settled, failures, owner questions, map of the brief, works, files). Record complete; a read-through for errors follows.
- Step 17. Mechanical check of the record's quotations against the saved pages and the repository files they cite (a script run in the session, not kept):
  89 quoted fragments, 76 found word for word; the 13 not found are the record's own phrases in quotation marks or pairing artefacts of the script, none a
  source quotation. The check does not test whether a quotation supports its use. Copied `derivation_checks.py`, `moiety_presence.py` and their outputs into
  `docs/records/2026-12/settle_integrators_and_conserved_moieties_2026-12-12/` so they outlive the scratch space. Word check: the avoided word does not occur in the record.
- **Finished, 12 December 2026.** Status: partial. Q18 is answered as far as abstracts and five full texts go. Q16's first half (which moieties, which timescale,
  what it does to A13) is answered; its second half (resting shares) is mostly NOT settled.
  Owed next, in order: (1) retry Europe PMC `fullTextXML` for PMC3816084, PMC4311497, PMC6564602, PMC4109293, PMC5832733 (adaptation precision; the 1983 raphe study);
  (2) the share sources of record section 3.3 (Fukushima & Nixon 1980; Aberg 1992; Zhu 2015; Go & Jones 2008; Dringen 2000; Rice 2000), by retry or from the owner;
  (3) Bradbury & Kleeman 1967 and Hansen 1985 for ion homeostasis; (4) the loss route of each carrier total; (5) Opus: licences and bib entries for the works of section 7;
  (6) a check pass on this record (none was run). Nothing was committed; no decision row, registered text, config, code or study-sheet file was touched.
