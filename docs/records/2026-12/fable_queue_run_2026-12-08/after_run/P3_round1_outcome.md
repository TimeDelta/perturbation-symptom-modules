# P3: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
P3 is done: the sources support no conductance edge for `MAR_NAX_SODIUM` (sheet option (c)), and no source supports the NALCN class. This was the second round of the pass; it continued from the first round's log and saved pages. The record has 13 sections, with saved pages in `nax_scn7a_pore_class_2026-12-08_pages/` beside it. Nothing was committed, and no code, config, decision row, preregistration text or study-sheet content was edited.

**What the sources show**

- **Noland et al. 2022 (PMC8931054, read in full, CC BY 4.0 verified on the article):** wild-type human Nax gave no current under any condition tried ("failed to reconstitute Na+-activated currents in cells expressing human NaX"), and the structure is "a nonconductive state". The phrase `main` quotes, "non-selective among monovalent cations", describes an engineered triple mutant, Nax-QTT, not the wild-type channel. The mutant's permeability ratios are only in Fig. 3f and are not held.
- **Matsumoto et al. 2015 (PMC4427406, read in full, CC BY 4.0 verified; mouse, Noda laboratory):** "No inward currents" between 130 and 140 mM sodium; the channel opens above about 150 mM, half-maximal at 160 mM. Selectivity is given as Na+ ≈ Li+ > Rb+ > Cs+ by current size, with potassium not tested and no ratios.
- **Salgado-Mozo et al. 2023 (J Neurosci, PMID 37783507; a third independent source this pass found; rat supraoptic neurons with Scn7a knockdown):** a sodium-evoked current graded from +3 mM over a 147 mM baseline, reversing at 17.5 ± 2.5 mV against E_Na of 19.9 mV ("Na+ selective ion channels"). The current at baseline itself was not measured. My own arithmetic in the record shows a non-selective pore would reverse at 12.5 mV, so this favours sodium selectivity without excluding non-selectivity at the 0.05 level.
- **Mouginot laboratory (Grob 2004, Tremblay 2011; abstracts only):** the one line that reports a standing sodium leak. Its attribution to Nax is by co-labelling only, and Matsumoto et al. dispute it.
- **Subunits:** SCN7A alone forms the pore. β3 (SCN3B) can bind but is not shown to be needed; SAP97 and PSD95 are scaffolds; no partner is established.
- **Localisation:** the pinned HPA file's hash was checked and its 48 SCN7A rows re-read, matching the 7 December figures (Schwann cells 930.4 nCPM; brainstem vglut2+ excitatory 215.7). The Gautron 2001 quote was confirmed from its abstract. The HPA licence row was not verified here; nothing in the choice rests on it.

**The choice for the build**

No source shows Nax conducting at resting extracellular sodium, and two independent sources show it closed there. By the brief's test that gives no conductance edge: the node stays as its own population, with no `pore_class` and no weight. If an edge is ever built, the form the sources support is a sodium-only pore.

One engineering point for the build: on held branch C, removing `pore_class="NALCN"` alone would give the node the single-ion sodium weight, which is option (b), not (c). Section 9 names this and the texts to correct, including `main`'s existing comment that misattributes the Noland quotation. Section 10 offers wording for the item 37a (v) amendment, and section 11 drafts eight `references.bib` entries with fields confirmed against Europe PMC.

**Things the session should know**

- The 2023 paper's licence is not verified on a licence sentence: the PDF prints only "Copyright © 2023 the authors", and Europe PMC's metadata says "cc by-nc-sa". It is quotation only.
- I read that paper from the corresponding author's own lab site, after PMC, Europe PMC's PDF address and the journal's site each refused the reader. I judged this an author posting rather than a cache or mirror; if the refusal rule is read more strictly, section 3 falls back to the abstract.
- Every quotation in sections 1 to 3 was checked against the saved copies.
- No text addressed to an AI assistant was met on any page; the PubMed connector's standing attribution notice was followed.
- The record has not had an independent check.

## The pass's next step
Nothing remains for this pass. For the session: run the independent check of the record, put the owner questions (above all section 7.3, the brief's test against the build's convention for gated pores), then file the record and the eight bibliography entries of section 11. When branch C lands, apply the corrections of section 9, making sure `MAR_NAX_SODIUM` carries no conductance edge rather than defaulting to the single-ion sodium weight.

## Owner questions it raised
1. Should Nax follow the brief's test (closed at resting sodium, so no conductance edge), or the build's convention for other gated pores? Nav, NMDA and nicotinic pores are closed at rest yet carry edges. The record states no edge (option (c)) for the build; under the other convention Nax would be a sodium-only pore (option (b)), not the NALCN class. Record section 7.3.
2. Is reading Salgado-Mozo et al. 2023 from the corresponding author's lab site (https://www.bourquelab.mcgill.ca/Salgado%202023.pdf) within the refusal rule, given that PMC, Europe PMC's PDF address and the journal's site each refused the reader? If not, section 3 falls back to the abstract, which lacks the reversal potential; the choice of no edge does not depend on it.
3. The licence of Salgado-Mozo et al. 2023 is unverified on a licence sentence (Europe PMC metadata says cc by-nc-sa; the PDF prints only "Copyright © 2023 the authors"). The address to open is https://www.jneurosci.org/content/43/49/8306.
4. Do you want the mutant's permeability ratios from Noland et al.'s Fig. 3f read from the figure or its source-data file and recorded? They are not in the text and describe the engineered mutant, not the wild-type channel.

## Refusals
[
 "https://europepmc.org/articles/PMC10711705?pdf=render \u2014 the robots file disallows it (2026-12-08T02:21:37Z); respected",
 "https://pmc.ncbi.nlm.nih.gov/articles/PMC10711705/ \u2014 refusal or check that the visitor is human (2026-12-08T02:21:39Z); respected",
 "https://www.jneurosci.org/content/43/49/8306 \u2014 HTTP 403 (2026-12-08T02:21:43Z); respected",
 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10711705/fullTextXML \u2014 not a refusal: HTTP 500 once and two timeouts, retried on the same host; the record is not open access, so the XML is likely not served",
 "PubMed connector full-text tool for PMC10711705 \u2014 returned empty text (\"Some publishers do not let PMC give out their full text as XML\")",
 "Consensus full-text tool for doi 10.1523/JNEUROSCI.1203-23.2023 \u2014 holds no text"
]

## Independent check: verdict sound, blocking 0
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.check.md

Check run on Fable 5.2 (claude-fable-5-2); complete. Verdict: sound, with nothing blocking and nine minor findings. Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.check.md, progress log beside it (nax_scn7a_pore_class_2026-12-08.check.progress.md).

What was confirmed:
- **Saved pages:** all 12 SHA-256 hashes recomputed and match the sidecars and the record.
- **Quotations:** all 139 quoted strings were run through my own matcher against the three saved Europe PMC XMLs, my own text extraction of the saved PDF, and the abstracts in the eight saved Europe PMC core records. Every source quotation is present. The only differences are the PDF's four substituted signs, which the record declares, and reference superscripts dropped inside a few quotations.
- **Connector-only quotations:** the Correction's sentence and the full-text tool's message for PMC10711705 were re-read through the PubMed connector and are as quoted.
- **Repository quotations:** all found on branch worktree-agent-abd4b2171043eaba3 at b78a239d and on origin/main, at the lines given.
- **Licences:** the CC BY 4.0 sentences for Noland 2022, Matsumoto 2015 and Hiyama 2024 are in their saved XML. Salgado-Mozo 2023 is named unverified with routes and an address for the owner; I added a Crossref read giving CC BY-NC-SA 4.0 from 6 June 2024 (metadata only).
- **Identifiers and bib fields:** according to PubMed, and confirmed against the Europe PMC core records, every PMID, PMCID, DOI, title, author list, volume, issue and page range is correct for the eight entries, the Correction and Hiyama 2002. All eight entries are peer-reviewed journal articles; there are no preprints.
- **Counts and arithmetic:** the HPA hash and all 48 SCN7A figures reproduce; the 147.2 mM sum, 12.5 mV, 0.96 and 2.0 SEM, and p about 0.08 all reproduce.
- **Owner's rulings:** "option d. physiology first not continuity" and "built" are carried as recorded in questions1207/partD_drafts/final_wording.md.
- **Brief coverage:** every item the brief asks for is present, and the word the wording rule bars does not occur.
- **Ruling nothing:** the record states the single choice (no conductance edge, sheet option (c)) by the brief's test and brings the uncovered point to the owner in section 7.3. The session should not read "built" as closing 7.3, since its answer decides between (c) and (b).

Four of the minor findings touch wording that bears on the conductance choice and are worth applying before filing:
- Section 3.1's "reports no difference in holding current" should read "reports no comparison"; the paper contains no such comparison.
- Section 7.2's flag "found-closed at resting sodium" overstates finding 3, which is only that no source shows a current there.
- Matsumoto's result is a step from 140 down to 130 mM plus the authors' stated threshold, not an isolated measurement of "no current at 130 to 140 mM".
- "Nax itself functions as an Na channel" is from the Hiyama 2024 review, and Noland et al.'s own sentence "This finding challenges prior suggestions that NaX is Na+-selective" should be quoted.

The other five cover the Correction's S4 legend, which literally contradicts the main text section 4 relies on; the Crossref licence route; what falls back to the abstract if the owner rules the author-site PDF outside the refusal rule; the HPA path, which is in the main checkout, not the worktree; and small citation points.

Not rerun: the PubMed search count (110 hits, 60 screened) and the times of the pass's failed reads. Europe PMC's full-text XML for PMC10711705 answered HTTP 500 again at 03:27:30Z, consistent with the record.

Text addressed to an AI assistant: none on pages read. The PubMed connector's output carries its standing notice to name PubMed and give DOIs as links; the report does both and the notice was otherwise not acted on. Unanswered permission requests: none. Nothing was committed or edited besides the check report and its log; one page was saved in the scratch folder under fable_queue_1208/P3_check_work/pages/.

DOIs of the papers checked:
- https://doi.org/10.1038/s41467-022-28984-4
- https://doi.org/10.1371/journal.pone.0126109
- https://doi.org/10.1371/journal.pone.0130107
- https://doi.org/10.1523/JNEUROSCI.1203-23.2023
- https://doi.org/10.14814/phy2.15970
- https://doi.org/10.1152/jn.00417.2010
- https://doi.org/10.1523/JNEUROSCI.3720-03.2004
- https://doi.org/10.1016/j.cmet.2013.02.018
- https://doi.org/10.1002/1098-1136(200103)33:3%3C230::aid-glia1022%3E3.0.co;2-8
- https://doi.org/10.1038/nn0602-856

## Fix after the check (fixed: None, model None)
None

Remaining: None
