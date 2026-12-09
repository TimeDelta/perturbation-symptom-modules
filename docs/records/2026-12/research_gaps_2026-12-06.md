# Research gaps this project could target: synthesis (second version)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). **What it is.** The second and last version of the synthesis of the
> research-gaps pass the owner asked for on 6 December 2026 ("can you please start a fable research pass to help me
> identify the exact ideal clinical and technical research gaps for me to target with this project?"). The pass ran as
> two workflows (`research-gaps-fable-pass`, then `gaps-medication-lens-restart`): a profile of the project
> (`research_gaps_2026-12-06_profile.md`); five lens passes (`research_gaps_2026-12-06_lens_nosology.md`,
> `research_gaps_2026-12-06_lens_genetic.md`, `research_gaps_2026-12-06_lens_mechanistic.md`,
> `research_gaps_2026-12-06_lens_evaluation.md`, `research_gaps_2026-12-06_lens_medication.md`), each followed by an
> independent verification (`research_gaps_2026-12-06_lens_<lens>.check.progress.md`); a synthesis,
> `research_gaps_2026-12-06_v1.md`, with a completeness critic's report as its section 9 (the critic's log is
> `research_gaps_2026-12-06_v1.critic.progress.md`); a restart of the medication lens with a second verification
> (`research_gaps_2026-12-06_lens_medication.check2.md`); and this version, which applies the critic's corrections
> (its section 10 lists them).
>
> **Models**, read from the passes' transcripts on 9 December 2026. On Fable 5.2 (`claude-fable-5-2`) throughout: the
> profile; the nosology, genetic, mechanistic and evaluation lenses; the verifications of the nosology, genetic and
> evaluation lenses; the synthesis; the critic; the second verification of the medication lens; and this version.
> **Fell back from Fable to Opus 4.8 (`claude-opus-4-8`)**, flagged here as CLAUDE.md "Models" requires: (1) the
> medication lens, twice. In its first run one read of saved Consensus results was made after the fallback, and the
> stub lens file and the first STOP note of its log, with the list of candidate sources, were written on Opus 4.8; in
> its restart the orientation reading (the stopped logs, the profile, the first report and the sibling lenses) was
> made on Fable, and then, on Opus 4.8, a look at the stopped pass's tools, the critic's folder and `critic.bib` and
> the second STOP note, with its four candidate angles. (2) The first verification of the medication lens appended its
> step 1, a reading of the full texts of Elmore et al. 2025 and Andronis et al. 2020, and read PubMed metadata for
> five candidates on Opus 4.8 before it stopped. (3) The verification of the mechanistic lens did its work and wrote
> its log on Fable up to step 8, whose last line is "Next: write verdicts and return". Its Fable turn that would have
> appended step 9, the verdicts, did not run (the session's permission classifier gave no verdict on it), its Fable
> return could not be read as JSON, and after a safety-classifier stop the verdicts it returned to the workflow were
> written on Opus 4.8. Nothing read on the fallback model is relied on as a finding (the restart's log: Elmore 2025
> and Andronis 2020 "still must be re-read on Fable"). Two things here do rest on those turns: section 2's table of
> candidate medication angles draws on the lists written after the fallback (it upholds none of them as a gap), and
> the mechanistic verdicts the synthesis used came through the Opus turn. They are not in the verification's log; the
> step 9 that Fable wrote and that did not run, which the session's transcript keeps, upholds the same seven gaps and
> not M6 and M7 (checked 9 December 2026).
>
> **State.** Finished, except the medication lens, which returned no gap and is still owed: "A third Fable pass on
> that lens is owed before the medication arm of any target is relied on" (section 0). The session's Fable queue of 8
> December 2026 holds it as GAPS-MED.
>
> **Checks.** Each completed lens was verified independently on Fable (the mechanistic verdicts written on Opus 4.8,
> as above): of the 34 lens gaps the verifiers upheld 29 and did not uphold five as worded (nosology gap 2, genetic
> G2, mechanistic M6 and M7, evaluation E6). On disk each verification kept only its log; the verdicts it returned are
> filed as `research_gaps_2026-12-06/verify_verdicts_from_workflow_result.json`, copied unchanged from the workflow's
> result. The critic checked 37 quotations against the saved copies and PubMed records and found none failing (section
> 9.1), and this version applies its corrections. No pass checked this second version.
>
> **No measurement.** Nothing here is measured on a graph; the passes read the repository at commits `e7dfc488` and
> `108060bd`, both on `main`.
>
> **Paths.** Paths in the body to the session's scratch directory
> (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/`, and
> names relative to it) name the session's working copy. Filed: `report_v2.md` as this record and `report.md` as
> `research_gaps_2026-12-06_v1.md`; `profile.md`, `lens_<lens>.md` and `verify_medication2.md` under the names above,
> each with its log (`verify_<lens>.progress.md` as `research_gaps_2026-12-06_lens_<lens>.check.progress.md`,
> `critic.progress.md` as `research_gaps_2026-12-06_v1.critic.progress.md`); the bibliography drafts `report_v2.bib`,
> `report.bib`, `critic.bib` and `lens_<lens>.bib` as `research_gaps_2026-12-06_bib_drafts.bib`,
> `research_gaps_2026-12-06_v1_bib_drafts.bib`, `research_gaps_2026-12-06_v1_critic_bib_drafts.bib` and
> `research_gaps_2026-12-06_lens_<lens>_bib_drafts.bib`; the scripts and tool folders (`v2_*.py`, `merge_bib.py`,
> `med_tools/`, `critic_tools/` and the rest) under `research_gaps_2026-12-06/` at the same names; and the session's
> own files that sat inside the page folders (scripts, quotation lists, reader logs) at the same relative paths under
> `research_gaps_2026-12-06/`, so a `pages_<lens>/` folder there holds no page. Not filed: the saved pages, full texts
> and connector outputs of `pages_<lens>/`, `pages_critic/`, `pages_verify_eval/`, `pages_verify_mech/` and
> `pages_medication/`, each listed with its SHA-256, and with address and time read where the reader recorded them, in
> `research_gaps_2026-12-06_pages_manifest.tsv`; and the empty `lens_medication.bib`. None of the `.bib` drafts is in
> `docs/references.bib`.

Fable research pass, 6 December 2026 (model claude-fable-5-2 throughout, no fallback notice). Written for the owner,
answering: "can you please start a fable research pass to help me identify the exact ideal clinical and technical
research gaps for me to target with this project?" The first version (`report.md`, kept unchanged) read the
repository at commit e7dfc488; this version rechecked every passage it adds or corrects at commit 108060bd (equal to
origin/main; the two commits differ in `docs/preregistration.md` only after line 3585, so the earlier line numbers
hold). Nothing in the repository was edited, staged or committed.

**What changed in this version.** The critic's corrections (section 9, kept as written) are applied to sections 1 to
8, and section 10 lists each change. The restarted medication lens returned no gap, so nothing from it could be
folded in; sections 0, 2 and 7 say what that leaves open. No new source was read for this version.

## 0. What this report is, and what it is not

- **It is a synthesis, not new reading.** Five lens passes searched the literature (nosology, medication, genetic,
  mechanistic, evaluation) and a second pass verified each one's quotes, identifiers and fit claims. This report ranks
  what survived. I did not re-read the sources; I spot-checked six key quotations in the lenses' saved copies (all
  found) and read the row of decision 9.162 and four passages of `docs/preregistration.md` to check the fit claims.
- **One lens is still missing.** The medication lens stopped twice because the model fell back from Fable (the first
  pass and its restart), as the rule in CLAUDE.md requires. Its file is a stub with no gap, its bibliography is
  empty and its second verification (`verify_medication2.md`) records "no gap upheld, because none was asserted".
  Nothing from it is used here. The medication side is covered only where the other lenses touched it (gap L below)
  and by the critic's short check (two Consensus searches and one PubMed search, abstracts only; section 9.4), which
  shows that something is there and does not replace the lens. It is the least well searched part of this report.
  **A third Fable pass on that lens is owed** before the medication arm of any target is relied on.
- **A gap counts as stated only where a peer-reviewed source says it is open.** Each gap below says which half is
  stated and which half is an inference of the passes ("we searched and found none"). A search that finds nothing is
  not proof of absence; most such inferences rest on PubMed and Consensus only.
- **Scores and the recommendation are my judgement.** Section 6 lists every place where that is so.
- **Reading depth** is given beside each source: full text (read by search for the relevant passages, not cover to
  cover) or abstract only. Saved copies are under the `pages_<lens>/` folders named in section 8, and each lens
  report gives the file for each quotation. PubMed is the source of the bibliographic records; each source is given
  with its PMID or DOI.
- **No result exists on the current graph.** Every mention of an earlier measurement below is history on an earlier
  graph (the metabolic slice or v0.4, 3 to 8 October 2026) and is not evidence about the current one.

## 1. The short answer

Two targets fit the project as it stands, and they depend on each other.

**Technical target (T1).** No published measurement was found, for recorded psychiatric symptoms of held-out
perturbations, of whether a model that propagates a signed perturbation through curated physiology predicts better
than node degree and label popularity when the test perturbations share no disease cluster or mechanism target with
training, and of whether the wiring of the graph adds anything beyond its degree sequence. The general statements
behind this gap are the best sourced in the search; the specific absence is an inference from PubMed and Consensus
(section 6). The registered H1, H2, split and controls are that measurement, with three qualifications:

- **H2 is read only if H1 is confirmed** (`docs/preregistration.md:386`: "H1 first, and H2 only if that model's H1
  is confirmed, at the same level"). If H1 fails, the real-minus-rewired difference can still be reported, but only
  as a descriptive reading, and the account of how much apparent signal is leakage and node degree then rests on the
  baselines, the degree strata and the permuted controls.
- **The medication side must be counted first.** T1 can name medications beside genes only after the held-out
  medication sample and the symptoms it can score are counted on the rebuilt data (section 4, T1, risk b). Until
  then the claim is about held-out perturbations, and the pooled result may be carried by genes.
- **It exists only if the held-out test of item 38 stays in the exam**, which decision 9.162 left open. No technical
  target in this report survives removal of that test except gap B on planted worlds, and that validates the method
  and not the model. Whether the test stays is the owner's choice and is not read here as their intention.

The project already holds nearly all of the design, and a negative result on H1 is still a result.

**Clinical target (C1).** Classifications of psychotropic compounds sit at the molecular end or at the disorder end,
and no proposed alternative to current diagnosis has been tested against whether it separates presentations that are
treated differently. The project's modules are a space that links molecular perturbation to individual symptoms
across compound classes and single-gene disorders, and decision 9.162's tests 2 and 3 ask whether that space
differentiates treatment. This is what the owner already chose on 5 December 2026; the literature confirms it is
open. Three limits on the wording:

- **The space the review asks for is not the space the project builds.** The "representational space" of McCutcheon
  et al. 2025 is a space of patients, built from "broad and deep phenotyping of clinical cohorts and drug action
  across multiple levels of description". The project offers a knowledge-based analogue at the symptom level (genes
  and compounds placed by targets, product labels and HPO annotations), not that space.
- **The evidence is indirect** (agreement with guidelines and with published per-item trial effects, not patient
  outcomes), and the claim has to be worded to match.
- **A symptom-based space cannot separate presentations that differ only in history.** The same review gives the
  example of low mood with and without a history of manic symptoms (section 4, C1, risk f). And test 2 cannot run
  until a class can be assigned from a presentation, which no test covers yet (section 4, C1, "lacks").

**Optional third, bounded (C2).** Inborn errors of metabolism as the gene-side known-answer set: a 2025 review states
that how a metabolic deficit leads to a given psychiatric symptom is "largely unknown", several of these conditions
have a mechanism-matched treatment, and they are single-gene losses in the layer the graph is built on. It should not
be chosen before the psychiatric labels on metabolic genes are counted on the rebuilt data.

Why the two main targets need each other (my judgement): C1 reads the modules as mechanisms, and nothing yet shows
that the modules carry more than label co-occurrence or degree. T1 would show whether the model's predictions carry
more than degree and popularity (H1) and, if H1 is confirmed, more than the degree sequence of the graph (H2). That
is evidence about predictions, not about modules: the rewired comparison scores predictions, and no registered
reading compares modules learned on the real graph with modules learned on a rewired one. The evidence about
modules is gap B (the planted worlds, the co-occurrence control of the nosology readout and a module-level
comparison that would have to be added). So **gap B gates gaps C, D and E**, and so C1: it ranks seventh in the
table of section 3 by its score, and first in any order of work.

**The medication lens changed nothing here.** It returned no gap, so no medication gap replaces or joins T1, C1 or
C2. That is a statement about what was searched, not about the literature: the critic's short check found one stated
gap on the medication side (Marques et al. 2024, abstract only: the mechanisms of psychiatric adverse events of
medications "remain poorly understood") that could become a clinical target or a medication arm of C2's kind once a
lens has appraised it (section 7).

**Not searched.** The interaction framing of `docs/exploration_queue.md` item 25 (lines 1453-1463: two co-prescribed
compounds competing for one clearing enzyme, which the owner named for the exam on 12 November 2026) was searched by
no lens. It would rank low on fit today, because combinations are outside the labels and the item is parked, but it
is absent from this report because it was not searched, not because it was weighed and set aside.

## 2. How the lens gaps were consolidated

The four lenses that finished returned 34 gaps; many are the same gap seen from two sides. I merged them into 12
(A to L) and a low group. What the verifiers changed is carried into the wording. The medication lens adds no row:
its second verification upheld no gap because the lens asserted none (see the note under the table).

| Id | Consolidated gap | Built from | What verification changed |
|---|---|---|---|
| A | Leakage- and degree-controlled test of signed mechanistic propagation on symptom labels | M1, M2, M8, E1, E2, E5, G6, with E7 as a property | Upheld. E1's "deep models never beat the mean" is now contested (Miller 2026). A compound-disjoint adverse-event benchmark exists (CT-ADE 2025); what is absent is a mechanism-target or disease-cluster split. "First preregistered" is too broad (Choobdar 2019). |
| B | Whether a knowledge-structured model uses the structure, tested by a structure-matched random graph and planted answers | M3, E9, nosology 5 | Upheld, but the control is no longer rare for pathway-structured networks, and its usual answer is that structure adds nothing (Caranzano 2026). Subtypes from different inputs do not agree (Hannon 2025). |
| C | One space linking what a compound does at its targets to individual symptoms, across classes | nosology 1, M6 (narrowed) | Upheld with a weaker base: one review states it. M6 not upheld as worded: hand-built models already carry receptor pharmacology to PANSS totals (Geerts 2012; Spiros 2017). |
| D | No alternative classification shown to guide treatment better; classes almost never tested on treatment differentiation | nosology 3 | Upheld; three attributions corrected. |
| E | Item-level effects of compounds measured for few classes; none predicted from mechanism | nosology 4 | Upheld; the second half is inference. Leucht 2026 could not be confirmed and is not cited. |
| F | A symptom grouping anchored in molecular mechanism compared with the co-occurrence grouping | nosology 2 | **Not upheld as worded.** Genetically anchored symptom groupings exist and were compared with phenotypic structure (Thorp 2021; Adams 2024; Piazza 2024). Open only at the pathway and compound level, as inference. |
| G | How a metabolic deficit leads to a given psychiatric symptom; no model predicts it | G1 | Upheld; fit lowered to medium: most of the conditions carry intellectual disability, and about 93 percent show structural brain damage. |
| H | Whether a rare genetic diagnosis should change the choice of psychotropic medication | G2 | **Not upheld as worded** ("one gene only" is wrong). First clause stands (Lenz 2025). Mechanism-matched treatment exists for a set of treatable metabolic conditions. |
| I | Direction of effect: signs mostly unknown or disputed; no head-to-head of signed against unsigned propagation for phenotypes | G3, M4 | Upheld; "little better than chance" replaced by the three figures of Chen 2025. One 2026 preprint (PhysioMap, not peer reviewed) is a near case. |
| J | Many mechanisms to one syndrome, one mechanism to many; convergence unexplained | nosology 6, G4 | Upheld; "no classification represents either" is inference; the convergence result rests on one zebrafish study. |
| K | Recording follows research attention; methods read unrecorded as absent | E3, G5 | Upheld; a biomedical source states it directly (Molotkov and Artomov 2023). HPO does hold asserted absences, so "none for genes" is not established. |
| L | Which targets cause which adverse effects, tested under a mechanism split; labels confounded by indication | M7, evaluation missed gap 3 | **Not upheld as worded.** Human-genetics work now addresses the causal-target question (Minikel 2025; Duffy 2025; Elmore 2025). Narrowed. The medication lens, restarted, stopped again and added nothing to this row. |

**Low group** (limits to state, by-products or another project): E4 corrected performance estimates; E6 recorded
absences (refuted as worded: CT-ADE holds arm-level absences); E8 calibration; M5 the metabolic sign convention; M9
transfer of curated edges to brain; G7 dimensional effects of rare variants; nosology 7 as far as it needs
development and cohorts; nosology 8 symptom networks; nosology 9 as far as it concerns thresholds for action;
tolerability by genetic diagnosis (needs a gene and a medication together, combinations are parked); metric
sensitivity and interval reliability (two points the evaluation verifier raised, useful as methods notes).

**Moved out of the low group.** The other half of nosology 9, assignment of a class at presentation, is no longer
here. The owner ruled that a class "must be assignable at presentation" (decision 9.131 (c), quoted in the row of
9.162), and test 2 cannot be run without some version of it, so it is now in C1's "lacks" as a precondition
(section 4).

**The medication lens: no gap upheld, none folded in.** `lens_medication.md` is a stub and `lens_medication.bib` is
empty; the second verification gives no verdict because there was no gap to judge. Four candidate angles are named
in the lens's log. None was appraised, none is a gap of this report and none is scored in section 3. They are
listed so the next pass starts from them, each with why it is not used:

| Candidate angle (from `lens_medication.progress.md`) | State | Why it is not a gap here |
|---|---|---|
| Mechanisms of psychiatric adverse events of non-psychiatric medications are poorly understood (Marques et al. 2024, PMID 39111563) | Fragment "remain poorly understood" confirmed in the PubMed abstract by the verifier and the critic; abstract only, no full text held | No fill check for 2024 to 2026, no fit check against the admitted compound set. The critic reads it as the medication-side twin of gap G (its inference). |
| Target-to-adverse-event attribution checked against orthogonal evidence (Sutherland et al. 2023, PMID 37468498: "64% of putative ADRs linked to target activity in key literature reviews are not statistically significant in SPD") | Sentence confirmed verbatim in abstract and full text by the verifier | Overlaps gap L; whether it adds to L was not tested. The resource's licence is unverified. |
| Confounding by indication in label and report data (Huang et al. 2026, PMID 41876492) | The lens's wording was a paraphrase; the sentence is a stated limitation of one model | Not a statement about the field, so on its own it does not carry the angle (the verifier's correction). |
| Psychiatric adverse events resolved to individual symptom items and not to system-organ classes | No source named | An idea, with no stated gap behind it yet. |

## 3. Ranking

Each criterion is scored 0 to 3 by me. (1) Evidence the gap is real and still open. (2) Fit: what the project as
registered can show without a different project. (3) Novelty against the closest prior work. (4) Clinical value if
it succeeds and what a negative result would still say. (5) Whether the owner can follow and defend it at the exam.
The numbers are a way to show my reasoning, not a measurement; a difference of one point between two gaps means
little. **The table is a list of what is open, not an order of work.** The sum hides one dependency: gap B ranks
seventh on its score and gates C, D and E (section 1). No medication gap is added, because none was upheld; the
scores below are those of the first version, with the two notes under the table.

| Rank | Gap | Kind | (1) | (2) | (3) | (4) | (5) | Sum |
|---|---|---|---|---|---|---|---|---|
| 1 | A. Leakage- and degree-controlled test of signed propagation on symptom labels | technical | 3 | 3 | 2 | 2 | 3 | 13 |
| 2 | D. Treatment differentiation as the test of a classification | clinical | 3 | 2 | 2 | 2 | 2 | 11 |
| 3 | C. One space from targets to individual symptoms | both | 2 | 2 | 2 | 3 | 2 | 11 |
| 4 | E. Item-level relief predicted from mechanism | both | 2 | 2 | 3 | 2 | 2 | 11 |
| 5 | I. Signed against unsigned propagation; direction of effect | technical | 2 | 2 | 3 | 1 | 3 | 11 |
| 6 | G. Psychiatric symptoms of inborn errors of metabolism | clinical | 3 | 1 | 2 | 2 | 3 | 11 |
| 7 | B. Does the model use the structure (random-structure null, planted answers) | technical | 3 | 2 | 2 | 1 | 2 | 10 |
| 8 | F. Mechanism-anchored symptom grouping against co-occurrence | clinical | 1 | 2 | 2 | 2 | 2 | 9 |
| 9 | H. Genetic diagnosis and choice of medication (known-answer check) | clinical | 2 | 1 | 2 | 2 | 2 | 9 |
| 10 | J. Heterogeneity, pleiotropy and convergence | both | 3 | 1 | 1 | 2 | 2 | 9 |
| 11 | K. Labelling propensity tied to research attention | technical | 2 | 2 | 2 | 1 | 2 | 9 |
| 12 | L. Adverse effects from targets under a mechanism split | both | 2 | 2 | 1 | 2 | 2 | 9 |

Notes on the scores (my judgement, following the critic):

- **A, fit.** The 3 holds on the branch where H1 is confirmed and H2 is then tested. On the other branch the wiring
  comparison is descriptive and the fit is nearer 2 (sum 12). The rank does not change either way.
- **E, fit.** The 2 does not reflect a conflict inside test 3 that the critic inferred: on the medication side the
  model is trained that a compound induces items on which test 3 asks whether it relieves them (section 4, C1, risk
  g). I have left the score and state the conflict; a point lower would put E beside B.

### A. Leakage- and degree-controlled test of signed propagation on symptom labels (13)

1. **Evidence, 3.** Stated by several independent sources. Garrido-Rodriguez et al. 2022, Mol Syst Biol, PMID
   35880747 (full text): "We could not find an independent study that benchmarked the methods described in this
   Review". Zietz et al. 2024, GigaScience, PMID 38323677, doi 10.1093/gigascience/giae001 (full text): "performance
   attributable to factors other than degree is often only a small portion of overall performance". Yilmaz et al.
   2025, PNAS, PMID 40493194, doi 10.1073/pnas.2416646122 (full text): "a simple predictive model that uses bias as
   the only feature outperforms sophisticated models". Briere et al. 2026, Bioinformatics, PMID 42623034, doi
   10.1093/bioinformatics/btag608 (full text): "current benchmarking practices may overestimate how well KGE models
   generalize to practical applications". Kernfeld et al. 2025, Genome Biol, PMID 41250104 (full text): "most
   evaluations are negative, with very simple baselines often performing at least as well as the benchmarked
   methods". Still open for this task: the 2025 and 2026 benchmarks score expression in cell lines or unsigned
   graphs, and they disagree with one another (Rahimi 2026 and Briere 2026 find wiring matters; Zietz 2024 and
   Lazareva 2021 find it mostly does not; Miller et al. 2026, Nat Biotechnol, PMID 42823510, abstract only, finds
   deep models "can outperform uninformative baselines" once metrics are calibrated). That no such test exists for
   symptom labels on a signed physiology graph is an inference from the searches of three lenses.
2. **Fit, 3 if H1 is confirmed, nearer 2 if not; and on one condition.** The registration holds it: H1 is "the tested model minus the best registered
   baseline" on the held-out set, also within degree strata, with six baselines including popularity and
   degree_popularity (`docs/preregistration.md:3434-3441`; `experiments/score_confirmatory.py:86`); H2 is the real
   graph against a graph rewired within each relation, read only if H1 is confirmed
   (`docs/preregistration.md:386`); the split holds a medication out whole "when any of its
   targets is in it" (`docs/preregistration.md:1857-1860`) and genes by disease cluster; permuted-label and
   permuted-target controls are registered. The condition: decision 9.162 says "whether that held-out test stays, as
   a supporting reading of model validity, is open". If it goes, this gap goes with it.
3. **Novelty, 2.** Each element exists elsewhere: degree-preserving permutation (Zietz 2024), rewired controls (Rahimi
   2026), leakage-aware splits (DataSAIL, Joeres et al. 2025, PMID 40199913; Briere 2026), a compound-disjoint
   adverse-event benchmark (CT-ADE, Yazdani et al. 2025, Sci Data, PMID 40069213, full text). What was not found is
   the combination, on symptom labels, with a signed mechanistic graph, a split by mechanism target and disease
   cluster and everything fixed in advance. That "not found" carries a caveat: degree-bias and leakage audits of
   link prediction are published at machine-learning conferences PubMed does not index, and no pass searched dblp or
   the proceedings' own pages. The project would contribute one measured case for a new label type, not the first
   statement of the problem.
4. **Value and the negative result, 2.** Clinical value is indirect. The strength is that both outcomes say
   something: a positive result is evidence that curated physiology carries symptom-level signal beyond study bias; a
   negative one is "a measured account of how much apparent signal in this task is leakage and node degree"
   (`docs/research_summary.md:43, 69`), which these sources say is missing. If H1 fails, that account rests on the
   baselines, the degree strata and the permuted controls, with the rewired difference as a descriptive reading
   only. The stronger negative prior is on H1 (Zietz 2024; Yilmaz 2025; Kernfeld 2025; Ahlmann-Eltze 2025). On H2
   the evidence is mixed: Caranzano et al. 2026, Brief Bioinform, PMID 42561153 (full text) found "randomized models
   achieved performance statistically indistinguishable from biologically informed counterparts", but that is
   randomised pathway annotation inside sparse neural networks on cancer omics, a different control on a different
   model class; the design nearest to H2 is Rahimi et al. 2026, where the biological network "outperformed 25
   degree-preserving rewired and 25 fully random networks", and Briere et al. 2026 "find no evidence that predictions
   are driven by degree alone" (both as the critic quotes the PubMed abstracts, section 9.3); Zietz 2024 points the
   other way.
5. **Defendable, 3.** One sentence states it, the design is the owner's own registration, and each control answers a
   named criticism in the literature.

### D. Treatment differentiation as the test of a classification (11)

1. **Evidence, 3.** McGorry et al. 2025, Psychol Med, PMID 39911018, doi 10.1017/S003329172400223X (passages), of
   RDoC, HiTOP and clinical staging: "None is yet fit for purpose." Kotov et al. 2024, Mol Psychiatry, PMID 38351173,
   doi 10.1038/s41380-024-02410-1 (passages; said of the psychosis superspectrum): further research is needed on "the
   impact of alternative diagnostic systems on objective criteria such as treatment outcomes". Brucar et al. 2023,
   Biol Psychiatry, PMID 36841702 (passages): among brain-based subtyping studies, tests of differential treatment
   response were used in 0 percent (the share using "differential treatment responses over time" as a validation;
   the same paper gives 8 percent for longitudinal follow-up of subtype stability "or differential treatment response
   by subtype", so "almost absent" is the accurate reading). A second, independent source from the pharmacology
   side, found by the critic in McCutcheon et al. 2025 (full text passages): "The proposal that response to
   treatment might be a probe of underlying biology and thereby a means of identifying more biologically homogenous
   subgroups has, for example, been put forward". One partial exception: Tozzi et al. 2024, Nat Med, PMID 38886626 (abstract only),
   imaging biotypes in depression and anxiety distinguished by response to treatment in 250 randomised participants.
2. **Fit, 2.** Decision 9.162 claims exactly this and has three tests. But the project holds no patient data, so it
   can show agreement with guidelines (test 2) and with published per-item effects (test 3), not better outcomes,
   which is what Kotov et al. ask for. Kotov et al. also note that guidelines "are tied to traditional disorders", so
   a guideline check can show consistency with current practice and no more (the lens's inference, which I share).
3. **Novelty, 2.** No classification derived from molecular mechanism was found tested this way; Tozzi 2024 is the
   nearest and uses imaging in patients.
4. **Value and the negative result, 2.** High value if it holds. A negative result is weak evidence: item-level data
   are sparse and unreliable (gap E) and guidelines inherit the old categories, so failure to agree has several
   explanations other than a wrong model.
5. **Defendable, 2.** Easy to state; the hard question at the exam is "how is agreement with guidelines evidence for
   a classification meant to replace the categories the guidelines use", and the answer has to be prepared.

### C. One space from targets to individual symptoms (11)

1. **Evidence, 2.** One peer-reviewed review by one group states it: McCutcheon et al. 2025, Biol Psychiatry, PMID
   39709070, doi 10.1016/j.biopsych.2024.12.004 (full text): classification schemes "mostly focus on the poles of
   this multilevel approach, namely molecular level targets at one end and clinical disorders at the other", and the
   authors propose evaluating molecular and clinical effects "in the same “representational space”". The same
   paragraph says initial work exists but "has remained connected to existing diagnostic categories" (its references
   67 and 68, read by neither pass). Kas et al. 2025, Mol Psychiatry, PMID 40533548 (full text) supports a
   neighbouring point, a "‘bottom-up’ rebuilding of syndromes and symptoms, starting from biological processes".
   Fill check: receptor-profile work stays on the pharmacology side or within one class (McCutcheon et al. 2023, PMID
   37061079, abstract only; Lange-Asschenfeldt et al. 2025, doi 10.1016/j.euroneuro.2025.07.011, abstract only); one
   preprint relates receptor engagement across 49 psychotropics to cognition in patients (Watson et al., medRxiv,
   posted 13 October 2026, doi 10.64898/2026.10.12.26365151, **not peer reviewed**, abstract only).
2. **Fit, 2.** The modules are a knowledge-based analogue of such a space, with propagation from target to
   downstream physiology and with genes and compounds in one model (targets, product labels, HPO annotations,
   present or absent). It is not the space McCutcheon et al. describe, which is a space of patients from "broad and
   deep phenotyping of clinical cohorts", with compounds characterised by how "they shift individuals across this
   latent space". The sentence of the review that the project does answer to is: "In between these two extremes,
   however, are mediating levels of neuronal circuits, cognitive/behavioural processes, and symptom level phenomena.
   Characterising the impact of compounds at these levels has the potential to generate schemes that more
   meaningfully capture the spectrum of a drug's effects". The project works at one of those levels (symptoms).
3. **Novelty, 2.** Hand-built circuit models already go from receptor profile to a clinical scale total for one
   disorder (Geerts et al. 2012, PLoS One, PMID 23251349; Spiros et al. 2017, PMID 28062203; abstracts only). The
   difference is breadth (many perturbations, many symptoms, items and not totals) and a held-out test.
4. **Value and the negative result, 3.** This is the gap closest to the owner's stated purpose, "the basis for a
   data-defined psychiatric nosology". A negative result (the space predicts nothing held out, or equals
   co-occurrence) says a knowledge-based space of this kind is not enough, which bears on the proposal itself.
5. **Defendable, 2.** The framing is quotable. The weak point is that one review carries it, and the examiners may
   ask what "clinical effects" means when the clinical side is product labels.

### E. Item-level relief predicted from mechanism (11)

1. **Evidence, 2.** Measured side stated: Seifert et al. 2025, Naunyn-Schmiedeberg's Arch Pharmacol, PMID 39230588
   (full text; a perspective): symptom-grouped trials "have rarely performed so far". Boschloo et al. 2023, Transl
   Psychiatry, PMID 36681669 (full text): "more research is needed on the reliability and validity of assessing
   individual symptoms with separate items". Item-level effects exist for SSRIs, mirtazapine and amitriptyline
   (Hieronymus et al. 2024, EClinicalMedicine, PMID 39568633, abstract only; Piazza et al. 2025, Nat Ment Health,
   PMID 41211530, abstract only, sertraline). That nobody predicts a compound's item-level profile from its targets
   across classes is an inference from two indexes, searched twice.
2. **Fit, 2.** Test 3 of 9.162 is this comparison and the project's symptoms are scale items. Bounded by the few
   classes with published item data, low item reliability, no dose on either side and scale items that also
   capture adverse effects (Boschloo 2023), which the project keeps apart from relief.
3. **Novelty, 3.** No peer-reviewed example found.
4. **Value and the negative result, 2.** Useful if rank agreement is found. A null is weak: Kappelmann et al. 2020, BMC
   Med, PMID 32498707 (passages), a registered report, found it "remains unclear whether true symptom-specific
   treatment differences exist".
5. **Defendable, 2.** Derived relief has open design choices (the construct weighting, the opposition unit) that are
   the owner's and not yet fixed; an agreement rule must be fixed before outputs are compared.

### I. Signed against unsigned propagation; direction of effect (11)

1. **Evidence, 2.** Stated: Garrido-Rodriguez 2022 (full text): "we only know the function (e.g., activatory or
   inhibitory) of less than 5% of the known phosphorylations that occur in human cells"; Türei et al. 2021, Mol Syst
   Biol, PMID 33749993 (full text): resources give "contradictory information" on direction and sign; Minikel and
   Nelson 2025, PLoS Genet, PMID 40163513 (full text): their analysis "does not account for direction of effect ...
   primarily due to a lack of annotations in the source databases". Direction is predicted well per gene and poorly
   per gene and disease pair (AUROC 0.95, 0.85 and 0.59, or 0.71 where genetic evidence is rich; Chen et al. 2025, npj
   Drug Discov, PMID 41050905, full text). The absence of a head-to-head of signed against unsigned propagation for
   phenotypes is an inference, in line with the project's own searches of 7 October and 28 November 2026
   (`docs/research_summary.md:254`). Near case: PhysioMap, bioRxiv, posted 7 August 2026, doi
   10.64898/2026.08.03.742471, **not peer reviewed**, abstract only (a signed steady-state solver on rare metabolic
   disease, compared with shortest signed paths, both signed).
2. **Fit, 2.** H1 already sets the signed model against an unsigned random walk, but those differ in more than sign.
   A clean answer needs one arm the registration does not hold: the same encoder with signs set positive or permuted
   within relation (a grep of the code found none). The labels are not direction-resolved, so gene-level direction
   cannot be tested.
3. **Novelty, 3.** None found.
4. **Value and the negative result, 1.** Mostly technical. Either outcome is clear: signs help, or they do not at
   the current quality of curated signs (finding 17 on the 4 November 2026 graph: 376 of 382 electrogenic reactions
   with the wrong electrical sign, fix ruled and not built).
5. **Defendable, 3.** Simple to explain and squarely on the project's first rule, the version closest to physiology.

### G. Psychiatric symptoms of inborn errors of metabolism (11)

1. **Evidence, 3.** Saxena and Marin-Valencia 2025, Biol Psychiatry Glob Open Sci, PMID 39935824, doi
   10.1016/j.bpsgos.2024.100443 (full text, re-fetched by the verifier): "the precise mechanisms by which specific
   metabolic deficits contribute to distinct psychiatric phenotypes remain largely unknown". Models so far predict
   biochemical markers (Thiele et al. 2020, PMID 32463598, abstract only) or one condition (Liu and Westerhoff 2023,
   PMID 36880400, abstract only). No model predicting psychiatric symptoms across many such conditions was found
   (inference, two passes).
2. **Fit, 1 until counted.** These are single-gene losses in the layer the graph is built on. But the same review
   reports that neurodevelopmental disorders are 64.3 percent of the psychiatric manifestations and that "structural
   brain damage occurred in approximately 93% of IEM cases with psychiatric manifestations", a route a steady state
   with no development or accumulation cannot represent. The usable subset (adolescent or adult psychiatric
   presentation without gross structural change) may be small, and the 0.30 frequency filter with thin recording of
   psychiatric features (gap K) may leave few labels. The count does not exist until the rebuild.
3. **Novelty, 2.** High against peer-reviewed work; PhysioMap (not peer reviewed) is close in design.
4. **Value and the negative result, 2.** Recognition is a real clinical problem (van de Burgt et al. 2023, PMID
   36436739, abstract only: psychiatric presentation "often hampers recognition by psychiatrists"). A negative
   result is hard to read if the labels are few.
5. **Defendable, 3.** Phenylketonuria is an example any examiner knows.

### B. Does the model use the structure (10)

1. **Evidence, 3.** Caranzano 2026 (above); Esser-Skala and Fortelny 2023, npj Syst Biol Appl, PMID 37816807 (full
   text): of 25 models "only the BIOS model was trained in replicates"; Brucar 2023: "clustering algorithms present
   partitions in almost any case"; Hannon et al. 2025, Biol Psychiatry Glob Open Sci, PMID 40236632 (abstract only; a
   registered report): "almost no agreement between the resulting subtypes of the 6 approaches". Not found: the same
   control plus recovery of planted modules for a signed mechanistic model with symptom labels (inference; nearest is
   Nordenstorm et al. 2026, PMID 42502984).
2. **Fit, 2.** H2, the co-occurrence control of the nosology readout ("that difference is the readout's only positive
   claim", `docs/preregistration.md:2095-2104`) and the planted worlds of 9.162 test 1 are built for it. Missing:
   modules compared with modules learned on a structure-matched random graph, and the planted-world recovery rate
   stated as the method's ceiling. Independent replication, which the reviews rank highest, is disclaimed.
3. **Novelty, 2.** The safeguards are known; applying them to a mechanism-derived symptom grouping is new as far as
   two indexes show.
4. **Value, 1.** A methods result. It decides whether C, D and E can be read at all, so its place in the order of
   work is first whatever its sum.
5. **Defendable, 2.** History to be ready for: on the October slice 0 of 62 module rows passed the sufficiency test
   (an earlier graph, not evidence about the current one).

### F, H, J, K, L (9 each), in brief

- **F.** Stated: HiTOP "classifies clinical phenomena without specifying their etiology or mechanisms" (DeYoung et
  al. 2024, PMID 39480338, passages). The claim that no mechanism-anchored symptom grouping has been compared with
  co-occurrence fails at the genetic level (Thorp et al. 2021, doi 10.1038/s41562-021-01094-9; Adams et al. 2024, doi
  10.1017/s0033291724001880; abstracts only). Open at the pathway and compound level only, by inference. The
  project's control is co-occurrence of labels across perturbations, not covariance of symptoms across patients, and
  must be described that way. Best used inside C1 as a comparison with the genomic symptom factors.
- **H.** Stated: whether a rare genetic diagnosis should change psychotropic medication "for most children with NDDs
  is unknown, and is a recognized clinical and research priority" (Lenz et al. 2025, PMID 40275179, full text). A
  known-answer set exists and is larger than the lens said (Sriretnakumar et al. 2024, doi 10.1002/ajmg.a.63609,
  abstract only: 108 treatable disorders). Using it would be a fourth test beside 9.162's three, and the owner has
  not ruled on that. Dietary and cofactor treatments are not in the label set.
- **J.** Stated: heterogeneity and pleiotropism are "One obstacle, often minimized" (McGorry 2025). The noisy-OR
  head can express both; there is no evidence yet that learned modules are identifiable mechanisms, and patient-level
  studies find genotype explains 1 to 21 percent of trait variance (Chawner et al. 2021, PMID 33384013, full text),
  a ceiling for any gene-level model. A property to describe, not a target.
- **K.** Stated: the random-labelling assumption "is often adopted without proper justifications" and is violated in
  gene prioritisation (Molotkov and Artomov 2023, PMID 37745001, abstract only); "less than 10% of publications
  provided details regarding neuropsychiatric diagnoses" in reports of new genetic conditions (AlMail et al. 2024,
  PMID 38582909, full text). The registered likelihood already has a popularity slope; whether it differs from zero
  and whether the result changes with the propensity held constant is one secondary analysis. It waits on decision
  9.90's open parameters. A cheap check owed: count HPO's NOT-qualified psychiatric rows on the rebuilt labels.
- **L.** Narrowed to: whether a signed propagation model, and not a genetic-evidence score, predicts adverse effects
  under a mechanism-target split, and how much of a held-out score rewards predicting the indication. Recent
  progress on the causal-target question: Minikel and Nelson 2025 (full text), Duffy et al. 2025, PMID 41027901
  (full text read by the verifier), Elmore et al. 2025, PMID 40720497 (abstract). Closest work to the medication
  arm: Huang et al. 2026, Transl Psychiatry, PMID 41876492 (full text). **This is the gap the missing lens should
  have covered; its score is the least reliable in the table.** The lens is still missing, so the score stands
  untested. A medication-side clinical target may sit under the Marques 2024 angle of section 2 and not under L's
  wording (the critic's suggestion, unappraised).

## 4. Proposed targets

### T1 (technical). How much of symptom prediction from a physiology graph is degree, how much is wiring and does signed propagation add to either

**Exact gap statement.** Methods that propagate a perturbation through curated prior knowledge have almost no
independent benchmarks (Garrido-Rodriguez 2022), performance in biomedical link prediction is often mostly degree
and study bias (Zietz 2024; Yilmaz 2025), and random splits overstate generalisation (Briere 2026; Ru et al. 2026,
PLoS Comput Biol, PMID 43008011, a Perspective whose review status is not stated, cited only beside the others). No
published test was found (inference from three lenses, searching PubMed and Consensus; machine-learning proceedings
outside PubMed were not searched directly) that scores a signed mechanistic model on recorded clinical symptoms of
held-out perturbations, with test perturbations sharing no disease cluster or mechanism target with training,
against degree and popularity baselines fixed in advance and against a rewired graph. The perturbations are genes
and medications in the registered design; whether the medication side supports a result of its own has to be
counted on the rebuild before the statement names medications (risk b).

**The claim the project would test.** Item 38 as registered: "the registered model predicts the labelled symptom
associations of perturbations held out by leakage group better than the registered baselines, given current curated
physiology" (H1), and the content of the graph, not its degree sequence alone, carries the prediction (H2). The
order is registered: "H1 first, and H2 only if that model's H1 is confirmed, at the same level"
(`docs/preregistration.md:386`). So H2 is a tested claim only on the branch where H1 holds. On the other branch the
real-minus-rewired difference is a descriptive reading and carries no test.

**What the registered design already measures.**
- H1: model minus the best of six baselines on macro and micro AUPRC, also within degree strata, paired bootstrap
  over leakage groups (`docs/preregistration.md:3434-3441`).
- H2: the real graph against a graph rewired within each relation, read after H1 and only if H1 is confirmed. The
  rewiring is already specified (`docs/preregistration.md:541-548`): every stored edge is swapped within its
  relation, "the null graph keeps every in- and out-degree per relation", a registered option keeps reciprocated
  relations symmetric and `encodes` is not rewired (line 931). Where the sign is carried by the relation this
  preserves signed degree.
- The split by target partition and disease cluster (`docs/preregistration.md:1857-1860`, item 25a), drawn once.
- Permuted-label and permuted-target controls; a descriptive reading by literature volume.
- Preregistration with machine-checked rules, which answers the point that evaluation "has enough degrees of freedom
  to show many methods as the best performer" (Kernfeld 2025).

**What it lacks.**
- A result. The held-out set is not drawn, the v5 graph is to be rebuilt and finding 17's sign fix is not built.
- A decision that the test stays. Decision 9.162 left open whether the held-out test remains and whether the single
  draw becomes cross-validation; changing the draw changes what was registered.
- A demonstration that the metric can detect an effect when one exists. Miller 2026 (abstract only) reports common
  metrics "are frequently miscalibrated" and proposes positive and negative control baselines. The planted worlds
  could supply the positive control and the permuted-label run the negative one (the verifier's suggestion; nothing
  registered).
- Optional, for gap I: one arm with the same encoder and signs removed or permuted within relation. Without it a
  win over the random walk cannot be attributed to signs.
- A stated number of rewired graphs per seed. This is the only part of the rewiring left unstated (Rahimi et al.
  2026, Bioinform Adv, PMID 43115712, full text, used 25; the critic reports that the project's earlier readings
  used one seed or 20, which I did not check). The first version listed preservation of signed degree as missing;
  that was wrong, it is registered (above).
- A count of the medication side on the rebuilt data: held-out medications, their positive pairs and the symptoms
  that reach five positives in the test set (risk b).
- A module-level version of the wiring control. The rewired comparison scores predictions; no registered reading
  compares modules learned on the real graph with modules learned on a rewired one, so T1 alone does not show that
  the modules carry more than degree (gap B).
- A reading that removes pairs where the symptom belongs to the medication's indication, to measure how much of the
  score is indication (the project's assumption A4 names the problem; nothing registered measures it).
- By design: no time split and an undated graph built over every perturbation
  (`docs/preregistration.md:3446-3451, 3720`), so the strongest check in Briere 2026, an independent test set, is
  out of reach. To be stated as a limit.

**Closest prior work and the difference.**
- Zietz 2024: degree-preserving permutation on an unsigned knowledge graph, generic edges. The project applies the
  same idea to a signed physiology graph and symptom labels.
- Kernfeld 2025: held-out perturbations, mean baselines and network controls for expression in cell lines. The
  project's readout is clinical symptoms and its split removes mechanism relatives.
- Huang 2026: adverse effects of psychiatric medications from a knowledge graph, AUPRC 0.364 on SIDER; a search of
  its text found no degree-only baseline, rewired control, target-partition split or edge signs (lens reading by
  sentence search).
- CT-ADE 2025: compound-disjoint splits for adverse events, no mechanism split, no graph.
- Santolini and Barabási 2018, PNAS, PMID 29925605 (abstract only): topology alone recovers the sign of
  perturbation patterns in biochemical models; molecular readouts.

**Risk.** (a) The model does not beat the baselines; the literature's prior points that way, and on the October
slice no trained model beat the random walk (history, earlier graph). The design makes that outcome reportable, but
the owner should decide in advance that a null is an acceptable exam result. If H1 fails, H2 is not tested, and
what is reported about wiring is descriptive. (b) Power, and the medication side in particular. On the October 2026
label build (history: an earlier graph and symptom list, not evidence about the current labels) the kept medication
pairs were 418 over 61 medications (`docs/preregistration.md:115`); a seventh of that is about nine medications, and
the macro average takes only symptoms with at least five positives (`docs/preregistration.md:121`), so on counts of
that order few symptoms could be scored on the medication side and the pooled result would be carried by genes. A
later count in the registration has 222 medications with 14.5 percent held out by the target partition
(`docs/preregistration.md:1133, 1878`), approximate until the rebuild. This is a reason to count before T1 names
medications, not a finding about the current labels. (c) The target disappears if 9.162's discussion ends with the
held-out test removed, and nothing technical replaces it: gap B on planted worlds validates the method and not the
model, and gap I's signs-removed arm would have nothing to be scored on. (d) "One measured case", not a general
benchmark, unless split files are released, which needs the label licences checked.

### C1 (clinical). A tested space from molecular perturbation to individual symptoms, judged by whether it differentiates treatment

**Exact gap statement.** Classifications of psychotropic compounds "mostly focus on the poles of this multilevel
approach, namely molecular level targets at one end and clinical disorders at the other" (McCutcheon et al. 2025),
and of the proposed alternatives to current diagnosis "None is yet fit for purpose" (McGorry et al. 2025), with
tests against treatment differentiation almost absent (Brucar et al. 2023, for brain-based subtypes). No
representation was found (inference, two indexes) that links targets to individual symptoms across compound classes
and single-gene disorders, is tested on held-out perturbations and is then checked against treatment
differentiation.

What the first quotation does and does not support: McCutcheon et al. go on to propose a "representational space"
that is a space of patients ("broad and deep phenotyping of clinical cohorts and drug action across multiple levels
of description"; individuals "characterised across multiple neurobiological and behavioural measures"). The project
does not build that. The stated half of C1 is carried by the review's sentence on the levels between the poles:
"Characterising the impact of compounds at these levels has the potential to generate schemes that more meaningfully
capture the spectrum of a drug's effects". The project is a knowledge-based analogue at one of those levels, the
symptom level, and at none of the others (circuits, cognitive and behavioural processes).

**The claim the project would test.** Decision 9.162, in the owner's framing: "the mechanism-driven nosology
differentiates treatment", tested three ways. Worded to match the evidence available (my wording, for the owner to
accept or change): *symptom classes derived from mechanism modules are consistent with how presentations are treated
differently, and each compound's derived relief profile agrees in rank with published per-item trial effects, beyond
what label co-occurrence gives.* The last clause names a control the project does not hold for tests 2 and 3: it
would have to be designed (see "lacks").

**What the design already measures.**
- Test 1, built and run on planted worlds on 5 December 2026 (synthetic only; its reading is owed): whether the
  method recovers planted classes that differ in treatment response, with a negative control.
- The registered nosology readout with its co-occurrence control (`docs/preregistration.md:2095-2104`). This is less
  than it sounds: the readout clusters symptoms, is fitted in sample and "carries **no** claim that the grouping
  predicts anything held out" (`docs/preregistration.md:1989-1991`), and the co-occurrence control is registered
  for that clustering only.
- Genes and compounds in one model; symptoms are scale items, the unit the item-level trial literature uses.

**What it lacks.**
- Evidence that modules are more than co-occurrence or degree. This is gap B: the planted worlds, the co-occurrence
  control and a module-level comparison with a rewired graph that is not registered. T1's H2 bears on predictions
  and not on modules, and is tested only if H1 is confirmed. Gap B gates C1; C1 should not be read before it.
- **Assignment at presentation, a precondition of test 2.** The owner ruled that a class "must be assignable at
  presentation" (decision 9.131 (c), quoted in 9.162). Test 2 needs a rule that turns a presentation (a set of
  symptoms) into module activations and a class, which the decision row calls "an inverse step no test covers yet".
  Without that rule test 2 cannot be run.
- A co-occurrence or degree control for tests 2 and 3. None is registered.
- A list, fixed in advance, of which guideline distinctions can be expressed in symptoms alone (risk f).
- The guideline distinctions for test 2 and the item-level data for test 3 (Fable passes already scheduled; not
  repeated here), and an agreement rule for each **fixed before model outputs are compared** with them. Derived
  relief has open design choices that are the owner's.
- A comparison with existing groupings of the same symptoms. Hannon 2025 recommends that investigators "incorporate
  systematic comparisons between their approach and alternative/previous approaches"; the genomic symptom factors
  (Thorp 2021; Adams 2024) and HiTOP's placement of the same items are available comparators (the nosology
  verifier's suggestion).
- Patient-level evidence. STAR*D and CATIE would test differentiation directly and need a faculty lead recipient.
- Dose: compounds enter at magnitude 1, and the published item-level analyses also lack dose information.

**Closest prior work and the difference.**
- McCutcheon et al. 2023 (abstract only): 27 antipsychotics by 42 receptors, clusters that "predict out-of-sample
  clinical effects". One class, compounds clustered and not symptoms, binding affinity with no propagation.
- Tozzi et al. 2024: imaging biotypes tested on treatment response in patients, two diagnoses. The project has no
  patients but covers many compound classes and genes from public knowledge.
- Geerts 2012 and Spiros 2017: hand-built circuit models predicting PANSS totals for schizophrenia. The project is
  learned, spans disorders and works at item level, with a leakage-controlled test.
- Boschloo 2023 and Hieronymus 2024: the measured item-level effects the project would be compared with.

**Risk.** (a) The evidence is indirect, and a guideline check is partly circular because guidelines are written
around the categories a new classification would replace. (b) Item-level effects may be too small or too unreliable
to test against (Kappelmann 2020); scale items mix relief with adverse effects (Boschloo 2023; Piazza 2025). (c)
The gap statement for the shared space rests on one review; references 67 and 68 of McCutcheon 2025 should be read
before the exam, because they are the "initial work" that most nearly fills it. (d) Two reviews argue that claims of
a new paradigm are "not well grounded" (Stein et al. 2022, PMID 36073709, abstract only; Fusar-Poli et al. 2019,
PMID 31059629, abstract only); a modest wording is easier to defend. (e) A competing line is moving at patient level
(Watson et al. 2026, not peer reviewed). (f) **The history limit.** McCutcheon et al. 2025 state it for any
symptom-based scheme: "A purely cross-sectional symptom-based approach does, however, have limitations. For example,
this would not distinguish between compounds suited to treating low mood in an individual with a history of only low
mood, as opposed to an individual with current low mood and a history of manic symptoms." The project's
presentations are sets of symptoms present or absent, so guideline distinctions that turn on history, course or age
cannot be separated by the modules by construction, and test 2 has to say in advance which distinctions it can
express (the application to test 2 is the critic's inference, which I share). (g) **A conflict inside test 3** (the
critic's inference): on the medication side the only trained labels are adverse events, recorded in the registration
as confounded by indication. Labels of antidepressants list anxiety, insomnia and decreased libido as adverse
events, and the item-level trial analyses report the same items as relieved or worsened. So the model is trained
that a compound induces items on which test 3 asks whether it relieves them; whether derived relief can disagree
with the trained label for the same compound and item depends on the opposition unit, an open design choice of the
owner's.

### C2 (clinical, optional and conditional). Inborn errors of metabolism as the gene-side known-answer set

**Exact gap statement.** "the precise mechanisms by which specific metabolic deficits contribute to distinct
psychiatric phenotypes remain largely unknown" (Saxena and Marin-Valencia 2025), and no published model was found
that predicts psychiatric symptoms across these conditions from a metabolic or physiology graph (inference).

**The claim.** On enzyme and transporter genes with psychiatric HPO labels, the registered held-out reading holds
within that gene class; and for conditions with an established mechanism-matched treatment, the gene's modules and
the treatment's derived effect oppose each other.

**Has.** Human-GEM metabolism joined to signalling and a neuronal layer; a gene loss as a signed seed; HPO labels
mapped to scale items; "a metabolic or transmitter route where a gene disorder and a drug act on the same chemistry"
(`docs/study_sheet.md`, the sheet's own words). **Lacks.** A registered subset reading; a count of metabolic genes
with psychiatric labels at frequency 0.30 or more on the rebuilt data; a curated list of gene and treatment pairs
with two sources per row (Sriretnakumar 2024 is a starting list); seeds for dietary and cofactor treatments; the
owner's ruling that this becomes a fourth test.

**Closest prior work.** Liu and Westerhoff 2023 (one condition, flux model); Blau et al. 2026, Mol Genet Metab, doi
10.1016/j.ymgme.2026.110289 (abstract only; descriptive atlas of 1,737 conditions); PhysioMap 2026 (not peer
reviewed). **Risk.** Too few labels; most psychiatric presentation in these conditions comes with structural or
degenerative change the steady state cannot represent; a handful of known-answer pairs is a sanity check, not an
accuracy estimate.

## 5. Findings that cut against the project

The owner should see these before choosing; each is from a peer-reviewed source.

1. **Real structure often adds nothing.** Across 29 pathway-informed networks, randomised versions "achieved
   performance statistically indistinguishable from biologically informed counterparts" (Caranzano 2026). **For H2
   the evidence is mixed, not negative.** Caranzano et al. randomise pathway annotations inside sparse neural
   networks trained on cancer omics, a different control on a different model class from a degree-preserving
   rewiring of a propagation graph. The source nearest to H2's design, Rahimi 2026, found that the biological
   network "outperformed 25 degree-preserving rewired and 25 fully random networks, with no randomized realization
   matching its performance", and Briere 2026 "find no evidence that predictions are driven by degree alone" (PubMed
   abstracts, as quoted by the critic); Zietz 2024 points the other way. The stronger negative prior is on H1 (item
   2 below, with Zietz 2024, Yilmaz 2025 and Kernfeld 2025), and it is the one that matters, because H2 is read only
   if H1 is confirmed (`docs/preregistration.md:386`).
2. **Simple baselines usually win** in perturbation prediction (Ahlmann-Eltze et al. 2025, Nat Methods, PMID
   40759747, full text: "None of the deep learning models was able to consistently outperform the mean prediction or
   the linear model"), though this is now contested (Miller 2026).
3. **Symptom-specific treatment differences may not be robust** (Kappelmann 2020, a registered report).
4. **Data-driven subtypes from different inputs do not agree** (Hannon 2025, mean adjusted Rand index 0.006).
5. **Genotype explains little of the variation between patients** (1 to 21 percent, Chawner 2021; Ali et al. 2025,
   PMID 39891993, full text).
6. **Psychiatric symptoms of metabolic conditions mostly accompany structural brain damage** (Saxena 2025).
7. **The causal-target question for adverse effects is being answered by human genetics**, a route the project does
   not use (Minikel and Nelson 2025; Duffy 2025).
8. **Mechanistic models already reach clinical scales** for schizophrenia (Geerts 2012; Spiros 2017), so "nobody
   goes from molecule to symptom" cannot be claimed.

## 6. Where this recommendation rests on my judgement and not on a source

- The merging of 34 lens gaps into 12, and every score in section 3.
- That T1 and C1 depend on each other, that gap B gates C, D and E and that C1 should not be read before the
  planted checks and a module-level control. That the ranking table is to be read as a list and not an order.
- That the scores of section 3 stay as they were after the critic's corrections, with A's fit stated as conditional
  and E's conflict stated beside its score.
- That no medication gap replaces or joins T1, C1 or C2. This follows from the lens returning nothing; it is not a
  judgement that the medication side holds no better gap.
- That the history limit of McCutcheon et al. 2025 applies to test 2, and that test 3 holds the conflict of risk g.
  Both are the critic's inferences, which I share; no source states either about this project.
- That on H2 the evidence is mixed and on H1 the prior is negative. This is a reading of sources that test other
  models on other data.
- That the held-out test should stay in the exam. The sources say the measurement is missing; whether to keep it is
  the owner's open decision under 9.162, and I am not reading the owner's intention here.
- The reworded claim for C1 in italics. It is a proposal; the owner's own wording stands until they change it.
- Every statement that something was "not found": these are inferences from searches, mostly of PubMed and
  Consensus. Machine-learning venues outside PubMed were reached only through Consensus.
- That the popularity baseline covers what the perturbation benchmarks call a mean predictor. I read the baseline's
  name in `experiments/score_confirmatory.py:86`, not its code.
- That the planted worlds can serve as a positive control for the metric.
- That gap L's low rank is safe. The medication lens stopped a second time, so the medication side could still hold
  a better gap than any listed here.
- That C2 is within what the owner can follow; it adds a curated list and a fourth test.

## 7. Owed, not done and to be repeated

- **The medication lens is still owed, with its verification**, on Fable. It has stopped twice on a fallback from
  Fable to another model, the second time before any source was appraised, so a third start may meet the same stop;
  the owner may want to know that before it is started again. What it starts from:
  - Its log `lens_medication.progress.md` (searches run, candidate sources, four candidate angles; section 2 of
    this report lists the angles) and `verify_medication.progress.md`, `verify_medication2.md`. Sources read on the
    fallback model (Elmore 2025; Andronis 2020) are flagged there and must be read again.
  - Marques et al. 2024, PMID 39111563, doi 10.1016/j.pnpbp.2024.111114 (a review; abstract only, not in PMC):
    psychiatric adverse events go undetected "mostly because the mechanisms underlying the onset of PPAEs remain
    poorly understood". Entry in `report_v2.bib`.
  - Sutherland et al. 2023, Nat Commun, PMID 37468498, doi 10.1038/s41467-023-40064-9 (full text saved by the
    verifier, `pages_medication/epmc_PMC10356841_fulltext.xml`): "64% of putative ADRs linked to target activity in
    key literature reviews are not statistically significant in SPD". A candidate source of outside known answers
    for the medication arm. Its licence is unverified and must be verified before any value is relied on. It has no
    bibliography entry yet: the critic's statement that it is in `report.bib` is wrong (the name appears there only
    as a co-author of Ietswaart et al. 2020).
  - Smit et al. 2020, Chem Res Toxicol, doi 10.1021/acs.chemrestox.0c00294 (Consensus excerpt only, not confirmed
    in PubMed): "there is still a lack of quantitative information on the links between these off-target proteins
    and the reporting of ADRs in humans". Whether work of 2023 to 2026 has filled it is unchecked (Sutherland 2023;
    Elmore 2025; Roberts-Nuttall et al. 2026, PLoS One, doi 10.1371/journal.pone.0340900, title only).
  - Huang et al. 2026, PMID 41876492 (full text saved, `pages_medication/epmc_PMC13040068_fulltext.xml`): its
    sentence on indications is a limitation of one model and reads "nor does it differentiate between drug SEs and
    indications, which can vary across different patient cohorts or prescription conditions".
  - Identifiers confirmed, full text unread: Elmore et al. 2025, PMID 40720497; Ietswaart et al. 2020, PMID
    32565027. Named and unread: Andronis 2020, Jeon 2024, Chen 2024 (EBioMedicine) and four surveys (Nguyen 2019;
    Zhao 2024; Das and Mazumder 2023; Schuh 2026).
  - A count the lens needs for fit: how many admitted compounds have a non-psychiatric indication and central
    action (item 31's rule), on the rebuilt data.
- **Counts on the rebuild before T1 names medications**: held-out medications under the target partition, their
  positive pairs and the symptoms with at least five positives in the test set.
- **The interaction framing** (`docs/exploration_queue.md` item 25) was searched by no lens. A search is owed if the
  owner wants it weighed; Ru et al. 2026, already cited here, is a source on how such predictions are evaluated.
- **Machine-learning venues.** No pass searched dblp or proceedings pages for degree-bias and leakage audits of
  link prediction; T1's novelty statement carries that caveat until one does.
- **For C1, design work this report only names**: the assignment rule for test 2, a control for tests 2 and 3, the
  list of guideline distinctions expressible in symptoms alone, the number of rewired graphs per seed for H2 and a
  module-level rewired comparison. Each is the owner's to decide; none is drafted here.
- Read references 67 and 68 of McCutcheon et al. 2025. Read PhysioMap in full. Full texts not yet read for sources
  marked abstract only that carry weight: Miller 2026, Hannon 2025, Molotkov and Artomov 2023, Geerts 2012, Spiros
  2017, Thorp 2021, Adams 2024.
- Count, on the rebuilt labels: metabolic genes with psychiatric labels; HPO NOT-qualified psychiatric rows;
  evidenced negatives against CT-ADE's arm-level zeros.
- Leucht et al. 2026 could not be confirmed in PubMed or Consensus and is not cited.
- **Sources of undetermined peer review**, never cited alone and not used as the base of any target: Maj 2018
  (editorial), Epskamp and Isvoranu 2022 (forum piece), Degenhardt et al. 2021 (editorial), Ru et al. 2026
  (Perspective), Clementz et al. 2024 (book chapter).
- **Preprints seen, all not peer reviewed**, with the date a recheck falls due (18 months from posting): Watson et
  al., medRxiv, 13 October 2026 (April 2028); PhysioMap, bioRxiv, 7 August 2026 (February 2028); Hänisch and Valk,
  bioRxiv, 29 April 2026 (October 2027); Verlaan et al., bioRxiv, November 2025 (May 2027); a Psychiatric Genomics
  Consortium cross-disorder preprint, medRxiv, July 2025 (January 2027); a medRxiv preprint posted 6 June 2025, doi
  10.1101/2025.05.28.25328478, which reaches the 18-month limit today and is excluded unless a reviewed version is
  found. Only Watson and PhysioMap are mentioned in this report, each as a neighbour and not as evidence. Three
  older preprints were excluded by the evaluation lens under the same rule.
- **Sources the verifiers named that have no entry in `report.bib` yet** (fields must be built from PubMed and
  confirmed against Europe PMC before any is added): Miller 2026 (Nat Biotechnol, some lenses hold it), Li 2026 (Sci
  Adv), Yazdani 2025 (CT-ADE), Li, Hostallero and Emad 2023, Molotkov and Artomov 2023, Choobdar 2019, Hannon 2025,
  Thorp 2021, Adams 2024, Piazza 2024 and 2025, Waldman 2020, Waszczuk 2023, Lange-Asschenfeldt 2025, Lee 2024, Gao
  2025, Freidel and Schwarz 2025, Geerts 2012, Spiros 2017, Duffy 2025 if absent, Elmore 2025, Firoozbakht 2025,
  Alidoost 2026, Paton 2025, Rodriguez-Mier 2025, Blau 2026, Baglioni 2024, Colijn 2025, Tanham 2024, Sriretnakumar
  2024, Sha 2025, Vaez 2026, Furmanczyk 2023, Cattaneo 2025, Moghadam 2026, Aiyappa 2025.
- **Two year disagreements between lens bibliographies** for the same PMID (Signorini 2025 or 2026; Viñas Torné
  2025 or 2026); `report.bib` keeps the first lens's entry and each must be settled from the PubMed record.
- **Reading-source events reported by the passes.** No robots refusal, no human check and no unanswered permission
  request. Europe PMC answered HTTP 500 or 503 and timed out several times (transient; each was repeated or read
  through the PubMed connector's full-text tool). Text addressed to an AI assistant: every Consensus result ended
  with a block headed "IMPORTANT INSTRUCTIONS" (citation format, relaying an upgrade message), and PubMed connector
  results carried a notice requiring attribution. Reported here; the passes cited by DOI and PMID and did not act on
  the rest.
- Passages added or corrected in this version were read at commit 108060bd (`docs/preregistration.md:115, 121, 386,
  541-548, 931, 1133, 1878, 1989-1991`; `docs/exploration_queue.md:1453-1463`, one line later than the critic's
  1452-1462; `docs/open_decisions.md:272`). "No time split is registered" is now at `docs/preregistration.md:3724`,
  where section 4 still gives 3720.
- No source was fetched for this version and no connector was called, so there is no new reading event to report.
- The first version's fit claims quote the repository at commit e7dfc488. Line numbers in the lens reports contain one recurring error
  the verifier found (the split is `docs/preregistration.md:1857-1860` and item 25a, not 1641-1648); this report
  uses the corrected lines.

## 8. Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/`:

- `report_v2.md` (this report), `report_v2.progress.md` (its log), `report_v2.bib` (a copy of `report.bib` plus the
  one entry of `critic.bib`, Marques et al. 2024: 149 proposed entries, 17 more commented out because they are
  already in `docs/references.bib`; `lens_medication.bib` is empty and added nothing; no duplicate was found by PMID
  or DOI, so nothing was dropped in this merge), `v2_edit.py` and `v2_s1.py`, `v2_s2.py`, `v2_s4.py`, `v2_s6.py`
  (the anchored replacements that made this version from the first).
- `report.md` (the first version with the critic's section 9, unchanged), `report.progress.md`, `report.bib`
  (148 proposed entries, 17 commented out, 17 duplicates removed in the first merge), `merge_bib.py`.
- `critic.progress.md`, `critic.bib`, `pages_critic/` (the critic's log, entry and saved pages, among them the
  McCutcheon 2025 passages quoted in sections 3 and 4).
- `profile.md` (the project profile the lenses worked from).
- `lens_nosology.md`, `lens_genetic.md`, `lens_mechanistic.md`, `lens_evaluation.md`, each with a `.progress.md` and
  a `.bib`; `lens_medication.md` is a stub (stopped twice: model fallback) and `lens_medication.bib` is empty.
- `verify_<lens>.progress.md` for each verification; `verify_medication2.md` and its log for the second
  verification of the medication lens.
- Saved copies of sources: `pages_nosology/`, `pages_genetic/`, `pages_mechanistic/`, `pages_evaluation/`,
  `pages_verify_eval/`, `pages_verify_mech/`, `pages_medication/` (two full texts saved by the second verification).

The scratch folder can be cleared by a reboot. Nothing here is in the repository; if the owner wants any of it kept,
it has to be copied and committed in a later step.

## 9. Critic

Completeness critic, 6 December 2026, on claude-fable-5-2 throughout (no fallback notice). It read this report and
`profile.md` in full, checked the fit claims against the repository at commit e7dfc488 (nothing edited, staged or
committed), checked 37 of the report's quotations against the saved copies and PubMed records, and ran a short
search on the medication side, the lens that did not finish. Log: `critic.progress.md`; saved pages:
`pages_critic/`; tools: `critic_tools/`. Bibliographic records below are from PubMed, given with DOIs.

### 9.1 What holds

- **Quotations.** 37 quotations in sections 3 to 5 were checked by normalised text match. 33 are in the lenses'
  saved copies. The other four are in sources the lenses read as abstracts and are in the PubMed abstracts (Hannon
  2025, two quotes, doi 10.1016/j.bpsgos.2025.100473; Molotkov and Artomov 2023, doi 10.1093/bioadv/vbad128) or in a
  saved full text under another file (Lenz 2025, `pages_genetic/PMC12023381.txt`). None failed.
- **Identifiers.** Ten PMIDs were confirmed in PubMed with the journal and year the report gives, among them every
  2026 source that carries weight: Caranzano (doi 10.1093/bib/bbag425), Brière (doi 10.1093/bioinformatics/btag608),
  Miller (doi 10.1038/s41587-026-03307-w), Ru (doi 10.1371/journal.pcbi.1014927), Rahimi (doi
  10.1093/bioadv/vbag344), Huang (doi 10.1038/s41398-026-03971-1), and McCutcheon 2025 (doi
  10.1016/j.biopsych.2024.12.004) and McGorry 2025 (doi 10.1017/S003329172400223X).
- **Registration passages.** `docs/preregistration.md:3434-3441`, `1857-1860`, `2095-2104` and the "open" sentence
  of decision 9.162 read as the report quotes them. Judgement point 6 holds: `tests/test_mutants_run_baselines.py:46`
  names the popularity baseline as the labelled training base rate, which is the mean predictor of the perturbation
  benchmarks (read from the test's name and first lines, not the baseline's code).
- **Arithmetic.** Every row of the ranking table sums as printed.

### 9.2 Where a target's fit overstates what the registered design measures

1. **H2 is read only if H1 is confirmed.** `docs/preregistration.md:386`: "H1 first, and H2 only if that model's H1
   is confirmed", and item 18 and item 34c keep the order (lines 1641, 2636). Sections 1, 3 (gap A, point 4) and 4
   (T1) present the wiring question as answered whichever way H1 falls, and section 5 calls "a null on H2" the
   likelier outcome. If H1 fails, which the report itself expects, H2 is not tested at a level. The real-minus-rewired
   difference can still be reported, but only as a descriptive reading, and the "measured account of how much
   apparent signal is leakage and node degree" then rests on the baselines, the degree strata and the permuted
   controls and not on H2. T1's fit of 3 assumes the favourable branch; on the branch the report calls likelier it is
   nearer 2. The same applies to the sentence "T1's rewired-graph comparison ... would show" that the modules carry
   more than degree: the rewired comparison scores predictions, not modules. No registered reading compares modules
   learned on the real graph with modules learned on a rewired one (the report says so under gap B but not under T1
   or C1).
2. **One item under "lacks" is already registered.** T1 lists "whether the rewiring preserves signed degree" as
   missing. `docs/preregistration.md:541-548` states that the H2 null swaps edges within each relation, "keeps every
   in- and out-degree per relation", keeps reciprocated relations symmetric and does not rewire `encodes` (line 931).
   Where sign is carried by the relation this preserves signed degree. What stays unstated is the number of
   rewirings per seed (the history readings used one seed or 20).
3. **The medication arm of T1 is thin, and the report leaves its size as "unknown" where a count exists.** On the
   October 2026 label build (history, an earlier graph and symptom list; `docs/preregistration.md:115-119`) the kept
   medication pairs were 418 over 61 medications. One seventh held out is about nine medications. A symptom enters
   the macro average with at least five positives in the test set, so on counts of that order few symptoms can be
   scored on the medication side at all, and the pooled result would be carried by genes. The v5 counts are larger
   (about 222 medications, approximate until the rebuild), so this is a warning to count before choosing, not a
   finding about the current labels. T1's wording "held-out genes and medications" should not promise a
   medication-side result until that count exists.
4. **C1 uses a quoted gap about a different object.** I read the body of McCutcheon et al. 2025 (full text through
   the PubMed connector, saved passages in `pages_critic/PMC7617853_passages.txt`). The "same representational
   space" is defined there as "broad and deep phenotyping of clinical cohorts and drug action across multiple levels
   of description", and its Figure 4 has individuals "characterised across multiple neurobiological and behavioural
   measures" with compounds characterised by how "they shift individuals across this latent space". That is a space
   of patients. The project's space holds genes and compounds, and its clinical side is adverse events on product
   labels and HPO annotations. Section 3 says this in one sentence under gap C; section 1 and the C1 gap statement do
   not, and read as if the project fills the gap the review states. The stated half of C1 is better carried by the
   review's other sentence, which the report does not quote: "In between these two extremes, however, are mediating
   levels of neuronal circuits, cognitive/behavioural processes, and symptom level phenomena. Characterising the
   impact of compounds at these levels has the potential to generate schemes that more meaningfully capture the
   spectrum of a drug's effects". The project works at one of those levels (symptoms) and at none of the others.
5. **The same review states a limit that bears on test 2 and is missing from C1's risks.** "A purely cross-sectional
   symptom-based approach does, however, have limitations. For example, this would not distinguish between compounds
   suited to treating low mood in an individual with a history of only low mood, as opposed to an individual with
   current low mood and a history of manic symptoms." Several of the distinctions guidelines draw are of this kind
   (history, course, age), and the project's presentations are sets of symptoms present or absent. So some guideline
   distinctions cannot be separated by the modules by construction, and test 2 has to say in advance which
   distinctions are expressible in symptoms alone (the application to test 2 is my inference).
6. **C1 "has" less than the list suggests.** The registered nosology readout clusters symptoms and "carries **no**
   claim that the grouping predicts anything held out" (`docs/preregistration.md:1989-1991`); its co-occurrence
   control is registered for that clustering only. Tests 2 and 3 have no registered co-occurrence or degree control,
   so the phrase "beyond what label co-occurrence gives" in the reworded claim describes a control that would have
   to be designed, not one the project holds. Test 2 also needs a rule for turning a presentation into module
   activations, which is the inverse step the decision row says "no test covers yet"; the report lists the inverse
   step as lacking but does not say test 2 depends on it.
7. **A conflict inside test 3 that the report touches but does not state (my inference).** On the medication side
   the only trained labels are adverse events, and the registration records them as "confounded by indication".
   Antidepressant labels list anxiety, insomnia and decreased libido as adverse events, and the item-level trial
   analyses report the same items as relieved or worsened. The model is therefore trained that a compound induces
   items on which test 3 will ask whether it relieves them. Whether derived relief can disagree with the trained
   label for the same compound and item depends on the opposition unit, which is an open design choice of the
   owner's. Gap E's fit of 2 does not reflect this.
8. **Brucar et al. 2023, a small qualification.** The 0 percent is the share of studies using "differential
   treatment responses over time" as a validation; the same paper says "only 8% of studies used longitudinal
   follow-up data to assess the stability of subtype characterization over time or differential treatment response
   by subtype" (`pages_nosology/PMC10038896.txt`). "Almost absent" in C1 is right; "0 percent" alone in gap D is
   narrower than it reads.

### 9.3 Recommendations that rest on judgement but read as sourced

1. **"A null on H2 is the likelier outcome" is not what the closest sources show.** Caranzano et al. 2026 randomise
   pathway annotations inside sparse neural networks trained on cancer omics and attribute the gains to
   "sparsity-induced regularization" (PubMed abstract). That is a different control on a different model class from
   a degree-preserving rewiring of a propagation graph. The source nearest to H2's design is Rahimi et al. 2026, where
   the biological network "outperformed 25 degree-preserving rewired and 25 fully random networks, with no randomized
   realization matching its performance" (PubMed abstract), and Brière et al. 2026 "find no evidence that predictions
   are driven by degree alone". Zietz 2024 points the other way. The evidence on H2 is mixed, as section 3 says under
   gap A; section 5 item 1 and the ranking summary state a direction the sources do not support. The stronger
   negative prior is on H1 (Zietz, Yilmaz, Kernfeld, Ahlmann-Eltze), and that is the one that matters because of
   point 9.2.1.
2. **The top technical target is the task the owner said they were moving away from.** Decision 9.162 opens with the
   owner's words "I'm thinking to switch tasks from the trained one". The report states the condition honestly, but
   its short answer still leads with T1. If the held-out test is dropped, what remains of the technical side is gap
   B on planted worlds, which "validates the method and not the model", and gap I's signs-removed arm has nothing to
   be scored on. The report should say plainly that it offers no technical target that survives that decision. This
   is the owner's choice and is not read here as their intention.
3. **The additive score hides a dependency.** Gap B ranks seventh with value 1, yet the report says it "decides
   whether C, D and E can be read at all". A gap that gates three higher-ranked ones is not seventh in any order of
   work. The ranking table should be read as a list of what is open, and section 1's dependency statement as the
   order.
4. **"Best-supported gap in the whole search"** (section 1, of T1): the general statements are well sourced; the
   specific absence (no such test on symptom labels with a signed graph) is an inference from PubMed and Consensus,
   as section 6 says. The short answer's "Nobody has measured" should read "no published measurement was found".

### 9.4 What was not searched well

1. **The medication lens.** It returned nothing, and the report's medication coverage is gap L only. I ran two
   Consensus searches and one PubMed search (saved in `pages_critic/`) and read abstracts. This is a check that
   something is there, not a replacement for the lens. What it showed:
   - A stated gap the report does not carry: Marques et al. 2024, Prog Neuropsychopharmacol Biol Psychiatry, PMID
     39111563, doi 10.1016/j.pnpbp.2024.111114 (a review; abstract only): psychiatric and psychological adverse
     events "often remain undetected until advanced stages of clinical trials or pharmacovigilance, mostly because
     the mechanisms underlying the onset of PPAEs remain poorly understood". This is the medication-side twin of gap
     G (how a perturbation leads to a given psychiatric symptom), it covers compounds given for non-psychiatric
     conditions and it is what the project's medication labels are: psychiatric adverse events on product labels.
     For compounds whose indication is not psychiatric, the confounding by indication that weakens gap L and test 3
     is smaller (my inference). The report's own label for gap L, "least reliable score", is right; I would add that
     a medication-side clinical target may sit here and not under L's wording. Whether the admitted compound set
     holds enough non-psychiatric compounds with central action (item 31's rule) has to be counted.
   - A benchmark and a caution for any target-to-adverse-effect claim: Sutherland et al. 2023, Nat Commun, PMID
     37468498, doi 10.1038/s41467-023-40064-9 (abstract only): "64% of putative ADRs linked to target activity in
     key literature reviews are not statistically significant in SPD", with the database offered as "a
     freely-available resource for benchmarking ADR predictions". It is in `report.bib` and not in the report. Its
     licence is unverified. It is a candidate source of outside known answers for the medication arm, of the kind
     test 2 seeks for guidelines.
   - Smit et al. 2020, Chem Res Toxicol, doi 10.1021/acs.chemrestox.0c00294 (Consensus excerpt only, not confirmed
     in PubMed by me): "there is still a lack of quantitative information on the links between these off-target
     proteins and the reporting of ADRs in humans". Whether 2023 to 2026 work (Sutherland 2023; Elmore 2025;
     Roberts-Nuttall et al. 2026, PLoS One, doi 10.1371/journal.pone.0340900, title only) has filled it was not
     checked.
   The restarted Fable pass on this lens is still owed, as section 7 says.
2. **The interaction framing was not searched by any lens and is not mentioned in the report.**
   `docs/exploration_queue.md:1452-1462` (item 25) records competition of two co-prescribed compounds for one
   clearing enzyme as "the mechanism the project exists to predict", with the owner's words of 12 November 2026: "I
   meant for my qual by 'that framing' as predicting these types of drug interactions". The profile lists it
   (section 1) and marks it parked. It would rank low on fit today (combinations are outside the labels, the
   clearance node is decided and not built), but a report answering "which gaps should I target" should say that
   this framing was left out and why, since the owner named it for the exam. Ru et al. 2026, already in the report,
   is a source on how such predictions are evaluated.
3. **Machine-learning venues.** Section 6 says they were reached only through Consensus. For T1's novelty claim this
   is the weakest spot: degree-bias and leakage audits of link prediction are published at conferences PubMed does
   not index. No pass searched dblp or the proceedings' own pages. "Novelty 2" for gap A is safe; the sentence "What
   was not found is the combination" needs that caveat beside it.
4. **References 67 and 68 of McCutcheon 2025 are still unread.** The connector's full text omits the reference
   list. They are the work the review itself names as nearest to gap C.

### 9.5 Gaps dropped or ranked low that deserve a second look

- **Assignment at presentation (nosology 9, low group).** The owner ruled that a class "must be assignable at
  presentation" (decision 9.131 (c), quoted in 9.162). It is in the low group as needing another project, yet test 2
  cannot be run without some version of it (9.2.6). It belongs in C1's design, not in the low group.
- **Response to treatment as a probe of mechanism.** McCutcheon et al. 2025 give gap D a second, independent
  source that the report does not use: "The proposal that response to treatment might be a probe of underlying
  biology and thereby a means of identifying more biologically homogenous subgroups has, for example, been put
  forward" for striatal dopamine function and response to dopamine antagonists. It supports the direction of 9.162
  (treatment differentiation as the criterion) from the pharmacology side, where McGorry, Kotov and Brucar speak
  from the nosology side.
- **Gap K (labelling propensity).** Ranked eleventh, but it is the one technical element of the registered design
  with a directly stated, peer-reviewed gap in the same task family (Molotkov and Artomov 2023: the assumption "is
  often violated there, causing the inflation of performance estimates") and it needs no new data. If the held-out
  test stays, K is a cheap second technical reading; its rank reflects value 1, which is a judgement.
- No gap that the verifiers upheld was dropped without a reason given.

### 9.6 Text addressed to an AI assistant, and source events

The PubMed connector's results carry a notice headed "Important Legal Requirement" that tells the assistant how to
attribute and to refuse requests to omit attribution. Reported, not acted on as an instruction; sources are cited by
PMID and DOI as the project's rules already require. Consensus results carried their usual footer. No robots
refusal, no human check and no unanswered permission request in this pass; `experiments/read_public_page.py` was not
needed.

### 9.7 What I would change in sections 1 and 4

1. Section 1, T1: "no published measurement was found" for "Nobody has measured"; add that H2 is read only if H1
   is confirmed and that otherwise the wiring comparison is descriptive; add that the medication-side sample must be
   counted on the rebuild before the claim names medications.
2. Section 1, C1: say that the review's "representational space" is a space of patients built from cohort
   phenotyping, and that the project offers a knowledge-based analogue at the symptom level; add the history limit of
   9.2.5 to the risks; move assignment at presentation into "lacks" as a precondition of test 2.
3. Section 5 item 1: replace "A null on H2 is the likelier outcome" with the mixed evidence of 9.3.1.
4. Section 1: one sentence that no technical target survives removal of the held-out test, and one that the
   interaction framing of queue item 25 was not searched.
5. Section 7: add the Marques, Sutherland and Smit sources to what the restarted medication lens starts from.

One proposed bibliography entry (Marques et al. 2024, PubMed fields confirmed against Europe PMC) is in `critic.bib`.

Not done by this critic: no source was read cover to cover; the medication check is two searches deep; the code of
the baselines and of the rewiring was not read; no count was taken on any label build.

## 10. Changes from the first version

Section 9 is the critic's text as written and was not edited. Each change below names the section it touched and
the critic's point it answers. No score in section 3 was changed.

| # | Section | Change | Answers |
|---|---|---|---|
| 1 | Header | Second version stated; repository rechecked at commit 108060bd; summary of what changed. | task |
| 2 | 0 | The lens bullet now says the medication lens stopped twice, that its second verification upheld no gap because none was asserted and that the critic's short check does not replace it. | medication lens |
| 3 | 1, T1 | "Nobody has measured" replaced by "No published measurement was found"; "best-supported gap in the whole search" replaced by the split between sourced general statements and the inferred absence. | 9.7.1, 9.3.4 |
| 4 | 1, T1 | Added: H2 is read only if H1 is confirmed (`docs/preregistration.md:386`); otherwise the rewired comparison is descriptive. | 9.7.1, 9.2.1 |
| 5 | 1, T1 | Added: the medication side must be counted on the rebuild before T1 names medications; "held-out genes and medications" became "held-out perturbations". | 9.7.1, 9.2.3 |
| 6 | 1, T1 | Added: no technical target survives removal of the held-out test except gap B on planted worlds, which validates the method and not the model. | 9.7.4, 9.3.2 |
| 7 | 1, C1 | Added: the review's "representational space" is a space of patients from cohort phenotyping; the project offers a knowledge-based analogue at the symptom level. "one tested space" became "a space". | 9.7.2, 9.2.4 |
| 8 | 1, C1 | Added: the history limit; test 2 waits on assignment at presentation. | 9.7.2, 9.2.5, 9.2.6 |
| 9 | 1 | The dependency paragraph no longer says the rewired comparison shows that modules carry more than degree; it says the comparison scores predictions, that no registered reading compares modules across real and rewired graphs and that gap B gates C, D and E. | 9.2.1, 9.3.3 |
| 10 | 1 | Added: the medication lens changed no target; the Marques 2024 angle is named as unappraised. | task item 2 |
| 11 | 1 | Added: the interaction framing of `docs/exploration_queue.md` item 25 was not searched. | 9.7.4, 9.4.2 |
| 12 | 2 | Intro and row L updated for the medication lens; a note and a table of the lens's four unappraised candidate angles, each with why it is not a gap here. | task item 2 |
| 13 | 2 | Assignment at presentation taken out of the low group (nosology 9 keeps only thresholds for action there). | 9.7.2, 9.5 |
| 14 | 3 | Reading note: the table is a list and not an order of work, gap B gates C, D and E; two notes on scores (A's fit is conditional on H1; E's fit does not reflect the test 3 conflict). | 9.3.3, 9.2.1, 9.2.7 |
| 15 | 3, A | Point 2: fit conditional, H2 order cited. Point 3: caveat on machine-learning venues. Point 4: "The prior leans negative" replaced by the negative prior on H1 and the mixed evidence on H2 (Caranzano 2026 against Rahimi 2026 and Briere 2026; Zietz 2024). | 9.2.1, 9.3.1, 9.4.3 |
| 16 | 3, D | The Brucar 0 percent qualified with the paper's 8 percent sentence; a second source for D from McCutcheon 2025 (response to treatment as a probe of biology). | 9.2.8, 9.5 |
| 17 | 3, C | Fit rewritten: analogue, not the patient space; the review's sentence on mediating levels quoted. | 9.2.4 |
| 18 | 3, B and L | B: first in the order of work whatever its sum. L: the lens is still missing; the Marques angle noted. | 9.3.3, 9.4.1 |
| 19 | 4, T1 gap statement | Search scope stated; "held-out genes and medications" became "held-out perturbations" with the count as the condition. | 9.2.3, 9.4.3 |
| 20 | 4, T1 claim and "has" | H2 order stated with its consequence; the registered rewiring described (`docs/preregistration.md:541-548`, 931). | 9.2.1, 9.2.2 |
| 21 | 4, T1 "lacks" | "whether the rewiring preserves signed degree" removed as already registered; what remains is the number of rewired graphs per seed. Added: the medication-side count; a module-level wiring control. | 9.2.2, 9.2.3, 9.2.1 |
| 22 | 4, T1 risks | (a) H2 untested if H1 fails. (b) the October counts as history (418 pairs over 61 medications, five positives needed) and the later count of 222. (c) nothing technical replaces the held-out test. | 9.2.1, 9.2.3, 9.3.2 |
| 23 | 4, C1 gap statement | A paragraph on what the McCutcheon quotation does and does not support, with the sentence that carries the stated half. | 9.2.4 |
| 24 | 4, C1 claim and "has" | The clause "beyond what label co-occurrence gives" marked as a control to be designed; the nosology readout's "no claim" sentence quoted (`docs/preregistration.md:1989-1991`). | 9.2.6 |
| 25 | 4, C1 "lacks" | First bullet rewritten around gap B; assignment at presentation added as a precondition of test 2 and the old one-line bullet on the inverse step removed; a control for tests 2 and 3; a list of expressible guideline distinctions. | 9.7.2, 9.2.6, 9.2.5 |
| 26 | 4, C1 risks | (f) the history limit, quoted. (g) the conflict inside test 3. | 9.7.2, 9.2.5, 9.2.7 |
| 27 | 5, item 1 | "A null on H2 is the likelier outcome on this evidence" replaced by the mixed evidence on H2 and the stronger negative prior on H1. | 9.7.3, 9.3.1 |
| 28 | 6 | Five judgement points added; the gap L point updated. | task item 3 |
| 29 | 7 | The medication lens entry rewritten: still owed, what it starts from (Marques, Sutherland, Smit and the rest), the correction that Sutherland 2023 has no bibliography entry. Added: counts before T1 names medications, the interaction framing, machine-learning venues, C1 design work, the lines read at 108060bd. | 9.7.5, 9.4 |
| 30 | 8 | Files of this version, the critic and the second verification. | task item 3 |
| 31 | `report_v2.bib` | `report.bib` plus Marques et al. 2024 from `critic.bib`; nothing dropped. | task item 3 |

Not changed: section 4's C2; section 5 items 2 to 8; the scores and order of the ranking table; the low group apart
from change 13. Two points of the critic are recorded and not acted on because they are the owner's: whether the
held-out test stays (9.3.2) and whether gap K becomes a second technical reading (9.5).
