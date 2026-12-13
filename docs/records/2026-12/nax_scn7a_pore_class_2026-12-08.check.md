# Independent check of `nax_scn7a_pore_class_2026-12-08.md`

Check run on Fable (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`), 8 December 2026. Progress log:
`nax_scn7a_pore_class_2026-12-08.check.progress.md` beside this file. The check edited nothing but this report and its
log; its scratch scripts and the one page it saved are in the session's scratch folder under
`fable_queue_1208/P3_check_work/`.

**Verdict: sound.** Nothing blocking was found. Every quotation is in the source named, every licence relied on is on
its article, every identifier resolves, the counts reproduce, the brief's questions are all answered, and the record
brings the one choice the brief does not cover to the owner as a question. Nine minor findings follow in section 3;
four of them (3.1 to 3.4) touch wording that bears on the conductance choice and are worth applying before the record
is filed.

Bibliographic details below were confirmed in PubMed (through the PubMed connector) and against the saved Europe PMC
core records. The papers checked: Noland et al. 2022, [10.1038/s41467-022-28984-4](https://doi.org/10.1038/s41467-022-28984-4);
Matsumoto et al. 2015, [10.1371/journal.pone.0126109](https://doi.org/10.1371/journal.pone.0126109), and its
Correction, [10.1371/journal.pone.0130107](https://doi.org/10.1371/journal.pone.0130107); Salgado-Mozo et al. 2023,
[10.1523/JNEUROSCI.1203-23.2023](https://doi.org/10.1523/JNEUROSCI.1203-23.2023); Hiyama 2024,
[10.14814/phy2.15970](https://doi.org/10.14814/phy2.15970); Tremblay et al. 2011,
[10.1152/jn.00417.2010](https://doi.org/10.1152/jn.00417.2010); Grob et al. 2004,
[10.1523/JNEUROSCI.3720-03.2004](https://doi.org/10.1523/JNEUROSCI.3720-03.2004); Hiyama et al. 2013,
[10.1016/j.cmet.2013.02.018](https://doi.org/10.1016/j.cmet.2013.02.018); Gautron et al. 2001,
[10.1002/1098-1136(200103)33:3<230::aid-glia1022>3.0.co;2-8](https://doi.org/10.1002/1098-1136(200103)33:3%3C230::aid-glia1022%3E3.0.co;2-8);
Hiyama et al. 2002, [10.1038/nn0602-856](https://doi.org/10.1038/nn0602-856).

## 1. What was checked, and how

| Check | Method | Result |
|---|---|---|
| Saved pages are the ones the record names | SHA-256 of all 12 files in `nax_scn7a_pore_class_2026-12-08_pages/` recomputed and compared with the sidecars and the record | all match |
| Quotations of sections 1 to 4, 6, 7, 10 and the bib notes | my own matcher (`P3_check_work/qcheck.py`): the three Europe PMC XMLs with tags stripped, my own `pdftotext` of the saved PDF, the `abstractText` of the eight saved Europe PMC core records; 139 quoted strings, split at ellipses | every source quotation found. The 13 "letters only" matches are the PDF's four substituted signs (as the record says) and, in the two XMLs, reference superscripts dropped from inside a quotation (for example "above 150 mM5,17,18, where"); no word differs |
| Quotations held only through the connector | re-read through the PubMed connector | the Correction's "S4 Fig is incorrect. Please view the correct S4 Fig below." and the full-text tool's message for PMC10711705 are as quoted |
| Quotations of repository text (sections 7.3, 8, 9) | `git show b78a239d:<file>` and `origin/main` | all found at the lines given (branch `worktree-agent-abd4b2171043eaba3` holds `b78a239d`); the row of `item37a_pass_check_2026-11-28.md` is quoted in abridged form (see 3.9) |
| Licences | the licence sentence searched in each saved XML; the connector's copyright tool | Noland 2022, Matsumoto 2015 and Hiyama 2024 each carry the CC BY 4.0 sentence quoted; the tool returns no licence for PMIDs 35301303 and 37783507 and CC BY 4.0 for 25961826, as the record says. Salgado-Mozo 2023 is named unverified with the routes tried (see 3.6) |
| Identifiers and bib fields, eight entries plus the Correction and Hiyama 2002 | PubMed metadata (connector) against the saved Europe PMC core records | every PMID, PMCID, DOI, title, author list, year, volume, issue and page range agrees; the record's note on Hiyama 2024's PMCID (PubMed has it, Europe PMC's core record does not) is correct |
| Peer review | publication types in both indexes | all eight are journal articles (one a journal review); no preprint, none of undetermined review |
| HPA figures (section 5) | hash recomputed, the 48 SCN7A rows re-read from the zip | hash and every figure match (the file's place is in 3.8) |
| The pass's own arithmetic (sections 3.1, 3.2) | recomputed | 147.23 mM; RT/F 25.24 mV; 12.52 mV; 0.96 and 1.99 SEM; two-sided p 0.081 on 8 degrees of freedom: all as stated |
| The owner's rulings as the brief carries them | `questions1207/partD_drafts/final_wording.md` P1 | "option d. physiology first not continuity" and "built" are there as the brief and the record quote them |
| The brief's list of what to return | read against the record's sections | all present: both named sources with licence and where read; permeability, gating at rest, subunits; HPA and Gautron localisation; the conductance choice with its quotations; the texts the build corrects; the bib entries |
| The banned word | search of the record | does not occur |

Not rerun: the PubMed search of section 3 ("110 hits, the first 60 screened"), and the times of the failed reads, for
which the reader keeps no sidecar. Europe PMC's full-text XML for PMC10711705 answered HTTP 500 again at
2026-12-08T03:27:30Z, consistent with the record.

## 2. Does the record rule anything the owner has not ruled?

No. The record states one conductance choice (no conductance edge, sheet option (c)) by the test the brief sets, which
is what answer 7 ("built") asks of the pass, and it does not present that test as the owner's general rule: section
7.3 brings to the owner the point the test does not cover (the build gives the Nav, NMDA and nicotinic classes edges
although they are closed at rest, so by that convention Nax would be option (b)). The pore list of 6 December confirms
those classes carry edges. The reading of the 2023 paper from its author's site is likewise put to the session and the
owner and not decided (section 3 of the record). The amendment wording of section 10 is offered for the session to
show the owner; the pass edited nothing.

One thing for the session to carry forward, not a fault of the record: answer 7 lets the build take the finding
directly, but 7.3 is an open question whose answer changes what is built ((c) or (b)). The record says so; the session
should not read "built" as closing 7.3.

## 3. Findings (all minor)

### 3.1 Section 3.1, "it reports no difference in holding current or resting potential between knockdown and control cells" can be read as a negative result the paper does not contain

The saved PDF has no comparison of holding current or of resting potential between the shRNA and scramble cells
("holding current" does not occur in it; "resting" occurs only of Nav1.9 and of other work). The sentence sits under
"What it did not measure", so the intended sense is that no such comparison is reported, but as written it can be
read as "the paper reports that there was no difference", which would be evidence for a closed channel at baseline
that the paper does not give. Reword to "and it reports no comparison of holding current or resting potential
between knockdown and control cells".

### 3.2 Section 7.2's flag "sourced-and-found-closed at resting sodium" says more than section 7.1 finds

Finding 3 of 7.1 is that no source read shows Nax conducting at resting sodium, and 7.2's last paragraph says the
choice "turns only on the absence of any measured Nax current at resting sodium". "Found closed" is stronger than
that, for three reasons the record itself holds: Noland et al.'s wild-type channel gave no current at any sodium
concentration, which the authors and Salgado-Mozo et al. both read as a missing partner and not as a channel closed
at rest; Hiyama et al. 2013's abstract has it open "fully at a physiological [Na+]o (135-145 mM) with 1 nM ET-3"; and
Salgado-Mozo et al. see a graded response with no threshold from a 147 mM baseline and themselves raise the reading
that the inward current "could simply reflect the associated increase in driving force", which would mean the
conductance was already open at baseline. A flag such as "sourced; no current at resting sodium shown in any source
read" matches the finding. The last of the three reasons also belongs in the question of 7.3, since it is the
strongest thing the sources say for option (b).

### 3.3 Sections 6 (table), 7.1 and 10 state Matsumoto et al.'s result as "no current at 130 to 140 mM"; the quotation is about a step down

The quoted sentence is "No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to
130 mM", and the baseline at 140 mM is the zero the evoked currents are measured from; a standing Nax current at 140
mM was not isolated in this paper any more than in the 2023 one (the XML has no mention of an outward shift either).
What the paper does state is the threshold ("a threshold of ~150 mM"), the return to baseline at 140 mM, and no
response to the step to 130 mM. The record's reading follows the authors' own framing, so the finding stands, but the
table cell, 7.1 item 3 ("gave 'No inward currents' between 130 and 140 mM") and the amendment wording ("find no
current at 130 to 140 mM") should say what was measured: no response to a step from 140 to 130 mM, and an opening the
authors put above about 150 mM.

### 3.4 Section 7.1 item 2: the quotation "Nax itself functions as an Na channel" is from Hiyama 2024, and Noland et al.'s own sentence against sodium selectivity is not quoted

The words are in the saved XML of the 2024 review (`26829bb4aaaca831.txt`) and not in Matsumoto et al. 2015; the
record attributes them to "the Noda laboratory", which is true, but the item should name the review, since section
2.4 says that review is not an independent source. And where 7.1 says the mutant's non-selectivity "stands against
this and is recorded", the paper's own sentence is available and stronger than the paraphrase: "This finding
challenges prior suggestions that NaX is Na+-selective" (Discussion, saved XML `b0789f1605c116e4.txt`). It should be
quoted in 1.2 or in disagreement 2.

### 3.5 Section 2: the Correction's replaced figure is the one section 4's dispute cites, and its legend reads the opposite of the main text

The record says the Correction "replaces a supplementary immunostaining figure and changes none of the channel data",
which is true. But S4 Fig is the figure behind the sentence section 4 quotes against the Mouginot line ("We did not
detect any Nax signals in the MnPO in the rat or mouse brain (S4 Fig)"), and the Correction's legend, as the PubMed
connector returns it, says: "Neither rat nor mouse MnPO was negative for Na_x_ (A). On the other hand, the median
eminence was clearly stained with both antibodies (B)." Taken literally the first sentence says both were positive;
the second sentence and the main text show it is a slip for "both were negative". The record should say this beside
the Correction, so that a later reader of the legend does not take it for a retraction of the dispute.

### 3.6 Section 3, licence of Salgado-Mozo et al. 2023: a second metadata source was available

The record names the licence unverified, lists the routes and gives the address for the owner, as the rule asks. One
more route answers: Crossref's record for the DOI (`https://api.crossref.org/works/10.1523/JNEUROSCI.1203-23.2023`,
read with `experiments/read_public_page.py` at 2026-12-08T03:27:53Z after one HTTP 429, saved in the scratch folder as
`P3_check_work/pages/c5a8fe3673543275.txt`, SHA-256
`c5a8fe3673543275d9a229771954350deff63a2cee5d71cd879e9a16684f4ee9`) gives one licence, for the version of record,
starting 6 June 2024: `https://creativecommons.org/licenses/by-nc-sa/4.0/`. That agrees with Europe PMC's "cc
by-nc-sa" and dates it (six months after publication). It is still metadata and not a licence sentence on the article,
so "not verified on a licence sentence" stays; the record can add the route and what it showed.

### 3.7 The author-site copy: what falls back if the owner reads the refusal rule strictly

The record puts the question and says section 3 would fall back to the abstract. For the owner's answer it helps to
name everything that rests on the PDF alone: the reversal potential and section 3.2's arithmetic; "Na+ selective ion
channels"; the solutions and the 147 mM baseline; the +3 to +15 mM figures and the slope; the "driving force" passage;
the 36% and 76.6% figures; the sentence on Noland et al.; the cell in the section 6 table; item 2 of 7.1 and short
answer 1 in so far as they cite the reversal at E_Na; and three quotations in the bib note. The conductance choice
itself (7.2) rests on Noland et al. and Matsumoto et al. and does not change. The abstract (PubMed) still carries "a
cell-autonomous increase in Na+ conductance", the knockdown and "in the low millimolar range".

### 3.8 Section 5: the HPA file is in the main checkout, not in the worktree

The path given, `data/raw/hpa/rna_single_nuclei_cluster_type/`, does not exist in the worktree
`fable-queue-1208`; the file read is `/home/user/perturbation-symptom-modules/data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip`
(dated 23 November 2026). Its hash and all the figures are as the record gives them.

### 3.9 Small points

- **Sources not read, routes not stated.** For Hiyama et al. 2002 and for Grob et al. 2004 (which section 11 says "is
  in PMC and was not read") the record lists no route tried. This check tried one for Grob et al.: the PubMed
  connector's full-text tool returns no text for PMC6729411, with the same message as for the 2023 paper. Section 12
  should say which routes were tried for each, or that none was. Nothing is asserted from either alone.
- **Hiyama 2024 and Noland et al.** "In the passages read it does not discuss Noland et al." can be made exact: the
  name does not occur anywhere in the saved XML.
- **Section 8**, the row of `item37a_pass_check_2026-11-28.md` is quoted as "Nax's own subunit composition | UniProt
  Q01118 | none"; the cell reads "none (Guide has no entry; Noland 2022 not read)". Quoting the whole cell makes the
  record's point for it.
- **Section 1.2**, "Physiological extracellular calcium is above 1 mM" is the pass's own statement and carries no
  source; mark it as such or drop the inference, on which nothing rests.
- **Dropped reference superscripts** inside a few quotations of Noland et al. and Matsumoto et al. (for example after
  "above 150 mM" and "in vivo") are not marked; a line beside the note on the PDF's signs would cover them.

## 4. Text addressed to an AI assistant

None on any page read by this check. The PubMed connector's output carries the standing notice the record mentions
(name PubMed, give each DOI as a link); this report does both at its head, and the notice was otherwise not acted on.

## 5. Unanswered permission requests

None. The fetch tool was not used; pages were read through the PubMed connector or `experiments/read_public_page.py`.
