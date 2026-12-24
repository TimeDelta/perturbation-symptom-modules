# Item 37n: the owed quotations checked against the page (23 December 2026)

Written by the session that ran the checks. **Nothing here is ruled.** It closes the sourcing decision
9.183 recorded as owed and corrects two things the record of 17 December 2026 says, one of which that
record had already corrected itself.

Repository state read for this record: the row and the table were read at `667c3ca9`, the tip of `main` at
21:54Z on 23 December 2026, and the record was then rebased onto `4feb86cc`, the tip at 22:40Z, whose three
commits touch neither row 9.183 nor the projection table.

## 1. What was owed

Decision 9.183's status column records, among its owed items, that "the quotations of Varnäs et al. 2004
and Haber et al. 2000 are read but unverified against the page". Section 5 of
`docs/records/2026-12/item37n_projection_pass_2026-12-17.md` states the same and marks five sentences
unverified; section 7, lead 5, reports that a second pass read all five again through an extraction of
the PubMed Central page and that they were "therefore still unverified against the page itself".

Neither paper is a row of `configs/item37n_regional_projections.csv`. Both were gap-4 leads, so what
follows corrects the record and not the table. One table row is corrected, in section 4.

## 2. The route, and what it does not establish

PubMed's own full-text tool returns an empty full text for both papers, naming the publisher as the
reason, which confirms what the pass of 17 December 2026 reported: PubMed Central holds the record for
each but serves no full text as XML. The publisher route failed again, `jneurosci.org` answering a
client error. PubMed Central's **rendered article page**, however, does carry the body, and this
session reached it.

**What this establishes and what it does not.** The five sentences below were checked against PubMed
Central's own article page for each paper, which is what 9.183 asked for and what two passes could not
reach. They were not read character-for-character by the session: the page was fetched and converted,
and the sentences were located in it. Two consequences are recorded rather than hidden. First, the
figure references and section names below are as that page serves them. Second, the page prints
typographic hyphens and subscript numerals, so `[3H]WAY-100635` and `5-HT1A` as written in this record
and in the repository are transcriptions into ASCII, not character-exact quotations. This is the
caveat section 7 of the December pass raised about the superscript in `[3H]`, and it stands.

The check of Lin et al. 2023 in section 4 is not subject to this caveat: that full text was returned as
text and searched directly.

## 3. The five sentences

### Haber, Fudge and McFarland 2000
PMID 10704511, PMC6772499, [DOI](https://doi.org/10.1523/JNEUROSCI.20-06-02369.2000). All three body
sentences are present on the page, each in the section named:

| sentence | section |
| --- | --- |
| "The shell received input primarily from the VTA." | Results, midbrain cases, summary |
| "Projections to the core originated from cells in both the dorsal tier and the medial and dorsal densocellular region." | Results, striatal cases, VMS pathways |
| "Projections from the midbrain to the VMS arose from the dorsal tier cells, whereas the cell columns projected to the DLS." | Results, striatal cases, relationships between the VMS, DLS and CS pathways |

The fourth sentence section 5 attributes to the abstract, "The shell influences the core, the core
influences the central striatum, and the central striatum influences the dorsolateral striatum.", is
confirmed in PubMed's abstract record as well. The pass's reading that the paper bears on none of the
absent rows is unchanged: the body served here names neither the hypothalamus nor the locus coeruleus
nor the raphe as a terminal field of a projection it traces.

### Varnäs, Halldin and Hall 2004
PMID 15195291, PMC6872082, [DOI](https://doi.org/10.1002/hbm.20035).

**Section 7's correction is confirmed word for word.** The sentence section 5 quotes ending in a full
stop after "putamen" continues: "except for [3H]WAY-100635 binding to the 5-HT1A receptor subtype,
which was very low to absent in these regions (Fig. 7)." Quoted with a full stop it drops that
exception, so section 7's instruction that it is not to be carried into a table or a bibliography note
in that form holds, and this record repeats it rather than restating the shortened form as a quotation.

The second sentence is present as section 5 gives it: "In ventral striatum, higher levels of
[3H]citalopram binding were found in medial as compared to lateral parts."

Table III, "Autoradiographic distribution of 5-HT binding sites in the human brain", gives
[3H]citalopram specific binding in pmol/g tissue, original wet weight. Every figure section 5 records
is confirmed, and the page also gives the subject counts, which that section did not carry:

| region, as the table labels it | binding | n |
| --- | --- | --- |
| caudate nucleus | 17 ± 4.2 | 4 |
| putamen | 9.8 ± 2.6 | 4 |
| ventral striatum | 19 ± 3.6 | 3 |
| central gray area | 56 ± 17 | 6 |
| dorsal raphe nucleus | 120, the two values 108 and 132, no standard deviation | 2 |

**A small correction to section 5's wording.** It names the fourth row "central grey including the
dorsal raphe". The table's own label is "Central gray area" and the dorsal raphe nucleus is a row of its
own, so the two are not pooled in the table. The gloss is still the paper's: its results read "In the
central gray area including the dorsal raphe nucleus, high levels of [3H]citalopram binding". Where the
table is cited, the table's label is the one to use.

The pass's reading that this paper does not source a serotonergic hypothalamic terminal field, and
leaves S4 as it was, is unchanged.

## 4. One table row corrected: Lin et al. 2023, row H4, source 4

PMID 36976764, PMC10083611, [DOI](https://doi.org/10.1073/pnas.2216231120). This row's `quote_check`
read "Europe PMC full text, read 2026-11-28, not checked since", the only row of the table not read
back on 17 December 2026. PubMed Central serves this paper's full text, so the session searched it
directly: the quoted words appear once and exactly.

The whole sentence is: "According to the quantitative analysis results, we find that after excluding
the virus injection area, the densest area of histaminergic fibers in the whole brain was still the
hypothalamus, with the cerebellum exhibiting the lowest fiber density."

**The condition matters, and it favours the row.** The quoted fragment begins after "after excluding
the virus injection area", and the word "still" inside the fragment is what carries that dropped
condition. The injection is in the tuberomammillary nucleus, which lies inside the terminal region the
row asserts, so the exclusion is what makes the sentence evidence about the hypothalamus as a terminal
field rather than about the site of the cell bodies. This is the point row H4 records against itself in
its own note, "the cell bodies lie inside this terminal region". The row's note is amended to state the
exclusion, and its `quote_check` to record the reading. The row's standing is otherwise unchanged: it
is a mouse source, admitted behind the human source under 9.183 (3), and the edge stays presence-only
under 9.183 (5), so no fibre density is read from it.

## 5. Rows N3, S4 and D4, and what would open them

Unchanged: no source the project's rules admit, from any of the three passes. The one remaining route
the December pass named is the body of Felten and Sladek 1983, "Monoamine distribution in primate brain
V", PMID 6839182, Brain Res Bull 10(2):171-284. One search for an open copy found none; the article is
Elsevier's and its 1983 back catalogue needs a library.

Two things are recorded so that a later session does not spend a pass on them.

First, the gap is not a search-harder problem for N3 and S4. Both need a primate or human source that
names the **nucleus of origin**. A regional monoamine concentration paper, which is the kind of primate
source that turns up for these terminal fields, cannot close either row however many are found, because
under 9.183 (2) a tissue-content measurement counts as a row's second source and not as the source
naming its origin.

Second, on library access: Brain Research Bulletin is Elsevier's, and Human Brain Mapping, which
carries Varnäs, is Wiley's. Nothing in the table or this record now waits on a Wiley route, Varnäs
having been checked here without one.

## 6. What this record leaves owed on 9.183

The three absent rows above, so `[P 18]` stays open for them and for the weights 9.184 rules out for now; and the
primate parcellation map, not attempted here as it was not attempted in November or December.

**The diagram re-stamp is not owed** (corrected 24 December 2026, before this record was committed; its first version
said the re-stamp was still owed). 9.183's status column listed the re-stamp of study-sheet diagram `098c9a09-8f0f`.
Commit `edd884a4` made it on 17 December 2026: it corrected the diagram's region line in the owner's study sheet from
"Weights from the Siletti dissections" to "Presence-only edges, no region weight (9.184)", rendered the figure again
and stamped it at doc revision 292. The status column is corrected with this record.

The dated addition of the five rulings to item 37n in `docs/preregistration.md`, which 9.183's status
column also lists as owed, is **already in the registration** and is not owed. The status column is
corrected with this record.

No page, record or document read for this record carried an instruction addressed to the session.

## 7. Why Europe PMC served nothing, appended 24 December 2026

Appended on the owner's "Correct it please" of 24 December 2026, after this record was committed. It corrects one
sentence of `docs/records/2026-12/item37n_projection_pass_2026-12-17.md`, section 6, item 6, which reads that
"Europe PMC answered a rate limit, as it answered HTTP 500 on 28 November". It was not a rate limit, and nothing
about the refusal was transient.

Europe PMC's host was allowed to this session on 23 December 2026, so both of its routes were tried again and both
failed. Its own record says why. For PMC6772499 its search API gives `isOpenAccess` N and `inEPMC` Y with no
`hasFullTextXML` field, and against that record `fullTextXML` answers HTTP 500 and `fullTextPDF` answers HTTP 404.
Neither paper sits in Europe PMC's open-access subset, and the `hasPDF` Y it reports means PubMed Central holds a
PDF, not that Europe PMC will serve one. So no XML or PDF route serves either paper on any day, and a later pass
should not spend a try on one. PubMed Central's rendered article page, the route of section 2 above, is the only one
that works, and it is what the five sentences were checked against.
