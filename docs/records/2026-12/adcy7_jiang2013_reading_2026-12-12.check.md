# Check of substance: pass N62, Jiang, Wang and Sternweis 2013 read for a G beta gamma edge into ADCY7

A check on Fable 5.2, 12 December 2026, of `adcy7_jiang2013_reading_2026-12-12.md` (decision 9.97, sheet No. 62). It
judges substance only; the word-for-word check of quotations is the Opus round beside it
(`adcy7_jiang2013_reading_2026-12-12.mech.progress.md`). It edits nothing but this report and its progress log
(`adcy7_jiang2013_reading_2026-12-12.check.progress.md`) and rules nothing. Pages it saved are outside git, in
`scratchpad/check_n62/` (section 6).

## Verdict

**The record's main conclusion stands, and the attempt to refute it failed.** The paper was re-read in full from the
owner's supplied copy (SHA-256 `57e01b78...e7e2`, the same file). Gβγ is not manipulated anywhere in the seven pages,
no G beta or G gamma subunit is named, and "regulation of cAMP by Gβγ" is the C5a second peak, attributed to Gβγ by
"presumably" (p. 589). By the condition the filed answer to No. 62 set, that is the proxy case, and "no edge" follows
from the standard row 9.97 holds. A wider search by this check found no source that would change it.

**One blocking finding**, a wrong sentence in the proposal paragraph (B1). **Eleven non-blocking findings**, of which
N1 is the one the owner should see before answering the record's question 3.

## 1. What was re-read, and what held

| claim of the record | re-read against | result |
| --- | --- | --- |
| Cells are primary mouse bone marrow-derived macrophages; AC7 deleted in the myeloid lineage; human AC7 or rat AC2 put back by retrovirus; cAMP by the CAMYEL sensor | the PDF, p. 588 | holds (but see N3) |
| No scavenger, added subunit or knockdown of Gβγ; the Grk2 PH domain appears once, in the introduction, as the 2008 result | the PDF, all pages | holds for the copy read (see N4) |
| "This response is sensitive to pertussis toxin treatment and is presumably mediated by Gβγ on activation of the Gi pathway" carries no figure and no citation | the PDF, p. 589 | holds |
| Without AC7 the C5a peak is gone; AC7 and AC2 each restore it | Fig. 2, looked at on the rendered page | holds: the AC7KO trace stays flat after C5a, both rescue traces peak |
| No G beta or G gamma named; reference list of 26; its Gβγ references are Diel 2006, Boran 2011, Chen 1997, Sunahara and Taussig 2002 | the PDF, pp. 592-593, counted | holds |
| The "three cases" and "the answer stays (a)" | the filed answer to No. 62, parts 4 and 6; the cyclase record, option (c) | holds; used as written |
| What is said of Jiang 2008, Jiang 2007 and Yoshimura 1996 | the cyclase record, rows near line 264 and bullets near 330 | matches that record; not re-read at source by either pass |
| Fan 2009, Jung 2019: the quoted phrases and what they are used for | the abstracts, PubMed connector, today | hold |
| Ostrom 2003; Asbóth 2001 | the abstracts, PubMed connector, today | phrases are there; use is loose (N6, N7) |

Measured, inferred and open things are kept apart well in sections 3 to 5. The places where they are not are N4
(the supplement), N5 (one side of the mutant results) and B1.

## 2. Blocking

**B1. "for AC7 neither exists" is wrong as written (section 7, last sentence of the proposal).** The sentence reads:
"for AC4 a cell-free test exists and no gene is named; for AC7 neither exists". For AC7 a dimer *is* named, Gβ1 and
Gγ2 in Yoshimura et al. 1996, as the record's own section 6 says one paragraph earlier; what is true is that it is
named in transfected cells only, which the standard does not count. And "exists" says more than a search of titles
and abstracts can (the record's own section 9 says so). The sentence is in the paragraph the owner is asked to
confirm, and it misstates why AC7 differs from AC4. What the sources support: *for AC7 no cell-free test was found,
and the only dimer a source names is in transfected cells.* The same sentence calls ADCY7 "a member of the class left
with no edge"; row 9.97 names that class as "AC2, AC4, AC5 and AC6", and AC7's membership of it is the thing not
sourced.

## 3. Non-blocking

**N1. Question 3 should tell the owner what the graph now says about Gi and ADCY7.** The record asks whether the
receptor-level finding "should be kept anywhere but in the record" and stops there. The graph is not silent on it:
`docs/generated/g_alpha_family_balance_measured_v5_after_9_86.json` (graph
`data/processed/graph_full_neuronal_split_binders_drugs_v5`; the file was last committed on 20 November 2026; this
check did not look at the 9.97 branch or a later build) lists ADCY7 with five "Gi/o -" edges. So with no G beta gamma
edge, the only thing that graph lets a Gi-coupled receptor do to ADCY7 is inhibit it, while the one native-cell
observation, in two papers of one laboratory, is that a Gi-coupled receptor *raises* cAMP through AC7 in macrophages
(Fig. 2A: from about 2 to about 8 micromolar after C5a). That is not an argument for a G beta gamma edge: the sourcing
standard and "no gene by analogy" are the owner's rulings and the record applies them correctly, and CLAUDE.md's
justification requirement is for choices made on numerical grounds, which this is not. But "the closest version to
physiology" is the reason question 3 matters, and the owner cannot weigh it without knowing that the built graph has
the opposite sign for this pathway on this isoform. Whether the five inhibitory edges are themselves sourced for AC7
is a separate question this check did not open; the paper's one phrase on it is "sensitivity to Gβγ stimulation but
inhibition by Gi", on citation of a review (p. 587).

**N2. The supplement: no route to it was tried, and one is now closed.** The record names Supplemental Figs. 1 to 5
as unread and recommends not fetching them, without having tried a route. This check asked Europe PMC's
`PMC3583495/supplementaryFiles` (15:43:52 UTC): "Article with id PMC3583495 is not open access one". The journal's
own site is closed by its robots file and the PMC page refused the reader (the licence note,
`scratchpad/fable_queue_1212/N62_licence.md`). So the supplement is reachable only by the owner. The record's
expectation of what the five figures hold is a fair inference from how the text cites each one, and this check
agrees that a Gβγ experiment there is unlikely, since the "presumably" sentence would then cite it. It stays an
inference.

**N3. "No cell line and no transiently transfected cell is used" (Summary) is true of the cells measured only.** The
retrovirus is made in packaging cells into which the constructs "were cotransfected" (p. 588). Immaterial to the
finding; the sentence should say "measured".

**N4. Two statements should be scoped to the copy read.** The Summary's "anywhere in the paper" and section 4's "No
figure of this paper tests the toxin" cover the seven pages and four figures of the main text. Section 2 says the
supplement is unread; the Summary bullet does not. Section 4 could also cite Jiang et al. 2008 for the pertussis
toxin result, which the cyclase record holds for the same cells, beside the 2007 result in RAW 264.7 cells.

**N5. The mutant results are reported from one side.** Section 4 quotes the discordant half ("only a partial or no
defect in stimulation by Gβγ", p. 591) as a caution against carrying AC2's findings to AC7. The same passage has a
concordant half the record leaves out: AC7-485, inside the PFAHL region, lost about half of its C5a response, and
AC7-477 "showed a partial reduction in response to the βγ pathway, similar to the equivalent mutation in AC2
(AC2.D490)" (p. 592). So mutations at the region where Gβγ acts on AC2 do reduce AC7's C5a response in part. That is
circumstantial support for the authors' presumption, by homology of site. It names no dimer and manipulates no Gβγ,
so it does not change the answer; a record that reports the caution should report this beside it.

**N6. The note on an indirect route rests on the weakest source available.** Asbóth et al. 2001 gives protein kinase
C sensitivity of AC7 in a parenthesis ("may be active"), in granulosa cells. Two abstracts found by this check say
it directly (according to PubMed): Watson et al. 1994 (PMID 7961850), where phorbol ester potentiated the
isoproterenol response of type VII cyclase in HEK 293 cells and pertussis toxin "fails to prevent" it, and Haslauer
et al. 1998 (PMID 9584209), where in native human erythroid progenitors that "predominantly express adenylyl cyclase
type VII" thrombin potentiated the Gs response through protein kinase C, "in intact, but not in permeabilized"
cells. With Fan et al. 2009 ([doi](https://doi.org/10.1124/mol.109.057802)), which the record has, that is two
native-cell reports of a receptor reaching AC7 through protein kinase C. It makes the record's point (the C5a
experiment does not exclude an indirect route) stronger, and it bears on question 3. Both are abstracts only, licence
unverified, read today.

**N7. The Asbóth abstract holds a native-cell observation on the question itself, read and not reported.** In the
cells where it concludes "adenylyl cyclase VII is the dominant functional isoenzyme", stimulating Gi with clonidine
*inhibited* hCG-induced cyclase activity, and the abstract names only "adenylyl cyclase II and IV subtypes" as
"stimulated by betagamma subunits released from G(i)" ([doi](https://doi.org/10.1530/rep.0.1210217)). It is an
inference from pharmacology in cells with several isoforms, and weak; but it is a native-cell result with the
opposite sign to the macrophage one, and section 6 lists native-cell abstracts without it.

**N8. Ostrom et al. 2003 is described too loosely.** The cross-talk whose independence of Gβγ the abstract reports
is between Gq and Gs (angiotensin II), not Gi, and the abstract assigns it to AC3 through calcium
([doi](https://doi.org/10.1074/jbc.M212659200)). "Not specific to AC7" understates that: it is not about a Gi
pathway and not about AC7.

**N9. The licence sentence is firmer than the licence note.** Section 2 says "verified on Opus ...: no open
licence". The note finds no source naming any licence and ASPET's copyright in three places, and then leaves the
label open between "verified on the paper and restrictive" and "unverified", the publisher's own page being unread
(its "Disagreements", item 3). The record should carry that the label is the session's or the owner's to settle. The
practice it draws (short attributed quotations, no figure or table) is the same either way.

**N10. The second-source search was narrower than its report suggests, though its result holds.** The two queries
needed a Gβγ term or a structure term in title or abstract. This check ran two more PubMed queries with other
spellings and terms (12 and 4 records; 11 abstracts new to the pass) and a Europe PMC full-text search (19 records,
titles read, three abstracts). None reports a Gβγ test of AC7 with purified protein or on membranes and none names a
dimer for AC7. The limit the record states in section 9 still applies to this check: bodies of papers were not read.
Sources neither pass tried: GtoPdb's entry for AC7 through its API (CLAUDE.md gives the route), and the full text of
Sunahara and Taussig 2002 for what it cites for AC7.

**N11. Jiang 2008, Jiang 2007 and Yoshimura 1996 are taken from the cyclase record, not from source.** The record
says so (sections 8 and 9). Nothing in the conclusion depends on a detail of them beyond what that record's own check
rounds verified. Yoshimura et al. 1996 is still held by abstract only, so "Gβ1 and Gγ2" as the dimer named for AC7
rests on one abstract; that matters only if the owner ever asks for an edge from it.

## 4. Against the rules

| rule | finding |
| --- | --- |
| The version closest to physiology unless a stated justification | The proposal is made on a sourcing standard the owner set, not on a numerical ground, so no justification is owed under the rule. What it costs in physiology is not put to the owner: N1 |
| One method across populations compared | Not engaged: no quantity is compared across populations. The record does keep the level of evidence distinct by isoform (AC2 cell-free, AC7 intact cells) |
| No gene by analogy | Followed. The record refuses GNB1 and GNG2 from Yoshimura 1996 (transfected only) and the dimers of AC2, AC5 or AC6 (analogy), and notes the authors' own inference is an analogy from AC2 |
| Related decisions one by one | Followed: AC7 is decided on its own evidence; the comparison with AC4 is where B1 lies |
| Two sources for manual curation | No value is curated. For the absence it reports, the record searched beyond the paper; N10 |
| A failed source is not a finished search | Europe PMC's full text: two 500s, reported as transient and owed (a third today, 15:44:17 UTC). The supplement: not tried, N2 |
| Licences | Verified on Opus before the pass; N9 on the wording. The six abstracts: stated as unverified, quoted by phrase only |
| Robots rule and refusals | No page was read past a refusal; the record used the reader for Europe PMC and the connector for PubMed |
| Models | Research on Fable; licence and the quotation check left to Opus, as the rules ask |

## 5. What this check proposes

Nothing beyond the corrections above. In order of weight: correct the sentence of B1; add to question 3 what N1
says, with the graph named and dated; add the concordant mutant result (N5) and the two protein kinase C abstracts
(N6) so that the owner sees both what speaks for the authors' presumption and what speaks for an indirect route. The
record's recommendation to the owner, no G beta gamma edge into ADCY7 until a source names a dimer with a test the
standard counts, is supported by everything read.

## 6. Read and saved by this check

Abstracts read through the PubMed connector on 12 December 2026 (according to PubMed), each by its abstract only, no
licence verified:

| work | identifiers | used in |
| --- | --- | --- |
| Fan et al. 2009 | PMID 19549762; [doi 10.1124/mol.109.057802](https://doi.org/10.1124/mol.109.057802) | section 1, N6 |
| Ostrom et al. 2003 | PMID 12711600; [doi 10.1074/jbc.M212659200](https://doi.org/10.1074/jbc.M212659200) | N8 |
| Asbóth et al. 2001 | PMID 11226046; [doi 10.1530/rep.0.1210217](https://doi.org/10.1530/rep.0.1210217) | N6, N7 |
| Jung et al. 2019 | PMID 31562188; [doi 10.1242/jcs.232645](https://doi.org/10.1242/jcs.232645) | section 1 |
| Watson et al. 1994, J Biol Chem 269:28893-8 | PMID 7961850; no DOI in the PubMed record | N6 |
| Haslauer et al. 1998, Mol Pharmacol 53:837-45 | PMID 9584209; no DOI in the PubMed record | N6 |
| Read and not used (no Gβγ test of AC7): Schallmach 2006; Pronko 2010; Desrivières 2011; Beeler 2004; Hellevuo 1997; Yoshimura and Tabakoff 1995; Dokphrom 2011; Price 2000; Rhee 1998; Soto-Velasquez 2018; Hu 2022; Aryal 2026 | PMIDs 16954601, 20363852, 21481845, 15581358, 9034014, 8749807, 21635274, 10607934, 9751186, 29950405, 36613790, 41653498; DOIs [10.1385/JMN:29:2:115](https://doi.org/10.1385/JMN:29:2:115), [10.1124/jpet.110.166793](https://doi.org/10.1124/jpet.110.166793), [10.1016/j.biopsych.2011.01.037](https://doi.org/10.1016/j.biopsych.2011.01.037), [10.1021/bi049088+](https://doi.org/10.1021/bi049088+), [10.1002/(sici)1096-8628(19970221)74:1<95::aid-ajmg19>3.0.co;2-m](https://doi.org/10.1002/(sici)1096-8628(19970221)74:1<95::aid-ajmg19>3.0.co;2-m), [10.1111/j.1530-0277.1995.tb01004.x](https://doi.org/10.1111/j.1530-0277.1995.tb01004.x), [10.1111/j.1530-0277.2011.01542.x](https://doi.org/10.1111/j.1530-0277.2011.01542.x), [10.1677/joe.0.1640021](https://doi.org/10.1677/joe.0.1640021), [10.1046/j.1471-4159.1998.71041525.x](https://doi.org/10.1046/j.1471-4159.1998.71041525.x), [10.1124/mol.118.111849](https://doi.org/10.1124/mol.118.111849), [10.3390/ijms24010347](https://doi.org/10.3390/ijms24010347), [10.1016/j.molpha.2026.100101](https://doi.org/10.1016/j.molpha.2026.100101) | N10 |

Saved in `scratchpad/check_n62/` (outside git):

| file | what |
| --- | --- |
| `jiang.txt` | text layer of the supplied PDF, extracted by this check |
| `p589-3.png` | p. 589 rendered, for Fig. 2 |
| `pages/41a85d3c051e6682.txt` | Europe PMC full-text search, 15:45:09 UTC, 19 records (SHA-256 `41a85d3c051e6682fefb4da91708f1f95658dc2c94a8a4aa9faf56e73171c77d`) |
| `pages/0f409e756c8a126b.txt` | Europe PMC's answer on the supplementary files, 15:43:52 UTC (SHA-256 `0f409e756c8a126b385be2e9223034df198584188e24a5b42b3ee4b6bcc95904`) |

Refusals, failures, permission requests, text addressed to an AI: no permission request was made; no site refused
the reader; nothing read carried text addressed to an AI assistant. Transient: one timeout of the Europe PMC search
(15:41:51 UTC, answered on the repeat) and one HTTP 500 from `fullTextXML` for PMC3583495 (15:44:17 UTC), still owed.

## 7. Limits of this check

- The supplement was not read; nor were Jiang 2008, Jiang 2007 or Yoshimura 1996 at source.
- The wider search read titles and abstracts, not bodies.
- N1's count is from a generated file about the v5 graph as committed on 20 November 2026, not from the 9.97 branch
  or the current build; it is given with that graph named, and should be re-read on the branch before it is put to
  the owner.
- Quotations were not checked word for word here; that is the Opus round.
