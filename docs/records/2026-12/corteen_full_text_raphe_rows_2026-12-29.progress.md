# Progress log: Corteen full text, raphe GABA-A rows (29 December 2026)

- Step 0: model check: Fable 5.2 (claude-fable-5-2). Proceeding. Next: read the gabrb2 record's last two sections, the six-rows draft, the CSV rows 25/27/55/71/77/79.
- Step 1: read `gabrb2_convention_2026-12-29.md` (whole), `six_beta_gamma_rows.md` (whole), and the CSV. Row numbers in
  the records are the grid's numbers from before rows 26/56/72/78 were removed (data rows, header not counted). In the
  file as it stands today (91 data rows) they sit at file lines: row 25 = GABRA1 serotonergic (line 26), row 27 =
  GABRG2 serotonergic (line 27), row 55 = GABRA1 histaminergic (line 55), row 71 = GABRA1 glutamatergic terminal
  (line 70), row 77 = GABRA1 GABAergic (line 75), row 79 = GABRG2 GABAergic (line 76). So rows 25, 55, 71 are the three
  remaining GABRA1 rows outside the raphe-GABAergic one. PDF sha256 confirmed
  8feffdd1...f2ae. Next: read /tmp/corteen_text.txt, abstract + introduction + methods.
- Step 2: read manuscript pp. 1-16 (abstract, introduction, methods, start of results) in /tmp/corteen_text.txt.
  Showed: (a) abstract: alpha2 and alpha3 on "all serotonergic neurons"; alpha1 on "Only a topographically located
  sub-population of serotonergic neurons"; gamma2 "enriched on GABAergic rather than serotonergic neurons".
  (b) Methods p. 8: alpha1 in TPH cells was counted (ratio of TPH-alpha1 cells to total TPH cells, by sub-region);
  cites Gao 1993 for rat: alpha1 "predominantly expressed by GABAergic non-serotonergic neurons and to a lesser
  extent by serotonergic neurons". (c) Results p. 15-16: subunits studied = alpha1,2,3, gamma2; "no evidence for the
  expression of the GABAAR alpha 4, 5 and delta subunits in the DRN"; beta, gamma1, gamma3, epsilon, pi "not
  investigated". (d) qPCR on DRN punches: Gabra1, Gabra2, Gabra3, Gabrg2 (tissue level). (e) No gamma2 knockout
  specificity control mentioned in Methods (alpha1/2/3 knockouts only). Next: rest of results (alpha1, alpha2,
  alpha3, gamma2 sections), discussion, figure legends.
- Step 3: read manuscript pp. 16-29 (results: alpha1, alpha2, alpha3, gamma2, CRH, stress; discussion up to the
  gamma2 section). Showed:
  - alpha1 on 5-HT neurons (row 25): a counted minority. Results name three alpha1 cell types, the first "a
    sub-population of TPH-immunopositive neurons which displayed GABAAR alpha1 subunit signal on their somata"
    (Fig. 3b1). Counts: ~21% of TPH cells rostral (46 of 220), ~7% midline (50 of 728), ~5% caudal (11 of 244);
    summed means 107 of 1192, about 9%. Authors: "alpha1-GABAARs are not widely expressed on serotonin neurons".
  - alpha2 and alpha3 on 5-HT neurons: clustered, mostly dendritic; alpha2 with ~45% of NL2 clusters on TPH profiles,
    alpha3 with ~27% (results; the discussion says 36% - an internal inconsistency in the manuscript, noted).
  - gamma2 (rows 27, 79): section heading "The GABAAR gamma2 subunit is enriched on non-serotonergic neurons". Highest
    on GAD67-GFP neurons, somatic and dendritic. AND the same paragraph puts gamma2 on 5-HT neurons: co-localisation
    of alpha1 and gamma2 on GAD67-GFP neurons "as well as on TPH-immunopositive profiles which co-localised with
    GABAAR alpha2 and alpha3 subunit signals (Fig. 8b, c)". So gamma2 is present on TPH profiles; "enriched rather
    than" is relative, not absence. This is the key finding for row 27.
  - alpha3 also on GAD67-GFP somata (Fig. 6c) - bears on raphe GABAergic rows (no alpha3 row exists there).
  - No histaminergic neurons, no primary afferents, no spinal cord anywhere so far (rows 55, 71).
  Next: write report sections for rows 27 and 25 now; then read discussion gamma2 section to end + figure legends +
  tables; then look at Fig. 8 page image.
- Step 4: read discussion pp. 29-33 (gamma2 section, stress sections). Showed: discussion states gamma2 "enriched on
  DRN non-serotonergic cells which co-expressed the GABAAR alpha1 and 3 subunits with noticeably lower levels of
  GABAAR gamma2 signal associated with GABAAR alpha2/3 subunit immunoreactivity on serotonergic neurons". Confirms
  gamma2 present on 5-HT neurons at a lower level (row 27), and that DRN GABAergic neurons co-express alpha1 and
  alpha3 with gamma2. Beta subunits appear only in a general passage on phosphorylation and endocytosis; no beta is
  named for any DRN cell. Report so far has header + row 27. Next: figure legends 3, 4, 6, 8 and Tables 1-3; then
  Fig. 8 page image; then write rows 25, 77, 79, 55, 71.
- Step 5: read legends of Figs 3, 4, 6, 8 and Tables 1-3 (pp. 42-50). Showed:
  - Fig. 8 legend, TPH side: "(b-c) a proportion of GABAAR gamma2 subunit immunopositive puncta co-localised with
    GABAAR alpha2 subunit and GABAAR alpha3 subunit clusters on TPH immunopositive profiles"; (b1),(c1): gamma2
    clusters "on the somatic and dendritic compartments, but enriched on the dendritic domains of TPH immunopositive
    and TPH immunonegative profiles"; (b3, c3): "minimal co-localisation" with alpha2/alpha3 clusters, "sparse".
    So: gamma2 IS on TPH profiles, somatic and dendritic, dendrite-enriched; its overlap with alpha2/alpha3 clusters is
    sparse. Results text ("widespread co-localisation ... as well as on TPH-immunopositive profiles") reads more
    strongly than the legend ("minimal", "sparse") - an internal tension to record.
  - Fig. 8a legend: "the majority of the GABAAR gamma2 subunit immunoreactivity in the DRN is contained on GABAAR
    alpha1 subunit GAD67-GFP-immunopositive neurons"; a1 calls them likely "local-circuit GABAergic interneurons".
  - Fig. 6c legend: sparse alpha3 clusters on alpha1-positive GAD67-GFP profiles.
  - Table 1: two gamma2 antibodies (guinea pig, Fritschy; rabbit, Synaptic Systems 224 003); specificity by
    published references and labelling pattern, no gene-deleted control. The guinea-pig gamma2 row's antigen cell
    reads "α 3N. amino acids 1-29", apparently a copy slip in the manuscript.
  Next: render PDF page with Fig. 8 to look at it; then write remaining report sections.
- Step 6: looked at PDF page 58 (Fig. 8) as an image, rendered to /tmp/corteen_fig/p58.png with pypdfium2. Showed:
  strong continuous gamma2 and alpha1 outline of the GAD67-GFP soma (a2-a4); gamma2 puncta scattered over TPH somata
  and dendrites in b1/c1, some overlapping alpha2/alpha3 puncta (arrowheads). Matches the legend.
- Step 7: searched the body text for other populations: no "histamin", "tuberomam", "spinal", "afferent",
  "presynap", "glutamat", "muscimol", "autorecept". "axon terminals" once (CRH). So nothing for rows 55 and 71.
- Step 8: read `docs/drafts/presynaptic_subunits_2026-12-28/report.md`: rows 25, 55, 71 WERE examined there (Gao
  1993 against alpha1 on rat 5-HT neurons; Zecharia 2012/Uygun 2016 for alpha1 on histaminergic; Paul 2012 for alpha1
  among four in afferent terminals). The record's "unexamined" is not accurate.
- Step 9: arithmetic on the reported mean counts: 46/220 = 20.9%, 50/728 = 6.9%, 11/244 = 4.5%; 107/1192 = 9.0%.
- Step 10: report complete: sections for rows 27, 25, 55, 71, 77, 79, other findings, second sources, table of
  earlier statements, limits, model. Model still Fable 5.2 at this step. Nothing else is owed by this pass; only the
  two files named in the brief were created (plus scratch images under /tmp).
