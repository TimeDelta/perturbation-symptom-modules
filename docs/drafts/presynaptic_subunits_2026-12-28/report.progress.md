# Progress log: presynaptic subunit pass (rows 25-27, 55-57, 71-73, 74, 77-79)
Started 2026-12-28 (UTC). Repository at d2b0846a. Model: Fable 5.2.

- Step 1: read the thirteen rows from docs/curated_presynaptic_receptors.csv at d2b0846a; they match the brief (genes, PMIDs, mechanism wording). Four cited studies: PMID 11071365 (rows 25-27, 77-79), 27498778 (55-57), 26463733 (71-73), 25339867 (74).
- Next: read each cited study (PubMed metadata, then full text where open).
- Step 2: PubMed connector metadata + abstracts for the four cited PMIDs read (2026-12-28).
  - 11071365 Bagdy, Kiraly, Harsing 2000 Neurochem Res 25:1465-73, doi 10.1023/a:1007672008297. No PMC id. Abstract: rat midbrain raphe slices, [3H]5-HT / [3H]GABA release; muscimol and bicuculline only. No subunit named in abstract. Conclusion in abstract: "postsynaptic GABA(A) and GABA(B) receptors located on serotonergic neurons". For GABA release the abstract says only that muscimol inhibited [3H]GABA release; no statement that the GABA-A receptor is on GABAergic neurons (autoreceptor) -- to note for rows 77-79.
  - 27498778 Sun et al. 2016 Acta Pharmacol Sin 37:1325-36, doi 10.1038/aps.2016.66, PMC5057237. Mouse TMN slices, ethanol, bicuculline. No subunit in abstract.
  - 26463733 Betelli, MacDermott, Bardoni 2015 Mol Pain 11:64, doi 10.1186/s12990-015-0067-5, PMC4605127. Rat spinal lamina III/IV, gabazine, muscimol. No subunit in abstract.
  - 25339867 Trojanova et al. 2014 Front Neural Circuits 8:120, doi 10.3389/fncir.2014.00120, PMC4186306. Rat calyx of Held immuno-EM of GlyRs; abstract says "α homomeric GlyRs" without subtype.
- Next: full texts of the three PMC papers, grep for subunit statements.
- Step 3: full texts via Europe PMC REST fullTextXML, read with experiments/read_public_page.py (2026-12-28T23:55Z).
  - PMC4186306 (Trojanova 2014, row 74) saved pages/1de8ea99d850c6ce.txt sha256 1de8ea99d850c6ce91ac4c7226af7ab896ec2ec90b99c2615f64bc0ca7530615; plain text pages/PMC4186306.plain.txt (xref tags stripped).
    FINDING: the cited study itself labels the terminal with an alpha1 antibody. Methods: "We used polyclonal rabbit antibodies recognizing the second intracellular loop of the α1 subunit of GlyR (0.75 µg/ml)". Results: "we performed a quantitative analysis of their plasma membrane-associated labeling with anti-GlyRα1-coupled IG particles in calyceal segments". Intro: "GlyRs on nerve terminals form homomers of α1 subunits which disperse onto the presynaptic plasma membrane". Discussion: "indicating relatively mobile presynaptic α1 homomeric GlyRs". So row 74's "subunit not resolved in cited study" is wrong as worded: alpha1 immunogold on the vGluT1-labelled calyx. Licence statement met in file: CC BY (not verified; Opus).
    It cites Hruskova et al. 2012 J Neurosci "Differential distribution of glycine receptor subtypes at the rat calyx of held synapse" for antibody and alpha1 homomer -> read next as second source.
  - PMC4605127 (Betelli 2015, rows 71-73) saved pages/da59c8508e29f29d.txt sha256 da59c8508e29f29d475df2dde62a0bd157257918480dc058d42e37964f2d226e. Not yet grepped.
  - PMC5057237 (Sun 2016, rows 55-57): HTTP 500 twice (transient, not refusal); retry.
- Step 4: PMC4605127 (Betelli 2015) grepped. It names no subunit of its own: gabazine, muscimol, CsF only. One sentence points on: "Furthermore, GABAA receptor subunits are expressed on the Aβ and Aδ fiber terminals in this region [29]." ref 29 = Paul, Zeilhofer, Fritschy 2012 J Comp Neurol 520:3895-3911 doi 10.1002/cne.23129 -> read next. Licence statement met in file: CC BY 4.0 (not verified).
- Step 5: PubMed connector, PMID 23175852 Hruskova et al. 2012 J Neurosci 32:17012-24 doi 10.1523/JNEUROSCI.1547-12.2012 PMC3531607. Abstract: "In contrast, presynaptic receptors on glutamatergic calyx of Held terminals were composed of dispersed, homomeric α1 receptors." Same laboratory as Trojanova 2014 (Turecek), so not an independent group. ROW 74 verdict forming: keeps GLRA1; cited study plus Hruskova 2012 name alpha1 at the terminal.
- Next: retry PMC5057237; Paul 2012 abstract; raphe sources (Gao/Fritschy 1993 alpha1/alpha3 in serotonergic vs GABAergic raphe neurons, from memory - must be read); TMN sources (Sergeeva 2002 single-cell RT-PCR; Zecharia 2012 HDC-Cre gamma2 deletion - from memory, must be read).
- Step 6 (PubMed connector abstracts, 2026-12-28):
  - PMID 22522945 Paul, Zeilhofer, Fritschy 2012 J Comp Neurol 520:3895-911 doi 10.1002/cne.23129 (the source Betelli points to for subunits on A-fibre terminals): "Finally, all four subunits could be detected within primary afferent terminals. C-fibers predominantly contained either α2 or α3 subunit immunoreactivity; terminals from myelinated (Aβ/Aδ) fibers were colabeled in roughly equal proportion with each subunit." Four subunits = alpha1, alpha2, alpha3, alpha5. So alpha1 IS named in myelinated (low-threshold A-fibre) terminals, but not selectively; no beta or gamma subtype named. Relevant to rows 71-73 (Betelli studied low-threshold A fibres in lamina III/IV).
  - PMID 8393540 Gao, Fritschy, Benke, Mohler 1993 Neuroscience 54:881-92 doi 10.1016/0306-4522(93)90582-z: "The vast majority of serotonergic neurons express strong alpha 3-subunit-immunoreactivity, but are devoid of alpha 1-subunit staining. In contrast, both the alpha 1- and alpha 3-subunit-immunoreactivities are present in glutamate decarboxylase-positive neurons." This CONTRADICTS GABRA1 for row 25 (serotonergic raphe) and NAMES alpha1 for raphe GABAergic neurons (row 77). Rat, raphe nuclei, double/triple immunofluorescence.
  - PMID 27807161 Uygun et al. 2016 J Neurosci 36:11171-84 doi 10.1523/JNEUROSCI.3714-15.2016, PMC5148237: gamma2 F77I knock-in mice with gamma2F77 swapped back into histaminergic (TMN) neurons -> zolpidem sensitivity restored there. Names GABRG2 in histaminergic neurons. Full text to read.
  - PMID 17557503 Lu & Greco 2006 J Clin Sleep Med review: alpha1 claim is about VLPO, not TMN; review, not primary. Not used.
- Next: Sergeeva single-cell RT-PCR of TMN subunits; Zecharia 2012; then raphe beta/gamma sources; Betelli second source.
- Step 7 (quotations retrieved, PubMed connector): abstracts of PMID 12405960, 11172926, 22993424, 16965543.
  - PMID 12405960 Sergeeva, Eriksson, Sharonova, Vorobjev, Haas 2002 Eur J Neurosci 16:1472-82 doi 10.1046/j.1460-9568.2002.02221.x: "Whole-cell recordings and single-cell RT-PCR from acutely isolated rat tuberomamillary neurons were used to characterize GABA -evoked currents and to correlate them with the expression pattern of 12 GABAA receptor subunits." and "Immunocytochemistry and pharmacological analysis of whole-cell GABA-currents in these neurons revealed that all carry the gamma2-subunit protein and that all receptors contain at least one gamma-subunit." -> names gamma2 in histaminergic TMN neurons (rows 55-57 population), independent group from Uygun/Wisden.
  - PMID 22993424 Zecharia et al. 2012 J Neurosci 32:13062-75 doi 10.1523/JNEUROSCI.2931-12.2012 PMC3466043: "We tested both these hypotheses in mice by genetically removing ionotropic GABA(A) or metabotropic GABA(B) receptors from histidine decarboxylase-expressing neurons." (the deletion used is of the gamma2 gene in HDC neurons in that paper's methods -- NOT YET CHECKED in the full text; abstract names no subunit). Full text to read before this is used.
  - PMID 11172926 (Sergeeva 2001, glycine responses in TM neurons) and PMID 16965543 (P2Y) are not about GABA-A subunit identity; not used.

## STOP, 2026-12-28: the model fell back from Fable 5.2 to Opus 5
A system notice in this turn states the pass is now powered by Opus 5 (claude-opus-5), not Fable 5.2 on which it
started. CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and reported, not finished
on the fallback model." This pass is research (reading sources and judging whether one names a gene for a step), so it
stops here. No row was edited, nothing was committed, no licence was verified, and no verdict was recorded beyond the
notes above. Everything read on Fable is in this log and in report.md; the searches still owed are listed at the end
of report.md.

# RESTART, 2026-12-29 (UTC). Model: Fable 5.2 (claude-fable-5-2). Repository at b744186f.
- R0: read predecessor's report.md, report.progress.md, pages/ listing; re-read the 13 rows at b744186f (unchanged). Scope of this restart: rows 26, 27, 55, 56, 72, 73, 78, 79; plus second sources for 74 and 77, and the autoreceptor defect of 77-79. Rows 25, 57, 71, 74 not redone.
- Next: retry Europe PMC fullTextXML for PMC5057237; then PMC5148237, PMC3466043; Sergeeva 2002 and Paul 2012 full texts.
- R1 (2026-12-29T00:24-00:27Z): Europe PMC fullTextXML answered HTTP 500 again for PMC5057237, PMC5148237, PMC3466043 (transient, not refusals; two attempts each this restart). www.jneurosci.org answered 403 for both J Neurosci full texts (a refusal). www.nature.com's robots file answered 503 twice (rules unknown; not read). Second source tried and it worked: PMC's own article pages, read with experiments/read_public_page.py --
    PMC3466043 (Zecharia 2012) -> pages/a67781521d9e8338.html sha256 a67781521d9e833834092a5c680bc417c82b9877cac7522c6f08ed7403706dad (plain text pages/PMC3466043.plain.txt)
    PMC5148237 (Uygun 2016)   -> pages/26c6513b89d35b54.html sha256 26c6513b89d35b5446722c5cdc4fb3593a2e2f4362ceceb9525006ed17dc403f (plain text pages/PMC5148237.plain.txt)
    PMC5057237 (Sun 2016)     -> pages/71bf5c248df35304.html sha256 71bf5c248df3530439317943b67f14c380567d85df12f0ec204a70470103f5a3 (plain text pages/PMC5057237.plain.txt)
  The PubMed connector's full-text tool returned title and abstract only for PMC5057237 and PMC3466043 ("PMC sent no full text").
- R2: the three full texts grepped for subunit statements. Three findings, all bearing on rows 55 and 56 (histaminergic TMN); see report.md section "Rows 55-56, second pass". Nothing yet read this restart bears on rows 26, 27, 72, 73, 78, 79; Sergeeva 2002's own RT-PCR table was not reached.

## STOP, 2026-12-29: the model fell back from Fable 5.2 to Opus 5 (second time)
A system notice in this turn states the pass is now powered by Opus 5 (claude-opus-5). CLAUDE.md, "Models": "A
research step whose model falls back from Fable is stopped and reported, not finished on the fallback model." The
brief for this restart repeats it. So the pass stops here, at the same point in the work as its predecessor, after
reading three full texts. No row was edited, nothing was committed, no licence was verified. Next step when a Fable
pass restarts: Sergeeva et al. 2002 (PMID 12405960) single-cell RT-PCR table, then the raphe beta/gamma searches.
