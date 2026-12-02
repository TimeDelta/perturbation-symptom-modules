# Progress log: two-point bound check (Fable pass, 2 December 2026)

Model: claude-fable-5-2. Folder: this one. Saved pages under pages/, extracted text under text/.

## Step 0 (read the record)
- Read docs/records/2026-12/weak_links_2026-12-02.md sections 2.1-2.3 and the two additions. The claim to check:
  err_P + err_Q >= 1 - TV(P,Q) >= 1/2 (sum sqrt(pq))^2 = 1/2 exp(-2B); B sums over independent rows; composite step
  via the closest closed model; mimic found by local optimisation from two starts.
- Own algebra before reading sources (to be checked against them): inf over tests of the summed error equals
  1 - TV exactly; with rho = sum sqrt(pq) = exp(-B), 1/2 rho^2 = 1/2 exp(-2B) by definition of B; expected textbook
  form is Tsybakov Lemma 2.3 "int min(dP,dQ) >= 1/2 (int sqrt(dP dQ))^2". A tighter standard bound should exist:
  TV <= sqrt(1 - rho^2), giving 1 - TV >= 1 - sqrt(1 - exp(-2B)). To verify in sources.
- Next: search for Tsybakov ch. 2, Yu 1997, Le Cam 1973, lecture notes.

## Step 1 (searches, 18:46-18:50 UTC)
- WebSearch x5: Yu 1997 (no open PDF found; Springer chapter, pp. 423-435), Tsybakov (a full-book PDF on a personal
  page at personal.soton.ac.uk appeared in results: NOT read, an unauthorised copy of a paywalled Springer book),
  Le Cam 1973 (Project Euclid record, doi 10.1214/aos/1193342380, said to be open access), Duchi notes (Stanford),
  Polyanskiy-Wu (CUP 2025; authors' prepublication PDF at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf).

## Step 2 (Duchi lecture notes: READ)
- Address: https://web.stanford.edu/class/stats311/lecture-notes.pdf (a search result; read with
  experiments/read_public_page.py, robots allowed). Saved pages/ac8faa15edfd6732.pdf, SHA-256
  ac8faa15edfd6732436788fe0da1036ef22e8ffa36c10e9c295a9e9c53fab68b; text in text/duchi_lecture_notes.txt.
  LECTURE NOTES, not peer reviewed: John Duchi, "Lecture Notes on Statistics and Information Theory", dated
  December 6, 2023.
- Q1: Proposition 2.3.1 (p. 30; restated as eq. 8.3.1, p. 186): "inf_Psi {P1(Psi(X) != 1) + P2(Psi(X) != 2)} =
  1 - ||P1 - P2||_TV" - a SUM of the two errors, an EQUALITY, constant 1. Average form eq. 8.3.2: 1/2 - 1/2 TV.
  Credited: "a standard result of Le Cam (see [127, 177, Lemma 1])" = Le Cam 1986 and Yu 1997.
- Q2: Example 2.2.5 defines d_hel^2 = 1/2 int (sqrt p - sqrt q)^2 = 1 - int sqrt(pq) ("affinity"). Proposition 2.2.7
  (p. 25): d_hel^2 <= TV <= d_hel sqrt(2 - d_hel^2). With rho = 1 - d_hel^2: TV <= sqrt(1 - rho^2), so
  1 - TV >= 1 - sqrt(1 - rho^2) >= rho^2/2. The notes do NOT state the 1/2 rho^2 form; they state the stronger one.
  NB the notes are inconsistent with themselves: section 8.2.2 (p. 183) redefines d_hel^2 without the 1/2 and restates
  the proposition as "1/2 d_hel^2 <= TV <= d_hel sqrt(1 - d_hel^2/4)" (same content, other normalisation).
- Q3: eq. 8.2.4 (p. 183), for P = P1 x ... x Pn, Q = Q1 x ... x Qn with DIFFERENT factors:
  d_hel^2(P,Q) = 2 - 2 prod_i int sqrt(p_i q_i) = 2 - 2 prod_i (1 - 1/2 d_hel^2(P_i,Q_i)). So the affinity is a
  product over non-identical rows.
- Q4: Theorem 10.1.1 (p. 258) "Le Cam's Convex Hull Lower Bound": sup over P0bar in Conv(P0), P1bar in Conv(P1) of
  1 - TV; Lemma 10.1.2. Stated for estimation risk; a two-point pair is the special case (single points lie in the
  hulls). Any pair gives a valid bound; sup gives the best. Mixtures can beat every two-point pair (section 10.1.1).
- Q5: nothing on plug-in.

## Step 3 (Project Euclid: REFUSED)
- https://projecteuclid.org/journals/annals-of-statistics/volume-1/issue-1/Convergence-of-Estimates-Under-Dimensionality-Restrictions/10.1214/aos/1193342380.full
  answered 200 with an Incapsula page ("Request unsuccessful. Incapsula incident ID ..."), a check that the visitor is
  human. A refusal; not retried, no mirror. The saved 1158-byte challenge page is pages/423940b0b095c81a.html (the
  reader recorded it as read: it is not the article).
- Next: Polyanskiy-Wu PDF; Springer pages for Tsybakov and Yu; another route to Le Cam 1973 only if the provider
  itself offers one; Kailath 1967 for the Bhattacharyya form.

## Step 4 (Springer: REFUSED by robots; Polyanskiy-Wu: READ)
- link.springer.com/chapter/10.1007/978-1-4612-1880-7_29 (Yu 1997) and
  link.springer.com/chapter/10.1007/978-0-387-79052-7_2 (Tsybakov ch. 2): "the site's robots file disallows this
  address for automated readers" (read_public_page.py, 18:48 UTC). Not read. Both are subscription chapters anyway.
- Polyanskiy and Wu, "Information Theory: From Coding to Learning" (CUP 2025). Read: the authors' PREPUBLICATION
  version, https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf (search result; reader, robots allowed),
  stamped "August 16, 2024", front page: "This material will be published by Cambridge University Press ... This
  prepublication version is free to view and download for personal use only ... while this version has matching
  equation numbers, theorems etc, the printed version will have many typos corrected". Saved
  pages/c76c5cd867818ef6.pdf, SHA-256 c76c5cd867818ef66e9d63c2f899dccdff9a501456160df153d0fa981db83de3; text
  text/polyanskiy_wu_itbook.txt. The printed book was NOT read.
- Q1: Theorem 7.7(a), eq. (7.19), p. 123: "min_phi {P[phi(X)=1] + Q[phi(X)=0]} = 1 - TV(P,Q)", "the minimal total
  error probability"; sum, equality, constant 1. Footnote 3: "The extension of (7.19) from simple to composite
  hypothesis testing is in (32.28)."
- Q2: eq. (7.5) p. 117: H^2 = int (sqrt dP - sqrt dQ)^2 = 2 - 2 int sqrt(dP dQ) (NOT halved); "B(P,Q) = int sqrt(dP dQ)
  is known as the Bhattacharyya coefficient (or Hellinger affinity)". eq. (7.22) p. 124:
  1/2 H^2 <= TV <= H sqrt(1 - H^2/4) <= 1. eq. (14.19): 1 - sqrt(1 - exp(-2nE_H)) <= 1 - TV(P_n,Q_n) <= exp(-nE_H),
  E_H defined from 1 - H^2/2 (i.e. the Bhattacharyya distance per observation). So in the record's notation
  1 - sqrt(1 - exp(-2B)) <= 1 - TV <= exp(-B); the record's 1/2 exp(-2B) is a weaker consequence
  (sqrt(1-x) <= 1 - x/2).
- Q3: Remark 7.7, eq. (7.26), p. 125: H^2(prod P_i, prod Q_i) = 2 - 2 prod_i (1 - 1/2 H^2(P_i,Q_i)), "More generally",
  for non-identical factors. Kakutani's dichotomy (Remark 7.8) uses it with different P_i.
- Q4: section 32.2.1, eq. (32.28), p. 612: min_phi { sup_{P in P} P(phi=1) + sup_{Q in Q} Q(phi=0) } =
  1 - TV(co(P^n), co(Q^n)) "By the minimax theorem, the optimal error is given by the total variation between the
  worst-case mixtures". Hence for any single pair (P0,Q0) the two-point value 1 - TV(P0,Q0) is <= the composite
  optimum: a valid floor, attained only if the closest pair of MIXTURES is a pair of points. Section 16.4: when the
  distance between the classes is zero "there is no way to construct a test with alpha + beta < 1".
- Q5: nothing on plug-in.
- Next: find the 1/2 (int sqrt(pq))^2 form verbatim in a source (Tsybakov Lemma 2.3 is closed): CMU lecture notes that
  quote Tsybakov; Sason-Verdu 2016; Kailath 1967; Le Cam 1973 by another provider route.

## Step 5 (lecture notes quoting Tsybakov; Sason-Verdu: READ)
- Rinaldo, CMU 36-789 "Topics in High Dimensional Statistics II", Lecture 2, October 29 (Fall 2015), scribe Jisu Kim.
  LECTURE NOTES ("These notes have not been subjected to the usual scrutiny reserved for formal publications").
  https://arinaldo.github.io/Teaching/36789/F15/Oct29.pdf (search result). pages/93b486e7acb45fd1.pdf, SHA-256
  93b486e7acb45fd1bd45f2bffedc17593e9b53ad5f4b48caa133351e48ae54a2; text/rinaldo_36789_oct29.txt.
  * sec 2.2.5: "1 - d_TV(P,Q) = int min{p,q}dx >= 1/2 (int sqrt(pq) dx)^2 = 1/2 [1 - H^2(P,Q)/2]^2", footnote 17
    "Lemma 2.3 in [T2008], p.86" (Tsybakov). THE RECORD'S SECOND INEQUALITY, verbatim form, second-hand for Tsybakov.
    H^2 unnormalised: H^2 = 2(1 - int sqrt(pq)), "Hellinger Affinity".
  * sec 2.2.1.1: "1 - d_TV(P,Q) = inf_phi {E_P[phi(X)] + E_Q[1 - phi(X)]}" (sum, equality).
  * Tensorization for P = prod P_i, Q = prod Q_i: H^2(P,Q) = 2[1 - prod_i (1 - H^2(P_i,Q_i)/2)].
  * Theorem 2.8 (= Tsybakov Thm 2.2, p. 90): p_e = inf_psi max_i P_i(psi != i) >= (1 - alpha)/2 if TV <= alpha;
    Hellinger version p_e >= 1/2 [1 - sqrt(alpha(1 - alpha/4))] if H^2 <= alpha. So Tsybakov states a MAX error with
    constant 1/2, i.e. the sum divided by two.
  * Lemma 2.9 "Le Cam Lemma (Bin Yu's paper)", "Lemma 1 in [Y1997], p.424-425": sup over P1 in co(P1), P2 in co(P2)
    of [1 - d_TV(P1,P2)]; convex hulls.
- Unsigned notes "Minimax Theory" on Larry Wasserman's CMU page (course "sml"),
  https://www.stat.cmu.edu/~larry/=sml/minimax.pdf (search result). LECTURE NOTES. pages/5b8842ab04b0842e.pdf,
  SHA-256 5b8842ab04b0842e4836c432de2dec6fc848f5da6f1873b95e0824d223d6c6e4; text/wasserman_minimax.txt.
  * Appendix Theorem 25 item 6: "||P ^ Q|| >= 1/2 A^2(P,Q) = 1/2 (1 - h^2(P,Q)/2)^2. (Le Cam's inequalities.)" with
    "Hellinger affinity A(P,Q) = int sqrt(pq)", "Affinity ||P ^ Q|| = int min{p,q}", item 1 TV = 1 - ||p ^ q||.
    "We leave the proofs as exercises." Lemma 7's proof uses the same Cauchy-Schwarz step as the record:
    2 int p^q >= (int p^q)(int p v q) >= (int sqrt((p^q)(p v q)))^2 = (int sqrt(pq))^2.
  * Lemma 9: more general Le Cam lemma with a mixture q = (1/N) sum q_j on one side.
- Sason and Verdu, "f-Divergence Inequalities", IEEE Trans. Inf. Theory 62 (2016). Read: arXiv:1508.00335v7
  (https://arxiv.org/pdf/1508.00335; "This manuscript is identical to a journal paper to appear in the IEEE
  Transactions on Information Theory, vol. 62, 2016, apart of some additional material which includes Sections III-C
  and IV-F, and three technical proofs"). pages/1967bb615f2c4d29.pdf, SHA-256
  1967bb615f2c4d292e5ecd87fb17c00b93c7a106b61a7e96b46673e4ce23c37c; text/sason_verdu_arxiv_1508.00335.txt.
  * |P - Q| there is 2 TV (eq. 56-58). Definition 5: B(P||Q) = 1/2 D_{1/2}(P||Q) = log(1/(1 - 1/2 H_{1/2})).
  * Theorem 19, eq. (271): 1/4 |P - Q|^2 <= 1 - exp(-D_{1/2}(P||Q)), "a classical inequality [55, (99)], usually given
    in the context of bounding the error probability of Bayesian binary hypothesis testing in terms of the
    Bhattacharyya distance" ([55] = Kailath 1967). I.e. TV^2 <= 1 - exp(-2B). "tight if P, Q are defined on {0,1} with
    P(0) = Q(0) or P(0) = Q(1)" (Remark 17).
- Polyanskiy-Wu Remark 16.2 (p. 315-316), for "independent, but not identically distributed observations":
  d_B = - sum_t log sum_y sqrt(P(y|x_t) P(y|x~_t)) "is known as the Bhattacharyya distance"; "We do, however, always
  have the bounds, see (14.19): 1/4 exp(-2 d_B) <= P_e* <= exp(-d_B)" with P_e* the optimal AVERAGE error = half the
  sum. So sum >= 1/2 exp(-2B): the record's statement exactly, in the record's case (non-identical rows).
- Next: numeric check; Q4 in peer-reviewed testing papers (Donoho-Jin 2004, Mukherjee et al. 2015 already in
  references.bib); Q5 searches.

## Step 6 (numeric check; searches for Q4/Q5)
- Numeric check (python, 2000 random cases of 1-8 independent Bernoulli rows with DIFFERENT p_i, q_i, exact TV by
  enumeration): 1/2 exp(-2B) <= 1 - sqrt(1 - exp(-2B)) <= 1 - TV <= exp(-B) held in every case, B = sum of per-row
  Bhattacharyya distances. Not a source; a check that the algebra is aligned.
- WebSearch: Mukherjee-Pillai-Lin is arXiv:1308.0764 (Ann. Statist. 43(1) 352-381); Hoenig and Heisey 2001 (Am. Stat.
  55:19-24, doi 10.1198/000313001300339897): only course-page copies of the paywalled article surfaced
  (zoology.ubc.ca, fortinlab.bio.uci.edu) - NOT read (unauthorised copies).
- Consensus search (one call, composite testing lower bounds): mostly 2025-2026 preprints. Noted, not relied on:
  Kim, "High-Confidence Minimax Testing with Prescribed Errors", arXiv 2606.31593 (PREPRINT, not peer reviewed, posted
  30 June 2026): "Many standard prior-based lower-bound arguments aggregate the level and the target type II error
  into the single quantity alpha + beta, as can be seen from the standard total-variation reduction" (priors on the
  null and alternative classes, mixtures Q0, Q1, TV(Q0,Q1)). Excerpt as served by Consensus; paper not opened.
- Next: Mukherjee et al. arXiv text for the composite reduction as a peer-reviewed witness; one search each for a
  local (instance-wise) two-point benchmark and for plug-in power.

## Step 7 (Mukherjee et al. 2015; Cai-Low 2015; Gelman-Carlin 2014: READ)
- Mukherjee, Pillai, Lin 2015, Ann. Statist. 43(1):352-381 (already `mukherjee2015hypothesis` in docs/references.bib).
  Read here: arXiv:1308.0764 (the IMS reprint, headed "The Annals of Statistics 2015, Vol. 43, No. 1, 352-381"),
  https://arxiv.org/pdf/1308.0764 (search result). pages/e5574ae92c6c77ba.pdf, SHA-256
  e5574ae92c6c77ba30491b375cd507077c4cd66b7e333c42c1947440c52bda64; text/mukherjee_arxiv_1308.0764.txt. Section 2,
  pp. 6-8: "Risk(T) := P_0(T = 1) + max_{beta in Theta} [P_beta(T = 0)]" (SUM of type I and worst-case type II);
  "Then for any test T, we have [Wald (1950)] Risk(T) >= 1 - 1/2 d(P_0, conv_{beta}(P_beta)), where conv denotes the
  convex hull"; "it is easy to see that for any test T and any prior pi, one has Risk(T) >= Risk_pi(T) ... in order to
  show that all tests are asymptotically powerless, it suffices to work with an appropriate prior"; "Ideally, one seeks
  least favorable priors, that is, those priors for which the minimum Bayes risk equals the minimax risk." A point
  mass is a prior, so the two-point bound is the special case. (The paper's line defining |P-Q|_1 as a sup over sets
  and then halving it is its own normalisation slip; the direction of the statement does not depend on it.)
- Cai and Low 2015, "A framework for estimation of convex functions", Statistica Sinica 25:423-456. Read: the authors'
  manuscript on Cai's Wharton page, https://faculty.wharton.upenn.edu/wp-content/uploads/2015/07/Convex.pdf (search
  result), NOT the version of record. pages/3e8fd8094f2dcd08.pdf, SHA-256
  3e8fd8094f2dcd08dfe9091f2f6b658400940455f22669923056f2f01bc4d49e; text/cai_low_convex.txt. Section 1.2 eq. (4):
  R_n(f) = sup_g inf_T max{R(T,f), R(T,g)}, g "the one which is most difficult to distinguish from f"; the benchmark
  "depends on the unknown convex function in a similar way that the Fisher Information bound depends on the unknown
  parameter"; section 2 "relies on the selection of a hardest local alternative to f". This is the per-truth two-point
  benchmark as a function of the UNKNOWN truth. Read: abstract, sections 1-2 opening. It does not treat substituting
  an estimate of f into R_n(f) as a bound.
- Gelman and Carlin 2014, Perspect Psychol Sci 9(6):641-651, doi 10.1177/1745691614551642. Read: the typeset article
  on Gelman's Columbia page, https://sites.stat.columbia.edu/gelman/research/published/PPS551642_REV2.pdf (search
  result). pages/068b792d2b98b23f.pdf, SHA-256 068b792d2b98b23f24ef8ea03afd55b49732290fbfbd00c2181b10cf04facb7d;
  text/gelman_carlin_2014*.txt. On plug-in POWER (an analogue, not a lower bound): "Effect size - and thus power - is
  generally overestimated, sometimes drastically so, when computed on the basis of statistically significant
  results"; "post hoc power analysis often seems to be used as an alibi to explain away nonsignificant findings";
  their own design analysis is based "on an effect size that is determined from literature review or other
  information external to the data at hand", so that statements about a design "can be made without relying on a
  particular, possibly highly noisy, point estimate". Quotes Hoenig and Heisey 2001 p. 19 (that paper itself not read).
- Statistica Sinica abstract page saved: pages/0ce7d117ddfc0a08.html.
- Next: metadata for bib drafts (Crossref/OpenAlex; PubMed/Europe PMC for Gelman-Carlin); write report.

## Step 8 (metadata, report, bib drafts) - DONE
- Crossref and OpenAlex records for 10.1017/9781108966351, 10.1109/TIT.2016.2603151, 10.5705/ss.2013.279 and Europe
  PMC's record for 10.1177/1745691614551642 saved under pages/meta/ (read with read_public_page.py); PubMed record of
  PMID 26186114 read through the PubMed connector. Crossref and OpenAlex hold no volume or pages for Cai-Low; taken
  from Statistica Sinica's own page (pages/0ce7d117ddfc0a08.html). OpenAlex misnames Cai ("Tommaso Cai").
- No key/DOI/PMID collision in docs/references.bib (grep). mukherjee2015hypothesis exists with the same file hash.
- The record's scripts are in docs/records/2026-12/weak_links_2026-12-02/scripts/; limit_mimic.py line 26 computes B
  as the sum over rows of -log(sqrt(pq) + sqrt((1-p)(1-q))): matches the sourced product rule.
- report.md written (sections 1-4); three quotations corrected to verbatim after re-checking against text/.
- final_entries.bib written: polyanskiy2024information, sason2016f, cai2015framework, gelman2014beyond.
- Refusals to pass on: Project Euclid (human check) for Le Cam 1973; link.springer.com (robots) for Tsybakov ch. 2
  and Yu 1997. No permission request was left unanswered; the fetch tool was not used.
- Nothing remains to do in this pass.

## Added 2 December 2026: the progress log of the second pass, on the owner's three PDFs

### Progress log: owner-supplied PDFs against the two-point floor (Fable pass, claude-fable-5-2, 2 December 2026)

- Step 0. sha256sum of the three files (in the owner's uploads folder, not copied):
  - 72d3230b-LeCam.pdf 4c249a134089d13d86d2f093418af9d278ea21937be644a8779b63a54309168e (355,073 bytes, 7 landscape pages, Canon scan of 20 June 2008, no text layer expected)
  - c18f220b-Download_1.pdf b17bd2ba9eb4244e341d8e6e479c046e74ddb69a00ca7b0e576251f4f47ee5b4 (1,309,910 bytes, 16 pages)
  - cdd15597-b13794.pdf fbdd1fc02957aa0014205e23bd20b64ae3df700f37ed8d1584e91d635827a39e (2,655,958 bytes, 222 pages)
- Step 1. Read docs/records/2026-12/two_point_bound_2026-12-02.md (earlier pass). Next: section 2.3 of weak_links record, then the PDFs.
- Step 2. Read section 2.3 of weak_links_2026-12-02.md and its addition "after the bound of section 2.3 was checked".
- Step 3. pdftotext into text/ (scratch only): Tsybakov has a text layer; the other two have none (read as page images with the Read tool).
- Step 4. THE TWO SMALLER FILE NAMES ARE SWAPPED relative to the brief's guess.
  - 72d3230b-LeCam.pdf is NOT Le Cam: it is Bin Yu, "Assouad, Fano, and Le Cam", chapter 29, pp. 423-435, scanned two book pages per sheet (7 sheets). Read all 7 sheets.
    - Lemma 1 (Le Cam's method), pp. 424-425: estimation bound sup_P E_P d(theta-hat, theta(P)) >= delta * sup over P_i in co(P_i) of ||P1 ^ P2||; affinity defined through ||P1 - P2||_1 = 2(1 - ||P1 ^ P2||). Composite/convex hull: yes, this IS the convex-hull version. Proof passes through inf over f_i>=0, f1+f2=1 of (E_P1 f1 + E_P2 f2) = ||P1 ^ P2||.
    - Remark (ii) p. 425: sup over convex hulls "can be much larger than the supremum over the P_i themselves".
    - No (1/2) rho^2 inequality anywhere in Yu. Hellinger H^2 = int (sqrt f - sqrt g)^2 (p. 432, unhalved). Product: only iid, p. 431, "2(1 - (1 - 2^-1 H^2(u, f_tau))^n)".
    - p. 431 display "||u^n - f_tau^n||_1 <= 2H^2(u^n, f_tau^n)" looks wrong as printed (true bound is 2H); to re-check at higher resolution.
  - c18f220b-Download_1.pdf is Le Cam 1973, Ann. Statist. 1(1):38-53, a JSTOR scan, 16 pages = pp. 38-53. Read all 16.
    - p. 39: pi(A,B;phi) = sup{[int(1-phi)dP + int phi dQ]; P in A, Q in B}, "the maximum of the sum of the probabilities of error"; pi(A,B) = inf over phi; D(P,Q) = 1/2 int |dP - dQ|.
    - p. 40: "It has been shown in [2] that when A and B are dominated families of measures the number pi(A,B) is precisely equal to pi(A,B) = 1 - inf{D(P,Q); P in A~, Q in B~} where the sets A~ and B~ are the convex hulls". [2] = Kraft 1955. So Le Cam credits the convex-hull identity to Kraft.
    - p. 40: single P, Q: "pi = pi(P,Q) is the L1-norm of the infimum P ^ Q. This is related to the affinity rho = rho(P,Q) by the inequalities pi^2 <= rho^2 <= 1 - (1-pi)^2 = pi(2 - pi)." => pi >= 1 - sqrt(1 - rho^2) (tighter floor, first-hand) and pi <= rho. (1/2)rho^2 not written but follows from rho^2 <= pi(2-pi) <= 2 pi.
    - p. 38: H^2(P,Q) = 1/2 int |sqrt dP - sqrt dQ|^2 = 1 - rho(P,Q), rho = int (dP dQ)^(1/2), "the affinity".
    - Products: iid only (Lemma 1 proof, rho^n(P,Q); Lemma 3 submultiplicativity rho_{m+n} <= rho_m rho_n for hulls).
  - No text addressed to an AI assistant in either. JSTOR footer line only.
- Next: Tsybakov ch. 2 (text layer, then page images of Lemma 2.3 and Theorem 2.2).
- Step 5. Tsybakov (cdd15597-b13794.pdf): title page = A. B. Tsybakov, Introduction to Nonparametric Estimation, Springer Series in Statistics, (c) 2009, ISBN 978-0-387-79051-0, e-ISBN 978-0-387-79052-7, "DOI 10.1007/978-0-387-79052-7" printed (file name b13794 = the other DOI form). PDF page = book page + 11. Read text layer of 2.2-2.4.2 and page images of book pp. 83-91 (pdf 94-102); the text layer drops the integral and not-equal signs, so quotes are from the page images.
  - Def 2.3 p. 83: H(P,Q) = (int (sqrt p - sqrt q)^2 dnu)^(1/2); (ii) 0 <= H^2 <= 2; (iii) H^2 = 2(1 - int sqrt(pq) dnu); (iv) product measures P = (x)_{i=1..n} P_i, Q = (x) Q_i: H^2(P,Q) = 2(1 - prod_{i=1..n}(1 - H^2(P_i,Q_i)/2)). Non-identical factors, first-hand.
  - Def 2.4 p. 83: V(P,Q) = sup_A |P(A) - Q(A)|. Lemma 2.1 (Scheffe) p. 84: V = 1/2 int|p-q| = 1 - int min(dP,dQ).
  - Lemma 2.3 (Le Cam's inequalities) p. 86: (2.16) int min(dP,dQ) >= 1/2 (int sqrt(dPdQ))^2 = 1/2 (1 - H^2/2)^2; (2.17) 1/2 H^2 <= V <= H sqrt(1 - H^2/4). Proof p. 87 (2.18): (int sqrt pq)^2 <= int min * int max = int min [2 - int min] -- the record's own Cauchy-Schwarz step.
  - Theorem 2.2 p. 90: (i) V <= alpha < 1 => p_e,1 >= (1-alpha)/2; (ii) H^2 <= alpha < 2 => p_e,1 >= 1/2 (1 - sqrt(alpha(1 - alpha/4))); (iii) Kullback/chi2. p_e,1 = inf_psi max_j P_j(psi != j) (p. 80, 2.10). Proof (2.28) pp. 90-91: p_e,1 >= 1/2 inf_psi (P0(psi != 0) + P1(psi != 1)) = 1/2 (P0(psi* != 0) + P1(psi* != 1)) = (1 - V)/2, psi* the maximum likelihood test: equality for the best rule, first-hand.
  - With H^2 = 2(1 - rho): alpha(1 - alpha/4) = 1 - rho^2, so (ii) is p_e,1 >= 1/2 (1 - sqrt(1 - rho^2)): the tighter floor is Tsybakov's Hellinger version.
  - Notes 2.8 p. 131: "Le Cam's (1973) paper dealing mainly with parametric problems introduced important tools such as the inequalities of Lemma 2.3 and the Hellinger/total variation versions of the bounds based on two hypotheses (parts (i) and (ii) of Theorem 2.2)."
  - The word "affinity": to grep. Composite: to check section 2.7.4 (fuzzy hypotheses).
- Step 6. Yu p. 431 re-read at 200 dpi (crops/, scratch): the display reads "||u^n - f_tau^n||_1 <= 2H^2(u^n, f_tau^n) = 2(1 - (1 - 2^-1 H^2(u, f_tau))^n)". As printed this is not a valid general inequality (with Yu's H^2 = 2 - 2 rho it would give ||P ^ Q|| >= rho, the reverse of Le Cam's pi <= rho); the correct ||.||_1 <= 2H gives the same rates. Nothing in the record rests on it. Flag in report.
- Step 7. Tsybakov 2.7.4 (pp. 125-128, pdf 136-139), page images: two "fuzzy hypotheses" mu0, mu1 = priors; "posterior" measures IP_j(S) = int P_theta(S) mu_j(dtheta); (2.98) sup_theta P_theta(...) >= max{int ... mu0, int ... mu1}; Theorem 2.15 (i) V(IP1, IP0) <= alpha => bound (1 - alpha - beta0 - beta1)/2; (ii) Hellinger version (1 - sqrt(alpha(1 - alpha/4)))/2 - (beta0+beta1)/2. "If mu0 and mu1 are Dirac measures, we are back to the case of two simple hypotheses". This is the composite/mixture step in Tsybakov: sup over a set >= average under any prior on it. No "affinity", "Bhattacharyya" or "convex hull" wording anywhere in the book (grep of text layer).
- Step 8. docs/references.bib: no key or DOI for Tsybakov, Le Cam 1973 or Yu 1997 present (grep tsybakov, lecam, le cam, b13794, 978-0-387-79052, aos/1193342380, 978-1-4612-1880-7_29: no hits).
- Next: Crossref + OpenAlex metadata; then write report.md and final_entries.bib.
- Step 9. Crossref and OpenAlex records read by DOI with experiments/read_public_page.py into pages/ (Le Cam W2004060143; Yu chapter W1538452572; Festschrift book W2496316373, editors Pollard, Torgersen, Yang; Tsybakov W1511694993, Crossref 2009 / OpenAlex 2008). 10.1007/978-0-387-79052-7 answers 404 at both. link.springer.com/book/10.1007/b13794 refused by robots, left unread.
- Step 10. report.md written (sections 1-6) and final_entries.bib (lecam1973convergence, yu1997assouad, tsybakov2009introduction). DONE. text/ and crops/ are derived from the owner's files: delete, do not file.
