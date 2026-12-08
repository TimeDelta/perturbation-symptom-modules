# Sub-pass: AASM documents, verbatim quotations (5 December 2026)

Model: Fable 5.2 (claude-fable-5-2). Route: the PubMed connector's full-text tool
(`mcp__PubMed__get_full_text_article`), one article per call. No pmc.ncbi.nlm.nih.gov web page is read.

## Progress log

- Step 0 (5 December 2026): file created; tool being loaded. Next: Article 1, PMC8636351.
- Step 1 (5 December 2026): PMC8636351 requested through the connector. The connector returned the title, the
  identifiers and the ABSTRACT ONLY; `full_text` was empty, with the message "PMC sent no full text for PMC8636351,
  so full_text is empty in each case. Some publishers do not let PMC give out their full text as XML. Titles are
  still returned, and abstracts where PMC has them." The abstract holds all 22 recommendation statements and the
  strength definitions; quotations below. No copyright/licence sentence in what was returned. Next: Article 2,
  PMC5991964.
- Step 2 (5 December 2026): PMC5991964 requested through the connector. Again ABSTRACT ONLY; `full_text` empty, same
  message ("PMC sent no full text for PMC5991964 [...]"). The abstract holds the determination-of-position
  definitions and all position statements; quotations in the Article 2 section. No copyright/licence sentence.
  Next: Article 3, PMC5263087.

## Article 1: Maski et al. 2021 (PMC8636351, PMID 34743789, doi 10.5664/jcsm.9328)

Source: PubMed, via the connector's full-text tool, read 5 December 2026. https://doi.org/10.5664/jcsm.9328
Title as returned: "Treatment of central disorders of hypersomnolence: an American Academy of Sleep Medicine
clinical practice guideline".
**What was read: the abstract only** (the connector had no full text for this article). Every quotation below is
from the abstract, section "Recommendations". The body of the guideline (remarks, evidence summaries) was NOT read.

Citation line as returned: "Maski K, Trotti LM, Kotagal S, et al. Treatment of central disorders of hypersomnolence:
an American Academy of Sleep Medicine clinical practice guideline. J Clin Sleep Med. 2021;17(9):1881–1893."

### Definition of STRONG vs CONDITIONAL (abstract, "Recommendations")

"Each recommendation statement is assigned a strength (“strong” or “conditional”). A “strong” recommendation (ie, “We
recommend…”) is one that clinicians should follow under most circumstances. A “conditional” recommendation (ie, “We
suggest…”) is one that requires that the clinician use clinical knowledge and experience and strongly consider the
individual patient’s values and preferences to determine the best course of action."

Also: "Under each disorder, strong recommendations are listed in alphabetical order followed by the conditional
recommendations in alphabetical order. The section on adult patients with hypersomnia because of medical conditions is
categorized based on the clinical and pathological subtypes identified in ICSD-3. The interventions in all the
recommendation statements were compared to no treatment."

### "Adult patients with narcolepsy"

- "1. We recommend that clinicians use modafinil for the treatment of narcolepsy in adults. (STRONG)"
- "2. We recommend that clinicians use pitolisant for the treatment of narcolepsy in adults. (STRONG)"
- "3. We recommend that clinicians use sodium oxybate for the treatment of narcolepsy in adults. (STRONG)"
- "4. We recommend that clinicians use solriamfetol for the treatment of narcolepsy in adults. (STRONG)"
- "5. We suggest that clinicians use armodafinil for the treatment of narcolepsy in adults. (CONDITIONAL)"
- "6. We suggest that clinicians use dextroamphetamine for the treatment of narcolepsy in adults. (CONDITIONAL)"
- "7. We suggest that clinicians use methylphenidate for the treatment of narcolepsy in adults. (CONDITIONAL)"

### "Adult patients with idiopathic hypersomnia"

- "8. We recommend that clinicians use modafinil for the treatment of idiopathic hypersomnia in adults. (STRONG)"
- "9. We suggest that clinicians use clarithromycin for the treatment of idiopathic hypersomnia in adults.
  (CONDITIONAL)"
- "10. We suggest that clinicians use methylphenidate for the treatment of idiopathic hypersomnia in adults.
  (CONDITIONAL)"
- "11. We suggest that clinicians use pitolisant for the treatment of idiopathic hypersomnia in adults. (CONDITIONAL)"
- "12. We suggest that clinicians use sodium oxybate for the treatment of idiopathic hypersomnia in adults.
  (CONDITIONAL)"

### "Adult patients with Kleine-Levin syndrome"

- "13. We suggest that clinicians use lithium for the treatment of Kleine-Levin syndrome in adults. (CONDITIONAL)"

### "Adult patients with hypersomnia due to medical conditions"

"Hypersomnia secondary to alpha-synucleinopathies"

- "14. We suggest that clinicians use armodafinil for the treatment of hypersomnia secondary to dementia with Lewy
  bodies in adults. (CONDITIONAL)"
- "15. We suggest that clinicians use modafinil for the treatment of hypersomnia secondary to Parkinson’s disease in
  adults. (CONDITIONAL)"
- "16. We suggest that clinicians use sodium oxybate for the treatment of hypersomnia secondary to Parkinson’s disease
  in adults. (CONDITIONAL)"

"Posttraumatic hypersomnia"

- "17. We suggest that clinicians use armodafinil for the treatment of hypersomnia secondary to traumatic brain injury
  in adults. (CONDITIONAL)"
- "18. We suggest that clinicians use modafinil for the treatment of hypersomnia secondary to traumatic brain injury in
  adults. (CONDITIONAL)"

"Adult patients with genetic disorders associated with primary central nervous system somnolence"

- "19. We suggest that clinicians use modafinil for the treatment of hypersomnia secondary to myotonic dystrophy in
  adults. (CONDITIONAL)"

"Adult patients with hypersomnia secondary to brain tumors, infections, or other central nervous system lesions"

- "20. We suggest that clinicians use modafinil for the treatment of hypersomnia secondary to multiple sclerosis in
  adults. (CONDITIONAL)"

### "Pediatric patients with narcolepsy"

- "21. We suggest that clinicians use modafinil for the treatment of narcolepsy in pediatric patients. (CONDITIONAL)"
- "22. We suggest that clinicians use sodium oxybate for the treatment of narcolepsy in pediatric patients.
  (CONDITIONAL)"

### Not found (Article 1)

- Copyright/licence sentence: not found in the text received (abstract only).
- Anything from the body of the guideline (remarks under each recommendation, evidence quality per recommendation):
  not received.

## Article 2: Morgenthaler et al. 2018 (PMC5991964, PMID 29852917, doi 10.5664/jcsm.7178)

Source: PubMed, via the connector's full-text tool, read 5 December 2026. https://doi.org/10.5664/jcsm.7178
Title as returned: "Position Paper for the Treatment of Nightmare Disorder in Adults: An American Academy of Sleep
Medicine Position Paper".
**What was read: the abstract only** (the connector had no full text for this article). Every quotation below is
from the abstract. The body of the paper was NOT read.

Citation line as returned: "Morgenthaler TI, Auerbach S, Casey KR, Kristo D, Maganti R, Ramar K, Zak R, Kartje R.
Position paper for the treatment of nightmare disorder in adults: an American Academy of Sleep Medicine position
paper. J Clin Sleep Med. 2018;14(6):1041–1055."

### Definition of "recommended" / "may be used" / "not recommended" (abstract, "Determination of Position")

"Positions of “recommended” and “not recommended” indicate that a treatment option is determined to be clearly useful
or ineffective/harmful for most patients, respectively, based on a qualitative assessment of the available evidence
and clinical judgement of the task force. Positions of “may be used” indicate that the evidence or expert consensus is
less clear, either in favor or against the use of a treatment option. The interventions listed below are in
alphabetical order within the position statements rather than clinical preference: this is not meant to be instructive
of the order in which interventions should be used."

### Position statements (abstract, "Position Statements"; unnumbered in the source)

- Recommended: "The following therapy is recommended for the treatment of PTSD-associated nightmares and nightmare
  disorder: image rehearsal therapy."
- May be used, PTSD-associated nightmares: "The following therapies may be used for the treatment of PTSD-associated
  nightmares: cognitive behavioral therapy; cognitive behavioral therapy for insomnia; eye movement desensitization and
  reprocessing; exposure, relaxation, and rescripting therapy; the atypical antipsychotics olanzapine, risperidone and
  aripiprazole; clonidine; cyproheptadine; fluvoxamine; gabapentin; nabilone; phenelzine; prazosin; topiramate;
  trazodone; and tricyclic antidepressants."
- May be used, nightmare disorder: "The following therapies may be used for the treatment of nightmare disorder:
  cognitive behavioral therapy; exposure, relaxation, and rescripting therapy; hypnosis; lucid dreaming therapy;
  progressive deep muscle relaxation; sleep dynamic therapy; self-exposure therapy; systematic desensitization;
  testimony method; nitrazepam; prazosin; and triazolam."
- Not recommended: "The following are not recommended for the treatment of nightmare disorder: clonazepam and
  venlafaxine."
- Closing statement: "The ultimate judgment regarding propriety of any specific care must be made by the clinician, in
  light of the individual circumstances presented by the patient, accessible treatment options, and resources."

### Not found (Article 2)

- Copyright/licence sentence: not found in the text received (abstract only).
- Anything from the body of the paper (per-treatment discussion, evidence tables): not received.

## Article 3: Sateia et al. 2017 (PMC5263087, PMID 27998379, doi 10.5664/jcsm.6470)

Progress (Step 3, 5 December 2026): PMC5263087 requested through the connector. Again ABSTRACT ONLY; `full_text`
empty, with the message "PMC sent no full text for PMC5263087, so full_text is empty in each case. Some publishers do
not let PMC give out their full text as XML. Titles are still returned, and abstracts where PMC has them." All three
articles are now done; no further step is pending in this sub-pass.

Source: PubMed, via the connector's full-text tool, read 5 December 2026. https://doi.org/10.5664/jcsm.6470
Title as returned: "Clinical Practice Guideline for the Pharmacologic Treatment of Chronic Insomnia in Adults: An
American Academy of Sleep Medicine Clinical Practice Guideline".
**What was read: the abstract only** (the connector had no full text for this article). Every quotation below is
from the abstract. The body of the guideline was NOT read.

Citation line as returned: "Sateia MJ, Buysse DJ, Krystal AD, Neubauer DN, Heald JL. Clinical practice guideline for
the pharmacologic treatment of chronic insomnia in adults: an American Academy of Sleep Medicine clinical practice
guideline. J Clin Sleep Med. 2017;13(2):307–349."

**Note on strength labels: this guideline's two strengths are STRONG and WEAK, not STRONG and CONDITIONAL. All 14
recommendations are labelled (WEAK); none is STRONG.**

### Scope and strength definitions (abstract)

"Introduction": "The purpose of this guideline is to establish clinical practice recommendations for the pharmacologic
treatment of chronic insomnia in adults, when such treatment is clinically indicated. Unlike previous meta-analyses,
which focused on broad classes of drugs, this guideline focuses on individual drugs commonly used to treat insomnia. It
includes drugs that are FDA-approved for the treatment of insomnia, as well as several drugs commonly used to treat
insomnia without an FDA indication for this condition. This guideline should be used in conjunction with other AASM
guidelines on the evaluation and treatment of chronic insomnia in adults."

"Recommendations": "The following recommendations are intended as a guideline for clinicians in choosing a specific
pharmacological agent for treatment of chronic insomnia in adults, when such treatment is indicated. Under GRADE, a
STRONG recommendation is one that clinicians should, under most circumstances, follow. A WEAK recommendation reflects a
lower degree of certainty in the outcome and appropriateness of the patient-care strategy for all patients, but should
not be construed as an indication of ineffectiveness. GRADE recommendation strengths do not refer to the magnitude of
treatment effects in a particular patient, but rather, to the strength of evidence in published data. Downgrading the
quality of evidence for these treatments is predictable in GRADE, due to the funding source for most pharmacological
clinical trials and the attendant risk of publication bias; the relatively small number of eligible trials for each
individual agent; and the observed heterogeneity in the data. The ultimate judgment regarding propriety of any specific
care must be made by the clinician in light of the individual circumstances presented by the patient, available
diagnostic tools, accessible treatment options, and resources."

### Recommendations to use (abstract, "Recommendations")

- "1. We suggest that clinicians use suvorexant as a treatment for sleep maintenance insomnia (versus no treatment) in
  adults. (WEAK)"
- "2. We suggest that clinicians use eszopiclone as a treatment for sleep onset and sleep maintenance insomnia (versus
  no treatment) in adults. (WEAK)"
- "3. We suggest that clinicians use zaleplon as a treatment for sleep onset insomnia (versus no treatment) in adults.
  (WEAK)"
- "4. We suggest that clinicians use zolpidem as a treatment for sleep onset and sleep maintenance insomnia (versus no
  treatment) in adults. (WEAK)"
- "5. We suggest that clinicians use triazolam as a treatment for sleep onset insomnia (versus no treatment) in adults.
  (WEAK)"
- "6. We suggest that clinicians use temazepam as a treatment for sleep onset and sleep maintenance insomnia (versus no
  treatment) in adults. (WEAK)"
- "7. We suggest that clinicians use ramelteon as a treatment for sleep onset insomnia (versus no treatment) in adults.
  (WEAK)"
- "8. We suggest that clinicians use doxepin as a treatment for sleep maintenance insomnia (versus no treatment) in
  adults. (WEAK)"

Read off the quotations (a tabulation, not a quotation): sleep onset only: zaleplon (3), triazolam (5), ramelteon (7).
Sleep maintenance only: suvorexant (1), doxepin (8). Both: eszopiclone (2), zolpidem (4), temazepam (6).

### Recommendations not to use (abstract, "Recommendations")

- "9. We suggest that clinicians not use trazodone as a treatment for sleep onset or sleep maintenance insomnia (versus
  no treatment) in adults. (WEAK)"
- "10. We suggest that clinicians not use tiagabine as a treatment for sleep onset or sleep maintenance insomnia (versus
  no treatment) in adults. (WEAK)"
- "11. We suggest that clinicians not use diphenhydramine as a treatment for sleep onset and sleep maintenance insomnia
  (versus no treatment) in adults. (WEAK)"
- "12. We suggest that clinicians not use melatonin as a treatment for sleep onset or sleep maintenance insomnia (versus
  no treatment) in adults. (WEAK)"
- "13. We suggest that clinicians not use tryptophan as a treatment for sleep onset or sleep maintenance insomnia
  (versus no treatment) in adults. (WEAK)"
- "14. We suggest that clinicians not use valerian as a treatment for sleep onset or sleep maintenance insomnia (versus
  no treatment) in adults. (WEAK)"

Wording detail: recommendation 11 (diphenhydramine) reads "sleep onset and sleep maintenance", where 9, 10, 12, 13 and
14 read "sleep onset or sleep maintenance". Copied as received.

### Not found (Article 3)

- A sentence stating that cognitive behavioural therapy for insomnia is the standard or first treatment: not found in
  the text received (abstract only). The nearest sentences are the scope ones quoted above ("when such treatment is
  clinically indicated"; "should be used in conjunction with other AASM guidelines on the evaluation and treatment of
  chronic insomnia in adults"), which do not name cognitive behavioural therapy.
- Copyright/licence sentence: not found in the text received (abstract only).
- Anything from the body of the guideline: not received.

## Summary of this sub-pass

- The connector served NO full text for any of the three articles (PMC8636351, PMC5991964, PMC5263087); each came back
  as title, identifiers and abstract, with the connector's message that PMC sent no full-text XML. None was read in
  full. pmc.ncbi.nlm.nih.gov was not read, per the brief; no cache or mirror was used.
- All recommendation and position statements asked for were in the three abstracts and are quoted above verbatim.
- Not found in any of the three: a copyright/licence sentence. Not found in Article 3: the cognitive behavioural
  therapy sentence. The licence of each article is therefore UNVERIFIED by this sub-pass; routes not tried here: the
  connector's copyright-status tool, the publisher's pages (jcsm.aasm.org), Crossref licence metadata.
- No text addressed to an AI assistant appeared in the article content. The connector's own wrapper carries an
  attribution notice (cite PubMed and give the DOI as a link), which is followed above by naming PubMed and the DOI
  beside each article.
- Model: Fable 5.2 (claude-fable-5-2) throughout; no fallback.
