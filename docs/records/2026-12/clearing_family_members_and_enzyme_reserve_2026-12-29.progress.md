# Progress log: clearing-enzyme family members and enzyme reserve (Fable pass, 29 December 2026)

Report: `docs/records/2026-12/clearing_family_members_and_enzyme_reserve_2026-12-29.md`.
Saved pages: `data/raw/public_pages/fable_2026-12-29_reserve/` (out of git).
Model: Fable (claude-fable-5-2) at start.

## Log

1. Read `CLAUDE.md` (in the brief's context) and the skill `verify-repo-state-before-claiming`. The skill's step 1
   asks for `git reset --hard origin/main`; not done, because the brief forbids changing the checkout. Fetched
   `origin/main` and compared instead (see step 2). Next: `docs/status.md`, then `drug_entry_nodes.py`.
2. `git log --oneline -1` = `5666b56a` ("Regenerate the pages after filing Fable's answers"), branch `main`; the remote
   `origin/main` ref is not present locally (only `origin/backup/...` branches), so HEAD could not be compared with
   the remote. Working tree clean but for this log. `docs/status.md` read: stamped 2026-12-28 at `b636a8c2-dirty`;
   130 open, 113 closed; 9.81, 9.97, 9.169, 9.170 listed "owed by a session/build/pass", 9.167 and 9.168 "waiting on
   the owner". Next: the code.
3. `mechanistic_pathway_learning/graph/drug_entry_nodes.py` lines 1-130, 198-330: `clears`, sign -1, one edge per
   (enzyme node, cargo node) per table row; `CHANGE_CARRYING_RELATIONS = (sequesters, clears)` (line 90). Docstring
   lines 18-25: item 37k's own form (one universal clearance node) "is registered and not built".
4. `experiments/run_main_model.py` 672-694 (`sequestration_inputs`) and
   `mechanistic_pathway_learning/models/relational_message_passing_encoder.py` 211-238, 534-548: change-only edges send
   `(x_source - x_source_reference) * 1/in_degree` with the in-degree counted per relation and target (line 232-236:
   "each relation's messages are a mean"). So n `clears` edges into one medication node each carry 1/n. Committed
   table `configs/drug_clearing_enzymes.csv`: 44 rows, five medications with two enzymes. Next: linear-response
   encoder's handling, then the decision rows.
5. `docs/open_decisions.md` rows 9.167 (line 277), 9.168 (line 278) read in full; 9.81 (line 201) read at its divisor
   passages and status cell. 9.168: "raised 9 December 2026 (the owner); not ruled", operator "specified by type and
   not learned", candidates include "parallel routes of such products" and "a shared denominator"; 9.167: ruled, not
   built, edge constants sourced (K and S0), unsourced S0 leaves the edge linear. 9.81 status cell: registered
   `normalisation` rule's withdrawal moves to the commit that puts saturation in the loop (9.157).
6. `docs/preregistration.md` item 37k (lines 3443-3487) and item 58 (5436-): universal clearance node registered and
   not built; `clears` edges in the v5 graph meanwhile; "Until the combined perturbations enter the confirmatory loss
   by default, as decision 9.107 (a) rules ... the edges are silent in every perturbation of the study".
7. `configs/registered_rules.json`: `tested_models` = the linear-response encoder (noisy-OR); `normalisation` =
   `forward_cone` ("counting only the edges whose source the seed can reach, per seed").
   `mechanistic_pathway_learning/models/linear_response_encoder.py` 10-24, 98-112, 498-514, 1394-1468: `clears` is not
   an entry relation (ENTRY_RELATIONS = targets only), so it sits in the normalised adjacency; under forward_cone the
   divisor at the medication's node, for the column seeded on one enzyme, sums only entering edges whose source that
   seed reaches. FINDING TO VERIFY NUMERICALLY: in the tested model a single perturbed enzyme's `clears` message is
   therefore NOT divided by the number of clearing enzymes (the other enzymes are outside its cone unless it regulates
   them); the 1/n share holds in the message-passing encoder (robustness model) and under total_in_degree. Next: the
   coverage record's O11 and section 9.2, then a toy-graph check of the divisor.
8. `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` (12 December block: section 9.2 lines 712-812, O11
   lines 982-994) and `.../proposed_clears_rows.csv` rows of the ten: wording per medication recorded in the report's
   table. O11 not ruled anywhere found (grep of `docs/open_decisions.md` for "O11": no hit; the 28 December answer
   records treat it as open). Hydroxybutyrate's CSV row still reads "none named" (correction owed, 12.2 item 12).
9. Built precedents for a family expanded to members: `build_physiology_graph.py` 324-330 and 408-411
   (`G_ALPHA_FAMILY_MEMBERS`, decision 9.23: GtoPdb's transducer annotation "expanded from a G-protein family to its
   member genes"); `drug_entry_nodes.py` line 110 (`CARRIER_GENES`: "orosomucoid" -> ORM1 and ORM2, "both" -> ALB,
   ORM1, ORM2) for the `sequesters` relation, the carrier twin of `clears`.
10. Item 40 (4)-(6) of `docs/preregistration.md` (lines 4150-4183) and 37f `[R 7]` (3241-3252): gain clamp 0.9 stands
   until 37f is built; forward_cone leaves the registered rules in the commit that puts saturation inside the loop.
11. TOY CHECK (not a release graph; `/tmp/reserve_check/toy.py`, random init seed 0, one channel, nodes D (entry), T,
   E0..En-1; D -targets-> T; Ei -clears(-1)-> D; perturbation = D seeded +1 with enzymes seeded -1; number reported is
   D's response minus D's response alone), run 29 December 2026 at `5666b56a`:
   forward_cone: one enzyme lowered 0.3844 for n = 1, 2, 4; all n lowered 0.3844, 0.7689, 1.5378.
   forward_cone_union: 0.3844 in every case.
   total_in_degree and in_degree: one lowered 0.3844, 0.1922, 0.0961; all lowered 0.3844 each.
   Loop (D targets E0, E0 clears D, D alone, unit input): D settles at 1.367 (amplified) under forward_cone for 1 or 2
   clears edges; total_in_degree with 2 clears edges 1.155.
   So the registered normalisation gives every perturbed enzyme a full unit (a sum over perturbed enzymes), the
   message-passing encoder and total_in_degree give 1/n shares, and forward_cone_union gives a mean over the perturbed
   enzymes only. Next: literature (physiology of parallel pathways; rivastigmine's enzymes by name).
12. Earlier passes on rivastigmine read: `clearing_enzyme_coverage_resume_2026-12-23_sweep_f.md` section 1 (24
   December: in every source read BCHE is the target; Noetzli and Eap 2013, PMID 23408070, "metabolised by esterases
   in liver and intestine"; no member named for clearance) and `clearing_enzyme_answers_q4_and_rechecks_2026-12-28.md`
   section 1 (no UGT2B7 edge). The 8 December pass's saved pages (`fable_2026-12-08_p5/`) are NOT on this machine.
   The US label saved on 28 December is: `data/raw/public_pages/fable_2026-12-28_answers/de7fa0174178583f.txt`,
   address https://api.fda.gov/drug/label.json?search=set_id:0044f1d7-613c-4611-8481-13032c8cb390&limit=1, requested
   2026-12-28T21:17:37Z, SHA-256 de7fa0174178583f40183b6234e50cd8a07b5ef913f571f87f09d5f019a2e3b8 (re-hashed today,
   matches). Re-read today for its mechanism and kinetics sentences (source 1 of this pass). It says both
   "cholinesterase-mediated hydrolysis" (Metabolism) and "primarily metabolized through hydrolysis by esterases"
   (Drug Interaction Studies), and "linear pharmacokinetics up to 3 mg twice a day but is nonlinear at higher doses".
   Next: PubMed for a source naming the hydrolysing enzymes by member; then the parallel-pathway literature.
13. PubMed connector, search `rivastigmine[Title] AND (hydrolysis OR hydrolyzed OR metabolized) AND
   acetylcholinesterase AND butyrylcholinesterase AND pharmacokinetics` (13 hits; 5 abstracts read through
   get_article_metadata: PMIDs 14587496, 15163283, 18671661, 18044073, 17389556). Only one speaks to clearance:
   Farlow 2003, Neurologist 9:230 (PMID 14587496, doi 10.1097/01.nrl.0000087724.73783.5f, a review; abstract):
   "Metabolism of rivastigmine occurs at the synapse rather than at the liver and previous studies have demonstrated
   no drug-drug interactions." It names the site, not the enzyme members. The others name AChE and BuChE as what the
   compound inhibits. (Source 2: abstracts.)
14. Onor et al. 2007, Clin Interv Aging 2:17 (PMID 18044073, PMC2684084), full text through Europe PMC's REST service
   with the page reader: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2684084/fullTextXML, requested
   2026-12-29T15:22:14Z, 200, saved `data/raw/public_pages/fable_2026-12-29_reserve/08643e72d88e3c6a.txt`, SHA-256
   08643e72d88e3c6ab77ac7e9e4a2421ef818ba766528f59d0b1937326b58fc08. Every sentence matching metabolis/hydrolys/
   decarbamyl/nonlinear with rivastigmine or esterase printed: the review says only "Rivastigmine is not significantly
   metabolized by the hepatic microsomal cytochrome P450 system" and names no hydrolysing enzyme for the compound.
   Licence not read (no licence element in the XML); nothing is quoted from it beyond that sentence. (Source 3.)
15. TRANSIENT, to retry: Europe PMC search for EXT_ID 15897600/16763018/14587496 answered 500 (15:22:20Z) and 503
   (15:23:10Z). Using the PubMed connector for those abstracts meanwhile.
   Result so far on "does a source name ACHE and BCHE as the enzymes that hydrolyse rivastigmine": not found in the
   label, in Farlow's abstract or in Onor's full text; sweep F (24 December) found the same in its three searches.
16. PubMed connector abstracts read and kept (`data/raw/public_pages/fable_2026-12-29_reserve/pubmed_connector_abstracts.json`,
   the quoted sentences as the connector returned them; SHA-256 841eefb08908f588113f564d7ffefe61d67c268754b0bf6f9bd97edcccd8dc59):
   - Ito, Hallifax, Obach, Houston 2005, Drug Metab Dispos 33:837 (PMID 15897600, doi 10.1124/dmd.104.003715): the
     AUC ratio "depends largely on the fraction of substrate metabolized by the particular P450 enzyme (fmCYPi) that
     is inhibited"; fmCYP2D6 0.37 to 0.94 for nine substrates. (Source 4.)
   - Gibbs, Hyland, Youdim 2006, Drug Metab Dispos 34:1516 (PMID 16763018, doi 10.1124/dmd.105.008714): "<60% CYP2D6
     involvement ... (<2.5-fold)"; ">60% ... (3.5- to 53-fold)"; "A nonlinear relationship". (Source 5.)
   - Kacser and Burns 1981, Genetics 97:639 (PMID 7297851, PMC1214416, doi 10.1093/genetics/97.3-4.639): summation
     property; "A reduction to 50% activity in the heterozygote ... is therefore not expected to be detectable in the
     phenotype"; "safety factors are automatically present in almost all enzymes". (Source 6.) About a FLUX through a
     chain of enzymes in series, not a concentration and not parallel routes: to be said in the report.
   - Wilkinson and Shand 1975, Clin Pharmacol Ther 18:377 (PMID 1164821, doi 10.1002/cpt1975184377): abstract names
     blood flow, intrinsic clearance, binding as determinants and the classification by extraction ratio; the
     abstract does not itself state the high-extraction limit, so the report writes that limit out as a derivation
     from the well-stirred equation the repository already holds (item 58), not as a quotation. (Source 7.)
   Europe PMC search for the same PMIDs (second rendering for the quotation check): 500, 503, then a timeout at
   15:24:03Z: transient, to retry before the end.
17. HGNC REST, page reader, 29 December 2026 15:25Z, all 200, saved in the same folder: ACHE (`50aea8161554c6b3.txt`,
   group "Cholinesterase family" id 3435, EC 3.1.1.7), BCHE (`0ab8508568523e6f.txt`, group 3435, EC 3.1.1.8), MAOA
   (`b1cb75ee85840b1e.txt`) and MAOB (`4020fe90f22423ae.txt`), both "Monoamine oxidase family" id 4072, EC 1.4.3.4.
   Group membership requests: see next line.
18. PubMed connector search `rivastigmine AND (metabolized OR metabolised OR hydrolyzed OR hydrolysed) AND "target
   enzymes"` (5 hits; three abstracts read: PMIDs 12139369, 17646618, 20880294). Emre 2002, Int J Clin Pract Suppl
   127:64 (PMID 12139369, a review, no DOI in the record), abstract: "Donepezil and galantamine are metabolised by the
   hepatic CYP450 system, whereas rivastigmine is metabolised by its target enzymes." That is the closest statement
   found to naming the clearing enzymes as the two target enzymes, and the same abstract names those enzymes as
   "acetylcholinesterase (AChE) and butyrylcholinesterase": still an identification by family plus target, not a
   source that phenotypes ACHE and BCHE for the hydrolysis reaction. Cummings et al. 2007 (PMID 17646618) and Parnetti
   et al. 2011 (PMID 20880294) speak of the target enzymes pharmacodynamically. (Source 8; budget of eight reached.)
   Europe PMC full-text search for a phenotyping sentence answered 500 three times (15:26Z-15:27Z): transient, not a
   refusal, recorded for a retry; the PubMed route above stands in its place.
19. Writing the report now, section by section.

## STOP. The model fell back from Fable 5.2 to Opus 5 (29 December 2026, before the report was written)

A system notice changed this pass's model to **Opus 5** (`claude-opus-5`) immediately after step 18 was logged, before
any section of the report had been written. CLAUDE.md's "Models" rule ("Research is done on Fable"; "A research step
whose model falls back from Fable is stopped and reported, not finished on the fallback model") and the brief's own
instruction both say to stop at once and finish nothing on the other model. So:

- **Done on Fable 5.2** (steps 1 to 18 above): the repository reading (code, decisions, registration, the coverage
  record and the proposed rows), the toy check of step 11, and the eight sources of steps 12 to 18.
- **Not done, and owed to a fresh Fable pass**: the report itself,
  `docs/records/2026-12/clearing_family_members_and_enzyme_reserve_2026-12-29.md`, which does not exist. Every finding
  this pass made is in this log, in the order it was made; a restarted pass can write the report from steps 1 to 18
  without re-reading a source, and should re-read only to check.
- **Transient requests to retry** (none is a refusal, and none changes a finding): the Europe PMC REST search for the
  abstracts of PMIDs 15897600, 16763018, 14587496, 7297851 and 1164821 as a second rendering of the quotations
  (500 at 15:22:20Z, 503 at 15:23:10Z, timeout at 15:24:03Z), and the Europe PMC full-text search for a sentence
  phenotyping the hydrolysis of rivastigmine (500 at 15:26Z and twice after). The PubMed connector served the
  abstracts instead, so only the second-rendering check of those quotations is outstanding.
- Nothing outside this log was written: no config, code, decision row, preregistration text or study-sheet content was
  touched, and the saved pages are under `data/raw/public_pages/fable_2026-12-29_reserve/` (out of git, `.gitignore`
  line 1).

## Restarted pass (29 December 2026, Fable 5.2, `claude-fable-5-2`; writes the report from steps 1 to 18)

20. Read this log, the saved pages (hashes of all eight files re-computed and match the side files and step 16) and
    `/tmp/reserve_check/toy.py`. Model at start: Fable 5.2. The checkout is `main` at `5666b56a`.
21. Report section 1 (the two recommended answers) written and saved first. Next: confirm line references and
    quotations for Question A (9.97, the built precedents, O11 and section 9.2, the label, Emre 2002), then section 2.
22. Section 2 (Question A: 9.97, built precedents, HGNC-group test, the ten-medication table, rivastigmine with the
    label/Farlow/Onor/Emre quotations and the loop) written and saved. Toy loop re-run at 5666b56a confirms 1.367 and
    1.155. Next: section 3 (Question B).

## STOP (again). The model fell back from Fable 5.2 to Opus 4.8 (29 December 2026, mid-report)

A system notice changed this restarted pass's model to **Opus 4.8** (`claude-opus-4-8`) immediately after step 22 was
logged. CLAUDE.md's "Models" rule ("Research is done on Fable"; "A research step whose model falls back from Fable is
stopped and reported, not finished on the fallback model") and the brief's own instruction both say to stop at once and
finish nothing on the other model. Writing this report is research (turning the sources into claims, judging the
physiology, recommending). So:

- **Written and saved on Fable 5.2** (this restarted pass, steps 20 to 22): the opening summary (section 1, the two
  recommended answers) and section 2 in full (Question A: decision 9.97's scope, the two built family-expansion
  precedents, the HGNC-group test for "family", the ten-medication table of option O11, and rivastigmine with the
  label, Farlow, Onor and Emre quotations and the self-reinforcing clearance/target loop). The toy loop numbers were
  re-run at `5666b56a` and reproduce (1.367 under forward_cone, 1.155 under total_in_degree with two clearing edges).
  The parallel-routes and well-stirred/parallel-tube relations of Question B were checked numerically in the
  claude-science analysis tool at `5666b56a` and the outputs are in this session (exposure ratio 1/(1-f): f=0.5 gives
  2.0, f=0.6 gives 2.5, f=0.89 gives 9.1; f for a given fold = 1 - 1/fold, so Gibbs's 2.5-fold is f=0.60 and 53-fold
  f=0.98; small-change elasticity equals the share; well-stirred d ln CL / d ln CLint = 1 - E), but the prose of
  section 3 that would interpret them was NOT written.
- **Not written, and owed to a fresh Fable pass**: section 3 (Question B in full: what the graph does today on two or
  more `clears` edges in the tested model and the other normalisations and the message-passing encoder, with the toy
  numbers of log step 11 and step 21's re-run marked as a toy check at `5666b56a`; item 37k's silence of the edges;
  the physiology of enzyme reserve under its three names with the Ito 2005, Gibbs 2006, label-nonlinearity, well-stirred
  and Kacser-Burns sources; the judgement of the owner's OR proposal, flux versus concentration, what each candidate
  operator predicts, the fit with 9.167 and 9.168, the learned-parameter check, the strongest case each way and where
  the evidence does not settle it); the "case against the recommendation" paragraph for each question; the lettered
  options; and the closing "what was not checked" section. The numeric checks a fresh Fable pass needs are already in
  this session's analysis-tool outputs and need only re-running (the cells are simple and seedless).
- **Transient requests still to retry** (none a refusal, none changes a finding), carried over from the first stop and
  not retried by this pass: the Europe PMC REST second rendering of the quotations of PMIDs 15897600, 16763018,
  14587496, 7297851 and 1164821, and the Europe PMC full-text search for a sentence phenotyping rivastigmine's
  hydrolysis. The PubMed connector served every abstract, so only the second-rendering check is outstanding.
- Nothing outside the report and this log was written: no config, code, decision row, preregistration text or
  study-sheet content was touched. Saved pages stay under `data/raw/public_pages/fable_2026-12-29_reserve/` (out of
  git). The report file now holds sections 1 and 2.

## Third pass (29 December 2026, Fable 5.2, `claude-fable-5-2`; finishes the report from steps 1 to 22)

23. Read the report (sections 1 and 2), this log and the list of saved pages. Model at start: Fable 5.2. Next: confirm
    the line references and quotations section 3 needs (toy script, item 37k, 9.167, 9.168, the label's nonlinearity
    sentence, the connector abstracts, item 58's well-stirred equation), re-run the numeric checks, then section 3.
24. Re-ran `/tmp/reserve_check/toy.py` at `5666b56a` (every number of step 11 reproduces: forward_cone 0.3844 for one
    lowered at n = 1, 2, 4 and 0.3844, 0.7689, 1.5378 for all lowered; union 0.3844 throughout; total_in_degree and
    in_degree 0.3844, 0.1922, 0.0961 and 0.3844; loop 1.367 and 1.155). Re-ran the arithmetic in the analysis tool:
    1/(1-f) = 1.33, 1.59, 2.0, 2.5, 9.09, 16.67 at f = 0.25, 0.37, 0.5, 0.6, 0.89, 0.94; f = 1 - 1/fold gives 0.60,
    0.714, 0.981 at 2.5-, 3.5-, 53-fold; elasticity of concentration to a route equals its share (0.7, 0.3);
    well-stirred d ln CL / d ln CLint = 1 - E (0.909, 0.5, 0.1, 0.01 at E = 0.09, 0.5, 0.9, 0.99), oral exposure
    elasticity -1 at every E; parallel-tube oral elasticity -x/(1 - e^-x) (-1.05, -1.58, -2.56, -4.65 at E = 0.095,
    0.63, 0.90, 0.99); one Michaelis-Menten route at saturation s has elasticity -1/(1 - s); the label's 3-fold AUC
    for a doubled dose is s = 0.25 at the lower dose on that idealisation. Confirmed line references: registered
    rules lines 24 and 66; linear-response encoder 504-512, 1394; message-passing encoder 231; run_main_model 672;
    item 37k 3443-3487; 9.167 and 9.168 at lines 277 and 278. DISCREPANCY with step 4: in
    `configs/drug_clearing_enzymes.csv` this pass counts one medication with two edge-giving enzymes (doxepin:
    CYP2C19, CYP2D6), not five; 23 of 44 rows are marked gives_an_edge. FOUND in item 37k: the owner withdrew a
    uniform fallback for the seed split ("no uniform fallback. it's too non-physiological"), which bears on an
    equal-share fallback here and goes in the case against and the options.
25. Section 3.1 (what the graph does today) written and saved. Next: 3.2 (physiology), 3.3 (judgement).
26. Section 3.2 (physiology: parallel routes, saturation, flow limit, Kacser and Burns) written and saved. Next: 3.3.
27. Section 3.3 (judgement of the OR, operator table, 9.167 and 9.168, learned-parameter check) written and saved. Next: sections 4 (cases against), 5 (options), 6 (not checked, with the two retries).
28. RETRY 1 (owed since the first stop): Europe PMC REST search for EXT_ID 15897600, 16763018, 14587496, 7297851 and
    1164821 (resultType core), page reader, requested 2026-12-29T15:43:54Z, 200, saved
    `data/raw/public_pages/fable_2026-12-29_reserve/dd1030fbff82c8a8.txt`, SHA-256
    dd1030fbff82c8a8b70838b70280a9f8cf125c14af90ee4c2dd23170b77ed4b9. All 13 sentences of
    `pubmed_connector_abstracts.json` are in Europe PMC's abstractText word for word (the two Gibbs sentences with
    "<60%" and "(>60%)" checked against the raw text, a tag-stripping step having eaten them at first). Emre 2002
    (PMID 12139369) was not in the request: its quotation rests on the connector alone.
29. RETRY 2: the Europe PMC full-text search of step 18 (same address, kept in `/tmp/reserve_check/epmc1.json`),
    requested 2026-12-29T15:44:08Z, 200, saved `.../2e12e029e75b8345.txt`, SHA-256
    2e12e029e75b8345d4264a768da851c64bd9a8c3502168bf4e9e5e0c73249413: 64 hits, 25 returned, by title reviews and
    inhibitor screens, none a phenotyping study. Their sentences NOT read (owed if the owner wants it).
30. FINDING for the options: a `clears` edge onto a medication from its own target is NOT silent in a
    medication-alone perturbation (the toy loop of step 11 is the medication alone), so item 37k's sentence that the
    edges are silent would be untrue for rivastigmine, pyridostigmine and phenelzine if those edges are built.
31. Sections 4 (cases against), 5 (options A1-A4, L1-L3, B1-B5) and 6 (what was not checked) written and saved. The
    report is complete. Model throughout this third pass: Fable 5.2 (`claude-fable-5-2`), no fallback notice.
    Nothing but the report, this log and two saved pages was written.
32. Report length 388 lines, over the brief's "about 300" (sections 1 and 2 are 149); not cut, so that no required item is dropped; reported to the session.
