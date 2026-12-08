# Verification round 3 of `B_item21_L_U_R.md` (answers to sheet Nos. 10 to 23)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`). Independent check after fix round 2. Nothing in the repository
was edited and nothing was committed; nothing was fetched with the reader in this round (the PubMed connector and
files on disk were enough). Progress log: `B_item21_L_U_R.verify_round3.progress.md` beside this file.

**Verdict: sound.** Nothing blocking remains. Round 2's blocking finding and its five minor points were each
resolved correctly, every passage changed since re-checks at its source, and no recommendation changed. Five minor
points are listed in section 3; none changes a recommendation, and the first two are worth one sentence each before
the answers go to the owner.

## 1. Round 2's findings: each resolved

| round 2 finding | resolved? | how checked here |
|---|---|---|
| B1, No. 14: "one source" and "found nothing more" | Yes | According to PubMed (connector, `get_article_metadata`, 8 December 2026), Neels et al. 2008 ([DOI](https://doi.org/10.1158/0008-5472.CAN-08-0095)) holds "We aimed to study tracer uptake via large amino acid transporters" and "Cellular transport of both tracers was inhibited by amino-2-norbornanecarboxylic acid", in "a human neuroendocrine tumor cell line, BON"; Yamamoto and Newsholme 2000 ([DOI](https://doi.org/10.1016/s0361-9230(99)00276-2)) holds the quoted uptake sentence (-22%, -29%) and "a specific inhibitor for the L-system transporter", in Nagase analbuminemic rats, with the BCH result pooled with the branched-chain group. Both are in sections 2, 3, 4 and 6, the sources line, the header table and the summary row, with what each does not show. Section 4 no longer offers "a single abstract" as the hinge |
| Minor 1 (UniProt and Meier not independent) | Yes | The pass's saved page `B_work/pages/uniprot/7c25bffaffd62ca4.txt` holds the antiporter sentence with "(PubMed:11557028, PubMed:12117417, PubMed:12225859, PubMed:11847106, PubMed:17896864)". According to PubMed, Simmons-Willis et al. 2002 ([DOI](https://doi.org/10.1042/BJ20020841)) holds the quoted trans-stimulation sentence; its laboratory (Rochester) is not Meier's (Zürich) |
| Minor 2 (Meier's sentence by half) | Yes | According to PubMed, Meier et al. 2002 ([DOI](https://doi.org/10.1093/emboj/21.4.580)) holds the sentence as now quoted in full, "ubiquitous LAT1-4F2hc" and "in the millimolar range" |
| Minor 3 (gene-less reaction; the curation rule) | Yes | `experiments/audit_transporter_connectivity.py` line 11 holds the quoted words; `reactome_import.py` line 67 ("an uncatalysed reaction still propagates substrate -> reaction -> product") agrees; No. 22's sentence is quoted as it stands; the rule is quoted as CLAUDE.md has it |
| Minor 4 ("similar"; "BHC") | Yes | According to PubMed, Gomes and Soares-da-Silva 1999 ([DOI](https://doi.org/10.1016/s0006-8993(99)01387-6)) holds both quoted passages (see minor 5 below on the spelling) |
| Minor 5 (No. 12, a fourth quoted phrase) | Yes | `origin/main`, row 9.151: the four phrases are there verbatim and step (1) is the row's prose |

## 2. What else was checked and holds

- **The diff** between `B_item21_L_U_R.before_fix_round2.md` and the answers file, hunk by hunk: changes are in the
  header, No. 12 section 3, No. 14, summary row 14, round 1's correction row 1 and the new corrections section.
  Every change is listed there and none is unlisted. Nos. 10, 11, 13 and 15 to 23 are byte-for-byte as round 2 left
  them.
- **Questions.** All fourteen are answered; each question quotation is in the sheet at its number (checked by
  script against `owner_questions_1208.md`, whitespace normalised).
- **The owner's words** of 8 December ("1 group 1 and the changed reactions only", "2 have Fable answer the cyclase
  questions", "3 accept suggestions", "Yes, option (i)", "4 confirm", "5-36 ask Fable", "Back to me first
  (Recommended)") are exactly as the brief gives them. The answers rule nothing and record nothing; each
  recommendation that needs code or a corrections row says it waits for the owner.
- **Moot and conditional claims under Nos. 1 to 4.** No. 12 section 5 (Q-B falls away with "Yes, option (i)", so
  1177's change to MAR11311 no longer needs U1) agrees with the brief. No. 14 section 5 (MAR00052 is group 2; the
  ground is F1) agrees with the record's line 183 and the sheet. No. 21 section 5 agrees with "4 confirm". The
  record's line 1759 holds the three duplicates No. 12 names (MAR04721, MAR08889, MAR04691).
- **Licences of the three papers added.** The six saved pages in `B_fix2_pages/` (sha256 prefixes match their
  names): Europe PMC `isOpenAccess` "N" for all three and no licence field; Neels's publisher copy "Free after 12
  months"; Crossref: no licence field (Neels, Simmons-Willis) and the text-mining licence only, content version
  "tdm" (Yamamoto). The connector's copyright record, read again here, holds nothing for any of the three. "No open
  licence on three routes", the addresses for the owner and the one-or-two-sentence quotation are right under the
  rule.
- **Bibliography drafts.** `neels2008manipulation`, `yamamoto2000diminished` and `simmonswillis2002transport` agree
  with the PubMed records field by field (volume, issue, pages, DOI, PMID, PMCID) and with the saved Europe PMC
  records; the corrected notes of `gomes1999ldopa` and `meier2002activation` say what the answers now say.
- **Wording.** The answers file does not use the word CLAUDE.md asks to avoid.
- **Arithmetic re-run:** No. 13 (two protons at 3 ATP per 10 is 0.6 per molecule) and No. 15 (12^3 x 12^2 x 12, about
  three million).

## 3. Minor points

1. **No. 14, section 3: "Whether every carrier of system L is an exchanger was not read here" has an answer, and it
   is no.** According to PubMed, Babu et al. 2003, PMID 12930836
   ([DOI](https://doi.org/10.1074/jbc.M305221200)), abstract; human LAT3 in oocytes: transport "was Na+-independent
   and inhibited by 2-aminobicyclo[2.2.1]heptane-2-carboxylic acid, consistent with the properties of system L", and
   "The transport of l-leucine was electroneutral and mediated by a facilitated diffusion." So BCH sensitivity and
   sodium independence, which is all that Gomes, Neels and Yamamoto show, do not tell an exchanger from a uniporter,
   and "the one closest to the carrier the evidence names" rests on the inference to LAT1 more than the text makes
   plain. The same abstract names leucine, isoleucine, valine and phenylalanine as LAT3's substrates and no aromatic
   hydroxy or indole amino acid, so the inference stays the likelier reading and the order of first and second choice
   can stand. One sentence and a draft entry would close the open item (licence: the journal's other papers in this
   file are CC BY 4.0 by Crossref; this one was not checked here). I read the abstract only.
2. **No. 14, Yamamoto and Newsholme 2000 is weaker than "say the same of 5-HTP in other cells".** The treatment
   was given to the animal, not 5-HTP, and the abstract's later sentence speaks of "a significant decrease in
   synaptosomal tryptophan and 5-HTP" and of "These levels". A fall in 5-HTP held by a serotonergic nerve ending
   would also follow from less tryptophan entering and less 5-HTP being made inside, without 5-HTP itself crossing
   by the carrier. The answer calls the source indirect and names three limits; this alternative reading is a
   fourth and should be said, so that the owner counts two direct sources (Gomes, which measured saturable 5-HTP
   uptake with its own Km; Neels) and one that may not show 5-HTP transport at all. Section 4's "moderate" stands
   on the two.
3. **No. 11: a primary second source for the receptor action exists and was not read.** The answer says "a second
   source for the receptor action was not read". According to PubMed, Mori, Gähwiler and Gerber 2002, PMID 11850512
   ([DOI](https://doi.org/10.1113/jphysiol.2001.013147)), abstract; rat hippocampal slice cultures: glycine induced
   a strychnine-sensitive chloride current in CA3 pyramidal cells, and "Similar chloride currents could also be
   induced with beta-alanine or taurine." It supports the recommendation and, by pairing beta-alanine with taurine,
   the answer's "by the same test that put taurine there". Rat, abstract only read here; licence not checked.
4. **No. 14, "in every cell of the graph".** The code read supports "no catalyst gates it and no gene perturbation
   reaches it". "Every cell" is a description of a built graph that nobody has built on v2.1.1; the answer does say
   it is a reading of code, and that is enough, but the summary row states it without that qualifier.
5. **No. 14, "which the abstract spells 'BHC'".** The abstract uses both spellings ("(BHC)" where it is defined and
   "IC50 values for BHC", then "150 microM BCH" and "L-5-HTP or BCH"). Say "spells both ways".

Not raised as a finding: Simmons-Willis 2002 and Meier 2002 have PMC copies that were not opened; the answers say so
and name the full texts of the three substrate papers as owed.

## 4. Reading notes

No page or record read carried text addressed to an AI assistant. No request was refused and none timed out. Papers
were read through the PubMed connector as abstracts: PMIDs 18757434, 10779700, 12117417, 10350540, 11847106,
31776959 (re-checks), and 12930836 and 11850512 (new, for minor points 1 and 3). According to PubMed, PMID 31776959
is Kur'yanova et al. 2019 ([DOI](https://doi.org/10.1007/s10517-019-04673-z)), on heart rhythm and not on
transport, as the corrections section says.
