import sys
p = "A_mar11311.md"
t = open(p).read()
R = []
def r(old, new):
    assert t.count(old) == 1, (t.count(old), old[:70])
    R.append((old, new))

r("""the same day on the same model after verification round 1 (the corrections are listed at the end). These are""",
  """the same day on the same model after verification rounds 1 and 2 (the corrections are listed at the end). These are""")
r("""`A_mar11311_fix1_pages/`. The file as it stood before correction is `A_mar11311.before_fix_round1.md`.""",
  """`A_mar11311_fix1_pages/` and `A_mar11311_fix2_pages/`. The file as it stood before each correction round is
`A_mar11311.before_fix_round1.md` and `A_mar11311.before_fix_round2.md`.""")
r("""**The owner's words this pass works under**, quoted from the brief (chat answers of 8 December 2026 to the question
sheet, not yet in any row; `origin/main` is at `df43906c`):

- "1 group 1 and the changed reactions only"
- "2 have Fable answer the cyclase questions"
- "3 accept suggestions", then, asked to choose, "Yes, option (i)"
- "4 confirm"
- "5-36 ask Fable"
- on whether Fable's answers are recorded directly or come back first: "Back to me first (Recommended)"

The brief gives the session's reading of "Yes, option (i)" as: MAR11311 takes no genes, as in v2.0.1 (the record's
proposed row 1); the four pores of item 37a carry the 13 CaV and ORAI genes; Q-B (No. 9) falls away and the rebuild
does not stop on MAR11311. That reading is the session's, shown to the owner under the pushing rule; this pass takes
it as given.""",
  """**The owner's words this pass works under**, as the brief gives them (chat answers of 8 December 2026 to the question
sheet):

- "1 group 1 and the changed reactions only"
- "2 have Fable answer the cyclase questions"
- "3 accept suggestions", then, asked to choose, "Yes, option (i)"
- "4 confirm"
- "5-36 ask Fable"
- on whether Fable's answers are recorded directly or come back first: "Back to me first (Recommended)"

**Where they are recorded.** When this file was first written they were in no row. Since commit `e3eec057` (17:16:13
UTC, 8 December 2026, "Record the owner's answers to Nos. 1 to 4 of the 8 December question sheet") row 9.151 of
`docs/open_decisions.md` holds the answers to Nos. 1 to 4. Read by this round on `origin/main` at `a317d31f` (the
file is the same there as at `cb96c447`, the hash the verification read; the one commit between touches `CLAUDE.md`
only). The sheet itself is filed as `docs/records/2026-12/owner_question_sheet_2026-12-08.md`. The row, on these
questions:

- "**MAR11311 takes no genes, as in v2.0.1** (Q-A of `docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md`,
  option (i), sheet No. 3: the owner, "accept suggestions", then, asked whether that is option (i), "Yes, option
  (i)"): its gene rule is corrected to empty in the corrections table (the record's proposed row 1), the four pores
  of the 6 December list (item 37a) carrying the 13 CaV and ORAI genes, on the reading the owner confirmed (sheet
  No. 4, "confirm"): "that the pores are the project's representation of these channels and upstream's flux-balance
  union is not". Q-B, the reaction's direction, falls away, and the rebuild does not stop on MAR11311."
- An owner quotation the brief does not have, on exactly Nos. 5 to 9. The rebuild "still waits for the rulings on the
  label question, beta-alanine and the merged calcium-store steps M1 to M4 (sheet Nos. 10 to 12 and 24 to 27), under
  the 7 December words "my rulings", and not for those on MAR11311's remaining questions (Nos. 5 to 9) (the owner,
  asked: "Yes, as you read it")."
- "The two records' other questions (sheet Nos. 5 to 36) and the cyclase record's (9.97) go to a Fable pass, whose
  answers come back to the owner before anything is recorded (the owner: "5-36 ask Fable"; asked whether Fable's
  answers are recorded directly: "Back to me first")."

So the reading of "Yes, option (i)" (MAR11311 takes no genes; the four pores carry the 13 CaV and ORAI genes; Q-B
falls away; the rebuild does not stop on MAR11311) is no longer only the session's in the brief: it is the recorded
row. The owner's own words in it are the quotations ("accept suggestions", "Yes, option (i)", "confirm", "Yes, as you
read it"); "the rebuild does not stop on MAR11311" is the row's wording, and the record's, not the owner's. The row
does not say the owner's "confirm" answers No. 5, and it records no ruling on any of Nos. 5 to 9.""")
r("""rebuild. Statements about code are about the worktree `land-partD-1208` at `df43906c`. Statements about Human-GEM are""",
  """rebuild. Statements about code are about the worktree `land-partD-1208`, read at `df43906c` and now at `a317d31f`;
no code this file cites changed between the two (outside `docs/`, `configs/` and `CLAUDE.md` only
`experiments/generate_docs_index.py` did). Statements about Human-GEM are""")
r("""refused the reader with HTTP 403 (17:15 UTC, 8 December 2026); the refusal is respected.""",
  """refused the reader with HTTP 403 twice on 8 December 2026: in correction round 1, between 17:14:48 UTC (the saved time of the DOI request) and 17:16:46 UTC (that round's log line), with no record saved; and at 18:08:28 UTC in round 2, one request of the same address made to hold a record (the reader's output is saved as `A_mar11311_fix2_pages/sciencedirect_S0014483596901864_reader_output.txt`: no robots file served, "the site answered with a refusal or a check that the visitor is human (HTTP 403)"). The refusal is respected.""")
r("""and its ScienceDirect page was not requested after that host refused the other article.""",
  """and its ScienceDirect page was not requested in either round after that host refused the other article.""")
r("""No page read carried text addressed to an AI assistant. One site refused: `www.sciencedirect.com` answered HTTP 403
(a refusal or a check on the visitor) to the one article page requested in the correction round, and was not asked
again or read another way.""",
  """No page read carried text addressed to an AI assistant. One site refused: `www.sciencedirect.com` answered HTTP 403
(a refusal or a check on the visitor) to the one article page requested in correction round 1. Round 2 asked for the
same address once more, only so that the refusal has a saved record (round 1 kept none), and got the same 403; the
page was not read another way.""")
r("""It does not carry the owner's "4 confirm", the answer to the reading option (i) rests on; whether to add it is for the session and the owner, and this pass edits nothing |""",
  """The cell names 9.151 and does not itself quote the owner's answer to No. 4, the reading option (i) rests on. Row 9.151 on `origin/main` (`a317d31f`) now holds that answer ("on the reading the owner confirmed (sheet No. 4, "confirm")"), so the cell reaches it through the row it names. Whether the cell should also quote it is for the session; this pass edits nothing |""")
r("""577-588); the cobra path sets `gene_reaction_rule` to the empty string (line 726). No row in the table on `origin/main`
  (`df43906c`) empties a rule:""",
  """577-588); the cobra path sets `gene_reaction_rule` to the empty string (line 726). No row in the table on `origin/main`
  (`a317d31f`; the same at `df43906c`, where it was first read) is for MAR11311 or empties a rule:""")
r("""(ENSG00000165125), are on no pore: on that build each is a gene node with regulatory edges only. Under option (i)""",
  """(ENSG00000165125), are on no pore: on that build each is a gene node with no catalysis edge (`GENE:TRPV5`: 11
  `activates`, 6 `inhibits`, 2 `binds`; `GENE:TRPV6`: 14 `activates`, 9 `inhibits`, 6 `regulates_transcription_of`, 2
  `binds`). Under option (i)""")
r("""No. 4 is "4 confirm". The owner sent No. 5 to Fable ("5-36 ask Fable") and has not said that "4 confirm"
answers it too,""",
  """No. 4 is "4 confirm". The owner sent No. 5 to Fable ("5-36 ask Fable") and has not said that "4 confirm"
answers it too (row 9.151, which now records "confirm" for No. 4, does not say so either),""")
r("""fails. This is still live under option (i): it is the one question of the five that the owner's answers do not
settle.""",
  """fails. This is still live under option (i): it is the one question of the five that the owner's answers do not
settle. It does not hold the rebuild either way: by row 9.151 the rebuild waits "not for those on MAR11311's
remaining questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")".""")
r("""4. The record's option (i) says of its effect "the rebuild does not stop on it", and the session's reading of the
   owner's "Yes, option (i)" (given in the brief, and the session's words, not the owner's) includes that the rebuild
   does not stop on MAR11311. Keeping adds no step.""",
  """4. Keeping adds no step, and neither answer holds the rebuild. Row 9.151 on `origin/main` (`a317d31f`) now records
   the reading of the owner's "accept suggestions" and "Yes, option (i)": "Q-B, the reaction's direction, falls away,
   and the rebuild does not stop on MAR11311". It also says the rebuild waits "not for those on MAR11311's remaining
   questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")". "Does not stop on" is the row's wording and
   the record's (Q-A option (i): "the rebuild does not stop on it"), not the owner's; the owner's words are the three
   quotations.""")
r("""node would have genes and the question would not arise). The owner's answers to Nos. 1, 2 and 4 do not touch it.""",
  """node would have genes and the question would not arise). The owner's answers to Nos. 1, 2 and 4 do not touch it.
By row 9.151 the rebuild does not wait for this ruling (the owner, asked: "Yes, as you read it"), so keep or remove
stays open without holding the rebuild; a "remove" ruled after the rebuild would be a change to the built graph by
the mechanism of No. 7.""")
r("""`docs/open_decisions.md` on `origin/main` at `df43906c` does not hold them (searched), and the Golgi pair record
  calls "one merged reaction node per shared step" "the session's reading of those words".""",
  """`docs/open_decisions.md` on `origin/main` at `a317d31f` does not hold them (searched again in round 2: 0 hits for
  "one node based on the two sources"; the same at `df43906c`), and the Golgi pair record calls "One merged reaction
  node per shared step", with the merge curated by P2, "the session's reading of those words".""")
r("""| Minor, Nos. 5 and 8: TRPV5 and TRPV6 | v2.1.1's 15-id rule; the scratch graph, where `GENE:TRPV5` and `GENE:TRPV6` carry regulatory edges only;""",
  """| Minor, Nos. 5 and 8: TRPV5 and TRPV6 | v2.1.1's 15-id rule; the scratch graph, where `GENE:TRPV5` and `GENE:TRPV6` carry no catalysis edge (round 1 wrote "regulatory edges only"; they also carry `binds` edges, corrected in round 2);""")
r("""note on refusals is no longer "no site refused". The bibliography drafts in `A_mar11311.bib` are unchanged; the
note of `jilka1977effect` calls it a "second, independent source" beside Zeng, which holds for the qualitative
statement only, and the session should narrow that wording when it files the entry.""",
  """note on refusals is no longer "no site refused". Round 1 left the bibliography drafts in `A_mar11311.bib` unchanged
and left the narrowing of the `jilka1977effect` note to the session; round 2 corrected the drafts (below).""")
for o, n in R:
    t = t.replace(o, n)
t = t.rstrip("\n") + "\n" + open("A_fix2_append.txt").read()
open(p, "w").write(t)
print("ok", len(R))
