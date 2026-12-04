# Progress log: the owner's uploaded paper of 4 December 2026

Pass on Fable 5.2 (claude-fable-5-2), worktree from `main` at 850da4c. Report: `owner_upload_paper_2026-12-04.md`.
The PDF is the owner's upload (`1ea60478-239061317.pdf`, 18 pages, Adobe Acrobat 9.0 Paper Capture, created
1 November 2012, 1,678,994 bytes); it is not copied into the repository.

## Log

1. 4 December 2026. Started. `pdfinfo` read: 18 pages, no title or author metadata. Next: read the text layer of
   pages 1-2 to identify the paper.
2. Upload SHA-256 77f1568946ac18cf9a01bb1b57660a4152541ef2973a4b9be5e3ac4a4e56ae8c. Text layer extracted with
   `pdftotext -layout` to the session scratchpad (not the repository); pages 1, 5, 17 and 18 of the PDF (journal
   pp. 203, 207, 219, 220) rendered at 200 dpi and read as images. **Identified from the page-1 image:** Jaap van
   Harten, "Clinical Pharmacokinetics of Selective Serotonin Reuptake Inhibitors", Clin. Pharmacokinet. 24 (3):
   203-220, 1993, Adis, section "Drug Disposition"; author at Solvay Duphar BV, Weesp (fluvoxamine's maker). A review.
3. Repository search (`grep -rIi "harten"`, title, PMID 8384945, over docs, configs, experiments): one place only,
   `docs/item37_rulings_draft_2026-11-13.md` line 1428, ruling C9 of item 37 ("Preskorn's sentence does not name a
   carrier for sertraline or paroxetine"), which names van Harten 1993 as where Preskorn's paragraph "probably comes
   from", read then from its abstract. Not in `docs/references.bib`, `docs/open_decisions.md` or
   `docs/exploration_queue.md`. Row 9.123's "still wanted" paper is Maurer et al. 2005, not this one.
4. **Key finding, p. 207 (read on the page image), section 2.2 Protein Binding:** "Sertraline (Ronfeld et al. 1988)
   binds avidly to albumin and α1-acid glycoprotein; levels of the latter protein are increased in depression (Kremer
   et al. 1988)." The reference (p. 219, image): "Ronfeld RA, Shaw GL, Tremaine LM. Distribution and pharmacokinetics
   of the selective 5-HT uptake blocker sertraline in man, rat and dog. Psychopharmacology 96 (Suppl.): 269, 1988" -
   the one-page conference abstract C9 already lists as "next to request". Table III (p. 207, image): PB (%)
   fluvoxamine 77 (Benfield & Ward 1986), fluoxetine 95 (Aronoff et al. 1984), paroxetine 95 (Kaye et al. 1989),
   sertraline 99 (Ronfeld et al. 1988), citalopram 50 (Milne & Goa 1991). No carrier named for paroxetine.
   Next: read the rest of C9, rulings 23 and A1 in the draft, rows 9.123 and 1.2; then sections 4.3-4.4 and 6 of the
   paper; then PubMed and Europe PMC for the bib fields.
