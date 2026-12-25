# Sourcing recheck for the even statistic of decision 9.158

Class: record. Recorded 25 December 2026. Append only.

Written 25 December 2026 (UTC) by a research pass on Fable, and filed as a record the same day by the session that
started it. The pass read the repository at commit 3b7f35a0 when it began and at f599e4fa when it ended, another
session having committed meanwhile (section 7), and changed nothing in it. Its progress log is
`even_statistic_sources_recheck_2026-12-25.progress.md`, beside this record, where the report is called
`sourcing_report.md`. The texts it saved, each with its address, the time read and its SHA-256 (section 2), were
kept on the session's disk and are not in git, as no third-party page is; `saved/`, `tools/` and the other bare
file names below are names in the pass's working folder. A separate mechanical pass on Opus then looked up every
quotation of this report in those saved texts and in the thread's transcript: 94 numbered quotations and quoted
headings and 126 other quoted passages, all found. What the owner ruled on this question, and how the decision
row was corrected, is in `owner_rulings_checked_against_transcript_2026-12-25.md`, in its section on decision
9.158.

How to read this report.

- A line that starts `> **Q..**` is a word-for-word quotation from a source; `> **T..**` is a word-for-word quotation
  from the thread's transcript. The square bracket names the saved file by a key (the table of keys is in
  `tools/check_quotations.py`) and where in the work the words stand. Every such line was checked by that script
  against the saved file, white space aside (section 6).
- The thread's notes use masculine pronouns for the owner. The owner's pronouns are they/them, so in the quotations
  of the thread below each such word is replaced by its they/them form in square brackets; nothing else in a
  quotation is changed.
- "Compound" and "medication" are used for a pharmacological agent. A few sentences of the sources name such agents by
  a word this report avoids; they are quoted in part or paraphrased, and each place says so.
- According to PubMed is how every bibliographic statement below should be read: each work's record came from the
  PubMed connector and was confirmed against Europe PMC, and each work is given with its DOI as a link.
- No measurement on any graph of the project was taken, so no graph version applies.

## Summary of findings

1. **The thread read abstracts only**, in 62 seconds, for every work it cited. This pass read two of its works in full
   (Floresco 2013, Haque et al. 2026), held the full text of two more and read the parts that define their measures
   (Chen et al. 2025, the Mirpour preprint), and could read **only the abstract** of Vijayraghavan et al. 2007,
   Floresco and Magyar 2006, Wei et al. 2023 and Zhang et al. 2016. For the 2007 paper it read the bearing parts of
   three open reviews by that paper's own authors, as second renderings.
2. **The sentence the thread quoted from Vijayraghavan et al. 2007 is that abstract's statement of earlier work.** What
   the study itself showed is an inverted U in the spatial tuning of single prefrontal neurons of behaving monkeys
   against the level of a D1 agonist applied at the neuron. The quotation is exact; "report that" and "direct"
   hold only in part.
3. **The shape is sourced for spatial working memory under prefrontal D1 stimulation, not for cognition as a whole.**
   The functions Floresco says do not share it (set shifting, risk-based decision making) are themselves cognitive,
   and the 2007 study's first author reports no inverted U for rule selectivity in a later monkey study. A review by
   the 2007 study's last author says the opposite in general terms, that such curves "are the rule, rather than
   exception, in PFC". The sources disagree, and none of them carries the shape to a symptom outside cognition.
4. **No source says the effect depends on how far the system moves and not which way.** They describe an optimum.
   Where the starting state is not at the optimum, direction matters, and the 2007 study's own result is an
   improvement at low agonist levels.
5. **Haque et al. 2026 does not measure hyperactivity.** Its symptom scores are impulsiveness and a total ADHD
   self-report score, and its quadratic relation is of a neural measure on the symptom score, with the authors reading
   symptoms as rising one way. It is not a candidate case for an even statistic for hyperactivity.
6. **Nothing read bears on dispersion across the members of a pathway.** The thread's four works are as it described
   them. Its sentence that everything returned was variability across time, trials or subjects is wrong for two of its
   twelve results, and "The literature doesn't reach it" is wider than one twelve-result query supports.

## 1. What the thread did and what it claimed

### 1.1 What it read

From the raw events of the transcript (`thread_sourcing_events_0208_0210.txt`), all between 02:08:35Z and 02:09:37Z
on 25 December 2026:

1. one PubMed search, "inverted-U dopamine D1 prefrontal working memory", 8 PMIDs returned of 29;
2. one PubMed metadata call for PMIDs 17277774, 16670842, 19153917 and 23626521, which returns abstracts;
3. one Consensus search of twelve results, query "symptom severity depends on variability or dispersion of activity
   across a neural population rather than its mean level", which returns abstracts and the excerpts Consensus chooses.

No full text was requested for any work. PMID 19153917 (Levy 2009) was retrieved and not cited. The Consensus excerpt
for Haque et al. carried the words "A R T I C L E I N P R E S S", so the numbers the thread took were from the
unedited manuscript; they agree with the version of record (Q34). The Consensus query asks about a neural
population; it does not ask about the members of a molecular pathway.

> **T1** [thread | note, 2026-12-25T02:09:53Z] "[Their] words: "Source the case first". Searched PubMed and Consensus myself (no subagent)."

### 1.2 Works it cites or names

| Work, as PubMed holds it | The thread's use |
|---|---|
| Vijayraghavan S, Wang M, Birnbaum SG, Williams GV, Arnsten AF. Inverted-U dopamine D1 receptor actions on prefrontal neurons engaged in working memory. Nat Neurosci 2007;10(3):376-84. PMID 17277774. [doi 10.1038/nn1846](https://doi.org/10.1038/nn1846) | the case for the even statistic |
| Floresco SB. Prefrontal dopamine and behavioral flexibility: shifting from an "inverted-U" toward a family of functions. Front Neurosci 2013;7:62. PMID 23626521, PMC3630325. [doi 10.3389/fnins.2013.00062](https://doi.org/10.3389/fnins.2013.00062) | the limit |
| Floresco SB, Magyar O. Mesocortical dopamine modulation of executive functions: beyond working memory. Psychopharmacology (Berl) 2006;188(4):567-85. PMID 16670842. [doi 10.1007/s00213-006-0404-5](https://doi.org/10.1007/s00213-006-0404-5) | the limit |
| Haque H, Hirvonen J, Wang SH, Simola J, Morales-Muñoz I, Cowley BU, Palva JM, Palva S. ADHD symptoms across the population are explained by individual variability in brain criticality. Transl Psychiatry 2026;16(1):645. PMID 42476968, PMC13774445. [doi 10.1038/s41398-026-04267-0](https://doi.org/10.1038/s41398-026-04267-0) | the study on hyperactivity |
| Wei W, et al. Neural variability in three major psychiatric disorders. Mol Psychiatry 2023;28(12):5217-5227. PMID 37443193. [doi 10.1038/s41380-023-02164-2](https://doi.org/10.1038/s41380-023-02164-2) | named for the spread ("Wei 2023") |
| Chen IF, Chan YC, Liu CM, Lin YT, Hsieh MH, Hwang TJ, Chou TL, Liu CC, Chien YL, Northoff G. Increased intra-subject variability in reward behavior relates to symptom severity in schizophrenia. Schizophrenia (Heidelb) 2025;11(1):108. PMID 40764623, PMC12325774. [doi 10.1038/s41537-025-00645-7](https://doi.org/10.1038/s41537-025-00645-7) | named for the spread ("Chen 2025") |
| Zhang J, Cheng W, Liu Z, Zhang K, Lei X, Yao Y, Becker B, Liu Y, Kendrick KM, Lu G, Feng J. Neural, electrophysiological and anatomical basis of brain-network variability and its characteristic changes in mental disorders. Brain 2016;139(Pt 8):2307-21. PMID 27421791. [doi 10.1093/brain/aww143](https://doi.org/10.1093/brain/aww143) | named for the spread ("Zhang 2016") |
| Mirpour K, Alijanpourotaghsara A, Sharma V, Bordelon Y, Pouratian N. A Canonical Neural Map and Its Deviations Shape Parkinson's Disease Phenotypes. Research Square, preprint, **not peer reviewed**, posted 12 January 2026. PMID 41646362, PMC12869688. [doi 10.21203/rs.3.rs-8239383/v1](https://doi.org/10.21203/rs.3.rs-8239383/v1). The thread's search result gave the SSRN copy, doi 10.2139/ssrn.7148950. | named for the spread ("Mirpour 2026 preprint") |

The thread gave DOIs and PMIDs for the first four and author and year only for the last four; their identities are
from the Consensus result in the raw events.

### 1.3 Every claim it drew, in its own words

On Vijayraghavan et al. 2007:

> **T2** [thread | note, 2026-12-25T02:09:53Z] "EVEN STATISTIC (how far a module moves regardless of direction): SOURCED."

> **T3** [thread | note, 2026-12-25T02:09:53Z] "- Vijayraghavan et al. 2007, Nat Neurosci, doi 10.1038/nn1846, PMID 17277774, abstract verbatim: "Dopamine (DA) D1 receptor (D1R) stimulation in prefrontal cortex (PFC) produces an 'inverted-U' dose-response, whereby either too little or too much D1R stimulation impairs spatial working memory. This response has been observed across species". Maps to [their] construct cognitive_impairment."

> **T4** [thread | question card, 2026-12-25T02:10:00Z] "The inverted-U is sourced for cognitive impairment and the literature says it doesn't generalise. Nothing found reaches dispersion across a pathway's members."

> **T5** [thread | reply, 2026-12-25T02:10:15Z] "report that D1 receptor stimulation in prefrontal cortex "produces an 'inverted-U' dose-response, whereby either too little or too much D1R stimulation impairs spatial working memory", observed across species. That is your cognitive_impairment construct, and it depends on how far the system moves, not which way."

> **T6** [thread | note, 2026-12-25T03:24:36Z] "Put to [them] now, the naming: COGNITIVE_IMPAIRMENT ALONE, on Vijayraghavan 2007 (direct, across species, cellular level in behaving monkeys)."

> **T7** [thread | reply, 2026-12-25T03:24:53Z] "I'd name cognitive_impairment alone. Vijayraghavan is direct, holds across species, and was shown at the cellular level in behaving animals."

On Floresco 2013 and Floresco and Magyar 2006:

> **T8** [thread | note, 2026-12-25T02:09:53Z] "- LIMIT, from the same literature, which must travel with it: Floresco 2013, Front Neurosci, doi 10.3389/fnins.2013.00062, PMID 23626521: "the 'inverted-U' shaped dose-response curve underlying D1 receptor modulation of working memory is not a one-size-fits-all function". And Floresco & Magyar 2006, Psychopharmacology, doi 10.1007/s00213-006-0404-5, PMID 16670842: "the principle of the 'inverted U-shaped' function of D1 receptor activity mediating working memory does not necessarily apply to other PFC functions." So it is PER-SYMPTOM, never global, and the literature itself says so."

> **T9** [thread | reply, 2026-12-25T02:10:15Z] "Its own literature forbids generalising it."

> **T10** [thread | reply, 2026-12-25T02:10:15Z] "says the inverted-U "is not a one-size-fits-all function", and [Floresco and Magyar 2006](https://doi.org/10.1007/s00213-006-0404-5) that it "does not necessarily apply to other PFC functions". So it goes in per symptom or not at all."

On Haque et al. 2026:

> **T11** [thread | note, 2026-12-25T02:09:53Z] "- Weaker second candidate: Haque et al. 2026, Translational Psychiatry, doi 10.1038/s41398-026-04267-0, reports ADHD symptom severity with "both linear and quadratic correlations" to the individual's position in the critical regime (beta-band DFA negatively quadratically correlated with BIS, R2 = -0.085 and -0.089, p = 0.044 and 0.037). Touches hyperactivity. Cross-sectional MEG, modest effect; a candidate, not a basis."

> **T12** [thread | reply, 2026-12-25T02:10:15Z] "A weaker second candidate touches hyperactivity:"

> **T13** [thread | reply, 2026-12-25T02:10:15Z] "finds quadratic as well as linear correlations with symptom severity, but the effects are small."

> **T14** [thread | note, 2026-12-25T03:24:36Z] "HYPERACTIVITY left out, because one cross-sectional MEG study with quadratic R2 around 0.09 is weaker than the standard [they] applied to the spread an hour earlier, and admitting it would be inconsistent. Named in the row as a candidate if a second source turns up."

> **T15** [thread | question card, 2026-12-25T03:24:42Z] "Hyperactivity rests on one cross-sectional study with small quadratic effects, weaker than the standard you just applied to the spread. This closes your side of 9.158."

> **T16** [thread | reply, 2026-12-25T03:24:53Z] "I'd leave hyperactivity out. It rests on one cross-sectional study with quadratic effects around R² 0.09, which is thinner than the standard you applied to the members' spread an hour ago, and admitting it would make those two rulings inconsistent. Worth naming in the row as a candidate if a second source turns up."

> **T17** [thread | note, 2026-12-25T03:30:46Z] "Hyperactivity is named as a candidate only."

On the spread:

> **T18** [thread | note, 2026-12-25T02:09:53Z] "MEMBERS' SPREAD (how unevenly a module's members move): NOT SOURCED as [their] model means it. Everything the search returned is variability ACROSS TIME, ACROSS TRIALS or ACROSS SUBJECTS: Wei 2023 (SD of BOLD over time), Chen 2025 (intra-subject across trials), Zhang 2016 (temporal variability of functional architecture), Mirpour 2026 preprint (deviations across patients). [Their] module spread is dispersion across GRAPH NODES within one steady-state solve, which has no time, no trials and no subjects. So the literature does not reach it."

> **T19** [thread | reply, 2026-12-25T02:10:15Z] "The members' spread has no case."

> **T20** [thread | reply, 2026-12-25T02:10:15Z] "Everything I found is variability across time, trials or subjects. Your module spread is dispersion across graph nodes inside one steady-state solve, which has none of those. The literature doesn't reach it."

> **T21** [thread | question card, option text, 2026-12-25T02:10:00Z] "The spread would go in unsourced, against your own standard."

> **T22** [thread | note, 2026-12-25T03:24:36Z] "So the members' spread stays out as unsourced, and an even statistic enters for named constructs only."

One earlier statement was drawn from no work at all and was never sourced; the sourcing that followed named cognitive
impairment and hyperactivity, not mania:

> **T23** [thread | note, 2026-12-25T02:00:34Z] "Symptoms of instability rather than of direction are a real class and elevated_mood_or_mania is the obvious candidate among [their] 42. But naming a candidate is not sourcing one"

The owner's own messages in the stretch, typed: "Source the case first" (02:08:10Z), "Even statistic only, named
symptoms" (03:24:13Z), "Cognitive impairment alone" (03:29:58Z).

## 2. What this pass read

### 2.1 The eight works

| Work | Read | Route | Saved plain text (under `saved/`) |
|---|---|---|---|
| Vijayraghavan et al. 2007 | **abstract only** | PubMed connector record; Europe PMC core record, 06:16:01Z | `vijayraghavan_2007_PMID17277774_abstract.txt` |
| Floresco 2013 | **full text**, all sections and the five figure legends | Europe PMC `PMC3630325/fullTextXML`, 06:17:11Z, SHA-256 08105ef51b2e4a34...3d75 | `floresco_2013_PMC3630325.txt` |
| Floresco and Magyar 2006 | **abstract only** | PubMed connector record; Europe PMC core record, 06:16Z | `floresco_magyar_2006_PMID16670842_abstract.txt` |
| Haque et al. 2026 | **full text**, main text and five figure legends; the supplement is not in the XML and was not read | Europe PMC `PMC13774445/fullTextXML`, 06:17:34Z, SHA-256 60f64b114983c01f...7975 | `haque_2026_PMC13774445.txt` |
| Wei et al. 2023 | **abstract only** | PubMed connector record; Europe PMC core record, 06:16:33Z | `wei_2023_PMID37443193_abstract.txt` |
| Chen et al. 2025 | full text held; read: abstract, Introduction, headings, Fig. 5 legend | Europe PMC `PMC12325774/fullTextXML`, 06:18:02Z, SHA-256 af11fe2822d428d3...e658 | `chen_2025_PMC12325774.txt` |
| Zhang et al. 2016 | **abstract only**; the erratum (Brain 2018;141(8):e64, PMID 29917047) not read | PubMed connector record; Europe PMC core record, 06:16Z | `zhang_2016_PMID27421791_abstract.txt` |
| Mirpour et al. 2026, preprint | full text held; read: abstract, Introduction, the Methods on inter-individual variability, Results headings | Europe PMC `PMC12869688/fullTextXML`, 06:18:40Z, SHA-256 f4c4ac1df3e9b802...7243 | `mirpour_2026_preprint_PMC12869688.txt` |

Each saved file opens with the work, its identifiers, the address read, the route, the time read and the SHA-256 of
the saved page. The raw pages and their sidecars are under `saved/pages/`. Europe PMC answered HTTP 200 to every
request for these eight; the reader paced the requests and read the host's robots file first.

### 2.2 Second renderings read for the 2007 paper, whose full text no permitted route gave

The first three are reviews by authors of the 2007 study; the fourth is a later primary study by its first author.
They tell what the 2007 study did; they are not independent confirmation of it.

| Work | Read | Saved plain text |
|---|---|---|
| Vijayraghavan S, Major AJ, Everling S. Front Neural Circuits 2017;11:91. PMID 29259545, PMC5723345. [doi 10.3389/fncir.2017.00091](https://doi.org/10.3389/fncir.2017.00091). By the 2007 study's first author. | full text held; read: the section on spatial delayed response, the two paragraphs on rule-guided tasks that name the 2007 study, the Conclusion | `second_source_vijayraghavan_major_everling_2017_PMC5723345.txt` |
| Cools R, Arnsten AFT. Neuropsychopharmacology 2022;47(1):309-328. PMID 34312496, PMC8617291. [doi 10.1038/s41386-021-01100-8](https://doi.org/10.1038/s41386-021-01100-8). By the 2007 study's last author. | full text held; read: the sections on dopamine in dlPFC, the summary of the monkey work, the effects of dopamine in humans | `second_source_cools_arnsten_2022_PMC8617291.txt` |
| Arnsten AFT, Wang M, D'Esposito M. Front Hum Neurosci 2024;18:1353043. PMID 38384333, PMC10879414. [doi 10.3389/fnhum.2024.1353043](https://doi.org/10.3389/fnhum.2024.1353043) | full text held; read: the three paragraphs that cite the 2007 study | `second_source_arnsten_wang_desposito_2024_PMC10879414.txt` |
| Vijayraghavan S, Major AJ, Everling S. Cell Rep 2016;16(3):805-16. PMID 27373147. [doi 10.1016/j.celrep.2016.06.031](https://doi.org/10.1016/j.celrep.2016.06.031) | **abstract only**, to settle what two of the reviews say it found | `vijayraghavan_major_everling_2016_PMID27373147_abstract.txt` |

Abstracts only, from the PubMed connector and the Europe PMC record: Arnsten, Wang and Paspalas 2015 (Pharmacol Rev,
PMID 26106146, [doi 10.1124/pr.115.010512](https://doi.org/10.1124/pr.115.010512), saved as
`second_source_arnsten_wang_paspalas_2015_PMID26106146_abstract.txt`) and Cools and D'Esposito 2011 (Biol Psychiatry,
PMID 21531388, [doi 10.1016/j.biopsych.2011.03.028](https://doi.org/10.1016/j.biopsych.2011.03.028), saved as
`second_source_cools_desposito_2011_PMID21531388_abstract.txt`). Nothing below rests on either.

### 2.3 Read only to check one sentence of the thread, or as a lead; nothing rests on them

| Work | Read | Saved plain text |
|---|---|---|
| Tian GJ, Zhu O, Shirhatti V, Greenspon CM, Downey JE, Freedman DJ, Doiron B. Firing rate diversity lowers the dimension of population covariability in neuronal networks. bioRxiv, preprint, **not peer reviewed**, version 1 posted 1 September 2024. PMID 39257801. [doi 10.1101/2024.08.30.610535](https://doi.org/10.1101/2024.08.30.610535). Result [6] of the thread's search. | abstract only (bioRxiv and PubMed connectors) | `tian_2024_biorxiv_PMID39257801_abstract.txt` |
| Zhang M, Yu J, Tao L, Shao Y. Cell-type-specific synaptic motifs generate coupled mean-variability dynamics in recurrent neural networks. arXiv:2606.27946, preprint, **not peer reviewed**, submitted 26 June 2026. Result [10] of the thread's search. | abstract only (arXiv abstract page, 06:30:16Z) | `zhang_m_2026_arxiv_2606.27946_abstract.txt` |
| Birchler JA, Veitia RA. Proc Natl Acad Sci U S A 2012;109(37):14746-53. PMID 22908297, PMC3443177. [doi 10.1073/pnas.1207726109](https://doi.org/10.1073/pnas.1207726109). Papp B, Pál C, Hurst LD. Nature 2003;424(6945):194-7. PMID 12853957. [doi 10.1038/nature01771](https://doi.org/10.1038/nature01771). **Not from the thread**: a lead this pass named from its own prior knowledge (section 3.6). | abstracts only (PubMed connector) | `lead_not_from_thread_gene_balance_abstracts.txt` |

### 2.4 Requests that did not give a page

None of these is a finding about the work.

| Address | Outcome | Kind |
|---|---|---|
| `https://www.nature.com/articles/nn1846` (Vijayraghavan 2007) | the host's robots file answered HTTP 503 at 06:22:26Z, 06:28:40Z, 06:34:56Z, 06:44:27Z, 06:50:58Z and 06:54:28Z; the body is the publisher's outage page ("This Springer Nature service is currently unavailable"; a copy taken at 06:51:12Z is `saved/pages/robots_answer_www.nature.com.body`) | transient, to be requested again on the same host |
| `https://link.springer.com/article/10.1007/s00213-006-0404-5` (Floresco and Magyar 2006) | the same, HTTP 503 at the same six times (copy of the body: `saved/pages/robots_answer_link.springer.com.body`) | transient, to be requested again |
| `https://wrap.warwick.ac.uk/79420/2/WRAP_variability_endnote_processed_1023.pdf` (accepted manuscript of Zhang 2016, found through OpenAlex) | connection reset when the robots file was requested, at 06:22:55Z, 06:23:39Z, 06:34:57Z, 06:44:28Z, 06:50:59Z and 06:54:30Z; the proxy made the connection and no HTTP answer came | not a refusal and not a finding; to be requested again |
| `https://doi.org/10.1093/brain/aww143` (Zhang 2016 at its publisher) and `https://doi.org/10.1093/brain/awy169` (its erratum) | both redirect to `academic.oup.com`, which answered HTTP 403 at 06:56:25Z and 06:56:30Z: "the site answered with a refusal or a check that the visitor is human (HTTP 403)" | **refusal, respected** |
| `https://www.nature.com/npjschz/editorial-policies/peer-review` (the peer-review page of the journal of Chen 2025, at the address the directory record of section 4 gives) | the host's robots file answered HTTP 503 at 06:54:28Z | transient, to be requested again |
| Europe PMC `PMC4485014/fullTextXML` and `PMC3111448/fullTextXML` (Arnsten 2015; Cools and D'Esposito 2011) | HTTP 500 twice each; both records are outside the open-access subset that endpoint serves | transient by the repository's rule; second sources were read instead |
| PubMed connector full-text tool, PMC4485014 | empty, with the message that PMC sent no full text for it | the publisher does not let PMC give the XML out |
| `https://europepmc.org/articles/PMC4485014?pdf=render` | "the site's robots file disallows this address for automated readers" | **refusal, respected** |
| `https://www.researchsquare.com/article/rs-8239383/v1` (the preprint's own page, sought for the server's statement on peer review) | "the site's robots file disallows this address for automated readers" | **refusal, respected** |

OpenAlex (`https://api.openalex.org/works/doi:<doi>`, read 06:21Z to 06:22Z) lists Vijayraghavan 2007 and Floresco and
Magyar 2006 as closed with no repository copy, Wei 2023 as closed with one repository record that is not open (a
submitted version at HKU Scholars Hub), and Zhang 2016 as open through the Warwick copy above. None of the four
is in PubMed Central, so the PubMed connector's full-text tool cannot serve them. No record read gives any of the
four articles an open licence of its own (OpenAlex's licence field is empty for each), so the Consensus full-text
tool was not used: the repository permits it only where the article's own licence is an open one.

For the owner to open: [doi 10.1038/nn1846](https://doi.org/10.1038/nn1846),
[doi 10.1007/s00213-006-0404-5](https://doi.org/10.1007/s00213-006-0404-5),
[doi 10.1038/s41380-023-02164-2](https://doi.org/10.1038/s41380-023-02164-2),
[doi 10.1093/brain/aww143](https://doi.org/10.1093/brain/aww143) and its erratum
[doi 10.1093/brain/awy169](https://doi.org/10.1093/brain/awy169).

### 2.5 What went out in requests

Requests to outside services carried DOIs, PMIDs, PMC ids, titles and authors' names of published works, and nothing
else. PubMed connector: metadata by PMID; identifier conversion by DOI; searches by DOI, by title, and four by an
author's name with words of a title (one for the Tian preprint, one for reviews by the 2007 study's last author,
with the title words "inverted-U", "D1" and "prefrontal", and one for each work of the lead). Europe PMC REST:
records by PMID, full texts by PMC id, one search for open papers that cite PMID 17277774 by one named author.
OpenAlex: four works by DOI. bioRxiv connector: one preprint by DOI. The Directory of Open Access Journals: one
journal's record by its ISSN, which is a journal's identifier and the one request keyed by something other than a
DOI, a PMID, a PMC id, a title or an author. The reader script: the pages of section 2.4, one arXiv abstract page,
one journal's own page, and the robots files of the hosts it read. No search by topic was run, and nothing of the
owner's or of the project went into any request.

No page read carried text addressed to an AI assistant. The PubMed connector's results carry a notice to whoever uses
the tool, asking that what is taken from PubMed be attributed to PubMed with each article's DOI as a link; this report
does that, and the notice asked for nothing else.

## 3. Each claim checked against the text

### 3.1 Vijayraghavan et al. 2007 (abstract only)

The whole abstract, in four pieces:

> **Q1** [vij2007 | abstract, sentences 1 and 2] "Dopamine (DA) D1 receptor (D1R) stimulation in prefrontal cortex (PFC) produces an 'inverted-U' dose-response, whereby either too little or too much D1R stimulation impairs spatial working memory. This response has been observed across species, including genetic linkages with human cognitive abilities, PFC activation states and DA synthesis."

> **Q2** [vij2007 | abstract, sentence 3] "The cellular basis for the inverted U has long been sought, with in vitro intracellular recordings supporting a variety of potential mechanisms."

> **Q3** [vij2007 | abstract, sentence 4] "The current study demonstrates that the D1R agonist inverted-U response can be observed in PFC neurons of behaving monkeys: low levels of D1R stimulation enhance spatial tuning by suppressing responses to nonpreferred directions, whereas high levels reduce delay-related firing for all directions, eroding tuning."

> **Q4** [vij2007 | abstract, sentences 5 and 6] "These sculpting actions of D1R stimulation are mediated in monkeys and rats by cyclic AMP intracellular signaling. The evidence for an inverted U at the cellular level in behaving animals promises to bridge in vitro molecular analyses with human cognitive experience."

What the study did, in the words of its first author ten years later:

> **Q5** [vij2017 | section "Dopamine Modulation of Prefrontal Neurophysiology during Spatial Delayed Response Tasks"] "Subsequent microiontophoretic studies delineated the physiological basis of this inverted-U response."

> **Q6** [vij2017 | same section] "Similarly, stimulation of D1Rs using a series of selective agonists revealed that the predominant effect of increasing D1R stimulation was inhibitory, with low doses enhancing spatial tuning by suppressing PFC memory activity for nonpreferred spatial targets, with relative sparing of preferred target activity, while higher doses completely suppressed the activity of PFC neurons (Vijayraghavan et al., 2007). Furthermore, that study found that application of a cyclic adenosine monophosphate (cAMP) signaling blocker reversed the suppression of PFC neurons induced by D1R stimulation."

> **Q7** [vij2017 | same section] "Systemic injection of D1R agonists in young and aged monkeys (who have lower endogenous dopaminergic tone) and intracortical microinfusions in rodents have delineated an “inverted-U” dose effect of D1R stimulation on delayed response performance. Low doses augment performance and higher doses cause deterioration (Arnsten et al., 1994; Zahrt et al., 1997)."

> **Q8** [vij2017 | same section, part of the sentence that defines iontophoresis; the rest of the sentence names the agents by the word this report avoids] "a very localized cortical milieu in the vicinity of a recorded neuron, and thus, is not expected to have large behavioral effects"

And in the words of its last author:

> **Q9** [cools2022 | section "Dopamine neuromodulation in dlPFC"; reference 128 there is the 2007 study] "D1R have an inverted U dose-response relationship on working memory capabilities [123–126], and on Delay cell firing [41, 122, 127, 128], e.g., as illustrated in Fig. 4. Thus, either too little DA D1R stimulation, (e.g., as occurs with high-dose D1R blockade [127] or aging [122]), or excessive D1R stimulation (as occurs with stress [124, 129] or high doses of D1R agonist [122, 128]), reduces Delay cell firing and impairs working memory. An optimal dose of D1R agonist suppressed “noise” while maintaining neuronal firing for a neuron’s preferred direction, narrowing the contents of working memory [128]."

> **Q10** [cools2022 | same section] "The reader should be cautioned that most of the research described in this section was performed with high affinity D1R agonists that do not mimic the effects of endogenous DA, although they appear to capture the effects of high levels of endogenous DA release, e.g., as occurs with stress exposure."

> **Q11** [arnsten2024 | paragraph on dopamine mechanisms in humans] "The data in macaques show an inverted-U dose-response with dopamine D1R actions on dlPFC Delay cells (Vijayraghavan et al., 2007, 2016, 2017; Arnsten et al., 2015; Wang et al., 2019)."

| Claim of the thread | Verdict | Why |
|---|---|---|
| The quotation in T3 and T5 is the abstract "verbatim" | **Supported.** | Q1, word for word; the second sentence is cut before ", including genetic linkages with human cognitive abilities, PFC activation states and DA synthesis". |
| Vijayraghavan et al. 2007 "report that" prefrontal D1 stimulation has an inverted U on spatial working memory (T5) | **Supported in part.** | The words are theirs, but they open the abstract as the known finding whose cellular basis "has long been sought" (Q2). What the study reports is Q3 and Q4. Its first author attributes the behavioural curve to earlier work (Q7). |
| "observed across species" (T5), "across species" (T6), "holds across species" (T7) | **Supported in part.** | Q1 says so of the behavioural response, as background, and counts "genetic linkages" in humans as part of it. The study's own statement across species is narrower: the cyclic AMP mediation, "in monkeys and rats" (Q4). The last author's 2022 review says of one part of the human evidence that larger samples are needed (Q23, section 3.2). |
| "cellular level in behaving monkeys" (T6), "shown at the cellular level in behaving animals" (T7) | **Supported.** | Q3 and Q4. |
| "direct" (T6, T7) | **Supported in part.** | Direct for D1 receptor stimulation against the spatial tuning of single prefrontal neurons during a spatial working memory task. Not direct for a symptom: the monkey experiments apply the agonist at the recorded neuron, a method its first author says "is not expected to have large behavioral effects" (Q8), and the abstract does not say what was measured in rats. |
| "Maps to [their] construct cognitive_impairment" (T3); "That is your cognitive_impairment construct" (T5); "sourced for cognitive impairment" (T4) | **Supported in part.** | The source speaks of spatial working memory. In the repository the construct is wider: it is rooted at HPO Cognitive impairment (HP:0100543) with MedDRA terms such as Cognitive disorder, Memory impairment and Amnesia (`configs/open_targets_fine_constructs.csv`, lines 2, 6 and 9, the same at 3b7f35a0 and f599e4fa). The mapping is the thread's, and section 3.2 shows that other cognitive functions do not share the shape. |
| "it depends on how far the system moves, not which way" (T5); "EVEN STATISTIC (how far a module moves regardless of direction): SOURCED" (T2) | **Supported in part.** | What is sourced is an optimum with impairment on both sides of it (Q1, Q9, Q16). No work read says the curve is symmetric, or that the unperturbed state sits at the optimum. The study's own result is that a small increase in stimulation improves tuning and a large one erodes it (Q3, Q6), and earlier behavioural work found that low doses improve performance (Q7). Where the start is below or above the optimum, the direction of the move decides between improvement and impairment (Q17, Q18). |

**(a) What exactly is inverted-U in Vijayraghavan et al. 2007.** Two things carry the name in its abstract.

1. As background (Q1): spatial working memory performance against the level of prefrontal D1 receptor stimulation,
   "observed across species". The abstract gives no method for it. The first author's review attributes it to systemic
   D1 agonists in young and aged monkeys and to intracortical microinfusions in rodents, measured as delayed response
   performance (Q7).
2. As the study's own finding (Q3, Q4): the response of single prefrontal neurons against the level of a D1 agonist.
   The quantity is the spatial tuning of delay-related firing, which improves at low levels because firing for
   nonpreferred directions is suppressed, and is eroded at high levels because delay-related firing falls for all
   directions. The species is the monkey (the index record's headings include Macaca mulatta), awake and performing a
   spatial working memory task, with "a series of selective agonists" applied by microiontophoresis at the recorded
   neuron (Q5, Q6; the record's headings include Iontophoresis and Action Potentials). The mediation by cyclic AMP is
   stated for monkeys and rats (Q4); the record's headings for rats (Rats, Sprague-Dawley; Maze Learning; Behavior,
   Animal; Thionucleotides) point to a behavioural experiment, which could not be confirmed without the full text.

Not read, and so not stated here: the agonists by name, the doses, the task's details, the numbers of animals and
neurons, the rat experiments, the figures. On the cellular curve the abstract gives the agonist arm only; the
"too little" arm is attributed by the reviews to blockade and to ageing in other studies (Q9). The three reviews are
by the study's own authors and agree with the abstract.

One disagreement between sources on the paper's authors, recorded and not settled: PubMed, Europe PMC and OpenAlex list
five (Vijayraghavan, Wang, Birnbaum, Williams, Arnsten); reference 128 of Cools and Arnsten 2022 lists six, with
Bruce CJ between Birnbaum and Williams (the saved plain text runs the names together, "BirnbaumSGBruceCJWilliamsGV",
line 435). The indexes are followed.

### 3.2 Floresco 2013 (full text) and Floresco and Magyar 2006 (abstract only)

> **Q12** [flo2013 | abstract] "When viewed collectively, these findings suggest that the “inverted-U” shaped dose-response curve underlying D1 receptor modulation of working memory is not a one-size-fits-all function. Rather, it appears that mesocortical DA exerts its effects via a family of functions, wherein reduced or excessive DA activity can have a variety of effects across different cognitive domains."

> **Q13** [flo2013 | abstract] "Thus, set-shifting is dependent on a co-operative interaction between PFC D1 and D2 receptors, yet, supranormal stimulation of these receptors does not appear to have detrimental effects on this function."

> **Q14** [flo2013 | section "PFC DA and cognition: a family of functions"] "Moreover, although there is clear evidence that D1 receptor modulation of working memory takes the form of an “inverted-U” shaped function, this profile is not necessarily shared by other receptors or across other PFC functions. A survey of the data reviewed here clearly demonstrates that, with respect to PFC DA, the “inverted-U” is not a one-size-fits-all function. Rather, it appears that mesocortical DA exerts its effects via a family of functions, wherein reduced vs. excessive DA activity may produce effects that are monotonic, sigmoidal, biphasic, exponential or polynomial across different cognitive domains (summarized in Figure 5)."

> **Q15** [flo2013 | section "Prefrontal DA and behavioral flexibility"] "Collectively, these findings indicate that the construct of an “inverted-U” shaped function underlying D1 (or D2/D4) receptor modulation of working memory does not appear to hold true for set-shifting functions mediated by the PFC."

> **Q16** [flo2013 | Figure 1 legend, part of a sentence; the rest names the agents and their dose by the word this report avoids] "In the case of working memory, the effects present as a classic the U-shaped function, where reduced or excessive PFC D1 activity caused poorer performance relative to control conditions"

> **Q17** [flo2013 | section "DA, the “inverted-U” and working memory: important caveats"] "Thus, pharmacological stimulation of PFC D1 receptors does not always impair working memory, and can actually improve performance following degradation of the memory that the subject must “work” with (e.g., after longer delays)."

> **Q18** [flo2013 | same section] "Under these conditions, exogenous stimulation of PFC D1 receptors would either be expected to overstimulate these receptors (and impair good performance) or normalize levels of D1 activity and improve performance, in keeping with the idea of the inverted-U shaped function."

> **Q19** [flo2013 | same section] "However, an important point that is often overlooked is that impairments in delayed alternation induced by D1 antagonism (the “too little” end of the curve) have been observed after systemic D1 receptor blockade. In contrast, a subsequent study using a near-identical task found that blockade of either D1 or D2 receptors in the medial PFC did not impair delayed alternation (Romanides et al., 1999)."

> **Q20** [flo2013 | Figure 5 legend] "A family of functions describing how reduced or excessive PFC DA activity can affect different cognitive functions, including (A) working memory, (B) set shifting, or (C) different processes related to risk/reward decision making."

> **Q21** [flo2006 | abstract, under "Results and conclusions"] "We note that the principle of the "inverted U-shaped" function of D1 receptor activity mediating working memory does not necessarily apply to other PFC functions."

> **Q22** [flo2006 | abstract, last sentence] "Thus, mesocortical DA modulation of distinct executive functions is subserved by dissociable profiles of DA receptor activity in the PFC."

Bearing on the same question, from the second renderings of section 2.2:

> **Q23** [cools2022 | section "Effects of DA on human PFC function", end of a sentence on working memory span and baseline dopamine synthesis capacity in humans] "although studies with larger sample sizes are required to substantiate the evidence for such a link"

> **Q24** [cools2022 | last paragraph of the section "The critical role of acetylcholine for NMDAR neurotransmission in dlPFC", which is about muscarinic M1 receptors] "These inverted U dose-response curves can make therapeutic translation challenging, and yet are the rule, rather than exception, in PFC, including for catecholamine neuromodulation, as described in the next section."

> **Q25** [cools2022 | section "Dopamine neuromodulation in dlPFC"; references 130 and 131 there are the two works quoted in Q27 and Q28] "Similar inverted U effects have been seen for D1R modulation of dynamic dlPFC encoding of rules underlying cognitive control [130, 131], suggesting that these actions may generalize to dlPFC representational capabilities independent of the specific operation."

> **Q26** [cools2022 | section "Overall summary of nonhuman primate dlPFC modulation"] "A more nuanced understanding of the inverted U has also emerged, with the understanding that what an “optimal” neurochemical state depends on the cognitive operation being performed."

> **Q27** [vij2017 | section "The Role of PFC Dopamine in Maintenance of Cognitive Sets and Abstract Rules"] "Low dose D1R stimulation did not improve rule selectivity and to the contrary, also disrupted rule selectivity, but to a lesser extent than higher dose stimulation. Thus, it appeared D1R stimulation in this study did not have inverted-U effects on rule selectivity, in contrast to the effects found for spatial delayed response in Vijayraghavan et al. (2007) and rule-selectivity effects found in Ott et al. (2014)."

> **Q27b** [vij2017 | same section, of another group's study, Ott et al. 2014, which was not read] "However, they found that D1R stimulation increased activity for the preferred rule, thereby augmenting the selectivity for the rule during the delay period, while the D1R antagonist application had the opposite effect (Figure 3B)."

> **Q28** [vij2016 | abstract] "D1R stimulation degrades memory activity for the task rule and increases stimulus-related selectivity."

| Claim of the thread | Verdict | Why |
|---|---|---|
| The quotation from Floresco 2013 in T8 and T10 | **Supported.** | Q12, word for word, except that the article puts double quotation marks round inverted-U where the thread wrote single ones. The same words stand in the body (Q14). |
| The quotation from Floresco and Magyar 2006 in T8 and T10 | **Supported, on the abstract.** | Q21, word for word, with the same difference of quotation marks. Nothing but the abstract of this work was read, by the thread or by this pass. |
| "the literature says it doesn't generalise" (T4); "the literature itself says so" (T8) | **Supported in part.** | Floresco's two reviews say it (Q12 to Q15, Q21, Q22). A review by the 2007 study's last author says such curves "are the rule, rather than exception, in PFC" (Q24) and that the D1 effect may generalise across dlPFC operations (Q25), with an optimum that depends on the operation (Q26). The sources disagree; that is recorded here and not settled. |
| "Its own literature forbids generalising it" (T9) | **Not supported as put.** | The wording of the sources is "not necessarily" (Q14, Q21) and "does not appear to hold true for set-shifting functions" (Q15). Nothing is forbidden, and one line of the same literature generalises (Q24, Q25). |
| "So it is PER-SYMPTOM, never global" (T8); "So it goes in per symptom or not at all" (T10) | **Supported in part.** | Floresco's two works never speak of symptoms. What they separate is cognitive functions and receptors: working memory, set shifting, risk and reward decision making (Q20). That is a finer line than symptom by symptom, and it runs inside cognition. The step from differing by cognitive function to "per symptom" is the thread's. |

**(b) What the two works say about functions other than working memory.** Floresco 2013 holds that the inverted U is
well evidenced for D1 modulation of working memory (Q14, Q16) and is "not necessarily shared by other receptors or
across other PFC functions" (Q14). For set shifting it does not appear to hold: blockade impairs, and stimulation
above normal "does not appear to have detrimental effects" (Q13, Q15). For risk-based decision making the article
describes D1 and D2 receptors acting cooperatively or in opposing ways (Q47). Much of the evidence reviewed is from
rats given infusions into the medial prefrontal cortex. Floresco and Magyar 2006 say the same in their abstract (Q21,
Q22); their full text was not read. Three things follow that the thread did not say.

- The other functions are themselves cognitive. So the limit these works set does not run between cognitive
  impairment and other symptoms; it runs between working memory and the rest of executive function. On these sources
  an even statistic is sourced for working memory, and they are evidence against the same shape for set shifting.
- Floresco qualifies the working-memory curve too. Its low arm was not found with local blockade in one study (Q19),
  and stimulation improves performance where memory is already degraded (Q17, Q18).
- In monkeys, the first author of the 2007 study found no inverted U for rule selectivity in a rule-guided task (Q27),
  and that study's abstract reports degradation only (Q28). The same review reports that another group found D1
  stimulation sharpening rule selectivity, at one dose near the peak of the earlier curve (Q27b). Cools and Arnsten
  2022 cite the first of these studies and the review for "Similar inverted U effects" (Q25). This is a disagreement
  between secondary sources about one primary study, whose full text was not read.

### 3.3 Haque et al. 2026 (full text), the study on hyperactivity

> **Q29** [haque2026 | abstract] "ADHD symptom severity was predicted by individual variability in LRTCs and i.e., by the individual’s position in the critical phase with both linear and quadratic correlations such that the severity of symptoms were predicted by shifts of the operating point toward the supercritical direction in a frequency dependent manner."

> **Q30** [haque2026 | Materials and methods, "Psychopathology"] "ADHD symptoms were assessed in all participants using the Barratt Impulsiveness Scale (BIS) [102] and Adult ADHD Self-Report Scale (ASRS) [103]; see Table S1 and Table S2."

> **Q31** [haque2026 | Materials and methods, "Participants"] "The sample included 36 neurotypical (NC) participants (mean ± SD: 34 ± 9 years old, 13 females, 1 left-handed), and 34 participants with a prior ADHD diagnosis (mean ± SD: 37 ± 9 years old, 19 females, 7 left-handed) recruited from a previous study [101], the University of Helsinki student body, and the local community through social media advertisement."

> **Q32** [haque2026 | Results, "Neuronal LRTCs are correlated with ADHD symptoms"] "As LRTCs peak at criticality, they may exhibit a quadratic relationship with symptoms if the symptoms are associated with operating point shifts across the peak of the critical regime."

> **Q33** [haque2026 | Results, same paragraph] "We estimated the quadratic DFA-symptom correlations for the combined NC-ADHD cohort with the linear component regressed out (Fig. 5C)."

> **Q34** [haque2026 | Results, same paragraph] "In both tasks, β-band DFA exponents were negatively quadratically correlated with BIS (TSDT, R2 = -0.085, p = 0.044; Go/NoGo, R2 = -0.089, p = 0.037) and in the Go/NoGo also with ASRS scores (R2 = -0.14, p = 0.007) (Partial-quadratic correlation test, p < 0.05, FDR corrected)."

> **Q35** [haque2026 | Results, the paragraph before] "A post-hoc correlation test (Spearman’s rank correlation coefficient, p < 0.05) between the individual mean DFA exponents in the gamma frequency (47 − 52 Hz) and the ASRS and BIS scores revealed a significant positive linear correlation across individuals, this being robust for the Go/NoGo task (ASRS, R2 = 0.41, p = 0.002; BIS, R2 = 0.47, p = 0.001) (Fig. 5B)."

> **Q36** [haque2026 | title of Fig. 5] "ADHD symptom scores predict neuronal LRTCs with an inverted U-shaped curve."

> **Q37** [haque2026 | Discussion] "In contrast, in both tasks the β-band LRTCs were the strongest for the moderate BIS scores and in the Go/NoGo task also for the ASRS scores across the neurotypical and ADHD cohorts with inverted U-shaped (parabolic) correlations such that the largest LRTCs were associated with intermediate symptom scores, while conversely, low scores in neurotypical controls and high scores in the ADHD cohort were associated with smaller LRTCs."

> **Q38** [haque2026 | Discussion] "Overall, these results of correlations with LRTCs and symptom scores suggest that ADHD symptoms and their severity could be related to increases in excitation leading to shifts in the brain operating point from subcritical toward the super-critical phase."

> **Q39** [haque2026 | Discussion] "However, taking into account the limitations in the sample, other plausible mechanisms could also explain the results."

> **Q40** [haque2026 | legend of Fig. 1, the schematic of the hypothesis] "This shift towards the supercritical side of the critical-like regime predicts the severity of symptoms, with greater deviation from the critical peak corresponding to more severe symptoms."

| Claim of the thread | Verdict | Why |
|---|---|---|
| reports symptom severity with "both linear and quadratic correlations" to the individual's position in the critical regime (T11) | **Supported.** | Q29; the abstract's word is "critical phase". |
| "beta-band DFA negatively quadratically correlated with BIS, R2 = -0.085 and -0.089, p = 0.044 and 0.037" (T11) | **Supported**, with an omission. | Q34 in the version of record. The same sentence gives a third value the thread left out: ASRS in the Go/NoGo task, R2 = -0.14, p = 0.007. |
| "Touches hyperactivity" (T11, T12); "Hyperactivity rests on one cross-sectional study" (T15, T16) | **Not supported.** | The study has no measure of hyperactivity. Its two scores are the Barratt Impulsiveness Scale and the Adult ADHD Self-Report Scale (Q30), used as totals (Fig. 5 legend: "total ASRS and BIS scores"). In the main text the word occurs only in the name and the description of ADHD (abstract, Introduction). No subscale appears in the main text; the supplement was not read. |
| "Cross-sectional MEG" (T11, T14) | **Supported.** | One MEG session per participant, 34 adults with a diagnosis and 36 without (Q31); after exclusions 27 and 27 in one task and 28 and 28 in the other (Materials and methods, "Behavioral data analysis"). |
| "modest effect" (T11), "the effects are small" (T13), "quadratic R2 around 0.09" (T14, T16), "small quadratic effects" (T15) | **Supported in part.** | The three quadratic values are 0.085, 0.089 and 0.14 in size (Q34), so "around 0.09" leaves out the largest. The linear correlations in the gamma band are not small (Q35). |
| "a candidate, not a basis" (T11); "Named in the row as a candidate if a second source turns up" (T14, T16); "Hyperactivity is named as a candidate only" (T17) | **Not supported.** | Apart from not measuring hyperactivity, the study does not show a symptom that depends on the size of a departure whatever its direction. Its quadratic relation is of the neural measure on the symptom score: the measure is largest at intermediate scores (Q36, Q37), after the linear part is taken out (Q33). The authors read the symptoms as rising with a shift in one direction (Q29, Q38, Q40), and explain the curve by the measure peaking part of the way along that shift (Q32). |

**(c) What the study shows and how strong it is.** It shows that in a pooled sample of adults with and without an ADHD
diagnosis, impulsiveness and total ADHD self-report scores rise with gamma-band long-range temporal correlations of
MEG oscillations (Q35), and that beta-band correlations are largest at intermediate scores (Q34, Q37). It is one
sample, of 70 people before exclusions, measured once, with correlations pooled over cases and controls, no
intervention, quadratic values of 0.085 to 0.14 that pass a false-discovery correction, and the authors' own caution
(Q39). It is peer reviewed and recent. For the question the thread put to it, it is not weak evidence but evidence on
another question: it does not measure hyperactivity, and its curve has the symptom on the horizontal axis.

### 3.4 The four works named for the spread

> **Q41** [wei2023 | abstract, as Europe PMC renders it; PubMed writes the subscript as SD_BOLD_] "The standard deviation of blood oxygenation level-dependent signal (SDBOLD) obtained from resting-state fMRI was used to characterize neural variability."

> **Q42** [chen2025 | abstract, part of a sentence] "specifically increased variability across the trials of a psychological task within the subject itself, that is, intra-subject variability"

> **Q43** [zhang2016 | abstract] "We propose an intermediate (meso) scale analysis and characterize temporal variability of the functional architecture associated with a particular region."

> **Q44** [mirpour2026 | Methods, "Analysis of Inter-Individual Variability and Correlation with Motor Impairment"; a preprint, not peer reviewed] "First, to map inter-individual heterogeneity, the variance of the biomarker value across all subjects was calculated for each pixel in the spatio-spectral maps."

| Claim of the thread (T18) | Verdict | Why |
|---|---|---|
| "Wei 2023 (SD of BOLD over time)" | **Supported, on the abstract.** | Q41. The abstract does not spell out that the standard deviation is taken over the time series; that is what the measure is, and the full text was not read. |
| "Chen 2025 (intra-subject across trials)" | **Supported.** | Q42; the measure is the coefficient of variation of one person's response times, accuracy and ratings over trials. |
| "Zhang 2016 (temporal variability of functional architecture)" | **Supported, on the abstract.** | Q43, the abstract's own words. |
| "Mirpour 2026 preprint (deviations across patients)" | **Supported.** | Q44. The work is a preprint and is cited only with "not peer reviewed" beside it. |

### 3.5 The two results the thread did not name

> **Q45** [tian2024 | abstract as PubMed holds it, part of a sentence; a preprint, not peer reviewed] "the more diverse the firing rates of neurons in a population, the lower the effective dimension of population trial-to-trial covariability"

> **Q46** [zhangm2026 | abstract; a preprint, not peer reviewed] "Our framework requires \(2P\) latent dynamic variables with \(P\) variables describing mean population activity and \(P\) variables capturing within-population variability."

| Claim of the thread | Verdict | Why |
|---|---|---|
| "Everything the search returned is variability ACROSS TIME, ACROSS TRIALS or ACROSS SUBJECTS" (T18); "Everything I found is variability across time, trials or subjects" (T20) | **Supported in part.** | True of the four works it named. Not true of results [6] and [10] of its own search, which concern how unlike one another the units of a population are at one time (Q45, Q46). Neither relates that to a symptom, neither is about a molecular pathway, and both are preprints, so they change nothing about the case; the sentence is still inaccurate. |
| "Nothing found reaches dispersion across a pathway's members" (T4) | **Supported**, as a statement of what was found. | Nothing in the twelve results, read as abstracts, addresses it; nothing in the works this pass read does either. |
| "So the literature does not reach it" (T18); "The literature doesn't reach it" (T20); "The members' spread has no case" (T19) | **Not supported as put.** | One query on one service, twelve results read as abstracts and excerpts, worded about a neural population. That supports saying that this search found none. It does not support a statement about the literature. See 3.6. |

### 3.6 (d) Does anything read bear on dispersion across the members of a pathway?

In the works the thread cited: no. The four named for the spread measure variability over time (Q41, Q43), over
trials within a person (Q42) and across people (Q44). The dopamine works are about the level of stimulation of one
receptor. The nearest any of them comes is Floresco's point that a function depends on which receptor subtypes are
active together:

> **Q47** [flo2013 | section "PFC DA and cognition: a family of functions"] "Thus, PFC D1 receptor activity is of primary importance in mediating working memory, whereas, D1 and D2 receptors act either cooperatively or antagonistically to mediate functions related to behavioral flexibility and reward-related decision making."

That is a statement about which members act and in which sense. It is not a statement that an outcome depends on how
unevenly the members of a set move.

In the two unnamed results: they concern dispersion across the neurons of a population (Q45, Q46), not across the
members of a pathway, and neither ties it to a symptom.

On the absence itself. The repository's rule is that an absence is reported after a second source has been tried. This
pass was limited to searching by DOI, PMID and title, so it ran no search by topic. It named one literature from its
own prior knowledge and looked two of its works up by title; only their abstracts were read, and they are a lead, not
a finding:

> **Q48** [lead | abstract of Birchler and Veitia 2012, a review] "Gene balance effects are hypothesized to result from stoichiometric differences among members of macromolecular complexes, the interactome, and signaling pathways."

> **Q49** [lead | abstract of Papp, Pál and Hurst 2003] "According to what we term the balance hypothesis, an imbalance in the concentration of the subcomponents of a protein-protein complex can be deleterious. If so, there are two consequences: first, both underexpression and overexpression of protein complex subunits should lower fitness, and second, the accuracy of transcriptional co-regulation of subunits should reflect the deleterious consequences of imbalance."

So a peer-reviewed literature exists in which an outcome is held to depend on imbalance among the members of a
complex, and its review extends the hypothesis to signalling pathways. Its outcomes are fitness, quantitative traits
and aneuploid syndromes under changed gene dosage, largely in yeast, plants and flies. It says nothing about a symptom
in a person given a medication, and it has not been appraised for this decision. Whether it is a physiological case
for the spread is the owner's question. The reservation in row 9.158, which stands in the row at both commits, stays
true as written, since it is about what has been named:

> **Q50** [row | row 9.158, item (19)] "no physiological case for a symptom depending on how unevenly a module's members move has been named"

## 4. Journals and peer review

"MEDLINE" below means that the work's Europe PMC record carries the subset code IM (Index Medicus) and MeSH headings;
the saved records are under `saved/pages/` and `tools/index_status.py` prints the fields. The Springer Nature hosts
were answering HTTP 503 throughout this pass, so the own statements of the five journals they publish could not be
read; those rows rest on the index record and on what the article itself prints, and one of them on the record the
Directory of Open Access Journals holds for the journal.

| Work | Journal | Peer reviewed? | What that rests on |
|---|---|---|---|
| Vijayraghavan et al. 2007 | Nature Neuroscience | Yes | MEDLINE record (publication type Journal Article). The journal's own statement not read (host unavailable). |
| Floresco 2013 | Frontiers in Neuroscience, specialty section Decision Neuroscience | Yes | The article's own front matter: "Edited by: Jeff A. Beeler, The University of Chicago, USA" and "Reviewed by: Geoffrey Schoenbaum, University of Maryland School of Medicine, USA; Vincent Daniel Costa, National Institute of Mental Health, USA"; received 14 February 2013, accepted 4 April 2013. The journal's own statement, read 25 December 2026 (Q51). The record is in PubMed through PMC and is **not** MEDLINE-indexed (no subset code, no MeSH). A review article. |
| Floresco and Magyar 2006 | Psychopharmacology (Berl) | Yes | MEDLINE record (publication types Review, Journal Article). The journal's own statement not read (host unavailable). |
| Haque et al. 2026 | Translational Psychiatry | Yes | MEDLINE record, and the article's own line "Received 2025 Mar 4; Revised 2026 Jun 4; Accepted 2026 Jul 6". The journal's own statement not read (host unavailable). |
| Wei et al. 2023 | Molecular Psychiatry | Yes | MEDLINE record. |
| Chen et al. 2025 | Schizophrenia (Heidelb), ISSN 2754-6993, published by Nature Portfolio | Yes | The record the Directory of Open Access Journals holds for the journal (Q52), which gives the journal's review process and the address of the journal's own peer-review page. That page is on a host that was unavailable, so the journal's own statement was not read. The work's record is in PubMed through PMC and is **not** MEDLINE-indexed (no subset code, no MeSH). The article gives its history as received 25 November 2024 and accepted 28 June 2025. |
| Zhang et al. 2016 | Brain | Yes | MEDLINE record. The record carries an erratum (PMID 29917047), not read. |
| Mirpour et al. 2026 | Research Square, a preprint server | **No.** | PubMed's publication type "Preprint"; the DOI is that of version 1 of a preprint. Posted 12 January 2026, so within 18 months: kept, cited only with "not peer reviewed" beside it, with a follow-up note that falls due on 12 July 2027. The server's own page refused the reader (section 2.4). |

> **Q51** [frontiers | the journal's "About" page, https://www.frontiersin.org/journals/neuroscience/about, read 2026-12-25T06:35:14Z] "Manuscripts are peer-reviewed by the Associate Editors and Community Reviewers of the respective specialty section."

> **Q52** [doaj | the directory's record for the journal of ISSN 2754-6993, title "Schizophrenia", field `bibjson.editorial.review_process`, https://doaj.org/api/search/journals/issn%3A2754-6993, read 2026-12-25T06:54:05Z, SHA-256 81f8426329bf1653...5668] "Single anonymous peer review"

The works of sections 2.2 and 2.3: Cools and Arnsten 2022 (Neuropsychopharmacology) and Vijayraghavan, Major and
Everling 2017 (Front Neural Circuits) have MEDLINE records, and the 2017 article names its editor and two reviewers;
Arnsten, Wang and D'Esposito 2024 (Front Hum Neurosci) names its editor and three reviewers and is not MEDLINE-indexed;
Vijayraghavan, Major and Everling 2016 (Cell Rep), Birchler and Veitia 2012 (Proc Natl Acad Sci U S A) and Papp, Pál and
Hurst 2003 (Nature) carry MeSH headings in their PubMed records. Tian et al. is a preprint whose version 1 was posted
on 1 September 2024, more than 18 months ago, and neither the bioRxiv connector nor PubMed shows a peer-reviewed
version; under the repository's rule it is excluded, and nothing is asserted from it here beyond what it is about.
Zhang M et al. is a preprint of June 2026.

Licences were not verified by this pass; that step runs on Opus. What was met while reading: Europe PMC's licence
field reads "cc by" for Floresco 2013, Haque 2026, Chen 2025, the Mirpour preprint and the three open reviews, and
each of those articles prints a Creative Commons Attribution statement (version 3.0 for Floresco 2013, 4.0 for the
others that give a version). The four works read as abstracts are closed.

## 5. Other things the session should know

- **Entries for `docs/references.bib`.** The fields in section 1.2 were read from PubMed through the connector and
  agree with Europe PMC, with two disagreements to carry into the notes: Wei et al. 2023 has 17 authors in PubMed and
  OpenAlex and 18 in Europe PMC (a second "Wang Q"); and Haque et al.'s second author is "Hirvonen, Jonni" in PubMed
  where the thread's Consensus result had "Jorma Hirvonen". Each note should say what was held: the abstract only for
  Vijayraghavan 2007, Floresco and Magyar 2006, Wei 2023 and Zhang 2016.
- **The thread's first candidate was mania** (T23), and nothing was sourced for it.
- **Points in this report that the owner did not have when they ruled.** The thread told the owner that the 2007 study
  was "direct", that the curve "depends on how far the system moves, not which way", and that hyperactivity "rests on
  one cross-sectional study". Sections 3.1 and 3.3 qualify the first two and do not support the third. Whether any of
  that bears on the ruling is the owner's to say; this pass only reports what the works say.
- **Full texts still wanted**: Vijayraghavan et al. 2007 above all, since the ruling rests on it and only its
  abstract has been read by anyone in this chain.
- **Worth remembering, with where each was learned** (this pass cannot write to memory, and used nothing from it).
  From this pass's own requests on 25 December 2026: the robots files of `www.nature.com` and `link.springer.com`
  answered HTTP 503 from 06:22Z to at least 06:54Z; Europe PMC's `fullTextXML` answered HTTP 500, twice each, for
  two PMC records outside its open-access subset, so that answer may mean the record is not served there and not
  that the service is failing; `academic.oup.com` answered HTTP 403 to the reader; the Directory of Open Access
  Journals serves a journal's record by ISSN at
  `https://doaj.org/api/search/journals/issn%3A<ISSN>` with its review process, which the reader could read, and
  which is a second source for the peer review of an open-access journal that MEDLINE does not index; the PubMed
  connector returns nothing for a search on an exact title as a phrase, and finds the work by words of the title
  with the authors' names.

## 6. The mechanical check of the quotations

`python3 -I tools/check_quotations.py sourcing_report.md . <repository>/CLAUDE.md`, run from the pass's folder,
looks up every `Q` and `T` line in the saved file its key names, collapsing white space and changing nothing else, and
lists every other quoted passage of 30 characters or more that it cannot find in any saved file, in the thread's raw
events, in the progress log or in the repository's CLAUDE.md. Its result on the report as it stands: 76 numbered
quotations, none missing and none malformed; the 12 other passages it lists as found nowhere are each the report's
own words standing between two quotations on one line. A second script, `tools/check_inline_quotations.py`, pairs
the quotation marks paragraph by paragraph instead and looks up the 126 quoted passages that stand outside the
numbered lines: every one is found in a saved source, the thread, the decision row or the record as copied, the
repository's CLAUDE.md or this pass's log. Five of them are found only in the log and were read by eye: the reader
script's own messages, the publisher's outage sentence (which is in the saved copy of that answer) and a name as
PubMed's record gives it. Under the repository's rules this check is a mechanical step that may run on Opus; it was
run here as a script so that it can be run again. Whether each quotation supports what it is cited for is this
pass's judgement, made on Fable.

## 7. The row and the record as another session committed them while this pass ran

The checkout moved from 3b7f35a0 to f599e4fa during this pass: another session committed the rulings of 24 and 25
December in `6e8cc1cc` (06:24:49Z) and regenerated the pages in `f599e4fa` (06:28:34Z). Row 9.158 now carries the ruling
as item (23), and `docs/records/2026-12/owner_rulings_model_and_exam_rows_2026-12-25.md` carries the thread's sourcing
passage, almost in the thread's words, at lines 668 to 699. This pass changed neither; copies of both as that commit
holds them are `row_9_158_at_f599e4fa.txt` and `record_passage_at_f599e4fa.txt` in the pass's folder. Set against
section 3:

| Where, at f599e4fa | Its words | Against the sources |
|---|---|---|
| record, line 671 | "PubMed and Consensus were searched directly, with no subagent." | True and incomplete: what was read was abstracts and search excerpts, in 62 seconds (1.1), and the passage does not say so. |
| record, line 674 | "**The even statistic, how far a module moves regardless of direction: sourced.**" | Supported in part (3.1). What is sourced is an optimum for spatial working memory under prefrontal D1 stimulation, with impairment on both sides of it; no work read speaks of an effect regardless of direction. |
| record, lines 676 to 679 | the quotation from Vijayraghavan et al. 2007, and "It maps to the construct cognitive_impairment." | The quotation is exact, and it is that abstract's statement of earlier work, not the study's finding (Q1 to Q4). The mapping is the session's: the source speaks of spatial working memory. |
| record, lines 680 to 686 | the two quotations from Floresco, and "So the case is per symptom and never global, and the literature itself says so." | The quotations are exact but for the marks round inverted-U. The sentence is supported in part (3.2): Floresco's works separate cognitive functions and receptors and never speak of symptoms, and another review in the same literature calls such curves the rule in PFC (Q24). |
| record, lines 687 to 692 | "A weaker second candidate, which is why hyperactivity is a candidate and not a named construct" | Not supported (3.3). Haque et al. 2026 does not measure hyperactivity, and its curve has the symptom score on the horizontal axis. The two numbers are right; the third, ASRS R2 = -0.14, p = 0.007, is left out. |
| record, lines 694 to 699 | "Everything the search returned is variability across time, across trials or across subjects" and "so the literature does not reach it" | The first is wrong for two of the twelve results (3.5). The second is wider than one query of twelve results supports (3.6). "Mirpour 2026 preprint" stands without "not peer reviewed" beside it. |
| row 9.158, item (23) | "Hyperactivity is named as a candidate only." | As for lines 687 to 692: the one study read gives no basis for the candidacy. |
| row 9.158, item (23); record, line 14 and others | a masculine pronoun for the owner, in the clause on the sources asked for first and in the clause on the thread in which the rulings were given | The owner's pronouns are they/them (the repository's CLAUDE.md, "The owner"). |

None of the eight works has an entry in `docs/references.bib` at f599e4fa (searched by DOI). The record's sourcing
passage names no model for the reading; its header says that reasoning it marks as the session's "is a session's on
Opus and is not research".

## What the record may say

Six sentences, each tied to its quotation.

1. In prefrontal cortex, D1 receptor stimulation has an inverted-U dose-response on spatial working memory, with too
   little or too much impairing it; Vijayraghavan et al. 2007 state this in their abstract as a finding already
   observed across species, and the abstract is all of that paper that has been read. (Q1, Q2)
2. What that study itself showed is the same shape in single prefrontal neurons of behaving monkeys: low levels of a
   D1 agonist sharpened the neurons' spatial tuning and high levels reduced delay-related firing for all directions,
   an action mediated by cyclic AMP in monkeys and rats. (Q3, Q4; in its first author's later words, Q6)
3. The sources describe an optimum and not a curve that is symmetric about the resting state: the same stimulation
   "would either be expected to overstimulate these receptors (and impair good performance) or normalize levels of D1
   activity and improve performance". (Q18, with Q17 and Q7)
4. Floresco's reviews hold that the shape is well evidenced for D1 modulation of working memory and "is not
   necessarily shared by other receptors or across other PFC functions"; the functions they set against it, set
   shifting and risk-based decision making, are themselves cognitive. (Q14, Q15, Q20; Q21 from the abstract of
   Floresco and Magyar 2006)
5. Haque et al. 2026, the one study read for hyperactivity, measured impulsiveness and a total ADHD self-report score
   in 34 adults with a diagnosis and 36 without, and its quadratic relation is of a neural measure on those scores, so
   it gives no basis for naming hyperactivity. (Q30, Q31, Q34, Q37)
6. None of the works read addresses dispersion across the members of a pathway: the four the thread named for the
   spread measure variability over time, over trials within a person, or across people, one of them a preprint that is
   not peer reviewed. (Q41, Q42, Q43, Q44)

## What it may not say

- That the full text of Vijayraghavan et al. 2007 or of Floresco and Magyar 2006 was read, by the thread or by this
  pass; or that the thread read anything but abstracts and search excerpts.
- That Vijayraghavan et al. 2007 showed the behavioural inverted U, or showed it across species. The sentence quoted
  by the thread is that abstract's background; the study's own statement across species is about cyclic AMP in
  monkeys and rats.
- That the 2007 study is direct evidence for a symptom. It is evidence on the spatial tuning of single neurons under
  an agonist applied at the neuron.
- That the shape is sourced for cognitive impairment as a whole. It is sourced for spatial working memory under
  prefrontal D1 stimulation, and the same sources report other shapes for set shifting, for risk-based decision making
  and, in one of two monkey studies, for rule selectivity.
- That the effect "depends on how far the system moves, not which way", that the curve is symmetric, or that the
  unperturbed state sits at its optimum. No work read says any of these, and the 2007 study's own result is an
  improvement at low agonist levels.
- That the literature "forbids generalising" the shape, or simply that it "doesn't generalise". Floresco's wording is
  "not necessarily", and a review by the 2007 study's last author calls such curves "the rule, rather than
  exception, in PFC". Nor that the sources say "per symptom": Floresco's works speak of cognitive functions and
  receptors, never of symptoms.
- That Haque et al. 2026 touches hyperactivity, that hyperactivity "rests on" that study, or that the study is a
  candidate case for an even statistic. Nor that its quadratic effects are "around 0.09" without the third value,
  -0.14; nor that its supplement was read.
- That the literature holds no case for the spread, or "doesn't reach it". What can be said is what was searched: one
  query of twelve results, worded about a neural population and read as abstracts and excerpts, found nothing on it,
  and the works named do not address it. Two of the twelve results concern differences among the neurons of a
  population, and a literature on imbalance among the members of complexes and pathways exists and has not been
  appraised.
- Anything from the Mirpour preprint without "not peer reviewed" beside it and its follow-up note (posted 12 January
  2026, recheck due 12 July 2027); anything from the Tian preprint, posted more than 18 months ago with no
  peer-reviewed version found.
- Anything about the model's own objects as if a source had said it. Modules, graph nodes, a steady-state solve and
  the absolute value of a module's output are the project's; no work read mentions them, and the step from these works
  to an even statistic for one named symptom is the owner's ruling, not a finding of the sources.
