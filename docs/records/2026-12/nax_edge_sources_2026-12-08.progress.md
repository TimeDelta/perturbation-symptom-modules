# Progress log: Nax edge challenge, sources pass (Fable 5.2, claude-fable-5-2), 8 December 2026

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> This is the progress log of a research pass on Fable 5.2 (`claude-fable-5-2`), and the only text the pass left. It
> stopped after step 9 of this log, whose last "Next" is the bibliography drafts and then the report, when the workflow's
> usage credits ran out ("API Error: Usage credits ran out before the response was finished", journal `wf_034ee2c3-a03`).
> That was before its report `sources.md` and its bibliography drafts were written. The workflow's Fable check of the pass and its settling step did not run ("You've hit your Fable
> limit"). So nothing here has been checked: it is a working log, not findings.
>
> Step 2 is stamped "14:12Z". That is earlier than the run's start, 19:11:48 UTC, so the time cannot be right as printed.
>
> Its saved pages, `sources_pages/` in the session's scratch folder `nax_edge_challenge_1208/`, are third-party pages and
> are not filed. `nax_edge_sources_2026-12-08_pages_manifest.tsv` beside this log pins each file of that folder by size
> and SHA-256, and each page by address and time read, the plain-text copies (`*_plain.txt`) included. The last page
> (`642565d9f6b23d93.txt`, 19:30:02 UTC) was read after step 9 and is not logged.
>
> The `trace.md` of step 9 is the engineering trace filed as `nax_edge_trace_2026-12-08.md`. The record and amendment of
> step 1 are on `main`: `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md` and `docs/preregistration.md`, item
> 37a. Paths to the worktree `record-answers-1208` name the session's checkout of `main` on 8 December 2026.
>
> Known since, dated: the option (c) of step 1's amendment was reversed by the owner to option (b) on 8 December 2026
> (`docs/preregistration.md`, "Amended 8 December 2026, later").

Report: sources.md beside this file. Saved pages: sources_pages/. Nothing in any worktree is edited.

- Step 1 (done). Read the record `record-answers-1208/docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md` (sections 1 to 13,
  corrections, addition) and the amendment paragraph "Amended 8 December 2026: Nax takes no conductance edge" of item 37a
  (`docs/preregistration.md` lines 2910 to 2958 of that worktree). Held already: Noland 2022 (full), Matsumoto 2015 (full),
  Hiyama 2024 review (full), Salgado-Mozo 2023 (author-site PDF, question 70 open), abstracts of Hiyama 2013, Grob 2004,
  Tremblay 2011, Gautron 2001; HPA single-nucleus SCN7A values. Not held: Shimizu 2007, Hiyama 2002, Watanabe 2006, Berret 2013.
  The amendment's stated ground for (c): "no current at resting sodium shown in any source read" plus "the brief's rule for weak
  sources". It does not use the words of CLAUDE.md's first Modelling rule. Next: PubMed for Shimizu 2007 and the S1-S3 sources.
- Step 2 (done, 14:12Z). PubMed connector: citation lookup confirms Shimizu et al. 2007 = PMID 17408578, Neuron 54(1):59-72,
  doi 10.1016/j.neuron.2007.03.014, "Glial Nax channels control lactate signaling to neurons for brain [Na+] sensing"; no PMCID
  (id converter). Abstract held: "direct interaction between Na(x) channels and alpha subunits of Na(+)/K(+)-ATPase, which brings
  about Na-dependent activation of the metabolic state of the glial cells ... lactate, as well as Na, stimulated the activity of
  GABAergic neurons in the SFO". Hiyama 2002 PMID 11992118 no abstract, no PMCID. Other abstracts read through the connector:
  Noda 2006 Neuroscientist (16394195), Noda & Hiyama 2015 Neuroscientist (24962095: "preferentially expressed in the glial cells of
  sensory circumventricular organs"), Noda & Hiyama 2015 Pflugers Arch (25491503, PMC4325189: "Nax populates the cellular processes
  of astrocytes and ependymal cells enveloping neurons"), Nagakura 2010 (20138121: Nax-KO mice normal vasopressin response),
  Watanabe 2002 (12213645), Hiyama 2004 (15496663, PMC6730094), Noda 2007 Exp Physiol (17350991: "exclusively localized to
  perineuronal lamellate processes extending from ependymal cells and astrocytes"). Next: full texts via Europe PMC XML
  (PMC4325189; Nehme 2012; Berret 2013; Watanabe 2000/2006; Grob 2004 retry), Shimizu full-text routes.
- Step 3 (19:13-19:18Z). Europe PMC search (saved c38ca344fa615b57.txt) gave PMCIDs/OA flags. Europe PMC fullTextXML via
  experiments/read_public_page.py into sources_pages/: PMC4325189 Noda & Hiyama 2015 Pflugers Arch (read, 1cf03d17...);
  PMC4255601 Berret 2014 Front Cell Neurosci (read, fd64b40b...); PMC12678020 Salgado-Mozo 2025 J Neuroendocrinol review (read,
  bd07e762...); PMC9583022 Miyata 2022 Front Neurosci review (read, ea53c216...). Transient, to retry: PMC3400090 Nehme 2012
  (timeout 19:14:03Z). HTTP 500 (transient by the rule; same answer the record got for J Neurosci items, core records isOpenAccess N):
  PMC6619214 Berret 2013 (19:17:25Z), PMC6772860 Watanabe 2000 (19:17:35Z), PMC6729411 Grob 2004 (19:18:03Z), PMC6730094 Hiyama 2004
  (19:18:38Z). Shimizu 2007, Watanabe 2006, Hiyama 2002/2013, Nomura 2019, Sakuta 2016/2020: no PMCID, isOpenAccess N.
  Next: extract from the four read; retry Nehme; connector full text for the J Neurosci PMCIDs.
- Step 4 (done). Read Noda & Hiyama 2015 Pflugers Arch 467:465-474 (PMC4325189, saved 1cf03d17434316e8.txt, stripped copy
  1cf03d17_plain.txt; licence sentence on the article: "Open Access This article is distributed under the terms of the Creative
  Commons Attribution License which permits any use, distribution, and reproduction in any medium, provided the original author(s)
  and the source are credited"). Same laboratory as Shimizu 2007 (a review, not independent). Key passages:
  * cell class: "the Na x -immunoreactive cells in these loci were revealed to be glial fibrillary acidic protein (GFAP)-positive
    glial cells (astrocytes and ependymal cells)"; "Na x channels are specifically expressed in perineuronal processes of astrocytes
    and ependymal cells enveloping particular neural populations, including GABAergic neurons in the SFO"; "glial cells, not neurons,
    are the primary site of [Na + ] sensing".
  * other loci (lacZ): "medial preoptic area, the anterior and dorsomedial part of the hypothalamic area, dorsomedial part of the
    interpeduncular nucleus, medial part of the median raphe (so-called rhabdoid nucleus), mesencephalic nucleus of the fifth cranial
    nerve, medial habenular nucleus, median eminence, and neurohypophysis"; "relatively weak lacZ expression was detected in the
    cerebral cortex in layer IV of the lateral area ... and the basolateral amygdala"; MnPO dispute restated ("we could not detect
    any signals in rat MnPO immunohistochemically (our unpublished data)").
  * mechanism (restating Shimizu 2007): "Na x channels stably interact with a1 and a2 subunits of Na + /K + -ATPase via its
    carboxyl-terminus region"; "[Na + ] o -dependent activation of Na x leads to stimulation of Na + /K + -ATPase activity";
    glucose uptake WT not KO, abolished by ouabain; "lactate release from the SFO tissue of WT, but not of Na x -KO mice, was
    upregulated by incubation with hypertonic Na + solution"; GABAergic neuron firing potentiated in WT not KO, blocked by MCT
    inhibitor; mechanism "depolarization of GABAergic neurons, due, in part, to the inactivation of the ATP-sensitive K channel".
    Summary: "Na x channels open, and the [Na + ] i is increased. This leads to activation of Na + /K + -ATPase".
    Nothing in the review describes a membrane-potential change of the glial cell as the signal.
  * native-cell measurements (S3): Na imaging of SFO cells, "persistent Na + influx" above threshold "~150 mM" (Hiyama 2002),
    control 145 mM vs 170 mM; patch clamp on "Na x -positive SFO cells derived from WT mice" (Hiyama 2013): "C 1/2 was 161 mM"
    without ET-3, "the C 1/2 value shifted to 133 mM" with 1 nM ET-3; "ET-3 at 50 pM did not affect Na x gating"; plasma/CSF ET-3
    13-32 pM; "Even under hydrated (normal) conditions, ET-3 level expressed in the SFO could modulate the [Na + ] o dependency".
  Next: Berret 2014, Salgado-Mozo 2025, Miyata 2022 XMLs; Shimizu/Hiyama 2013 publisher routes; Nehme retry.
- Step 5 (19:20-19:22Z). Nehme 2012 XML read on the third request (PMC3400090, saved f7c0b3c0d7587ba1.txt, 19:20:51Z).
  Publisher routes for works without open full text, via the reader: cell.com Neuron page for Shimizu 2007 REFUSED (robots, 19:21:42Z);
  doi.org for it lands on linkinghub.elsevier.com stub only (saved 97dca905..., not the article); cell.com Cell Metab page for
  Hiyama 2013 REFUSED (robots, 19:21:49Z), doi stub only (fddb7e7c...); journals.physiology.org for Watanabe 2006 REFUSED (robots,
  19:21:56Z); jneurosci.org for Watanabe 2000 REFUSED (HTTP 403, 19:21:58Z). Refusals respected; no cache or mirror used.
  frontiersin.org page for Nehme 2012 read (86bb3dd9..., HTML; the XML is the copy used).
  PubMed connector full-text tool for PMC6772860 (Watanabe 2000), PMC6619214 (Berret 2013), PMC6729411 (Grob 2004): "PMC sent no
  full text", abstracts returned. Watanabe 2000 abstract (J Neurosci 20(20):7743-7751, doi 10.1523/JNEUROSCI.20-20-07743.2000):
  "Na v 2 was expressed in neurons and ependymal cells in restricted areas of the CNS, particularly in the circumventricular organs".
  Berret 2013 abstract (J Neurosci 33(7):3067-78, doi 10.1523/JNEUROSCI.4801-12.2013): rat MnPO dissociated neurons; "Na+ current
  evoked with hypernatriuric solution was diminished in the absence of ATP/GTP"; strophanthidin "did not alter either the membrane
  resistance or the Na+ reversal potential, the conductance and the permeability of the NaX channel decreased significantly".
  Also read (step 4b): Salgado-Mozo 2025 review (bd07e762, CC BY-NC-ND sentence on article): "In contrast to OVLT and SFO, where
  Na X is prominently expressed in glial cells, previous work has shown that Na X is expressed in MNCs but not astrocytes in the SON"
  (refs 79, 125); Scn7a knockdown lowers c-Fos in MNCs after NaCl injection in vivo. Miyata 2022 review (ea53c216, CC BY): "The
  expression of the Na x channel occurs specifically at astrocytes and tanycytes in the CVOs such as the OVLT, SFO, ME, and NH
  (Watanabe et al., 2000, 2006)" - a third laboratory (Kyoto Inst. Tech.) but citing the Noda lab's data, so a restatement.
  Next: Nehme 2012 and Berret 2014 passages.
- Step 6 (done). Read Nehme, Henry, Mouginot, Drolet 2012 Front Neuroanat 6:26 (PMC3400090, f7c0b3c0d7587ba1.txt, plain copy
  f7c0b3c0_plain.txt; CC BY sentence on article). Independent laboratory (Laval), own antibody (peptide-block validated, NOT
  knockout-validated). Findings: rat AND mouse: Nax with vimentin+ cells (ependymocytes/tanycytes) in ME, with magnocellular neurons
  in SON and PVN, in neurons of area postrema. "Na X was present in both NeuN and vimentin positive cells in the subfornical organ
  and the vascular organ of the lamina terminalis of the rat whereas Na X was only colocalized with vimentin positive cells in the
  mouse circumventricular organs"; "Na X immunostaining was not colocalized with NeuN or GFAP immunostaining" (mouse OVLT);
  rat MnPO NeuN+ cells positive, mouse MnPO negative. Their history of the Noda lab's own shift: "The initial study ... showed that
  the gene was highly colocalized with neurofilaments and not with glial fibrillary acidic protein (GFAP) in the SFO and OVLT of the
  mouse (Watanabe et al., 2000) ... In contrast, Na X was later reported to colocalize with glia-specific glutamate transporter
  (GLAST) ... exclusively expressed in ependymal cells and astrocytes in these organs (Watanabe et al., 2006)". Discussion: neuronal
  mechanism "allows the transduction of both hypo- and hypernatriuric signals into membrane hyperpolarization and depolarization";
  glial mechanism "may lead to lactate release ... reported in the mouse SFO (Shimizu et al., 2007). This mechanism will be engaged
  under hypernatriuric conditions only".
  Next: Berret 2014; later-work abstracts (Nomura 2019, Sakuta 2016/2020, Unezaki 2014, Tu 2017); single-cell atlas second source
  for cell class; Hiyama 2002 routes.
- Step 7 (19:23-19:25Z). Independent transcriptomic sources for cell class (Europe PMC XML, each CC BY on the article):
  Sullivan, Potthoff, Flippo 2022 Cells "Tany-Seq" (PMC9104898, ef926e88a61b09e4.txt): Scn7a is one of the tanycyte SUBTYPE
  markers used and within the top ten differentially expressed genes of its cluster; Chen et al. 2020 eNeuro (PMC6984808,
  0349f911c57a3b95.txt), mouse neurohypophysis scRNA-seq: "Col25a1, Scn7a, and Srebf1 were selected as pituicyte panel of markers";
  "Scn7a, Col25a1, and Adm were reported as b2 tanycyte markers (Campbell et al., 2017; Rodriguez-Rodriguez et al., 2019)";
  Yoo et al. 2019 Front Neurosci (PMC6433882, 31ea9d1c2caaa60e.txt): "In tanycytes, leptin infusion significantly reduces
  expressions of the voltage-gated sodium channel Scn7a". So three laboratories outside the Noda group place Scn7a mRNA in
  tanycytes/pituicytes (specialised ependymoglia of median eminence and neurohypophysis) in mouse.
  Abstracts read from Europe PMC core records (0cc63a78c223c36c.txt): Watanabe 2006 ("Na(x) is exclusively localized to
  perineuronal lamellate processes extended from ependymal cells and astrocytes"; "glial cells isolated from the subfornical organ
  ... were sensitive to an increase in the extracellular sodium level, as analyzed by an ion-imaging method"); Nomura 2019 Neuron
  101:60 ("OVLT neurons projecting to the PVN are activated via acid-sensing ion channel 1a (ASIC1a) by H+ ions exported from
  Nax-positive glial cells"); Sakuta 2016 and 2020 (EETs as gliotransmitters to TRPV4 neurons; Nax-positive cells express Cyp2c44);
  Unezaki 2014 (Schwann cells: lactate release lower in Nax-/-; ET-1 via ETB); Berret 2014 abstract; Sakuta 2020 SLC9A4.
  Search list of 2016-2026 work saved 24edd1ea6667509d.txt (96 hits; screened by title).
  Next: Kinsman 2017/2020 (Stocker lab, OVLT neurons intrinsic NaCl sensing), Guyenet 2017, Noda & Matsuda 2022, Davis 2022.
- Step 8 (19:26-19:27Z). Europe PMC XML: PMC9363595 Noda & Matsuda 2022 Proc Jpn Acad Ser B 98(7):283-324 (read, 6b403d59125169a4.txt,
  plain 6b403d59_plain.txt; licence on the article "Published under the terms of the CC BY-NC license"; the Noda laboratory's
  latest review, not independent). KEY for S3 (it describes Hiyama 2013's native-cell recordings, which the record held only as an
  abstract): "Our electrophysiological study using a Na x -positive subset of SFO cells from WT mice showed that the influx of Na +
  through Na x was dose-dependently induced by endothelin-3 (ET-3) at concentrations of 0.1-10 nM in a 145 mM [Na + ] solution
  (Fig. 2 A)"; "a peak being observed at ~10 nM with [Na + ] o of 140 mM (Fig. 2 B); the [ET-3] that elicited C 1/2 was 0.52 nM";
  "BQ788 completely suppressed the ET-3-induced current response"; "Glial cells isolated from the SFO of Na x -KO mice did not show
  any current by ET-3 or [Na + ] o"; without ET-3 "C 1/2 value was 157 mM", with 1 nM ET-3 "133 mM"; "An increase, but not a
  decrease, in [Na + ] o from physiological levels induced a response by Na-sensitive cells"; Fig. 2A legend "Whole-cell current
  responses of astrocytes in the SFO of WT and Na x -KO mice to ET-3". Fig. 3B legend: lactate release "in Ringer's solution
  containing 145 and 160 mM Na +". (Note the text says 145 mM in one sentence and 140 mM in the next/legend; recorded as printed.)
  Also read: Davis, Paterson, Herring 2022 Front Physiol (PMC9247455, 971483540fd14e1b.txt, CC BY): rat stellate sympathetic neurons,
  whole-cell, response to raised NaCl "prevented by siRNA-mediated knockdown of Na x" - an independent (Oxford) native-neuron
  knockdown measurement, peripheral.
  HTTP 500 (transient): PMC5794027 Kinsman 2017 (19:26:05Z), PMC7055145 Kinsman 2020 (19:26:28Z), PMC5145757 Guyenet 2017 (19:26:52Z).
  Next: trace.md check; code read for S4; Davis 2022 details; retry of 500s once; bib drafts; report.
- Step 9 (19:27-19:29Z). trace.md present (engineering trace, complete; read its summary, T4, T5). Points taken for S4: VM_c is
  "neuronal membrane potential" on Dusterwald 2018 rodent central neuron constants, one node, weight 1 in every cell-class channel;
  at HEAD an SCN7A gain moves VM_c DOWN (pool edge -1 x 1.3062 mV; depletion of extracellular Na into other pores); option (b) edge
  +24.5597 mV; Nav/NMDA/nicotinic take full unit edges though closed at rest; EDN3/EDNRB gene nodes exist with no edge to Nax;
  no lactate node on SCN7A paths; HPA human snRNA SCN7A values (astrocytes 4.9, ependymal 3.6, brainstem neurons 150-216,
  schwann 930); HPA regional nTPM hypothalamus 27.5 highest; Siletti dissections include no CVO by name. The held worktree is being
  edited by another session toward option (b) with endothelin wording (not touched).
  Davis 2022 details: baseline 140 mM NaCl; "dose-dependent membrane depolarization following a change in [NaCl] o from 140 mM to
  150-200 mM in stellate ganglia neurons"; response "prevented by siRNA-mediated knockdown of Na x"; no baseline comparison found
  by keyword. Kinsman 2017 (Hypertension 69:163, PMID 27895193) and Kinsman 2020 (J Neurosci 40:2069, PMID 32005766): Europe PMC XML
  HTTP 500 again (19:28:15Z, 19:28:34Z); abstracts read from core records (453355d1372678dc.txt): rat OVLT neurons "intrinsically
  sensitive", "hypertonic NaCl evoked inward currents, despite pharmacological synaptic blockade", steps of 2.5-10 mmol/L; abstracts
  do not name Nax. Full texts NOT read.
  Next: bib drafts (Europe PMC core + PubMed connector), then the report.
