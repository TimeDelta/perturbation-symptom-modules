# OmniPath's resources: what each says about sharing its data (decision 9.164), 23 December 2026

Decision 9.164 left two things owed: the licence of each OmniPath resource, and a ruling on what the public repository
publishes from a restricted one. Both are here.

**The ruling.** Asked "Should the 888 edges whose sources refuse sharing stay in what you publish?", with the choices
"Keep them, with a notice" and "Leave them out from now on", the owner answered on 23 December 2026: "Keep them, with a
notice". The owner's ruling of 21 December 2026 for the graph explorer, to keep every edge, was made before these
refusals were found.

**What the notice covers.** `README.md`, "Data releases and the data layer", carries it. The licence sentence of both
release manifests points to it. A notice tells a reader about the gap and gives no permission.

## Findings

68 resources were looked up at their own source:

| what the source says | resources |
| --- | --- |
| sharing allowed, with conditions such as credit, non-commercial use or share-alike | 21 |
| partial evidence only: a registry, a software licence or the article's licence | 16 |
| no statement that the data may be passed on | 24 |
| passing on refused, or no derivatives allowed | 7 |

`docs/records/2026-12/omnipath_licences_2026-12-23/licences_read_at_source.csv` has one row per resource, with the
quote and its address.

The seven are DEPOD, HPRD, HPRD-phos, Phospho.ELM, DIP, Kirouac2010 and Cui2007:

- **DEPOD** (depod.bioss.uni-freiburg.de/licence.php): "Users are not allowed to copy, transmit and distribute
  derivative works", without its consent.
- **HPRD**, second-hand: OmniPath's source code quotes its download form, "agree to not distribute the data to a third
  party". hprd.org did not open.
- **Phospho.ELM**, second-hand: the same source quotes its download page, "should not be distributed to a third party
  without prior consent". The site was not opened.
- **DIP**, disputed: OmniPath and a registry say CC BY-ND, and data.gov says ODbL. Its own site is closed to automated
  reading. No edge rests on DIP alone.
- **Kirouac2010** and **Cui2007**: the only licence found is the article's, CC BY-NC-ND.

OmniPath's label differs from the source for ConnectomeDB2025 (labelled MIT, the data are CC BY-NC 4.0), DEPOD
(labelled CC BY-NC 4.0), Cui2007 (labelled CC BY 4.0), ProtMapper (labelled CC BY 4.0, the corpus is CC BY-NC-SA), Guide
to PHARMACOLOGY (labelled CC BY-SA 3.0, it is ODbL with contents under CC BY-SA 4.0), Wojtowicz2020 (labelled CC BY 4.0,
CC0 through its Dryad deposit) and talklr (labelled GPLv3, it is GPL version 2 or later).

## The edges

Measured on 23 December 2026 on `data/releases/v0.5/graph_full/edges.parquet` with
`docs/records/2026-12/omnipath_licences_2026-12-23/count_edges_by_licence.py`:

| OmniPath protein edges resting only on resources that | edges |
| --- | --- |
| refuse passing the data on (DEPOD, HPRD, HPRD-phos, Phospho.ELM) | 888 |
| refuse it, allow no derivatives or state no permission, counting partial evidence as permission | 47,290 |
| the same, counting partial evidence as unclear | 49,807 |
| all | 118,088 |

The Wang lab's human signaling network is the only resource behind 25,837 of them. OmniPath labels it CC BY-NC 3.0, and
its source code adds that "the source states none today".

Each edge was joined to the resources OmniPath lists for that pair of genes, in either direction; 822 edges did not
join. A name such as HPRD_LRdb is classed by LRdb, the resource that passed the pair on. The download of 23 December
has the build's row count, 126,124, but was not compared with the build's own file. Its SHA-256 is
159459be60332de7b6084a9341c4737c6bf5189505c17ca402aa563df7df82c3.

## The explorer's 811 edges

The graph explorer's notice counts 1,802 edges with no open licence in OmniPath's record. 991 of them have
ConnectomeDB2025 behind them, which allows non-commercial sharing, and 811 do not. The recount gives 814: 586 protein
edges and the page's own 228 CancerDrugsDB edges. Of the 586, 5 have ELM behind them, whose download page allows
non-commercial distribution; 271 rest only on HPRD, HPRD-phos or Phospho.ELM; 25 rest only on Kirouac2010; and for the
other 285 no statement was found. The explorer's notice was updated on 23 December 2026.

## Limits

- Quotes were taken through a page-reading tool, some from stored copies, and no page was saved with a hash. A quote
  that a later decision rests on is read again first.
- OmniPath's labels were read at omnipathdb.org/resources and, with its comments, in github.com/saezlab/pypath at
  bb708385.
- The 462 small-molecule edges were not joined to their resources.
- Reactome, UniProt, FANTOM5, NCI-PID, BEL-Large-Corpus, REACH, RLIMS-P, Sparser and TCRcuration were not looked up in
  this pass. They reach the graph inside other resources.
- Not opened, or closed to automated reading: hprd.org, redo-project.org, the database page of anticancerfund.org,
  dip.doe-mbi.ucla.edu, embopress.org, the ELM licence agreement, netpath.org, cancer.cellmap.org,
  receptome.stanford.edu, kinase.bioinformatics.tw, nrf2.elte.hu and alzpathway.org.
