Model self-report: claude-fable-5-2 (Fable 5.2)

# Fix log: blocking findings B1 to B4 of the substance check, applied to `depletes_substrate_extracellular_sodium_2026-12-12.md` (12 December 2026)

Scope: the four blocking findings of `...check.md` (the mechanical check, `...mech.md`, has none). Only the record is
edited. No commit. Saved pages: `<scratchpad>/fable_queue_1212/DEPL_pages/`.

## Step 0. Read
- Read the record (375 lines), the substance check and the mechanical check in full. Next: re-read the sources behind
  B1 to B4 (Somjen, Lyckenvik, Verbalis, Reiffurth, Dietzel 1982, Dietzel and Heinemann 1986, Hansen and Zeuthen; then
  Melton and Nattie 1983 through the PubMed connector).

## Step 1. Sources re-read (saved copies in the pass folder; nothing fetched but Melton and Nattie)
- Somjen 2002 abstract (`d6e9fbac52d2bd8e.txt`): the opening sentence "Ions in the brain are regulated independently
  from plasma levels by active transport across choroid plexus epithelium and cerebral capillary endothelium, assisted
  by astrocytes" is there and was left out of the record. B1 holds.
- Lyckenvik 2025 full text (`4e23540de586963c.txt`, and the derived text): Table 1 has "N serum 28"; figure legends
  "CSF (N = 42) and serum (N = 28)"; conclusion "CSF ion concentrations are precisely regulated, largely independent of
  serum levels"; discussion questions whether the correlations "represents a direct ionic equilibrium with serum" and
  says they "may rather reflect a lesser control of these ions within the CNS, resulting in higher susceptibility to
  dilution when serum hydration transfers to the CNS". B1 and B3 hold.
- Verbalis and Gullans 1991 abstract (`c5a67c638c700132.txt`): first sentence frames the loss as "volume regulatory
  losses of both extracellular and intracellular electrolytes". B1 holds.
- Reiffurth 2023 abstract (`d39887c415688e0b.txt`): no "3%" (the abstract: "Isoflurane concentrations clinically
  relevant for burst suppression anesthesia"); "cortical slices", not "neocortical" (found on this re-read, beyond the
  check); pump assay and Na+ fall are separate results; the model "reproduced the observed effects on extracellular
  potassium". The abstract does not state the bath's Na+ either; 153.4 +- 0.8 is the control value. B2 holds. The "3%"
  is in the pass's own progress log (line 76) with no source named; origin not found.
- Dietzel 1982 abstract (`24cdb34fb7b07153.txt`): Na+ -4 to 7 mM; no K+ figure ("at times when [K+]o was still
  elevated above the baseline concentration"); shrinkage "30% reduction at 1,000 micrometers; Dietzel et al. 1980".
- Dietzel and Heinemann 1986 abstract (`0327f9f029d40878.txt`): the like-for-like phrase and the 10 mM ceiling are
  there, and only there. B4 holds.
- Hansen and Zeuthen 1981 abstract (`04e59b33cea64d15.txt`): K+ 3 to about 10 mM is the first phase of spreading
  depression and ischaemia, a different condition from afterdischarges; so it alone does not carry the K+ rise of the
  Dietzel row. Raimondo 2015 full text (`b30c0c5932dbc705.txt`): "in vivo seizures and in vitro seizure-like activity
  both result in dynamic increases in [K+]e, reaching peak levels of between 9 and 12 mM", citing Pumain 1985, Yaari
  1986, Avoli 1987, Dreier and Heinemann 1991, Gnatkovsky 2008. That is the independent, peer-reviewed source for the
  K+ rise in seizures; used with Hansen and Zeuthen.
- Melton and Nattie 1983 (PMID 6846578, doi 10.1152/ajpregu.1983.244.5.R724): abstract read through the PubMed
  connector (`get_article_metadata`); saved in the pass folder as
  `melton1983_pmid6846578_pubmed_connector_abstract.txt` with a `.json` (SHA-256 0abd0b93976f814f...). The two
  sentences the check quotes are there word for word. Not confirmed against a second rendering. No bib entry or
  licence step taken (Opus work, not this pass's).
- Every quotation added below was checked word for word against its saved copy by script (tags stripped for the XML).

## Step 2. Changes made to the record (all four findings fixed in the record; none answered instead)
Applied by anchored replacement (`<scratchpad>/depl_fix/apply.py`, 23 replacements, each anchor matched once), then
four small follow-ups.

B1
- Section 3 lead: "Three things hold it" -> two things hold it; point 3 records what is and is not known of the level.
- Section 3 point 3 rewritten: heading no longer says "(measured)" or that body sodium balance sets [Na+]o; lists
  Lyckenvik (with its conclusion and its doubt about equilibrium with serum), Somjen's opening sentence, Melton and
  Nattie 1983, Verbalis and Gullans (with its volume-regulation framing); concludes that what sets the level is not
  settled; the contrast with K+ and the Hladky "within tight limits" quotation are removed; first wording withdrawn.
- "Answer to D2" rewritten: no "level the body's sodium balance sets", no "failure of the pump"; lists what the sources
  show moving [Na+]o. "What is not settled" gains (iv).
- Section 4, what a clamp gives up (2): "held at the systemic level, which the graph does not model" -> "held; what
  sets its level is not settled here", with the body-water route named; (3) "that systemic range" reworded.
- Section 4 summary table: Measured row (CSF/serum wording, Melton, Verbalis as content), Inferred row ("follows plasma
  within hours" -> deficit made good by exchange), No-source-settles row (what sets the level).
- Section 7 question 1: wording changed as the check asks; question 3 adds "or body water".
- Section 6: Melton and Nattie row added; Somjen "used for" gains 3.

B2
- 2.1 table row: "3% isoflurane" and "neocortical" removed; abstract's own phrase quoted; pump assay stated as a
  separate result, no attribution, no duration.
- 2.1 resting paragraph: 153.4 mM stated as the control value taken to be the bath's, the abstract not saying so.
- Section 3 point 1: "the reverse case is the measured one" sentence removed; replaced by a paragraph presenting the
  observation as one the balance has to accommodate (not steady state, volume or water change, or a gradient across the
  slice that itself needs continuing uptake), cause open.
- Section 4 first paragraph ("a quarter of the pump lost") and summary table ("3% isoflurane with the pump impaired")
  corrected; No-source-settles row gains the isoflurane fall. Section 6 Reiffurth row says what is not held.

B3
- 2.1: CSF n = 42, serum n = 28 (participants with a serum sample). Section 3 point 3: same. Summary table: same.

B4
- 2.1 table, Dietzel row: the Dietzel and Heinemann 1986 quotation and source removed from the row; K+ cell now says
  the 1982 abstract gives no figure; shrinkage quoted from Dietzel 1982 itself.
- 2.1 table, Raimondo row: K+ quotation lengthened with its five citations; marked as the independent source for K+.
- 2.2 rewritten: K+ rise on Raimondo 2015 and Hansen and Zeuthen 1981, Na+ fall on Dietzel 1982; the like-for-like
  statement reported as one laboratory's summary of undetermined review and not asserted; the Hansen and Reiffurth
  rows named as not showing it. "two- to threefold" -> "about a threefold" (9 to 12 against 3 to 3.5).
- Section 4 summary table: "[K+]o rises to 10-12 mM in the same conditions" corrected per source.
- Section 6: Dietzel and Heinemann row's note rewritten (nothing asserted from it); used-for columns updated.

Record-keeping
- New section 8, "Corrections after the checks", listing the four with what was withdrawn.

## Step 3. Not done
- Non-blocking findings of both checks were not applied (out of this step's brief), except where a blocking fix
  touched the same sentence.
- Reiffurth's full text was not sought (subscription); the cause of the isoflurane fall stays open in the record.
- The pass's own progress log still carries "3% isoflurane" (line 76); not edited, since only the record is this
  step's to edit.
- No commit.

Citations and quotations changed: yes. Added citation: Melton and Nattie 1983. Added quotations: Somjen (1), Lyckenvik
(3), Melton and Nattie (1, two sentences), Verbalis and Gullans (1), Reiffurth (3: concentrations phrase, model
sentence, the pump sentence lengthened), Dietzel 1982 (2), Raimondo (1 lengthened). Removed quotations: Hladky and
Barrand "interstitial fluid (ISF) K+ concentration within tight limits"; Dietzel and Heinemann "by about 30%" and the
10 mM ceiling phrase (the "of similar magnitude" phrase kept, lengthened, as reported and not asserted). A mechanical
recheck of the new quotations and of the Melton entry is owed.
