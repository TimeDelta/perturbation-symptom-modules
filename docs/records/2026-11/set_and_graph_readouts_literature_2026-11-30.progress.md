# Progress log: Fable pass on set/graph readout literature, 30 November 2026
Model: Fable 5.2 (claude-fable-5-2), confirmed at start. No predecessor log existed in this directory.
Report: report.md beside this file. Saved pages: pages/.

- Step 0. Read row 9.158 of docs/open_decisions.md (menu of five statistics over reached members). Next: fetch arXiv full texts for items 1-10 with experiments/read_public_page.py.
- Step 1. Read with experiments/read_public_page.py (robots read first, all allowed, status 200), saved under pages/ as <sha16>.pdf with .json provenance and .txt (pdftotext -layout):
  - arxiv.org/pdf/2004.05718 PNA -> 92c6697d7068366c
  - arxiv.org/pdf/1810.00826 GIN -> a6ebf80c2790b8ba ("Published as a conference paper at ICLR 2019" header)
  - arxiv.org/pdf/1703.06114 Deep Sets -> b72a01cc43b222ea
  - arxiv.org/pdf/1901.09006 Wagstaff -> b6952b037524f083
  - arxiv.org/pdf/2012.08482 LAF -> d0dbc2fe391da054
  - arxiv.org/pdf/1810.00825 Set Transformer -> 36b5dc3056b24a22
  - arxiv.org/pdf/1511.05493 GGNN -> 7053a744926ad065 ("Published as a conference paper at ICLR 2016" header)
  - arxiv.org/pdf/2211.04952 Adaptive readouts -> a5b5eb02dec6cce5
  - arxiv.org/pdf/2006.07739 DeeperGCN -> 155f71f75f278c2f
  Next: extract quotes for items 1-3.
- Step 2. Items 1-4 verified from the saved full texts (PNA Thm 1 + App. A; GIN Lemma 5, sec 5.2, Cor 8/9; Deep Sets Thm 2 + App A.2 Thm 7/9; Wagstaff Thm 4.1/4.3/4.4). All hold; written to report.md sections 1-4. Next: items 5-8 (LAF, Set Transformer, GGNN, adaptive readouts).
- Step 3. Items 5-8 verified from saved full texts and written to report.md sections 5-8. Findings: LAF Table 1 has no median (only learned approximately in experiments); Set Transformer: interactions come from SAB/ISAB, PMA is seed-attention pooling (claim partly); GGNN eq. 7 holds (sigmoid gate, summed); Buterez: improvements 80% regression / 63% classification configs, larger regression data gain more, MLP/GRU lose permutation invariance; "overfit" count in text checked below. Next: item 9 DGCNN (AAAI 2018; not on arXiv - search for the AAAI address), item 10 DeeperGCN venue via dblp, venue confirmations via dblp, item 11 search.
- Step 4. dblp.org search API (exempt host) answered HTTP 202 with an HTML check that the visitor is human, five queries at 18:16-18:17Z: recorded as a refusal, not worked around. Second source for venues: Crossref REST API (api.crossref.org) and PubMed connector.
  - Crossref 10.1609/aaai.v32i1.11782 -> pages/52fd187836c9045d.txt: DGCNN, Proceedings of the AAAI Conference on Artificial Intelligence 32(1), 2018-04-29.
  - Crossref 10.1109/TPAMI.2023.3306930 -> pages/f2e852bee0ad6fa2.txt: "DeeperGCN: Training Deeper GCNs with Generalized Aggregation Functions", IEEE TPAMI, authors Li, Xiong, Qian, Thabet, Ghanem. So DeeperGCN HAS a peer-reviewed journal version (web search also gave PMID 37603491).
  - Crossref 10.24963/ijcai.2021/388 was my wrong guess for LAF (it is another paper); LAF DOI to be found by title query.
  - Web search (WebSearch) gave AAAI address ojs.aaai.org/index.php/AAAI/article/view/11782/11641 for the DGCNN PDF.
  - Buterez: "overfit"/"over-fit" occurs 0 times in the extracted text with line breaks removed.
  Next: read DGCNN PDF; LAF DOI; PubMed record of DeeperGCN TPAMI and its full text if open; item 11 searches.
- Step 5. Read DGCNN PDF from ojs.aaai.org/index.php/AAAI/article/view/11782/11641 (address from web search; read with the reader, 200) -> pages/188c8705748706c8.pdf, dgcnn.txt. SortPooling sorts rows by last conv layer's channels (lexicographic from last channel), truncates/pads to k, then 1-D conv with filter size and stride = total channels (per-vertex filter), then MaxPooling + 1-D convs over the vertex sequence. DGCNN(sum) ablation worse in most cases.
- Step 6. DeeperGCN: arXiv v1 text read (dg.txt): Definition 3, Prop 4 SoftMax_Agg (beta->0 mean, ->inf max), Prop 5 PowerMean (positive features only), DyResGEN learns beta, p, s. Peer-reviewed version exists: PubMed PMID 37603491 (connector metadata), IEEE TPAMI 2023;45(11):13024-13034, DOI 10.1109/TPAMI.2023.3306930, title "DeeperGCN: Training Deeper GCNs With Generalized Aggregation Functions", authors Li, Xiong, Qian, Thabet, Ghanem; Crossref agrees. TPAMI full text not read (abstract only held from PubMed).
- LAF venue: Crossref title query -> pages/0d15b0c20c696266.txt: DOI 10.24963/ijcai.2021/398, Proc. Thirtieth IJCAI, pp. 2892-2898, Aug 2021.
- Step 7. Item 11 Consensus searches (exclude_preprints): (a) "comparison of fixed (sum, mean, max) versus learned readout or pooling functions in graph neural networks on small datasets, overfitting" -> 19 hits; relevant: Binkowski et al. 2023 (LNCS, DOI 10.1007/978-3-031-35995-8_28) excerpt: non-invariant readouts best only on MUTAG (188 graphs), "We hypothesize that such results might be caused by overfitting"; Kortvelesy et al. GenAgg NeurIPS 2023; Schweidtmann et al. 2023 Comput Chem Eng (physical pooling); Rosenbluth et al. IJCAI 2023; Navarin et al. IJCNN 2019. (b) "attention-based multiple instance learning pooling versus mean and max pooling small sample size regime" -> 20 hits, saved in tool-results; to scan.
  Next: read Binkowski full text and GenAgg via Consensus get_full_text; scan MIL results for Ilse 2018.
- Step 8. Consensus get_full_text for Binkowski 2023 (full), GenAgg NeurIPS 2023 (to 39,518 of 54,125 chars), Ilse 2018 (blocked, not read) -> pages/consensus_fulltext_binkowski_genagg_ilse.txt. OpenAlex API title queries for all 12 works saved under pages/ (ecdc762d..., 1e6f629f..., 36358bd2..., 3a734148..., b4d8837d..., 5d49a426..., 15c2fd10..., fe916bd5..., 3138a58c..., 5cf047ed..., 263f79b2...; GIN query 6fc58019... returned no match). None of the works is in docs/references.bib (grep).
- Step 9. report.md sections 9-13 written (DGCNN, DeeperGCN/TPAMI, item 11, venue gaps, draft bib entries). Pass complete; handing back.
