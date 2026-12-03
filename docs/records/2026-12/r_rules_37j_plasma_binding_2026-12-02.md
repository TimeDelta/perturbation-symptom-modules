# Evidence for the owner's rulings on [R 2], [R 3], [R 4] of amendment item 37j (plasma binding)

Fable pass, 2 December 2026 (model claude-fable-5-2 throughout; no fallback). Nothing here fills a rule: "only the
owner's ruling fills it". Each "reading" below is the pass's, not a ruling. No tracked file was edited.

How the sources were read. Bibliographic records and abstracts: PubMed (the PubMed connector) and Europe PMC's REST
service (through `experiments/read_public_page.py`), plus the Consensus index for discovery. Unless a line says "full
text", ONLY THE ABSTRACT was read. The one full text read is Huang et al. 2012 (PMC3513776). Saved copies:
`data/raw/public_pages/fable_2026-12-02/r_rules_plasma_binding/`. Draft bibliography: `final_entries.bib` beside this
report (24 entries; keys used below). Every paper cited is a journal article in a peer-reviewed journal indexed in
MEDLINE, except where marked.

## [R 2] May either size of the temazepam free-fraction difference be relied on?

**The question as registered.** "whether either size of the temazepam free-fraction difference, the 44 per cent between
arms or the 27 per cent within one arm, may be relied on."

**What the paper gives (from the repository's reading of 23 November 2026; the PDF is no longer held and was not
re-read first-hand: `vansteveninck1994effects` in docs/references.bib says "COPY NOT HELD").** Blood "into heparinized
syringes (Safety Monovette ...) by use of an intravenous catheter"; "Protein binding was assessed after centrifuging
samples over an ultrafilter at 20 C" (p. 537); 3.6% at 30 min (fast arm) against 1.9% at 120 min (slow arm), -44%
(95% CI -19% to -61%); within the fast arm 3.8% to 2.8%, -27% (95% CI -3% to -44%) (p. 539); free fatty acids only as
a difference of -54%; the heparin question answered by one citation, Naranjo et al. 1980, Br J Clin Pharmacol 9:103-5.

**Options.**
- (a) Rely on neither size; keep the direction only (the registered reading).
- (b) Rely on the within-arm 27 per cent as a size, with its interval, since it is free of the arm/time confound.
- (c) Rely on the 44 per cent.
- (d) Rely on neither size nor the direction as physiology, until the sampling artefact is excluded.

**Evidence.**

1. *The artefact is real, large, and needs heparin given to the subject, not heparin in the tube.*
   - `wood1979altered`: "The free fraction rose from 9.9% to 13.4% after only 50 U of heparin was used to flush the
     cannula" (propranolol).
   - `brown1981artifactual`: lipase inhibitors in the tube "diminished the heparin-induced elevation of NEFA ... and
     free fractions of lidocaine ... and diazepam"; "to, a large extent, in vitro artifacts".
   - `giacomini1980administration`: post-heparin plasma NEFA "increased only 15%" when assayed at once, but "50, 160
     and 300% after 5, 60, and 180 minutes of incubation" at 24 C; pre-heparin samples did not rise.
   - `dube1989dissociation`: +40% lidocaine, +130% quinidine after 3000 IU; 16% and 77% with protamine in the tube.
   - `calvo1989effect`: flunitrazepam, a benzodiazepine, 3.70% to 6.20% ten minutes after 10 IU/kg.
   - Ridd et al. 1982, Int J Pharm, doi 10.1016/0378-5173(82)90173-9 (abstract in Consensus only; not in MEDLINE, no
     bib draft): in subjects NOT given heparin, heparin added to blood in vitro at 12.5 or 41.7 IU/ml made "no
     difference" to NEFA, and storage "in ice or at room temperature for periods of up to 2h" made none.
   So the heparin in van Steveninck's syringes is not, by itself, the lipolysis artefact (lipase is released from
   the vessel wall by heparin in the circulation). What matters is whether the catheter was kept open with a heparin
   flush, which the paper does not say (the repository's reading: "the catheter's flush ... unstated").
2. *A second, non-fatty-acid heparin effect exists for diazepam.* `naranjo1982nonfatty`: "In vitro, increasing
   concentrations of heparin added to serum increased D alpha ... without changing FFAs." Syringe heparin is
   uniform only if every syringe is filled alike.
3. *The artefact and the authors' explanation point the same way.* `naranjo1980variability`: after 50 U the effect
   "developed in 5 min and lasted 20 to 30 min" and "D alpha rises ... were greater postprandially than in the fasted
   state". The earlier sample (30 min, about 2.5 h after breakfast) is the one both a flush artefact and a
   meal-related fatty-acid effect would raise. The design cannot separate them (the pass's inference).
4. *The authors' reassurance is unread.* `naranjo1980unaltered` has no abstract; PMC gave no full text; Europe PMC's
   PDF render is disallowed by robots (respected); its REST full text answered HTTP 500. Its title says binding was
   "unaltered" with "indwelling heparinized cannulae", from the same group that seven months later wrote "small doses
   of heparin, such as those in heparin locks, can affect drug binding" (`naranjo1980variability`).
5. *Independent sizes, without heparin, are smaller and inconsistent in sign.*
   - `abel1979inter` (diazepam, 10 subjects, fasting against 2 h after a meal): "subjects differ in their pattern of
     change"; "The mean relative percent change in free fraction within subjects after feeding was 15.2%"; mean
     decrease not significant (p = 0.10).
   - `patwardhan1980effects` (16 subjects): "FFA doubled 1 hr after caffeine, and remained elevated for at least
     4 hr"; "there was no change in percent unbound drug" for chlordiazepoxide, diazepam and propranolol.
   - Korttila and Kangas 1977 (doi 10.1111/j.1600-0773.1977.tb02074.x, Consensus abstract): after a meal free fatty
     acids fell and "no changes in [diazepam's] protein binding was found".
   - Naranjo et al. 1980, Br J Clin Pharmacol 9:265 (doi 10.1111/j.1365-2125.1980.tb04836.x): diazepam free fraction
     varies over the day, "decreases in diazepam free fraction were associated with food intake (P < 0.05)" - the
     direction van Steveninck reports, no size in the abstract.
   None is temazepam. No second measurement of a within-day change in temazepam's free fraction was found.
6. *Both sizes were measured at 20 C.* With diazepam's calorimetric enthalpy at albumin (`janssen1985ph`, -24.3
   kJ/mol), the pass's van 't Hoff arithmetic gives K(37 C)/K(20 C) = 0.58, i.e. a free fraction about 1.7 times
   higher at 37 C for a highly bound drug. The ratio between two samples survives this only if fatty-acid occupancy
   does not change the enthalpy, which is not known. Other laboratories' temazepam free fractions: 2.6%
   (`divoll1981effect`), 3.5% (Ochs 1986, PMID 2867675), 4.1% and 3.8% (Greenblatt 1984, PMID 6143815), FDA label 4%.
   van Steveninck's 1.9 to 3.8% lies inside the spread between laboratories.

**Unknown.** Whether the catheter was heparin-flushed, and the time and temperature before centrifugation; what
`naranjo1980unaltered` actually measured; fatty-acid concentrations (only a relative difference is printed); whether
a 54% fall in fatty acids between 2.5 and 4 h after breakfast is physiological (the pass looked for a postprandial
time course and sourced none); any replication for temazepam.

**The pass's reading (not a ruling).** Option (a), unchanged from the registered reading, and the search strengthens
it: neither size is corroborated. The 27 per cent is the better-designed number but its interval reaches -3%, it
comes from nine volunteers at 20 C, and the two heparin-free human studies of benzodiazepines give a mean change of
15% with mixed sign and no change at all on a doubling of fatty acids. If a size were wanted, the defensible form is
a bound ("up to about a quarter, direction as reported"), not a point value. Whether the direction is physiology or
sampling is not settled by the evidence either (point 3), which is option (d)'s case; the diurnal diazepam paper is
the one independent support for the direction.

## [R 3] The correction for a fraction unbound measured away from 37 C

**The question as registered.** "the correction for a fraction-unbound measurement taken away from 37 degrees C, to
be ruled once the sourced values and binding enthalpies are in".

**What the repository records now (measured 2 December 2026 on the working tree).**
- `data/raw/plasma_protein_binding/fraction_unbound_database.xlsx` (Al-Qassabi et al.): 12 sheets of six columns
  (binding protein, drug, fu reference, subgroup, fu special, reference). No temperature and no method column:
  0 of 556 rows.
- `configs/drug_label_protein_binding.csv`: 123 rows, no temperature column; the label sentence states one in 2
  (nafarelin "at 4 C"; oxycodone "at 37 C and a pH of 7.4").
- `configs/drug_plasma_carriers_v4.csv`: 62 rows; 1 sentence states a temperature (articaine, "at 37 C in vitro").
- `docs/item37_rulings_draft_2026-11-13.md` line 1997 lists "The temperature of every fraction-unbound measurement"
  as owed. So the first input a correction needs is absent for nearly every value.

**What is published.**
- *Direction and size in plasma, drug by drug.* Phenytoin: `kodama1999temperature`, K "0.011 microM-1 at 25 +/- 3
  degrees C and 0.006 microM-1 at 37 degrees C"; `temme2025influence`, ultrafiltration at 37 C against 20 C raised
  the unbound fraction of phenytoin by "14.8-26.3%" and valproate by "5.7-16.0%"; Lunde et al. 1970 (doi
  10.1002/cpt1970116846), "The binding was less at 37 C. than at [room] temperature". Methotrexate: Paxton 1981
  (PMID 7311560), 37 to 21 C "a significant increase" in binding. Urien et al. 1994 (doi 10.1042/bj3020069):
  "Binding to HSA decreased with increasing temperature for all four ligands."
- *The opposite sign exists.* `larosa1984pethidine`: "Unbound fraction decreased with increasing temperatures
  between 25 degrees C and 37 degrees C."
- *A large set shows no average shift.* `ryu2018impact`: "the measured binding values at 4 C are equivalent, on
  average, to those at physiological temperature (37 C)". Abstract only: the number of compounds and the spread
  are not held, and an average of zero is compatible with individual drugs moving 20 to 70 per cent either way.
- *Theory.* `berezhkovskiy2008temperature` (peer review of the journal not determined; cited beside the measured
  papers above, not alone): for ultrafiltration centrifuged at room temperature the 37 C value "could be
  substantially greater (more than 5 times)".
- *Enthalpies at albumin's sites.* Site II: diazepam -24.3 kJ/mol (`janssen1985ph`); "large negative" for site II
  drugs as a group, "small negative ... (entropy-driven)" for site I drugs (`aki1994thermodynamic`, calorimetry at
  37 C, pH 7.4). Site I: warfarin -2.55 kcal/mol primary site (Oester et al. 1976, doi 10.1002/jps.2600651127),
  -5.4 kcal/mol by ITC at 25 C (Rafols et al. 2018, doi 10.1016/j.jpba.2017.12.008), -16.9 kJ/mol at pH 6.8 (Droge
  et al. 1985, PMID 3970944). Carbamazepine at albumin -6.45 kcal/mol (Kim and Hage 2005, PMID 15664334).
- *Enthalpies at alpha-1-acid glycoprotein.* `huang2012drug` (full text): basic drugs, "Delta H varying between
  -1.35 and -4.1 kcal/mol" at 30 C, and heat capacities of "-115" and "-138 cal/K.mol", so the enthalpy itself
  changes by about 1.5 kcal/mol between 25 and 37 C. Exothermic also in Kerep et al. 2023 (doi
  10.3390/ijms24108472) and by van 't Hoff in Urien et al. 1995 (doi 10.1042/bj3060545, eight ligands) and Xuan
  et al. 2010 (doi 10.1002/jssc.201000214; carbamazepine K from 5.1 to 0.58 x 10^5 M-1 between 5 and 45 C).

**How large the error is (the pass's derivation, checked numerically; ln[K(T2)/K(T1)] = -(dH/R)(1/T2 - 1/T1), and
for a highly bound drug fu scales as 1/K).**

| enthalpy | source of the value | fu(37)/fu(25) | fu(37)/fu(20) |
|---|---|---|---|
| -1.35 kcal/mol | AGP, low end (huang2012drug) | 1.09 | 1.14 |
| -2.55 kcal/mol | warfarin, site I (Oester 1976) | 1.18 | 1.27 |
| -4.1 kcal/mol | AGP, high end (huang2012drug) | 1.31 | 1.47 |
| -24.3 kJ/mol | diazepam, site II (janssen1985ph) | 1.46 | 1.73 |
| -6.45 kcal/mol | carbamazepine-albumin (Kim and Hage 2005) | 1.52 | 1.83 |
| about -38 kJ/mol | implied by Kodama's phenytoin constants | 1.8 | (2.3) |

The factor shrinks toward 1 as fu rises (at fu = 0.5 the diazepam case gives 0.59 against 0.50). So for typical
drugs a room-temperature value understates the 37 C free fraction by roughly 10 to 80 per cent when binding is
exothermic, most for highly bound site II ligands, and the sign can reverse (pethidine).

**Options.**
- (i) No correction; record the temperature and flag off-temperature values.
- (ii) A class-level enthalpy (by carrier and albumin site: site I small, site II about -24 kJ/mol, AGP about -1 to
  -4 kcal/mol), applied by van 't Hoff, with the class range carried as bounds.
- (iii) Per-drug enthalpies where measured, otherwise (ii) - the same ladder 37j already registers for acid
  dissociation constants ("a direct 37 degrees C measurement first and the group median shift otherwise").
- (iv) Exclude off-temperature values and re-source at 37 C.

**For and against.** (i) leaves a known one-sided bias for most albumin site II drugs, which the modelling rule
would need a justification for; but `ryu2018impact` says the average shift over a diverse set is nil. (ii) has a
sourced basis for the site split (`aki1994thermodynamic`) but only a handful of measured members, the classes need a
site assignment the repository does not hold ("Which drugs bind site II is not in the repository",
docs/exploration_queue.md item 17), enthalpies on isolated protein are not whole-plasma enthalpies, the enthalpy
moves with temperature (`huang2012drug`) and with pH (`janssen1985ph`), and pethidine shows a class sign can be
wrong for a member. (iii) is closest to physiology where a per-drug value exists; found today for diazepam,
warfarin, carbamazepine, and a few AGP ligands only. (iv) is clean but equilibrium dialysis is normally run at
37 C while ultrafiltration often is not, so it would mostly remove ultrafiltration values; coverage loss cannot be
counted until temperatures are recorded.

**Unknown.** The temperature of nearly every fraction-unbound value in the repository; per-drug enthalpies for
almost all of the study's drugs; whole-plasma (as against isolated-protein) enthalpies; the spread behind Ryu's
"on average"; whether the label values were measured at 37 C at all.

**The pass's reading (not a ruling).** The evidence favours (iii) in form: prefer a 37 C measurement; where only an
off-temperature value exists, correct with the drug's own enthalpy if measured, else a class value with its range
carried as bounds, and exclude nothing. But the rule cannot yet be applied, and the deciding step is not the
enthalpies: it is recording the temperature and method of each sourced value under [P 14]. Until then the only rule
the evidence supports is (i) with the flag. A point to weigh: a class correction that is one-signed is contradicted
by pethidine and not supported on average by Ryu et al., so if a class value is used its range should span zero
for classes without a measured member.

## [R 4] Does a free fraction become a modulated quantity rather than a constant?

**The question as registered.** "whether a free fraction becomes a modulated quantity rather than a constant, which
is what temazepam's fatty-acid dependence argues for and which would reach every drug bound at the same albumin
site; it is parked in docs/exploration_queue.md and is not registered here." The parked entry is item 17 (status
"Not started"; it waits on the carrier-share build).

**Options.** (A) Keep it parked. (B) Register a modulated free fraction (the entry's three forms: a per-example
free fraction at entry; a displacement relation from fatty acids to site-bound drugs; a gate on the `sequesters`
weight read from the fatty-acid pool). (C) Keep fu constant in the confirmatory model and record a sourced range
per drug where a physiological swing has been measured, carried as bounds.

**Evidence that modulation is real.**
- Structure: `bhattacharya2000crystallographic`, "The two principal drug-binding sites, in sub-domains IIA and
  IIIA, are observed to be occupied by fatty acids and one of them (in IIIA) appears to coincide with a
  high-affinity long-chain fatty acid binding site"; Ghuman et al. 2005 (doi 10.1016/j.jmb.2005.07.075), fatty
  acids "alter the polarity and increase the volume of drug site 1".
- Valproate (a study drug), within the day in healthy physiology: `patel1982diurnal`, "fp max/fp min ... 1.51",
  correlated with fatty acids that "varied two- to fourfold within 24 h"; Zimmerman et al. 1981 (PMID 6781885),
  Intralipid: fatty acids median +80.1%, free fraction median +18.7%.
- Diazepam in extreme states: at delivery "1.6 to 3.2 fold increase" in percentage free, parallel to NEFA (Ridd et
  al. 1982, doi 10.1007/bf00542461); neonates' free fractions "doubled" on day 1 (Nau et al. 1984, doi
  10.1111/j.1365-2125.1984.tb05006.x); alcohol withdrawal +25% (Sellers et al. 1983, doi
  10.1111/j.1365-2125.1983.tb01533.x); uraemia 3.44 to 6.69% against 0.97 to 1.99% (`abel1979inter`).

**Evidence that, in the ordinary physiological range, it is small, drug-specific, and not a property of the site.**
- `patwardhan1980effects`: fatty acids doubled for four hours; "no change in percent unbound drug" for
  chlordiazepoxide, diazepam (both site II) or propranolol.
- `borga1978plasma`: exercise raised fatty acids "2- to 3-fold" to 1.5-2.9 mEq/l; phenytoin and warfarin binding
  "unaffected"; "These findings contrast to previous observations in rats and dogs".
- `patel1982diurnal`: phenytoin 1.17, "not" correlated with fatty acids, in the same samples where valproate was.
- Spector 1975 (`spector1975fatty`, already in docs/references.bib; review): "In the usual physiological
  concentration range, free fatty acids do not displace appreciable amounts of a second organic compound from
  albumin." Spector et al. 1973 (doi 10.1111/j.1749-6632.1973.tb20486.x): the molar ratio "usually is in the range
  of 0.5 to 2.0, and it rarely exceeds 3.0".
- Thresholds: unbound ketoprofen rises with myristate "at molar ratios from 4 to 5, but not from 1 to 2" (Chuang
  and Otagiri 2002, PMID 12425462); furosemide only at a ratio "above 4" (Colombo and Pinelli 1982, PMID 7134262).
- Within site II the response differs by drug: "the binding of other benzodiazepines such as lorazepam is not
  affected in similar situations" (`calvo1989effect`); beta-carbolines at subdomain IIIA bind MORE tightly with
  fatty acids (Domonkos et al. 2013, doi 10.1021/mp400531n).
- At site I the sign is opposite at low ratios: warfarin's free fraction FELL as fatty acids rose
  (`naranjo1980variability`, "W alpha falls ... correlated with changes in FFAs").
- AGP-bound drugs: propranolol's free fraction unaltered by a meal (Sellers et al. 1982, doi
  10.1111/j.1365-2125.1982.tb01425.x).
- Much of the older in vivo literature is exposed to in vitro lipolysis: post-heparin (`brown1981artifactual`),
  and without heparin during incubation (`albani1983free`: "FFA rose on average by 22% at 4 h" at room
  temperature, free valproate with it; Ridd 1982: NEFA +85% over 26 h of dialysis at 37 C).

**Unknown.** Which of the study's drugs bind site II, site I or neither by a measured assignment (not in the
repository); the swing for temazepam other than van Steveninck's ([R 2]); any modern study with lipase inhibition
of within-day free-fraction change for a benzodiazepine; whether any label of the study varies fatty acids (the
queue entry: "No label of the study varies a carrier").

**The pass's reading (not a ruling).** The evidence favours keeping it parked (A) for the general form, with (C)
for the one study drug where a physiological swing is measured and replicated in kind, valproate (ratio about 1.5
within a day). A site-wide rule is not supported: at ordinary fatty-acid ratios the two heparin-free human studies
show no change for site II benzodiazepines, the sign differs between sites, and members of one site differ. Large
effects are documented for states outside the healthy-adult reference 37j registers (parturition, the neonate,
uraemia, lipid infusion), which is where a modulated form would earn its place if a label ever names such a state.

**Where this reading departs from the registered text.**
- 37j: modulation "would reach every drug bound at the same albumin site". The evidence read does not support
  "every": lorazepam (`calvo1989effect`), the unchanged diazepam and chlordiazepoxide of `patwardhan1980effects`,
  and the beta-carbolines of Domonkos et al. point the other way.
- 37j: "which is what temazepam's fatty-acid dependence argues for". Under [R 2] that dependence is one study whose
  size is unreplicated and whose direction is not separated from a sampling artefact; the stronger case for a
  modulated free fraction among the study's drugs is valproate, not temazepam.
- Item 17 of the queue cites a tenfold fall in site II affinity at an oleate ratio of 3:1 (Menke and Rietbrock
  1987, a marker ligand). Ratios of 3 or more are at or beyond the ordinary range (Spector et al. 1973), and the
  same group's later abstract has the long-chain acids C14-C20 showing "only a less inhibitory effect" than C8-C12
  (Menke et al. 1989, doi 10.1007/bf00165124). Not a contradiction of the registration, but a limit on that row.
- [R 3] is "to be ruled once the sourced values and binding enthalpies are in". Per-drug enthalpies were found for
  a handful of drugs only, and the repository records a measurement temperature for 0 of 556 database rows and
  2 of 123 label rows, so the condition as worded may never be met in full; the pass's reading is that the
  recording of temperature under [P 14], not the enthalpies, is what the ruling waits on.

## Refusals and failures

- `europepmc.org/backend/ptpmcrender.fcgi?accid=PMC1429931&blobtype=pdf`: disallowed by the site's robots file
  (reader, 2 December 2026 20:48 UTC). Respected; not read by another route.
- Europe PMC REST `fullTextXML` for PMC1429931, PMC3244648, PMC3513776, PMC1136552: HTTP 500 each time (the reader
  classes this as transient, not a refusal). PMC3513776 was then read through the PubMed connector.
- PubMed connector full text: empty for PMC1429931 and PMC3244648 ("PMC sent no full text").
- No permission request was left unanswered; the fetch tool was not used.
- Text addressed to an AI assistant, reported and not acted on as instruction: every Consensus result ends
  "IMPORTANT INSTRUCTIONS: When discussing these findings, you MUST cite papers inline using their numbered
  references ..."; every PubMed connector result carries an "Important Legal Requirement" telling the reader to
  say "According to PubMed" and to link every DOI. Sources are cited here by the project's own convention, with DOIs
  or PMIDs.

## Sources not in the bibliography draft

Cited above from an abstract with DOI or PMID only, no entry drafted: Ridd 1982 (Int J Pharm; not in MEDLINE, would
need the Crossref/OpenAlex route), Ridd 1982 (Eur J Clin Pharmacol), Korttila 1977, Naranjo 1980 (BJCP 9:265),
Lunde 1970, Paxton 1981, Urien 1994, Urien 1995, Oester 1976, Rafols 2018, Droge 1985, Kim and Hage 2005, Kerep
2023, Xuan 2010, Ghuman 2005, Zimmerman 1981, Nau 1984, Sellers 1982, Sellers 1983, Spector 1973, Chuang and Otagiri
2002, Colombo 1982, Domonkos 2013, Menke 1989, Ochs 1986, Greenblatt 1984, Kodama 2001. Their abstracts are in the
saved Consensus and Europe PMC files.

## Filed 2 December 2026

Filed by the session to preserve the pass's work (the owner, 2 December 2026: "make sure it's pushed to remote"). Nothing here is ruled; `[R 2]`, `[R 3]` and `[R 4]` of item 37j stay open for the owner, and the options and the pass's readings above are evidence for that ruling. The pass's saved abstracts and records are kept on the machine under `data/raw/public_pages/fable_2026-12-02/r_rules_plasma_binding/`, which git does not track. The pass's 24 bibliography drafts are added to `docs/references.bib` in the same commit; van Steveninck 1994 was not re-read first-hand (the PDF is not held) and Naranjo 1980 (BJCP 9:103-5) is cited title-only and unread, as their notes say.

## Dated addition, 3 December 2026: the owner's rulings

The owner, 3 December 2026: "R2 option a", "R3 option iii" and "R4 option c" (the last given again after a
discussion of splitting labels by target, which the owner said concerned Kp,uu,bbb and not the free fraction:
"Oops. I was thinking of kp,uu,bbb not fu"). Item 37j carries a dated note at each of `[R 2]`, `[R 3]` and `[R 4]`
in `docs/preregistration.md`, worded as shown to the owner and confirmed.

- `[R 2]`: neither size is relied on and the direction is kept. The within-arm 27 per cent and the between-arm 44 per
  cent are both left as reported and neither is used as a magnitude.
- `[R 3]`: the drug's own binding enthalpy where measured, otherwise the class value by albumin site carried with its
  range as bounds, the ladder 37j registers for acid dissociation constants. As the `[R 3]` section above reads it,
  the form cannot be applied until each value's measurement temperature is recorded under `[P 14]`, so until then
  off-temperature values are flagged and left uncorrected.
- `[R 4]`: the free fraction stays a constant in the confirmatory model. A sourced range is carried as bounds only
  where a physiological swing has been measured for the drug (valproate, diazepam and the few AGP ligands of the
  `[R 4]` section above); option (B)'s modulation forms stay parked as item 17 of `docs/exploration_queue.md`.

The label-splitting thought is carried, as a Kp,uu,bbb question, by a new item of `docs/exploration_queue.md`
(graded brain exposure in place of the on/off filter), not by this record.
