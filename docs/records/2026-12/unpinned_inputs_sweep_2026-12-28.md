# Which generated pages rest on inputs nothing checks: the sweep of 28 December 2026

Class: record. Recorded 28 December 2026. Append only.

What this is: the sweep the owner asked for ("Run the sweep") after the HPO annotation file changed under a dated
release tag and moved the counts in `docs/generated/hpo_term_audit.md`. It asks, of every generated page, whether
the `data/raw` inputs it names are held still by a hash that something actually compares. No source was read for
it and nothing is claimed about physiology. Checked at `081fa489`.

## 1. Method, and a first answer that was wrong

Each generated page carries a provenance line naming the files it was written from, so the inputs are taken from
the pages themselves rather than from the scripts. 55 pages name 17 distinct `data/raw` inputs.

The first pass matched each input's name against the hash arrays of `scripts/fetch_raw_sources.sh` and reported 14
of 17 unpinned. That was wrong: the fetcher passes a hash two ways, through an array keyed by file name and
positionally as `fetch()`'s third argument, and matching only the arrays missed every positional one.
`hgnc_complete_set.txt` is pinned positionally and was reported unpinned. The counts below come from matching each
input against its own fetch call.

## 2. Held still by a hash something compares: 6

`hgnc/hgnc_complete_set.txt`, `huri/HuRI.tsv`, `huri/Lit-BM.tsv` (positional), `Human-GEM/model/genes.tsv` (array),
and `hpo/hp.obo` and `hpo/genes_to_phenotype.txt`, pinned earlier today. `fetch()` compares the recorded hash with
the measured one and reports DRIFT when they differ.

## 3. Fetched with no hash at all: 2

Both are single files from `scripts/fetch_raw_sources.sh`, and both are the same case as HPO was this morning:

| input | the page that rests on it |
| --- | --- |
| `data/raw/intact/intact_negative.txt` | `docs/generated/physiology_audit.md` |
| `data/raw/omnipath/omnipath_interactions.tsv` | `docs/generated/binds_resource_precision.md` |

Neither carries a hash in `docs/data_sources.md` either, which has a row for `intact_negative.txt` and none for
`omnipath_interactions.tsv`.

## 4. A hash recorded but never compared: 4

`gene_ontology/go-basic.obo`, `gene_ontology/goa_human.gaf.gz` and `uniprot/uniprot_human_reviewed.tsv.gz` are
fetched by `experiments/fetch_node_descriptor_sources.py`, and
`plasma_protein_binding/fraction_unbound_database.xlsx` by `experiments/fetch_fraction_unbound_database.py`.

The distinction that matters, and the one the HPO case turned on: **recording a hash after a download is not
checking it against an expected one.** `download_and_pin` writes `<file>.pin.json` beside each file with the
SHA-256 of what arrived. On a later run, with the file and its pin both present and `--refresh` not given, it
returns the stored pin **without re-hashing the file** (line 149). With `--refresh` it downloads again and
**overwrites** the pin with the new hash. So a file that changes upstream is absorbed either way and nothing says
so. That is how HPO moved: the release tag was pinned and the bytes were not.

Two further things weaken it. `data/raw` is gitignored, so those `.pin.json` files live only on whichever machine
fetched them: a fresh container holds no expectation to compare against at all. And of these four, only
`go-basic.obo` has a hash committed in `docs/data_sources.md`
(`b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc`); the other three have rows without one.
`fetch_fraction_unbound_database.py` is the better of the two, verifying an md5 against figshare as it fetches.

## 5. Not single files: 5

`clinicaltrials`, `clinicaltrials_outcomes`, `faers`, `fda_labels` and `impc` are named as directories, being API
query results or multi-file dumps. One hash does not apply to them, and what would hold them still is a recorded
query date and service version. Nothing here says they are safe; it says this sweep's question does not fit them.

## 6. What is not done

Nothing is fixed here. The two of section 3 would take a measured hash each, as the HPO files took today. Section 4
needs a decision the owner has not been asked for: whether `download_and_pin` should compare against a committed
expectation rather than record beside the file, and where that expectation should live, given that `data/raw` is
gitignored. Section 5 needs its own convention. No page was regenerated for this sweep, so no count in any
generated page moves with it.
