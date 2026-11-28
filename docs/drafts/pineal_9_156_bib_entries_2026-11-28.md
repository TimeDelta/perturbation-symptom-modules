# Bibliography entries for decision 9.156, for the papers the owner keeps (draft, 28 November 2026)

Status: a draft. Nothing here is in `docs/references.bib` yet. Row 9.156 of `docs/open_decisions.md` owes "entries in
`docs/references.bib` for the papers the owner keeps, built on Fable", so which of the 19 below are added is the owner's
to say; once the owner names them, each is copied into `docs/references.bib` as it stands.

The entries were built on Fable on 28 November 2026 by the recheck of row 9.156 (its saved pages are in
`data/raw/public_pages/fable_2026-11-28/recheck_9_156/`, which git does not track). Every field was read from the
PubMed record and confirmed against Europe PMC, by the convention of commit `8ad304c`, and each note says what is held:
the full text for `munoz2022microglia`, the abstract or less for the other eighteen (`cowen1983atenolol` has no
abstract). An independent quote check found all 58 quotations of the notes in the records and two faults, both
corrected on commit: the 1976 Moller entry gave the author's name a letter neither record prints, and the header said
PubMed and Europe PMC agree on every field where Europe PMC holds no PMCID for `kiecker2018origins`.

The works by what row 9.156 uses them for: the class statement that circumventricular organs lie outside the barrier
(Kaur and Ling 2017, Kiecker 2018, Duvernoy and Risold 2007); rodent permeability (Ermisch et al. 1985, Greenberg et
al. 1976, Matsushima and Reiter 1975, Hewing and Bergmann 1985); the human anatomy (Moller 1976, Duvernoy et al. 2000,
Moller and Baeres 2002, Munoz 2022); human imaging (Horsburgh and Massoud 2013, Barkovich et al. 1997); and the
atenolol trials (Stoschitzky et al. 1999, Arendt et al. 1985 twice, Paparrigopoulos 2002, Brismar et al. 1988, Cowen
et al. 1983).

```bibtex
% Entries for decision 9.156 (the pineal class and the blood-brain barrier), built on Fable 5.2 on 28 November 2026.
% None of these 19 works was in docs/references.bib (grep of every DOI, PMID and PMCID, 28 November 2026).
% Every field was read from the PubMed record (PubMed connector, 27 and 28 November 2026) and confirmed against Europe
% PMC's REST service (one search for the 19 PMIDs, 28 November 2026, saved as
% data/raw/public_pages/fable_2026-11-28/recheck_9_156/pages/f3ccb79a2c49dbf9.txt). The two agree on every field
% but one: Europe PMC holds no PMCID for kiecker2018origins, where PubMed gives PMC5835788 (corrected on commit; the
% entry's note says so). Europe PMC prints the DOIs of moller1976ultrastructure, hewing1985differential and
% kaur2017circumventricular in lower case. All are journal articles or reviews; none is a preprint.

@article{kaur2017circumventricular,
  author  = {Kaur, Charanjit and Ling, Eng-Ang},
  title   = {The circumventricular organs},
  journal = {Histology and Histopathology},
  year    = {2017},
  volume  = {32},
  number  = {9},
  pages   = {879--892},
  doi     = {10.14670/HH-11-881},
  pmid    = {28177105},
  note    = {ABSTRACT ONLY is held (PubMed record, saved 27 November 2026 in pubmed_metadata_batch1.json; Europe PMC gives it as not open access). Review. Decision 9.156, the class statement for "outside": the circumventricular organs "are characterized by a lack of blood-brain barrier" and "The pineal gland, median eminence, neurohypophysis and the subcommisural organ are classified as secretory" (spelling as in the record). A statement about the class, with no species and no measurement in the abstract. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026 (published online 8 February 2017, issue dated September 2017).}
}

@article{duvernoy2007circumventricular,
  author  = {Duvernoy, Henri M. and Risold, Pierre-Yves},
  title   = {The circumventricular organs: an atlas of comparative anatomy and vascularization},
  journal = {Brain Research Reviews},
  year    = {2007},
  volume  = {56},
  number  = {1},
  pages   = {119--147},
  doi     = {10.1016/j.brainresrev.2007.06.002},
  pmid    = {17659349},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). Review and comparative atlas. Decision 9.156: the circumventricular organs, the "pineal gland" listed among them, are studied for "the specific characteristics of the vascular architecture of these organs: their capillaries have a wall devoid of blood-brain barrier, as opposed to central capillaries"; "based on a unique set of histological preparations from 12 species of mammals and 5 species of birds". The abstract states the absence of a barrier for the class and does not say which species or which organs it was shown in. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026 (published online 18 June 2007).}
}

@article{ermisch1985blood,
  author  = {Ermisch, A. and R{\"u}hle, H. J. and Landgraf, R. and Hess, J.},
  title   = {Blood-brain barrier and peptides},
  journal = {Journal of Cerebral Blood Flow and Metabolism},
  year    = {1985},
  volume  = {5},
  number  = {3},
  pages   = {350--357},
  doi     = {10.1038/jcbfm.1985.49},
  pmid    = {3897253},
  note    = {ABSTRACT ONLY is held, and PubMed's abstract is cut ("ABSTRACT TRUNCATED AT 250 WORDS"); saved 27 November 2026 in pubmed_metadata_batch1.json; not open access. PubMed tags it a review; the extraction fractions are the authors' own, "In the rat, ... studied in this laboratory". Decision 9.156: "in brain regions with leaky capillaries, e.g., selected circumventricular organs including the pineal gland, neurohypophysis, and choroid plexus, the peptide fraction extracted approaches that of water", against 0.5\% to 2.4\% in regions with tight capillaries. Labelled peptides after an intracarotid bolus, in the rat. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{greenberg1976peptides,
  author  = {Greenberg, R. and Whalley, C. E. and Jourdikian, F. and Mendelson, I. S. and Walter, R. and Nikolics, K. and Coy, D. H. and Schally, A. V. and Kastin, A. J.},
  title   = {Peptides readily penetrate the blood-brain barrier: uptake of peptides by synaptosomes is passive},
  journal = {Pharmacology, Biochemistry, and Behavior},
  year    = {1976},
  volume  = {5},
  number  = {Suppl 1},
  pages   = {151--158},
  doi     = {10.1016/0091-3057(76)90345-2},
  pmid    = {13414},
  note    = {ABSTRACT ONLY is held (PubMed record, saved 27 November 2026 in pubmed_metadata_batch1.json; not open access). The abstract names no species; the record's MeSH terms give "Rats". Decision 9.156 uses one sentence: "the percentage of the originally injected label/g of pineal and pituitary gland tissue was 10-20 X increased as compared with the major brain regions as would be expected by their location outside the blood-brain barrier". The measure is recovered radiolabel after intracarotid injection of labelled peptides (MIF-I, alpha-MSH, AVP), not a concentration of intact peptide. The paper's own thesis, that these peptides "readily penetrated the blood-brain barrier", is not what 9.156 cites it for and is contradicted by ermisch1985blood ("it is unlikely that endogenous peptides pass the BBB in physiologically significant amounts"). Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026; both give the year only.}
}

@article{matsushima1975ultrastructural,
  author  = {Matsushima, S. and Reiter, R. J.},
  title   = {Ultrastructural observations at pineal gland capillaries in four rodent species},
  journal = {The American Journal of Anatomy},
  year    = {1975},
  volume  = {143},
  number  = {3},
  pages   = {265--281},
  doi     = {10.1002/aja.1001430302},
  pmid    = {1155357},
  note    = {ABSTRACT ONLY is held (PubMed record, saved 27 November 2026 in pubmed_metadata_batch1.json; not open access). Electron microscopy of pineal capillaries in rat, mouse, chinchilla and ground squirrel. Decision 9.156, the species difference: "The interendothelial junctions exhibited remarkable species differences with the chinchilla pineal possessing typical tight endothelial junctions while those in the rat, mouse and ground squirrel lacked such endothelial cell associations"; the chinchilla's capillaries were "lined by thick non-fenestrated endothelial cells" and "resembled similar cells within the brain". Structure only; no tracer in the abstract. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{hewing1985differential,
  author  = {Hewing, M. and Bergmann, M.},
  title   = {Differential permeability of pineal capillaries to lanthanum ion in the rat ({Rattus} norvegicus), gerbil ({Meriones} unguiculatus) and golden hamster ({Mesocricetus} auratus)},
  journal = {Cell and Tissue Research},
  year    = {1985},
  volume  = {241},
  number  = {1},
  pages   = {149--154},
  doi     = {10.1007/BF00214636},
  pmid    = {4028114},
  note    = {ABSTRACT ONLY is held (PubMed record, saved 27 November 2026 in pubmed_metadata_batch1.json; not open access). Electron-microscopical tracer study, lanthanum given with the fixative by cardiac perfusion. Decision 9.156, the species difference: "In the rat, endothelial junctions of fenestrated capillaries are permeable to lanthanum. In the gerbil the tracer does not leave the capillaries, which are of the non-fenestrated type throughout the organ." Not quoted in 9.156 and bearing on it: in the golden hamster "in the superficial pineal fenestrated capillaries permeable to lanthanum predominate, the deep pineal possesses capillaries that are, without exception, devoid of fenestrations and impermeable to the tracer", a difference by region within one gland. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026; both give the year only.}
}

@article{moller1976ultrastructure,
  author  = {Moller, M.},
  title   = {The ultrastructure of the human fetal pineal gland. {II}. Innervation and cell junctions},
  journal = {Cell and Tissue Research},
  year    = {1976},
  volume  = {169},
  number  = {1},
  pages   = {7--21},
  doi     = {10.1007/BF00219303},
  pmid    = {1277287},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). PubMed and Europe PMC print the author as "Moller M", and the field follows them (on commit; the pass had written the name with o-slash, which neither record gives). "27 human fetuses (crown-rump length 30-190 mm)"; "Ruthenium red was used in three fetuses as an extracellular marker. The continuous endothelial cells surrounding the capillary lumen were connected by tight junctions. This indicates the presence of a blood-brain barrier." Decision 9.156, the human evidence against "outside": fetal material, and "indicates" is the author's inference from the junctions; the abstract does not say what the marker did at the endothelium. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{munoz2022microglia,
  author  = {Mu{\~n}oz, Estela M.},
  title   = {Microglia in Circumventricular Organs: The Pineal Gland Example},
  journal = {ASN Neuro},
  year    = {2022},
  volume  = {14},
  pages   = {17590914221135697},
  doi     = {10.1177/17590914221135697},
  pmid    = {36317305},
  pmcid   = {PMC9629557},
  note    = {Review. Full text held: read through the PubMed connector's full-text tool on 27 November 2026 (pmc_fulltext_PMC9629557_PMC5835788.json, sha256 40e12c9effaba31b83f5e54bb8a284ef676a072770f36f3d716175527e77f167; the return has no reference list and no page numbers, so quotations are placed by section); Europe PMC gives it as open access, "cc by-nc". Decision 9.156, section "Pineal Gland: A Secretory Circumventricular Organ": "However, in many other species, including humans, pineal capillary permeability appears to be highly dependent on the region within the organ, particularly core areas versus periphery (Duvernoy et al., 2000; Moller and Baeres, 2002). Also, in these species, overall capillary permeability is substantially reduced, as compared to rodents." The first sentence carries the citation and the second carries none; the abstracts of the two works cited (duvernoy2000human, moller2002anatomy) say nothing of permeability, so both sentences rest on this review until those full texts are read. A review of microglia, not a study of the vessels. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026; both date it "2022 Jan-Dec" with the article number in place of pages.}
}

@article{duvernoy2000human,
  author  = {Duvernoy, H. M. and Parratte, B. and Tatu, L. and Vuillier, F.},
  title   = {The human pineal gland: relationships with surrounding structures and blood supply},
  journal = {Neurological Research},
  year    = {2000},
  volume  = {22},
  number  = {8},
  pages   = {747--790},
  doi     = {10.1080/01616412.2000.11740753},
  pmid    = {11149239},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). Review. Cited by munoz2022microglia for region-dependent pineal capillary permeability in humans; the abstract describes architecture only, "the central part of the gland highly vascularized by large sinusoid capillaries and its peripheral part poorly vascularized by small and fine blood vessels", and says nothing of permeability or of a barrier. So, as held, it is not a second source for the review's sentence (decision 9.156); the full text (44 pages) is the paper to request. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{moller2002anatomy,
  author  = {M{\o}ller, Morten and Baeres, Florian M. M.},
  title   = {The anatomy and innervation of the mammalian pineal gland},
  journal = {Cell and Tissue Research},
  year    = {2002},
  volume  = {309},
  number  = {1},
  pages   = {139--150},
  doi     = {10.1007/s00441-002-0580-5},
  pmid    = {12111544},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). Review. Decision 9.156: "Nerve fibers innervating the mammalian pineal gland originate from perikarya located in the sympathetic superior cervical ganglion and the parasympathetic sphenopalatine and otic ganglia. The sympathetic nerve fibers contain norepinephrine and neuropeptide Y as neurotransmitters."; "Biochemical studies have demonstrated numerous receptors on the pinealocyte cell membrane, which are able to bind the neurotransmitters located in the pinealopetal nerve fibers." The abstract places the receptors on the pinealocyte, inside the gland, and says nothing of capillary permeability or of the barrier, so it is not a second source for the sentence of munoz2022microglia that cites it. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026 (published online 18 May 2002).}
}

@article{horsburgh2013circumventricular,
  author  = {Horsburgh, Avril and Massoud, Tarik F.},
  title   = {The circumventricular organs of the brain: conspicuity on clinical {3T} {MRI} and a review of functional anatomy},
  journal = {Surgical and Radiologic Anatomy},
  year    = {2013},
  volume  = {35},
  number  = {4},
  pages   = {343--349},
  doi     = {10.1007/s00276-012-1048-2},
  pmid    = {23247732},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). Retrospective review of "pre- and post-contrast T1-weighted brain 3T MR images in 100 adult patients with normal findings" (the record's MeSH terms also carry Adolescent and Child). Decision 9.156: "The frequency of contrast enhancement of the seven CVOs was as follows: ME in 100 \%, NH in 96 \%, PG in 84 \%, SFO in 1 \%, OVLT in 34 \%, SCO in 0 \%, and AP in 2 \%." The measurement is the frequency of visible enhancement. That the organs "have an incomplete blood-brain barrier (BBB)" is the abstract's opening statement of background, not a finding of the study, and the abstract does not say that the contrast agent is outside the vessels. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026 (published online 18 December 2012).}
}

@article{barkovich1997mr,
  author  = {Barkovich, A. J. and Latal-Hajnal, B. and Partridge, J. C. and Sola, A. and Ferriero, D. M.},
  title   = {{MR} contrast enhancement of the normal neonatal brain},
  journal = {AJNR. American Journal of Neuroradiology},
  year    = {1997},
  volume  = {18},
  number  = {9},
  pages   = {1713--1717},
  pmid    = {9367320},
  pmcid   = {PMC8338466},
  note    = {ABSTRACT ONLY is held: the PMC page https://pmc.ncbi.nlm.nih.gov/articles/PMC8338466/ saved 27 November 2026 (sha256 f6f753c8288c9d83c761ade1ccd8fed79859b675b707818fe1e2d2a6cb6c9607) carries the abstract and a link to a PDF; the PubMed record re-fetched on Fable 28 November 2026 has the same abstract. The full text was not had on 28 November 2026: the PubMed connector returned no text ("PMC sent no full text for PMC8338466"), the PMC PDF answered with a check that the visitor is human, www.ajnr.org answered 403, and Europe PMC's fullTextXML answered 500 twice. No DOI in PubMed or Europe PMC; "Copyright © American Society of Neuroradiology" on the PMC page, not open access. Retrospective, "16 neonates". Decision 9.156: "Enhancement was detected in the choroid plexus, pituitary infundibula, pineal glands, dura, veins and venous sinuses, cranial sutures, and irises of the orbital globes. No enhancement of the brain parenchyma was detected by visual inspection, although some change in signal intensity of the cerebral parenchyma was detected by the region-of-interest intensity measurements, with enhancement factors ranging from 0 to 0.08 (mean, 0.04)." and "the slight enhancement detected was attributed to contrast material in capillaries and small venules". What the abstract supports: the neonatal pineal enhances visibly with "gadolinium chelates" where the parenchyma does not, and the authors call pineal enhancement "expected". What it does not state: that the contrast agent in the pineal is outside the vessels. The same list holds "veins and venous sinuses", which enhance with the agent inside them, and no enhancement factor was measured in the pineal (the regions of interest were basal ganglia, thalami and three hemispheric locations). Fable recheck of 28 November 2026. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{stoschitzky1999influence,
  author  = {Stoschitzky, K. and Sakotnik, A. and Lercher, P. and Zweiker, R. and Maier, R. and Liebmann, P. and Lindner, W.},
  title   = {Influence of beta-blockers on melatonin release},
  journal = {European Journal of Clinical Pharmacology},
  year    = {1999},
  volume  = {55},
  number  = {2},
  pages   = {111--115},
  doi     = {10.1007/s002280050604},
  pmid    = {10335905},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). "a randomized, double-blind, placebo-controlled, cross-over study in 15 healthy volunteers", single oral doses at 1800 hours of "40 mg (R)-propranolol, 40 mg (S)-propranolol, 50 mg (R)-atenolol, 50 mg (S)-atenolol, 25 mg (R,S)-carvedilol, 120 mg (R,S)-verapamil or placebo"; urine collected 2200 to 0600 hours. Decision 9.156: "Mean nocturnal excretion of aMT6s in urine after intake of the drugs was as follows (in microg): placebo 26; (R)-propranolol 24 (-7\%, NS); (S)-propranolol 5 (-80\%, P < 0.001); (R)-atenolol 27 (+7\%, NS); (S)-atenolol 4 (-86\%, P < 0.01); (R,S)-carvedilol 23 (-10\%, NS); (R,S)-verapamil 29 (+14\%, NS)."; melatonin "is produced in the pineal gland mainly during the night by stimulation of adrenergic beta1- and alpha1-receptors" (a background sentence); "Unexpectedly, (R,S)-carvedilol which inhibits both alpha- and beta-adrenoceptors does not decrease melatonin production." The outcome is a urinary metabolite over one night after one dose; no plasma or tissue drug concentration is in the abstract, and the two drugs were given at different doses, so the like falls (-80\% and -86\%) are not a comparison at matched exposure. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{arendt1985immunoassay,
  author  = {Arendt, J. and Bojkowski, C. and Franey, C. and Wright, J. and Marks, V.},
  title   = {Immunoassay of 6-hydroxymelatonin sulfate in human plasma and urine: abolition of the urinary 24-hour rhythm with atenolol},
  journal = {The Journal of Clinical Endocrinology and Metabolism},
  year    = {1985},
  volume  = {60},
  number  = {6},
  pages   = {1166--1173},
  doi     = {10.1210/jcem-60-6-1166},
  pmid    = {3998065},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). An assay paper. Decision 9.156: "both plasma and urinary levels of 6-hydroxymelatonin sulfate were closely related to plasma melatonin, and that the urinary 24-h rhythm was abolished by the beta 1-adrenergic anagonist atenolol" (spelling as in the record). No dose, number of subjects or design in the abstract. The same group and, as far as the abstracts show, the same finding as arendt1985some, so the two are one source for the atenolol effect. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{arendt1985some,
  author  = {Arendt, J. and Bojkowski, C. and Folkard, S. and Franey, C. and Marks, V. and Minors, D. and Waterhouse, J. and Wever, R. A. and Wildgruber, C. and Wright, J.},
  title   = {Some effects of melatonin and the control of its secretion in humans},
  journal = {Ciba Foundation Symposium},
  year    = {1985},
  volume  = {117},
  pages   = {266--283},
  doi     = {10.1002/9780470720981.ch16},
  pmid    = {3836818},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). A symposium chapter that PubMed indexes as a journal article, with the year only and no issue. Decision 9.156: "we have shown that the urinary aMT6s rhythm is closely correlated to that of melatonin in plasma and is completely suppressed by an acute dose of atenolol (100 mg per os), a peripheral beta-adrenergic antagonist". No number of subjects or control condition for the atenolol result in the abstract; "peripheral" is the authors' word for atenolol. The same group as arendt1985immunoassay; one source with it. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{paparrigopoulos2002melatonin,
  author  = {Paparrigopoulos, T.},
  title   = {Melatonin response to atenolol administration in depression: indication of beta-adrenoceptor dysfunction in a subtype of depression},
  journal = {Acta Psychiatrica Scandinavica},
  year    = {2002},
  volume  = {106},
  number  = {6},
  pages   = {440--445},
  doi     = {10.1034/j.1600-0447.2002.02342.x},
  pmid    = {12392487},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). "Overnight urinary melatonin pre- and post-administration of 100 mg oral atenolol was assessed in 36 depressed subjects and 47 controls." Decision 9.156: "Melatonin following atenolol administration was strongly reduced in both groups (P < 0.0001)." A before-and-after comparison with no placebo arm in the abstract (MeSH: Case-Control Studies); the stated aim treats the response as a test of "peripheral beta-adrenoceptor sensitivity". Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}

@article{brismar1988melatonin,
  author  = {Brismar, K. and Hylander, B. and Eliasson, K. and R{\"o}ssner, S. and Wetterberg, L.},
  title   = {Melatonin secretion related to side-effects of beta-blockers from the central nervous system},
  journal = {Acta Medica Scandinavica},
  year    = {1988},
  volume  = {223},
  number  = {6},
  pages   = {525--530},
  doi     = {10.1111/j.0954-6820.1988.tb17690.x},
  pmid    = {3291558},
  note    = {ABSTRACT ONLY is held (PubMed record, re-fetched on Fable 28 November 2026; not open access). Two studies of hypertensive patients: "In one group (n = 10) placebo, atenolol (mean dose 86 mg/day) or propranolol (mean dose 305 mg/day) were given in a double-blind, randomised design. In the other (n = 13) 100-400 mg metoprolol was given daily (mean dose 197 mg). After 4 weeks of treatment all beta-blockers reduced melatonin excretion, but the effect was significant only for metoprolol." Decision 9.156 keeps it as a result that does not fit a simple reading: with ten patients, chronic atenolol and propranolol lowered nightly urinary melatonin without reaching significance; no effect sizes in the abstract. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026; both give the year only.}
}

@article{kiecker2018origins,
  author  = {Kiecker, Clemens},
  title   = {The origins of the circumventricular organs},
  journal = {Journal of Anatomy},
  year    = {2018},
  volume  = {232},
  number  = {4},
  pages   = {540--553},
  doi     = {10.1111/joa.12771},
  pmid    = {29280147},
  pmcid   = {PMC5835788},
  note    = {ABSTRACT ONLY is held (PubMed record, saved 27 November 2026 in pubmed_metadata_batch1.json). The PubMed connector's full-text tool returned no text for PMC5835788 on 27 and again on 28 November 2026 ("PMC sent no full text"); Europe PMC lists no PMCID for it and gives it as not open access. Review of the development of the seven circumventricular organs, the "pineal organ" among them. Decision 9.156 uses one phrase, a class statement: sensory and secretory roles "facilitated by increased vascularisation and the absence of a blood-brain barrier". No species and no measurement in the abstract. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026 (published online 27 December 2017, issue dated April 2018).}
}

@article{cowen1983atenolol,
  author  = {Cowen, P. J. and Fraser, S. and Sammons, R. and Green, A. R.},
  title   = {Atenolol reduces plasma melatonin concentration in man},
  journal = {British Journal of Clinical Pharmacology},
  year    = {1983},
  volume  = {15},
  number  = {5},
  pages   = {579--581},
  doi     = {10.1111/j.1365-2125.1983.tb02099.x},
  pmid    = {6860537},
  pmcid   = {PMC1427710},
  note    = {TITLE ONLY is held: PubMed has no abstract for it ("[Abstract not available]"), and the PubMed connector's full-text tool returned no text for PMC1427710 on 28 November 2026 ("PMC sent no full text"); Europe PMC holds it (inEPMC Y) as not open access. Nothing is asserted from it beyond its title, which decision 9.156 names as a further report that atenolol lowers melatonin in humans; dose, subjects and design are not known to the project. The paper to read before it is counted as a source. Fields read from the PubMed record and confirmed against Europe PMC on 28 November 2026.}
}
```
