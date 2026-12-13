import sys
p=sys.argv[1]; t=open(p).read()
for a,b in [("2 x F x 65 mV / (R x T) = 4.87 at","2 x F x 65 mV / (R x T) = 4.86 at"),("The factor is 4.87 / (1 - 0.0077) = 4.9","The factor is 4.86 / (1 - 0.0077) = 4.9"),
 ("**5. Moot or conditional?** Answered already. The record calls it","**5. Moot or conditional?** Probably answered, but not in the owner's words for this number. The record calls it")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
t+='''
---

## Corrections after verification round 1

Made 8 December 2026 on Fable 5.2 (`claude-fable-5-2`), in place, after `A_mar11311.verify_round1.md`. Each finding was
re-checked against its source before the text was changed; the log is `A_mar11311.fix_round1.progress.md`. The file as
it stood before is `A_mar11311.before_fix_round1.md`. No finding is disputed. None of the five recommendations
changed. Graph re-measurements are on the same scratch build of 6 December 2026 (`pores37a/build/graph_full_neuronal_pores`,
Human-GEM v2.0.1 and Reactome release 98), not the v5 graph and not a v2.1.1 graph.

| Finding | Re-checked against | Correction |
| --- | --- | --- |
| Blocking, No. 6: reason 4 gave the owner words that are the session's and the record's | The brief (the owner's words are "3 accept suggestions" and "Yes, option (i)"); the record, Q-A option (i): "the rebuild does not stop on it" | Reason 4 now quotes the record for its words and names the rest as the session's reading, "not the owner's" |
| Blocking, row section: "neither held branch carries a MAR11311 row" was false | git, on the local branches: `humangem-v211-ready` at `68ef14da` (16:41:22 UTC, 8 December 2026), row at line 55 of its corrections table, ruling cell read out of the CSV; `humangem-v211-adjudicated` at `ac43b9ba`, no row | Three statements restated: the branch line (one branch carries the row; the earlier sentence is named as out of date); the `ruling` cell (already written on that branch, quoted, without "4 confirm", and left to the session and the owner); and the test (the table test covers the row as parsed; no test applies an emptied rule to a model or checks the built graph, searched on the branch) |
| Minor, Nos. 5 and 8: TRPV5 and TRPV6 | v2.1.1's 15-id rule; the scratch graph, where `GENE:TRPV5` and `GENE:TRPV6` carry regulatory edges only; the record's section 4 table (line 209, "none") and section 7 | Both places now say the statement holds for the 13 CaV and ORAI genes, that TRPV5 and TRPV6 are on no pore, and that they are question 27's (item 37a (v)) |
| Minor, No. 6: "the two sources agree on the order" | Both abstracts re-read through the PubMed connector (PMID 9093027, [doi](https://doi.org/10.1006/exer.1996.0186); PMID 139922, [doi](https://doi.org/10.1016/0005-2736(77)90208-5)): according to PubMed, Zeng gives the coefficient and Jilka and Martonosi give none | The sentence is removed. The text now says the number is Zeng's alone and that Jilka and Martonosi support the qualitative statement only. A line adds the membrane potential by the constant-field equation: a factor of 4.9 at -65 mV and 37 degrees C, about 4.4e-18 mol per cm2 per second, the same order |
| Minor, No. 6: the encoder | `linear_response_encoder.py` lines 1227-1260; `configs/registered_rules.json`, `normalisation`: `forward_cone` | The description now names both currency targets (the stored `product_of` edge and the derived `depletes_substrate` edge), the dropped derived `product_opposes` edge, and the normalisation under which "same computed response" holds; the summary row says so too |
| Minor, No. 6: two loose counts | Re-measured: 21 by any edge type, 15 by substrate and product edges (14 inward, 1 outward, `RCT_418309`); the seven consumers of `MAM01413c` listed by id | "21 reactions" replaced by both counts with what each counts; "the pumps and exchangers all take calcium out of it" replaced by the seven reactions, MAR09580 and MAR10371 named |
| Minor, licences of the two new papers | The verification's saved Crossref pages re-opened (Elsevier BV; `tdm` licence entries only). This round also tried the publisher's page: the DOIs lead to `linkinghub.elsevier.com` (two pages saved in `A_mar11311_fix1_pages/`, no licence sentence), and `www.sciencedirect.com` refused the one article page requested with HTTP 403 | Both rows stay "unverified" and now list four routes and what each showed. The source note at the head records the refusal, which was respected, and Crossref's one 429 |
| Minor, row section: "fill one or narrow one" | `configs/human_gem_corrections.csv` at `df43906c` | Now: two fill (MAR02560, MAR02571), two add a gene (MAR20096, MAR20097), one narrows (MAR05339) |
| Minor, No. 5: item 37b cited for the per-pore weight | `docs/preregistration.md` line 2864 (37a (iv), "One weight per pore population") and line 2919 (37b, brain expression) | Citation changed to item 37a (iv), with its words |
| Minor, No. 5 part 5: "can be recorded as covering it" read the owner | The brief: "4 confirm" and "5-36 ask Fable" | Replaced by a question for the owner: whether "4 confirm" also answers No. 5. Part 6 and the summary row follow |
| Minor, No. 7: the mechanism's comment and summary key | `experiments/build_neuronal_graph_variant.py` line 383; `reactome_import.py` line 936; also `experiments/report_build_exclusions.py` line 811, which reads the key | A paragraph says the comment and the entry's reason would need to name the Reactome pore `RCT_210420` if the mechanism were used; part 6 lists it |

Also changed, beyond the findings: the head of the file names the correction round and the page folders, and the
note on refusals is no longer "no site refused". The bibliography drafts in `A_mar11311.bib` are unchanged; the
note of `jilka1977effect` calls it a "second, independent source" beside Zeng, which holds for the qualitative
statement only, and the session should narrow that wording when it files the entry.
'''
open(p,'w').write(t)
