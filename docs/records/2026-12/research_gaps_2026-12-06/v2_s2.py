exec(open("v2_edit.py").read())
P=[]
P.append(("""The four lenses that finished returned 34 gaps; many are the same gap seen from two sides. I merged them into 12
(A to L) and a low group. What the verifiers changed is carried into the wording.
""","""The four lenses that finished returned 34 gaps; many are the same gap seen from two sides. I merged them into 12
(A to L) and a low group. What the verifiers changed is carried into the wording. The medication lens adds no row:
its second verification upheld no gap because the lens asserted none (see the note under the table).
"""))
P.append(("""(Minikel 2025; Duffy 2025; Elmore 2025). Narrowed. Medication lens not completed. |
""","""(Minikel 2025; Duffy 2025; Elmore 2025). Narrowed. The medication lens, restarted, stopped again and added nothing to this row. |
"""))
P.append(("""development and cohorts; nosology 8 symptom networks; nosology 9 thresholds for action and assignment at
presentation; tolerability by genetic diagnosis (needs a gene and a medication together, combinations are parked);
metric sensitivity and interval reliability (two points the evaluation verifier raised, useful as methods notes).
""","""development and cohorts; nosology 8 symptom networks; nosology 9 as far as it concerns thresholds for action;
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
"""))
# section 3
P.append(("""The numbers are a way to show my reasoning, not a measurement; a difference of one point between two gaps means
little.
""","""The numbers are a way to show my reasoning, not a measurement; a difference of one point between two gaps means
little. **The table is a list of what is open, not an order of work.** The sum hides one dependency: gap B ranks
seventh on its score and gates C, D and E (section 1). No medication gap is added, because none was upheld; the
scores below are those of the first version, with the two notes under the table.
"""))
P.append(("""| 12 | L. Adverse effects from targets under a mechanism split | both | 2 | 2 | 1 | 2 | 2 | 9 |
""","""| 12 | L. Adverse effects from targets under a mechanism split | both | 2 | 2 | 1 | 2 | 2 | 9 |

Notes on the scores (my judgement, following the critic):

- **A, fit.** The 3 holds on the branch where H1 is confirmed and H2 is then tested. On the other branch the wiring
  comparison is descriptive and the fit is nearer 2 (sum 12). The rank does not change either way.
- **E, fit.** The 2 does not reflect a conflict inside test 3 that the critic inferred: on the medication side the
  model is trained that a compound induces items on which test 3 asks whether it relieves them (section 4, C1, risk
  g). I have left the score and state the conflict; a point lower would put E beside B.
"""))
P.append(("""   deep models "can outperform uninformative baselines" once metrics are calibrated). That no such test exists for
   symptom labels on a signed physiology graph is an inference from the searches of three lenses.
2. **Fit, 3, on one condition.** The registration holds it: H1 is""","""   deep models "can outperform uninformative baselines" once metrics are calibrated). That no such test exists for
   symptom labels on a signed physiology graph is an inference from the searches of three lenses.
2. **Fit, 3 if H1 is confirmed, nearer 2 if not; and on one condition.** The registration holds it: H1 is"""))
P.append(("""   graph against a graph rewired within each relation; the split holds a medication out whole""","""   graph against a graph rewired within each relation, read only if H1 is confirmed
   (`docs/preregistration.md:386`); the split holds a medication out whole"""))
P.append(("""   the combination, on symptom labels, with a signed mechanistic graph, a split by mechanism target and disease
   cluster and everything fixed in advance. The project would contribute one measured case for a new label type,
   not the first statement of the problem.
""","""   the combination, on symptom labels, with a signed mechanistic graph, a split by mechanism target and disease
   cluster and everything fixed in advance. That "not found" carries a caveat: degree-bias and leakage audits of
   link prediction are published at machine-learning conferences PubMed does not index, and no pass searched dblp or
   the proceedings' own pages. The project would contribute one measured case for a new label type, not the first
   statement of the problem.
"""))
P.append(("""   (`docs/research_summary.md:43, 69`), which these sources say is missing. The prior leans negative: on comparable
   controls real structure often added nothing (Caranzano et al. 2026, Brief Bioinform, PMID 42561153, full text:
   "randomized models achieved performance statistically indistinguishable from biologically informed counterparts").
""","""   (`docs/research_summary.md:43, 69`), which these sources say is missing. If H1 fails, that account rests on the
   baselines, the degree strata and the permuted controls, with the rewired difference as a descriptive reading
   only. The stronger negative prior is on H1 (Zietz 2024; Yilmaz 2025; Kernfeld 2025; Ahlmann-Eltze 2025). On H2
   the evidence is mixed: Caranzano et al. 2026, Brief Bioinform, PMID 42561153 (full text) found "randomized models
   achieved performance statistically indistinguishable from biologically informed counterparts", but that is
   randomised pathway annotation inside sparse neural networks on cancer omics, a different control on a different
   model class; the design nearest to H2 is Rahimi et al. 2026, where the biological network "outperformed 25
   degree-preserving rewired and 25 fully random networks", and Briere et al. 2026 "find no evidence that predictions
   are driven by degree alone" (both as the critic quotes the PubMed abstracts, section 9.3); Zietz 2024 points the
   other way.
"""))
P.append(("""   response were used in 0 percent. One partial exception:""","""   response were used in 0 percent (the share using "differential treatment responses over time" as a validation;
   the same paper gives 8 percent for longitudinal follow-up of subtype stability "or differential treatment response
   by subtype", so "almost absent" is the accurate reading). A second, independent source from the pharmacology
   side, found by the critic in McCutcheon et al. 2025 (full text passages): "The proposal that response to
   treatment might be a probe of underlying biology and thereby a means of identifying more biologically homogenous
   subgroups has, for example, been put forward". One partial exception:"""))
P.append(("""2. **Fit, 2.** The modules are a space of this kind, with propagation from target to downstream physiology and with
   genes and compounds in one model. It is the knowledge-based version (targets, product labels, HPO annotations,
   present or absent), not the patient-cohort version McCutcheon et al. describe.
""","""2. **Fit, 2.** The modules are a knowledge-based analogue of such a space, with propagation from target to
   downstream physiology and with genes and compounds in one model (targets, product labels, HPO annotations,
   present or absent). It is not the space McCutcheon et al. describe, which is a space of patients from "broad and
   deep phenotyping of clinical cohorts", with compounds characterised by how "they shift individuals across this
   latent space". The sentence of the review that the project does answer to is: "In between these two extremes,
   however, are mediating levels of neuronal circuits, cognitive/behavioural processes, and symptom level phenomena.
   Characterising the impact of compounds at these levels has the potential to generate schemes that more
   meaningfully capture the spectrum of a drug's effects". The project works at one of those levels (symptoms).
"""))
P.append(("""4. **Value, 1.** A methods result. It decides whether C, D and E can be read at all.
""","""4. **Value, 1.** A methods result. It decides whether C, D and E can be read at all, so its place in the order of
   work is first whatever its sum.
"""))
P.append(("""  arm: Huang et al. 2026, Transl Psychiatry, PMID 41876492 (full text). **This is the gap the missing lens should
  have covered; its score is the least reliable in the table.**
""","""  arm: Huang et al. 2026, Transl Psychiatry, PMID 41876492 (full text). **This is the gap the missing lens should
  have covered; its score is the least reliable in the table.** The lens is still missing, so the score stands
  untested. A medication-side clinical target may sit under the Marques 2024 angle of section 2 and not under L's
  wording (the critic's suggestion, unappraised).
"""))
apply(P)
