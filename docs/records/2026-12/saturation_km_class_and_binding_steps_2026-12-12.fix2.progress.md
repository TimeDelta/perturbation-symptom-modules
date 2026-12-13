# Progress log: second correction of `saturation_km_class_and_binding_steps_2026-12-12.md` (pass SAT-C)

12 December 2026, on Fable 5.2 (`claude-fable-5-2`). One blocking finding to apply: B1 of the second mechanical
check (`...mech2.md`, lines 37 onward), on where Borger et al. 2006 stands. The record is treated as append-only:
corrections go in as a dated addition, the earlier lines stay. No commit.

## Step 1 (start)

Read the finding, the record's lines on Borger (82, 98, 102-103, 118, 124, 145, 149, 155, 466, 476, 534) and
section 8. Next: re-read Borger's abstract and Kroll's passage in the saved copies; then look for a statement on
refereeing of Genome Informatics 17(1).

## Step 2: sources re-read

- Borger's abstract in the excerpts file (`SAT-C_pages/abstracts_and_search_excerpts_2026-12-12.txt`, line 5): the
  1.01 and 1.16 sentence is there as the record quotes it.
- Kroll, plain rendering (`SAT-C_text/65a1dbc2674b09b9.plain.txt`), line 78: "... the substrate-specific statistical
  models of Borger and colleagues [6], which resulted in an overall MSE = 1.02"; line 203: reference 6 is Borger et
  al. 2006. Line 16 describes Borger's model. So Kroll cites Borger; the finding is confirmed. 1.01 squared is 1.02.
- Next: the review status of Genome Informatics 17(1).

## Step 3: Genome Informatics 17(1), refereeing

Pages read with `experiments/read_public_page.py`, saved in `.../fable_queue_1212/SAT-C_fix2_pages/` with sidecars:

| File | Address | Result |
|---|---|---|
| `52bded21...html` | J-STAGE, contents of gi1990 17(1) (first try: robots file answered 502, transient; second try read) | 24 items; Borger at 80-87, doi 10.11234/gi1990.17.80; Preface, p. v, by De Lisi, Kanehisa, Heinrich; one abstract points to a page named IBSB2006 |
| `57353d83...html` | J-STAGE, Preface article page | authors each with affiliation "Program Committee"; no abstract; "Received: -", "Accepted: -" |
| `648ffaea...html` | J-STAGE, Borger article page | abstract matches the quotation; no received or accepted dates |
| `74636f6d...html` | J-STAGE, journal home | "Published by Japanese Society for Bioinformatics"; label "PEER REVIEWED" on the journal |
| `9234e6df...html` | J-STAGE, "About the journal" | the same label; publisher and subject areas only |
| `aad2fab1...html` | J-STAGE, all issues (shows volume 25) | preface abstract: the journal "has been publishing the accepted papers on" GIW and IBSB |
| `d6e8e946...txt` | Europe PMC core record, PMID 17503358 | abstract matches; publication types say nothing on review |
| `3a03a2d1...txt` | Crossref bibliographic search, 3 rows | the paper is not among them |
| `5cfe61ce...html`, `f65d525a...html`, `fdc497b3...html` | jsbi.org home, publications, GIW page | nothing on refereeing; the GIW page lists "vol.17-01 / -02" under GIW 2006 |

Not read: the Preface PDF and Borger's PDF on J-STAGE (the robots file disallows the `_pdf` addresses; refusal
respected, no other host tried). Three guessed jsbi.org addresses answered 404. One web search found no page on the
issue's review procedure.

Result: the publisher's description labels the series peer reviewed; the issue's own preface is unread. Read as
peer reviewed at the level of the series (programme committee; "accepted papers"), with the open point named and
the address given for the owner.

## Step 4: the record, changed

Nothing above line 570 was edited (checked by diff against a copy taken before the change:
`.../scratchpad/satc_record_before_fix2.md`). Appended **section 10**, a dated addition:

- 10.1 withdraws the sentence of section 8 (line 534) and gives, claim by claim, what is cited to Borger and its
  second source: the 1.16 is independently matched by Kroll's 1.17; the 1.01 rests on Borger alone.
- 10.2 records the review check and replaces both earlier phrases on Borger's status.
- 10.3 says how the 1.01 is read: one source, abstract only, 8 metabolites, a proxy; "8 to 10-fold" is two proxies
  and not a measured range; no number changes; the readings that used the range hold at either figure. It states
  what follows if the owner does not accept the publisher's label (1.01 not cited alone; stand-in stated as about
  8-fold on Kroll).
- 10.4 gives a corrected row for section 8 (with the doi) and names the two files section 9 did not list.

## Step 5: finding answered

B1 (second mechanical check): fixed in the record by section 10. Not done, with reason: the 1.01 was not paired with
an independent source or a derivation, because no source read measures a per-substrate model's residual and it
cannot be derived; the record presents it as a single-source proxy instead, which the finding allows.

Citations and quotations: none of the earlier ones changed. New in section 10: one quotation from Kroll (line 78),
one from the volume 25 preface abstract on J-STAGE, the label "PEER REVIEWED", "Program Committee", "Received: -",
"Accepted: -", "vol.17-01 / -02", three Europe PMC publication types, and Borger's doi. Each was checked by script
against the saved page it is cited from. These are owed a mechanical check on Opus like the rest.

No commit. Only the record and this log were written in the repository.
