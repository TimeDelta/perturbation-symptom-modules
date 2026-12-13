# Second recheck of `saturation_km_class_and_binding_steps_2026-12-12.md` (pass SAT-C): finding B1

12 December 2026, on Fable 5.2 (`claude-fable-5-2`). One finding to verify: B1 of the second mechanical check
(`...mech2.md`), on where Borger et al. 2006 stands, as answered by section 10 of the record (lines 571-667) and the
log `...fix2.progress.md`. Log of this recheck: `...recheck2.progress.md`. Only this report and its log were written.

**Result: B1 is met. Nothing is blocking.** Four points are left that do not block; they are at the end.

## 1. What was checked

| Part of the finding | What the record now holds | Checked how | Result |
|---|---|---|---|
| The earlier lines stay; correction by dated addition | Section 10, dated 12 December 2026, after line 570 | Lines 1-570 compared with the copy taken before the fix (`scratchpad/satc_record_before_fix2.md`): no difference | met |
| Correct line 534 ("each claim ... is also carried by Kroll et al. 2021") | 10.1 withdraws the sentence; 10.4 gives a replacing row for section 8 | Kroll's plain rendering, line 78: "the substrate-specific statistical models of Borger and colleagues [6], which resulted in an overall MSE = 1.02"; line 203: reference 6 is Borger et al. 2006. So Kroll cites Borger and is not a second source for the 1.01 | met |
| Which claims rest on Borger alone | 10.1's table: the 1.16 has an independent match (Kroll's naive mean, squared error 1.38, root 1.17); the 1.01 has none; the description of Borger's model needs none | Kroll line 57 ("MSE = 1.38 and R2 = 0"); sqrt(1.38) = 1.17; 1.01 squared = 1.02; Borger's sentence on J-STAGE's article page and Europe PMC's record, word for word | met |
| The two lines on Borger's status disagree | 10.2 replaces both phrases by one paragraph | read | met |
| Check Genome Informatics 17(1) for refereeing (front matter, publisher's description) and record it | 10.2: publisher's description read; the issue's Preface listed but its text not read | Saved pages in `fable_queue_1212/SAT-C_fix2_pages/` (11, each with sidecar): "PEER REVIEWED" beside the title on the journal home and the About page; "Published by Japanese Society for Bioinformatics"; the volume 25 preface abstract as quoted; Preface, p. v, three authors each "Program Committee"; "Received: -", "Accepted: -"; pages 80-87 and doi 10.11234/gi1990.17.80; the IBSB2006 address in one abstract; "vol.17-01 / -02" under GIW 2006. Every one is in the page it is cited from. The Preface PDF requested again in this recheck: refused by the robots file, as the fix says | met, with the limit the record states |
| If undetermined: pair the 1.01, or present it as resting on such a work and not as one end of a measured range | 10.3: "two proxies, not the ends of a measured interval"; one source, abstract only, 8 metabolites; the places that say "8 to 10-fold" or "0.89 to 1.01" are named and re-read; a fallback is stated if the owner does not take the publisher's label | Lines 28, 102-103, 118, 124, 145, 155, 197, 466, 476 read against 10.3; 0.89/0.70 = 1.27 and 1.01/0.70 = 1.44, as "1.3 times" and "1.4 times" | met |

## 2. Does the reading of Borger's status hold

The record reads Borger et al. 2006 as peer reviewed "at the level of the series, by the publisher's description".
I take that reading as sound under the standing rule, for these reasons and with this limit:

- The rule for a work of undetermined review applies when "a check of the volume's front matter and the publisher's
  description does not settle it". Here the publisher's description does state it: the society's own journal page
  on J-STAGE carries the label, on two pages.
- The series publishes "the accepted papers" of two meetings, and the issue's preface is signed by a programme
  committee; a conference paper with programme-committee review counts as peer reviewed under the rule on preprints.
- The limit: the label is on the journal as J-STAGE shows it today, not on the 2006 issue, and the issue's own
  statement (the Preface) is unread because the robots file closes its PDF. The record says this in words, gives
  the address for the owner (https://doi.org/10.11234/gi1990.17.v) and says what changes if the owner does not
  accept the label. One search in this recheck found no further statement.

The outcome does not turn on this reading: 10.3 already presents the 1.01 the way the finding asks for a work of
undetermined review (a single-source proxy, not one end of a measured range), and no number or reading in sections
3 to 5 depends on it. So the finding is met on either reading of the status.

The log's answer that the 1.01 could not be paired also holds: Kroll measures no per-substrate model, ENKIE's
residual is in the unread Table S1, and the figure is an empirical residual that cannot be derived.

## 3. Points that do not block

1. **A question for the owner's sheet.** Whether the publisher's journal-level label on J-STAGE settles the review
   status of a 2006 conference issue, or whether the owner wants the Preface (address above) opened first. The
   record states the fallback; the sheet should carry the question.
2. **A small slip in 10.2.** Europe PMC's record lists four publication types; the record names three and omits
   "Research Support, Non-U.S. Gov't". Nothing rests on it. To be corrected by a dated line when the record is next
   added to.
3. **The saved pages are in the scratchpad**, which can be cleared. The 11 pages of `SAT-C_fix2_pages/` are the
   provenance of the status reading; the session should move them with the record's other saved pages before the
   record is filed on main.
4. **The worktree's copy of section 10 differs from the snapshot commit** (`fdbb9c20` holds an earlier form of 10.2
   that inferred the issue was IBSB's; the working copy corrects that to "not stated on the pages read", which is
   what the pages show). The working copy is the one checked here and the one to commit. The new quotations of
   section 10 are owed the mechanical check on Opus, as the fix log says; this recheck found each in its page.

## 4. Sources read in this recheck

- The record, lines 24-32, 98-120, 143-147, 195-199, 464-478, 528-570, 571-667; `...fix2.progress.md`.
- Kroll et al. 2021, plain rendering `SAT-C_text/65a1dbc2674b09b9.plain.txt`, lines 16, 57, 78, 203.
- The 11 saved pages of `SAT-C_fix2_pages/` (J-STAGE: issue contents, Preface page, Borger's page, journal home,
  About, all issues; Europe PMC record; Crossref search; three jsbi.org pages).
- J-STAGE, the Preface's PDF address: not read, refused by the robots file (requested 12 December 2026, 20:00 UTC).
- One web search; it returned J-STAGE's contents page for the issue and ISCB's listing of GIW 2006, with nothing on
  the review procedure.
