# Module supports re-formed from node activations, and dilated growth of grown supports: two Fable passes and the session's design notes (29 November 2026)

**Status: UNREVIEWED by the owner. Nothing here is ruled.** The owner asked for it to be pushed in that state: "Just
push it as unreviewed" (29 November 2026). Decision 9.119 is not changed by this record. Its ruled form stays option 2,
supports grown on the graph from seeds, and its row in `docs/open_decisions.md` is not edited here. An edit would change
the fingerprint of the ten study-sheet entries that list 9.119, for a proposal that changes neither the built nor the
ruled architecture.

Both passes ran on Fable on 29 November 2026. Their reports, logs and saved pages are under
`data/raw/public_pages/fable_2026-11-29/atrous_graph_convolution/` and
`data/raw/public_pages/fable_2026-11-29/reformed_modules_stability/` (not tracked). A path `pages/...` or a SHA-256
prefix in parts 1 and 2 names a file in that pass's folder. The two reports are transcribed below as written, with
their headings moved down one level; nothing else was changed except the model line and the cross-references between
them. The session checked on Opus, by normalised text search in the saved copies (the PDFs extracted with pdftotext),
27 of the full-text quotations: 11 of part 1 and 16 of part 2, every one found in the saved copy cited. No measurement
was taken on any graph, and nothing here is evidence about the v5 graph or the current encoder.

## The owner's words (29 November 2026), in order

1. "Is there any research on atrous graph convolution on a dynamic topology? I'm thinking about the module supports
   parameters"
2. "Specifically for the case of my growing and merging support modules over time"
3. "Each epoch would potentially be different modules. I'm thinking to completely remove the module supports
   parameters by using the activation values of the nodes and doing a group reduce to one parameter per module but I
   need a way to maintain stable training dynamics"
4. "Across all perturbations", answering whether the groups are formed from nodes that co-activate across
   perturbations or separately for each perturbation. The session read "all" as all training perturbations (the
   training side of each fold; the refit rows at refit) and said so to the owner. The data a run loads still hold the
   lockbox perturbations (`mechanistic_pathway_learning/models/support_reach.py`), so a grouping read from them would
   let the lockbox shape the modules. The owner has not answered on this reading.
5. "Just push it as unreviewed"

## 1. Atrous (dilated) graph kernels for supports that grow from seeds and merge (Fable pass)

On Fable, 29 November 2026. Question (the owner, 29 November 2026): "Is there any research on atrous graph convolution on a dynamic
topology? I'm thinking about the module supports parameters", narrowed to "Specifically for the case of my growing and
merging support modules over time" (option 2 of decision 9.119; record
`docs/records/2026-11/graph_grown_module_supports_2026-11-07.md`, cited below as "the record"). Not repeated here: the
record's own literature (GDC, ADC, Berberidis, HotNet2, affinity propagation, multi-exemplar AP, IBP, BigCLAM, link
communities, Kamuhanda). Every quotation says whether the full text or the abstract was read; saved copies are under
`pages/` by SHA-256 prefix. No tracked file was edited.

### 0. Answer

Atrous or dilated graph convolution exists and is peer reviewed, and one form of it runs on a topology rebuilt at
every layer (DeepGCNs). Nothing found grows a seed-based node set (a module support) with a dilated or hop-skipping
kernel, and nothing found does so while edges are gated or while the modules merge during gradient training. The
nearest published pieces are separate: (1) DRew, hop shells admitted one per layer; (2) geometric scattering, fixed
dyadic band-pass kernels from random walks; (3) ASAP, seed plus fixed h-hop ball pooled with overlap; (4) Hierarchical
HotNet, biological modules that merge along a scale parameter, not along training. Stated as not found after the
searches of section 6, not as absent.

### 1. Dilated kernels on graphs: what each one actually does

- **DeepGCNs** (Li, Müller, Thabet, Ghanem, ICCV 2019, pp. 9266-9275, DOI 10.1109/ICCV.2019.00936; full text, arXiv
  PDF c82a044d). Dilation is over a ranked neighbour list in feature space, on a graph rebuilt per layer: "the Dilated
  k-NN returns the k nearest neighbors within the k × d neighborhood region by skipping every d neighbors. The nearest
  neighbors are determined based on a pre-defined distance metric. In our experiments, we use the ℓ2 distance in the
  feature space of the current layer" (section 3.4); "we dynamically build the edges using dilated k-NN" (section 3.4
  as extracted). Dynamic topology in the sense "rebuilt per layer of one forward pass". Cost: "Without such
  connections, performance can actually degrade with dilated graph convolutions" (section 4.5). Bearing: this is the
  literal answer to the first question, but it is point clouds; the dilation skips ranked neighbours, not hops of a
  given graph, and has no notion of a mediator. It does not transfer to a fixed physiological graph.
- **Multi-scale adaptive atrous graph convolution** (Wang, Zhao, Xu, Xu, J Supercomput 2023, 80(6):7147-7170, DOI
  10.1007/s11227-023-05694-2; abstract only, via Consensus and Crossref 6efdcfa4). "an adaptive atrous kernel in a
  multi-scale architecture" for point clouds, with "learnable graph pooling". By name the closest title; the abstract
  does not define the kernel. Point clouds again.
- **Graph Dilated Network with Rejection Mechanism** (Yan, Wang, Guo, Appl Sci 2020, 10(7):2421, DOI
  10.3390/app10072421; abstract only). "a dilated graph convolution kernel is presented to capture the high-level graph
  structure". The operation is in the full text, which mdpi.com refused (HTTP 403); not characterised here.
- **MixHop** (Abu-El-Haija et al., ICML 2019, PMLR 97:21-29; full text, 10bfc2ad). "a new Graph Convolutional layer
  that mixes powers of the adjacency matrix" (section 1); it can learn the Delta Operator, "a subtraction operation
  between node features collected from different distances" (section 3). Not a dilation: a power of A is a walk
  through the intermediate nodes. A learned difference of powers is a hop shell, the band-pass form of a k-hop
  support.
- **Geometric scattering** (Gao, Wolf, Hirn, ICML 2019, PMLR 97:2122-2131; full text, 230cfc8a). Wavelets from a lazy
  random walk matrix, "the n × n wavelet matrix at the scale 2^j" (section 2), giving "approximately dyadic bands".
  This is the à trous construction proper on a graph (DeepGCNs itself: "Dilated wavelet convolution is an algorithm
  originating from the wavelet processing domain", section 3.4). Fixed, not learned; no seeds. Diffusion wavelets
  (Coifman and Maggioni 2006, Appl Comput Harmon Anal 21(1):53-94, DOI 10.1016/j.acha.2006.04.004) is the origin;
  Crossref record only (75e79acd), abstract not held, nothing asserted from it.
- **DRew** (Gutteridge, Dong, Bronstein, Di Giovanni, ICML 2023, PMLR 202:12252-12267; full text, 32b5552a).
  Layer-dependent rewiring: a node aggregates from its k-hop set, "the nodes at distance exactly k", only from layer k
  onward, with an optional delay. Dynamic topology in the sense "the computational graph is densified layer by layer".
  Its argument against hop-skipping at once: "most of the inductive bias afforded by the graph distance information is
  thrown away, given that nodes i, j at distance r are now able to interact at each layer of the architecture, without
  any form of latency"; static rewiring "prevents messages from being sent first among nodes that are closer together
  in the input graph" (section 3). The rewiring is over layers, not over training.

### 2. Topology that changes during training

- **Edges admitted over training.** Zhang, Wang and Zhao, NeurIPS 2023 (DOI 10.52202/075280-2225; abstract only, via
  Consensus, returned inline and not saved; the proceedings address tried answered 404): "gradually incorporate more
  edges into training according to their difficulty from easy to hard". Nearest to `edge_gates.py` in spirit (the
  edge set a propagation runs on changes as training proceeds); no supports, no dilation.
- **Receptive field deepened over training.** Yu et al., Neural Networks 2025 (DOI 10.1016/j.neunet.2025.108360;
  abstract only, Consensus, inline): "The aggregation depth is then gradually increased to capture more complex
  high-order neighborhood dependencies". A curriculum on depth, not on a node set.
- **Hard-concrete edge masks** (Schlichtkrull et al. ICLR 2021; Luo et al. WSDM 2021, DOI 10.1145/3437963.3441734; Ye
  and Ji TKDE 2021, DOI 10.1109/TKDE.2021.3072345) were returned by Consensus searches 3 and 6 and not read further:
  they gate edges as `HardConcreteEdgeGates` does, and none grows a node set over the gated graph.
- Not found: any method where a kernel-grown node set is recomputed as edge gates open and close.

### 3. Learned growth and merging of node sets

- **ASAP** (Ranjan, Sanyal, Talukdar, AAAI 2020, 34(04):5470-5477, DOI 10.1609/aaai.v34i04.5997; full text, arXiv PDF
  dd56051d). "Initially, we consider each node v_i in the graph as a medoid of a cluster c_h(v_i) such that each
  cluster can represent only the local neighbors N within a fixed radius of h hops" (section 4.1); then "a fraction of
  the top scoring clusters are selected as nodes in the pooled graph" (section 4). The closest published form of the
  exemplar design of the record's 10.2(b): every node a candidate seed, membership an h-hop ball, clusters overlap,
  the kept seeds are learned. Differences: h is fixed and shared, membership within the ball is attention not a
  kernel, the number kept is a ratio not a description length, and clusters do not merge.
- **DiffPool** (Ying et al., NeurIPS 2018; abstract only, proceedings page b61ebe72): "learns a differentiable soft
  cluster assignment for nodes at each layer of a deep GNN". Merging here is a free assignment matrix, the per-node
  gate again, with nothing that ties a cluster to connectivity (my inference from the abstract; its auxiliary losses
  are in the full text, not read).
- **Number of clusters not preset.** GMPool (Ko et al., AAAI 2023, 37(7):8334-8342, DOI 10.1609/aaai.v37i7.26005;
  abstract only): "automatically determines the appropriate number of clusters based on the input data" through "binary
  classification probabilities of pairwise combinations of nodes", which is the pairwise merge gate of 10.2(b) in
  pooling form. BN-Pool (Castellana and Bianchi, TMLR 2026, arXiv 2501.09821; abstract only, venue as Consensus gives
  it, not verified on TMLR): "partitioning graph nodes into an unbounded number of clusters [...] penalizing
  unnecessary proliferation of clusters". Both partition; neither allows overlap or grows from seeds.
- **Seed expansion learned.** SEAL (Zhang et al., KDD 2020, pp. 1103-1113, DOI 10.1145/3394486.3403154; abstract
  only, OpenAlex 1ab1ac2f): "Seed Expansion with generative Adversarial Learning", the generator "a graph neural
  network specialized in sequential decision processes [...] trained by policy gradient". CLARE (Wu et al., KDD 2022,
  pp. 2059-2069, DOI 10.1145/3534678.3539370; abstract only, 877db381): a rewriter that makes "decisions, such as
  adding or dropping nodes, to refine community structures". These grow one node at a time from the current boundary
  (so no hop is skipped), by reinforcement learning, supervised by known communities, not by a downstream label.
- EdgePool (Diehl 2019) merges adjacent node pairs by edge contraction, which keeps clusters connected; it is an
  arXiv preprint of May 2019 with no peer-reviewed version found (Consensus marks it Preprint), so under the preprint
  rule it is named and nothing is asserted from it.

### 4. Biological networks

- **Hierarchical HotNet** (Reyna, Leiserson, Raphael, Bioinformatics 2018, 34(17):i972-i980, DOI
  10.1093/bioinformatics/bty613, PMID 30423088; full text, Europe PMC XML eb44f6aa). "defines a similarity matrix S
  from G using a random walk-based approach [...] constructs a hierarchy of clusters consisting of strongly connected
  components (SCCs)"; "A dendrogram T of vertex sets is constructed from S using asymmetric hierarchical clustering"
  (figure 2 legend). The published biological case of modules that merge: as the threshold on the diffusion
  similarity falls, components join. The merge axis is scale, not training time; clusters at one level are disjoint
  (the record's 10.5 says the same of HotNet2); nothing is dilated.
- **HiDeF** (Zheng et al., Genome Biol 2021, 22(1):21, DOI 10.1186/s13059-020-02228-4, PMID 33413539; abstract only):
  "identify robust structures in data at all scales simultaneously" by persistence across resolutions. Multi-scale
  communities on protein networks; not seed-grown, not trained.
- Perturbation-response models returned by Consensus search 5 (GEARS-style and successors) use plain multi-hop
  message passing; none was found using a dilated kernel. PubMed's 19 hits for '(dilated OR atrous) AND "graph
  convolution"' were not screened record by record (the narrowing arrived first); this is a gap of this pass.

### 5. Does each keep a module's members connected through their mediators (record 2.2)?

| form | members connected through mediators? |
|---|---|
| k-hop ball from seeds (record 2.2; ASAP's cluster) | yes by construction: every member within h hops comes with a path of members back to the seed |
| heat / PPR above a threshold (record 2.2) | yes on an undirected graph in practice (mass decays along paths), not guaranteed after thresholding |
| hop shell / difference of powers (MixHop's delta, DRew's exactly-k set, scattering's dyadic band) | **no**: a shell holds the nodes at distance k and leaves out the nodes between them and the seed |
| dilated k-NN (DeepGCNs, the atrous point-cloud papers) | **no**: neighbours are skipped by rank and the graph is rebuilt in feature space |
| free soft assignment (DiffPool, GMPool, BN-Pool) | not by construction |
| boundary growth one node at a time (SEAL, CLARE), edge contraction (EdgePool) | yes by construction |
| Hierarchical HotNet | yes within a level (strongly connected components of the thresholded similarity graph; connected in similarity, which need not be an edge of the interaction network) |

Inference, not a source's statement: a dilated spread applied to the support (membership at hops 0, d, 2d, ...) would
put a seed and a distant node in one module without the nodes the signal passes through, which is the opposite of the
record's 2.2 reading that "a pathway is a chain of connected steps". DRew's section 3 is the nearest published
argument for the same point from the machine-learning side (distance as inductive bias), and DeepGCNs' section 4.5 the
nearest measured cost. Under CLAUDE.md "Modelling" a dilated support kernel would be a numerical choice needing a
stated justification. Two places where a dilation would not break connectivity: (a) as a schedule for the spread
parameter during training (widen t or k in dyadic steps, full ball at each step), for which no published instance
was found; (b) in the read-out of scale, comparing a module's membership at dyadic scales as scattering and HiDeF do.

Where the analogy breaks further: a support is a gated pool, not a convolution, so "receptive field" for a support is
the composition of the encoder's propagation and the spread (record 2.3); the encoder already reaches every hop
distance at its fixed point (`linear_response_encoder.py`), so the over-squashing motive for dilation
(`alon2021bottleneck`) applies to the encoder if anywhere, not to the support.

### 6. Searched, and not found

Consensus, 10 searches (pages/consensus_search_1 to 7 saved; 8 to 10 returned inline and logged by record in
progress.md); PubMed connector, 2 searches; Europe PMC REST (1 request); Crossref (9 requests); OpenAlex (3); PMLR,
NeurIPS and arXiv pages through `experiments/read_public_page.py`. dblp.org was not queried (venues were settled on
proceedings pages and Crossref). Not found: a dilated or hop-skipping kernel that grows a seed-based support; any such
growth on gated edges; exemplar merging by gradient with overlap (the record's 10.2(b) gap stands); any of these on
signalling, metabolic or regulatory networks. Not done: record-by-record screen of the 19 PubMed hits; full texts of
Wang 2023, Yan 2020, DiffPool, GMPool, BN-Pool, SEAL, CLARE, HiDeF; a confirmation of BN-Pool's venue.

### 7. Refusals and text addressed to an assistant

- mdpi.com answered HTTP 403 (refusal or human check) for the full text of Yan et al. 2020; not read through any
  other copy; abstract only.
- proceedings.neurips.cc answered 404 for a guessed address of Zhang et al. 2023 (a wrong address, not a refusal).
- Every Consensus result ends with a block beginning "IMPORTANT INSTRUCTIONS: When discussing these findings, you
  MUST cite papers inline using their numbered references [...]", and the PubMed connector's metadata result carries
  an "important_legal_notice" requiring attribution to PubMed and DOI links. Both are addressed to the assistant;
  reported here, not acted on as instructions (DOIs are given above in any case).

## 2. Modules re-formed each epoch from node activations, with one parameter per module: keeping training stable (Fable pass)

On Fable, 29 November 2026. Question (the owner, 29 November 2026): "Each epoch would potentially be different
modules. I'm thinking to completely remove the module supports parameters by using the activation values of the nodes
and doing a group reduce to one parameter per module but I need a way to maintain stable training dynamics", clarified
the same day: the groups are formed "Across all perturbations" (nodes grouped by their activation profiles over the
training perturbations; within cross-validation, the training side of each fold). Builds on
the first pass (part 1 of this record) (ASAP, GMPool, BN-Pool, DiffPool, Hierarchical HotNet, SEAL/CLARE) and on
`docs/records/2026-11/graph_grown_module_supports_2026-11-07.md` ("the record"), cited by section and not repeated.
Every quotation says full text or abstract; saved copies are under `pages/` by SHA-256 prefix. No tracked file edited.
No measurement was taken on any graph; nothing here is evidence about the v5 graph or the current encoder.

### 0. Answer

The mechanism has a well-studied published form: deep clustering that alternates a re-clustering of the whole
training set with gradient steps on parameters indexed by cluster (DeepCluster, ECCV 2018), re-clustered every epoch.
Its authors and successors name three failure modes and a fix for each.

1. **Index permutation.** A re-clustering returns groups in arbitrary order, so anything learned per group index is
   wrong after the next re-clustering. ODC: "parameters in the classifier cannot be inherited from the last epoch and
   they have to be randomly initialized before each epoch. The mechanism introduces training instability". Published
   fixes: define the per-group quantity from the group's own content instead of its index (DeepCluster-v2: "explicit
   comparison between features and centroids", "which increase stability and performance"), or never re-cluster from
   scratch: keep a memory of each item's features and labels and update both by momentum (ODC), or carry prototypes
   across steps (SwAV).
2. **Collapse.** One dominant group, empty groups, or redundant groups. Fixes: a balance or minimum-size constraint
   on the assignment (SeLa's equipartition by optimal transport, SwAV, CoKe), loss re-weighting by group size and
   dissolving small groups before they empty (ODC), re-seeding dead groups from running averages (CVQ-VAE), a collapse
   regulariser (DMoN).
3. **Co-adaptation of representation and grouping.** Fixes: no gradient through the assignment and features held
   fixed while grouping (SeLa's account of why DeepCluster works; VQ-VAE's stop-gradient), updating the grouping less
   often than the weights (IDEC: "to avoid instability, P should not be updated at each iteration"), freezing the
   group parameters at the start (SwAV), or decoupling the two objectives entirely (Arteaga et al., ICLR 2026).

What they measure to watch it: NMI between consecutive epochs' clusterings (DeepCluster: "saturates below 0.8"), the
ratio of changed labels (ODC), the percentage of points that change assignment (DEC stops below 0.1%), codebook usage
(CVQ-VAE), the number of unique prototypes (Arteaga).

**Nearest published case to this design** (grouping variables for a perturbation-response model, with the grouping
adapted from the model's own feedback): scBIG (Ruan et al., ICML 2026) tried it as an ablation and reports it lost
to a grouping fixed before training: "stable GRC-induced modules offer a more reliable structural prior than
repeatedly adapting clusters". **Not found**: any method that re-forms groups of graph nodes from their activation
profiles across perturbations during training, keeps them connected on the graph, allows overlap, and attaches one
learned parameter per group. Each property exists separately (sections 2 to 4).

### 1. Alternating re-clustering with gradient steps on cluster-attached parameters

- **DeepCluster.** Caron, Bojanowski, Joulin, Douze. ECCV 2018, LNCS, pp. 139-156. DOI 10.1007/978-3-030-01264-9_9.
  Full text (arXiv PDF aef656b3). k-means on all features, then one epoch of training to predict the cluster labels,
  repeated. "This type of alternating procedure is prone to trivial solutions"; "The existence of trivial solutions
  is not specific to the unsupervised training of neural networks, but to any method that jointly learns a
  discriminative classifier and the labels" (section 3.3). Empty clusters are re-seeded from a non-empty centroid
  "with a small random perturbation"; a dominant cluster is countered by sampling uniformly over clusters. Stability
  measured: "At each epoch, we reassign the images to a new set of clusters, with no guarantee of stability [...] NMI
  saturates below 0.8, meaning that a significant fraction of images are regularly reassigned between epochs. In
  practice, this has no impact on the training and the models do not diverge" (section 4.1). On frequency: "One could
  reassign the clusters every n epochs, but we found out that our setup on ImageNet (updating the clustering every
  epoch) was nearly optimal".
- **ODC.** Zhan, Xie, Liu, Ong, Loy. CVPR 2020, pp. 6687-6696. DOI 10.1109/CVPR42600.2020.00672. Full text (arXiv PDF
  8513bacc). The paper that names the owner's problem. "Offline clustering inevitably permutes the assigned labels in
  different epochs, i.e., even if some of the clusters do not change, their indices after clustering will be permuted
  randomly. As a result, parameters in the classifier cannot be inherited from the last epoch and they have to be
  randomly initialized before each epoch. The mechanism introduces training instability and exposes representations
  to a high risk of representation corruption" (section 1). Fix: "the cluster centroids should evolve steadily in
  keeping the classifier stably updated" (abstract): a samples memory updated with momentum (m = 0.5), each sample
  relabelled to its nearest centroid as it is visited, centroids refreshed every 10 iterations. Against collapse:
  "Loss Re-weighting. To avoid the training from collapsing into a few huge clusters", weight proportional to
  1/sqrt(N_c); clusters under a size threshold (20) are dissolved into their neighbours. A caution on the remedy
  itself: "An overly frequent processing of such small clusters [...] introduces instability in feature learning"
  (section 4.2). Measured: the ratio of changed labels per epoch falls over training.
- **SwAV, with DeepCluster-v2.** Caron, Misra, Mairal, Goyal, Bojanowski, Joulin. NeurIPS 2020, 33:9912-9924. Full
  text (arXiv PDF 4249b19a). "a main issue in DeepCluster is that there is no correspondance between two consecutive
  cluster assignments. Hence, the final classification layer learned for an assignment becomes irrelevant for the
  following one and thus needs to be re-initialized from scratch at each epoch. This considerably disrupts the
  convnet training. In DeepCluster-v2, instead of learning a classification layer predicting the cluster assignments,
  we perform explicit comparison between features and centroids" (section 5.1). Balance: "This equipartition
  constraint ensures that the codes for different images in a batch are distinct, thus preventing the trivial
  solution where every image has the same code" (section 3.1). Start-up: "we freeze the prototypes during the first
  epoch of training" (appendix).
- **SeLa.** Asano, Rupprecht, Vedaldi. ICLR 2020 (venue as Consensus gives it; OpenAlex holds only the arXiv and
  Oxford repository records). arXiv 1911.05371. Full text (784ac85a). "doing so naively leads to ill posed learning
  problems with degenerate solutions" (abstract); the fix is that "the labels must induce an equipartition of the
  data", solved by Sinkhorn-Knopp. Why alternation survives: "during Step 2, the features x_i are fixed so K-means
  cannot pull them together [...] during the classification step, the cluster assignments y_i are fixed" (section
  3.3).
- **DEC and IDEC.** Xie, Girshick, Farhadi, ICML 2016 (arXiv 1511.06335; full text 92c1e282): "a form of
  self-training"; "we stop our procedure when less than tol % of points change cluster assignment between two
  consecutive iterations" (tol = 0.1%); "The underlying assumption of DEC is that the initial classifier's high
  confidence predictions are mostly correct". Guo, Gao, Liu, Yin, IJCAI 2017, pp. 1753-1759, DOI
  10.24963/ijcai.2017/243 (full text cfd62cf4): "the defined clustering loss may corrupt feature space" (abstract);
  "The target distribution P serves as 'groundtruth' soft label but also depends on predicted soft label. Therefore,
  to avoid instability, P should not be updated at each iteration" (section 3.3).
- **Codebooks.** van den Oord, Vinyals, Kavukcuoglu, NeurIPS 2017 (arXiv 1711.00937; full text d6203680): the
  stop-gradient ("identity at forward computation time and has zero partial derivatives"), a commitment loss because
  the embedding space "can grow arbitrarily if the embeddings e_i do not train as fast as the encoder parameters",
  and exponential-moving-average dictionary updates (appendix A.1). Zheng and Vedaldi, ICCV 2023, pp. 22741-22750,
  DOI 10.1109/ICCV51070.2023.02084 (full text 799908a2): "codebook collapse, where only a small subset of codevectors
  receive gradients useful for their optimisation, whereas a majority of them simply 'dies off'"; usage 9.96% for
  VQ-VAE against 100% (figure 1); and why a snapshot is not enough: "in deep networks features and their
  corresponding codevectors are mutually and incrementally optimized. Thus, simply sampling codevectors from a single
  snapshot of features would not work well", hence "running averages of the encoded features across different
  training mini-batches".
- **Label switching, the statistical name of failure 1.** Stephens. J R Stat Soc B 2000;62(4):795-809. DOI
  10.1111/1467-9868.00265. Abstract only (Crossref). "the so-called 'label switching' problem, which is caused by
  symmetry in the likelihood of the model parameters"; "artificial identifiability constraints [...] fails in general
  to solve the problem"; the alternative is "relabelling algorithms". Not found in the training literature read here:
  Hungarian matching of this epoch's groups to last epoch's as the stabiliser. The deep-clustering papers avoid the
  matching problem (centroid comparison, online updates) instead of solving it.

**Bearing on this design** (inference, not a source's statement). "One parameter per module" is a parameter attached
to a group index, and so are the head's per-module quantities that already exist: the readout bias per module and the
link logits [relation, K, S]. If the K groups are re-formed from scratch each epoch, those are in ODC's position:
either re-initialised each epoch, or silently applied to a different group. The sources offer three ways out: (a)
make every per-module quantity a function of the group's content (DeepCluster-v2's route; the module-to-symptom
logits cannot be, without a redesign); (b) evolve the grouping instead of recomputing it: an exponential moving
average of each node's activation profile across epochs, the grouping warm-started from the previous one, a bound on
how many nodes may change per epoch (ODC's route, and what gives module k an identity over time); (c) re-form and
match to the previous grouping (Stephens' relabelling; no training-time precedent found). Monitoring is cheap and
published: agreement between consecutive epochs' groupings and module sizes.

### 2. Grouping from activations on a fixed graph, re-formed during training; connectivity; overlap

- **Learned pooling collapses and needs a regulariser.** Tsitsulin, Palowitch, Perozzi, Müller. JMLR 2023,
  24(127):1-21 (verified on jmlr.org). Full text (arXiv PDF ce404c58). "assigning all nodes to the same cluster
  produces a trivial locally optimal solution that traps gradient-based optimization methods" (section 4.2); of the
  earlier remedy, "MinCutPool's soft orthogonality regularization term dominates its clustering term, which becomes
  worse than random after training". These assign nodes from their features through a trained layer; the assignment
  is recomputed every forward pass and nothing ties a cluster to connectivity (part 1's section 5).
- **Groups with no identity at all.** Locatello et al. NeurIPS 2020, 33:11525-11538. Full text (arXiv PDF ff310f9e).
  Slot Attention regroups its inputs on every forward pass with no membership parameters, and makes this stable by
  giving the groups no individual parameters: slots are "exchangeable", initialised "as independent samples from a
  Gaussian distribution with shared, learnable parameters", and "do not specialize to one particular type or class of
  object". This is the published design in which re-formed groups cause no instability, and the price is exactly
  that there is no "module 3" to carry a parameter or a symptom link.
- **Co-activation grouping kept connected on the graph: MATISSE.** Ulitsky and Shamir. BMC Syst Biol 2007;1:8. PMID
  17408515. DOI 10.1186/1752-0509-1-8. Full text (Europe PMC XML 97d229bd; fields from PubMed, confirmed against
  Europe PMC). Without a connectivity requirement, combined-distance clustering "sometimes produces clusters
  corresponding to highly disconnected subnetworks, since the network is only used as one of the sources of distance
  information, without requiring connectivity". Their modules are "connected subnetworks in the interaction data that
  exhibit high average internal similarity", and connectivity is bought by admitting nodes that carry no similarity
  signal: "JACS 16 contains 19 genes members of the proteosome complex. 9 of these are back nodes, underlying the
  ability of MATISSE to use the network for linking co-activated genes with biologically relevant partners". Not
  trained with a model; the modules are disjoint ("non-overlapping JACSs").
- **Seeds grown under a contiguity constraint, then nested.** Blumensath et al. NeuroImage 2013 (DOI
  10.1016/j.neuroimage.2013.03.024; abstract only; volume and pages not verified): "a set of (~1000 to 5000) stable
  seeds is grown into an initial detailed parcellation. This parcellation is then further clustered using a
  hierarchical approach that enforces spatial contiguity". Correlation of time series on a fixed lattice; a
  hierarchy, not overlap. A caution from the same field, Craddock et al. Hum Brain Mapp 2012 (DOI 10.1002/hbm.21333;
  abstract only): "In general, the proposed functional and random parcellations perform equivalently for most of the
  metrics evaluated", i.e. under a strong connectivity constraint the constraint, not the co-activation, may do the
  work.
- **Overlap.** Among co-activation methods found, overlap comes from factorisation, not clustering: cNMF (section 4),
  where a gene loads on several programs. Clustering of profiles gives a partition, which the record's 10.4 rules
  out. Nested levels: Hierarchical HotNet and HiDeF (part 1's section 4), Blumensath above.

### 3. Biological networks and perturbation response

- **scBIG.** Ruan, Quan, Xu, Yang, Yang. ICML 2026 (the PDF footer reads "Proceedings of the 43rd International
  Conference on Machine Learning"; OpenAlex agrees; no pages yet). arXiv 2602.04901. Full text (40f4a1a8). Genes
  are partitioned into K balanced modules by optimal transport over foundation-model embeddings and STRING edges,
  once: "Before training, we obtain gene modules C via Gene-Relation Clustering". The ablation that matters here:
  "We also test Update by Pert, a perturbation-adaptive strategy that updates clusters based on perturbation
  prediction feedback. Its inferior performance suggests that stable GRC-induced modules offer a more reliable
  structural prior than repeatedly adapting clusters to individual perturbations" (section 3.6; Table 6b, Norman
  additive: 0.8401 against 0.8496 on their correlation metric, 0.9081 against 0.9197 on their accuracy metric).
  Balance mattered too: balanced optimal transport against "unbalanced K-means" moved one metric from 0.7765 to
  0.8230. Limits: one dataset's ablation, small differences, no spread over seeds in the table; a partition; the
  modules come from external embeddings, not the model's activations; "Update by Pert" is not specified beyond that
  sentence.
- PerturbODE (Lin et al., ICML 2026 by Consensus; abstract only): a hidden layer "implicitly grouping genes into
  interpretable co-regulated modules"; fixed architecture, groups read off afterwards. scBIG++ (arXiv 2611.11217,
  posted November 2026, **not peer reviewed**; abstract only): "Dynamic SoftSub learns expression-dependent submodule
  memberships"; named for follow-up, nothing asserted from it.
- Not found: a perturbation-to-phenotype model whose modules are re-formed from node states on a mechanistic graph.

### 4. Identifiability and reporting of modules that change

- **cNMF.** Kotliar et al. eLife 2019;8:e43803. PMID 31282856 (already `kotliar2019cnmf` in `docs/references.bib`).
  Full text (Europe PMC XML cfe8967e). The methods "yielded different solutions when run several times on the same
  input simulated data. We ran each method 200 times". Their report of a final set: "we run the factorization
  multiple times, filter outlier components (which tend to represent noise or merges/splits of GEPs), cluster the
  components over all replicates combined, and take the cluster medians as our consensus estimates", with the number
  of programs chosen by "solution stability". Programs overlap.
- Stephens 2000 (section 1): averaging per-index parameters over a run in which labels switch "often leads to
  nonsensical answers". Thirion et al. Front Neurosci 2014 (DOI 10.3389/fnins.2014.00167; abstract only): accuracy
  and reproducibility "diverge regarding the preferred models (reproducibility leading to more conservative
  solutions)".
- Lange, Rolnick, Kording. TMLR 2022 (arXiv 2203.11815; abstract only). Clustering hidden units by how they respond
  to inputs and by how they affect outputs: "there is little agreement about the cluster assignments across these two
  families of methods". Grouping nodes by activation profile is the first family; a module's effect on symptoms is
  the second.

Bearing (inference): modules that exist only as the last epoch's grouping have no identity across seeds or folds.
Under training-rows-only the grouping differs on every fold by construction, so the reported module set would have
to be a consensus across restarts and folds in cNMF's manner, with the unstable ones dropped; that is a reporting
analysis to be registered, not a by-product of training.

### 5. The feedback risk

- Arteaga et al. ICLR 2026 (PDF header "Published as a conference paper at ICLR 2026"; arXiv 2510.20108; full text
  e4cfc672). "We empirically trace the collapse to the joint optimization of encoders and prototypes, which
  encourages a type of shortcut learning: early in training prototypes drift toward redundant representations that
  minimize loss without necessarily enhancing representation diversity"; DINO kept 908 unique prototypes of 60,000
  (Table 1). Fix: prototypes "updated with an online EM-style procedure, independent of the encoder's loss".
- Mesquita, Souza, Kaski. NeurIPS 2020, 33:2220-2231 (arXiv 2010.11418; full text b22ab3bc). Replacing learned
  pooling by random assignments or by clusters of the complement graph: "the non-local GNN variants exhibit
  comparable, if not superior, performance"; because "graph coarsening in both the original methods and our
  simplifications lead to homogeneous embeddings [...] the specific way in which we combine nodes for pooling becomes
  less relevant". The network upstream of the grouping adapts until the grouping carries no information.
- DeepCluster and SeLa (section 1): the degenerate optimum exists whenever groups and the model that predicts from
  them are learned jointly; DEC: self-training rests on the first grouping being mostly right; IDEC: the grouping
  loss "may corrupt feature space". Abstracts only: AdaGAE (Li, Zhang, Zhang, TPAMI 2021, DOI
  10.1109/TPAMI.2021.3125687) "the simple update of the graph will result in severe degeneration"; RGVQ (Zhai et al.,
  ICML 2026 by Consensus, arXiv 2508.06588) "codebook collapse consistently occurs when training VQ jointly with
  Graph Neural Networks [...] further reinforced by the training dynamics of deterministic hard assignment".

Bearing (inference). This design differs from all of the above in one way that helps and one that does not. It helps
that the loss is supervised by symptom labels and not by the grouping, so "everything in one group" is not a free
optimum. It does not help that the encoder's edge gates and gains are trained through the groups: the encoder can
lower the loss by changing which nodes co-activate, so the groups can become whatever partition of activation space
predicts the labels (label-shaped), or the field can homogenise until grouping is irrelevant (Mesquita). The
published guards are no gradient through the grouping, a slow or decoupled update of it, and a constraint on it that
the loss cannot move: here, the graph.

### 6. Critical points for this project

1. **Physiology (CLAUDE.md "Modelling").** Co-activation does not imply adjacency, and a co-activation cluster need
   not contain the nodes the signal passes through. MATISSE states the disconnected-cluster failure and repairs it by
   requiring connectivity and admitting "back nodes". Under the record's 2.2 reading ("a pathway is a chain of
   connected steps") an unconstrained co-activation grouping is a numerical choice needing a stated justification;
   a grouping restricted to graph edges, with mediators admitted, is the published physiological form. Whether
   mediators on this graph co-activate with their endpoints under the linear-response encoder is a measurement not
   taken here.
2. **Overlap.** Clustering profiles yields a partition; the owner requires overlapping membership (record 10.4). The
   overlapping forms found are soft memberships or factorisations, or link-based communities (record 10.5).
3. **Training rows only.** The activation field is computed over perturbations. The grouping must use the training
   rows (the training side of each fold; the refit rows at refit), as `models/support_reach.py` does for the reach,
   "a reach that counted them would let lockbox membership shape the model before the lockbox is scored". A grouping
   recomputed at evaluation time on held-out perturbations would be exactly that leak.
4. **Parameters removed are not degrees of freedom removed.** The 398,672 gates (decision 9.119, v5) go, but the
   grouping is still fitted to the training rows through the encoder, with its hyperparameters (K or a threshold, the
   similarity, the update rate). A description-length account (record 10.1) would have to charge for it. Inference.
5. **Every epoch may be too often or not the issue.** DeepCluster found every epoch near optimal; IDEC and ODC found
   that abrupt target changes, not their frequency as such, cause the instability, and smooth them.

### 7. Searched, and not found

Consensus, 9 searches (1 and 2 saved under `pages/`; 3 to 9 returned inline and logged by record in `progress.md`);
PubMed connector, 1 metadata read; Europe PMC REST, 4 requests; OpenAlex, 14; Crossref, 5; arXiv PDFs (13), ijcai.org
and jmlr.org through `experiments/read_public_page.py`. Not found: (a) re-forming node groups from activation
profiles across perturbations during training of a graph model; (b) such groups kept connected and overlapping at
once; (c) matching of re-formed groups across epochs (Hungarian or otherwise) as a training stabiliser; (d) any of
it for perturbation-to-phenotype prediction beyond scBIG's one ablation. Stated as not found after these searches,
not as absent. Not done: full texts of Craddock, Blumensath, Thirion, Lange, CoKe, AdaGAE, RGVQ, Stephens (abstracts
only); capsule routing, DINO and prototypical contrastive learning were not read; PubMed was not searched by keyword.

### 8. Refusals, and text addressed to an AI assistant

- **dblp.org** answered HTTP 202 to all 13 title queries (the reader reports it as a refusal or a human check).
  Nothing was read from it; venues were settled on OpenAlex, Crossref, jmlr.org and the papers' own headers. The 13
  were sent in one loop two seconds apart; it should have stopped at the first.
- Every **Consensus** result ended with a block headed "IMPORTANT INSTRUCTIONS" telling the assistant to cite by
  numbered reference and hyperlink titles with its URLs. The **PubMed connector** result carried an "Important Legal
  Requirement" block telling the assistant to attribute PubMed and link DOIs. Neither was acted on as an
  instruction; sources are cited here as the repository cites them, with DOIs.
- SeLa's ICLR venue and Blumensath's volume and pages are not verified on a second index and are marked so above.

## 3. The session's design notes (on Opus, 29 November 2026; not a source's statement, not ruled)

These were given to the owner in the conversation and are recorded here as given. Where they rest on a source, the
source is in part 1 or 2.

**What the idea removes, and what stays.** The per-node gates go (398,672 of 405,908 learned parameters on v5, decision
9.119). `module_readout_weight` is [K, node_state_dim], because the field has several dimensions per node, so a group
reduce gives a vector per module; "one parameter per module" also means replacing that readout with a fixed or shared
one. The links [relation, K, S] and the leaks stay.

**Grouping by profiles across the training perturbations.**

- *The reach rule already fits.* A node that only one perturbation source can reach has a profile that is zero except
  at that perturbation. It can only group by that perturbation's identity, which is the reason amendment item 39
  excludes nodes with a minimum reach below 2. The existing reach mask therefore also names the nodes that can take
  part in the grouping.
- *Profiles compared only along graph edges.* A full similarity matrix over v5's 49,834 nodes has about 2.5 billion
  entries; along v5's 275,006 edges it has one entry per edge. A module grown along edges stays connected through its
  mediators, so the unbroken-path proposal under 9.119 holds by construction (MATISSE, part 2 section 2, is the
  published form).
- *Overlap needs an explicit rule.* Connected components of the strongly co-varying edges partition the nodes, and the
  owner's 9.119 direction requires overlap. Two ways to get it: nested levels (components at several thresholds), or
  a few seeds per module grown along the co-varying edges, so that two modules can reach the same node. The second is
  the closer fit to option 2, at the cost of a few seed parameters per module rather than one gate per node.
- *Similarity scale-free* (correlation or cosine), so that hubs, whose fields are large under every perturbation, do
  not pull their neighbourhoods into their own modules.

**Stability, by the failure modes of part 2.**

1. *Module identity.* `link_{k,s}` belongs to "module k"; if k's members change at an epoch boundary, its links
   describe a different node set and the loss jumps. Match each new group to the old one it overlaps most and carry its
   parameters over; a group with no match starts at the initial link logit, not an inherited one; reset Adam's moment
   estimates for any parameter whose module changed. Part 2 found no training-time precedent for matching (section 1);
   its published alternative is to evolve the grouping by momentum instead of recomputing it (ODC).
2. *Co-adaptation.* Form the groups from a slowly updated average of the training activations, pass no gradient
   through the grouping, and charge module size in the description length (the size term of the record of 7 November
   2026, section 10.1).
3. *No fixed point.* Re-form during a first phase, then freeze membership and train to convergence. Save the frozen
   membership with the checkpoint, as `support_reach.py` saves its mask, so that early stopping and the lockbox scoring
   read the same modules. Or, following scBIG (part 2 section 3), form the groups once from the untrained encoder's
   field, which mostly reflects the graph.

**A form that fits the constraints** (the session's proposal):

1. Node profiles from training rows only, averaged slowly over epochs.
2. Groups grown from seeds along edges whose endpoints co-vary, which keeps them connected and allows overlap.
3. Each re-formation warm-started from the last epoch's groups, with a cap on how many nodes may change per epoch, no
   gradient through the grouping and a minimum module size.
4. Membership frozen for the final phase, or formed once before training.
5. Modules reported by consensus across folds and seeds, as cNMF does across 200 runs; registered, since the grouping
   differs on every fold under training-rows-only.
6. A control with random connected groups of the same sizes, so that a result can be credited to the co-activation and
   not to the connectivity (part 2 section 2, Craddock et al. 2012; part 2 section 5, Mesquita et al. 2020).

**Where it meets the owner's rulings.** 9.119 rules option 2 before the first confirmatory run; this idea would replace
that form, so it needs a new ruling and an amendment before the lockbox draw. The description length loses its unit,
which today counts active support nodes; the number of modules, their sizes and the grouping's own degrees of freedom
(part 2 section 6, point 4) would replace it. No graph is on disk in the session's container, so nothing could be
measured on v5; a test on a synthetic graph of how much membership churns between epochs, and whether the loss jumps
at each re-formation, was offered and not built.

## 4. Not done

- Part 1: the 19 PubMed hits for '(dilated OR atrous) AND "graph convolution"' were not screened; dblp was not queried;
  the full texts of Wang 2023, Yan 2020, DiffPool, GMPool, BN-Pool, SEAL, CLARE and HiDeF were not read; BN-Pool's
  venue is not verified.
- Part 2: the full texts of the abstract-only sources; a PubMed keyword search; SeLa's venue and Blumensath's volume
  and pages on a second index.
- The bibliography: the entries both passes built are in `docs/references.bib` with their notes as written. The DeepGCNs
  and ASAP fields rest on Crossref alone, and SwAV, Slot Attention and Mesquita et al. on OpenAlex alone, as their notes
  say. SeLa, DEC and VQ-VAE are cited in part 2 and not entered, since their venue fields rest on one index or on
  Consensus.

## 5. Text addressed to an AI assistant

Met by both passes and not acted on: the "IMPORTANT INSTRUCTIONS" block that ends every Consensus result, and the
PubMed connector's legal notice (parts 1 and 2, last sections).
