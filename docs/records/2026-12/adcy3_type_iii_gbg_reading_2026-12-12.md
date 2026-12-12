# Sheet No. 59 (row 9.97): what is read of the 1991 test of type III adenylyl cyclase with G beta gamma

Pass N59, Fable 5.2, 12 December 2026. Research record; it rules nothing and proposes options for the owner (section 5).
Progress log: `adcy3_type_iii_gbg_reading_2026-12-12.progress.md` beside this file. Saved pages and page images are in
the session scratchpad, `fable_queue_1212/N59_pages/` (not in git; listed in section 7).

**Corrected on 12 December 2026 after the check of substance** (`adcy3_type_iii_gbg_reading_2026-12-12.check.md`,
findings B1 and B2; Fable 5.2). Two things changed. The first writing concluded that the 1991 laboratory had dropped
its own negative for type III; that reading is withdrawn (section 1, Findings 1 and 5 and the Reading; section 4,
point 3). And the first writing took the laboratory's papers of 1992 to 1995 to be closed; two of them, Taussig et
al. 1994 and Taussig and Gilman 1995, are open by Crossref's licence entry and are now read (section 2), and two
more are named for the owner. The options and the suggestion of section 5 are as first written. Fix log:
`adcy3_type_iii_gbg_reading_2026-12-12.fix.progress.md` beside this file.

## 0. What was asked, and the standard

Row 9.97 holds GNB1 and GNG2 into ADCY3 (`inhibits`, on Diel et al. 2006) out of v5 under No. 59's option (b), "until
the 1991 test of type III is read: Sunahara et al. 1996, Table 2 (p. 468), first, then Tang and Gilman 1991 (PMID
1962211); then decided, and if neither gives the conditions the rows fall to option (c), held until a second source at
the level of the subunit agrees with Diel et al. 2006". The standard the row holds: an edge is added only where it can
be sourced; a positive cell-free test with purified, named protein counts (No. 63); transfected intact cells alone do
not; a gene is named only where a source names it for the step (CLAUDE.md, "No gene is chosen by analogy").

This pass was to (1) read Sunahara, Dessauer and Gilman 1996, Table 2 and its text, for type III, G beta gamma and the
conditions of Tang and Gilman's 1991 test; (2) search full texts for a later description of that test; (3) check once
that the automated routes to Tang and Gilman 1991 are still closed and read its abstract; then propose options.

Two paths in the brief did not exist and were replaced as follows. The owner's PDF is not at
`data/raw/supplied_papers/` in the main checkout; the byte-identical copy at
`.claude/worktrees/fable-queue-1208/data/raw/supplied_papers/pmid8725398_sunahara1996.pdf` was read (SHA-256
`a11ceaf57d08ba4d2bd50f9843167674ee6f7177c87cc73ec3867946f3368b4c`, the hash the manifest of 8 December gives). The
Opus licence record `fable_queue_1212/N62_licence.md` had not been written when this pass started (only its progress
log); see section 6.

## 1. Sunahara, Dessauer and Gilman 1996: what it says of type III and G beta gamma

Annu Rev Pharmacol Toxicol 36:461-480, PMID 8725398, doi 10.1146/annurev.pa.36.040196.002333. The PDF is a scan; every
quotation below was read from the page image (pdftoppm, 200 dpi), the OCR layer used only to find passages. Subscripts
and Greek letters are written out as on the page (Gsα, Gβγ).

**Table 2 (p. 468), "Type-specific regulation of mammalian adenylyl cyclases", in full for the rows that bear on this:**

| Regulator | Effect | AC subtype | Comments |
|---|---|---|---|
| Gsα | Stimulation | All | "Synergism with forskolin (ACII, IV, V, VI); not ACI"; "Synergism with Ca2+-CaM (ACI, III, VIII)" |
| Giα | Inhibition | "ACI, V, VI; not ACII" | "Effect on ACI is modest with Ca2+-CaM; poor with Gsα" |
| Gzα | Inhibition | "ACI, V" | |
| Goα | Inhibition | "ACI; not ACII, V, VI" | "See Giα" |
| Gβγ | Inhibition | "ACI; not ACV, VI" | |
| Gβγ | Stimulation | "ACII, IV; not ACV, VI" | "Dependent on Gsα" |
| Ca2+-CaM | Stimulation | "ACI, III, VIII" | "Synergism with Gsα; ACIII requires Gsα or forskolin" |

(The other rows are Forskolin, Ca2+, P-site analogues, PKC and PKA; none names type III apart from "All".)

**Finding 1. Table 2 says nothing of type III under G beta gamma, in either direction.** Type III is not among the
inhibited ("ACI"), not among the stimulated ("ACII, IV"), and not among the stated negatives ("not ACV, VI"). Nor
does type III appear under Giα, Gzα or Goα: apart from "All" it is named only in the Gsα comment and in the Ca2+-CaM
row. Every negative in the subtype column is for type II, V or VI ("not ACII"; "not ACII, V, VI"; "not ACV, VI",
twice), which with type I are the enzymes the laboratory had studied in Sf9 membranes (Taussig et al. 1994 tests types
I, II, V and VI; section 2). So the absence under Gβγ is the table's general silence on type III, not a negative that
was written in elsewhere and left out here. This review, from the laboratory of the 1991 paper and five years after
it, neither repeats "unaffected (type III)" (Gao and Gilman 1991) nor contradicts it, and its silence is not a sign
that the laboratory had withdrawn the 1991 statement (section 4, point 3).

**Finding 2. The text does not describe a test of type III with G beta gamma either.** The section "Regulation by βγ"
(pp. 469-470) names three types:
- type I, inhibited: "The G-protein βγ subunit complex is a reasonably potent and very efficacious inhibitor of type I
  adenylyl cyclase (31, 51–54), and the effect of βγ appears to be exerted directly on the enzyme (55)" (p. 469);
- types II and IV, conditionally stimulated: "Surprisingly, the βγ subunit complex exerts striking stimulatory effects
  when tested with type II and type IV adenylyl cyclase, and these effects are dependent on coincidental activation by
  Gsα (53, 56)" (p. 469). Reference 53 is "Tang W-J, Gilman AG. 1991. Type-specific regulation of adenylyl cyclase by
  G protein βγ subunits. Science 254:1500–3"; this sentence and the list "(31, 51–54)" are the only places it is cited.
- Elsewhere: "Gβγ is a better inhibitor of type I adenylyl cyclase with either activator, although βγ has no effect on
  the type V or type VI enzyme" (p. 471), and "The type I (and perhaps VIII) enzyme is best inhibited by Gβγ, with the
  most logical source of this inhibitor being either Gi or the very abundant Go" (p. 475).
The words "type III" do not occur in the section, and no sentence anywhere in the paper states a result for type III
with βγ (all 20 pages' OCR text searched for "type III", "ACIII" and the OCR's "111"/"ID" renderings, each hit read on
the image).

**Finding 3. Nothing of the conditions of the 1991 test.** The paper does not say which cells or membranes, which βγ
preparation or which stimulus Tang and Gilman used, for type III or for any type. The nearest general statement is of
Gsα tests, not βγ: "The majority of these studies have been performed by reconstitution of membranes from cells
expressing defined subtypes of the enzyme with activated (GTPγS-bound) Gsα" (p. 468). On the βγ used in that
laboratory it says only that "Most combinations of β and γ subunits tested have similar abilities to inhibit or
activate type I or type II adenylyl cyclase (57)" (p. 470; ref. 57 is Iñiguez-Lluhi et al. 1992).

**Finding 4. What it does say of type III bears on the stimulus question.** "The effects of Ca2+-CaM on type III
adenylyl cyclase are less dramatic and require low micromolar concentrations of the activator in addition to the
coincidental presence of activated Gsα or forskolin (66)" (p. 471; ref. 66 is Choi, Xia and Storm 1992, Biochemistry
31:6492–98), and Table 2's "ACIII requires Gsα or forskolin". So by this review a calmodulin-stimulated type III
without Gsα is a forskolin-stimulated one, which is the condition of Diel et al. 2006's Fig. 5B (forskolin, calmodulin
and Ca2+, no Gsα).

**Finding 5. Figure 3 (p. 474) groups type III with the inhibited enzymes, as a drawing only.** Its first panel is
labelled "ACI, ACIII, ACVIII" and draws a minus arrow into that box from the βγ of a receptor coupled to "αi/o" (and
another from αi/o itself). The legend is "Patterns of regulation of adenylyl cyclase activity. (See text for
discussion.)", and the text it points to classes the three as "Ca2+-CaM–stimulated enzymes that are activated
synergistically by Ca2+-CaM and Gsα (types I, III, and VIII)" (p. 473) and names only "type I (and perhaps VIII)" for
the βγ inhibition (p. 475). A panel-level arrow for a group of three is not a statement that type III was tested; it
is recorded because it is the one place in the paper where βγ and type III share a picture. It cannot be read as the
laboratory having seen type III inhibited. The same panel draws the αi/o inhibition onto the group as well, which
Table 2 gives, within the group, for type I only; the panel extends type I's pattern to the class. And a year
earlier the same laboratory wrote "Inhibition of adenylyl cyclases by βγ is confined for now to the type I enzyme"
and that types III, IV and VIII "have been studied less extensively" (Taussig and Gilman 1995; section 2).

**A point for the session about row 9.97's own wording (not this pass's to change).** The row says G beta gamma's
"inhibition of AC1, AC3 and AC8 carries no Gs condition and becomes plain negative edges at full weight, driven by
Gi/o-derived G beta gamma (Sunahara 1996, p. 469)". Page 469 supports the Gi/o origin for type I only ("only low
concentrations of βγ can be achieved by activation of Gsα, while substantially higher concentrations can be obtained
by activation of Gi or Go", said of type I), and p. 475 adds "and perhaps VIII". The class "AC1, AC3, AC8" is Dessauer
et al. 2017's (Table 3, citing Diel et al. 2006 for AC3), not Sunahara's.

**Reading.** The first of No. 59's two reads is done and it does not give the conditions. It adds no evidence on the
disagreement either: the 1996 summary is silent on type III under every regulator but Gsα and Ca2+-CaM, and the
laboratory's own texts of 1994 and 1995 (section 2) say why, type III being among the types "studied less
extensively" (Taussig and Gilman 1995).

## 2. The full-text search for a later description of the 1991 test

**Result: no text that could be read describes a test of type III with G beta gamma by name. One later text of the
1991 laboratory, Taussig et al. 1994, describes the tests of that period in general form (membranes of Sf9 cells;
forskolin, calmodulin, Gsα and βγ) without naming type III, which is an inference toward the preparation and not a
reading of it. Two reviews hold the right words and could not be read, and two more papers of the laboratory are
open by licence and were not served.** The search owed since 8 December was run; it is bounded, not exhaustive, and
what stopped it is listed. (As first written on 12 December 2026 this result read "none found in any text that could
be read"; that left out the two Journal of Biological Chemistry texts in the last table of this section, and was
corrected the same day after the check of substance, B2.)

| Route, 12 December 2026 (UTC) | What was asked | What came back |
|---|---|---|
| Europe PMC REST search, full text (`www.ebi.ac.uk`, documented API, paced above 1 s, read with `experiments/read_public_page.py`), 15:22 | (i) "type III" AND "adenylyl cyclase" AND "beta gamma" AND "Tang and Gilman" AND (unaffected / not affected / insensitive / no effect) | 2 records: Birnbaumer 2007 (PMID 17258171, PMC1993906) and a fission-yeast paper (not relevant) |
| same, 15:22 | (ii) articles citing PMID 1962211 that hold type III / ACIII / AC3 and an unaffected-type word, full text in Europe PMC | 36 records |
| same, 15:22 | (iii) "Tang and Gilman" AND (type III adenylyl cyclase / ACIII / AC3) AND (βγ / beta gamma) | 13 records |
| PubMed connector, search | (type III AC terms) AND (beta gamma terms) | 7 records; the four not already in the records (PMIDs 11549699, 21209212, 11604549, 12711600) opened by abstract: none tests purified βγ on AC3 |
| Consensus connector, search, three queries | type III with βγ, Sf9, Gsα, calmodulin; "βγ subunits had no effect on type III adenylyl cyclase (Tang and Gilman 1991)"; type III in Sf9 membranes | 19, 30 and 29 papers. No new test of type III with βγ. The only excerpt joining AC3, βγ and Tang and Gilman 1991 is Khanppnavar et al. 2024's list, already in the cyclase record |

Full texts asked for, from the three lists (reviews and the papers most likely to restate the test):

| Work | Route and answer | Read? | What it says of type III and βγ |
|---|---|---|---|
| Sadana and Dessauer 2009 (PMID 18948702, PMC2790773, doi 10.1159/000166277) | PubMed connector: "PMC sent no full text". NCBI BioC service: 429, retried, then served in full | **Yes** (author manuscript in BioC, 92 passages) | Table 1 lists AC3 with "Gβγ" under inhibitory G-protein regulators. No sentence describes a test of AC3 with βγ; Tang and Gilman 1991 is not cited for AC3 in any sentence |
| Smrcka 2008 (PMID 18488142, PMC2688713) | BioC: served | **Yes** (112 passages) | No sentence joining type III or AC3 with βγ |
| Boran, Chen and Iyengar 2011 (PMID 21596131, PMC3115457) | PubMed connector: served | **Yes** | "Gβγ activates AC2, AC4, and AC7 [6-12] in the presence of Gαs or forskolin but inhibits AC1, AC3 and AC8 [12-15]"; nothing on the 1991 test |
| Khanppnavar et al. 2024 (PMID 38351373, PMC10933263) | Europe PMC fullTextXML: served | already read 28 November and 8 December | cites "Tang and Gilman, 1991" inside the list for "AC1, AC3, AC8 being inhibited by Gβγ", which is not what the 1991 abstract or Gao and Gilman 1991 say of type III; no description |
| Maghsoudi et al. 2024 (PMID 38633617, PMC11021717) | BioC: served | **Yes** | nothing joining AC3 and βγ |
| **Birnbaumer 2007** (PMID 17258171, PMC1993906, doi 10.1016/j.bbamem.2006.12.002) | PubMed connector: "PMC sent no full text for PMC1993906"; Europe PMC fullTextXML: HTTP 500 on each of three requests (15:23 to 15:24, waits of 12 and 24 s between them); BioC: "No result can be found"; `pmc.ncbi.nlm.nih.gov`: a check that the visitor is human (refusal) | **No** | Europe PMC's index says its full text holds both "Tang and Gilman" and "type III" |
| **Halls and Cooper 2011** (PMID 21123395, PMC3003456, doi 10.1101/cshperspect.a004143) | PubMed connector: no full text; BioC: no result; publisher (`cshperspectives.cshlp.org`): 403 | **No** | Europe PMC's index says its full text holds "Tang and Gilman", "AC3", "Gβγ" and "Diel" together |
| Wittpoth et al. 1999 (PMC22246); Baker et al. 1999 (PMC6782385); Sossin and Abrams 2009 (PMC2855279); Ostrom et al. 2022 (PMC8759965); Johnstone et al. 2018 (PMC5820540); Baldwin et al. 2019 (PMC6399577); Yoshimura and Cooper 1992 (PMC49574); Jiang et al. 2008 (PMC2516994); Mahadeo et al. 2007 (PMC1783842) | PubMed connector (first four) and BioC (all): not served; `pnas.org` and `www.jneurosci.org` 403 | No | not read |

The Consensus full-text tool was not used for the unread candidates: CLAUDE.md permits it for a paper whose publisher
refused the reader only where the article's own licence is an open one, and Europe PMC flags these as not open access
(their licences are not verified; that is Opus work). Not tried: Tang and Gilman 1992 (Cell 70:869-72), for which
Crossref holds a text-mining licence entry only (doi 10.1016/0092-8674(92)90236-6, the check's saved record), and
Iyengar 1993 (FASEB J 7:768-775), whose licence was not looked up. The owner's PDFs of Taussig et al. 1994 and
Dessauer et al. 2017, supplied in October and November, are not on this disk; the records of their readings (row
9.97's moved text; `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md`) hold no description of the type
III test.

**Two texts of the 1991 laboratory in the Journal of Biological Chemistry (read on 12 December 2026, after the check
of substance, B2).** As first written, this section listed Taussig and Gilman 1995 under "Not tried at all, as closed
journals of 1992 to 1995 with no PMC copy" and took Taussig et al. 1994 by its abstract. That was wrong for this
journal. Crossref's record for each holds a licence entry for the version of record,
`http://creativecommons.org/licenses/by/4.0/`: start 2020-10-24 for Taussig et al. 1994
(`https://api.crossref.org/works/10.1016/s0021-9258(17)37574-9`) and 2020-11-10 for Taussig and Gilman 1995
(`https://api.crossref.org/works/10.1074/jbc.270.1.1`). That is recorded as read; writing the licence cells is Opus
work (section 6). The publisher's site, `www.jbc.org`, is closed to the reader by its robots file (asked again at
16:11 UTC, refusal respected), so the Consensus full-text tool is a permitted route for both, and it served both.
Its texts are OCR renderings and not the version of record, and the one of the 1994 paper begins partway through
the introduction (no title, abstract or opening sentences). No second rendering was at hand (Europe PMC holds no full
text of either, by the check; the owner's PDF of the 1994 paper is not on this disk), so **each quotation in the table
below is from one rendering and is owed a check against the publisher's PDF**. The renderings write βγ as "P y", "Py",
"by", "(31'" or "{3y", Gsα as "G,," or "GB,", and III and II as "I11" and "I1", among other marks; the Greek letters,
subscripts and roman numerals in the quotations are this pass's reading of those marks, as they were the check's.

| Work | Sentence | What it bears on |
|---|---|---|
| Taussig, Tang, Hepler and Gilman 1994, J Biol Chem 269:6093-6100 (PMID 8119955), introduction | "The G protein βγ subunit complex inhibits type I adenylyl cyclase, but it greatly potentiates Gsα-mediated activation of the type II and IV enzymes; the other forms of adenylyl cyclase are relatively insensitive to βγ (9, 19, 21)" | The 1991 negative, carried by the laboratory three years on, in general form and with no type named; "relatively insensitive" is weaker than "unaffected". In the paper's reference list 21 is Tang and Gilman 1991 (the number is printed in the rendering); Gao and Gilman 1991 is ninth and Tang, Krupinski and Gilman 1991 nineteenth by position |
| same, introduction | "Toward this end we have expressed each isoform of adenylyl cyclase in Sf9 cells using the recombinant baculovirus system. We have used membranes derived from these cells to assess the regulatory properties of individual adenylyl cyclases with respect to interactions with forskolin, calmodulin, Gsα, and G protein βγ subunits (9, 19, 21)" | Preparation and stimuli of the laboratory's tests of that period, in general form. The sentence covers three papers and "each isoform"; it does not say that type III was among those expressed in Sf9 cells in 1991 |
| same, methods | "Baculoviruses encoding types I, II, and V adenylyl cyclase have been described previously (19,21,23)" | The viruses this paper credits to earlier work (its references 19, 21 and 23; 21 is Tang and Gilman 1991) are for types I, II and V; none for type III is mentioned. This limits the inference from the sentence above |
| same, methods | "G protein βγ subunits were purified from bovine brain as described by Sternweis and Robishaw (31)" | The βγ of the 1994 paper (a brain mixture, not a named dimer). Consistent with PubMed's "Cattle" index term on the 1991 record (section 3) and no more than that |
| same, discussion | "(Type III is similar to type I in that it is activated by Ca2+/calmodulin, but other information is incomplete.)" | The laboratory's own account of how much was known of type III in 1994 |
| Taussig and Gilman 1995, J Biol Chem 270:1-4 (PMID 7814360), a minireview | "Inhibition of adenylyl cyclases by βγ is confined for now to the type I enzyme. Notably, however, when the effects of βγ on other isoforms were tested, surprising stimulatory effects were observed with type II (25) and type IV (10) adenylyl cyclases." | In 1995 the laboratory knew βγ inhibition for type I only. Which "other isoforms" were tested is not said. The text itself names (25) as Tang and Gilman ("the observation of Tang and Gilman (25), discussed above, that βγ activates type II adenylyl cyclase"); the rendering carries no reference list |
| same | "Types III, IV, and VIII have been omitted from Fig. 2 because they have been studied less extensively." | Why type III is missing from the laboratory's summaries of 1995 and, by extension, of 1996 |
| same | "Regulation of types V and VI adenylyl cyclase by βγ has not been detected." | The negatives the laboratory states by name are for types V and VI, as in Table 2 of the 1996 review |

Neither text has a sentence that joins type III and βγ. Every occurrence of type III in the two renderings was read
(two sentences in the 1994 paper, four in the 1995 one): they concern calmodulin, sequence relationship, the olfactory
neuroepithelium and the omission from Fig. 2. Neither gives the membranes, the stimulus or the βγ of a test of type
III.

**Still unread, and open by Crossref's entry for the version of record (CC BY 4.0), so the owner can open them at the
publisher:** Taussig, Quarmby and Gilman 1993 (J Biol Chem 268:9-12, PMID 8416978, doi 10.1016/s0021-9258(18)54106-5;
entry start 2020-10-14) and Iñiguez-Lluhi et al. 1992 (J Biol Chem 267:23409-17, PMID 1429682, doi
10.1016/s0021-9258(18)50106-x; entry start 2020-11-04). The Consensus tool answered for each, asked again in this
round, "no full text: open access, but Consensus holds no text for it"; `www.jbc.org` is closed by robots. Both are
in `docs/references.bib` by abstract only (`taussig1993regulation`, `iniguezlluhi1992g`). By their abstracts the
first is on purified types I and II and the second on recombinant dimers tested on types I and II, so neither is
likely to hold a test of type III; that is a guess from abstracts, not a reading.

**Reading.** Later literature that could be read carries one of two lists (AC3 inhibited, citing Diel et al. 2006; or,
before 2006, type III not affected, or "the other forms" than types I, II and IV "relatively insensitive") and never
the conditions of a test of type III by name. The nearest is Taussig et al. 1994's general sentence, which points to
membranes of Sf9 cells without saying that type III was among them. A failed source is not a finished search: the
two reviews above are named so the owner can open them (both are free to read in PubMed Central in a browser), or so
a later pass can retry Europe PMC and BioC, and the two Journal of Biological Chemistry papers of 1992 and 1993 are
named for the same reason.

## 3. Tang and Gilman 1991: routes checked once, abstract read

Science 254(5037):1500-3, PMID 1962211, doi 10.1126/science.1962211. Not supplied. Every automated route is still
closed on 12 December 2026 (about 15:25 UTC):

| Route | Answer |
|---|---|
| PubMed connector, link to PubMed Central | none (no PMC id) |
| Consensus connector, full text by DOI | "blocked: not open access, retracted, or no open-access copy held" |
| OpenAlex (`api.openalex.org/works/doi:10.1126/science.1962211`) | `is_oa` false, `oa_status` "closed", no repository copy; locations: Science, PubMed |
| `doi.org` to the publisher | redirects to `www.science.org/doi/10.1126/science.1962211`, disallowed by the site's robots file (a refusal, respected) |
| Unpaywall | HTTP 422: the service wants an e-mail parameter, which is not sent (nothing of the owner's goes into a request); not a reading |
| Europe PMC | holds the PubMed record only (it is the cited work in search (ii)); no full text |

**The abstract, read through the PubMed connector and saved** (`tang_gilman_1991_pubmed_abstract.txt`): "G protein
beta gamma subunits have been found to have regulatory effects on certain types of adenylyl cyclase. In the presence
of Gs alpha, the alpha subunit of the G protein that activates adenylyl cyclase, one form of adenylyl cyclase was
inhibited by beta gamma, some forms were activated by beta gamma, and some forms were not affected by beta gamma."
It names no type, no cells and no βγ preparation. PubMed's MeSH terms for the record include "Cattle", "Rabbits" and
"Recombinant Proteins"; index terms, not statements of the paper, and they do not say which applies to type III.

So of the three conditions asked for, the abstract gives one in general form: the stimulus under which the three
outcomes are reported is Gsα. Which forms were "not affected", in which membranes, with which βγ, is in the article
only. That type III is among the unaffected is Gao and Gilman 1991's sentence (the cyclase record, 2.1).

## 4. Where this leaves the two statements about type III

| | Diel et al. 2006 (PMID 16275644) | The 1991 statement |
|---|---|---|
| Says | "ACIII was not neutral but was inhibited by Gβγ" | type III "unaffected" (Gao and Gilman 1991, discussion, no reference); "some forms were not affected" (Tang and Gilman 1991, abstract, no type named) |
| Preparation | Sf9 membranes expressing ACIII; purified recombinant bovine Gβ1γ2 | **not read** for type III. In general form only: membranes of Sf9 cells expressing "each isoform" (Taussig et al. 1994, of three 1991 papers together, type III not named; an inference, section 2) |
| Stimulus | forskolin, calmodulin and Ca2+ (Fig. 5B); "as well as by forskolin (not shown)"; no Gsα | "In the presence of Gs alpha" (abstract, said of all three outcomes) |
| What the 1991 laboratory wrote afterwards | not applicable | 1994: "the other forms of adenylyl cyclase are relatively insensitive to βγ (9, 19, 21)", and of type III "other information is incomplete" (Taussig et al. 1994). 1995: βγ inhibition "confined for now to the type I enzyme"; types III, IV and VIII "studied less extensively" (Taussig and Gilman 1995). 1996: Table 2 gives type III no entry under βγ, nor under Giα, Gzα or Goα (section 1). So: carried in general form in 1994, never for type III by name, and not withdrawn |
| Carried by later reviews | yes (Dessauer et al. 2017 Table 3; Sadana and Dessauer 2009 Table 1; Boran et al. 2011; Khanppnavar et al. 2024) | no review read after 2006 repeats it |

What this pass adds to the answer filed for No. 59:

1. **The conditions of the 1991 test are still unread for type III.** Sunahara et al. 1996 does not give them; no
   later paper that could be read gives them for type III by name; the article is closed. Taussig et al. 1994 gives
   the laboratory's tests of that period in general form: membranes of Sf9 cells expressing "each isoform", assessed
   with "forskolin, calmodulin, Gsα, and G protein βγ subunits", on references to Gao and Gilman 1991, Tang, Krupinski
   and Gilman 1991 and Tang and Gilman 1991 (section 2). That makes Sf9 membranes the likely preparation, as an
   inference and not a reading: the sentence covers three papers and does not name type III, and where the same paper
   credits earlier work with baculoviruses (its references 19, 21 and 23) they are for types I, II and V, with none
   for type III mentioned. That type III was tested cell-free in 1991 at all is itself unread; it rests on Gao and
   Gilman's unreferenced clause and on this general sentence.
2. **The stimulus difference stands as the best-supported reading, still as an inference.** The abstract puts the
   "not affected" outcome under Gsα; Sunahara et al. 1996 says calmodulin acts on type III only with "activated Gsα
   or forskolin" present; Diel's inhibition was measured with forskolin and calmodulin and no Gsα. Nothing read tests
   βγ on type III driven by Gsα after 1991, and nothing read tests it with forskolin or calmodulin before 2006. The
   two results are therefore not shown to conflict under one stimulus, and not shown to agree.
3. **The laboratory's later texts neither withdraw the 1991 negative nor repeat it for type III by name.** (As first
   written on 12 December 2026 this point said the negative had not been maintained by its own laboratory, on Table
   2's omission and Figure 3's drawing, and offered that as the only new evidence on the disagreement. The check of
   substance, B1, showed that it does not hold, and it is withdrawn.) Table 2 is silent on type III under Giα, Gzα and
   Goα as well as under βγ, so the omission is general (section 1, Finding 1). In 1994 the laboratory still wrote
   that "the other forms of adenylyl cyclase are relatively insensitive to βγ (9, 19, 21)", citing Tang and Gilman
   1991, and of type III that "other information is incomplete"; in 1995 that βγ inhibition "is confined for now to
   the type I enzyme" and that types III, IV and VIII "have been studied less extensively"; in 1996 "type I (and
   perhaps VIII)". The 1996 silence is explained by the laboratory's own words of the year before, and Figure 3's
   group arrow is not evidence that the laboratory had seen type III inhibited. What these texts do suggest, as an
   inference of the same kind as point 2 and no stronger: the 1991 "unaffected" for type III was a thinly studied
   observation, reported under Gsα. Nothing found in this pass counts against the 1991 statement.
4. **No second source at the level of the subunit was found** for Gβ1γ2 inhibiting AC3 (the condition of option (c)).
   The reviews that list the inhibition all rest on Diel et al. 2006.

## 5. Options for the owner: what the ADCY3 rows of 9.97 should say

Nothing here is ruled. The standard is row 9.97's: an edge only where sourced; a positive cell-free test with
purified, named protein counts (No. 63); transfected intact cells alone do not; no gene by analogy. Under that
standard the two candidate rows are GNB1 into ADCY3 and GNG2 into ADCY3, both named by Diel et al. 2006 ("Recombinant
bovine Gβ1γ2"), tier "cell-free on membranes" (Sf9 membranes, purified dimer), one source. No other gene is proposed:
GNG13, the gamma beside AC3 in olfactory neurons (Li et al. 2013, the answer to No. 59), is tested on AC3 by no source.

No. 59 as ruled reads: hold until the 1991 test is read, Sunahara first, then Tang and Gilman; "if neither gives the
conditions the rows fall to option (c)". Sunahara does not give them. Tang and Gilman has been read by abstract only,
so whether the fall to (c) has happened is itself the first thing to settle.

**Option 1. Stay on (b): the rows stay held, and the owner supplies Tang and Gilman 1991.** The ADCY3 rows say: "held
out of v5; Sunahara et al. 1996, Table 2 (p. 468), read 12 December 2026, has no βγ entry for type III; Tang and Gilman
1991 unread beyond its abstract". What to look for in the article, so the read is one sitting: the figure or table
with type III; which membranes (Sf9 or another cell); the stimulus in that assay (Gsα·GTPγS alone, or also forskolin
or calmodulin); the βγ preparation (bovine brain mixture or a recombinant dimer) and its highest concentration.
Cost: ADCY3 has no G beta gamma edge until then. Nothing is built.

**Option 2. Take the fall to (c) now.** Treat the article as unreachable by a session and the condition "neither
gives the conditions" as met on what can be read. The rows are then held until a second source at the level of the
subunit agrees with Diel et al. 2006; none exists in what was searched, so in practice ADCY3 takes no G beta gamma
edge and says so, as ADCY4 does under No. 61, with the difference that here the genes are named and the hold is for
want of agreement, not for want of a gene. The rows say: "no edge: one cell-free source (Diel et al. 2006, Gβ1γ2,
forskolin- and calmodulin-stimulated enzyme); an earlier statement of no effect under Gsα (Gao and Gilman 1991; Tang
and Gilman 1991, abstract); conditions of the earlier test unread; no second subunit-level source".

**Option 3. Accept the two rows now, `inhibits`, with the disagreement and the condition on the row** (option (a) of
the sheet, which No. 63 as since ruled permits: a cell-free test with purified, named protein counts as sourced).
Each row carries: tier "cell-free on membranes"; "one source"; "inhibition shown on a forskolin- and
calmodulin-stimulated enzyme, not tested with Gsα"; "a source disagrees: type III 'unaffected' (Gao and Gilman 1991),
reported under Gsα (Tang and Gilman 1991, abstract); conditions unread"; and Sunahara et al. 1996's silence. Two
sub-choices for the evidence family of 9.57: (3a) status supported on one source; (3b) status contradicted with a low
prior, the form No. 64 gave GNB5 into ADCY1. The physiological cost of Option 3 is the one the answer to No. 59
stated: in a cell AC3 is driven by Gαolf or Gαs, the one activator under which the only report is "not affected", and
row 9.97's design gives this class "plain negative edges at full weight" with no Gs condition; 3b lowers the weight of
that risk through the prior, 3a does not.

**Option 4. No edge** (option (d)), the row saying why as in Option 2 but closed and not held.

**This pass's suggestion, for the owner to accept or refuse.** Option 1 if the owner can get the article (one read
closes the question the ruling asked, and the reading in section 4 says exactly what to look for); otherwise Option 2,
which is what the ruling of 8 December already says happens when the conditions are not found. Option 3 is not
suggested: it would put into the graph, unconditionally, an inhibition whose only test used the non-physiological
activator, against the project's rule that the version closest to physiology is used; if the owner prefers an edge
now, 3b is the form that says so on the edge. No option here adds a learned parameter.

## 6. Works relied on, the copy read, and licence (for the session; licence and bibliography entries are Opus work)

| Work | Identifier | Copy read by this pass | Licence, as found by others or not yet |
|---|---|---|---|
| Sunahara, Dessauer and Gilman 1996, Annu Rev Pharmacol Toxicol 36:461-80 | PMID 8725398; doi 10.1146/annurev.pa.36.040196.002333 | owner's PDF (scan), pp. 468-471, 473-475 from page images; SHA-256 `a11ceaf5...3368b4c` | Opus record `fable_queue_1212/N62_licence.md` (12 December 2026): "Copyright © 1996 by Annual Reviews Inc. All rights reserved"; no open licence; short attributed quotation only. Section 1 above quotes seven rows of Table 2; the session may prefer to cut that to the three rows that name type III or βγ |
| Tang and Gilman 1991, Science 254:1500-3 | PMID 1962211; doi 10.1126/science.1962211 | abstract only (PubMed connector) | none found on 8 December (the answer to No. 59); OpenAlex closed; one abstract sentence quoted |
| Sadana and Dessauer 2009, Neurosignals 17:5-22 | PMID 18948702; PMC2790773; doi 10.1159/000166277 | author manuscript, NCBI BioC service, in full | **not verified**; Europe PMC flags it not open access; only the content of one table row is reported, no sentence quoted |
| Boran, Chen and Iyengar 2011, Cell Signal | PMID 21596131; PMC3115457; doi 10.1016/j.cellsig.2011.05.002 | author manuscript, PubMed connector full text | **not verified**; one sentence quoted |
| Smrcka 2008, Cell Mol Life Sci | PMID 18488142; PMC2688713; doi 10.1007/s00018-008-8006-5 | author manuscript, BioC | not verified; nothing quoted (a negative: no relevant sentence) |
| Maghsoudi et al. 2024 | PMID 38633617; PMC11021717 | BioC | not verified (flagged open access by Europe PMC); nothing quoted |
| Khanppnavar et al. 2024, EMBO Rep | PMID 38351373; PMC10933263; doi 10.1038/s44319-024-00076-y | Europe PMC fullTextXML (and the Consensus excerpt) | CC BY 4.0 per the cyclase record |
| Diel et al. 2006; Gao and Gilman 1991; Li et al. 2013 | PMIDs 16275644, 1946437, 23637188 | **not re-read**; quoted from the cyclase record and the answer to No. 59 | as those records give them |
| Birnbaumer 2007; Halls and Cooper 2011 | PMIDs 17258171, 21123395 | **not read** (index hits and abstracts only) | not verified |
| Taussig, Tang, Hepler and Gilman 1994, J Biol Chem 269:6093-6100 | PMID 8119955; doi 10.1016/s0021-9258(17)37574-9 | Consensus full-text tool, all it serves (an OCR rendering, 48,461 characters, beginning partway through the introduction; read by the check and again in the fix round, 12 December 2026). The owner's PDF, read on 26 October 2026 (`taussig1994bidirectional`), is not on this disk | **cell owed (Opus)**. Read, not verified by this pass: Crossref's record `https://api.crossref.org/works/10.1016/s0021-9258(17)37574-9` holds a licence entry for the version of record, `http://creativecommons.org/licenses/by/4.0/`, start 2020-10-24. Five sentences quoted, from one rendering |
| Taussig and Gilman 1995, J Biol Chem 270:1-4 | PMID 7814360; doi 10.1074/jbc.270.1.1 | Consensus full-text tool, all it serves (an OCR rendering, 25,999 characters, without the reference list; read by the check and again in the fix round) | **cell owed (Opus)**. Read, not verified by this pass: Crossref's record `https://api.crossref.org/works/10.1074/jbc.270.1.1` holds a licence entry for the version of record, `http://creativecommons.org/licenses/by/4.0/`, start 2020-11-10; by the check, OpenAlex gives `is_oa` true and licence `cc-by` and Europe PMC "cc by". Four sentences quoted, from one rendering |
| Taussig, Quarmby and Gilman 1993; Iñiguez-Lluhi et al. 1992 | PMIDs 8416978, 1429682; doi 10.1016/s0021-9258(18)54106-5, 10.1016/s0021-9258(18)50106-x | **not read** (not served by the Consensus tool; publisher closed by robots); abstracts as held in `docs/references.bib` | Crossref vor entries CC BY 4.0, start 2020-10-14 and 2020-11-04, as read in the check's saved records; the first is already recorded in the note of `taussig1993regulation` |

Bibliography: `sunahara1996complexity`, `sadana2009physiological`, `tang1991type`, `taussig1994bidirectional`,
`taussig1993regulation` and `iniguezlluhi1992g` are already in `docs/references.bib` (grep, this worktree). Taussig
and Gilman 1995 has no entry, and one is owed (Opus work; the note's account of what was read is in section 2 here).
The note of `sadana2009physiological` may want a line that its author manuscript was read in full through NCBI's
BioC service on 12 December 2026.

## 7. Saved pages (session scratchpad, `fable_queue_1212/N59_pages/`; not in git)

| File | What |
|---|---|
| `sunahara1996_pdfp{7,8,9,10,11,13,14,15}-NN.png` | page images of the owner's PDF (PDF page = printed page minus 460), pdftoppm 200 dpi; SHA-256 of each in `sunahara_png_sha256.txt`. The OCR text files beside them (`..._ocr.txt`) and the images carry the download stamp of the owner's access route in the margin; they stay out of git |
| `tang_gilman_1991_pubmed_abstract.txt` | PubMed record and abstract of PMID 1962211, with the two connector answers (SHA-256 `757ea365...528fedc`) |
| `93842b8cc3301476.txt` | OpenAlex record for the DOI (closed) |
| `6f29c57a2c2dca80.txt`, `0ee1a7eef6192717.txt`, `ef42b6adcbde7c7c.txt`, `438dea88b9e0f6a7.txt` | Europe PMC searches (i), (i) repeated, (ii), (iii) |
| `d11863f4d6f41ed9.txt`, `56f8371fc212e94e.txt`, `0b64a319f0d52dc5.txt` | Europe PMC index queries on Birnbaumer 2007 and Halls and Cooper 2011 |
| `cb576e8058d6d587.txt`, `498f761ebe82ee59.txt`, `a30f0689f053e10f.txt` | BioC full texts: Sadana and Dessauer 2009; Smrcka 2008; Maghsoudi 2024 |
| `478f38e0765ee9c4.html` | BioC's "No result can be found" page (same bytes for every article it does not serve) |
| `bca6bbbe0179503e.txt` | Europe PMC fullTextXML of Khanppnavar et al. 2024 |
| `consensus_search_2_no_effect_type_III.txt`, `consensus_search_3_type_III_sf9.txt` | two of the three Consensus search results (the first was read in the session only) |
| each `.json` beside a page | its address, time and SHA-256, as `experiments/read_public_page.py` writes them |
| `../N59_check_pages/consensus_full_text_taussig1994_and_taussig1995.txt` (SHA-256 `7b9d29fb...53d96430`) | the check's saved Consensus rendering of Taussig et al. 1994, characters 0 to 39,225 of 48,461 (the file also holds the 1995 rendering after it); the copy the 1994 quotations of section 2 were read from |
| `../N59_check_pages/taussig1995_consensus.txt` (SHA-256 `100f0d5e...8b486a78`) | the check's saved Consensus rendering of Taussig and Gilman 1995, whole text; the copy the 1995 quotations were read from |
| `../N59_fix_pages/taussig1994_consensus_tail_reference_excerpts.txt` (SHA-256 `cfb71c00...c2d49fbd`) | the reference lines of Taussig et al. 1994 relied on for (9, 19, 21), typed from the tool's reply for characters 39,225 to 48,461; an excerpt, the rest of that reply (acknowledgments and reference list) is not saved |
| `../N59_fix_pages/5b3fd312fa73eda1.txt` | Crossref record for 10.1016/s0021-9258(17)37574-9 (licence entry, volume and pages), with its `.json` |
| `../N59_check_pages/04244c314d903c1c.txt`, `863e33cdeb41324b.txt`, `433ba311c3ec2f6c.txt`, `36dcaeeac8f7f65c.txt` | the check's saved Crossref records: Taussig and Gilman 1995; and the searches holding the entries for Taussig et al. 1993, Tang and Gilman 1992 and Taussig et al. 1994, and Iñiguez-Lluhi et al. 1992 |

The PubMed connector's answers for PMC3115457 and the "no full text" answers were read in the session and are not
saved as files; the one sentence quoted from Boran et al. 2011 is in section 2.

## 8. Refusals, failures, and what was not verified

- Refusals, respected: `www.science.org` (robots file); `www.jbc.org` (robots file; met by the check, and again in
  the fix round at 16:11 UTC for the PDF of Taussig et al. 1994); `pmc.ncbi.nlm.nih.gov` (check that the visitor is
  human); `cshperspectives.cshlp.org`, `www.jneurosci.org`, `pnas.org` (403). The reader also declined the http
  redirect that `doi.org` gives for the Cold Spring Harbor DOI.
- Transient answers: BioC 429 twice, each retried on the same host and then answered. Europe PMC fullTextXML 500 for
  PMC1993906 on three requests about half a minute apart; the fetch loop was then stopped by this pass (it would
  have spent over a minute on each unserved article), so a later retry of that address is owed. The service does
  serve open-access articles (Khanppnavar et al. 2024 answered 200), so the 500 may be its answer for an article
  outside its open-access subset; that is a guess, and the address is recorded as transient, not refused.
- No text addressed to an AI assistant was met on any page.
- Not verified: the licences marked so in section 6, and the licence cells of the two Journal of Biological Chemistry
  papers, which are owed to Opus. Not read: Tang and Gilman 1991 beyond its abstract; Birnbaumer 2007; Halls and
  Cooper 2011; Taussig, Quarmby and Gilman 1993 and Iñiguez-Lluhi et al. 1992 beyond their abstracts; Tang and Gilman
  1992; Iyengar 1993; the other unserved full texts in section 2. Quotations from Sunahara et al. 1996 were read from
  the images by this pass and have not been checked by a second reader; that check is Opus work.
- **The quotations from Taussig et al. 1994 and Taussig and Gilman 1995 are each from one OCR rendering** (the
  Consensus tool's), with Greek letters, subscripts and roman numerals restored by this pass from the rendering's
  marks. A check against the publisher's PDF is owed (the owner's PDF of the 1994 paper would serve for that paper);
  until then they are not checked against a version of record or a second rendering.
- One observation about a committed text that this pass may not edit: row 9.97's "(Sunahara 1996, p. 469)" after the
  class "AC1, AC3 and AC8" (section 1, last note).

## 9. Questions for the owner

1. **Sunahara et al. 1996 does not give the conditions of the 1991 test, and Tang and Gilman 1991 is still closed to a
   session.** Which of section 5's options: (1) stay on hold and supply Science 254:1500-3; (2) the fall to (c) now,
   ADCY3 with no G beta gamma edge until a second subunit-level source agrees with Diel et al. 2006; (3) accept GNB1
   and GNG2 into ADCY3 `inhibits` now with the disagreement and the stimulus on the row, as (3a) supported on one
   source or (3b) contradicted with a low prior; (4) no edge?
2. **Does a reading of the abstract alone count as "Tang and Gilman 1991 read" for the ruling's "if neither gives the
   conditions"?** This pass takes it that it does not, which is why Option 1 and Option 2 are separate.
3. **Two reviews whose full text holds "Tang and Gilman" with type III or AC3 could not be read by a session**
   (Birnbaumer 2007, PMC1993906; Halls and Cooper 2011, PMC3003456). Both open in PubMed Central in a browser. Two
   papers of the 1991 laboratory are open at the publisher by their licence and were not served to a session either
   (Taussig, Quarmby and Gilman 1993, J Biol Chem 268:9-12; Iñiguez-Lluhi et al. 1992, J Biol Chem 267:23409-17).
   Does the owner want to supply any of the four, or is the search closed once Question 1 is answered? The
   publisher's PDFs of Taussig et al. 1994 (already supplied in October, not on this disk) and Taussig and Gilman
   1995 (J Biol Chem 270:1-4) would also let the quotations of section 2 be checked against the version of record.
4. **Row 9.97 cites "Sunahara 1996, p. 469" after "its inhibition of AC1, AC3 and AC8 ... driven by Gi/o-derived
   G beta gamma".** Page 469 says that of type I only (p. 475 adds "and perhaps VIII"). May a session correct the
   citation in place to say so (the class itself is Dessauer et al. 2017's)? B13 already rules that the phrase is a
   description only, so nothing built depends on it.
