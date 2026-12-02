# Fable pass: Schwarz 1978 in the original, the review status of Grünwald's chapters, and PMC1470914

2 December 2026. Research pass on Fable (no fallback occurred). Read-only on the repository; nothing was edited,
committed or pushed. Everything written is in this folder: `pages/` (saved sources with address, time and SHA-256),
the progress log `schwarz_grunwald.progress.md`, this report. It follows up three gaps of
`../fable_link_price_2026-12-02/link_price_2026-12-02.md` ("the price report").

No number here is a measurement on any graph; this pass read sources only.

## 0. Short answers

1. **Schwarz 1978.** The owner's PDF is the published article (a scan of *The Annals of Statistics* 6(2):461-464).
   The original confirms every statement the price report makes about it through Kass and Raftery, Drton and Plummer,
   and Volinsky and Raftery: the criterion, that it is the leading terms of a Bayesian expansion, and that what is
   dropped is a remainder that stays bounded and does not vanish. No number, table entry or question of the price
   report changes. Three wordings should change (section 1.4): (a) section 0 item 1 says "both [derivations] state
   conditions" and lists four; Schwarz states none of those four by name, his stated assumptions are different and
   narrower (independent identically distributed observations, an exponential family, linear submodels, a prior
   density bounded above and away from zero); (b) the last row of the table in 1.4 and option A's "all link sets
   equally likely a priori" are not Schwarz's assumption: he allows any prior probabilities over the models and
   drops them with the remainder; (c) the head of 9.158 is outside the case Schwarz proved, which is an addition to
   section 2, not a correction.
2. **Grünwald's chapters.** The volume was edited by Peter D. Grünwald, In Jae Myung and Mark A. Pitt; Grünwald is
   the first-named editor of the book his two chapters open. No source this pass could read states how the chapters
   were reviewed. What is stated is editorial selection ("Collections of papers chosen and edited by the organizers
   of specific workshops", the series' own page) and that Myung, Pitt, de Rooij and Roos "read a preliminary version
   of this chapter" (the chapter's acknowledgments). The volume's preface and series foreword, where a review process
   would be stated, are on hosts that refused the reader. So external refereeing is neither shown nor excluded.
3. **PMC1470914.** Europe PMC answered HTTP 500 again (the third time on 2 December 2026); the PubMed connector again
   returned no full text. Nothing in the price report changes; it still does not rely on the paper.

## 1. Schwarz 1978

### 1.1 What the PDF is

`/root/.claude/uploads/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/ca630e5b-Download.pdf`, 336,130 bytes, 4 pages, SHA-256
`f9c38022b31af7c44920ebe7d87c0f524fa99a07f5e03fee7597c311df9cfae2`. PDF 1.3, creator "page2pdf", producer "PDFlib
3.02 (SunOS 5.6)", created 20 January 2006. Read on Fable on 2 December 2026 as page images, all four pages.

It is **the published article**, as a scan: the first page carries the running head "The Annals of Statistics / 1978,
Vol. 6, No. 2, 461-464", the title "ESTIMATING THE DIMENSION OF A MODEL", "BY GIDEON SCHWARZ / Hebrew University",
"Received August 1976; revised February 1977", and the pages are numbered 461 to 464 with the journal's running heads.
A line added by the digitiser reads "Institute of Mathematical Statistics is collaborating with JSTOR to digitize,
preserve, and extend access to The Annals of Statistics." It is not a preprint, a reprint in a collection or a
retyped copy. The file does not say which site it was downloaded from. Its abstract matches Crossref's deposited
abstract word for word.

Licence: not established. Crossref's record carries no licence field and OpenAlex gives `license: null` with
`oa_status: bronze` (free to read at the publisher, no stated licence). The file was not copied anywhere; quotations
below are short and attributed.

No text addressed to an AI assistant is in the PDF.

### 1.2 The original's lines

Quotations are as printed, including the original's misprints, which are marked.

**The criterion (p. 461).**

> "We shall arrive at the following procedure: *Choose the model for which log M_j(X_1, ..., X_n) − ½ k_j log n is
> largest.*"

where (same page) "M_j(X_1, ..., X_n)" is the likelihood maximised within model j and "k_j is the dimension of the
model".

**What it is claimed to be (abstract, p. 461).**

> "The problem of selecting one of a number of models of different dimensions is treated by finding its Bayes
> solution, and evaluating the leading terms of its asymptotic expansion. These terms are a valid large-sample
> criterion beyond the Bayesian context, since they do not depend on the a priori distribution."

**The case it is proved for (pp. 461-462).**

> "The validity of this procedure as a large-sample version of Bayes procedures will be established here for the case
> of independent, identically distributed observations, and linear models."

**The family of distributions and the models (p. 462).**

> "We therefore assume that observations come from a Koopman-Darmois family, i.e., relative to some fixed measure on
> the sample space they possess a density of the form f(x, θ) = exp(θ · y(x) − b(θ)), where θ ranges over the natural
> parameter space Θ, a convex subset of the K-dimensional Euclidean space, and y is the sufficient K-dimensional
> statistic. The competing models are given by sets of the form m_j ∩ Θ, where each m_j is a k_j-dimensional linear
> submanifold of K-dimensional space."

(A Koopman-Darmois family is an exponential family in its natural parametrisation; "linear models" in the sentence
before means these linear submanifolds.)

**The priors (p. 462).**

> "Fitting the asymptotic nature of the result, the a priori distribution need not be known exactly. It suffices to
> assume that it is of the form Σ α_j μ_j, where α_j is the a priori probability of the jth model being the true one,
> and μ_j, the conditional a priori distribution of θ given the jth model, has a k_j-dimensional density that is
> bounded and locally bounded away form [sic] zero throughout m_j ∩ Θ."

**The loss (p. 462).** "Finally, we assume a fixed penalty for guessing the wrong model. [...] Under this assumption,
the Bayes solution consists of selecting the model that is a posteriori most probable. Via Bayes' formula that is
equivalent to choosing the j that maximizes S(Y, n, j) = log ∫ α_j exp((Y ∘ θ − b(θ))n) dμ_j(θ), where the integral
extends over m_j ∩ Θ, and Y is the averaged y-statistic (1/n) Σ y(X_i)."

**The result, and what is dropped (p. 462).**

> "PROPOSITION. *For fixed Y and j, as n tends to ∞, S(Y, n, j) = n sup (Y ∘ θ − b(θ)) − ½ k_j log n + R where the
> remainder R = R(Y, n, j) is bounded in n for fixed Y and j.*"

**The dropped remainder written out in the one case where it is exact (Lemma 1, pp. 462-463).** When the exponent is
exactly quadratic, "Y ∘ θ − b(θ) = A − λ||θ − θ_0||²", and "μ_j is Lebesgue measure on m_j":

> "Explicit evaluation of the integral yields α_j (π/nλ)^(k_j/2) e^(nA) [...] Therefore S(Y, n, j) = nA − ½ k_j log
> (nλ/π) + log α_j establishes the proposition for this case, with R = ½ k_j log (π/λ) + log α_j."

**Where regularity enters (proof of Lemma 3, p. 463).**

> "As is well known, the matrix of second-order derivatives of b(θ) is the covariance matrix of y, and hence positive
> definite. Therefore Y ∘ θ − b(θ) is strictly convex [as printed; the function is concave], and is easily seen to
> attain its maximum. Let θ_0 be the point where the maximum A is attained. The Taylor expansion of Y ∘ θ − b(θ)
> around θ_0 now yields the stated inequalities for some neighborhood of θ_0".

and (p. 463) "The proposition is now proved by combining the lemmas, and the assumption of local boundedness of the
density function of μ_j on m_j ∩ Θ."

**Schwarz's only remark at finite n (p. 463).**

> "Quantitatively, since our procedure differs from Akaike's only in that the dimension is multiplied by ½ log n, our
> procedure leans more than Akaike's towards lower-dimensional models (when there are 8 or more observations)."

(½ ln n exceeds 1 from n = 8, since e² is about 7.4; so the logarithm is natural, as the price report's nats assume.)

**What the original does not contain.** The words "Laplace", "Fisher information", "boundary", "regular" and
"sample size" do not occur. There is no statement of how large n must be, no discussion of which count n is, no
example, and no simulation. The references are four: Akaike 1974, Schwarz 1969, Schwarz 1971, Tong 1975 (p. 464).

### 1.3 The restatements against the original

| Statement in the price report, section 1.2 | Original | Verdict |
|---|---|---|
| Kass and Raftery: "S = log pr(D \| θ̂₁, H₁) − log pr(D \| θ̂₂, H₂) − (1/2)(d₁ − d₂) log(n)" | p. 461: choose the largest "log M_j(X_1, ..., X_n) − ½ k_j log n" | Right. Theirs is the difference of Schwarz's quantity for two models |
| Kass and Raftery: "the relative error of exp(S) in approximating B₁₂ is generally O(1). Thus even for very large samples, it does not produce the correct value" | p. 462: the remainder R "is bounded in n"; Lemma 1: R = ½ k_j log(π/λ) + log α_j, which does not shrink with n | Right. Schwarz's own Lemma 1 shows a remainder that is constant in n |
| Kass and Raftery: the marginal likelihood by Laplace's method, (2π)^(d/2) \|Σ̂\|^(1/2) pr(D \| θ̂) π(θ̂) | Lemma 1: α_j (π/nλ)^(k_j/2) e^(nA), with Lebesgue measure for μ_j | Right in substance. With exponent n(A − λ\|\|θ − θ_0\|\|²) the information is 2nλ in each coordinate, so (2π)^(k/2) \|Σ̂\|^(1/2) = (π/nλ)^(k/2): the same integral. Schwarz does not name Laplace; his route is quadratic bounds (Lemma 3) around the maximum and a lemma (Lemma 2) that the rest of the integral does not matter |
| Drton and Plummer: "under suitable technical conditions [...] − (d_i/2) log(n) + O_p(1)", via "a Gaussian integral [...] depends on n via the multiplicative factor n^(−d_i/2)" | Proposition and Lemma 1, as above | Right on the term and the mechanism. **Differs in form**: Schwarz's remainder is "bounded in n for fixed Y and j", a statement at a fixed value of the averaged statistic, not a bound in probability under a data-generating distribution; and his "technical conditions" are the specific ones quoted in 1.2, not general regularity. Drton and Plummer's is the later, more general statement |
| Volinsky and Raftery: BIC "ignores terms of constant order" | abstract: "evaluating the leading terms of its asymptotic expansion"; R bounded | Right |
| Volinsky and Raftery: the constant vanishes only for the unit-information prior | Not in Schwarz | A later result (they attribute it to Kass and Wasserman 1995). Nothing in the original contradicts it |
| The report's own Laplace form, price(θ) = (1/2) ln(J / 2π) − ln π(θ̂) | Lemma 1: ½ k_j log(nλ/π) − log α_j, with prior density 1 | Right for the parameter: (1/2) ln(J/2π) with J = 2nλ is (1/2) ln(nλ/π). **The original has one more dropped term, − log α_j, the prior probability of the model**, which the report's one-parameter form leaves out (it is the term the report then discusses separately in 2.4) |
| "So the two derivations agree on the term and on what is dropped" | as above | Right |
| Section 5: "Schwarz's criterion drops them by construction" | abstract and Proposition | Right |
| Section 6: Schwarz 1978 "listed as open access" | OpenAlex: `oa_status: bronze`, `license: null` | Right as far as it goes; no licence is stated |

### 1.4 What changes in the price report

**Nothing numerical, and no question to the owner.** The computations of section 3 do not depend on Schwarz, and
questions Q1 to Q10 stand as written. Q11(c) is answered: the row can cite Schwarz 1978 as read.

**Section 0, item 1.** It reads: "Both derivations drop a constant that does not grow with P, and both state
conditions: the estimate lies inside the parameter space and not on its boundary, the Fisher information is
invertible, the number of parameters is small beside P, and P counts the observations that actually inform the
parameter". The first half is confirmed. The second half is not what Schwarz states. Read against the original:

- *Not on the boundary.* Schwarz does not mention the boundary. His proof takes the maximum as attained at a point
  θ_0 and expands "for some neighborhood of θ_0"; that the argument needs θ_0 to have such a neighbourhood inside
  m_j ∩ Θ is this pass's reading of the proof, not a sentence of his. The condition is stated by Grünwald and Roos and
  by Kass and Raftery, as the table in 1.4 of the price report already attributes it.
- *Invertible Fisher information.* In Schwarz it is not an assumption but a property of the family he assumes: the
  second derivative of b "is the covariance matrix of y, and hence positive definite" (p. 463).
- *Few parameters beside n.* Schwarz states the result "for fixed Y and j" as n tends to infinity, so the dimension
  and the list of models are fixed; he gives no ratio and no finite-n guidance beyond "8 or more observations", which
  concerns when his penalty exceeds Akaike's and not when the approximation is good.
- *Which n.* The question does not arise in Schwarz: n is the number of "independent, identically distributed
  observations", each entering the averaged statistic Y equally. It arises only outside his case, which is where
  Raftery and Volinsky and Raftery raise it.

A wording that the original supports: "Both derivations drop a remainder that does not grow with P. Schwarz proves his
for independent identically distributed observations from an exponential family, with models that are linear
subspaces of the natural parameter and priors whose density is bounded above and away from zero; the conditions under
which later authors extend it are: [the four], each stated by the source named in 1.4."

**Section 1.2, first line.** "Schwarz 1978 was not read (section 6)" is superseded, with section 6's "Not read" entry
and the sentence of section 0 beginning "the largest gap". Rissanen 1978 is still unread.

**Section 1.4, the table.** Rows the original supplies, which the table lacks:

| Condition | Stated by |
|---|---|
| Observations are independent and identically distributed | Schwarz 1978, pp. 461-462 |
| The distributions form an exponential family and each model is a linear subspace of its natural parameter | Schwarz 1978, p. 462 |
| Within each model the prior has a density bounded above and locally bounded away from zero | Schwarz 1978, p. 462 |
| The remainder is bounded for a fixed model and a fixed value of the averaged statistic | Schwarz 1978, p. 462 (Proposition) |

and the last row, "Every candidate model has equal prior probability | Luo and Chen 2013", should not be read as a
condition of Schwarz's derivation. **Schwarz does not assume equal prior probabilities**: α_j is "the a priori
probability of the jth model being the true one", unrestricted, and log α_j goes into the bounded remainder (Lemma
1), which is what the abstract means by "they do not depend on the a priori distribution". Luo and Chen describe what
the criterion does when used: with the model prior dropped it acts as if the models were equally probable. The two
are consistent, and the difference matters for 2.4: dropping log α_j is harmless in Schwarz's setting because the
list of models is fixed, so the term is bounded; it stops being harmless when the number of candidate models grows,
which is Luo and Chen's setting and the head's. A more exact row: "The prior over models is dropped as bounded
(Schwarz 1978, pp. 462-463), which presumes a fixed list of models; in use this equals equal prior probabilities (Luo
and Chen 2013)". The same correction applies to the entry for option A in the second table of section 3 ("all link
sets equally likely a priori"): "any prior over link sets dropped as not growing with P".

**Section 2.** No finding changes. Two additions the original supports, both strengthening what is there:

- *2.2 (the dropped constant).* Schwarz's Lemma 1 displays the constant: ½ k_j log(π/λ) + log α_j. Per parameter and
  with prior density 1 that is ½ ln(π/λ) = −½ ln(J_1/2π), J_1 = 2λ being the information in one observation; it is
  zero only when J_1 = 2π. This is the report's "(1/2) ln P is what is left when J is replaced by P times a
  per-observation information of 1 and the rest is dropped", read off the original (the arithmetic is this pass's).
- *2.3 and 2.5 (inference).* The head of 9.158 is outside the case Schwarz proved on each of his stated assumptions:
  its rows are not identically distributed (a perturbation reaches different modules), a noisy-OR with gated links is
  not an exponential family whose submodels are linear subspaces of the natural parameter, and the list of candidate
  link sets is not fixed. That does not show the (1/2) log P term is wrong for the head; it shows that Schwarz 1978
  itself is no authority for it there, and that the authority is the later general statements with their conditions,
  which is how the price report already argues. This is this pass's inference from the definitions, not a quotation.

**Section 5** ("Whether the O(1) terms matter"): unchanged; one could add that Schwarz makes no claim about small n
at all, the criterion being offered as "a valid large-sample criterion".

### 1.5 Proposed entry for `docs/references.bib` (not added)

Not in PubMed (a statistics journal outside MEDLINE), so under the rule of 24 November 2026 the fields are Crossref's,
confirmed against OpenAlex. Crossref (`pages/225aac8cc952a846.txt`, read 2 December 2026): author Gideon Schwarz;
title "Estimating the Dimension of a Model"; container "The Annals of Statistics"; volume 6; issue 2; page 461-464;
published 1 March 1978; publisher Institute of Mathematical Statistics; ISSN 0090-5364. OpenAlex W2146855196
(`pages/37368440835fa8b6.txt`): the same title, author, volume, issue, first and last page and date. Both agree with
the article's own running head.

```
@article{schwarz1978estimating,
  author  = {Schwarz, Gideon},
  title   = {Estimating the Dimension of a Model},
  journal = {The Annals of Statistics},
  year    = {1978},
  volume  = {6},
  number  = {2},
  pages   = {461--464},
  doi     = {10.1214/aos/1176344136},
  note    = {Not in PubMed; fields from Crossref, confirmed against OpenAlex (W2146855196), read 2 December 2026. Peer-reviewed journal ("Received August 1976; revised February 1977", p. 461). Full text read on Fable on 2 December 2026, all four pages, as a scan of the published article that the owner supplied on 2 December 2026 after Project Euclid answered the reader with a check that the visitor is human (SHA-256 f9c38022b31af7c44920ebe7d87c0f524fa99a07f5e03fee7597c311df9cfae2; not kept in the repository, its licence not being established: Crossref gives none and OpenAlex gives licence null, oa_status bronze). The criterion is on p. 461, the assumptions (independent identically distributed observations, an exponential family, linear submodels, priors with a density bounded above and away from zero) and the proposition with its bounded remainder on p. 462}
}
```

The title's capitalisation is Crossref's; the article prints it in capitals throughout.

## 2. Is Grünwald's tutorial chapter peer reviewed?

### 2.1 Who edited the volume

- Crossref, the publisher's deposit for the book, DOI 10.7551/mitpress/1114.001.0001 (`pages/a1c3a755e0f7a1b6.txt`,
  read 2 December 2026): type "edited-book", title "Advances in Minimum Description Length", subtitle "Theory and
  Applications", publisher "The MIT Press", published in print 25 February 2005, editors "Peter D. Grünwald", "Jay
  Injae Myung", "Mark A. Pitt"; "Bradford Books imprint".
- The repository of the Centrum Wiskunde & Informatica, Grünwald's institute (`pages/d23faf77c880ffcf.html`,
  https://ir.cwi.nl/pub/16393/): "Publisher MIT Press / Editor P.D. Grünwald (Peter), I.J. Myung, M.A. Pitt / ISBN
  978-0-262-07262-5"; and for the tutorial (`pages/0014c4ebfbef1388.html`, https://ir.cwi.nl/pub/16410/): "Book
  Chapter [...] Editor P.D. Grünwald (Peter), I.J. Myung, M.A. Pitt / Note Chapters 1 and 2".
- The NeurIPS Foundation's page for the book series (`pages/a7c6b73cd73446d7.html`,
  https://neurips.cc/Publications/WorkshopSeries): "Advances in Minimum Description Length: Theory and Applications,
  Peter D. Grünwald, In Jae Myung, and Mark A. Pitt, eds., 2005".
- Grünwald's own publication page (`pages/43aff67f13af3f26.html`): "P.D. Grünwald, I.J. Myung, M. Pitt (editors).
  Advances in Minimum Description Length: Theory and Applications. MIT Press, 2005." and "P. Grünwald. A Tutorial
  Introduction to the Minimum Description Length Principle. Chapters 1 and 2 of Advances in Minimum Description
  Length: Theory and Applications (edited by P. Grünwald, I.J. Myung, M.A. Pitt), MIT Press, April 2005."

So **Grünwald is one of the three editors, named first, of the volume that his two chapters open.** In the book
(Crossref's chapter list by ISBN, `pages/7f293ac91b4b8ab0.txt`) the tutorial is chapter 1, "Introducing the Minimum
Description Length Principle", pp. 3-22 (DOI 10.7551/mitpress/1114.003.0004) and chapter 2, "Minimum Description
Length Tutorial", pp. 23-80 (DOI 10.7551/mitpress/1114.003.0005), both by Grünwald alone. The volume is in MIT
Press's Neural Information Processing series; its front matter holds a "Series Foreword" (pp. vii-viii, by Jordan,
Solla and Sejnowski) and a "Preface" (pp. ix-x). A later chapter is by Su, Myung and Pitt, so all three editors are
also authors in it.

### 2.2 What is stated about review

**Nothing this pass could read states how the chapters were reviewed.** The statements found, each short of that:

1. *How volumes of the series are made* (the NeurIPS Foundation's series page, as it reads on 2 December 2026, which
   lists this volume): "The Series Editors, in consultation with workshop organizers and members of the NIPS
   Foundation Board, select specific workshop topics on the basis of scientific excellence, intellectual breadth, and
   technical impact. Collections of papers chosen and edited by the organizers of specific workshops are built around
   pedagogical introductory chapters". This states selection of the topic by the series editors and selection and
   editing of the papers by the volume's organisers. It does not mention referees. It is the series' present
   description, not a statement dated 2005.
2. *Who read the chapter before publication* (the chapter's own acknowledgments, in arXiv math/0406077v1, the earlier
   pass's `text/grunwald2004_tutorial.txt`): "The author would like to thank Jay Myung, Mark Pitt, Steven de Rooij
   and Teemu Roos, who read a preliminary version of this chapter and suggested several improvements." Myung and Pitt
   are the two co-editors. This is reading by named colleagues, which the author thanks them for; it is not a
   statement of refereeing, and no anonymous or external reviewer is mentioned.
3. *The publisher in general* (MIT's faculty governance page for the MIT Press Editorial Board, as it reads on 2
   December 2026, `pages/c647b57e28cbc908.html`): "The Editorial Board reviews publishing proposals as appropriate,
   provides guidance to the Press Acquisitions department". This is about proposals for books, today, and says
   nothing of this volume, of 2005 or of chapters.

**Where a statement would be, and why it was not read.** The volume's Preface (DOI 10.7551/mitpress/1114.003.0002)
and Series Foreword (DOI 10.7551/mitpress/1114.003.0001), and MIT Press's own peer review policy statement. All are
on MIT Press hosts, which refused the reader: `direct.mit.edu` (HTTP 403), `mitpress.mit.edu` (HTTP 403, for the
book's page, and again for the policy statement, which `mitp-web.mit.edu/peer-review` redirects to). Those are
refusals and were not worked around. Other routes tried: the Max Planck e-book record (HTTP 403, a refusal); OAPEN's
and OASPA's pages on MIT Press (robots files disallow them, refusals); the 1997 announcement of the series on the
connectionists mailing list at `mailman.srv.cs.cmu.edu` (the reader's connection was reset and the fetch tool got
HTTP 503: transient, not a refusal, to be repeated); the Internet Archive holds only a lending copy
(`isbn_0262072629`), which needs a login; four web searches found no quotation of the preface and no published
review of the book that describes its refereeing.

### 2.3 What that amounts to

This is the evidence for the owner's "why wouldn't it?"; the ruling is the owner's.

- The general case for an edited academic book is not what is in doubt here, and nothing found says that MIT Press
  published the volume without review.
- The particular case has one feature a typical chapter lacks: **the author is an editor of the volume**, so the
  selection and editing that the series page describes were, for these two chapters, done by the author and his two
  co-editors, and the only pre-publication readers the chapter names are those two co-editors and two others. Review
  independent of the author is therefore not shown by anything read. It is not excluded either: a university press
  commonly sends a whole manuscript to outside readers, and the preface may say so. This pass did not read it and
  does not infer it.
- So under the rule of 27 October 2026 the chapter's status is **unverified, not failed**. The price report's present
  handling already fits that: every point taken from the tutorial is also in Grünwald and Roos 2019, a peer-reviewed
  journal article, "except the worked 1/sqrt(n) precision passage and the 'MDL and BIC' history". The 18-month
  allowance for a recent work does not apply to a 2005 chapter.
- What would settle it: the two pages of the Preface. For the owner to open:
  https://doi.org/10.7551/mitpress/1114.003.0002 (Preface) and https://doi.org/10.7551/mitpress/1114.003.0001
  (Series Foreword); the book's page at MIT Press is said by a search result to offer the preface as a sample.

## 3. Europe PMC full text of PMC1470914 (Bogdan, Ghosh and Doerge 2004)

`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1470914/fullTextXML`, requested once through
`experiments/read_public_page.py` at 2026-12-02T16:11:19Z: **HTTP 500 again** (287 bytes of HTML, reported by the
reader as transient, not a refusal). With the earlier pass's two, that is three server errors on 2 December 2026.

Second source, the permitted PubMed connector full-text tool, tried once: according to PubMed, "PMC sent no full text
for PMC1470914 [...] Some publishers do not let PMC give out their full text as XML"; only the abstract came back
(PMID 15238547, [doi 10.1534/genetics.103.021683](https://doi.org/10.1534/genetics.103.021683)). The earlier pass
recorded Europe PMC's `isOpenAccess N` for the record, and Europe PMC's full-text service serves its open-access
subset, so the 500 may be how the service answers for an article outside it rather than a passing fault; that is a
guess this pass could not test, and the status code remains a transient one under the reader's rules.

**Effect on the price report: none.** The report says of the paper "Not relied on", and that stays true: its modified
BIC is mentioned only through Luo and Chen's restatement of the extended BIC. The paper remains unread beyond its
abstract. For the owner to open if wanted: https://doi.org/10.1534/genetics.103.021683 or
https://pmc.ncbi.nlm.nih.gov/articles/PMC1470914/ (the PMC page itself was not requested by this pass).

## 4. Sources and requests

Read and saved in `pages/` (each with a `.json` beside it holding address, time and SHA-256):

| Source | File | Used for |
|---|---|---|
| Crossref, 10.1214/aos/1176344136 | `225aac8cc952a846.txt` | Schwarz entry fields |
| OpenAlex, the same DOI (W2146855196) | `37368440835fa8b6.txt` | confirmation; licence null |
| Crossref, 10.7551/mitpress/1114.001.0001 | `a1c3a755e0f7a1b6.txt` | the volume's editors |
| Crossref, 10.7551/mitpress/1114.003.0005 | `22fcf511ec917009.txt` | chapter 2 |
| Crossref, works by ISBN 9780262274463 | `7f293ac91b4b8ab0.txt` | chapter list, front matter |
| CWI repository, pub/16393 and pub/16410 | `d23faf77c880ffcf.html`, `0014c4ebfbef1388.html` | editors; "Chapters 1 and 2" |
| Grünwald's publication page (homepages.cwi.nl) | `43aff67f13af3f26.html` | editors, chapters |
| NeurIPS Foundation, Publications/WorkshopSeries | `a7c6b73cd73446d7.html` | the series' description |
| MIT faculty governance, MIT Press Editorial Board | `c647b57e28cbc908.html` | the board's stated role |
| Internet Archive search API | `0d6641f2657fe82f.txt` | a lending copy exists |

Read, not saved here: the owner's PDF (in the uploads folder, by its hash); the earlier pass's text of arXiv
math/0406077v1.

Refusals (recorded, not worked around): `direct.mit.edu` 403; `mitpress.mit.edu` 403 (twice, one by redirect from
`mitp-web.mit.edu`); `ebooks.mpdl.mpg.de` 403; `www.oapen.org` and `oaspa.org` by their robots files.
Transient failures (to be repeated, not findings): Europe PMC full text, HTTP 500; `mailman.srv.cs.cmu.edu`,
connection reset on its robots file (two addresses) and HTTP 503 to the fetch tool.
No permission request was made, so none went unanswered. Nothing of the owner's went into any request (the PDF was
read locally and its hash appears only in this folder). No text addressed to an AI assistant was met in any source.
The model stayed on Fable throughout.

## Added on filing (2 December 2026, by the session that committed this record)

- Filed as `docs/records/2026-12/schwarz_grunwald_2026-12-02.md` with its progress log beside it. `pages/` is not filed;
  it is kept on the machine under `data/raw/public_pages/fable_2026-12-02/`, which git does not track.
- The proposed entry is `schwarz1978estimating` in `docs/references.bib` (commit 1f3f1c0). The `docs/references.bib`
  change this report saw in the working tree was the session's addition of the six entries of the price report.
- On Grünwald's chapters the owner answered "i can't open the preface. leave as-is w/ Grunwald and Roos 2019",
  recorded in decision 9.160.
