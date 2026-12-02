# The two-point floor of decision 9.160 (17), checked against published sources

Fable pass (claude-fable-5-2, no fallback), 2 December 2026. Checks the bound of section 2.3 of
`docs/records/2026-12/weak_links_2026-12-02.md`. No tracked file was edited. Progress log: `report.progress.md`;
saved pages under `pages/`, extracted text under `text/`, bibliography drafts in `final_entries.bib`.

Notation used below: TV is the total variation distance sup_A |P(A) − Q(A)|; ρ = Σ √(pq) is the Hellinger affinity
(the same number as the Bhattacharyya coefficient); B = −ln ρ is the Bhattacharyya distance.

## 1. Short answers

**The record's inequality stands as written, with the constant ½ and with B summed over rows.** It can be tightened at
no cost, and two of its surrounding sentences need a stated condition (section 3).

1. **First inequality.** The sources state it for the *sum* of the two error probabilities, and as an equality:
   the smallest achievable sum is exactly 1 − TV(P, Q), constant 1 (Polyanskiy and Wu eq. 7.19; Duchi Proposition
   2.3.1; the CMU notes). The same fact appears as an average error, ½ (1 − TV), and in Tsybakov's Theorem 2.2 (seen
   only as the CMU notes quote it) as a bound on the *larger* of the two errors, ≥ ½ (1 − TV). All three are the same
   statement.
2. **Second inequality.** Yes: 1 − TV = Σ min(p, q) ≥ ½ (Σ √(pq))², constant ½, is "Le Cam's inequalities", Tsybakov's
   Lemma 2.3 (p. 86) as two sets of lecture notes quote it. Polyanskiy and Wu give it in the record's own terms,
   ¼ exp(−2 d_B) ≤ average error, i.e. sum ≥ ½ exp(−2B), with d_B named the Bhattacharyya distance. Normalisations
   differ between sources (Hellinger distance squared is 2 − 2ρ in Tsybakov and Polyanskiy-Wu, 1 − ρ in chapter 2 of
   Duchi's notes), but the record writes the bound in ρ directly, so nothing needs converting: "½ exp(−2B)" matches,
   with B in natural logarithms, which is what `limit_mimic.py` computes. The sources also give a tighter bound from
   the same quantity: 1 − TV ≥ 1 − √(1 − exp(−2B)) (Polyanskiy-Wu eq. 14.19; Sason and Verdú Theorem 19, crediting
   Kailath 1967).
3. **Product measures.** Yes. The affinity of two product measures is the product of the per-row affinities, for rows
   that are *not* identically distributed, so B is a sum over rows (Polyanskiy-Wu eq. 7.26 and Remark 16.2, which is
   stated for "independent, but not identically distributed observations"; Duchi eq. 8.2.4). The condition is
   independence of the rows under both P and Q.
4. **Composite step.** Valid. For any test, the error at the planted model plus the worst error over the closed set is
   at least the error at the planted model plus the error at any one closed model, so *every* closed model gives a valid
   floor and the closest gives the largest. Sources state this: the composite optimum is 1 − TV between the convex
   hulls (Polyanskiy-Wu eq. 32.28; Mukherjee et al. 2015 citing Wald), and "for any test T and any prior π,
   Risk(T) ≥ Risk_π(T)" (Mukherjee et al.). A mimic that is not the closest still gives a valid, smaller floor, so the
   count of "not determinable" links can only be too low, as the record says. No source discusses an optimiser that
   misses the closest point; it follows from "any". Two conditions belong beside the statement (section 3).
5. **A fitted model as P.** No source read treats a plug-in two-point lower bound or says what it guarantees. Every
   statement of the bound is for two distributions fixed in advance. Section 2.5 reports the two nearest things found:
   a per-truth two-point benchmark that is explicitly a function of the unknown truth (Cai and Low 2015), and the
   literature on power computed from the fitted effect (Gelman and Carlin 2014). Whether to use the plug-in is the
   owner's.

## 2. Quotations

Each is given as extracted from the saved file; mathematical layout is linearised. "PW" is the authors'
prepublication copy of Polyanskiy and Wu, not the printed book (section 4).

### 2.1 The first inequality

- PW, Theorem 7.7(a), p. 123: "the minimal total error probability in (7.17) is given by
  min_φ {P[φ(X) = 1] + Q[φ(X) = 0]} = 1 − TV(P, Q), (7.19) where the minimum is over all decision rules
  φ : X → {0, 1}." (7.17) is "the sum of two types of probabilities of error". Footnote 3: "The extension of (7.19)
  from simple to composite hypothesis testing is in (32.28)."
- Duchi, lecture notes, Proposition 2.3.1, p. 30 (again as eq. 8.3.1): "For any distributions P1 and P2 on X, we have
  inf_Ψ {P1(Ψ(X) ≠ 1) + P2(Ψ(X) ≠ 2)} = 1 − ‖P1 − P2‖_TV, where the infimum is taken over all tests Ψ : X → {1, 2}",
  introduced as "a standard result of Le Cam (see [127, 177, Lemma 1])", that is Le Cam 1986 and Yu 1997. The average
  form, eq. 8.3.2: "inf_Ψ P(Ψ(X1, . . . , Xn) ≠ V) = ½ − ½ ‖P1^n − P2^n‖_TV".
- Rinaldo, CMU 36-789 lecture notes, section 2.2.1.1: "1 − d_TV(P, Q) = inf_φ {E_P[φ(X)] + E_Q[1 − φ(X)]}"; and
  Theorem 2.8, footnoted "Theorem 2.2 in [T2008], p.90" (Tsybakov): with p_e = inf_ψ max_{i=0,1} P_i(ψ(X) ≠ i),
  "If d_TV(P0, P1) ≤ α (≤ 1), then p_e(P0, P1) ≥ (1 − α)/2 (total variation version)".

### 2.2 The second inequality

- Rinaldo notes, section 2.2.5: "1 − d_TV(P, Q) = ∫ min{p, q}dx ≥ ½ (∫ √(pq) dx)² = ½ [1 − H²(P, Q)/2]²", footnote 17:
  "Lemma 2.3 in [T2008], p.86". There H² = ∫(√p − √q)² = 2(1 − ∫√p√q), the integral labelled "Hellinger Affinity".
- Notes "Minimax Theory" on L. Wasserman's CMU course page, appendix, Theorem 25: "6. ‖P ∧ Q‖ ≥ ½ A²(P, Q) =
  ½ (1 − h²(P, Q)/2)². (Le Cam's inequalities.)", with "Affinity ‖P ∧ Q‖ = ∫ p ∧ q = ∫ min{p(x), q(x)}dx", "Hellinger
  affinity A(P, Q) = ∫ √(pq)" and "1. TV(P, Q) = ½ d1(P, Q) = 1 − ‖p ∧ q‖". "We leave the proofs as exercises"; the
  proof of its Lemma 7 (a bound by the Kullback-Leibler divergence) passes through the record's own step: twice
  ∫ p∧q is at least (∫ p∧q)(∫ p∨q), which by "Cauchy − Schwartz" is at least (∫ √(pq))².
- PW, eq. 7.5, p. 117: "H²(P, Q) ≜ ... = ∫(√dP − √dQ)² = 2 − 2 ∫√(dP dQ). Here the quantity B(P, Q) ≜ ∫√(dP dQ) is
  known as the Bhattacharyya coefficient (or Hellinger affinity)". Eq. 7.22, p. 124:
  "½ H²(P, Q) ≤ TV(P, Q) ≤ H(P, Q) √(1 − H²(P, Q)/4) ≤ 1". Eq. 14.19: "From the bounds (7.22) and tensorization of the
  Hellinger distance (7.25), we obtain 1 − √(1 − exp(−2nE_H)) ≤ 1 − TV(P_n, Q_n) ≤ exp(−nE_H)", "where we denoted
  E_H ≜ log(1 − ½ H²(P, Q))". (As printed in this copy E_H has no minus sign; it must be −log(1 − ½H²) = B per
  observation for the display to hold, and the copy's own front page says the printed book corrects typos.)
- PW, Remark 16.2, pp. 315-316: "consider independent, but not identically distributed observations ... either
  Y^n ∼ Π_t P_{Y|X=x_t} or Π_t P_{Y|X=x̃_t}"; "d_B(x^n, x̃^n) = − Σ_{t=1..n} log Σ_y √(P_{Y|X}(y|x_t) P_{Y|X}(y|x̃_t))
  (16.3) is known as the Bhattacharyya distance"; "We do, however, always have the bounds, see (14.19):
  ¼ exp(−2 d_B(x^n, x̃^n)) ≤ P*_e(x^n, x̃^n) ≤ exp(−d_B(x^n, x̃^n))", P*_e being "the optimal (average) probability of
  error". Twice the left side is the record's ½ exp(−2B).
- Sason and Verdú 2016, Theorem 19, eq. 271 (arXiv v7): "¼ |P − Q|² ≤ 1 − exp(−D_{1/2}(P‖Q))", introduced as "a
  classical inequality [55, (99)], usually given in the context of bounding the error probability of Bayesian binary
  hypothesis testing in terms of the Bhattacharyya distance" ([55] is Kailath 1967). Their |P − Q| is twice TV
  (eq. 58) and their Definition 5 is "B(P‖Q) = ½ D_{1/2}(P‖Q)", so this reads TV² ≤ 1 − exp(−2B). Remark 17: "The
  bound in (271) is tight if P, Q are defined on {0, 1} with P(0) = Q(0) or P(0) = Q(1)."
- Duchi notes, Proposition 2.2.7, p. 25, with d_hel² = ½ ∫(√p − √q)² = 1 − ∫√(pq) (eq. 2.2.7-2.2.8, where the integral
  is called "the affinity"): "d²_hel(P, Q) ≤ ‖P − Q‖_TV ≤ d_hel(P, Q) √(2 − d²_hel(P, Q))". The notes do not state the
  ½ρ² form; this upper bound is √(1 − ρ²), the tighter one. (Section 8.2.2 of the same notes restates the result with
  the unhalved definition, "½ d_hel(P, Q)² ≤ ‖P − Q‖_TV ≤ d_hel(P, Q) √(1 − d_hel(P, Q)²/4)"; the two agree.)

How the forms line up: with ρ = exp(−B), TV ≤ √(1 − ρ²), so 1 − TV ≥ 1 − √(1 − ρ²) ≥ ½ ρ² = ½ exp(−2B), the last step
because √(1 − x) ≤ 1 − x/2. A numerical check of ½ exp(−2B) ≤ 1 − √(1 − exp(−2B)) ≤ 1 − TV ≤ exp(−B) on 2,000 random
sets of 1 to 8 independent yes-or-no rows with different probabilities per row, TV by enumeration, held in every case
(log, step 6). That is a check of the alignment, not a source.

### 2.3 Product measures

- PW, Remark 7.7, eq. 7.26, p. 125: "More generally, we have H²(Π_{i=1..n} P_i, Π_{i=1..n} Q_i) =
  2 − 2 Π_{i=1..n} (1 − ½ H²(P_i, Q_i))." Since 1 − ½H² = ρ, this is ρ(P, Q) = Π ρ(P_i, Q_i), so B = Σ B_i. Remark 16.2
  (above) is the same for the Bhattacharyya distance, with a different pair of distributions at each t.
- Duchi notes, eq. 8.2.4, p. 183, for "the product distributions P = P1 × · · · × Pn and Q = Q1 × · · · × Qn":
  "d_hel(P, Q)² = ... = 2 − 2 Π_{i=1..n} ∫√(p_i(x) q_i(x)) dμ(x) = 2 − 2 Π_{i=1..n} (1 − ½ d_hel(P_i, Q_i)²)".
- Rinaldo notes, section 2.2.2: "Tensorization: if P = ⊗ P_i and Q = ⊗ Q_i, then H²(P, Q) = 2[1 − Π_i (1 − H²(P_i, Q_i)/2)]".

`docs/records/2026-12/weak_links_2026-12-02/scripts/limit_mimic.py` line 26 computes
`bd = -log(sqrt(p*q) + sqrt((1-p)*(1-q))).sum()` over rows, which is this sum for yes-or-no labels.

### 2.4 The composite step

- PW, section 32.2.1, eq. 32.28, p. 612: "Let P and Q be two (not necessarily convex) classes of distributions ...
  By the minimax theorem, the optimal error is given by the total variation between the worst-case mixtures:
  min_φ { sup_{P∈P} P(φ = 1) + sup_{Q∈Q} Q(φ = 0) } = 1 − TV(co(P^⊗n), co(Q^⊗n))", "co(·) denotes the convex hull, that
  is, the set of all mixtures", attained at "the closest pair of mixture", footnote 5: "In case the closest pair does
  not exist, we can replace it by an infimizing sequence." (Stated for identically distributed observations.)
- PW, section 16.4: "Sometimes in the setting of composite testing the distance between P and Q is zero ... It is
  clear that in this case there is no way to construct a test with α + β < 1, since the data distribution under H1 can
  be arbitrarily close to P0."
- Mukherjee, Pillai and Lin 2015, section 2 (peer reviewed; simple null, composite alternative):
  "Risk(T) := P_0(T = 1) + max_{β∈Θ} [P_β(T = 0)]"; "Then for any test T, we have [Wald (1950)]
  Risk(T) ≥ 1 − ½ d(P_0, conv_{β∈Θ}(P_β)), where conv denotes the convex hull. However, d(P_0, conv(P_β)) is difficult
  to calculate. But it is easy to see that for any test T and any prior π, one has Risk(T) ≥ Risk_π(T). ... in order to
  show that all tests are asymptotically powerless, it suffices to work with an appropriate prior"; "Ideally, one
  seeks least favorable priors, that is, those priors for which the minimum Bayes risk equals the minimax risk."
- Duchi notes, Theorem 10.1.1, "Le Cam's Convex Hull Lower Bound", p. 258: the minimax risk is at least
  "(δ/2) sup {1 − ‖P̄0 − P̄1‖_TV | P̄0 ∈ Conv(P0), P̄1 ∈ Conv(P1)}"; section 8.3 calls the two-point version "the
  simpler two-point perspective" and says that there are "substantially more complex versions of Le Cam's method that
  can yield sharp results for a wider variety of problems". The Rinaldo notes give the same lemma as "Le Cam Lemma (Bin
  Yu's paper)", "Lemma 1 in [Y1997], p.424-425".

Reading these for the record's case. One closed model is a point of the closed set's convex hull (a prior with all
its mass on one model), so the two-point value is never above the composite optimum: valid for every closed model,
largest for the closest. The sources add one thing the record does not say: the composite optimum is set by the
closest *mixture* of closed models, which can be closer to the planted model than any single closed model. So even
the true closest single mimic can understate the floor. This also only raises the counts.

### 2.5 A fitted model in place of P

- No source read states a plug-in two-point bound. In every statement above P and Q are fixed distributions.
- Cai and Low 2015 (authors' manuscript, section 1.2) define the bound per truth: "For a given function f ∈ F_c it is
  natural to choose the other convex function, say g, to be the one which is most difficult to distinguish from f ...
  R_n(f) = sup_{g∈F_c} inf_{T̂_n} max{R(T̂_n, f), R(T̂_n, g)}", "A benchmark ... which depends on the unknown convex
  function in a similar way that the Fisher Information bound depends on the unknown parameter in a regular
  parametric model", built on "a hardest local alternative to f". This is the record's floor as a function of the
  unknown truth. The parts read (abstract, sections 1 and the opening of 2) use it to judge estimators and do not
  substitute an estimate of f into R_n(f) and call the result a bound.
- Gelman and Carlin 2014, on power computed after the fact from the fitted effect, the nearest practice found (an
  analogue: power, not a lower bound): "there are two problems with retrospective power analysis as it is commonly
  done: 1. Effect size—and thus power—is generally overestimated, sometimes drastically so, when computed on the basis
  of statistically significant results. 2. From the other direction, post hoc power analysis often seems to be used as
  an alibi to explain away nonsignificant findings." Their alternative rests "on an effect size that is determined
  from literature review or other information external to the data at hand", so that statements about a design "can
  be made without relying on a particular, possibly highly noisy, point estimate". They quote Hoenig and Heisey 2001,
  which was not read.
- What follows from the theorem alone (this pass's reasoning, no source): the plug-in number is an exact floor for the
  problem "the fitted model against the closed set", read as "if the truth were the fitted model, no method could do
  better than this". It is not a floor for the true model, and the sources give no sign of which way it errs. The
  fitted model is also chosen by the same labels the bound is about, which the theorems do not cover.

## 3. Does the derivation stand?

**The inequality stands as written.** P(wrong under P) + P(wrong under Q) ≥ 1 − TV(P, Q) ≥ ½ (Σ √(pq))² = ½ exp(−2B),
with B the sum of the per-row Bhattacharyya distances, agrees with the sources in form and in constant. The record's
Cauchy-Schwarz step is the proof the notes give. "Usually credited to Le Cam" is supported: the notes call the second
step "Le Cam's inequalities" and Duchi calls the first "a standard result of Le Cam". The Bhattacharyya form is
credited to Kailath 1967 by Sason and Verdú, and the convex-hull bound to Wald 1950 by Mukherjee et al.

**No different constant is needed.** Three things would make the passage exact; none changes a number in the table.

1. *The first step is an equality for the best rule.* "≥ 1 − TV" is true for every rule and attained by the
   likelihood-ratio rule. Worth saying because it shows all the slack is in the second step.
2. *A tighter floor is available from the same B*: 1 − √(1 − exp(−2B)) in place of ½ exp(−2B). The record's own line
   gives it: Σmin · (2 − Σmin) ≥ ρ² solves to Σmin ≥ 1 − √(1 − ρ²). The floor then runs from 0 to 1 instead of 0 to ½.
   At the record's cut-offs: floor > 0.05 needs exp(−2B) > 0.100 (as written) or > 0.0975 (tighter); floor > 0.25 needs
   exp(−2B) > 0.50 or > 0.4375. So the 0.05 column would barely move and the 0.25 column would gain links. The upper
   side, 1 − TV ≤ exp(−B), bounds how far the truth can sit above the floor. Which form the readout uses is not this
   pass's to choose.
3. *Two conditions on the composite sentence*, "the bound for the closest such model is a floor for every method that
   uses the labels alone":
   - **What is bounded.** The floor is on the error at the planted model *plus the worst error over the closed set*.
     It does not bound the error at the planted model alone: a rule that always answers "open" is never wrong there.
     In Tsybakov's form, one of the two errors is at least half the floor.
   - **Independent rows, under both models.** B sums over rows only if the labels are independent across rows given
     each model. That holds for the planted worlds as the record describes them.

   A corrected statement, if one is wanted: "For any rule deciding whether link (k, s) is open, the probability of
   answering 'closed' under the planted model plus the largest probability of answering 'open' under any model without
   the link is at least 1 − TV(P, Q) ≥ 1 − √(1 − exp(−2B)) ≥ ½ exp(−2B), for every model Q without the link, where B is
   the Bhattacharyya distance between the label distributions, a sum over rows when rows are independent under both.
   The closest Q found gives the largest such floor; a closer Q, or a mixture of such models, could only raise it."

The record's "so a closer one may exist, which would only raise the counts" is correct.

## 4. What was not read, and why

- **Tsybakov, *Introduction to Nonparametric Estimation* (Springer 2009), chapter 2.** Not read. Springer's chapter
  page is disallowed by the site's robots file and the chapter is subscription-only. A full copy of the book on a
  personal university page came up in a search and was not opened, being an unauthorised copy. Lemma 2.3 (p. 86) and
  Theorem 2.2 (p. 90) are reported second-hand, from two sets of lecture notes that quote them with page numbers and
  agree. The owner could supply the chapter, as for Schwarz 1978; it would let the ½ρ² form be quoted first-hand.
- **Yu, "Assouad, Fano, and Le Cam" (1997).** Not read: the same Springer robots rule, subscription-only, and no open copy
  surfaced in two searches (the author's own pages were not browsed). Its Lemma 1 (pp. 424-425) is second-hand from the Rinaldo and Duchi notes. The owner
  could supply it.
- **Le Cam 1973, Annals of Statistics 1:38-53.** Not read. Project Euclid lists it as open access, but answered the
  reader with a check that the visitor is human (an Incapsula page), which is a refusal; no mirror was tried. The owner
  can open it in a browser at doi 10.1214/aos/1193342380.
- **Le Cam, *Asymptotic Methods in Statistical Decision Theory* (1986).** Not attempted beyond the searches; a
  subscription book.
- **Kailath 1967** (IEEE Trans. Commun. Technol. 15:52-60, doi 10.1109/TCOM.1967.1089532), the origin Sason and Verdú
  give for the Bhattacharyya form. Not read; no open copy surfaced and it is an IEEE Xplore document. Second-hand.
- **Polyanskiy and Wu, the printed book** (Cambridge University Press). Not read; what was read is the authors'
  prepublication copy of 16 August 2024, which says it "has matching equation numbers, theorems etc" and that "the
  printed version will have many typos corrected". One such slip sits in a quoted line (the sign of E_H).
- **Sason and Verdú, the version of record.** Not read (IEEE Xplore); the arXiv v7 says it "is identical to a journal
  paper ... apart of some additional material which includes Sections III-C and IV-F, and three technical proofs".
  Theorem 19 is in Section V and not in the parts named as additional, but its numbering in the journal was not checked.
- **Cai and Low, the version of record**, and the paper beyond its abstract, section 1 and the opening of section 2.
- **Hoenig and Heisey 2001** (The American Statistician 55:19-24). Not read: subscription-only, and the copies that
  surfaced are on course pages. Quoted only through Gelman and Carlin.
- **Wald 1950**, cited by Mukherjee et al. for the convex-hull bound. Not sought.
- A 2026 preprint (Kim, arXiv 2606.31593, not peer reviewed) describes "the standard total-variation reduction" with
  priors on both classes. Seen as an excerpt only; nothing here rests on it.

Lecture notes relied on are labelled as such above; none is peer reviewed. The peer-reviewed or published sources read
directly are Polyanskiy and Wu (as a prepublication copy), Sason and Verdú 2016, Mukherjee et al. 2015, Cai and Low
2015 and Gelman and Carlin 2014. The ½ρ² form itself is first-hand only in the notes and, in Bhattacharyya form, in
Polyanskiy and Wu's Remark 16.2.

No page read carried text addressed to an AI assistant. No request carried anything of the owner's.

## Added on filing (2 December 2026, by the session that committed this record)

- `pages/` and `text/` are not filed. They are kept on the machine under
  `data/raw/public_pages/fable_2026-12-02/two_point_bound/`, which git does not track, beside the pass's
  `final_entries.bib`; their licences were not examined. Paths above that name the pass's working folder refer to
  those copies.
- The four entries of `final_entries.bib` are in `docs/references.bib`, and the addition it suggested to the note of
  `mukherjee2015hypothesis` is made there. The three sets of lecture notes relied on have no entry, being course notes
  and not peer reviewed; as the pass listed them: Duchi, "Lecture Notes on Statistics and Information Theory", 6
  December 2023, https://web.stanford.edu/class/stats311/lecture-notes.pdf (SHA-256
  ac8faa15edfd6732436788fe0da1036ef22e8ffa36c10e9c295a9e9c53fab68b); Rinaldo (scribe J. Kim), "36-789: Topics in High
  Dimensional Statistics II, Lecture 2: October 29", Fall 2015, https://arinaldo.github.io/Teaching/36789/F15/Oct29.pdf
  (SHA-256 93b486e7acb45fd1bd45f2bffedc17593e9b53ad5f4b48caa133351e48ae54a2); "Minimax Theory", unsigned course notes on
  L. Wasserman's page, https://www.stat.cmu.edu/~larry/=sml/minimax.pdf (SHA-256
  5b8842ab04b0842e4836c432de2dec6fc848f5da6f1873b95e0824d223d6c6e4).
- The quotations were not checked by a second pass before filing.
