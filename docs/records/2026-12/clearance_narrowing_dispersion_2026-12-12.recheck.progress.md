# Recheck progress log: clearance_narrowing_dispersion_2026-12-12

Model: Fable 5.2 (claude-fable-5-2), 12 December 2026. Task: verify the fix of B1-B3.

- Step 1: listing the record, check, mech and fix logs; next: read the record and the fix log.
- Step 2: read the record (all), the fix log (all), the check's B1-B3. Saved pages are Europe PMC JSON in the scratchpad DISP_pages folder. Next: print the abstracts of PMIDs 6747843, 3379592, 2328552, 2722116, 1602383, 36195337, 36732075, 19827100 from the saved copies and check each quotation of the changed passages by script.
- Step 3: read the saved abstracts (Europe PMC JSON) of PMIDs 6747843 (58d82a6c62bc186d.txt), 3379592 (3f07c4721480b6bb.txt), 2328552 (a0ed7c8009eb0613.txt), 2722116 (4d505b113e796c25.txt), 1602383 (17fc29e00199f866.txt), 36195337 (8aeb9da65a6a1dea.txt), 36732075 (5b4f8cbaa02e49a5.txt), 19827100 (9cdee12db3863221.txt), 6716274 (15e138f8dfd16b36.txt).
  - B1: the record's Keiding and Steiness and Smallwood passages say what the abstracts say; quotations present. Met.
  - B2: section 0 cell reads algebra; section 3 says what the PMID 36195337 sentence is about; section 4 introduces PMID 36732075 as about the series-compartment model. Met.
  - B3: section 6 reports four queries; Lalonde in section 4 with the caution; arithmetic 1.2^-0.50 = 0.913, 1.2^-1.04 = 0.827 checked by hand. Met on the abstract.
  - Noticed: the Gilmore 1992 abstract (PMID 1602383) reports a gender-related binding difference of one enantiomer before PubMed's truncation; the record calls the work "no test" on the age result alone. Also Europe PMC holds a DOI for Jones 1984 (10.1016/s0022-3565(25)21990-5) while section 8 notes only PubMed's absence for that row.
  - Next: script check of every quotation; PubMed connector for PMIDs 10702884, 10497145, 1602383; repeat the four queries.
- Step 4: script check of 19 quotations of the changed passages: all in the saved abstract named and in the record. Removed wordings ("same verdict", "one source states it", "Stated by a source as well", "No human measurement") no longer in the record.
- Step 5: PubMed connector, records of PMIDs 10702884, 10497145, 1602383, 6747843 read; the two connector-only quotations of section 6 hold. Queries 1 and 4 of the fix pass repeated: 2 records each, the PMIDs the record reports. Queries 2 and 3 not repeated.
- Step 6: wrote clearance_narrowing_dispersion_2026-12-12.recheck.md. Verdict: B1, B2, B3 met; nothing blocking. Three points not blocking (Gilmore's gender-related binding sentence; Jones row DOI in Europe PMC; an unmarked statement on PMID 10497145).
- Done. No stop condition met (model unchanged, no reply stopped). Nothing edited but the recheck file and this log.
