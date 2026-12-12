# Fix pass on `saturation_km_class_and_binding_steps_2026-12-12.md`: progress log

12 December 2026. Research, on Fable 5.2 (`claude-fable-5-2`). Applies the blocking findings of the mechanical check
(`...mech.md`, B1 and B2) and of the substance check (`...check.md`, B1 to B4) to the record. Edits only the record
(and its own table and scripts' outputs if a number changes). No commit.

## Step 1. Read the record (488 lines), the two checks in full. Next: re-read the code and the saved sources involved.

## Step 2. Code re-read (read-only, this worktree, 12 December 2026)

- `mechanistic_pathway_learning/graph/cofactor_edges.py`, docstring lines 1-21 and the carrier list at lines 48-62:
  carriers "are not currency"; `cosubstrate_of` carries the listed carriers (biopterins, quinones, cytochromes,
  thioredoxins, ferredoxins, ascorbate, lipoamide, ACP, B6, folates) and members of a recurring substrate-product pair
  (PAPS and PAP, 2-oxoglutarate and glutamate in transaminations, aminoacyl-tRNA and tRNA); the pair clause skips
  currency metabolites (lines 124-129). Mechanical B1 confirmed.
- `tag_currency_metabolites.py` lines 1-8 and 50-51: ATP, NAD, NADH, NADP, NADPH are on the currency name list.
  `linear_response_encoder.py` lines 38-40: currency metabolites "receive the response but do not pass it on".
- `build_physiology_graph.py` line 220: `product_opposes` is "linearised mass action". Lines 313-316:
  `g_alpha_regulates_effector` is signed, +1 Gs and -1 Gi/o, into a transmembrane adenylyl cyclase.
- `drug_entry_nodes.py` lines 13-22 and 80-82: `sequesters` carrier -> compound at -1; `clears` enzyme -> compound
  at -1 ("more enzyme, less" compound).
- `redox_pools.py` lines 24-28: `redox_capacity` +1 from the pool node to the reactions that use it for oxidant
  handling.
- `docs/open_decisions.md` line 201, 9.81 notes (2) and (3), and line 277, 9.167: re-read. Note (2)'s map is for a rate
  rising in its ligand. Note (3)'s candidates: `substrate_of`, `cofactor_of`, metabolite `activates` and `inhibits`,
  transport reactions.

## Step 3. Sources re-read (saved copies of the pass, `SAT-C_text/`)

- Kroll et al. 2021 (`65a1dbc2...plain.txt`): line 82, MRPE 4.1 and the "mean relative deviation of 3.4-fold" are one
  metric, a mean fold deviation; line 51, the full model's MSE 0.65; lines 31, 38, 52, the substrate-only models are
  gradient boosting on fingerprints of the substrate's structure (MSE 0.83 predefined, 0.80 task-specific); line 78,
  Borger's "substrate-specific statistical models ... overall MSE = 1.02". Substance B1 and B2 confirmed.
- Park et al. 2016 (`PMC4912430.plain.txt`, line 55): "inhibitor concentrations tended to be near or below K_i".
- ENKIE (`cc6053a1...plain.txt`, lines 20, 27, 29): the standard deviations per level are in Supplementary Table S1,
  not in the main text.
- Borger 2006: abstract only, in the excerpts file, as before.

## Step 4. Routes tried for the two measurements the check names (none served; nothing rests on them)

Pages folder of this fix: `.../scratchpad/fable_queue_1212/SAT-C_fix_pages/` (nothing was saved; all three unread).

- Kroll's repository listing, `api.github.com/repos/AlexanderKroll/KM_prediction/git/trees/master?recursive=1`,
  19:23:02 UTC: HTTP 403, a 736-byte JSON answer. The same answer came from `github.com/AlexanderKroll/KM_prediction/
  tree/master/data` at 19:23:11 UTC, so it reads as this machine's proxy closing the host, not as the site's own
  reply (inferred). Not read. The median's own residual stays unmeasured.
- ENKIE's article page at the publisher, `academic.oup.com/bioinformatics/article/40/11/btae652/7848329`, 19:23:13
  UTC: HTTP 403 (a refusal; respected). Supplementary Table S1 stays unread.
- Europe PMC `PMC11588206/supplementaryFiles`, about 19:23 UTC: no answer within 100 seconds (a timeout; transient, on
  the retry list). The pass already held this archive (a figure and a LaTeX auxiliary file, no tables).

## Step 5. Arithmetic and derivations for the fixes (scratch, not saved as a script beside the record)

- Floor on the root-squared scale (inferred): 0.81 x log10 3.4 / log10 4.1 = 0.70, 5.0-fold.
- Table 3.3 by the record's own formula (logit shift of sigma ln 10): sigma 0.70 gives, for true e 0.05, 0.2, 0.5,
  0.8, 0.95: 0.010 to 0.21; 0.05 to 0.56; 0.17 to 0.83; 0.44 to 0.95; 0.79 to 0.99. Sigma 1.01: 0.005 to 0.35; 0.02
  to 0.72; 0.09 to 0.91; 0.28 to 0.98; 0.65 to 0.995. Wrong side of 0.5 at sigma 1.01: 10% (e 0.05 or 0.95), 28%
  (0.2 or 0.8); at 0.89 the record's 7% and 25% hold.
- Tightness of a sourced single value against a per-substrate stand-in: 0.89 / 0.70 = 1.3; 1.01 / 0.70 = 1.4.
- Falling form: v proportional to Ki / (Ki + I), I = I0 (1 + x), e = Ki / (Ki + I0): v / v0 = 1 / (1 + (1 - e) x), so
  g(x) = -(1 - e) x / (1 + (1 - e) x). Checked against the direct ratio over 10,000 random draws: largest difference
  5e-15.
- Reversible Michaelis-Menten step v = (Vf S/Ks - Vr P/Kp) / (1 + S/Ks + P/Kp): d ln v / d ln P = -r / (1 - r) -
  (P/Kp) / (1 + S/Ks + P/Kp), r = (Vr P/Kp) / (Vf S/Ks). Checked by finite differences over 10,000 draws away from
  r = 1: largest relative difference 3e-10.

Next: edit the record, one anchored replacement at a time.

## Step 6. The record edited (anchored replacements; a copy of the record as it stood is in `.../scratchpad/fable_queue_1212/SAT-C_fix_tools/record_before_fix.md`, the script beside it)

Changes, by finding:

- **Mechanical B1 (fixed).** 4.2 row `cosubstrate_of`: now the code's carriers (name list and recurring-pair clause),
  "Not ATP or NAD+". Its saturation reading is withdrawn: no source read measures S0/K for these carriers, so e is not
  settled. 5.1 row ATP, NAD+: cites `tag_currency_metabolites.py` and the encoder's docstring. 3.4: a paragraph after
  the table says the ATP/NAD+ row has no edge to land on; short answer 3 says the same.
- **Mechanical B2 and substance B4 (fixed).** Short answer 4 rewritten in five groups that follow the 4.2 table:
  `g_alpha_regulates_effector`, `redox_capacity` and `product_opposes` are with the one-step relations;
  `oxidatively_modifies`, `changes_redox_pool`, `produces_oxidant` under no binding; protein-protein `binds` named;
  the ligand edge split (receptor one step, channel series). Readings of 4.2: "five additions" is now seven
  (`cosubstrate_of`, `redox_capacity`, the receptor ligand edge, `g_alpha_regulates_effector`, `sequesters`, `clears`,
  `product_opposes`), with "the code has since gained" replaced by "that note (3) does not name" (I did not check
  when each relation entered the code).
- **Substance B1 (fixed in wording; the direct figure still unread).** 3.2: a sentence on the two metrics; the
  repeat-measurement row gives 3.4 as a mean fold deviation against 4.1, and about 0.70 (5-fold) on the root-squared
  scale as inferred; the full model's row adds 4.1; the reading "No class comes close" is replaced by "The best
  published predictor is close to the measurement floor"; "1.7 times" is now "1.3 to 1.4 times". 3.3: the 0.53 row
  replaced by a 0.70 row. Short answer 1 and question 4 rewritten. Section 6 item 1 says Table S1 holds the direct
  figure and that the publisher refused the reader.
- **Substance B2 (fixed in wording; the median's residual still unmeasured).** 3.2: the substrate row is labelled as
  a structure model and a proxy; Borger's row carries its status (abstract only, review not determined, Kroll's 1.02
  repeats it); a new row for the plain median says not measured, 8 to 10-fold if bracketed. 3.3: a 1.01 row added;
  7 to 10% and 25 to 28%; 8 to 10-fold. 3.5 (A), short answers 1 and 2, question 1 changed to match. Section 6 item 10
  and question 9 name Kroll's repository as the route.
- **Substance B3 (fixed).** 4.1 gains D4 (falling form, with the competitive case) and D5 (reversible step), both
  derived and marked as such. 4.2 gains a "Form of the map" column on all 26 rows. Metabolite `inhibits`: gain
  -(1 - e), magnitude 0.5 or below (4.2 and the 3.4 row, where "about 0.5 or above" was read as the gain).
  `sequesters`: falling in the carrier. `clears`: class cell says the constant sits on the target; no edge map.
  `product_opposes`: class cell limited to the binding term, need cell says no source was read. A new reading, "One
  step does not settle the map". Question 5 split into (i) to (vi): `inhibits` and `sequesters` offered for the
  falling form, `clears` and `product_opposes` for no edge map, `g_alpha_regulates_effector` left linear until a
  constant is sourced.
- Header: a dated line naming the correction. Section 9: the checks and this log listed.
- Over-long lines rewrapped at 118 with a check that no word changed.

Citations and quotations: two quotations added, both from Kroll's saved text line 78 ("substrate-specific statistical
models", "an overall MSE = 1.02"); each is word for word there (checked by eye against step 3's print). No quotation
removed or reworded, no work added or dropped. Code citations changed: `tag_currency_metabolites.py`, the encoder's
docstring and `build_physiology_graph.py` are now cited where the findings asked.

## Step 7. Answered here, not fixed in the record

- **ENKIE Table S1 and the leave-one-out median (B1, B2).** Both checks' preferred fix is to read or measure the
  direct figure. Neither route was open from this machine (step 4), and the median is a measurement on a third
  party's tables, which is engineering and outside "edit only the record". The record now states the supported
  range and marks both as not settled; question 9 asks the owner for the routes.
- **Whether 3.4's saturation reading still applies to `cosubstrate_of` (left to the substance check by the mechanical
  round).** Answered in the record: it does not transfer; not settled.
- **The inferred 0.70.** It assumes the two error distributions have one shape, and Kroll's models were trained on
  geometric means while the 3.4 compares single values with them. The record says "inferred" at each use and gives
  the measured pair (3.4 against 4.1) first.
- **`g_alpha_regulates_effector` at sign -1.** Whether an inhibitory subunit takes the falling form was neither read
  nor derived; the row and question 5 (iv) say so.
- **Non-blocking findings** (substance N1 to N14, mechanical N1 to N10) were not in this brief and are not applied,
  except that the 3.4 inhibitor row and the `cosubstrate_of` row are touched by the blocking ones. They stay owed:
  among them `driving_force`'s direction (mechanical N1), "part (c)" (N2), Lagrange (N3), "near the floor" (N4), the
  Dourado, central-carbon and Kapoor wordings (substance N1 to N3, N7), and Borger's review status (N9), which
  matters more now that the 10-fold end of the range rests on it alone; the record says so on Borger's row.
- The scripts and their saved outputs beside the record were not edited. The 0.70 and 1.01 rows of 3.3 are therefore
  not in `_e_error.txt`; the record says so under the table, and the numbers are in step 5 above.

No commit. Model throughout: Fable 5.2; no fallback and no stopped reply.
