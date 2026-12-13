Model self-report: claude-fable-5-2 (Fable 5.2)

# Recheck log: B1 to B4 of the substance check, record `depletes_substrate_extracellular_sodium_2026-12-12.md` (12 December 2026)

## Step 0
- Read the fix log in full; reading the fixed record, then the check and the saved sources. Saved pages: `<scratchpad>/fable_queue_1212/DEPL_pages/`. Next: read the record.

## Step 1. Read
- Read the fixed record in full (450 lines), the substance check in full, the fix log in full, the headings and result
  line of the mechanical check (no blocking finding there). Next: the saved sources behind B1 to B4.

## Step 2. Sources re-read (saved copies; script `<scratchpad>/depl_recheck/q.py`, tags stripped, run with `-I`)
- Somjen 2002 `d6e9fbac52d2bd8e.txt`: opening sentence, the "normally functioning" sentence and the iso-osmotic
  sentence are there word for word.
- Lyckenvik 2025 `4e23540de586963c.txt` and the derived text: all seven quotations present. Table 1 "N serum 28";
  Figure 2 "Paired concentrations ... (N = 28)"; Figure 3 "CSF (N = 42) and serum (N = 28)"; Results: 28 healthy CSF
  samples, 14 of them without serum, plus 14 symptomatic subjects with both, so 42 CSF and 28 paired. The record's
  "n = 28, the participants with both fluids" is right.
- Melton and Nattie 1983: saved file's SHA-256 matches its `.json` (0abd0b93...). Read again through the PubMed
  connector (`get_article_metadata`, PMID 6846578): the abstract is identical to the saved one. The two quoted
  sentences are there. The next sentence is NOT in the record: "Brain water was unchanged during IH despite
  significant reduction of brain Na+ and Cl- content suggesting that tissue ions lost were replaced by other osmoles."
  Also: "Tissue Na+ and Cl- decreased by 21 and 28%" (DH), and the closing sentence names "bulk flow of extracellular
  fluid to CSF or ... ion and water movement across the blood-brain barrier". This bears on the record's sentence
  "[Na+]o ... did not follow plasma Na+ over hours when osmolality was held": true of CSF, not shown for the tissue.
- Verbalis and Gullans 1991 `c5a67c638c700132.txt`: the three fragments present.
- Reiffurth 2023 `d39887c415688e0b.txt` (raw abstract read): no "3%", no "neocort", no bath value, no duration;
  "cortical slices"; the Na+, K+, pump and model sentences as quoted (the file has the plus-minus sign where the record
  writes "+-"). A sentence the record does not use: "Similar changes in extracellular potassium and extracellular
  sodium ... during inhibition of synaptic activity and two-pore-domain potassium suggested a different underlying
  mechanism".
- Dietzel 1982 `24cdb34fb7b07153.txt`: Na+ sentence, "[K+]o was still elevated", "30% reduction at 1,000 micrometers;
  Dietzel et al. 1980" present; no K+ figure.
- Dietzel and Heinemann 1986 `0327f9f029d40878.txt`: "ceiling value of 10 mM" and "decreases in the Na+ concentration
  of similar magnitude" present, and only reported in the record now.
- Raimondo 2015 `b30c0c5932dbc705.txt` and derived text: the K+ sentence with its five citations, the Na+ sentence,
  "without volume correction" and the signal-to-noise sentence present.
- Hansen and Zeuthen 1981 `04e59b33cea64d15.txt`: quotations present ("The ionic perturbations were spontaneously
  reverted in SD" has a capital T in the source; the record runs it into a sentence in lower case).

## Step 3. Residual wording searched in the record
- grep for "3%", "neocort", "impaired", "systemic", "follows plasma", "loosely", "all 42", "similar magnitude",
  "ceiling", "opposite arrangement", "tight limits", "a quarter", "sodium balance", "two- to three": the only hits are
  the withdrawn wordings quoted as withdrawn (point 3 and section 8), the reported chapter phrase in 2.2, "The
  systemic route" as the name of a limit in section 4 and question 3, and "ischaemia is pump failure" (line 100, the
  check's non-blocking 6, untouched).

## Step 4. Verdicts
- B1: met except for one sentence (the Melton tissue sentence left out; "[Na+]o" where the source measured CSF). Kept
  as one blocking residue, R1, with the repair written out in the recheck.
- B2: met. B3: met. B4: met.
- Recheck written to `depletes_substrate_extracellular_sodium_2026-12-12.recheck.md`. Nothing else edited. No commit.
