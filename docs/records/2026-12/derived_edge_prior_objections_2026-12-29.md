# Ways to answer the four objections to the derived edge prior (29 December 2026)

**What this is.** A literature pass the owner asked for on 29 December 2026: "can you please look for ways to address
your push back?" The push back is the session's four objections to the owner's proposed derivation of the edge tier
probabilities, recorded in row 9.204 of `docs/open_decisions.md` with the proposal itself and its scope ("for all":
every gated edge). This record reports what was read on each objection, what each source does and does not settle,
and one form of the owner's design that the sources support. It is a session's reading and recommendation, not a
ruling, and nothing here is built.

**How it was done.** In the session on Fable 5.2, on 29 December 2026. Twelve sources were read; the working log is
`derived_edge_prior_objections_2026-12-29.progress.md` beside this file, with each source's address, saved copy and
SHA-256. Section 8 says what was checked and what was not, and what is owed on Opus under the "Models" rules.

**No measurement in this record is taken on a graph.** The counts that decide how far the design reaches (how many
gated edges each attribute can be joined to, and how many labelled edges there are per attribute) need the v5 build,
which is not in this container. They are named in section 7 as the next step and are not estimated here.

## 1. The short answer

1. **Almost all records are positive, so a fit from disagreement has little to learn from.** The objection holds for
   a fit with no labels, and the sources say exactly why (section 2). Three published ways around it exist: measure
   each attribute's reliability on a reference set instead of fitting it, which is what the interaction-mapping field
   did for its assays; turn the systematic screens' silence into negative reports, which is legitimate only where the
   tested space is known; and fit on labelled edges where the repository has them, which needs a number of labelled
   edges that grows with the number of attributes.
2. **Summing strengths assumes independent records.** STRING's published answer is the one to copy: records that
   share a technology are joined into one source before they are scored, and only the joined sources are summed.
   Copying between databases is already removed here by counting distinct PubMed ids.
3. **No edge record carries an assay or a preparation.** Three sources can supply them by script, with different
   reach: the PSI-MI columns of IntAct's files (per interaction and paper), Europe PMC's annotations of a paper's
   methods section (per paper), and MeSH headings (per paper). The limit that stays is that the last two describe
   the paper, not the edge, and the repository has already seen that mislead once (section 4).
4. **The similarity penalty and the product of attributes do the same job.** Shown by a short derivation (section 5):
   with one factor per attribute value the penalty is always zero. The penalty earns its place only if each
   combination of attributes is also allowed its own deviation, and then it is the standard smoothness penalty on a
   graph, with the attribute space as the graph.

The session's position after the reading: the owner's design stands in its shape, and one of the session's doubts was
too strong. Moving the fit from sources to attributes is what the data-fusion literature recommends for sparse data
(section 2.4), which is the owner's argument. What the reading does not remove is that an attribute's reliability
needs either a reference measurement or labelled edges; agreement among positive records alone does not give it.

## 2. Objection 1: reliability cannot be fitted from records that almost all say yes

### 2.1 Why the objection holds for a fit without labels

Fu et al. 2020 give the closed form behind "three independent sources". A source's accuracy is recovered from "rates
of agreement between groups of three conditionally independent observed variables", by taking the three pairwise
agreement rates and choosing to "solve a system of three equations for the accuracies up to sign". Two conditions come
with it. The proportion of true items is an input: "We assume the distribution prior P (Ȳ ) is user-provided, but it
can also be estimated directly by using source votes". And the sign is not identified by the agreement rates, which is
the formal version of what decision 9.56 met when a source read as anti-informative. SLiMFast's own analysis of the
label-free case makes the matching assumption that sources "are not adversarial, i.e., A > 0.5".

Derivation, for this record. Let each of three sources either state an edge (+1) or say nothing (0), and never state
its absence. Among the edges where two of them both speak, they agree every time, so the observed agreement rate is 1
and the three equations a_i a_j = 1 give |a_i| = 1 for all three: every source is read as perfect. The data carry no
information on reliability until some source can say "no". This is the objection in one line, and it does not depend
on whether the voters are sources or attributes.

### 2.2 Way 1: measure the reliability on a reference set

The interaction-mapping field did not fit its assays' reliability; it measured it. Braun et al. 2009: the assays
"were benchmarked against positive and random reference sets (PRS and RRS) consisting of well documented human
interaction pairs and randomly chosen protein pairs, respectively." Each set has 92 pairs. The measured rates:

| Assay (as scored in the paper) | Positive reference pairs detected | Random reference pairs detected |
| --- | --- | --- |
| Yeast two-hybrid, standard screening implementation | "detects 16% of hsPRS-v1 pairs and no hsRRS-v1 pairs" | none |
| LUMIER | "detection of 36% of hsPRS-v1 pairs and four negative control hsRRS-v1 pairs" | four |
| MAPPIT | "The scoring conditions detected 33% of hsPRS-v1 pairs and two positive hsRRS-v1 pairs" | two |

A measured pair of rates is a likelihood ratio, which is the quantity row 9.91 already uses for the negative sources
("measured rather than fitted"). The session's arithmetic from the quoted rates, not the paper's: a LUMIER detection
multiplies the odds by about 0.36 / (4/92) = 8.3 and a MAPPIT detection by about 0.33 / (2/92) = 15; a two-hybrid
detection has no finite point estimate because no random pair scored. With 92 pairs in each set these ratios are
loose, and they should carry an interval if they are used.

The same papers measure the other direction. "A total of 55 out of the 92 (59%) hsPRS-v1 interactions were detected
by at least one of the tool-kit assays", so an assay's failure to detect a pair is weak evidence against it, which
agrees with the 0.975 row 9.91 gives a negative in HuRI. They also say what the random set is and is not: "Because
there is no available gold standard for non-interacting proteins and because randomly chosen protein pairs are
unlikely a priori to interact, our RRS serves as a negative control set."

Venkatesan et al. 2009 measure a class of evidence, not an assay, by retesting samples: "the precision of each of the
three datasets can be computed as: LC (Single, FL, Y2H), 25%; MDC-HI1 (Same, FL), 83%; and CCSB-HI1 (Same, FL), 79%".
LC is literature-curated pairs supported by a single publication and a two-hybrid experiment. The paper's abstract
draws the comparison: high-throughput two-hybrid interactions are "superior in precision to literature-curated
interactions supported by only a single publication". This bears on the hand-set tiers of
`configs/edge_prior_tiers.csv` (0.9 for a curated signalling edge), with three cautions: the measured class is binary
two-hybrid pairs, not signalling edges from pathway resources; the estimate rests on one retest assay; and the paper's
MAPPIT rates (assay sensitivity "17% and 21% respectively" for Y2H-CCSB and MAPPIT) differ from Braun's 33% for
MAPPIT, so the scoring threshold moves these numbers. A published reply disputing this estimate exists as far as the
session remembers (Salwinski et al. 2009); it was not read in this pass and nothing is asserted from it.

STRING is the precedent for doing this across every evidence type of a graph. von Mering et al. 2005: "The scores are
derived by benchmarking the performance of the predictions against a common reference set of trusted, true
associations."

**What this way does not cover.** The reference sets found are for binary protein interaction assays. No reference
measurement was found in this pass for the owner's own examples (fast-scan cyclic voltammetry, transfected cells), for
transcription edges or for enzyme regulation. Under "A failed source is not a finished search" that is not yet a
finding of absence: the benchmark papers of CollecTRI and DoRothEA for transcription edges are the second source to
try, and they were not read here.

### 2.3 Way 2: negative reports from sources whose tested space is known

Zhao et al. 2012 give a rule for turning positive-only claims into two-sided data. A source that reported other facts
about an entity and not this one gives a negative claim, "meaning source s did not assert fact f but asserted some
other facts associated with entity" e_f; and "For other sources that are not associated with entity" e_f "we do not
generate claims". Their reason: "two-sided source quality is needed to make the correct inferences".

For edges the rule is safe only where the tested space is known. A systematic screen tested a stated set of pairs, so
its silence on a tested pair is a report; row 9.91 already reads HuRI this way. A paper that reports one interaction
of a protein did not test that protein against every other, so applying the rule to the literature would manufacture
negatives from what nobody looked at. The session's recommendation is to generate negative reports only from screens
and from the curated absence sources of 9.91, and to treat every other silence as no report.

### 2.4 Way 3: fit on labelled edges, with the attributes as the unit

Rekatsinas et al. 2017 (SLiMFast) is the nearest published form of the owner's proposal. "SLiMFast estimates the
unknown accuracy of each data source via a logistic function model that is parameterized by the domain-specific
features K and an additional source-indicator feature for each source". The authors describe it as "the first data
fusion approach to combine cross-source conflicts with domain-specific features" (the saved text breaks "cross-source"
across a line). Three of its results bear on the proposal.

- **The owner's argument for attributes is supported.** One of the four datasets is of the same kind as the edge
  records: gene to phenotype associations from the literature, 2,750 sources (papers) for 3,052 observations, 1.11
  observations per source. "For extremely sparse datasets, like Genomics, SLiMFast can yield accuracy improvements of
  up to 25% since domain-specific features allow it to recover source correlations more effectively". A paper states
  too few edges for its own reliability to be learned, and its attributes are shared with many other papers.
- **The attribute weights carry over to sources never seen**: "We use the learned weights of domain-specific features
  to predict the accuracy of new sources". This is the owner's question of how reliable an assay or a preparation is
  in general.
- **The cost is counted in labelled items per attribute.** With L1 regularisation, "the error in the accuracy estimate
  is proportional to the square root of the number of predictive features, rather than the square root of the total
  number of features". Without labels the paper's own experiments are mixed: "For sufficient ground truth ERM
  outperforms EM, but when ground truth is limited (as expected in real applications) the best algorithm varies."

Two things in that paper cut against a direct transfer. Its Genomics set was built from disagreement: "we only
considered gene-phenotype associations that have conflicting observations from at least two sources", so it does not
show the method working on records that agree. And its sources report both values of a fact, which edge records do
not.

The labelled edges the repository has: the curated edge labels of decision 9.63 (b) as positives, the negative sources
of 9.91 and the 125 contested edges of 9.122 as negatives. Whether there are enough per attribute is the count
section 7 asks for.

## 3. Objection 2: summing strengths assumes the records are independent

Varma et al. 2019 state the problem: "Specifying how these weak supervision sources are correlated is essential to
correctly estimating their accuracies. In practice, weak supervision sources often have strongly correlated outputs
due to shared data sources or labeling strategies". Their method learns the dependence from the votes, which needs
many items on which the same voters all vote. Papers do not give that (1.11 observations per source in the comparable
dataset above); attribute classes might.

**The simpler published answer is to make the summed units independent by construction.** von Mering et al. 2005 sum
evidence types under independence, "in a naïve Bayesian fashion", and say why they may: "The assumption of
independence is valid here because datasets that are based on similar technologies (e.g. different yeast two-hybrid
datasets) have been joined previously and are benchmarked as a single information source." Applied to the owner's
design: the records of an edge are first grouped by method class, each class gives one strength, and the classes are
summed. Braun et al. 2009 measure why the grouping is needed and where it should stop. Within one technology,
"different implementations of the same technology can lead to different results"; across technologies the five assays
together still miss about 40% of the positive reference pairs, so the classes are neither copies of one another nor
fully independent.

**Within a class, a second record is worth less than the first.** Villaveces et al. 2015 (MIscore) is a published
weighted sum in which the publication count enters through a logarithm, so it saturates; its weights are set by hand
("Experimental evidences contribute more highly to the final score than evidences derived by predictive algorithms or
literature text-mining methods"), which makes it a precedent for the form and not for the numbers. The repository's
own rule, a square root capped at two records after Cusick et al. 2009 (`graph/edge_evidence.py`), has the same
shape. A derived replacement for the cap, from an elementary result: n records with a common pairwise correlation rho
carry the information of n / (1 + (n - 1) rho) independent ones, since the variance of their mean is
sigma^2 (1 + (n - 1) rho) / n. One number per method class replaces the cap and the exponent, and it is measurable
wherever two assays of a class were run on the same reference pairs. Venkatesan et al. 2009 report such an overlap
across two classes: "Of the hsPRS-v1 pairs 29% (27/92) were reported by at least one assay, and of these, 26% (7/27)
were detected by both assays".

**Copying.** Dong et al. 2009 detect copying from shared errors: "Sharing the same true value does not necessarily
imply sources being dependent; however, sharing the same false value is typically a rare event when the sources are
fully independent." They discount a copier's vote and do not drop it: "even if a source copies from another, it is
possible that it provides some of the values independently and it would be inappropriate to ignore these values".
SLiMFast notes the same extension ("we extend SLiMFast's model to capture pairwise correlations across copying data
sources"). For the edges this is mostly settled already, because the record that is counted is the distinct PubMed id
and not the database that repeats it. What it leaves is one paper counted under two ids and several papers from one
laboratory, neither of which the pass looked into.

## 4. Objection 3: no edge record carries an assay or a preparation

Checked in the repository on 29 December 2026: `graph/edge_evidence.py` reads family, kind, distinct PubMed ids,
stating resources, iCite species scores and IntAct absences; `docs/curated_presynaptic_receptors.csv` has
`species_evidence`, `pmid`, `doi` and `supporting_quote` and no assay or preparation column;
`scripts/fetch_raw_sources.sh` downloads IntAct's negative file only.

Three sources supply attributes by script.

- **IntAct's PSI-MI TAB files, per interaction and paper.** The format's columns include the "Interaction detection
  methods , taken from the corresponding PSI-MI controlled Vocabulary", the interaction type, the publication
  identifier, the participant identification method and the host organism, which has special values for in vitro and
  in vivo. This is the only one of the three that ties a method to an edge and not to a paper. Its limit is stated in
  the specification: for the host organism, "Cells and tissues cannot be described in this column." So it gives the
  assay class and not the cell line. It reaches only the edges whose pair and paper IntAct curated. The file of positive interactions was not
  fetched in this pass; the negative file the build downloads is under `ftp.ebi.ac.uk/pub/databases/intact/current/psimitab/`.
- **Europe PMC's annotations, per paper.** The annotations service lists the types "Experimental Methods", "Cell
  Line", "Cell", "Organ Tissue" and "Organisms" and can be restricted to a paper's "Methods" section. These were read
  through the fetch tool's summary of the service's description file, with no saved copy, and are to be confirmed
  before anything is built on them. The annotations are text-mined and exist only for papers whose full text Europe
  PMC holds.
- **MeSH headings, per paper**, from the PubMed record.

**The limit that stays.** An annotation of a paper says what the paper used somewhere, not what supports this edge.
The repository has a worked case of that failure, in the docstring of `graph/edge_evidence.py`:

> the ALX3 to INS paper carries "Humans" for the HeLa cells its deletion studies used, and iCite scores it human 0.07,
> while every experiment on the regulation is in mouse islets and MIN6 cells.

A paper-level assay or preparation attribute will make the same kind of
error at some rate, and under the proposal that error rate is itself unmeasured. For the hand-curated families the
honest route is a column: the curated presynaptic table has 91 rows, each with a supporting quote, which is where the
owner's examples (voltammetry, transfected cells) live.

## 5. Objection 4: the similarity penalty and the product of attributes

Derivation, for this record. Write a record's strength as the product of one factor per attribute value, as the
proposal says ("multiply the attributes for each source"): log strength = sum over attributes k of w_k[value of k].
Two records with the same values then have the same strength, and two that differ in one attribute differ by one
factor whatever their other attributes are. A penalty on the difference in strength between similar records, scaled
by their distance in attribute space, therefore constrains nothing: the product form already makes similar records
similar, and the penalty's minimum is reached by every choice of the factors.

The penalty does something only if a combination of attributes may deviate from the product: log strength = sum of
w_k + d[combination]. Then the penalty on d is the smoothness penalty on a graph, with the combinations as nodes and
the attribute distance as the edge weight. Li and Li 2008 give its standard form, a penalty that "encourages
smoothness of the coefficients on the network", "where the network is represented as a graph and its corresponding
Laplacian matrix" (abstract only held, as the entry `li2008network` in `docs/references.bib` says). Read this way the
two parts of the proposal have separate jobs and both stay: the product is what is estimated when data are thin, and
the penalised deviation lets a combination depart from it (an assay that is reliable in slices and unreliable in
transfected cells) only as far as the data for that combination insist.

Two things for the owner to weigh. The deviations are learned parameters, one per combination that occurs; the rule
"The owner's suggestions are read as specifying, not learning" does not bar them, since the proposal says "learns",
but the count belongs in the decision. And decision 9.197 closed a pooled prior over edge gates; this pools over the
reliabilities of evidence attributes, which is a different object, and the session reads 9.197 as not reaching it.
That reading is the session's, not a ruling.

## 6. The form the sources support

Kept from the owner's proposal: reliability belongs to attributes and not to sources, attributes multiply, the
records of an edge add, and the sum is turned into a probability.

1. Each record of an edge has attribute values (assay class, preparation, species, curation route).
2. A record's log likelihood ratio is the sum of one term per attribute value, plus a penalised deviation for its
   combination (section 5).
3. Records are grouped by method class. Within a class they count as n / (1 + (n - 1) rho) records; across classes
   the class totals add (section 3).
4. The edge's log odds are the family's base log odds plus that sum, and the gate's prior is its logistic. The base
   rate is an input (section 2.1) and has to come from a measured precision of the family, as Braun et al. did: "we
   used a Bayesian correction incorporating the prior probability that the interactions are" true.
5. Each attribute term is anchored on a reference-set measurement where one exists (section 2.2) and is moved by a
   fit only where labelled edges for that attribute exist (section 2.4). An attribute with neither keeps a stated
   default and is marked as not derived.

Step 5 is where this differs from the proposal as written, and it is the part the session would hold to: a term that
no measurement and no labelled edge constrains would be set by the regulariser and reported as if it had been derived.

## 7. What is owed before this can be ruled on

- **Counts on the v5 graph** (already owed in row 9.204): per attribute source of section 4, how many gated edges it
  reaches; per attribute value, how many labelled edges (positive and negative) carry it. These decide which terms of
  step 5 can be fitted at all.
- **The second source for reference measurements outside protein interactions** (section 2.2).
- **A saved copy of the Europe PMC annotation types** (section 4).

## 8. What was checked and what was not

- **Quotations.** Every quotation from the nine sources with a saved text (Braun, Venkatesan, Villaveces,
  Rekatsinas, Fu, Varma, Zhao, Dong and the PSI-MI TAB page) was checked word for word by a script against the saved
  text on 29 December 2026; all matched except that the saved SLiMFast text reads "crosssource" where a line break
  removed the hyphen. The three STRING quotations were checked by eye against the connector's answer, of which no
  copy was saved. The two Li and Li phrases are those already quoted in `docs/references.bib`. The Europe PMC type names have
  no saved copy to check against. The quotation from
  `graph/edge_evidence.py` is from the file at commit `ef2521b5`.
- **Peer review.** Braun, Venkatesan, Villaveces, von Mering and Li are journal articles. Rekatsinas (SIGMOD 2017), Fu
  (ICML 2020), Varma (ICML 2019), Zhao (PVLDB 2012) and Dong (PVLDB 2009) are conference or proceedings papers with
  programme-committee review. For Rekatsinas and Zhao the arXiv copy was read, and for Dong the first author's copy,
  not the version of record.
- **Owed on Opus** ("Models"): `docs/references.bib` entries for Braun 2009 (PMID 19060903), Venkatesan 2009 (PMID
  19060904), Rekatsinas 2017 (doi 10.1145/3035918.3035951), Fu 2020 (PMLR 119), Varma 2019 (PMLR 97), Zhao 2012 and
  Dong 2009; the doi of Dong 2009, on which two search results disagreed; and licence cells for the saved copies.
  `vonmering2005string`, `villaveces2015merging`, `cusick2009literaturecurated` and `li2008network` are already
  entries.
- **From memory and not read**: the reply to Venkatesan's precision estimate, and the CollecTRI and DoRothEA
  benchmarks. Nothing is asserted from them.
- **Arithmetic.** The likelihood ratios in section 2.2 and the effective-count formula in section 3 are the session's,
  written out where they appear.
- **No text addressed to an AI assistant** was met on any page read.

## 9. Sources

| Source | Where read | Used for |
| --- | --- | --- |
| Braun P et al. An experimentally derived confidence score for binary protein-protein interactions. Nat Methods 2009;6:91-97. PMID 19060903, doi 10.1038/nmeth.1281 | PMC2976677, PubMed connector | 2.2, 3, 6 |
| Venkatesan K et al. An empirical framework for binary interactome mapping. Nat Methods 2009;6:83-90. PMID 19060904, doi 10.1038/nmeth.1280 | PMC2872561, PubMed connector | 2.2, 3 |
| von Mering C et al. Nucleic Acids Res 2005;33:D433-D437. PMID 15608232, doi 10.1093/nar/gki005 | PMC539959, PubMed connector | 2.2, 3 |
| Villaveces JM et al. Database (Oxford) 2015;2015:bau131. PMID 25652942, doi 10.1093/database/bau131 | PMC4316181, PubMed connector | 3 |
| Rekatsinas T, Joglekar M, Garcia-Molina H, Parameswaran A, Ré C. SLiMFast: guaranteed results for data fusion and source reliability. SIGMOD 2017:1399-1414. doi 10.1145/3035918.3035951 | arXiv 1512.06474 v3, saved `5f281383933c4e28.pdf` | 2.1, 2.4, 3 |
| Fu DY, Chen MF, Sala F, Hooper SM, Fatahalian K, Ré C. Fast and three-rious: speeding up weak supervision with triplet methods. ICML 2020, PMLR 119:3280-3291 | proceedings PDF, saved `993a7c0b2ce097a8.pdf` | 2.1 |
| Varma P, Sala F, He A, Ratner A, Ré C. Learning dependency structures for weak supervision models. ICML 2019, PMLR 97:6418-6427 | proceedings PDF, saved `16e936e335503b10.pdf` | 3 |
| Zhao B, Rubinstein BIP, Gemmell J, Han J. A Bayesian approach to discovering truth from conflicting sources for data integration. PVLDB 2012;5(6):550-561 | arXiv 1203.0058 v1, saved `706fa8783e512e93.pdf` | 2.3 |
| Dong XL, Berti-Equille L, Srivastava D. Integrating conflicting data: the role of source dependence. PVLDB 2009;2(1):550-561 | first author's copy, saved `17d74253685800f0.pdf` | 3 |
| Li C, Li H. Bioinformatics 2008;24(9):1175-1182. PMID 18310618, doi 10.1093/bioinformatics/btn081 | PubMed record, abstract only | 5 |
| PSI-MI TAB 2.7 format, PSICQUIC documentation | `https://psicquic.github.io/MITAB27Format.html`, saved `cab9047ec7e1b147.html` | 4 |
| Europe PMC annotations service description | `https://www.ebi.ac.uk/europepmc/annotations_api/v2/api-docs.json`, fetch tool summary, no saved copy | 4 |

## Addition, 30 December 2026 (UTC): two statements of section 4 corrected, and three numbers of the second pass checked

The second pass of 29 December 2026, `derived_edge_prior_reference_measurements_2026-12-29.md`, closed the open points
its section 7 lists. Two statements above do not hold as written, and this record is append-only, so they are corrected
here and not in place.

- **Section 4 says of the curated presynaptic table that it "is where the owner's examples (voltammetry, transfected
  cells) live". That was the session's assumption and the quotes do not bear it out.** The second pass's tally of the
  table's `supporting_quote` column (its section 6.2) finds no quote that names voltammetry or a transfected cell; the
  method named most often is release of a radiolabelled transmitter under superfusion, and 66 of 88 quotes name no
  method. The owner gave the two as examples of attributes and did not say they came from that table.
- **Section 4 counts 91 rows.** The table has 88 since decision 9.208 took three off the same day (`wc -l` gives 89
  lines with the header at commit `044786d7`).

Three numbers of the second pass that its conclusions lean on most were read again at the source by this session,
through the PubMed connector's full-text tool, independently of that pass's saved copies. All three are as it reports
them.

- Hackett et al. 2016 (PMC5414049): "The identified regulation included 10 of the 20 gold standard regulatory events
  (50%), which were substantially enriched compared to other previously reported biochemical regulation of these enzymes
  (24%) and all other metabolites tested as activators and inhibitors (24%)"; and "Pr(Regulation) is low (median
  ~0.03)".
- Gruber et al. 2025 (PMC11912433): "the overlap with reported interactions was 40% for Ecocyc and 28% for BRENDA".
- Bachman et al. 2023 (PMC10167483), Table 2, the REACH row: "57 (119) 26 (41) 25 (36)" at one, two and three mentions
  and "20 (24)" at ten.

The rest of the second pass was not rechecked by this session and rests on that pass's own locator check.

One inference from the first quotation, the session's own. If p is the share of BRENDA's other listed regulators that
are physiological and q the share among arbitrary measured metabolites, and the test supports a true regulator with
probability s and a false one with probability f, the two observed rates are s p + f (1 - p) = 0.24 and
s q + f (1 - q) = 0.24. For any s above f these give p = q: in that test a listing in BRENDA, outside the 20, marked a
metabolite as no more likely to regulate the enzyme in the living cell than a metabolite picked from those measured.
The rates are given as rounded percentages and the reactions are 16 of yeast central metabolism, so this shows the
direction and not a value for p.

## Addition, 30 December 2026: the reference entries owed in section 8 are built

On the owner's "Please add the refs to the bibliography file", a pass on Opus added the seven entries section 8 lists
as owed to `docs/references.bib`: `braun2009experimentally`, `venkatesan2009empirical`, `rekatsinas2017slimfast`,
`fu2020fast`, `varma2019learning`, `zhao2012bayesian` and `dong2009integrating`. The doi of Dong et al. 2009, on which
two search results disagreed, is 10.14778/1687627.1687690 by Crossref's record; the other doi belongs to another paper
of the same issue, as the entry's note says. The licence cells for the saved copies are still owed.
