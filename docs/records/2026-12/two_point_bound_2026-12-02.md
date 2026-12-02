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

## Added 2 December 2026: the three texts read first-hand

The owner supplied three PDFs on 2 December 2026, and a second Fable pass read them that day against this record.
Nothing in them contradicts the record: the floor ½ρ², its constant and the tighter 1 − √(1 − ρ²) are now quoted from
the originals, and the second-hand quotations above of Tsybakov's Lemma 2.3 and Theorem 2.2 and of Yu's Lemma 1 match
them in wording, constant and page. The pass's report follows as it wrote it, with its headings demoted one level; its
progress log is appended to `two_point_bound_2026-12-02.progress.md`.

Notation: TV (Tsybakov's V, Le Cam's D) is sup_A |P(A) − Q(A)|; ρ = ∫√(pq) is the affinity; B = −ln ρ.

### 1. The files

**Two of the three file names do not match their contents.** Each file was identified from its title page.

| File as uploaded | What it is | SHA-256 |
|---|---|---|
| `72d3230b-LeCam.pdf` (355,073 bytes, 7 sheets) | **Not Le Cam.** Bin Yu, "Assouad, Fano, and Le Cam", chapter 29, pp. 423-435, a photocopy scan with two book pages per sheet; no text layer | `4c249a134089d13d86d2f093418af9d278ea21937be644a8779b63a54309168e` |
| `c18f220b-Download_1.pdf` (1,309,910 bytes, 16 pages) | **Le Cam 1973.** "Convergence of estimates under dimensionality restrictions", by "L. LeCam", The Annals of Statistics 1973, Vol. 1, No. 1, 38-53; a JSTOR scan (footer "Institute of Mathematical Statistics is collaborating with JSTOR to digitize, preserve, and extend access to The Annals of Statistics"); no usable text layer | `b17bd2ba9eb4244e341d8e6e479c046e74ddb69a00ca7b0e576251f4f47ee5b4` |
| `cdd15597-b13794.pdf` (2,655,958 bytes, 222 pages) | A. B. Tsybakov, *Introduction to Nonparametric Estimation*, Springer Series in Statistics, © 2009, ISBN 978-0-387-79051-0, the publisher's PDF with a text layer. PDF page = book page + 11 | `fbdd1fc02957aa0014205e23bd20b64ae3df700f37ed8d1584e91d635827a39e` |

What was read. Yu: all 13 pages. Le Cam: all 16 pages (sections 3 to 5 for the search only; they hold no further
two-point statement). Tsybakov: chapter 2 only. Sections 2.2 to 2.4.2 (pp. 79-91) and 2.7.4 (pp. 125-128) as page
images; the two sentences of the notes 2.8 on p. 131 from the text layer. Sections 2.5 to 2.7.3, 2.7.5 and the exercises
were not read. The book's text layer drops integral and "not equal" signs, so every Tsybakov formula below was taken from
the page image. Mathematical layout is linearised in all quotations.

### 2. Tsybakov

**Definitions (p. 83).** Definition 2.3: "The Hellinger distance between P and Q is defined as follows:
H(P, Q) = (∫(√p − √q)² dν)^{1/2}". "Properties of the Hellinger distance ... (ii) 0 ≤ H²(P, Q) ≤ 2. (iii) H²(P, Q) =
2(1 − ∫√(pq) dν)". So H² = 2 − 2ρ, unhalved, as the earlier pass reported second-hand. **Tsybakov does not use the
words "affinity" or "Bhattacharyya"** anywhere in the book (search of the text layer); ∫√(pq) appears only inside
property (iii) and Lemma 2.3. Definition 2.4: "V(P, Q) = sup_{A∈𝒜} |P(A) − Q(A)|". Lemma 2.1 ("Scheffé's theorem",
p. 84): "V(P, Q) = ½ ∫|p − q| dν = 1 − ∫ min(dP, dQ)".

**Product measures (p. 83), property (iv):** "If P and Q are product measures, P = ⊗_{i=1}^n P_i, Q = ⊗_{i=1}^n Q_i,
then H²(P, Q) = 2(1 − ∏_{i=1}^n (1 − H²(P_i, Q_i)/2))." The factors carry the index i: independent, not identically
distributed. With (iii) this is ρ(P, Q) = ∏ ρ(P_i, Q_i), so B = Σ B_i.

**Lemma 2.3 (p. 86), in full:** "Lemma 2.3 (Le Cam's inequalities).
∫ min(dP, dQ) ≥ ½ (∫√(dP dQ))² = ½ (1 − H²(P, Q)/2)², (2.16)
½ H²(P, Q) ≤ V(P, Q) ≤ H(P, Q) √(1 − H²(P, Q)/4). (2.17)"
With Lemma 2.1 the first line is 1 − TV ≥ ½ ρ²: **the record's form and constant, exactly.** The proof (p. 87, eq.
2.18) is the record's own step: "(∫√(pq))² = (∫√(min(p, q) max(p, q)))² ≤ ∫ min(p, q) ∫ max(p, q) =
∫ min(p, q) [2 − ∫ min(p, q)]".

**Theorem 2.2 (p. 90).** The quantity bounded is "p_{e,M} = inf_ψ max_{0≤j≤M} P_j(ψ ≠ j)" (p. 80, eq. 2.10), "the
minimax probability of error", here with M = 1: the larger of the two errors. "Theorem 2.2 Let P0 and P1 be two
probability measures on (𝒳, 𝒜). (i) If V(P1, P0) ≤ α < 1, then p_{e,1} ≥ (1 − α)/2 (total variation version).
(ii) If H²(P1, P0) ≤ α < 2, then p_{e,1} ≥ ½ (1 − √(α(1 − α/4))) (Hellinger version). (iii) If K(P1, P0) ≤ α < ∞ (or
χ²(P1, P0) ≤ α < ∞), then p_{e,1} ≥ max(¼ exp(−α), (1 − √(α/2))/2) (Kullback/χ² version)."
So: the larger error is at least ½ (1 − TV), as the earlier pass had it from the CMU notes. Part (ii) with α = H² =
2 − 2ρ has α(1 − α/4) = 1 − ρ², so it reads p_{e,1} ≥ ½ (1 − √(1 − ρ²)): **the tighter floor is Tsybakov's Hellinger
version**, halved because it bounds the larger error and not the sum.

**The first step is an equality (proof, pp. 90-91):** "p_{e,1} = inf_ψ max_{j=0,1} P_j(ψ ≠ j) ≥ ½ inf_ψ (P0(ψ ≠ 0) +
P1(ψ ≠ 1)) = ½ (P0(ψ* ≠ 0) + P1(ψ* ≠ 1)) (2.28) where ψ* is the maximum likelihood test"; "Lemma 2.1 gives
½ (P0(ψ* ≠ 0) + P1(ψ* ≠ 1)) = ½ ∫ min(dP0, dP1) = (1 − V(P0, P1))/2." And after the proof: "we bound the minimax
probability of error from below by the average error. The average error is always less than or equal to 1/2 and
therefore the bound also satisfies this restriction."

**Composite step, section 2.7.4 "The method of two fuzzy hypotheses" (pp. 125-128).** Tsybakov has no convex-hull
statement in those words, but this section is it: two priors μ0, μ1 on the parameter set, "sup_θ P_θ(|F̂ − F(θ)| ≥ s)
≥ max{∫ P_θ(|F̂ − F(θ)| ≥ s) μ0(dθ), ∫ P_θ(|F̂ − F(θ)| ≥ s) μ1(dθ)} (2.98)", the mixtures "ℙ_j(S) = ∫ P_θ(S) μ_j(dθ)",
and "If μ0 and μ1 are Dirac measures, we are back to the case of two simple hypotheses analyzed in Sections 2.3 and
2.4.2." Theorem 2.15 (p. 128) then repeats Theorem 2.2 for the mixtures, e.g. "(ii) If H²(ℙ1, ℙ0) ≤ α < 2, then
inf_F̂ sup_θ P_θ(|F̂ − F(θ)| ≥ s) ≥ (1 − √(α(1 − α/4)))/2 − (β0 + β1)/2". It is stated for estimating a functional, not
for a test of a link; the step it supplies is that a worst case over a set is at least the average under any prior on
the set, a point mass included.

**Attribution (notes 2.8, p. 131):** "Le Cam's (1973) paper dealing mainly with parametric problems introduced important
tools such as the inequalities of Lemma 2.3 and the Hellinger/total variation versions of the bounds based on two
hypotheses (parts (i) and (ii) of Theorem 2.2)."

### 3. Yu 1997

**Lemma 1 (pp. 424-425), in full:** "Lemma 1 (Le Cam's method) Let θ̂ be an estimator of θ(P) on 𝒫 taking values in a
metric space (𝒟, d). Suppose that there are subsets D1 and D2 of 𝒟 that are 2δ-separated, in the sense that,
d(s1, s2) ≥ 2δ for all s1 ∈ D1 and s2 ∈ D2. Suppose also that 𝒫1 and 𝒫2 are subsets of 𝒫 for which θ(P) ∈ D1 for
P ∈ 𝒫1 and θ(P) ∈ D2 for P ∈ 𝒫2. Then sup_{P∈𝒫} E_P d(θ̂, θ(P)) ≥ δ · sup_{P_i∈co(𝒫_i)} ‖P1 ∧ P2‖, where the affinity
‖P1 ∧ P2‖ is defined through ‖P1 − P2‖_1 = 2(1 − ‖P1 ∧ P2‖)."

- **Form and constant.** An estimation bound, constant δ (half the separation), times the affinity ∫ min = 1 − TV. Note
  the word: Yu's "affinity" is ∫ min(p, q), not the Hellinger affinity ∫√(pq). **Yu states no inequality between
  ∫ min and ∫√(pq)**; the ½ρ² form is not in this paper.
- **Composite: yes.** Lemma 1 *is* the convex-hull version ("co(𝒫) the convex hull of 𝒫", p. 424); the two-point case is
  𝒫1 and 𝒫2 of one element each. Introduced with: "Le Cam (1973) relates the testing problem of two sets of hypotheses
  to the L¹ distance of the convex hulls of the two hypothesis sets. Roughly speaking, if one wants to test between
  these two sets well, then their convex hulls have to be well separated." Remark (ii), p. 425: "In many cases, better
  lower bounds are obtained by considering the convex hulls of the 𝒫_i, because the supremum of ‖P1 ∧ P2‖ over the
  convex hulls can be much larger than the supremum over the 𝒫_i themselves." That is first-hand support for the
  earlier pass's "a mixture of models without the link could also only raise" the floor.
- **The testing step inside the proof (p. 425):** "M ≥ 2δ inf_{f_i≥0; f1+f2=1} (E_{P1} f1 + E_{P2} f2) = 2δ ‖P1 ∧ P2‖",
  an equality for the best (randomised) rule.
- **Products.** Only identically distributed observations (p. 431, "2(1 − (1 − 2⁻¹ H²(u, f_τ))ⁿ)"), with
  "H²(f, g) = ∫ (√f − √g)² dx" (p. 432), unhalved as in Tsybakov.
- **A slip in Yu, relied on by nothing here.** P. 431 prints "‖uⁿ − f_τⁿ‖_1 ≤ 2H²(uⁿ, f_τⁿ) = 2(1 − (1 − 2⁻¹H²(u, f_τ))ⁿ)"
  (re-read at 200 dpi). With Yu's own H² = 2 − 2ρ the right side is 2(1 − ρⁿ), which is H², not 2H²; and
  ‖P − Q‖_1 ≤ 2(1 − ρ) is false in general (it would give ∫ min ≥ ρ, the reverse of Le Cam's π ≤ ρ below; two fair-ish
  coins at 0.5 and 0.6 give ∫ min = 0.9 < ρ = 0.995). The valid bound is ‖·‖_1 ≤ 2H, and Yu's rates survive it. This is
  my reading, not a published erratum. **Do not quote that display as a bound.**

### 4. Le Cam 1973

Everything relevant is in the opening of section 2, "Testing against remote alternatives" (pp. 39-40), stated as
preliminaries, without proof.

- **Definitions (p. 38):** "their Hellinger distance H(P, Q) will be defined by H²(P, Q) = ½ ∫ |(dP)^½ − (dQ)^½|² =
  1 − ρ(P, Q), where ρ(P, Q) is the affinity ρ(P, Q) = ∫ (dP dQ)^½." Halved: Le Cam's H² is half Tsybakov's and Yu's.
  P. 39: "Let D(P, Q) be the variation distance D(P, Q) = ½ ∫ |dP − dQ|."
- **What is bounded (p. 39):** for sets A and B and a test function φ, "π(A, B; φ) = sup {[∫ (1 − φ) dP + ∫ φ dQ];
  P ∈ A, Q ∈ B}. This represents the maximum of the sum of the probabilities of error when φ is used. Define a number
  π(A, B) by π(A, B) = inf_φ π(A, B; φ)".
- **Convex-hull identity (p. 40):** "It has been shown in [2] that when A and B are dominated families of measures the
  number π(A, B) is precisely equal to π(A, B) = 1 − inf {D(P, Q); P ∈ Ã, Q ∈ B̃} where the sets Ã and B̃ are the convex
  hulls of A and B respectively." [2] is "Kraft, Charles H. (1955). Some conditions for consistency and uniform
  consistency of statistical procedures. Univ. California Publ. Statist. 2 125-142" (not read). **Le Cam credits this
  to Kraft, not to himself**, and states it under a domination condition.
- **Two points (p. 40):** "if A is reduced to the one element P and B is reduced to the single element Q, then
  π = π(P, Q) is the L1-norm of the infimum P ∧ Q. This is related to the affinity ρ = ρ(P, Q) by the inequalities
  π² ≤ ρ² ≤ 1 − (1 − π)² = π(2 − π)."
  Reading it: π is the smallest achievable sum of the two errors, and it *equals* ∫ min = 1 − TV (the first step, as an
  equality). ρ² ≤ π(2 − π) solves to **π ≥ 1 − √(1 − ρ²), the tighter floor, first-hand**; π ≤ ρ is the upper side
  1 − TV ≤ exp(−B). **The form ½ρ² ≤ π is not written in Le Cam 1973**; it follows in one line (π(2 − π) ≤ 2π), and
  Tsybakov's (2.16) is where it is printed.
- **Products.** Identically distributed only: Lemma 1's proof uses "ρⁿ(P, Q)" for Pⁿ, Qⁿ (p. 40), and Lemma 3 (p. 42)
  gives ρ_{m+n} ≤ ρ_m ρ_n for the closed convex hulls of sets of n-fold products. No statement for non-identical rows.
- **Does it support crediting the inequality to Le Cam?** Partly, and the record's wording survives. The record says
  "usually credited to Le Cam", which is a statement about usage, and Tsybakov both names the lemma "Le Cam's
  inequalities" and writes that Le Cam 1973 "introduced" them. In the paper itself the inequalities appear on p. 40 as
  a remark with no proof and no claim of novelty, in the sharper form and without the ½ρ² line, and the convex-hull
  identity beside them is credited to Kraft 1955. An exact citation would be: Le Cam 1973, p. 40, for 1 − TV = π and
  ρ² ≤ π(2 − π); Tsybakov 2009, Lemma 2.3 (2.16), p. 86, for ½ρ²; Tsybakov property (iv), p. 83, for the sum over
  rows.

### 5. Agreement with the earlier pass

**Nothing in the three texts contradicts any of its five findings.** Each is now first-hand:

| Earlier finding | First-hand |
|---|---|
| The inequality stands with constant ½ | Tsybakov (2.16), p. 86; implied by Le Cam p. 40 |
| The first step is an equality for the best rule | Tsybakov (2.28) with Lemma 2.1, pp. 84, 90-91; Le Cam p. 40 ("π ... is the L1-norm of the infimum P ∧ Q"); Yu p. 425 |
| The tighter floor is 1 − √(1 − ρ²) | Le Cam p. 40 (ρ² ≤ π(2 − π)); Tsybakov (2.17) right side and Theorem 2.2 (ii) |
| B sums over independent, non-identical rows | Tsybakov property (iv), p. 83, alone; Le Cam and Yu treat identical observations only |
| The composite step bounds the error under the model taken as true plus the worst error over the closed set | Le Cam p. 39 (π(A, B; φ) is a supremum of the *sum* over P ∈ A, Q ∈ B; with A = {P} that is the error under P plus the worst over B); Yu Lemma 1 and Remark (ii); Tsybakov (2.98) |

The earlier pass's second-hand quotations of Lemma 2.3 (p. 86), Theorem 2.2 (p. 90) and Yu's Lemma 1 (pp. 424-425)
match the originals in wording, constant and page.

Four refinements, none changing a number in the record's table:

1. **Three normalisations, two meanings of "affinity".** H² is 2 − 2ρ in Tsybakov and Yu and 1 − ρ in Le Cam. "Affinity"
   is ∫√(pq) in Le Cam and ∫ min(p, q) in Yu. The record writes the bound in ρ and B directly, so it is unaffected, but
   a citation should say whose H is meant.
2. **Origin of the convex-hull identity.** The earlier pass has it credited to Wald 1950 (through Mukherjee et al.);
   Le Cam credits Kraft 1955. Neither was read. The two attributions are not in conflict and neither is settled here.
3. **A condition on the convex-hull identity.** Le Cam states it "when A and B are dominated families". The record
   needs only the easy direction (any one closed model, or any mixture, gives a valid floor), which needs no such
   condition and is Tsybakov's (2.98). In the planted worlds the labels are finite, so domination holds anyway.
4. **The larger of the two errors.** Tsybakov's theorem is about max, at least half the floor on the sum; the earlier
   pass said this. It is the form to quote if the record ever says "one of the two errors is at least ...".

### 6. Not read, limits, and housekeeping

- Kraft 1955, which Le Cam cites for the convex-hull identity, and Le Cam 1986. Not sought.
- Tsybakov outside the pages named in section 1.
- Peer review: Le Cam 1973 is a journal article ("Received September 14, 1971", p. 38). Tsybakov is a monograph. Yu is
  a chapter in an edited Festschrift; the pages read do not say whether chapters were refereed.
- Licences were not established for any of the three files (Crossref gives none for Le Cam and Yu and a text-mining
  policy link for Tsybakov; OpenAlex gives licence null, oa_status bronze, closed, closed). Tsybakov's copyright page
  reads "All rights reserved". None is to be kept in the repository.
- Springer's book page for 10.1007/b13794 was refused by the site's robots file (via `experiments/read_public_page.py`)
  and left unread; the book's fields are from Crossref, OpenAlex and its own title and copyright pages.
- Requests made: Crossref and OpenAlex by DOI only (seven records read, two 404 for the alternative Tsybakov DOI form),
  and the one Springer address. Nothing of the owner's went into a request.
- **No text addressed to an AI assistant** was found in any of the three files or in the records fetched.

### Added on filing (2 December 2026, by the session that committed this addition)

- The three PDFs are not in the repository, their licences not being established (Tsybakov's copyright page reads
  "All rights reserved"); the SHA-256 of each is in the table of section 1 above and in its `docs/references.bib` note.
- The pass's saved Crossref and OpenAlex records are kept on the machine under
  `data/raw/public_pages/fable_2026-12-02/two_point_bound_owner_pdfs/`, which git does not track. Its text extraction
  and page crops, which were derived from the owner's files, were deleted.
- The three entries of its `final_entries.bib` are in `docs/references.bib` as `lecam1973convergence`, `yu1997assouad`
  and `tsybakov2009introduction`.
- Nothing in this record rests on Yu alone: each point taken from Yu is also in Le Cam 1973 or in Tsybakov. Whether
  Yu's chapter, in an edited Festschrift, was refereed is not stated on the pages read.
- The quotations of this addition were not checked by a third pass before filing.
