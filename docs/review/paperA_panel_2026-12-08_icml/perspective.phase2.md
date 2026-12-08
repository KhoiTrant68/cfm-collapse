contract_role: perspective
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "a replication measurement uses a threshold, calibration or interval that does not answer the question the text attaches to it"
Basis: the privacy framing is well hedged (S1 to S6), but the CIFAR-10 copy and blend measurements do not answer the leakage questions the text attaches to them (W1, W2), qualifications a privacy reader needs sit only in the appendix (W3), and several cross-field implications are under-substantiated (W4 to W8).

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

**Perspective Review Report (Peer Reviewer 3).** This card scores D4 only; panel conditions and the editorial decision are left to the synthesizer.

### Reviewer Identity

Peer Reviewer 3, perspective seat (Reviewer Configuration Card #4): a privacy and security researcher working on training-data memorisation, extraction and membership-inference attacks on diffusion models, copy-detection replication audits and differentially private generative training. I did not check the proofs or the ODE arguments (Reviewer 1's remit) or convergence precedence and generative realism (Reviewer 2's). As an outsider to flow-matching theory I may weigh practical harm more heavily than the paper's intended readers would.

### Confidence Score

4 for the replication-measurement, threat-model and data-holder points. I offer no confidence on the theorems, which I did not verify. Confidence is a scope disclosure only.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

No venue criteria were resolved for this panel (my Phase 1 records `criteria_binding_unavailable`), so this table makes no claim of conformance with formal ICML criteria. Its one row is the contract dimension I score.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | sprint contract reviewer/reviewer_full/v2, dimension D4 | PARTLY_MEETS | the anchors under S1 to S6 and W1 to W8 | Disclaimers, label-granularity scope and the dual-use statement are sound; the image replication measurements and several cross-field implications are under-qualified | theorems not checked; details of Carlini et al. (2023), Somepalli et al. (2023a) and Jain et al. (2025) recalled, not re-read in this session | yes: it sets my D4 score (warn) |

### Summary Assessment

Read from privacy and security, this is a carefully hedged theory paper with a useful negative result. For the exact conditional flow-matching field with positive priors, label noise, label averaging, negative guidance and bounded guidance schedules only reweight the training records, while signed combinations of three or more fields, such as the conjunction of compositional generation, can return blends of two records with positive probability. The framing is mostly right. The main text denies that any result orders a trained sampler's leakage below the exact field's, rejects an atomless endpoint law as evidence against replication, separates per-record noised labels from shared class or text labels, and points to private training for guarantees; the Impact Statement reads as neither a guarantee nor an attack recipe. My concerns lie on the bridge to the replication and membership literature. The CIFAR-10 inpainting measurements score whole images although the query supplies half of each, and the blend share has no non-member null. The main text omits the appendix finding that most off-support samples are still perceptual copies. Leakage and blends are not placed in a threat model in the main text, and the data-holder audience has no stated use. The ratio-criterion definition, the mitigation attribution and the treatment of duplicates also need tightening. None of this touches the theorems. All of it can be fixed by rewriting, by analyses of the stored samples and by sampling runs on non-member queries. I score D4 warn.

### Strengths

Ordered by how much they matter to a privacy or security reader.

### S1: The results are never offered as a privacy guarantee

The introduction says the theorems concern the regression target, not a trained sampler, and that no result orders a trained sampler's leakage below the exact field's; the abstract ends on the same note. The Impact Statement concludes that label noise, label averaging, negative guidance and bounded schedules give no guarantee against replication, and it points to private training for formal guarantees. This is the right default: a support statement about an idealised field cannot certify a deployed model, and the paper never lets it.

- **Evidence Anchor**: text: Section 1, "No result here orders the leakage of a trained sampler below that of the exact field."

### S2: An atomless endpoint law is correctly denied privacy meaning

Section 6 anticipates the most tempting misreading, that Lipschitz networks have no endpoint atoms and therefore cannot copy, and rejects it: an atomless law can put almost all its mass within any distance of the atoms, which is what replication criteria measure. This is exactly the distinction between exact support and near-copies that extraction audits rely on.

- **Evidence Anchor**: text: Section 6, "Nor is an atomless law evidence against replication: it can put almost all its mass within any distance δ of the atoms"

### S3: Label granularity is scoped in the main text

The per-record identifying-label regime (Gaussian noise on a label that identifies each record) is separated from classifier-free guidance on shared class or text labels, and the paper says its results do not show that such guidance only reweights; Theorem B.7 for shared labels is described as local. Deployment readers can therefore tell which systems the theorems speak to. The identifying-label regime is also an apt choice for privacy: conditioning on a degraded copy of a record, or on a caption specific to one image, is where trained models are most exposed.

- **Evidence Anchor**: text: Section 1, "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels"

### S4: The copy threshold is calibrated rather than borrowed

Appendix F.1 notes that the SSCD threshold of 0.5 was set for full-resolution photographs, calibrates it against CIFAR-10 test images that are in no training draw, reports the 95%, 99% and 99.9% quantiles of that null, sweeps the threshold from 0.3 to 0.95 and says where the conclusion holds and where it does not. Many replication audits apply 0.5 without such a check. The machinery is already in place, so the extra nulls I ask for in W1 and W2 are cheap.

- **Evidence Anchor**: text: Appendix F.1 (The copy threshold), "The threshold 0.5 was set for full-resolution photographs, not for upsampled 32 × 32 images"

### S5: Endpoint noise is not mistaken for a privacy mechanism

The Impact Statement observes that moving the support with endpoint noise does not hide the source record and is averaged away by repeated queries, and it defers formal protection to private training (Dockhorn et al., 2023); Appendix A.1 quantifies the averaging. This is the standard argument against ad hoc output noise, and it is stated correctly.

- **Evidence Anchor**: text: Impact Statement, "does not by itself hide the source record and is averaged away by repeated queries"

### S6: The dual-use statement names what an adversary would need

The Impact Statement says that which record the exact field returns, and with which probability, follows from the query, the bandwidth and the training labels, so a data holder needs all three and so would an adversary. It also says that the composition risk is not shown for deployed samplers, because trained velocity networks miss the blends. Read as a security reviewer, this is neither an attack recipe (exploiting it needs the training labels, the bandwidth and a sampler that follows the exact field, which the paper's own networks do not) nor a claimed defence.

- **Evidence Anchor**: text: Impact Statement, "a data holder needs all three to rank the records, and so would an adversary"

### Weaknesses

All eight are Minor by decision impact. None touches the theorems, and each can be fixed by rewriting, by analyses of stored samples or by sampling on non-member queries. Together they are why D4 scores warn rather than pass.

### W1: The inpainting copy test scores the half of the image that the query supplies

In the CIFAR-10 experiments the label is the top half of a training image and samples are drawn at 48 training conditions, yet both the off-support criterion and the SSCD copy test are computed on the whole image. In an inpainting threat model the querier already holds the visible half; what leaks is the completed half. SSCD (Pizzi et al., 2022) is built to match copies after crops and other partial edits. If the networks reproduce the visible half of the query, as an inpainting model is trained to (the appendix does not report how closely they do), a whole-image cosine above 0.5 can rest on the half the querier supplied. The held-out null cannot reveal this, because test images share no half with any training image. The whole-image test also merges three events that a privacy reader treats differently:

- echo of the query;
- reconstruction of the queried record's hidden half, which is attribute or reconstruction leakage;
- emission of a different training record, which is replication of that other record and which the exact field allows here (effective atom counts of 2.6 to 74.9 in Table 12).

So the appendix conclusion, that most off-support samples are copies of one training image under a perceptual criterion, does not yet answer the leakage question. Suggested remedy:

- report the off-support and SSCD statistics on the generated half alone;
- say whether the nearest record is the queried one or another record;
- add the member-versus-non-member comparison that inpainting attacks use, with the same networks conditioned on top halves of test images.

As I recall, Carlini et al. (2023), which the manuscript cites, ran such an inpainting attack on CIFAR-10 models, and their design is a natural template.

- **Severity**: Minor
- **Evidence Anchor**: text: Appendix F.1, "the label of an image is its top half (k = 1536)" and "count a sample as a feature-space copy when its cosine similarity to a training image exceeds 0.5"
- **Confidence**: 4 — replication-audit and inpainting-attack design; how far the generated top halves match the query is not reported, so the size of the effect is unknown

### W2: The blend share has no non-member null, and its intervals treat clustered samples as independent

The blend statistic is the share of off-support samples whose SSCD embedding is nearer the nearest pair's pixel average than either endpoint, at cosine above 0.5. It is 0.170, set against at most 0.001 for on-support samples. On-support samples are pixel copies by construction, so they cannot show how often a sample that is neither a copy nor a blend passes the test. A pixel average of two images is a ghosted, lower-contrast double exposure. If SSCD places such images near imperfect generated samples, novel but degraded outputs could land nearer an average than an endpoint without blending anything.

The null that answers the question is the same statistic computed on images known not to blend the pair. Two choices are available: test images, or one network's samples scored against another draw's training images (the three independent draws make this cross-draw null cheap). The test-image calibration is applied to the copy threshold but never to the blend statistic itself, and at the 99% quantile the blend share falls to 0.082 and 0.077.

Separately, the 95% Wilson intervals pool the 768 samples per network as independent draws, although they come from 48 conditions with 16 shared sources each and from three networks. The one per-seed spread reported for a related share, 72–85%, is wider than these intervals. For a statement about networks trained this way, the interval should be taken across networks or conditions.

- **Severity**: Minor
- **Evidence Anchor**: text: Appendix F.1 (A copy-detection check), "against at most 0.001 for on-support ones" and "about one in six looks more like a blend of two"
- **Confidence**: 4 — copy-detection calibration practice; 3 on the interval point, which the methodology seat is better placed to judge

### W3: The main text omits the appendix qualifications a privacy reader needs

Section 7 reports that label-noise networks leave 0.168 and 0.276 of their samples off the training images and that 0.170 of those are nearer a pair average at cosine above 0.5. The introduction turns this into trained label-noise networks producing blend-like outputs. A privacy reader will read off the training images as not copies. For most of these samples, the appendix says the opposite:

- 0.715 and 0.752 of the off-support samples are feature-space copies of a training image;
- the blend share halves at the 99% null quantile.

Reviewers need not read appendices. One sentence in Section 7 would stop the main text from overstating novelty and understating replication: most off-support samples are still perceptual copies of one image, and the blend share depends on the threshold.

- **Severity**: Minor
- **Evidence Anchor**: text: Section 7, "they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images"
- **Confidence**: 4 — direct comparison of Section 7 with Appendix F.1 and Table 10

### W4: The data-holder audience is named without a decision it supports

The introduction addresses the results to a data holder, and Appendix A.1 says the data holder can rank the records the exact field returns for any label. The paper also says, correctly, three things:

- no result orders a trained sampler's leakage below this reference;
- its trained image networks do not follow the reference (slopes of 0.32 to 0.43 at h = 4 against 1 for the exact field, Figure 9 and Table 12);
- an external auditor with black-box access cannot use it, a point made only in the appendix.

That leaves the data holder without a stated action. The ranking is neither an upper bound nor, as far as the paper shows, a predictor of which records a trained model returns. There are two remedies.

1. Narrow the audience sentence.
2. State the use in privacy terms. Under the exact field with distinct atoms, the output equals a_i with probability p_i(h)(y) when record i is in the training set and with probability zero when it is not. So p_i(h)(y) is the true-positive rate at zero false-positive rate of a one-query membership test for an adversary who holds a_i. Carlini et al. (2022) argue that membership audits should report exactly this low-false-positive regime, in the membership threat model of Shokri et al. (2017).

Read that way, the ranking orders the records by their exposure under the idealised model and gives a natural prior for choosing which records to test empirically. The paper could then check on CIFAR-10 whether the records ranked highest are also those the trained networks return.

- **Severity**: Minor
- **Evidence Anchor**: text: Section 1, "a data holder who wants an idealised, memorising-limit reference"
- **Confidence**: 4 — membership-inference evaluation and audit practice

### W5: Leakage and blended outputs are not placed in a threat model in the main text

The main text uses leakage, replication and copying without defining them, and the Impact Statement calls blends combinations of training records without saying under which threat model that is a harm. Appendix A.1 begins an answer: whether a blend leaks depends on the criterion, and an adversary holding a_i recovers a_j = 2z − a_i from an exact midpoint z. But that answer is in the appendix only, and it omits membership: a positive-probability midpoint of a_i and a_j reveals that both records were in the training set, to anyone who can recognise them.

Without a threat model the text cannot say which endpoint is the harmful one. It calls fixed-step sampling no mitigation because RK4 lands on the blend when the field is coded through logits. When the field is coded in the blow-up coordinate, the same sampler leaves the tie for the training atoms, so it returns a verbatim record, which replication audits count as the worse outcome.

Suggested remedy: a short main-text paragraph, or two lines in the Impact Statement, that maps an atom and a blend onto three readings and says which of them mitigation refers to:

- copy or replication criteria;
- reconstruction by an informed adversary (Balle et al., 2022);
- membership disclosure of both records.

- **Severity**: Minor
- **Evidence Anchor**: text: Impact Statement, "are combinations of training records" and "Fixed-step sampling is not a mitigation"
- **Confidence**: 4 — threat modelling for extraction, reconstruction and membership inference

### W6: The ratio criterion attributed to (ℓ2, δ)-extraction needs its exact definition

Section 1 says that an exact midpoint is by construction never flagged by the ratio criterion of the (ℓ2, δ)-extraction of Carlini et al. (2023). Appendix F.1 uses the criterion of Yoon et al. (2023): the nearest training image at most one third as far as the second nearest. For that ratio the claim is immediate, since a midpoint is equidistant from its two endpoints.

As I recall Carlini et al.'s CIFAR-10 criterion, however, it divides the nearest distance by a multiple of the mean distance to the n nearest training images, not by the second-nearest distance. Under that normalisation, a midpoint of a close pair whose other neighbours are far away can score a small ratio, so never flagged is not automatic. Please name the criterion and its constants where the claim is made. The underlying point stands either way and is useful to auditors: distance-ratio criteria can miss a two-record blend that a copy descriptor catches.

- **Severity**: Minor
- **Evidence Anchor**: text: Section 1, "An exact midpoint is by construction never flagged by the ratio criterion of (ℓ2, δ)-extraction"
- **Confidence**: 3 — recalled from Carlini et al. (2023) without re-reading it in this session

### W7: The copy-reduction claim credits four mitigations to one study

The Impact Statement and Appendix A.1 say that four knobs reduce copying in trained models, citing Somepalli et al. (2023a): label noise, label averaging, negative guidance (which I read as w in [−1, 0), the positive-mixture row of Table 1) and bounded nonnegative guidance schedules. As I recall that study, its mitigations randomise the conditioning (noise on text embeddings, random or multiple captions, token randomisation). That supports the label-noise knob. To my knowledge it is not evidence for label averaging, reduced guidance or guidance schedules.

The schedule knob has a closer match in Jain et al. (2025), which the manuscript cites for guidance raising memorisation. Delaying guidance until the trajectory leaves the attraction basin, at a nonnegative strength, is a bounded schedule of bounded variation, which Theorem 5.2 says only reweights the exact field. A variant that applies negative guidance before the switch would change sign and fall outside that class.

Practitioners would benefit from two changes:

1. Attribute evidence per knob, and say "not established" where there is none.
2. Add one sentence making the Jain et al. connection explicit: under the exact field such a schedule leaves the target on the training set, so any reduction in copying it brings comes from the fit. The mitigation literature can test that prediction.

- **Severity**: Minor
- **Evidence Anchor**: text: Impact Statement, "These knobs do reduce copying in trained models (Somepalli et al., 2023a)"
- **Confidence**: 3 — recalled contents of Somepalli et al. (2023a) and Jain et al. (2025), not re-read in this session

### W8: Duplicates and near-duplicates are handled in the mathematics but not drawn out for data holders

Section 5 assumes distinct atoms and merges coincident ones by adding their weights. For a data holder this is the most actionable variable in the paper, and it is left implicit. Under the exact field a record present m times carries m times the weight, so duplicated records dominate the ranking of returned records. That matches what extraction audits report for trained models: as I recall from Carlini et al. (2023), duplicated images are the ones most often extracted. It is also why deduplication is a standard mitigation (Kandpal et al., 2022, for language models).

Near-duplicates matter in the other direction. The midpoint of two near-duplicate records lies off the training set in the paper's sense, yet it is a copy of both under any criterion. Whether a blend is privacy-relevant therefore depends on how far apart the blended records are, which the support statements cannot see; the near-duplicate control of the stress test, at distance 0.02, is the relevant case.

Suggested remedy: one or two sentences in Section 5 or the Impact Statement saying that duplicates add weight to a record's return probability and that a blend of near-duplicates is a copy. For CIFAR-10, add a note on any near-duplicate pairs within each 2000-image draw.

- **Severity**: Minor
- **Evidence Anchor**: text: Section 5, "atoms at one location can be merged by adding their weights"
- **Confidence**: 4 — deduplication and extraction-audit practice

### Detailed Comments

#### Assumption Audit

- **Explicit assumptions**: The paper states five assumptions clearly: the exact field as a memorising-limit reference; Gaussian noise on per-record identifying labels (h > 0) or hard conditioning (h = 0); distinct atoms; positive priors on a common finite support; and constant coefficients. The identifying-label regime is the right one to study for privacy.
- **Implicit assumptions**: Four assumptions are left unstated:
  1. Leaving the training set is treated as the privacy-relevant boundary, although harm is graded by distance, recognisability and what the adversary already holds. Section 6 and Appendix A.1 acknowledge this in part (W5, W8).
  2. The querier is assumed not to hold part of the record already, which is false in the inpainting experiments (W1).
  3. An adversary is assumed to recognise a returned record. The membership reading in W4 makes this explicit.
  4. The exact-field ranking is assumed useful to a data holder although trained networks do not follow it (W4).
- **Paradigmatic assumptions**: Support of the endpoint law is a binary notion. Privacy research instead measures distinguishability (membership advantage, true-positive rate at low false-positive rate), reconstruction error and copy rates against non-member baselines. The paper's results translate cleanly into that vocabulary once the mappings proposed in W4 and W5 are stated.

#### Cross-Disciplinary Connections

- **Parallel research**:
  - Data-copying tests that compare generated samples with held-out data (Meehan et al., 2020; Bhattacharjee et al., 2023) formalise the non-member baseline that W2 asks for.
  - Informed-adversary reconstruction (Balle et al., 2022) is the threat model behind the a_j = 2z − a_i remark.
  - Wen et al. (2024), cited in the manuscript, detect memorised prompts from the magnitude of the text-conditional noise prediction, the conditional-minus-unconditional difference that guidance scales. This bears directly on the guidance results.
  - Work on synthetic-data privacy (Stadler et al., 2022) shows that outputs which are not copies can still leak. That is the general form of the blend question.
- **Borrowing opportunities**: Three readings would help: p_i(h)(y) as a one-query membership signal (W4); the informed-adversary and membership readings of a blend (W5); and merged weights as a duplication effect (W8).
- **Methodological borrowing**: Two practices would help: member-versus-non-member comparisons of the masked region in inpainting (W1), and a held-out or cross-draw null for each reported copy statistic, with results reported at a calibrated low false-positive rate rather than at a fixed cosine (W2).

#### Practical Impact

- **Real-world application**: The introduction already states the most useful practical inference. An intervention that only reweights the exact field leaves the target on the training set, so any copy reduction in a trained network comes from the fit and may shrink as the fit improves. For a developer who adds conditioning noise or schedules guidance to reduce memorisation, this means the effect must be measured on the trained model and may erode with better training. Formal protection needs private training.
- **Implementation feasibility**: The ranking needs the training labels, the bandwidth and the query, so only the data holder can compute it, and only for the idealised field. External auditors with black-box access cannot, as the appendix alone says. The blend thresholds depend on B, which the paper does not estimate for deployed systems and which has no direct analogue for class or text conditioning.
- **Stakeholders**: Three groups are affected. Data subjects whose records sit in training sets are the most affected; using only public CIFAR-10 and synthetic data is appropriate. Model developers choosing composition settings are addressed throughout. External auditors are addressed only in the appendix.

#### Broader Implications

- **Ethical dimensions**: Dual-use risk is low and is stated responsibly (S6). Exploiting the blend thresholds would need identifying labels, the bandwidth and a sampler that follows the exact field, and the paper's trained networks do not.
- **Social impact**: The paper discourages treating conditioning noise or guidance tweaks as privacy measures. That is a useful corrective as long as the main text states it plainly.
- **Future directions**:
  1. Test whether the exact-field ranking predicts which records trained models return or expose to membership inference.
  2. Measure composed sampling in text-to-image models with near-unique captions under calibrated copy detection.
  3. Study how private training, which changes the fit and not the target, interacts with the reference.
  4. Quantify blends by the reconstruction error an informed adversary achieves rather than by support.

### Cross-Disciplinary Reading Recommendations

I could not consult a bibliographic index in this session. The works below are named from my own reading, with identifiers only where I am certain of them or where the manuscript's reference list gives them.

- Balle, Cherubin and Hayes (2022), Reconstructing Training Data with Informed Adversaries: the threat model behind the a_j = 2z − a_i remark (W5).
- Carlini, Chien, Nasr, Song, Terzis and Tramèr (2022), Membership Inference Attacks From First Principles: per-record evaluation at low false-positive rates, for the reading of p_i(h)(y) in W4.
- Shokri, Stronati, Song and Shmatikov (2017), Membership Inference Attacks Against Machine Learning Models: the original membership threat model (W4).
- Meehan, Chaudhuri and Dasgupta (2020), A Non-Parametric Test to Detect Data-Copying in Generative Models: a data-copying test against held-out data (W2).
- Bhattacharjee, Dasgupta and Chaudhuri (2023), Data-Copying in Generative Models: A Formal Framework: point-wise copying definitions (W2, W5).
- Stadler, Oprisanu and Troncoso (2022), Synthetic Data – Anonymisation Groundhog Day: outputs that are not copies can still leak (W5).
- Kandpal, Wallace and Raffel (2022), Deduplicating Training Data Mitigates Privacy Risks in Language Models: duplication and memorisation (W8).
- Barz and Denzler (2020), Do We Train on Test Data? Purging CIFAR of Near-Duplicates: test-train near-duplicates in CIFAR-10, relevant to the held-out null (Minor Issues).

~~~yaml suggested-references
- title: "Reconstructing Training Data with Informed Adversaries"
  authors: ["Balle, B.", "Cherubin, G.", "Hayes, J."]
  year: "2022"
  doi: null
  arxiv_id: "2201.04845"
- title: "Membership Inference Attacks From First Principles"
  authors: ["Carlini, N.", "Chien, S.", "Nasr, M.", "Song, S.", "Terzis, A.", "Tramèr, F."]
  year: "2022"
  doi: null
  arxiv_id: "2112.03570"
- title: "Membership Inference Attacks Against Machine Learning Models"
  authors: ["Shokri, R.", "Stronati, M.", "Song, C.", "Shmatikov, V."]
  year: "2017"
  doi: null
  arxiv_id: "1610.05820"
- title: "A Non-Parametric Test to Detect Data-Copying in Generative Models"
  authors: ["Meehan, C.", "Chaudhuri, K.", "Dasgupta, S."]
  year: "2020"
  doi: null
  arxiv_id: null
- title: "Data-Copying in Generative Models: A Formal Framework"
  authors: ["Bhattacharjee, R.", "Dasgupta, S.", "Chaudhuri, K."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Synthetic Data – Anonymisation Groundhog Day"
  authors: ["Stadler, T.", "Oprisanu, B.", "Troncoso, C."]
  year: "2022"
  doi: null
  arxiv_id: null
- title: "Deduplicating Training Data Mitigates Privacy Risks in Language Models"
  authors: ["Kandpal, N.", "Wallace, E.", "Raffel, C."]
  year: "2022"
  doi: null
  arxiv_id: null
- title: "Do We Train on Test Data? Purging CIFAR of Near-Duplicates"
  authors: ["Barz, B.", "Denzler, J."]
  year: "2020"
  doi: null
  arxiv_id: null
- title: "Extracting Training Data from Diffusion Models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramèr, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
- title: "Understanding and Mitigating Copying in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "A Self-Supervised Descriptor for Image Copy Detection"
  authors: ["Pizzi, E.", "Roy, S. D.", "Ravindra, S. N.", "Goyal, P.", "Douze, M."]
  year: "2022"
  doi: null
  arxiv_id: "2202.10261"
- title: "Diffusion Probabilistic Models Generalize when They Fail to Memorize"
  authors: ["Yoon, T.", "Choi, J. Y.", "Kwon, S.", "Ryu, E. K."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Classifier-Free Guidance inside the Attraction Basin May Cause Memorization"
  authors: ["Jain, A.", "Kobayashi, Y.", "Shibuya, T.", "Takida, Y.", "Memon, N.", "Togelius, J.", "Mitsufuji, Y."]
  year: "2025"
  doi: "10.1109/CVPR52734.2025.01201"
  arxiv_id: "2411.16738"
- title: "Differentially Private Diffusion Models"
  authors: ["Dockhorn, T.", "Cao, T.", "Vahdat, A.", "Kreis, K."]
  year: "2023"
  doi: null
  arxiv_id: "2210.09929"
- title: "Detecting, Explaining, and Mitigating Memorization in Diffusion Models"
  authors: ["Wen, Y.", "Liu, Y.", "Chen, C.", "Lyu, L."]
  year: "2024"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors

1. In the inpainting runs, how close is each sample's top half to the query? What are the off-support and copy shares when only the generated bottom half is compared with the training images?
2. For off-support samples judged copies, is the nearest record the queried one or another record?
3. What are the copy and blend shares for the same networks conditioned on top halves of test images, or for one draw's samples scored against another draw's training images?
4. Which criterion and constants does the (ℓ2, δ)-extraction ratio in Section 1 refer to?
5. What decision do you intend the data holder to take with the exact-field ranking? Does the ranking predict which records the trained CIFAR-10 networks return?
6. Under which threat model is a blend a harm, and which outcome does fixed-step sampling fail to mitigate?
7. Which of the four knobs do Somepalli et al. (2023a) support? Does the delayed guidance of Jain et al. (2025) fall in your bounded-schedule class?

### Minor Issues

- Impact Statement, first lines: The consequence for sensitive data is negative can be read as a harmful impact rather than a negative result; The answer for sensitive data is negative avoids this.
- Section 1 uses leakage before any definition. One line would fix this: the probability that the output is a training record, or that it is flagged by a named criterion.
- Appendix A.2 states that the results are not an attack or a defence. That sentence belongs in the main text, in Section 2 or the Impact Statement.
- The held-out null uses all 10000 CIFAR-10 test images, and a few may have near-duplicates in a given 2000-image draw (Barz and Denzler, 2020). Such images fatten the far tail that sets the 99.9% quantile, so excluding them would sharpen that calibration.
