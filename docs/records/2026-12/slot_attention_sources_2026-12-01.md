> **Note by the session that committed this record, 1 December 2026** (not part of the Fable pass's text): committed at
> the owner's request ("4-5. yes"), with decision 9.158's rulings (13) to (19), which cite it. The pass wrote this report
> in the session's scratch space. Its saved pages, the `pages/` of the text below, each with a sidecar giving address,
> time and SHA-256, are in `data/raw/public_pages/fable_passes_2026-12-01/slot_attention/pages/`, which git does not
> track; its progress log is `slot_attention_sources_2026-12-01.progress.md`. Both are as the pass wrote them, apart
> from the model's version name. Of the draft `docs/references.bib` entries of section 6, `lee2019settransformer` and
> `jia2023improving` were added to that file in the same commit, under the route for conference papers Crossref does
> not hold that the owner approved the same day; the other three works already had entries (`locatello2020slot`, the
> key the file keeps in place of the draft's `locatello2020slotattention`, `jain2019attention` and
> `wiegreffe2019attention`), whose notes were extended with what this pass read.

# Slot attention / PMA / attention-explanation source check (Fable pass, 1 December 2026)

Pass on Fable. Nothing in the repository was edited. All pages are in `pages/` with a
`.json` sidecar (address, time, SHA-256) written by `experiments/read_public_page.py`; quotes below were read on the
text extracted from the saved PDFs (`pdftotext`; `*.flow.txt` is reading order, `*.txt` is layout). Line breaks and
hyphenation inside quotes are joined; symbols lost by the extraction are restored only where marked [..].

## 0. Sources read, venue and peer-review status

| Work | Full text read | Venue, first source | Venue, second source | Peer review |
|---|---|---|---|---|
| Locatello et al. 2020, Slot Attention | NeurIPS proceedings PDF (`7c1709f3be36e2d2.pdf`) and arXiv 2006.15055v2 (`ff310f9ee610ce0b.pdf`) | proceedings.neurips.cc page: "Advances in Neural Information Processing Systems", vol. 33, pp. 11525-11538, 2020 (`7c6379b0783b2c82.html`) | OpenAlex: conference-paper, source "neural information processing systems", vol. 33, 11525-11538 (`37b28e85fc0c4eba.txt`); arXiv comment "NeurIPS 2020" | programme-committee reviewed (NeurIPS main proceedings) |
| Lee et al. 2019, Set Transformer | PMLR PDF (`965aee34a80935c7.pdf`) | proceedings.mlr.press/v97/lee19d.html: ICML, PMLR 97:3744-3753, 2019 (`b6a87ffbc62d4710.html`) | OpenAlex: conference-paper, "International Conference on Machine Learning", 2019-05-24 (`b1516e169d9f0987.txt`) | reviewed (ICML) |
| Jain & Wallace 2019 | ACL Anthology PDF (`3750735a8bfd5f7d.pdf`) | Crossref DOI 10.18653/v1/N19-1357: NAACL-HLT 2019 vol. 1, pp. 3543-3556 (`96b855e0ea4dde81.txt`) | OpenAlex (`82b28ca8bdda6afa.txt`); ACL Anthology page (`013705a1fcb41c63.html`) | reviewed (NAACL main) |
| Wiegreffe & Pinter 2019 | ACL Anthology PDF (`874e427b9a56ce57.pdf`) | Crossref DOI 10.18653/v1/D19-1002: EMNLP-IJCNLP 2019, pp. 11-20 (`7d6d2b29dd18b002.txt`) | OpenAlex (`8ab351f433be058c.txt`); ACL Anthology page (`7609d1c13b450b2b.html`) | reviewed (EMNLP main) |
| Jia, Liu & Huang 2023, BO-QSA | arXiv 2210.08990v2 PDF (`2fb43cc4f8aeed95.pdf`), whose running head reads "Published as a conference paper at ICLR 2023" | iclr.cc/virtual/2023/poster/11686: "ICLR Poster", creditText "ICLR 2023", authors Baoxiong Jia, Yu Liu, Siyuan Huang (`093014f4f2cf3bb5.html`) | OpenAlex: conference-paper, "International Conference on Learning Representations", landing page openreview.net/forum?id=_-FN9mJsgg (`52d060a330e2e377.txt`); arXiv comment "Published as a conference paper at ICLR 2023" | reviewed (ICLR 2023 poster). The paper EXISTS as the session named it. |
| Kipf et al. 2022, SAVi (supporting) | arXiv 2111.12594 PDF (`ac7cae9602bf0e3b.pdf`) | arXiv comment "Published at ICLR 2022" (`d74e503da0a2f550.html`) | cited as ICLR 2022 in Jia et al.'s reference list | venue rests on the arXiv comment plus a citing paper; not confirmed on iclr.cc or OpenReview in this pass |
| McFee, Salamon & Bello 2018 (Q5) | arXiv 1804.10070v2 PDF (`70b4c7323683e80c.pdf`), headed "IEEE Transactions on Audio, Speech and Language Processing, in press, 2018" | OpenAlex: IEEE/ACM TASLP 26(11):2180-2193, doi 10.1109/taslp.2018.2858559 (`68a07788e394ed46.txt`) | Crossref DOI 10.1109/TASLP.2018.2858559, read on the third try after two 429 answers (`fd73b5d49ec03c53.txt`); arXiv PDF header names the journal, "in press" | reviewed journal; the text read is the arXiv author version, not the IEEE version of record |

Refusals and failures (all respected, none worked around):
- `dblp.org` (exempt from robots, not from the human check): search API twice and `rec/conf/iclr/JiaLH23.html` once
  answered HTTP 202, a check that the visitor is human. Not read.
- `openreview.net/forum?id=_-FN9mJsgg` redirected to `/challenge` ("Verifying your browser"), and
  `api2.openreview.net/notes?forum=_-FN9mJsgg` served the same challenge page. Not read. The two saved files
  `c0313d46...html` and `d27885f0a231c618.html` are the challenge page only and hold no content.
- Crossref holds no record for the NeurIPS 2020, PMLR 97 or ICLR 2023 papers (bibliographic searches saved as
  `cde92aa70bee96ce.txt`, `ecf3fc45fa7f35ee.txt`, `53ca6f37006dd475.txt`): these venues register no Crossref DOI
  for those years. So the CLAUDE.md route "Crossref, confirmed against OpenAlex" is only available for the two ACL
  papers; for the other three the fields below are from the proceedings' own page confirmed against OpenAlex, and the
  draft `note` says so. This is a gap in the rule as written and is the owner's to settle.
- No page carried text addressed to an AI assistant.

## 1. Locatello et al. 2020, Slot Attention (NeurIPS proceedings PDF)

(a) Initialisation: one shared learned Gaussian, sampled independently per slot.
- Algorithm 1 caption: "We initialize the slots by sampling their initial values as independent samples from a
  Gaussian distribution with shared, learnable parameters [mu in R^Dslots] and [sigma in R^Dslots]."
- Sec. 2.1: "Slots are initialized at random and thereafter refined at each iteration t = 1 . . . T to bind to a
  particular part (or grouping) of the input features. Randomly sampling initial slot representations from a common
  distribution allows Slot Attention to generalize to a different number of slots at test time."
- Related work, on the alternative: "Most related approaches, including DiffPool [61], Set Transformers [53], DSPN
  [31], and DETR [59] use a learned per-element initialization (i.e., separate parameters for each set element),
  which prevents these approaches from generalizing to more set elements at test time."

(b) Softmax axis and renormalisation.
- "Slot Attention uses dot-product attention [19] with attention coefficients that are normalized over the slots,
  i.e., the queries of the attention mechanism. This choice of normalization introduces competition between the
  slots for explaining parts of the input."
- Algorithm 1, line 7: "attn = Softmax ([1/sqrt(D)] k(inputs) . q(slots)^T, axis='slots')  # norm. over slots".
- "In other words, the normalization ensures that attention coefficients sum to one for each individual input
  feature vector, which prevents the attention mechanism from ignoring parts of the input. To aggregate the input
  values to their assigned slots, we use a weighted mean as follows: updates := W^T . v(inputs) where
  W_{i,j} := attn_{i,j} / sum_{l=1..N} attn_{l,j}."
- "The weighted mean helps improve stability of the attention mechanism (compared to using a weighted sum) as in our
  case the attention coefficients are normalized over the slots."

(c) Update and iterations.
- "The aggregated updates are finally used to update the slots via a learned recurrent function, for which we use a
  Gated Recurrent Unit (GRU) [21] with Dslots hidden units. We found that transforming the GRU output with an
  (optional) multi-layer perceptron (MLP) with ReLU activation and a residual connection [22] can help improve
  performance. Both the GRU and the residual MLP are applied independently on each slot with shared parameters."
- "In our experiments we set the number of iterations to T = 3." Algorithm 1 line 10: "slots += MLP (LayerNorm
  (slots))  # optional residual MLP (per slot)". Note the paper calls the MLP optional.
- T is fixed in training but was varied at test: "we investigate to what degree our model generalizes when using more
  Slot Attention iterations at test time, while being trained with a fixed number of T = 3 iterations."

(d) Symmetry and slot identity.
- Abstract: "These slots are exchangeable and can bind to any object in the input by specializing through a
  competitive procedure over multiple rounds of attention."
- "We identify two key properties of Slot Attention: (1) permutation invariance with respect to the input (i.e., the
  output is independent of permutations applied to the input and hence suitable for sets) and (2) permutation
  equivariance with respect to the order of the slots (i.e., permuting the order of the slots after their
  initialization is equivalent to permuting the output of the module)." Proposition 1 states it formally; "The proof
  is in the supplementary material" (the supplement was not read in this pass).
- "The permutation equivariance property is important to ensure that slots learn a common representational format
  and that each slot can bind to any object in the input."
- Introduction: "slots produced by Slot Attention do not specialize to one particular type or class of object, which
  could harm generalization. Instead, they act akin to object files [14], i.e., slots use a common representational
  format: each slot can store (and bind to) any object in the input."
- The paper does not use the words "identity" or "meaning" for a slot index. What it states is the above: slots are
  exchangeable, equivariant to reordering, and do not specialise to a type or class.

(e) Number of slots.
- "Even though the number of slots in Slot Attention can be set to a different value for each input example, we use
  the same value K for all examples in the training set to allow for easier batching." So K was held fixed in
  training as a convenience, not because the module requires it.
- "For this experiment, we increase the number of slots from K = 7 (training) to K = 11 at test time."
- "Slot Attention can naturally handle more objects at test time by changing the number of slots."

## 2. Lee et al. 2019, Set Transformer (PMLR 97 PDF)

- Attention (Sec. 2.2): "An attention function Att(Q, K, V) is a function that maps queries Q to outputs using n_v
  key-value pairs [...] Att(Q, K, V; w) = w(QK^T)V. The pairwise dot product QK^T [in R^{n x n_v}] measures how
  similar each pair of query and key vectors is, with weights computed with an activation function w. The output
  w(QK^T)V is a weighted sum of V where a value gets more weight if its corresponding key has larger dot product with
  the query." and "Unless otherwise specified, we use a scaled softmax w_j(.) = softmax(./sqrt(d))".
- MAB: "MAB(X, Y) = LayerNorm(H + rFF(H)), where H = LayerNorm(X + Multihead(X, Y, Y; w))".
- PMA (Sec. 3.2): "A common aggregation scheme in permutation invariant networks is a dimension-wise average or
  maximum of the feature vectors (cf. Section 1). We instead propose to aggregate features by applying multihead
  attention on a learnable set of k seed vectors S [in R^{k x d}]. Let Z [in R^{n x d}] be the set of features
  constructed from an encoder. Pooling by Multihead Attention (PMA) with k seed vectors is defined as
  PMA_k(Z) = MAB(S, rFF(Z))."
- "Note that the output of PMA_k is a set of k items. We use one seed vector (k = 1) in most cases, but for problems
  such as amortized clustering which requires k correlated outputs, the natural thing to do is to use k seed vectors."
  and, in the clustering experiment, "We used four seed vectors for the PMA (S [in R^{4 x d}]) so that each seed
  vector generates the parameters of a cluster."
- Relation to plain attention pooling: "PMA with k = 1 seed vector and single-head attention roughly corresponds to
  these previous approaches" (the approaches being attention-weighted sum pooling of Yang et al. 2018 and Ilse et al.
  2018).

What the paper does NOT say:
- It never names the axis of the softmax. The axis follows from the definition (the softmax of QK^T weights the
  values V, one weight per key for each query, "a weighted sum of V"), i.e. each seed's weights are normalised over
  the n set elements; but the sentence "normalised over the set elements" is not in the paper. The explicit statement
  of the contrast is in Kipf et al. 2022 (SAVi): "Different from a regular cross-attention mechanism (e.g. Vaswani et
  al., 2017) which is normalized over the inputs, Slot Attention encourages decomposition of the input into multiple
  slots via softmax-normalization over the output (i.e. the slots)".
- It says nothing about seeds "competing" or "not competing" for elements, and does not use the word "identity".
  That seeds are separate learned parameters per output is stated here ("learnable set of k seed vectors") and by
  Locatello et al. ("a learned per-element initialization (i.e., separate parameters for each set element)").
- Caution for the session's design: PMA as defined is not a bare attention-weighted mean. By the MAB definition its
  output is LayerNorm(H + rFF(H)) with H = LayerNorm(S + Multihead(S, rFF(Z), rFF(Z))): multi-head, with the seed
  added back as a residual, two layer norms and a row-wise feed-forward layer. Only the k = 1, single-head case
  "roughly corresponds" to attention-weighted sum pooling. An exact "output = sum_i a_i v_i" is a simplification of
  PMA, not PMA.

## 3. Fixed slot identity through learned per-slot queries

Jia, Liu & Huang, "Improving Object-centric Learning with Query Optimization", ICLR 2023 (poster). Exists; venue
confirmed on iclr.cc and OpenAlex (section 0). Read on arXiv v2, the camera-ready.
- On random initialisation: "First, with slots randomly initialized each time, the object-centric representations
  obtained by these models do not necessarily bind to object concepts (Kipf et al., 2022). Intuitively, such
  randomness leads to undesired scenarios where slots with similar initializations compete for objects on different
  images."
- "However, as argued by Kipf et al. (2022), such random initializations provide no hint on the notion of object and
  no means for controllably probing concepts from the model. [...] leaving a limited possibility for slots to bind to
  specific concepts and be leveraged as generalizable representations."
- The proposal: "More importantly, instead of sampling from a learnable Gaussian distribution, we propose to directly
  learn the slot initializations as queries. With these learnable representations, we eliminate the ambiguous
  competitions between slots and provide a better chance for them to bind to specific object concepts."
- The claim on identity, as hedged by the authors: "More importantly, our learned model exhibits concept-binding
  effects where visual concepts are attached to specific slot queries. With a fixed number of initialized slots, our
  model is limited to handling a fixed maximum number of objects in the inputs." and (Appendix) "This shows the
  potential of the slots in our BO-QSA for binding specific concepts on object properties (e.g. colors, contours, and
  spatial positions). Although we can not control which concepts to learn, these results are important indicators
  that our learned initialization queries could potentially be generalizable concept probes."
- Note three things for the session: (i) the paper still normalises attention over slots, so its slots still compete;
  it changes the initialisation only. (ii) Its wording is "better chance", "potential", "we can not control which
  concepts to learn": learned queries make a consistent per-slot meaning possible and observed, not guaranteed.
  (iii) It confirms the trade stated by Locatello et al.: learned per-slot queries fix the number of slots.

Kipf et al. 2022, "Conditional Object-Centric Learning from Video" (ICLR 2022 per its arXiv comment), the plainest
sentence found that slot order carries nothing: "the ordering of the slots carries no information and they can be
freely permuted (in a consistent manner across all time steps) without changing the model output." It also names both
initialisers: "we either randomly initialize slots by sampling from a Gaussian distribution independently for each
video (both at training and at test time), or by learning a set of initial slot vectors."

No source read says in so many words "slot k has no consistent identity across inputs". The nearest statements are
Locatello et al. ("exchangeable", "do not specialize to one particular type or class of object", "each slot can
store (and bind to) any object"), Kipf et al. ("the ordering of the slots carries no information") and Jia et al.
("with slots randomly initialized each time, [the representations] do not necessarily bind to object concepts").

## 4. The "attention is (not) not explanation" debate

Jain & Wallace 2019 (NAACL).
- Central claim (abstract): "we perform extensive experiments across a variety of NLP tasks that aim to assess the
  degree to which attention weights provide meaningful 'explanations' for predictions. We find that they largely do
  not. For example, learned attention weights are frequently uncorrelated with gradient-based measures of feature
  importance, and one can identify very different attention distributions that nonetheless yield equivalent
  predictions. Our findings show that standard attention modules do not provide meaningful explanations and should
  not be treated as though they do."
- Model setting (Sec. 2): one attention layer over the outputs of an encoder, then one dense layer. "an encoder Enc
  consumes the embedded tokens in order, producing T m-dimensional hidden states: h = Enc(x_e) [...] We
  predominantly consider a Bi-RNN as the encoder module, but for completeness we also analyze convolutional and
  (unordered) 'average embedding' variants." Attention is "[alpha-hat] = softmax(phi(h, Q))" with additive or scaled
  dot-product similarity, and "a dense layer Dec with parameters theta consumes a weighted instance representation
  and yields a prediction y-hat = sigma(theta . h_alpha), where h_alpha = sum_{t=1..T} alpha-hat_t . h_t". The
  appendix gives the 'average' encoder as "a projection size of 256 with ReLU activation on the output of the
  projection matrix", i.e. a pointwise, non-contextual map per token. No Transformer, no stacked or multi-head
  attention: "We restrict ourselves to comparatively simple instantiations of attention mechanisms".
- So the object of the paper is exactly a single attention pooling whose output is the attention-weighted mean of the
  encoder states. What varies is the encoder beneath it.
- The conclusions are tied to the recurrent encoder: "neither property is consistently observed by standard
  attention mechanisms [...] when RNN encoders are used"; "We thus caution against using attention weights to
  highlight input tokens 'responsible for' model outputs and constructing just-so stories on this basis,
  particularly with complex encoders."; "the relationship between this and attention is not obvious, at least for
  RNN encoders."
- With the non-contextual encoder the first finding weakens: "In contrast, gradients in 'average' embedding based
  models show very high degree of correspondence with attention weights - on average across corpora, correlation
  between LOO scores and attention weights is ~0.375 points higher for this encoder, compared to the BiLSTM. These
  results suggest that, in general, attention weights do not strongly or consistently agree with such feature
  importance scores in models with contextualized embeddings."
- The second finding (counterfactual weights) is stated for the BiLSTM in the main text; the paper says plots "using
  all encoders are available online", which this pass did not read. So whether adversarial attention distributions
  were as easy to find for the average encoder is NOT established here.
- Stated limits: "these adversarial weights may themselves be unlikely under the attention module parameters";
  "we have only considered a handful of attention variants"; "we have not considered seq2seq tasks".

Wiegreffe & Pinter 2019 (EMNLP-IJCNLP).
- Central claim (abstract): "We challenge many of the assumptions underlying this work, arguing that such a claim
  depends on one's definition of explanation, and that testing it needs to take into account all elements of the
  model. We propose four alternative tests to determine when/whether attention can be used as explanation [...] We
  show that even when reliable adversarial distributions can be found, they don't perform well on the simple
  diagnostic, indicating that prior work does not disprove the usefulness of attention mechanisms for
  explainability."
- Conclusion: "Whether or not attention is explanation depends on the definition of explainability one is looking
  for: plausible or faithful explanations (or both). [...] However, we have confirmed that adversarial distributions
  can be found for LSTM models in some classification tasks, as originally hypothesized by Jain and Wallace. This
  should provide pause to researchers who are looking to attention distributions for one true, faithful
  interpretation of the link their model has established between inputs and outputs."
- Model setting: "We use a single-layer bidirectional LSTM with tanh activation, followed by an additive attention
  layer (Bahdanau et al., 2014) and softmax prediction, which is equivalent to the LSTM setup of Jain and Wallace."
  and "we focus on experimenting with the binary classification subset of their tasks, and on models with an LSTM
  architecture (Hochreiter and Schmidhuber, 1997), the only one the authors make firm conclusions on." One attention
  layer again. Their diagnostic is a non-contextual model: "replacing the main setup's LSTM and attention parameters
  with a token-level affine hidden layer with tanh activation (forming an MLP), and forcing its output scores to be
  weighted by a pre-set, per-instance distribution".
- A point that bears on any scalar read-out, single pooling included: "attention scores are used as providing an
  explanation; not the explanation. The final layer of an LSTM model may easily produce outputs capable of being
  aggregated into the same prediction in various ways [...] This mathematically flexible production capacity is
  particularly evident in binary classifiers, where prediction is reduced to a single scalar, and an average instance
  [...] might contain 179 tokens, i.e. 179 scalars to be aggregated."

Bearing on the session's argument (C6). Neither paper states that in an attention-weighted mean each element's
contribution a_i v_i is exact by construction; neither discusses decomposing the pooled vector into a_i v_i terms at
all. Both ask whether the weights a_i alone explain the prediction. What the sources do support:
- The debate is NOT about "attention inside recurrent or deeper encoders". Both papers test one attention pooling
  layer placed on top of an encoder. The session's sentence should be: the weights fail as explanation mainly because
  the pooled values come from a contextual (recurrent) encoder, so the value at position t is not a function of token
  t alone.
- Jain & Wallace's own non-contextual ('average', pointwise projection) encoder is the closest tested analogue of a
  pointwise per-node map followed by attention pooling, and there the agreement between weights and leave-one-out
  importance was much higher. This supports the direction of the session's argument, as an empirical finding, for
  the first of their two tests only.
- The following is this pass's reasoning, not from either paper. Exactness of sum_i a_i v_i as a decomposition of the
  pooled value holds only if the read-out is the bare weighted mean (not full PMA, section 2). Even then (i) the
  explanation is a_i v_i, not a_i: a large weight on a near-zero value contributes nothing; (ii) a_i depends on every
  other member through the softmax denominator, so removing a member changes the others' weights and the
  leave-one-out effect is not a_i v_i; (iii) Wiegreffe & Pinter's point stands for a scalar output: many weightings
  give the same scalar, so the decomposition is exact but not unique as an account of why; (iv) anything nonlinear
  after the pooling (here the noisy-OR link) makes contributions to the final probability non-additive again.

## 5. Softmax-weighted pooling between mean and max (optional)

McFee, Salamon & Bello 2018, "Adaptive pooling operators for weakly labeled sound event detection", IEEE/ACM
Transactions on Audio, Speech, and Language Processing 26(11):2180-2193 (venue from Crossref and OpenAlex; text
read on arXiv 1804.10070v2, the author version). Eq. (8) is the softmax-weighted average with weights exp(alpha . p(Y|x)) / sum_z
exp(alpha . p(Y|z)): "Treating alpha as a free parameter to be learned along-side the model parameters theta allows
eq. (8) to automatically adapt to and interpolate between different pooling behaviors. For example, when alpha = 0,
eq. (8) reduces to an unweighted mean (Figure 1, center); when alpha = 1, eq. (8) simplifies to soft-max pooling eq.
(6); and when alpha -> infinity, eq. (8) approaches the max operator. We therefore refer to the operator in eq. (8)
as auto-pooling." Here alpha is an inverse temperature, and the weights are a softmax of the pooled values themselves
(self-weighted), not of a separate learned score as in attention pooling; with separate keys and values the mean
limit (all scores equal) still holds but the max limit is the value of the highest-scoring element, not the largest
value. That last sentence is this pass's reasoning. One source only; no second paper was sought (optional question).

## 6. Draft `docs/references.bib` entries (drafts for the report only; not added to the repository)

```bibtex
@inproceedings{locatello2020slotattention,
  author    = {Locatello, Francesco and Weissenborn, Dirk and Unterthiner, Thomas and Mahendran, Aravindh and Heigold, Georg and Uszkoreit, Jakob and Dosovitskiy, Alexey and Kipf, Thomas},
  title     = {Object-Centric Learning with Slot Attention},
  booktitle = {Advances in Neural Information Processing Systems},
  volume    = {33},
  pages     = {11525--11538},
  year      = {2020},
  url       = {https://proceedings.neurips.cc/paper/2020/hash/8511df98c02ab60aea1b2356c013bc0f-Abstract.html},
  note      = {Not in PubMed and not in Crossref (NeurIPS 2020 registers no Crossref DOI; searched 1 December 2026). Fields from the NeurIPS proceedings page, confirmed against OpenAlex. Full text read on the proceedings PDF, 1 December 2026; the supplement (proof of Proposition 1) was not read. Peer reviewed (NeurIPS 2020).}
}
@inproceedings{lee2019settransformer,
  author    = {Lee, Juho and Lee, Yoonho and Kim, Jungtaek and Kosiorek, Adam and Choi, Seungjin and Teh, Yee Whye},
  title     = {Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks},
  booktitle = {Proceedings of the 36th International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {97},
  pages     = {3744--3753},
  year      = {2019},
  publisher = {PMLR},
  url       = {https://proceedings.mlr.press/v97/lee19d.html},
  note      = {Not in PubMed and not in Crossref (PMLR registers no DOI; searched 1 December 2026). Fields from the PMLR page, confirmed against OpenAlex (which has the venue and date but no pages). Full text read on the PMLR PDF, 1 December 2026. Peer reviewed (ICML 2019).}
}
@inproceedings{jain2019attention,
  author    = {Jain, Sarthak and Wallace, Byron C.},
  title     = {Attention is not Explanation},
  booktitle = {Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers)},
  pages     = {3543--3556},
  year      = {2019},
  address   = {Minneapolis, Minnesota},
  publisher = {Association for Computational Linguistics},
  doi       = {10.18653/v1/N19-1357},
  note      = {Not in PubMed. Fields from Crossref, confirmed against OpenAlex. Full text read on the ACL Anthology PDF, 1 December 2026; the online supplementary plots for the non-recurrent encoders were not read. Peer reviewed (NAACL-HLT 2019).}
}
@inproceedings{wiegreffe2019attention,
  author    = {Wiegreffe, Sarah and Pinter, Yuval},
  title     = {Attention is not not Explanation},
  booktitle = {Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)},
  pages     = {11--20},
  year      = {2019},
  address   = {Hong Kong, China},
  publisher = {Association for Computational Linguistics},
  doi       = {10.18653/v1/D19-1002},
  note      = {Not in PubMed. Fields from Crossref, confirmed against OpenAlex. Full text read on the ACL Anthology PDF, 1 December 2026. Peer reviewed (EMNLP-IJCNLP 2019).}
}
@inproceedings{jia2023improving,
  author    = {Jia, Baoxiong and Liu, Yu and Huang, Siyuan},
  title     = {Improving Object-centric Learning with Query Optimization},
  booktitle = {International Conference on Learning Representations},
  year      = {2023},
  url       = {https://openreview.net/forum?id=_-FN9mJsgg},
  note      = {Not in PubMed and not in Crossref (ICLR registers no DOI; searched 1 December 2026). Fields from the ICLR 2023 virtual site (iclr.cc/virtual/2023/poster/11686), confirmed against OpenAlex. Full text read on arXiv 2210.08990v2, which is headed "Published as a conference paper at ICLR 2023", 1 December 2026. OpenReview and dblp answered with a check that the visitor is human and were not read. Peer reviewed (ICLR 2023, poster).}
}
```
Kipf et al. 2022 and McFee et al. 2018 are quoted above in support only; no entry is drafted for Kipf (venue not
confirmed from a second index) and none for McFee et al., an optional source read only in its author version; its Crossref and OpenAlex records are saved
if the session wants one.

## 7. The session's claims

| Claim | What the source says | Verdict |
|---|---|---|
| C1: all slots sampled from one shared learned Gaussian, so slots are exchangeable and slot k has no fixed meaning across inputs | Locatello: "independent samples from a Gaussian distribution with shared, learnable parameters"; "These slots are exchangeable"; "slots produced by Slot Attention do not specialize to one particular type or class of object"; "each slot can store (and bind to) any object in the input". Kipf 2022: "the ordering of the slots carries no information". | Holds. The words "no fixed meaning across inputs" are the session's; the sources say exchangeable, equivariant to reordering, and not specialised to a type or class. |
| C2: the softmax is over slots, so slots compete for each input; the update is a weighted mean over inputs | "attention coefficients that are normalized over the slots, i.e., the queries [...] introduces competition between the slots for explaining parts of the input"; "we use a weighted mean" with W_{i,j} = attn_{i,j} / sum_l attn_{l,j} | Holds. |
| C3: slots refined over a fixed number of iterations with a GRU and a residual MLP | "we use a Gated Recurrent Unit (GRU)"; "an (optional) multi-layer perceptron (MLP) with ReLU activation and a residual connection"; "we set the number of iterations to T = 3" | Holds, with two qualifications: the MLP is "optional", and T is fixed in training but was raised at test ("more Slot Attention iterations at test time, while being trained with a fixed number of T = 3"). |
| C4: number of slots fixed in training, changeable at test time | "Even though the number of slots in Slot Attention can be set to a different value for each input example, we use the same value K for all examples in the training set to allow for easier batching"; "we increase the number of slots from K = 7 (training) to K = 11 at test time" | Holds; fixed in training by choice (batching), not by necessity. |
| C5a: PMA uses learnable seed vectors as queries | "applying multihead attention on a learnable set of k seed vectors S"; "PMA_k(Z) = MAB(S, rFF(Z))" | Holds. |
| C5b: with the softmax over set elements | Set Transformer: "w(QK^T)V is a weighted sum of V where a value gets more weight if its corresponding key has larger dot product with the query"; "scaled softmax". Axis never named. Kipf 2022: "a regular cross-attention mechanism (e.g. Vaswani et al., 2017) which is normalized over the inputs". | Holds by the definition; not stated in so many words in the Set Transformer paper. |
| C5c: so pooled outputs have fixed identity and do not compete for elements | Set Transformer: "each seed vector generates the parameters of a cluster". Locatello on Set Transformers: "a learned per-element initialization (i.e., separate parameters for each set element)". Nothing on competition. | Fixed per-output parameters: holds. "Fixed identity" and "do not compete": not stated; they are inferences from the definition. Also PMA is not a bare weighted mean (seed residual, layer norms, rFF, multiple heads). |
| C6a: the debate concerns attention inside recurrent or deeper encoders | Jain & Wallace: one attention layer over encoder states, "h_alpha = sum_t alpha_t . h_t", then a dense layer; encoders Bi-RNN (main), CNN, 'average' projection. Wiegreffe & Pinter: "a single-layer bidirectional LSTM [...] followed by an additive attention layer". | Does not hold as worded. Both test a single attention pooling on top of an encoder; no deeper or stacked attention. What does hold: conclusions are tied to recurrent (contextual) encoders ("at least for RNN encoders", "particularly with complex encoders"). |
| C6b: there, weights need not reflect a token's contribution | "attention weights do not strongly or consistently agree with such feature importance scores in models with contextualized embeddings"; with the 'average' encoder correlation with LOO is "~0.375 points higher" | Holds, and the non-contextual case supports the session's direction for the correlation test. The counterfactual-weights test for non-recurrent encoders was not read (online supplement). |
| C6c: in a single weighted-mean pooling each element's contribution a_i v_i is exact by construction | Neither paper addresses it. Nearest: W&P, "attention scores are used as providing an explanation; not the explanation [...] 179 scalars to be aggregated"; J&W, "one cannot conclude that the model made a particular prediction because it attended over inputs in a specific way". | Not stated in either paper. It is arithmetic for a bare weighted mean, but it concerns a_i v_i rather than a_i, is not a leave-one-out effect (the softmax couples the weights), is not unique for a scalar output, and stops being additive after the noisy-OR. See section 4. |
