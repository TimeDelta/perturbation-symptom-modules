# The physiology graph explorer (page source)

The explorer is a page for reading the v5 physiology graph: it draws a node's neighbourhood, lists the edges with
their sources, and shows the evidence records, the drug targets, the symptom records, the learned parameters and the
build's constants. It is published as a private Claude artifact, which is the copy anyone looks at; this directory is
that page's source, so a change here is published separately and the two can drift apart.

## What is here

- `files/` the page itself: `index.html` and the modules it loads. Each module registers its drawings on the page's
  own dashboard object, and a drawing declares the datasets it reads, so nothing reads a dataset it has not named.
- `tests/` a jsdom harness and the checks over it. `harness.js` loads the page with d3 and a dataset directory, and
  each `t<N>.js` asserts one thing the page states or does. `all.sh` runs them in order. The `p_*.js` files check the
  page at one width (narrow, crowded, cold cache). The `*sweep.js` files walk every row of one table against the data
  files. `sourcecheck.py` reports any drawing that reads a dataset its element does not declare.

## The data files are not in the repository

The page reads one directory of CSV files, which this directory does not hold and must not: they are the graph's own
data, licensed per source, and the repository keeps the processed tables out of git (see `.gitignore` at the root).
`experiments/export_explorer_files.py` writes the files the page loads from the built graph. To run the tests, put
that export in `experiments/explorer_page/data/`, which the local `.gitignore` keeps untracked. Without it the harness
fails at the first read, because every check reads the data rather than a fixture.

The page carries a licence notice and the per-resource attributions for that data. They stay on the page (the owner,
23 December 2026: "Keep them, with a notice").

## Running the checks

From `tests/`, with node installed:

    npm install          # jsdom and d3, the harness's only dependencies
    ./all.sh             # every check, in order
    node t63.js          # one check

Each file prints one line per assertion and a count at the end. A check reads the page as it stands in `files/`, so a
failure is either the page or the check, and the file's first comment says what it is for.
