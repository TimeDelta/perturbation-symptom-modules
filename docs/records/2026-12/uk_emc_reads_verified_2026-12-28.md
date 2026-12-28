# The ten unread UK SmPCs of decision 9.176, read live and verified, 28 December 2026

Decision 9.176 had carried "ten compounds' UK SmPCs, unread" since 14 December 2026, when the MHRA's programmatic
service answered HTTP 503 at every try. All ten are now answered.

## 1. How the reading was divided, and why this session re-read everything

Another of the owner's sessions found and read the 42 products, on Opus, from **stored copies** dated between 2
October and 28 December 2026 rather than live fetches, and wrote nothing to the repository. He asked for the reads to
be put in ("send to a code session to put in the repository please", 28 December 2026, 14:12Z).

This session did not take those reads on trust, for one reason that had to be settled first and one that is standing
practice.

**The refusal had to be checked.** The ten rows this replaces each said "eMC (medicines.org.uk) is a refusal and was
not opened", and the benperidol row of the same table says why: of four web searches, "only medicines.org.uk, closed
by its human check, and mirrors of it, not read". Under CLAUDE.md a page behind a check that the visitor is human "is
not read through a cache, a mirror or a solved challenge", so reads taken from stored copies of a refused site could
not have been committed. **The refusal no longer holds.** `experiments/read_public_page.py`, which reads the robots
file first and reports a human check as a refusal, fetched
`https://www.medicines.org.uk/emc/product/1171/smpc` at 14:16:21Z on 28 December 2026 and answered 200 with 76,515
bytes. It then read all 42 products the same way, one a second, with no refusal at any of them.

**So every sentence here is quoted from a page this session fetched live and saved**, with that page's own SHA-256 in
its row, and each quotation was checked word for word against it. Checking a quotation against its source is one of
the four steps this project runs on Opus rather than Fable.

**What is still owed.** The appraisal is not: the other session's reading was on Opus, which CLAUDE.md reserves for
engineering, so **a Fable pass owes the appraisal before anything is claimed from these sentences**. Nothing is
claimed from them here, and no carrier moves, so nothing is built on the gap. And `medicines.api.mhra.gov.uk` itself
was not tested: stored copies say nothing about a service's live state, and this session did not query it, so
9.176's MHRA-service item stands and the row now says only that.

## 2. What the 42 products say

Read live 28 December 2026, searching each document whole rather than section 5.2 alone. 42 of 42 read; **26 state a
figure or a phrase, 16 state nothing**.

| compound | products | what they say |
|---|---|---|
| betahistine | 8 of 8 | the same sentence in all eight, under 5 %, no protein named |
| dothiepin (UK dosulepin) | 6 of 6 | nothing on plasma binding |
| levomepromazine | 8 | six say nothing; two give "very high (>= 90 %)", no protein named |
| mianserin | 2 of 2 | "extensively bound to plasma proteins", no protein named |
| moclobemide | 4 of 4 | **albumin**, 50 %, in all four |
| nitrazepam | 3 | two give 85 to 88 %; the third states no figure |
| propericiazine (UK pericyazine) | 3 of 3 | nothing: "There is little information about plasma concentrations, distribution and excretion in humans" |
| zopiclone | 8 of 8 | about 45 % in all eight, in three wordings, no protein named |

**bromazepam and flunitrazepam have no UK product**: the eMC answers "No search results", so no UK reading is coming
for either by this route. That matters because 9.176 calls bromazepam single-source.

**Only moclobemide names a protein.** Its carrier was already ruled on 14 December 2026 from four agencies, so the UK
is a fifth source for the same identity and `configs/drug_plasma_carriers_v5.csv` does not change. Under the row's own
treatment of a percentage with no protein as supplying no carrier, none of the other seven yields one. **No carrier
row moves and the v5 compound graph is unchanged.**

## 3. Three things the verification corrected in the reading it checked

The point of checking a quotation against its source is that it sometimes fails, and here it did three times.

1. **Levomepromazine's two figure-bearing products do not carry the same sentence.** Norphex 6mg (product 11668)
   reads "Its protein binding is very high (>= 90%) in the plasma." and Levorol 6.25 mg (15432) reads "...(>= 90 %)..."
   — a space before the per-cent sign. The reading gave one wording for both; each now carries its own quotation.
2. **Zimovane does not carry its siblings' sentence either.** Product 2855 reads "non-saturable" where the four
   others read "non saturable". Again one wording had been given for five products; Zimovane now has its own.
3. **Nitrazepam 13277 states no binding figure at all.** The reading returned only a fragment and said, rightly, not
   to commit it. Read live, the sentence is whole: the suspension's only mention of protein is "...eliminated very
   slowly from the CSF with a half-life approximately 2 times longer than that of plasma (about 27 hours in plasma
   and 68 hours in CSF) corresponding partially to the unbound fraction of plasma protein" — a statement about
   cerebrospinal fluid, not a binding percentage. So that product goes in as stating nothing.

This third correction is why the counts here are 26 and 16 where the reading reported 27 and 15: the one product it
could not resolve resolves to silence.

**What the siblings bought.** Reading every product rather than the brand alone changed one compound's answer:
levomepromazine would have been recorded as silent in the UK on Nozinan alone, where two of its eight products give a
figure. The other seven compounds' siblings agreed with each other, so the cost of reading them was the assurance.

## 4. Where quoting the eMC stands

The owner ruled on 24 December 2026 at 04:31Z, asked whether the eMC may be quoted "A record but not a config, not at
all, or anywhere including configs?": **"Anywhere, configs included"**. That ruling survived in the repository only
as an aside in `docs/records/2026-12/treatment_guideline_disagreement_2026-12-24.md` line 102, and the UK SmPC record
of 23 December still said the terms go to him first. It is the ground on which these 26 sentences sit in a config.

**Still owed on that**: a row for `www.medicines.org.uk` in `docs/data_sources.md` with its terms verified and quoted,
and the ruling written into `docs/label_source_review.md`. This session did not do either, so the ruling is still
recorded only in the aside and here.
