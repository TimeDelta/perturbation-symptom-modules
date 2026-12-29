# Progress log: GABRA1 on three rows (25, 54, 69)

Started 2026-12-29 (UTC). Model: Fable 5.2. Apply nothing; scratchpad only.

## Step 1 (PubMed connector, metadata of PMID 24973971, Corteen et al. 2015, doi 10.1007/s00429-014-0824-7)
- Abstract only so far (no saved copy; text returned by the PubMed connector). Verbatim from the abstract:
  - "all serotonergic neurons expressed immunoreactivity for the GABAAR alpha2 and 3 subunits, although the respective signals were co-localised to varying degrees with inhibitory synaptic marker proteins."
  - "Only a topographically located sub-population of serotonergic neurons exhibited GABAAR alpha1 subunit immunoreactivity."
  - "However, all GABAergic as well as non-GABAergic, non-serotonergic neurons within the DRN expressed GABAAR alpha1 subunit immunoreactivity."
- So: alpha1 IS named for serotonergic DRN neurons, but only for a sub-population; the principal alpha subunits named for all 5-HT neurons are alpha2/alpha3.
- Next: full text of Corteen (PMC?) for which subpopulation and subcellular site; then older rat studies (Gao 1993 PMID?; Rodriguez-Pallares).

## Step 2 (PubMed searches, 29 Dec 2026)
- Q1 "(tuberomammillary OR histaminergic) AND GABA-A receptor AND (alpha1 OR subunit)" -> 15: 22192818 12405960 17557503 27807161 32435195 15214862 26074818 25304183 17496723 23799902 22880010 15634770 21735059 23637894 19228970
- Q2 "(dorsal raphe OR serotonergic neurons) AND GABA-A receptor AND alpha1 subunit AND (immunoreactivity OR mRNA OR expression)" -> 10: 37392819 38293836 26365570 24055683 24973971 9254031 33240045 11918349 20575797 19950251
- Q3 "(primary afferent OR dorsal root ganglion) AND GABA-A receptor AND alpha1 subunit AND (terminals OR presynaptic OR spinal cord)" -> 10: 25637443 10465455 22522945 18202657 24920633 19915682 9192680 12207960 18063479 17444490
- Next: read metadata/abstracts of all three lists.

## Step 3 (abstracts read via PubMed connector, 29 Dec 2026)
Row 54 (TMN histaminergic):
- May et al. 2013, Br J Pharmacol 170:222-32, PMID 23799902, doi 10.1111/bph.12280, PMC3764863: "TMN neurons express nine different subunits of the GABAA receptor (GABAA R) with three alpha- (alpha1, alpha2 and alpha5) and two gamma- (gamma1, gamma 2) subunits"; "Potencies and efficacies of these compounds are in line with the dominance of alpha2- and alpha1-subunit containing receptors associated with gamma2- or gamma1-subunits." => alpha1 NAMED for TMN histaminergic neurons. Need full text for whether identity of neurons confirmed (HDC) and the site.
- Baeckberg et al. 2004, J Neuroendocrinol 16:589-604, PMID 15214862, doi 10.1111/j.1365-2826.2004.01207.x: "In neurones of the tuberomammillary nucleus, GABA(A)R alpha(2) and alpha(5) subunits were colocalized with histidine decarboxylase" -- alpha1 NOT colocalised with HDC at protein level. Disagreement to record.
- Sergeeva et al. 2002, PMID 12405960, single-cell RT-PCR of 12 subunits in TMN neurons: abstract names only gamma subunits; need full text.
Row 25 (serotonergic raphe):
- Li C et al. 2024, J Psychopharmacol 38:188-199, PMID 38293836, doi 10.1177/02698811241227672, PMC10921389: "The GABA_A_ alpha1 subunit is a constituent of the most abundant GABA_A_ subtype in the brain and the most highly expressed subunit in 5-HT DRN neurons"; mice with "5-HT neuron-specific knockout of alpha1-GABA_A_ receptors". => alpha1 NAMED for serotonergic neurons. Full text next.
- Corteen 2015 (above): alpha1 only in a topographic sub-population of 5-HT neurons.
- Counter-evidence: Rodriguez-Pallares et al. 2001, Recept Channels 7:471-8, PMID 11918349: "serotonergic neurons in raphe also showed a high level of labeling of alpha3, while there was a lack of immunoreactivity for the alpha1-subunit". Hama, Fritschy & Hammond 1997, J Comp Neurol 384:337-48, PMID 9254031, doi 10.1002/(sici)1096-9861(19970804)384:3<337::aid-cne2>3.0.co;2-4 (ventromedial medulla, not DRN): "No alpha1-subunit-immunoreactive neurons colocalized serotonin."
Next: full texts (PMC3764863 May 2013, PMC10921389 Li 2024, Corteen if available) and the row-69 primary-afferent search results.

## STOP (29 Dec 2026): model notice
A system notice mid-run reported the model as Opus 5 (claude-opus-5), not Fable. Per the brief and CLAUDE.md
("Research is done on Fable"; "A research step whose model falls back from Fable is stopped and reported, not
finished on the fallback model"), this pass STOPPED here. Everything below was gathered before the notice.
Nothing was applied; no project file was touched.

## Step 4 (row-69 search results, abstracts read before the stop)
- Lorenzo et al. 2014, J Neurosci 34:8300-17, PMID 24920633, doi 10.1523/JNEUROSCI.0159-14.2014, PMC6608243:
  "The alpha1 GABA(A)R was also absent from these terminals. In contrast, the GABA(A)R alpha2/alpha3/alpha5 and
  beta3 subunits were significantly expressed in both terminal types". NOTE: CGRP+/IB4+ i.e. SMALL-DIAMETER
  (nociceptive) terminals -- the brief already rules this is a different afferent class from Betelli's low-threshold
  A-fibres, so it neither supports nor refutes row 69's step; it is only an absence in another class.
- Paul, Zeilhofer & Fritschy 2012, J Comp Neurol 520:3895-911, PMID 22522945, doi 10.1002/cne.23129: THE KEY PAPER
  FOR ROW 69. Abstract: "Finally, all four subunits could be detected within primary afferent terminals. C-fibres
  predominantly contained either alpha2 or alpha3 subunit immunoreactivity; terminals from myelinated (Abeta/Adelta)
  fibers were colabeled in roughly equal proportion with each subunit." The four subunits studied are alpha1, alpha2,
  alpha3, alpha5 ("a distinct, partially overlapping laminar distribution of alpha1-3 and alpha5 subunit
  immunoreactivity in laminae I-V"). So alpha1 appears to be named for MYELINATED (Abeta/Adelta) primary afferent
  terminals, which IS Betelli's low-threshold afferent class, at the presynaptic terminal.
  *** NOT YET VERIFIED: the abstract's "all four subunits" / "each subunit" must be checked against the paper's
  Results and figures to confirm alpha1 specifically is reported in myelinated terminals, and in lamina III/IV.
  No PMC id returned for this PMID; full text not yet read. THIS IS THE NEXT STEP for a Fable pass. ***
- Carlton, Zhou & Coggeshall 1999, Neuroscience 93:713-22, PMID 10465455, doi 10.1016/s0306-4522(99)00101-3:
  "the present study localizes beta2/beta3 and alpha1 subunits of the GABA(A) receptor on 10-14% of the unmyelinated
  primary afferents axons in the glabrous skin of the cat paw". PERIPHERAL terminals, UNMYELINATED axons, cat skin --
  wrong site (peripheral, not spinal central terminal) and wrong afferent class for row 69.
- Others in that search (Knabl 2008 PMID 18202657; Waldvogel reviews; Paysan 1997; Studler 2002; Miletic 2008) do not
  name alpha1 at primary-afferent terminals.
