# Verification round 2 of `B_item21_L_U_R.md` (answers to sheet Nos. 10 to 23)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`). Independent check after the fix round. Nothing in the repository
was edited and nothing was committed. Progress log: `B_item21_L_U_R.verify_round2.progress.md` beside this file.

**Verdict: fix.** One blocking finding, in No. 14, and it is small: the answer tells the owner that 5-HTP through the
L-type carrier rests on one abstract and that searches "found nothing more", and two further sources exist. The
recommendation itself stands and is strengthened. Everything else holds: the three blocking findings and the ten
minor points of round 1 were each resolved correctly, and every passage changed since re-checks at its source.

## 1. Round 1's findings: each resolved

| round 1 finding | resolved? | how checked here |
|---|---|---|
| B1, No. 14: the plain form is not the carrier named | Yes | The recommendation is now the exchange form; the plain form is second choice, said to be pull request 1177's and to lean on U1. Held v2.1.1 file re-read: MAR06859 is `L-dopa[e] + leucine[c] -> L-dopa[c] + leucine[e]`, lower bound 0, SLC7A5 and SLC3A2; MAR05080 plain reversible tryptophan; MAR05462 glycine for tryptophan; 210 reactions hold SLC7A5; MAM01107e is in MAR07634 and MAR09094 only. `6d540fec` MAR07634 is the plain reversible form with the quoted note |
| B2, No. 14 section 5 and title: MAR00052 is group 2 | Yes | Record lines 121, 171, 183 and sheet line 199 re-opened; title, section 5 and the summary row now agree with them, and section 5 rests on F1 |
| B3, No. 12: row prose called the owner's wording | Yes | `origin/main`, row 9.151: step (1) is row prose; the three sentences the answer gives as the owner's are verbatim there |
| Minor 1, 2 (Nos. 15, 16, Matskevitch; confidence) | Yes | According to PubMed, the abstract of Matskevitch 1999 ([DOI](https://doi.org/10.1074/jbc.274.24.16709)) holds "strictly Na+-dependent but only partially dependent on the presence of Cl-" and "3:1:1 or 3:2:1"; Rasola 1995 ([DOI](https://doi.org/10.1016/0014-5793(95)01052-g)) holds "3 Na+:2 Cl-:1 GABA" |
| Minor 3 (species; human bulk ratio) | Yes | Held base graph `nodes.parquet` (v2.0.1, 4 December 2026; history): SLC6A12 19.83, SLC6A1 62.57 TPM |
| Minor 4 (No. 17, importer) | Yes | `reactome_import.py` lines 297 to 301 and 554 to 566 and the signature of `import_reactome_layer` read; export species 352007 is a DefinedSet whose `bqbiol:is` is the Reactome id only, with four ChEBI ids under `bqbiol:hasPart`. The fix's added precision is right |
| Minor 5, 6 (No. 20, Adams 2001; tissue line) | Yes | According to PubMed, Adams 2001 ([DOI](https://doi.org/10.1021/bi010191y)) holds all three quoted phrases; the record's saved UniProt row holds the tissue line as now quoted |
| Minor 7 (No. 11 source count) | Yes | Tiedje 2010 ([DOI](https://doi.org/10.1016/j.neuint.2010.06.001)) re-read |
| Minor 8, 9 (No. 10) | Yes | MAR08441 re-read in the held v2.1.1 file (CHDH, mitochondrial) |
| Minor 10 (U1 read ahead) | Yes | Header and No. 12 section 6 say it and ask the session to point the owner there |
| Minor 11 (licences of four papers) | Yes | The four saved Crossref records parsed: each carries `http://creativecommons.org/licenses/by/4.0/` for the version of record, from 1, 8, 14 and 8 October 2020 as stated |

Also checked: the diff between `B_item21_L_U_R.before_fix_round1.md` and the answers file, hunk by hunk; every change
is listed in the corrections section and none is unlisted. The owner's words of 8 December are quoted exactly as the
brief gives them. The answers still rule nothing. The Meier 2002 draft entry agrees with PubMed and with the saved
Europe PMC record (volume 21, issue 4, pages 580 to 589). According to PubMed, Meier 2002
([DOI](https://doi.org/10.1093/emboj/21.4.580)) and Gomes and Soares-da-Silva 1999
([DOI](https://doi.org/10.1016/s0006-8993(99)01387-6)) hold every phrase quoted from them. The arithmetic of No. 15
(about three million) reproduces.

## 2. Blocking finding

### B1. No. 14: "one source" and "found nothing more" are wrong; two further sources exist

The answer says, in sections 2, 3, 4 and 6 and in the corrections section, that 5-HTP through system L rests on "one
rat-cell abstract", that three PubMed searches "found nothing more", and that the answer "would change to (iii-a) if
the owner wants no reaction in the graph that rests on a single abstract". One search here (PubMed connector,
"5-hydroxytryptophan AND (BCH OR "large neutral amino acid transporter" OR "L-type amino acid") AND uptake", two
hits) and one author search found, according to PubMed:

- Neels et al. 2008, PMID 18757434 ([DOI](https://doi.org/10.1158/0008-5472.CAN-08-0095)), abstract; a **human**
  neuroendocrine tumour cell line (BON): "We aimed to study tracer uptake via large amino acid transporters" and
  "Cellular transport of both tracers was inhibited by amino-2-norbornanecarboxylic acid." The tracers are
  [11C]-5-hydroxytryptophan and [18F]FDOPA; the inhibitor is BCH, the system L inhibitor.
- Yamamoto and Newsholme 2000, PMID 10779700 ([DOI](https://doi.org/10.1016/s0361-9230(99)00276-2)), abstract;
  **rat striatal synaptosomes**: branched-chain amino acids "resulted in a post-fatigue decreased tryptophan uptake
  (-22%, p < 0.05) and 5-hydroxytryptophan (5-HTP) uptake (-29%, p < 0.01) into the synaptosomes", with BCH named "a
  specific inhibitor for the L-system transporter". This one is in brain nerve endings, the cell the brief asks
  about.

Neither names a gene and neither measures exchange, so the gene stays owed and the partner stays a choice. But the
substrate claim is no longer single-sourced, one source is human, and the hinge the answer offers the owner for
choosing deletion ("a single abstract") is not true. The owner would be choosing on a wrong count. **To fix:** read
both (abstract at least), add them to No. 14 sections 2 to 4 and 6 and the summary row with what each does and does
not show, correct "one source" and "found nothing more", restate what would move the answer to (iii-a), and draft
the two bibliography entries. Licence: the connector's copyright record holds no licence for either (source "not
available"); the fix pass owes the check and should quote no more than a sentence or two. I read abstracts only.

## 3. Minor points

1. **No. 14, the two sources for "exchanger" are not independent.** UniProt Q01650's antiporter sentence cites
   PubMed:11847106, which is Meier 2002, among five papers (the pass's own saved page). No. 18 says this of UniProt
   and Wang 1999; No. 14 should say it too.
2. **No. 14, Meier's sentence is quoted by half.** It reads "obligatory exchangers with relatively symmetrical
   substrate selectivities but strongly asymmetrical substrate affinities such that the intracellular amino acid
   concentration controls their activity". The reversible arrow can stand (direction is not set by affinity), but
   the second half should be given beside the first.
3. **No. 14, what a gene-less carrier means in the build is not said.** A reaction without a gene is in every cell
   whatever is expressed there; No. 22 uses exactly that against MAR09941. The recommended form carries the same
   cost until the gene is added, and the answer should say so. Also "A curated gene needs a second source" is
   stronger than the rule, which lets a row rest on one source if it says so and names the second sources tried; the
   real obstacle is that no source read names the gene.
4. **No. 14.** "L-DOPA uptake was the same without sodium": the abstract says "similar". The abstract spells the
   inhibitor "BHC"; the answer writes BCH, which is the usual name.
5. **No. 12, section 3.** The passage of row 9.151 holds a fourth quoted phrase, "post-lockbox, pre-confirmatory-run",
   besides the three the answer lists as the owner's. Say "among the owner's words quoted there".

## 4. Reading notes

No page or record read carried text addressed to an AI assistant. No request was refused and none timed out. No page
was fetched with the reader in this round; the PubMed connector and files on disk were enough.
