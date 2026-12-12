# Check of substance: item 37a `[P 1]`, the same-pore table and population list (12 December 2026)

An independent check of `item37a_same_pore_populations_2026-12-12.md` (pass P1-SAMEPORE), its table, progress log and
saved pages, on claude-fable-5-2 throughout. It tried to refute each conclusion. It edited nothing but this file and
its log (`item37a_same_pore_populations_2026-12-12.check.progress.md`). It rules nothing. The record's statements are
about the scratch build of 6 December 2026 (commit `4fc91c9c`), not a committed graph; nothing here changes that.

Verdict: the table's quotations, arithmetic and measurements hold. Two conclusions do not hold as written and should
be corrected before the record goes to the owner (section 1). Eleven further points are not blocking (section 2).

## 1. Blocking

### B1. The strict grain is not one rule, so "98" is not a count by one method

The record defines the strict grain as "subunits are joined only where a source read names the co-assembly" and says
it is the rule of rulings 1 and 2 of 17 November "applied to every reaction" (sections 1.2, 2, 3; option A (b): "One
method across families"). Re-reading the saved UniProt file (`work/uniprot_all.json`) and the rulings draft shows three
different rules inside the one column:

1. **The standard of evidence differs between families.** Ruling 1 splits K_ATP "unless sources show the two
   co-assemble in neurons" (rulings draft, section 11). The record's own full-text reading names the co-assembly (Cui
   et al. 2001: "Kir 6.1 and Kir 6.2 readily coassemble to produce functional channels"; Pountney 2001; both
   recombinant), and Tien 2013 names ANO1 with ANO2 (recombinant). By the strict grain as the record words it, both
   pairs would be joined; they are kept apart because the rulings ask for native evidence. Every other family is
   joined on recombinant, "By similarity" or "May" statements with no native requirement (KCNQ4 "May form a functional
   heteromultimeric channel with KCNQ3"; HCN3 "Interacts with HCN1 (By similarity)"; KCNH2 with KCNH6 and KCNH7 "(By
   similarity)"; KCNK9 with KCNK3 "(By similarity)"). So the anoctamins and K_ATP are not "at present counted at the
   strict grain" (section 3); they are counted by a stricter rule than the strict grain.
2. **Named co-assemblies that the column does not join.** KCNK1 with KCNK2 ("In astrocytes, forms mostly
   heterodimeric potassium channels with KCNK2"), KCNK1 with KCNK3 and KCNK9, KCNK18 with KCNK2 and KCNK10: by the
   stated rule TWIK1, TREK, TASK and TRESK are one population, and the record keeps four because Reactome writes four
   reactions. Also not joined: TRPV1 with TRPV3 ("may also form a heteromeric channel"), KCNB1 with KCNH1 and KCNH2,
   KCNV2, KCNG3 and KCNG4 with KCNC1, KCNJ16 with KCNJ2 ("May form heteromers ... (Probable)"), GABRR1 with GABRA1,
   CHRNA7 with CHRNB2 (ruled), TRPC4 with TRPC5 and the ternary assembly of Bröker-Lai 2017 (ruled). Some of these are
   ruled splits and some are the pass's own choices; the record does not say which "may" and "interacts" statements
   count and which do not.
3. **Populations joined by chains are not pores.** Kv7 holds KCNQ1 only through KCNQ5; GlyR joins the three alpha
   subunits only through GLRB; P2X1-6 and ENaC (alpha and delta replace one another) are chains; Kv2 is a star on
   KCNB1. The record says so in its notes, but section 9 calls each strict unit "one pore that sources name". It is a
   connected set, which is coarser than a pore in these rows and finer than one in the rows of point 2.

Consequences. (i) 98 is one point in a range that depends on unstated tie-breaks: joining every named co-assembly
gives fewer (the four K2P families alone take it to 95; TRPV1/3, Kv2 with Kv3, Kv10 and Kv11, Kir4.1/5.1 with Kir2,
K_ATP and ANO1/2 lower it further), and applying ruling 1's native-evidence standard everywhere gives more. (ii) The
sentence in section 4, "No source read supports any other pair of reactions as one pore", is contradicted by section
5, item 4: by the record's own source the astrocytic TWIK1/TREK1 pore sits on `RCT_1299304` and `RCT_1296348`, and
37a (iv)'s table is a table of which reactions are the same pore. (iii) Option A (b) cannot be offered as "one method
across families" until the record states the rule (which evidence joins: native only, recombinant, by similarity,
"may"; whether a reaction boundary stops a join; whether a chain is one population) and gives the count under each
rule applied to every family, the ruled families included, marking which counts would need a ruling reopened.

What is needed: the tie-breaks written out, the count restated as a range with its rule beside each number, and the
same-pore rows completed or the K2P crossings stated as an exception with its reason.

### B2. "Closest to physiology" is claimed for option A (b) and is only shown for the node's identity

CLAUDE.md makes the version closest to physiology the top priority, so this label decides the option. The record
gives it to (b) "in that every unit is one pore that sources name". B1 point 3 limits that. Beyond it, the quantity
that enters the model is the weight at `VM_c`, and under the counted unit of 37a (vii) a finer grain makes a family's
weight proportional to its number of non-assembling paralogues: Nav nine units, four of them below 1 TPM in every
GTEx brain tissue (SCN4A 0.27, SCN5A 0.80, SCN10A 0.01, SCN11A 0.41; recomputed here), Cav1 four with CACNA1S at 0.50,
Kv thirteen with KCNA10 at 0.00, and `RCT_1299304` three units of which UniProt places one at endolysosomal
membranes (KCNK6) and one in the endoplasmic reticulum with "No channel activity observed in vitro" (KCNK7). No source
says a membrane's conductance scales with paralogue count. So (b) is closer to physiology in what a node is and not
shown to be closer in what the node weighs; the record names the multiplication but still gives (b) the label without
this limit, and gives (c) "least physiological" on the same one-sided ground. The options should say which part of
each is the physiological one, and that (b) without 37a (iii) applied at the same grain (option G) puts weight on
pores with no central evidence.

## 2. Not blocking

1. **The Tweety proteins (section 5, item 1; option B).** The quotations are in TCDB 1.A.48 as cited. Read in
   context, the page reports both sides: before the two structural papers it states the family "produce large
   conductance chloride (maxi-Cl - ) currents" on Suzuki and Mizuno 2004 and Suzuki 2006, and it keeps the family in
   class 1.A. So "TCDB ... against UniProt" overstates it; TCDB reports two structural papers against earlier channel
   reports that both databases carry. UniProt's "VRAC-swell" sentence for the three human entries is "By similarity"
   (to mouse entries); its direct human evidence is PubMed 15010458 (Suzuki and Mizuno 2004), and TTYH1's "Homodimer"
   cites PubMed 34385445, which is Sukalskaia et al. 2021 itself. Three papers that decide this are in PubMed Central
   and were not tried: according to PubMed, Li et al. 2021 (PMC8617170,
   [doi 10.1038/s41467-021-27283-8](https://doi.org/10.1038/s41467-021-27283-8): "we do not observe TTYH2-dependent
   channel activity in cells"), Sukalskaia et al. 2021 (PMC8361169,
   [doi 10.1038/s41467-021-25106-4](https://doi.org/10.1038/s41467-021-25106-4)) and Han et al. 2019 (PMC6526117,
   [doi 10.5607/en.2019.28.2.183](https://doi.org/10.5607/en.2019.28.2.183): knockdown of Ttyh1/2/3 removing the
   swelling-activated chloride conductance in cultured and hippocampal astrocytes, and expression in HEK293T and
   CHO-K1 cells; that this is the paper behind the mouse entries is my inference, not checked). Option B (c), removal
   "now on the two structural papers TCDB cites", would rest on a database's summary of unread papers against a
   native knockdown study, and cannot be taken on what was read; (b) is the option the evidence supports.
2. **ANO6 (section 5, item 2; option C).** Quotations stand. "it does not support 'chloride'" is too strong for the
   page: TCDB 1.A.17.1.4 reports chloride-channel findings ("an essential component of the outwardly rectifying
   chloride channel", "an anion channel with delayed Ca 2+ activation") beside the cation-channel and the
   no-channel findings, and UniProt adds "Can generate outwardly rectifying chloride channel currents ... (By
   similarity)". What the two support is that the ion is disputed and that neither states a chloride-selective pore.
   None of Martins 2011, Adomaviciene 2013, Yang 2012 or Suzuki 2013 was read.
3. **Bestrophins (section 5, item 5).** The quotation stands, and the record says it rests on a citation. According
   to PubMed, Bharill et al. 2014 is in PubMed Central (PMC4035945,
   [doi 10.1073/pnas.1400248111](https://doi.org/10.1073/pnas.1400248111)) and was not tried. Its abstract matches
   TCDB's wording; the non-interaction is stated for hBest1 against the others only, and the indexing terms
   ("Xenopus", "Recombinant Proteins") indicate a recombinant preparation. Pairs among BEST2, BEST3 and BEST4 are
   unsourced either way; the row should say recombinant.
4. **The variant count of 92.** Joining KCNA3, KCNA10, KCNC4, KCNH3, KCNH4, KCNH8 and KCNJ14 to their subfamilies
   has no source naming any of them in a pore with another member (reverse search of all 260 entries: only scaffold
   and KCNV1 "Interacts with KCNC4" statements). By the record's own application of the rule against analogy to
   membership (section 2), the 92 variant is membership by family resemblance and should be marked so, not offered
   beside 98 as an equal alternative. The memberships the table does make pass that rule: each joined gene is named
   by a source (KCNA7 by the KCNA1 and KCNA2 entries; TRPC7 by Hofmann 2002, where TRPC6/TRPC7 and TRPC3/TRPC7 were
   tested by energy transfer, checked in the saved text).
5. **52 + 4 = 56 (section 3).** Labelled inferred, correctly. It also assumes the 17 November table shared this
   record's other choices (ENaC as one population on two reactions, twelve TRP populations, CHRNA9 out). Two leads
   were not used: the rulings draft's section 10 gives the 16 November breakdown, "2 to 4 of 47 ... (5.9 per cent of
   the present weight), 14 thin and 29 not sourced" (4 + 14 + 29 = 47; 5.9 per cent is 4 of 68 or 3 of 51), and ruling
   4 of 17 November (six Kir genes out of the GIRK entity) changes which populations sit on two reactions and may be
   what separates "11" and "65" from the record's 12 and 68. Neither shows the grain; both should be recorded.
6. **Kir6.1's reason (section 7; option E).** The HPA values were recomputed from the pinned file and hold (pericytes
   90.1, astrocytes 3.9, orexinergic 0.0; the factor of 23). Three limits to add. The values are per-type means, not
   weighted by how many cells of each type a tissue holds, so they support "highest per cell in mural cells" and not
   a share of the tissue's Kir6.1. The orexinergic cluster holds KCNJ11 at 3.3 and ABCC8 at 65.3, which bears on the
   Parsons and Hirasawa comparison and is not reported. "The vascular papers do not mention astroglia" is not true of
   Sancho 2022 as saved (it discusses astrocytic endfeet and astrocyte-derived signals); what holds is that it does
   not report Kir6.1 in astroglia. Option E (b)'s wording follows from what was measured once "first" is read per
   cell.
7. **The uniform-method rule (section 3).** CLAUDE.md states it for a measured quantity compared across populations.
   Applying it to the grain at which populations are defined is the pass's reading of the rule, a reasonable one,
   and should be presented as that and not as the rule's own words.
8. **The reaction grain is Reactome's lumping, not a sourced unit.** "TRPM4/5" and "Kir1.1/Kir4.1/Kir5.1" exist as
   populations at that grain only because one reaction lists them, and the record's own sources name no such pore.
   Section 2 should say that the reaction grain is a database convention.
9. **Pountney et al. 2001 was not requested on an assumed refusal.** According to PubMed it is in the Journal of
   Molecular and Cellular Cardiology ([doi 10.1006/jmcc.2001.1407](https://doi.org/10.1006/jmcc.2001.1407)), whose
   host is neither `www.jbc.org` nor `www.cell.com`. A robots answer is per host; under "A failed source is not a
   finished search" the request is owed, or the cell should say "not requested" without the reason given. The record
   is otherwise within the source rules: refusals respected with a second route tried, the Consensus route held for
   an Opus licence check, the Europe PMC 500s marked transient with a request owed, single-source rows marked.
10. **Sources that should be tried for the rows resting on UniProt alone.** Beyond the PubMed Central copies above:
    the Guide to PHARMACOLOGY's own table of heteromeric pore-forming complexes through its API with the owner's key
    (a curated second database independent of UniProt's subunit comments), and EBI's Complex Portal. Both would
    settle several "one source" rows (TRPM1/3, TRPM6/7, Kv10, Kv11, TALK, SK) without primary reading.
11. **Small points.** ENaC is itself a chain at the strict grain (delta replaces alpha by UniProt); by GTEx the
    expressed human brain subunits are delta, gamma and beta (52.0, 15.2, 2.4) with alpha at 0.22, which the record
    gives in part. Section 8's separation of measured, read, inferred and unsettled is sound apart from B1, where a
    choice-dependent count is listed under "Measured".

## 3. What was re-read or recomputed, and what held

| Claim in the record | Checked against | Result |
|---|---|---|
| 98 and 56 populations; 14 and 13 on more than one reaction; 92; 53; Kv 13, Nav 9 | the CSV, recounted | hold as arithmetic; B1 on what 98 means |
| HPA single-nucleus values for KCNJ8, KCNJ11, ABCC8, ABCC9 | pinned file, SHA-256 `b24e46d4...` | hold |
| 18 strict populations below 1 TPM; the ENaC values | pinned GTEx v10 file, 13 brain tissues | hold |
| 53 of 260 `brain_median_tpm_max` empty | the 6 December catalyst table | holds |
| TCDB 1.A.48, 1.A.46, 1.A.17.1.4 quotations | saved plain texts, in context | present; context in 2.1, 2.2 |
| UniProt quotations for the weakly joined members | `work/uniprot_all.json`, with a reverse search | present; B1 |
| Cui 2001, Hofmann 2002, Bröker-Lai 2017, Sancho 2022, Hosford 2019 quotations | saved full texts | present and in context |
| Rulings 1 to 5 of 17 November, rulings C and D, 37a (vii) | rulings draft sections 5, 6, 10, 11; preregistration | as quoted; ruling 1's "in neurons" not carried into the strict grain |
| PMC5599801 is another paper | saved text | holds |
| Bharill 2014, Li 2021, Sukalskaia 2021, Han 2019, Pountney 2001 | PubMed records (connector), 12 December 2026 | abstracts as TCDB summarises; all but Pountney in PubMed Central |

Not re-checked: the 143 UniProt entries beyond those in the reverse search, the Concise Guide quotations (carried
from 28 November), the refusals' saved answers and the identifiers of section 10, which belong to the mechanical
check.
