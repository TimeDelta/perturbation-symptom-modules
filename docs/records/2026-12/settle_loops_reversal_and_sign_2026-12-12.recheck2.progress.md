# Progress log: second recheck of settle_loops_reversal_and_sign_2026-12-12.md (12 December 2026)

Model: Fable 5.2 (named in the system prompt). Task: verify the fix to finding 1 (Kersante / Savtchenko shared authors).

- Step 1: log started; next, list the files beside the record and read the fix log and the additions.
- Step 2: read the fix log (`.fix2.progress.md`), the first verification's "Still blocking" section, and the record's
  lines 620-700, 1086-1115, 1180-1261. Four additions headed "Addition, 12 December 2026 (verification of the fix)"
  are at lines 681-690 (4.3 (c)), 1105-1110 (question 3), 1234-1238 (section 8), 1255-1261 (section 9).
- Step 3: append-only check. `git diff --numstat` on the record against the worktree's HEAD: 29 added, 0 removed;
  no `-` line in the diff. The record now has 1,261 lines.
- Step 4: author lists re-read through the PubMed connector (`get_article_metadata`), 12 December 2026.
  PMID 23381899 (Kersante 2013): Kersante, Rowley, Pavlov I, Gutierrez-Mecinas, Semyanov, Reul, Walker MC, Linthorst.
  PMID 25798861 (Savtchenko 2015): Savtchenko, Megalogeni, Rusakov, Walker MC, Pavlov I. Saved XML
  `scratchpad/fable_queue_1212/SETTLE-LOOPS_pages/1f8c1b8867f70933.txt`: surnames Savtchenko, Megalogeni, Rusakov,
  Walker, Pavlov. Pavlov and Walker on both: the finding's premise holds.
- Step 5: conditions re-read. Kersante abstract: "sustained neuronal activation by K(+)-induced depolarization ...
  significantly potentiated by sole blockade of GAT-3" (evoked, in vivo); it also reports GAT-3 uptake "during
  simultaneous blockade of GAT-1 by NNC-711" in vivo. Savtchenko XML: "The same concentration of SNAP5114 applied
  following inhibition of the GAT-1 transporter resulted in a rapid significant ... increase in the inward current,
  indicating that GAT-3-mediated GABA uptake regulates [GABA]e around pyramidal cells in the absence of GAT-1
  activity" (slices, GAT-1 blocked). The additions' conditions are right.
- Step 6: the independence statements the additions make or leave standing, checked on PubMed author lists.
  PMID 11306616 (Wu, Wang, Richerson), 18054861 (Wu, Wang, Diez-Sampedro, Richerson), 12966170 (Richerson, Wu),
  19777062 (Heja, Barabas, Nyitrai, Kekesi, Lasztoczi, Toke, Tarkanyi, Madsen, Schousboe, Dobolyi, Palkovits,
  Kardos), 22420899 (Heja, Nyitrai, Kekesi, Dobolyi, Szabo, Fiath, Ulbert, Pal-Szenthe, Palkovits, Kardos). No
  author of works 15-17 or 31-32 is on work 18 or work 33. So "independent of works 31 and 32 and of works 15 to 17"
  holds, and lines 628 and 1199 (work 18 against works 15-17) stand; the fix log's answer holds.
- Step 7: searched the record for other statements of the same count (`grep` for "laborator", "by two", "GAT-3"):
  only lines 664, 1101 and 1224, each now followed by its addition. None elsewhere (section 0, V1/V2, 6.5 originals).
- Step 8: report written, `settle_loops_reversal_and_sign_2026-12-12.recheck2.md`. Nothing blocking. No reply was
  stopped by a classifier; the model did not change. Nothing else edited, no commit. Finished.
