# Progress log: beta and gamma subtypes for rows 26,27,72,73,78,79

Started 2026-12-29 (UTC). Model: Fable 5.2.

## Step 1. PubMed records (connector, get_article_metadata), abstracts only
- PMID 11071365 Bagdy 2000 (rows 26,27,78,79), doi 10.1023/a:1007672008297: muscimol/bicuculline pharmacology in rat raphe slices; abstract names no subunit. No PMC copy.
- PMID 26463733 Betelli 2015 (rows 72,73), PMC4605127, doi 10.1186/s12990-015-0067-5: gabazine/muscimol in spinal lamina III/IV; abstract names no subunit.
- PMID 12405960 Sergeeva 2002: histaminergic TMN neurons, not one of the three populations; abstract names gamma2 for histaminergic neurons only.
- PMID 22522945 Paul 2012 doi 10.1002/cne.23129: alpha1-3, alpha5 in primary afferent terminals; abstract names no beta or gamma.
- PMID 24973971 Corteen 2015 doi 10.1007/s00429-014-0824-7 (mouse DRN): abstract: "immunoreactivity for the GABAAR gamma2 subunit was enriched on GABAergic rather than serotonergic neurons". No beta in abstract. NEXT: full text.
- PMID 24920633 Lorenzo 2014 PMC6608243 doi 10.1523/JNEUROSCI.0159-14.2014 (rat primary afferent terminals): abstract: "the GABA(A)R α2/α3/α5 and β3 subunits were significantly expressed in both terminal types"; "Ultrastructural immunocytochemistry confirmed the presence of GABA(A)R β3 subunits in small afferent terminals." beta3 = sibling, not beta2. NEXT: full text for beta2/gamma2 qRT-PCR.
- PMID 11122342 Moragues 2000: alpha3, theta, epsilon mRNA in dorsal raphe; no beta/gamma2 in abstract.
## Step 2. Full texts
- pmc.ncbi.nlm.nih.gov/articles/PMC6608243/ and /PMC4605127/ via read_public_page.py, 04:09Z: both answered with a human check (HTTP 200, 21453 bytes) = refusal. Respected; not retried through a mirror.
- PubMed connector full text for PMC6608243: empty (publisher does not let PMC give XML).
- Europe PMC fullTextXML PMC6608243: HTTP 500 (transient) at 04:09Z; to retry.
- Europe PMC fullTextXML PMC4605127 (Betelli 2015): READ, saved pages/da59c8508e29f29d.txt (sha256 da59c850...). Searched for beta/gamma/subunit: the only subunit sentence is "GABAA receptor subunits are expressed on the Aβ and Aδ fiber terminals in this region [29]". Names NO beta and NO gamma subtype. Confirms the row's "composition not resolved".
NEXT: retry Lorenzo; Corteen 2015 full text; Paul 2012; DRG subunit papers.
## Step 3. Publisher pages and Consensus search (04:11Z-)
- www.jneurosci.org/content/34/24/8300.full (Lorenzo 2014): HTTP 403 = refusal. Respected.
- onlinelibrary.wiley.com/doi/full/10.1002/cne.23129 (Paul 2012): HTTP 403 = refusal. Respected.
- link.springer.com/article/10.1007/s00429-014-0824-7 (Corteen 2015): robots file HTTP 503 = transient; to retry.
- Europe PMC fullTextXML PMC6608243 second try 04:10:59Z: HTTP 500 again; to retry.
- Europe PMC search: PMIDs 24973971, 22522945, 11071365 are not in EPMC full text (no PMCID, not OA).
- Consensus search x3 (raphe 5-HT; primary afferents; raphe GABA). Leads:
  - Templin 2012 Brain Res doi 10.1016/j.brainres.2012.03.066 (Allen atlas ISH, mouse DR). Consensus excerpt: "3 subunits appeared in a midline pattern, Garb1 (GABA-A receptor, beta 1) and Gabrg2 (GABA-A receptor, gamma 2), Gabrg3 (GABA-A receptor, gamma 3) (Fig. 8). ... Three other subunits, Gabra1 (GABA-A receptor alpha1), Gabrb2 (GABA-A receptor, beta-2) ad Gabrq (GABA-A receptor, theta) appeared enriched in a paramedial distribution (Fig. 9)." REGIONAL pattern, not cell-identified. To read in full via EPMC.
  - Gao 1993 doi 10.1016/0306-4522(93)90582-z: abstract names only alpha1/alpha3 for 5-HT and GAD neurons.
  - Ren 2019 eLife: excerpts name no Gabr gene.
  - Candidates to read: Corteen 2015; Hernandez-Vazquez 2018 review; Witschi 2011; Chen 2014; Zimmerman 2019; Persohn 1991; Comitato & Bardoni 2021; Zeilhofer 2012; Du 2017; Wang 2021; Liu 2022.
## Step 4. Europe PMC fullTextXML batch (through read_public_page.py, 4 tries each, waits 8/16/24/32 s)
Pattern so far: open-access records answer 200; author-manuscript (non-OA) records answer HTTP 500 on all 4 tries (PMC3606056 Templin, PMC3567284 Witschi, PMC6472967 Zimmerman, PMC3590010 Zeilhofer). Recorded as transient, not refusal; retried later.
- Chen 2014 Nat Commun, PMID 25354791, PMC4220496 (OA), pages/ad684cc90a0d5e75.txt: names ONLY beta3 for primary nociceptors ("we generated conditional nociceptor-specific β3-GABAAR knockout mice (sns- β3−/−) by crossing mice carrying the floxed Gabrb3 allele"; "The amplitude of GABAAR current is significantly reduced in sns- β3−/− mice compared with WT mice, demonstrating a functional loss of presynaptic GABAARs"). No beta2, no gamma mention at all. beta3 = sibling.
- Comitato & Bardoni 2021 IJMS review, PMID 33401784, PMC7795800 (OA), pages/1ada894fda4c5d05.txt: "reduction of GABAA conductance and downregulation of γ2, α2, and α1 subunits on DRG neurons, observed after nerve ligation, chronic constriction, and crush nerve injury" (secondary; primary refs to chase: Fukuoka 1998, Obata 2003 etc). No beta2.
- Du 2017 JCI, PMID 28375159, PMC5409786 (OA), pages/92a5a7fbdf5d8bd5.txt: whole-DRG RT-PCR: "Multiple α, β, and γ subunits of GABAA receptors were detected, with particularly strong expression of α1–2 and γ1–2 subunits"; figure legend "α1–3 and α5, β1–3, and γ1–3 subunits". Whole ganglion tissue, not cell-resolved, soma not terminal.
- Wang 2021 Front Pharmacol, PMID 34385921, PMC8354334 (OA, CC BY), pages/480acfca5565e654.txt: rat DRG immunohistochemistry: "The GABAA receptor subunits α1, α4, α5, and β2 ([ref]) were strongly expressed in the majority of DRG neurons; the expression patterns were partially overlapping with markers of sensory neuron subtypes as follows: CGRP (peptidergic nociceptors), IB4 (nonpeptidergic nociceptors), and NF200 (myelinated fibers)". => beta2 NAMED for DRG sensory neuron SOMATA (protein). Not shown at central terminals. RT-PCR: "transcripts for the α1–3 and 5, β1–3, and γ1–3 GABAA subunits ... were all reliably detectable in the DRG"; after CCI "α1, γ2, and GAD67 being downregulated".
NEXT: rest of batch; Fukuoka 1998; Persohn 1991; Ma 1993; Witschi 2011; Paul 2012; raphe single-cell papers.
## Step 5. Templin 2012 full text (PubMed connector full-text tool, PMC3606056, PMID 22534482, doi 10.1016/j.brainres.2012.03.066) READ in full
Mouse DR, Allen atlas ISH, scored by ZONE (midline = Tph2 zone; paramedial = VGAT zone), not by identified cell.
- sec 2.11: "3 subunits appeared in a midline pattern, Garb1 (GABA-A receptor, beta 1) and Gabrg2 (GABA-A receptor, gamma 2), Gabrg3 (GABA-A receptor, gamma 3) (Fig. 8). Of these Garb1 and Gabrg2 were enriched on the midline throughout the rostro-caudal axis of the DR, whereas Gabrg3 was enriched in the ventral DR at mid-rostro-caudal levels. Three other subunits, Gabra1 (GABA-A receptor alpha1), Gabrb2 (GABA-A receptor, beta-2) ad Gabrq (GABA-A receptor, theta) appeared enriched in a paramedial distribution (Fig. 9)." [sic "Garb1", "ad"]
- Discussion: "GABA-A subunits that displayed enriched midline expression include Gabrb1, Gabrg2, and Gabrg3 genes while those associated with lateral expressions are Gabra1, Gabrb2, and Gabrq genes."
- Table 1 scores: Gabra1 -1, Gabrb1 1, Gabrb2 -1, Gabrg2 1, Gabrg3 1, Gabrq -1.
- Authors' own limit: "Few of the identified genes appeared to precisely recapitulate the pattern of either 5-HT or GABAergic neurons in the DR"; "Additional studies are required to determine how these genes distribute to 5-HT and non-5-HT cell populations in the DR".
- Methods: zones "defined by reference sections for the serotonin biosynthetic enzyme tryptophan hydroxylase 2 (TPH2) and the Vesicular GABA Transporter (Slc6a1, VGAT; Fig. 1) ... TPH2 is enriched on the midline, whereas VGAT is present in a paramedial distribution."
=> Regional evidence only: beta in the 5-HT zone is beta1 (not beta2); Gabrb2 sits in the GABA-neuron zone; Gabrg2 in the 5-HT zone. Not a cell-level naming. Verbatim text came through the connector, not saved to a file (tool result only).
## Step 6. PubMed abstracts (connector) for the primary-afferent / DRG leads. Abstracts only.
- Persohn 1991 Neuroscience, PMID 1654537, doi 10.1016/0306-4522(91)90392-2 (rat, ISH): "In the dorsal root ganglia, whereas alpha 2 transcripts were abundant in virtually all large sensory neurons and to a much lower degree in the small diameter cells, gamma 2 transcripts were confined to a subpopulation of large and small neurons. Furthermore, beta 2 and alpha 1 transcripts were even more restricted in their distribution." => gamma2 and beta2 mRNA NAMED in DRG neurons (beta2 restricted subset). Soma mRNA.
- Ma 1993 J Comp Neurol, PMID 7509352, doi 10.1002/cne.903380303 (rat, ISH + RT-PCR): "DRG cells expressed alpha 2, alpha 3, alpha 5, beta 2, beta 3, and gamma 2 subunit mRNAs during embryogenesis but only alpha 2, beta 3, and gamma 2 subunit mRNAs were reliably detected in the adult." => gamma2 yes in adult; beta2 embryonic only, adult beta is beta3. CONTRADICTS adult beta2.
- Maddox 2004 Dev Brain Res, PMID 15063094, doi 10.1016/j.devbrainres.2004.01.001 (human DRG cultures, RT-PCR): "alpha2 and beta3 mRNA were expressed in all embryonic and adult cultures, while beta2 mRNA was present in all adult cultures but none of the embryonic cultures. Transcripts expressed by at least half of both embryonic and adult cultures were alpha3, alpha5, gamma2S, gamma3, theta, and rho1." "We found no evidence for expression of alpha1, alpha6, beta1, gamma2L or rho2 transcripts." => beta2 and gamma2S in adult human DRG cultures (culture-level, not single-cell).
- Bohlhalter 1996 J Neurosci, PMID 8613794, PMC6578721, doi 10.1523/JNEUROSCI.16-01-00283.1996 (rat, IHC): "an intense diffuse staining was observed in laminae I--III for the subunits alpha 2, alpha 3, beta 2,3, and gamma 2, presumably localized on primary afferent terminals." => gamma2 named at (presumed) primary afferent terminals; "beta 2,3" antibody does not tell beta2 from beta3.
- Rodriguez-Pallares 2001 Recept Channels PMID 11918349: 5-HT raphe neurons alpha3; no beta/gamma in abstract.
- Gao 1993: alpha only (abstract).
## Step 7. Licences (Crossref api.crossref.org/works/<doi>, read 04:24Z) and Bohlhalter 1996 passages
- 10.1523/JNEUROSCI.16-01-00283.1996 (Bohlhalter): licence entry content-version "vor", URL https://creativecommons.org/licenses/by-nc-sa/4.0/, start 1996-07-01 => open; Consensus full-text tool permitted.
- 10.1007/s00429-014-0824-7 (Corteen): only a "tdm" entry (springer.com/tdm) => not verified open; Consensus full text NOT used.
- 10.1002/cne.23129 (Paul): vor entry = Wiley terms and conditions => not open; Consensus full text NOT used.
- 10.1523/JNEUROSCI.0159-14.2014 (Lorenzo): Crossref licence field null => unverified; Consensus full text NOT used.
- Bohlhalter 1996 via Consensus get_full_text (query mode, 8 passages; text is OCR, garbled Greek, so NOT quotable verbatim from this rendering). Discussion passage (OCR, cleaned by me, to be checked against version of record before committing): "This observation suggests that GABAA receptors containing the α2 subunit in the superficial dorsal horn are of extrinsic origin, being localized presynaptically on primary afferent terminals. Together with the α2 subunit, these receptors may contain the α3, β2,3, and γ2 subunits, which also exhibit a diffuse IR in the superficial dorsal horn. The expression of GABAA receptors in primary afferent terminals is in line with the strong mRNA expression of these subunits in dorsal root ganglion neurons (Persohn et al., 1991, ..." => inference ("may contain"), antibody is beta2,3 (does not separate beta2 from beta3). Verbatim-safe quote = the PubMed abstract sentence in step 6.
- Springer page for Corteen: robots file 503 again at 04:25Z (transient).
- EPMC batch: Orefice PMC5567792 500 x4.
## Step 8. Corteen 2015 full text: routes tried
- link.springer.com: robots file HTTP 503 at 04:11Z, 04:25Z and again now (transient each time, never read).
- WebSearch found repository copies: researchportal.port.ac.uk (HTTP 403 = refusal), core.ac.uk/download/29587382.pdf (HTTP 403 = refusal), discovery.dundee.ac.uk (result below).
- Crossref licence is tdm only, so the Consensus full-text tool is not a permitted route.
## Step 9. Remaining fetches and searches
- EPMC fullTextXML, OA records read: Huang 2019 eLife PMC6726424 (pages/d0c77c675536d1fd.txt): no GABA-A subunit named in text. Okaty 2020 eLife PMC7308082 (pages/739e1685a721992a.txt), Pet1 (serotonergic) neuron scRNA-seq: names Gabrq, Gabre, Gabrg3, Gabra2, Gabra1 as cluster-varying ("GABA type A receptor subunit gamma3 (Gabrg3) ... transcripts are largely de-enriched in clusters two through four and twelve, are significantly enriched in cluster nine, and variably expressed in other clusters"); text names no Gabrb2, no Gabrg2, no beta at all. Liu 2022 Cells PMC9368720 (pages/9d4aefcca69bb9cf.txt): beta3 only (Scn10aCre;Gabrb3fl/fl).
- EPMC fullTextXML HTTP 500 on every try (4 tries each, Lorenzo 10 tries in all): PMC6608243 Lorenzo, PMC3567284 Witschi, PMC6472967 Zimmerman, PMC3590010 Zeilhofer, PMC5567792 Orefice, PMC4809055 Okaty 2015 (and the two after it in the batch: PMC10921389 Li 2024, PMC3898651 Spaethling 2014 - see task output). All are non-open-access records; every open-access record answered 200. NOT READ; transient by the project's rule, but it looks systematic for non-OA records.
- degruyterbrill.com review (Hernandez-Vazquez 2018): HTTP 202, not read.
- discovery.dundee.ac.uk (Corteen repository copy): HTTP 403 = refusal. Springer: result of 4th try printed to terminal at this step.
- Europe PMC full-text searches (raphe + Gabrb2/beta2; raphe + Gabrg2/gamma2 + serotonergic; Corteen + gamma2): no paper naming a beta for identified 5-HT or raphe GABA neurons.
- Consensus search 4 (beta/gamma of DR 5-HT neurons): nothing new.
- PubMed search raphe + GABAA + beta2/beta3/gamma2: 7 hits. Araki 2016 (PMID 26365570, abstract via EPMC): dorsal raphe TISSUE mRNA "GABA(A) receptor α1, β2 and γ2 subunits ... were unchanged" (tissue, not cell-identified). Tyndale & Tomkins 1999 (PMID 20575797): raphe tissue mRNA, names α2, α3, γ1 (dorsal) and β1, β3, γ1 (median) as differing between rat lines; tissue. Waldvogel 2010 (PMID 19950251): human raphe alpha3; abstract names no beta/gamma for raphe.
DONE searching. Writing report.
- Final: batch finished; quotations from the five saved open-access pages re-checked by script against the saved text (all present). report.md written.
