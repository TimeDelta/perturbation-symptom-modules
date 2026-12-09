# fix round 1, part 2: licence paragraph, per-answer licence tags, No. 30 addition, head note
import re
p='C_item21_M_C.md'
t=open(p,encoding='utf-8').read()
def span(start,end,new):
    global t
    assert t.count(start)==1,(t.count(start),start)
    i=t.index(start); j=t.index(end,i)+len(end)
    t=t[:i]+new+t[j:]
def rep(old,new,n=1):
    global t
    assert t.count(old)==n,(t.count(old),old)
    t=t.replace(old,new)

span('**Licences, in one place.**','and nothing of any paper enters the repository.',
'''**Licences, in one place** (rewritten in the correction round; the first version left most abstract-only sources
unasked). Human-GEM: CC BY 4.0 (the record's section 1 quotes `LICENSE.md` at tag `v2.1.1`). UniProt: "UniProt
resources are available under a CC-BY (4.0) license" (UniProt Consortium 2021, as the record's section 19.4 verified
it). Reactome v98: **unverified**, as the record states; the address for the owner is `https://reactome.org/license`.
Only short quotations are used and nothing of any paper enters the repository.

For the papers, four routes were taken on 8 December 2026, and the table says which answered for each:
(a) the article's own licence statement, read in its Europe PMC full text (`fullTextXML`, the `<permissions>`
element) where a PMC copy is served; (b) the PubMed connector's copyright tool, asked for every PMID below (it
answered `RATE_LIMIT_EXCEEDED` three times during the first pass and answered every PMID in this round); (c)
Crossref's record of the DOI (`api.crossref.org/works/<DOI>`, read with `experiments/read_public_page.py`), whose
licence field is an address the publisher deposited for the version of record and **not a sentence of the article**,
so it is given as a second route and never as the verification by itself; (d) the publisher's page by DOI, for those
with nothing from (a) to (c). A "tdm" entry in Crossref is a text-mining licence and says nothing on reuse, so it is
counted as no answer. Saved copies: `C_fix1_pages/` (Europe PMC), `C_fix1_pages/crossref/` with
`crossref_licence_summary.txt`, `C_fix1_pages/pubmed_copyright_tool_fix1_extract.txt`, `C_fix1_pages/publisher/`
with `publisher_tries.txt`.

*Verified by the article's own sentence (route a):*

| source | licence sentence, and where read |
|---|---|
| Chen-Engerer 2019, Rokka 2009, Kikuchi 2008, Cooper 2022, Chen 2023, Bong 2024 | quoted in the answers below, from each article's Europe PMC copy (first pass and the record) |
| Timney 2016 (PMID 27697925, PMC5057280) | "This article is distributed under the terms of an Attribution–Noncommercial–Share Alike–No Mirror Sites license for the first six months after the publication date (see http://www.rupress.org/terms). After six months it is available under a Creative Commons License (Attribution–Noncommercial–Share Alike 3.0 Unported license, as described at http://creativecommons.org/licenses/by-nc-sa/3.0/)." (`C_fix1_pages/29c1ee6e20613fc8.txt`) |
| Brauburger 2011 (PMID 21264516, PMC3063566) | "This article is distributed under the terms of the Creative Commons Attribution Noncommercial License which permits any noncommercial use, distribution, and reproduction in any medium, provided the original author(s) and source are credited." (`3ad15f8f5b5d824f.txt`); the copyright tool and Crossref both give CC BY-NC 4.0 |
| Singh 2020 (PMID 31692262, PMC7318627) | "This is an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License, which permits use, distribution and reproduction in any medium, provided the original work is properly cited." (`93713fd431e68782.txt`); Crossref agrees |
| Charton 2019 (PMID 30761734, PMC6767901) | the same sentence, CC BY 4.0 (`e718ab9ad14b2dca.txt`); Crossref agrees |

*A rights line read, no licence sentence read (routes b and c; route a not available or not answering):*

| source | rights line (copyright tool) | Crossref's deposited licence address | what is still owed |
|---|---|---|---|
| Sharp 1993 (PMID 8392539, PMC6576698) | "© 1993 by Society for Neuroscience" | `creativecommons.org/licenses/by-nc-sa/4.0/`, version of record, from 1 January 1994 | the article's own statement: Europe PMC `fullTextXML` answered HTTP 500 or 502 on five tries (transient, to be repeated) |
| Sepulveda 2009 (PMID 19793975, PMC6666140) | "Copyright © 2009 Society for Neuroscience 0270-6474/09/2912174-09$15.00/0" | `creativecommons.org/licenses/by-nc-sa/4.0/`, from 30 March 2010 | the same: HTTP 500 or 503 on four tries here and twice in the verification |
| Shcheynikov 2008 (PMID 18565999, PMC2538934) | "© 2008 The Authors. Journal compilation © 2008 The Physiological Society" | Wiley's terms and conditions (`onlinelibrary.wiley.com/termsAndConditions#vor`) | the same: HTTP 500 or a timeout on five tries |
| Wang 2016 (PMID 27212239) | "Copyright © 2016 Elsevier Inc. All rights reserved." | Elsevier's user licence (`elsevier.com/open-access/userlicense/1.0/`), from 2 June 2017 | nothing; the two do not agree on whether the article is now in an open archive, and only an abstract is quoted |
| Peng and Petersen 2019 (PMID 31623868) | "Copyright © 2019 Elsevier Ltd. All rights reserved." | none | nothing |
| Alanay 2014 (PMID 24194475); Sharkia 2019 (PMID 31102500) | "© 2013 Wiley Periodicals, Inc."; "© 2019 Wiley Periodicals, Inc." | Wiley's terms and conditions | nothing |

*No statement of rights from the article or from PubMed; Crossref's deposited address only (route c). Licence
**not verified** by a sentence:*

| source | copyright tool | Crossref's deposited licence address |
|---|---|---|
| Yu 1993 (PMID 8388268, PMC1262440) | no licence held ("source": "not_available") | Elsevier's user licence (`elsevier.com/open-access/userlicense/1.0/`), from 16 July 2013; Europe PMC `fullTextXML` answered HTTP 500 on five tries |
| Levy 1990 (PMID 2174042) | not_available | `creativecommons.org/licenses/by/4.0/`, version of record, from 27 October 2020 |
| Dode 2005 (PMID 16192278) | not_available | `creativecommons.org/licenses/by/4.0/`, from 1 October 2020 |
| Antonenkov and Hiltunen 2006 (PMID 17045662) | not_available | Elsevier's user licence, from 22 August 2013 |
| Hanna and Anders 2019 (PMID 31944156) | not_available | `creativecommons.org/licenses/by-nc-nd/4.0/`, from 26 November 2019 |
| Collins and Origitano 1983 (PMID 6644300) | not_available | Wiley's terms and conditions |

*Licence **unverified**: every route tried gave nothing. Routes tried and the address for the owner:*

| source | routes tried | address |
|---|---|---|
| Abdul-Ghani 1996 (PMID 8899638) | copyright tool: not_available; Crossref: no licence field; publisher's page: journals.physiology.org refused the reader by its robots file (respected) | `https://doi.org/10.1152/jn.1996.76.4.2691` |
| Wang 2000 (PMID 10794676) | the same three, the same refusal | `https://doi.org/10.1152/ajpcell.2000.278.5.C1019` |
| Cohen and Collins 1970 (PMID 5461272) | copyright tool: not_available; Crossref: no licence field; www.science.org refused by robots (respected) | `https://doi.org/10.1126/science.167.3926.1749` |
| Cohen 1972 (PMID 5061251) | the same three, the same refusal | `https://doi.org/10.1126/science.175.4027.1269` |
| Paine 1975 (PMID 1117994) | copyright tool: not_available; Crossref: text-mining entry only; www.nature.com refused by robots (respected) | `https://doi.org/10.1038/254109a0` |
| Tandler 1986 (PMID 3733473) | copyright tool: not_available; Crossref: text-mining entry only; link.springer.com refused by robots (respected) | `https://doi.org/10.1007/BF00508655` |
| Hagos 2008 (PMID 18365245) | copyright tool: not_available; Crossref: no licence field; link.springer.com refused by robots (respected) | `https://doi.org/10.1007/s00424-008-0489-2` |
| Baba-Aissa 1998 (PMID 9642673) | copyright tool: not_available; Crossref: text-mining entry only; link.springer.com refused by robots (respected) | `https://doi.org/10.1007/BF02815182` |
| Musshoff 1996 (PMID 8891913) | copyright tool: not_available; Crossref: text-mining entry only; the DOI led to linkinghub.elsevier.com, which served a redirect page with no article text and no rights statement | `https://doi.org/10.1016/0378-4347(96)00106-5` |
| Cooper 2004 (PMID 15016471) | the same three, the same result | `https://doi.org/10.1016/j.neuint.2003.12.002` |
| Huang 2000 (PMID 10992006) | the same three, the same result (the DOI is Europe PMC's; PubMed holds none) | `https://doi.org/10.1016/s0022-3565(24)38914-1` |

In the answers below each of these sources carries a short tag ("licence: head table"), and the table above is the
statement for it.''')

# per-answer tags: every "licence(s) not verified" (possibly broken over a line) points to the table
n=len(re.findall(r'licences?\s+not\s+verified',t))
t=re.sub(r'licences\s+not\s+verified','licences: head table',t)
t=re.sub(r'licence\s+not\s+verified','licence: head table',t)
print('tags replaced',n)
# the sentence in the old paragraph that defined the tag is gone with the paragraph; sources whose first-pass line had no tag get one
rep('Dode et al. 2005 (PMID 16192278, abstract)','Dode et al. 2005 (PMID 16192278, abstract; licence: head table)')
rep('Petersen 2019, PMID 31623868, abstract)','Petersen 2019, PMID 31623868, abstract; licence: head table)')
rep('- Timney et al. 2016 (PMID 27697925, abstract, as the record quotes it; yeast)','- Timney et al. 2016 (PMID 27697925, abstract, as the record quotes it; yeast; CC BY-NC-SA 3.0 by the article\'s\n  own sentence, head table)')
rep('''- Paine, Moore and Horowitz 1975 (PMID 1117994, Nature 254(5496):109-114; abstract only, three sentences, read
  whole;''','''- Paine, Moore and Horowitz 1975 (PMID 1117994, Nature 254(5496):109-114; abstract only, three sentences, read
  whole; licence: head table;''')
rep('Collins and Origitano 1983 (PMID 6644300, abstract)','Collins and Origitano 1983 (PMID 6644300, abstract; licence: head table)')
rep('Musshoff 1996 alone (PMID 8891913, abstract:','Musshoff 1996 alone (PMID 8891913, abstract; licence: head table:')
rep('- Cooper 2004 (PMID 15016471, abstract, as the record quotes it)','- Cooper 2004 (PMID 15016471, abstract, as the record quotes it; licence: head table)')
rep('- Shcheynikov et al. 2008 (PMID 18565999, abstract, as the record quotes it; oocytes)','- Shcheynikov et al. 2008 (PMID 18565999, abstract, as the record quotes it; oocytes; licence: head table)')
rep('Wang et al. 2000 (PMID 10794676, Am J Physiol Cell Physiol 278(5):C1019-30; abstract)','Wang et al. 2000 (PMID 10794676, Am J Physiol Cell Physiol 278(5):C1019-30; abstract; licence: head table)')
rep('Huang et al. 2000 (PMID 10992006, abstract; the\n  same laboratory as Wang 2000)','Huang et al. 2000 (PMID 10992006, abstract; licence: head table; the\n  same laboratory as Wang 2000)')
rep('Hagos et al. 2008 (PMID\n  18365245, abstract, in PubMed\'s rendering','Hagos et al. 2008 (PMID\n  18365245, abstract; licence: head table; in PubMed\'s rendering')
rep('a\nreview; abstract only): "In the brain, the organellar-type','a\nreview; abstract only; licence: head table): "In the brain, the organellar-type')
rep('through the PubMed connector in this correction round; no PMC copy):','through the PubMed connector in this correction round; no PMC copy; licence: head table):')
rep('- Human genetics (abstracts read by this pass):','- Human genetics (abstracts read by this pass; licences: head table):')
# No. 30: licences and what the two independent papers cite
rep('''a review from Duesseldorf;
    abstract only), an independent reading''','''a review from Duesseldorf;
    abstract, and the full text searched for PXMP2 in its Europe PMC copy; CC BY 4.0, head table), an independent reading''')
rep('''non-selective channels across the peroxisomal membrane."
  - Singh''','''non-selective channels across the peroxisomal membrane." Its full text says "the channel function of the mouse
    Pxmp2 protein has been verified (Rokka et al. 2009; Vapola et al. 2014)": both papers are the Oulu laboratory's,
    so the review reads that work and adds no measurement.
  - Singh''')
rep('''Groningen; abstract only), on the yeast member of''','''Groningen; abstract, and the full text searched for
    PXMP2 in its Europe PMC copy; CC BY 4.0, head table), on the yeast member of''')
rep('''cautions against reading PXMP2 as the gate for glycine; it does not test the mammalian channel.''','''cautions against reading PXMP2 as the gate for glycine; it does not test the mammalian channel. Its
    introduction reads the Oulu work as a proposal ("both proteins were proposed to enable free diffusion of
    molecules with molecular masses up to 300 Da", of PXMP2 and yeast Pex11) and concludes of the family that its
    proteins "not only fulfill a function in solute transport, but in addition play roles in processes related to
    membrane shaping or organelle positioning".''')
# head: what was read, correction note
rep('''**Graph the statements are about.**''','''**Corrected on 8 December 2026 after verification round 1** (`C_item21_M_C.verify_round1.md`), on Fable 5.2. Every
correction is listed in the last section, "Corrections after verification round 1"; the first version is kept as
`C_item21_M_C.before_fix_round1.md`, and the correction round's log is `C_item21_M_C.fix_round1.progress.md`. One
recommendation changed in strength and none in direction: No. 27 (M4) is now T1 by a narrow margin over T3.

**Graph the statements are about.**''')
rep('''**Sources quoted from PubMed carry their DOIs** in `C_item21_M_C.bib` (15 drafted entries for the sources new to
this pass) and in the records for the others.''','''**Sources quoted from PubMed carry their DOIs** in `C_item21_M_C.bib` (19 drafted entries for the sources new to
this pass: 15 from the first version and 4 added in the correction round, Paine 1975, Baba-Aissa 1998, Singh 2020
and Charton 2019) and in the records for the others.''')
open(p,'w',encoding='utf-8').write(t)
print('written',len(t))
