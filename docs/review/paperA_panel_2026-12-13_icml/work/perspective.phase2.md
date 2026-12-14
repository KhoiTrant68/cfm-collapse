# Peer Reviewer 3 (Card #4): Phase 2 paper-visible review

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
trigger: "a directly relevant adjacent-field connection (extraction, membership inference, copy detection, differential privacy) left unmentioned where it would change how a reader interprets the results"

Basis: no block condition of my Phase 1 plan is met. Every privacy and replication statement is scoped to the exact regression target, and the absence of verbatim copies is never offered as a safeguard. Six Minor findings (W1 to W6 below) leave connections to extraction, membership inference, copy detection and differential privacy unmade, or use boundary-crossing terms loosely. Each can be fixed in the text with numbers the paper already reports.

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

Reviewer identity: a researcher in privacy and security of machine learning (training-data extraction, membership inference and copy detection for image generative models, with a working knowledge of differential privacy). I come to this paper from outside dynamical systems. I did not check the proofs or the flow-matching convergence literature. My comments concern how the results read in my field and whether the paper's reach into it is supported.

Calibration status: `NOT_CALIBRATED`. Confidence: 4 of 5 on the privacy and replication readings; I make no claim about the proofs. Confidence is a scope disclosure only.

### Summary Assessment

Read from ML privacy and security, this manuscript is careful about the boundary that matters most to my field. Every privacy or replication statement is tied to the exact regression target. The paper says plainly that its tractable regime is not deployed classifier-free guidance, and it never presents the absence of verbatim copies as protection. Where it translates into privacy vocabulary it is correct: the label weight is the true-positive rate, at zero false-positive rate, of an exact-match membership test, and the SSCD copy thresholds are calibrated on held-out non-members.

The weaknesses concern coverage and communication, and each is Minor. The paper's adversary is weaker than the standard one in my field. It formalises only a membership adversary who already holds the record, and it treats the labels as private to the data holder. The extraction work it cites assumes an attacker who knows the training captions, and the paper's own CIFAR-10 design instantiates the inpainting threat model of Carlini et al. (2023, Section 5.3). Exposure is summarised per query and on average, so its consequence for differential privacy is not drawn. Blends are said to leak only to an adversary who holds one endpoint, yet on the paper's own triangle every atom is a linear function of the observed blends. In addition, some terms shift meaning between passages, one main-text control contrast is a floor effect, and the Impact Statement opens without its scope. I score D4 warn.

### Criterion-Bound Judgement

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | sprint contract D4 and my Phase 1 scoring plan | PARTLY_MEETS | the typed anchors of S1 to S5 and W1 to W6 below | the cross-field reach is sound and well scoped, but connections to the extraction, membership-inference and differential-privacy literatures that would change how privacy readers weigh the results are missing, and some terms are loose | I did not assess the proofs; the judgement covers the privacy and replication reading only | yes: it sets my D4 score to warn |

### S1: The regression target and deployed samplers are kept apart throughout

**Evidence Anchor**: text: §9, p. 8 "statements concern the regression target, not what a trained sampler returns"

My card asks whether statements about the regression target stay separate from statements about deployed samplers wherever privacy or replication comes up. They almost always do. The Introduction asks about the regression target and notes that a regular network has no endpoint atoms (Proposition D.1). Section 1 says the authors know of no deployed pipeline that averages, guides or composes noised per-record labels across records, so the log-odds that set the thresholds have no measured deployed value. It adds that the regime is not that of classifier-free guidance trained with condition dropout. A.1 calls the exact field an idealised reference and says that "no result orders the leakage of a trained sampler below it". The Impact Statement says the composition risk is not shown for deployed samplers. For a privacy reader this is the paper's most valuable property: it can be cited for what the target does without being misread as an attack result. The one lapse is W6.

### S2: The privacy translation uses the adjacent field's own metric and states its limits

**Evidence Anchor**: text: App. A.1, p. 17 "is the true-positive rate, at zero false-positive rate, of a one-query"

Reading the label weight as the true-positive rate, at zero false-positive rate, of an exact-match membership test is correct. The exact field of a training set without the record never returns it, unless the record is duplicated. This is also the convention my field now prefers, true-positive rate at low false-positive rate (*Membership Inference Attacks From First Principles*, Carlini et al., 2022). The same bullet states the caveats a privacy reviewer would otherwise have to add. The figure holds at the queries used and need not hold at queries an adversary chooses, no result places a trained sampler's leakage below it, and an external auditor with black-box access cannot use the ranking.

### S3: Copy-detection thresholds are calibrated on non-members, with a sweep and intervals

**Evidence Anchor**: text: App. F.1, p. 73 "The held-out null calibrates the copy threshold"

The SSCD analysis follows good copy-detection practice. The cosine threshold of 0.5 sits near the 95% quantile of held-out test images' largest cosine to the training images (0.503). The 99% quantile (0.608) is reported as well, along with Wilson intervals and a sweep from 0.3 to 0.95 that shows where the conclusion stops holding. The paper also warns that the intervals may be too narrow because samples share sources. This calibrates the false-positive rate of a copy detector, the analogue of fixing the false-positive rate of a membership test, and it makes the replication numbers readable for my community.

### S4: The near-duplicate runs show that replication criteria disagree on blends

**Evidence Anchor**: text: App. F.2, p. 83 "So that a blend is plainly a copy"

The paper adds the second image of a near-duplicate pair to a training draw and runs the exact composite. This is a well-designed probe. At `2w_c` the midpoint receives 0.125 and 0.357 of the sources, and it has SSCD cosine 0.98 to both images of the first pair (0.948 and 0.962 for the second). Yet the nearest-neighbour ratio test of Yoon et al. (2023) calls it off-support, because its two nearest images are equidistant. The paper also states the descriptor's limit at 32 by 32 pixels: it calls the midpoints of six of eight distinct pairs copies of both images. For auditors this is concrete evidence that a nearest-neighbour ratio audit can pass a blend that a copy detector flags.

### S5: No heuristic defence is claimed

**Evidence Anchor**: text: Impact Statement, p. 9 "not by itself hide the source record and is averaged away by repeated queries"

My field has a history of heuristic defences that the next paper broke; instance encoding (InstaHide) is the image example. This manuscript avoids that trap. It says its results are neither an attack nor a defence. It says endpoint noise does not by itself hide the source record and is averaged away by repeated queries; A.1 gives the recovery error, of order `ρ·sqrt(d/M)` for M queries. It also says formal guarantees come from private training (Dockhorn et al., 2023). These are the right conclusions.

### W1: The adversary is weaker than the one the cited extraction work assumes

**Severity**: Minor
**Evidence Anchor**: text: App. A.1, p. 17 "membership test by an adversary who holds ai and tests for an exact match" and "the data holder, who alone has them, can rank the records"
**Confidence**: 4 — threat models for extraction and membership attacks are my research area; I checked the threat model and Section 5.3 of Carlini et al. (2023) against their arXiv text.

The paper's only formal privacy reading (A.1) is a membership test by an adversary who already holds the record. The same bullet presents the label-based ranking of records as a capability of the data holder, who alone has the labels. The extraction work the paper cites assumes different knowledge. Carlini et al. (2023) give their adversary some training captions but not the images, and their extraction definition requires an algorithm that does not receive the record. Their Section 5.3 attacks CIFAR-10 diffusion models by inpainting a masked half of a training image.

The manuscript's CIFAR-10 setup instantiates that threat model, since "the label of an image is its top half". At a training label, the exact field returns that record, hidden half included. Under hard conditioning it does so for every source (Fact 4.1(b)). Under label noise it does so with probability `p_i^(h)(y^i)` per query, and the attacker can tell when it has succeeded, because the returned top half equals the query. When captions are public, as in the LAION settings of Somepalli et al. (2023a) and Jain et al. (2025) that A.1 discusses, the adversary also holds the labels it needs, together with the bandwidth (a training hyperparameter), to rank records and to pick the query that maximises a target's weight.

No theorem changes, but a privacy reader will weigh the results differently: the exact field is a targeted extraction oracle for anyone who holds a record's conditioning. Suggested fix:
- add this label-holding adversary to A.1 and the Impact Statement;
- report `p_i^(h)(y^i)` at the 48 CIFAR-10 training conditions as its one-query success probability;
- cite Carlini et al. (2023, Section 5.3) for the inpainting threat model;
- replace the phrase "who alone has them" with a statement of when labels are public.

### W2: Exposure is counted per query and on average, not per record and in the worst case

**Severity**: Minor
**Evidence Anchor**: text: App. A.1, p. 17 "the most exposed record is returned with probability at least" and "over the 48 conditions of Table 11 is 2.6 at h = 4 and 74.9 at h = 6"
**Confidence**: 4 — privacy accounting (true- and false-positive rates, the hypothesis-testing view of differential privacy) is within my working knowledge.

Privacy is assessed per record, in the worst case, and over a query budget. A.1 instead summarises exposure by n_eff at a single query and reports its mean over the 48 CIFAR-10 conditions. It does not draw three consequences a privacy reader needs.

(i) The mean hides the most exposed records, and the favoured-record framing hides who pays.
- *Isolated labels.* A record whose label is isolated keeps a self-weight near one at its own label while h stays well below the distance to the next label. This is the long-tail pattern described by Feldman (2020) and in *The Privacy Onion Effect* (Carlini et al., 2022).
- *Fixed query.* The Impact Statement says the exposure of the favoured records falls "as label noise lowers it by spreading the weights". At a fixed query, the same spreading raises the exposure of the less-favoured records: label noise moves exposure around rather than removing it.
- *Adversary-chosen query.* This is the case the paper sets aside. From the Nadaraya–Watson form, the weight ratio `p_i/p_j` grows without bound as the query moves beyond `y^i` along any direction that separates `y^i` from the other labels. So the weight of any record whose label is a vertex of the labels' convex hull can be pushed arbitrarily close to one, at every bandwidth.

(ii) The figure is per query. M independent queries at one label return record i at least once with probability `1 − (1 − p_i)^M`. Under a Gaussian label kernel every record has a positive weight at every label. The weights therefore set the query budget (of order `1/p_i`), not whether a record can be returned.

(iii) The membership reading yields a differential-privacy bound at once. An (ε, δ)-DP mechanism satisfies `TPR ≤ e^ε·FPR + δ`; this is the hypothesis-testing characterisation of differential privacy (Kairouz et al., 2015). With FPR = 0, any DP claim for one exact-field sample therefore needs `δ ≥ max_i p_i^(h)(y) ≥ 1/n_eff ≥ 1/N`, at every bandwidth. Meaningful DP needs δ much smaller than 1/N, so the exact field is never meaningfully private.

Suggested fix:
- report the distribution (minimum, median, maximum) of the self-weight and of `max_i p_i^(h)(y)` over the conditions;
- state the query-budget form and the adversary-chosen-query limit;
- add the one-line DP bound, which makes "no guarantee against replication" quantitative and links the paper to DP auditing (Jagielski et al., 2020).

### W3: Blends are treated as leaking only to an adversary who holds one endpoint

**Severity**: Minor
**Evidence Anchor**: text: App. A.1, p. 17 "Whether a blend leaks depends on the criterion"
**Confidence**: 4 — reconstruction of training data is my area; the algebra below uses only the paper's own configuration, and I checked the instance-encoding attack on arXiv.

A.1 reads a blend in two ways: through copy criteria, and through one reconstruction route, `a_j = 2z − a_i`, open to an adversary who holds `a_i` and knows the pairing. Blends leak more than that, in the spirit of the paper's own definition, under which "a record leaks when the sampler returns it, a copy, or a point from which it can be reconstructed". Whenever the charged midpoints of a set of pairs contain an odd cycle, the atoms are linear functions of the blends alone: for example, `a_i = m_ij + m_ik − m_jk`.

On the triangle of Figure 1(c), the composite charges the centre `c` and the edge midpoints `m_ij`, and `a_k = 3c − 2m_ij`. The centre plus one edge midpoint therefore gives the opposite training atom, and the adversary holds no record at all. At `10 w_c` the atoms themselves carry only 0.0001 of the mass and the blends carry the rest (App. F.2). An adversary who issues the conjunction queries knows which conditions produced which blend, so the pairing is not extra side information.

My field learned this from instance encoding. Mixing a few private images was proposed as a defence (InstaHide, Huang et al., 2020) and was shown not to hide them (Carlini et al., 2021).

The same gap leaves the Impact Statement's harm model unstated. There, the composition blends are called a risk, and fixed-step sampling is called "not a reliable mitigation". Yet under the exact field every output that is not a blend is a verbatim record, so steering away from a blend does not reduce leakage. What blends add is leakage that passes nearest-neighbour audits (S4). Suggested fix: add the odd-cycle inversion to A.1, and state the harm model of blends in the Impact Statement.

### W4: Replication and leakage terms shift meaning between passages

**Severity**: Minor
**Evidence Anchor**: text: §7, p. 8 "Most off-support samples of a second integration at the same step are SSCD copies of one image"
**Confidence**: 3 — copy detection is my area; how far the wording misleads is a judgement call.

The paper uses four operational notions of replication:
- membership of the support, in the theory;
- the nearest-neighbour ratio test of Yoon et al. (2023), called the memorisation test and used to label trained samples off-support (F.1);
- SSCD cosine at 0.5 and 0.608 (F.1);
- the ratio criterion of Carlini et al. (2023, Section 5.1), which A.1 invokes for an exact midpoint but which is never applied to the CIFAR-10 samples.

The labels then cross over:
- **Off-support.** In Section 7 the off-support samples are said to be mostly SSCD copies, a contradiction in terms for a privacy reader. By my arithmetic from the F.1 numbers (one minus the share of samples that are both off-support and not copies), about 0.95 (h = 4) and 0.93 (h = 6) of all samples are SSCD copies at a threshold that flags 5% of non-members. The label off-support does not convey this.
- **Copy share.** The term means the exact-atom share in the theory and the Impact Statement, but an SSCD share in F.1. For a regular network the exact share is zero (Proposition D.1). Section 1's statement that "the share of outputs that copy some training record" tends to one, with any reduction in a trained sampler coming from the fit, cutoff or discretisation, therefore needs the thresholded sense when it is applied to trained samplers.
- **Exposure.** The paper uses this word informally, while in my field it names a specific canary metric (*The Secret Sharer*, Carlini et al., 2019).

Suggested fix:
- add a short table that maps each criterion to its definition and to the passages that use it;
- rename the trained-sample category, for example to *fails the one-third ratio test*;
- qualify the copy share whenever it is thresholded;
- report the Carlini et al. criterion for the CIFAR-10 samples, so readers can compare with that paper's own CIFAR-10 extraction numbers.

### W5: A main-text control contrast is a floor effect

**Severity**: Minor
**Evidence Anchor**: text: §7, p. 8 "against 0.002 of held-out images (farther away)"
**Confidence**: 3 — evaluation against non-member baselines is my area; this reading rests on the paper's own F.1 numbers.

Section 7 reports that 0.170 of the off-support samples have SSCD cosine above 0.5 to a pair average, higher than to either image, against 0.002 of held-out images. It rightly concludes that this does not show composites of two records. But F.1 shows that the contrast carries no information about blending:
- Without the cosine floor the order reverses: 0.455 to 0.465 of the test images, against 0.290 and 0.318 of the samples, are nearer a pair average than either image.
- Among images that clear the floor the rates are similar: 0.263 and 0.266 of the samples, against 0.197 to 0.300 of the test images.
- The contrast comes from the samples lying close to the training set (median nearest distance 6.5, against 20.6 for test images).

My field learned the same lesson when membership inference was evaluated on non-members drawn from a shifted distribution (Das et al., 2024). Suggested fix: in Section 7, either drop the held-out comparison or report the conditional rates. A control matched in distance to the training set, such as held-out images degraded to the samples' nearest-neighbour distance, would make the comparison informative.

### W6: The Impact Statement opens without the exact-field scope

**Severity**: Minor
**Evidence Anchor**: text: Impact Statement, p. 9 "This work studies when conditional flow-matching samplers return training examples"
**Confidence**: 3 — the next sentence restores the scope; the concern is readers who stop early.

Data-governance and policy readers are most likely to read the Impact Statement. Its opening sentence names samplers in general as the subject and defines leakage for a sampler, and the restriction to the exact field arrives only in the second sentence. Everywhere else the paper states the scope first (S1). Suggested fix: make the exact field the subject of the opening sentence, and keep the definition of a leak as it stands.

### Detailed Comments

**Assumption audit.**
- *Explicit assumptions*: priors positive on a common finite support, labels that identify each example, a deterministic flow and a linear interpolant. For guidance practice this regime is remote, as the paper says. For privacy it is less remote, because two deployed patterns approximate identifying labels: fine-tuning with each image's own caption (the LAION setting the paper discusses) and conditioning on part of the record (inpainting, the paper's CIFAR-10 design).
- *Implicit assumptions*: three appear, and they are the subjects of W1 to W3. The adversary holds the record but not the labels; per-query exposure is the right scale; and a blend is a harm distinct from an atom, without the paper saying which harm.
- *Paradigmatic assumptions*: the paper treats memorisation as support collapse of the exact target, whereas privacy defines leakage counterfactually (leave-one-out influence, differential privacy). Support collapse is sufficient for leakage but not necessary, and the paper itself notes that an atomless law can put almost all its mass near the atoms. The W2(iii) bound would connect the two frames in one line.

**Cross-disciplinary connections.**
- *Parallel work*: the closest parallel lines are training-data extraction, including inpainting attacks (Carlini et al., 2023); the inversion of instance encoding (Carlini et al., 2021); per-record evaluation of membership inference at low false-positive rate (Carlini et al., 2022); and DP auditing, which turns attack true- and false-positive rates into lower bounds on the privacy parameters (Jagielski et al., 2020).
- *Borrowing opportunities*: the DP lower bound in W2(iii), query-budget accounting, and reporting per record.
- *Methodological borrowing*: non-member controls matched to the samples (W5), and the extraction criterion of the cited extraction paper applied to the samples (W4).

**Practical impact.**
- *What transfers*: the message for practitioners is negative and useful. With positive priors, label noise, label averaging and bounded nonnegative guidance schedules leave the limiting target on the training set. At a prompt that identifies one training image under hard conditioning, so does fixed guidance or guidance withheld up to a fixed time. A mitigation of this kind that reduces copying in a trained model must therefore work through the gap between the network and its target. Carlini et al. (2023) observe that membership inference on CIFAR-10 diffusion models grows stronger as sample quality improves. Read together, the two suggest that such mitigations may weaken as models fit their targets more closely. The authors could state this, with the caveat that it assumes cutoff and discretisation effects stay small, as their F.1 step-doubling check indicates for their own networks.
- *Stakeholders*: the Impact Statement and A.1 address data holders, adversaries, deployers and black-box auditors. The people whose records are in the training set appear only as records. W2(i) is where their costs fall: label noise and guidance move exposure between records, and records with isolated labels stay exposed.

**Broader implications.**
- *Copyright*: research on replication (Somepalli et al., 2023b) is partly motivated by creators' rights, and a blend of two works is a different object from a copy of one. For the exact field, the composition thresholds say which pairs of conditions produce pixel averages of which two records, and one sentence would connect that to the debate.
- *Data governance*: the near-duplicate results support deduplication as a governance step. Duplicated records add their weights to one atom, and a blend of near-duplicates is a copy of both.
- *Future directions*: three directions follow from my perspective. What is the endpoint law of a differentially private minimiser, and does DP noise act like label noise or like endpoint noise? Can a black-box audit detect blends through odd-cycle consistency among outputs? And how does per-record exposure in trained samplers compare with the exact field's weights?

### Questions for Authors

1. What is the distribution (minimum, median, maximum) of the self-weight `p_i^(h)(y^i)` over the 48 CIFAR-10 training conditions at h = 4, 5 and 6? How many conditions have a self-weight above 0.5? How many of the 2000 labels are vertices of the labels' convex hull (one linear program per label), and so can have their weight pushed toward one by an adversary-chosen query (W2)?
2. The coverage claim for Somepalli et al. (2023a) and Jain et al. (2025) concerns latent diffusion models fine-tuned under a variance-preserving schedule. Beyond the change of variables in Appendix C.1, does it assume deterministic VAE latents? If fine-tuning samples the encoder posterior, the target falls in an anisotropic form of the endpoint-noise class (last row of Table 1), for which the guidance results are not stated.
3. Table 9's hull column puts 0.21–0.37 (h = 4) and 0.13–0.27 (h = 6) of the off-support samples within one third of their nearest-image distance of the hull of their 32 nearest training images. Are these samples near sparse convex combinations of a few training images, which would bear on multi-record composites, or near dense averages, which would point to blur?
4. Would you report the Carlini et al. (2023, Section 5.1) criterion for the CIFAR-10 samples next to the Yoon et al. test?

### Cross-Disciplinary Reading Recommendations

- Carlini et al. (2023), Extracting Training Data from Diffusion Models, Section 5.3 (already cited): the inpainting attack that the CIFAR-10 design instantiates (W1).
- Carlini et al. (2021), Is Private Learning Possible with Instance Encoding?, and Huang et al. (2020), InstaHide: mixing a few images does not hide them (W3).
- Carlini et al. (2022), Membership Inference Attacks From First Principles: report true-positive rate at low false-positive rate, per record (S2, W2).
- Kairouz, Oh and Viswanath (2015), The Composition Theorem for Differential Privacy: the hypothesis-testing characterisation behind the W2(iii) bound. Jagielski, Ullman and Oprea (2020), Auditing Differentially Private Machine Learning: turning attack rates into lower bounds on privacy parameters.
- Feldman (2020), Does Learning Require Memorization?, and Carlini et al. (2022), The Privacy Onion Effect: outliers are the most exposed, and protecting one layer of records exposes the next (W2).
- Carlini et al. (2019), The Secret Sharer: exposure as a defined metric (W4).
- Das, Zhang and Tramèr (2024), Blind Baselines Beat Membership Inference Attacks for Foundation Models: non-member baselines drawn from a shifted distribution (W5).

~~~yaml suggested-references
- title: 'Extracting Training Data from Diffusion Models'
  authors: ['Carlini, N.', 'Hayes, J.', 'Nasr, M.', 'Jagielski, M.', 'Sehwag, V.', 'Tramer, F.', 'Balle, B.', 'Ippolito, D.', 'Wallace, E.']
  year: '2023'
  doi: null
  arxiv_id: '2301.13188'
- title: 'Is Private Learning Possible with Instance Encoding?'
  authors: ['Carlini, N.', 'Deng, S.', 'Garg, S.', 'Jha, S.', 'Mahloujifar, S.', 'Mahmoody, M.', 'Song, S.', 'Thakurta, A.', 'Tramer, F.']
  year: '2021'
  doi: null
  arxiv_id: '2011.05315'
- title: 'InstaHide: Instance-hiding Schemes for Private Distributed Learning'
  authors: ['Huang, Y.', 'Song, Z.', 'Li, K.', 'Arora, S.']
  year: '2020'
  doi: null
  arxiv_id: '2010.02772'
- title: 'Membership Inference Attacks From First Principles'
  authors: ['Carlini, N.', 'Chien, S.', 'Nasr, M.', 'Song, S.', 'Terzis, A.', 'Tramer, F.']
  year: '2022'
  doi: null
  arxiv_id: '2112.03570'
- title: 'The Composition Theorem for Differential Privacy'
  authors: ['Kairouz, P.', 'Oh, S.', 'Viswanath, P.']
  year: '2015'
  doi: null
  arxiv_id: '1311.0776'
- title: 'Auditing Differentially Private Machine Learning: How Private is Private SGD?'
  authors: ['Jagielski, M.', 'Ullman, J.', 'Oprea, A.']
  year: '2020'
  doi: null
  arxiv_id: '2006.07709'
- title: 'Does Learning Require Memorization? A Short Tale about a Long Tail'
  authors: ['Feldman, V.']
  year: '2020'
  doi: null
  arxiv_id: '1906.05271'
- title: 'The Privacy Onion Effect: Memorization is Relative'
  authors: ['Carlini, N.', 'Jagielski, M.', 'Zhang, C.', 'Papernot, N.', 'Terzis, A.', 'Tramer, F.']
  year: '2022'
  doi: null
  arxiv_id: '2206.10469'
- title: 'The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks'
  authors: ['Carlini, N.', 'Liu, C.', 'Erlingsson, U.', 'Kos, J.', 'Song, D.']
  year: '2019'
  doi: null
  arxiv_id: '1802.08232'
- title: 'Blind Baselines Beat Membership Inference Attacks for Foundation Models'
  authors: ['Das, D.', 'Zhang, J.', 'Tramer, F.']
  year: '2024'
  doi: null
  arxiv_id: '2406.16201'
- title: 'Understanding and Mitigating Copying in Diffusion Models'
  authors: ['Somepalli, G.', 'Singla, V.', 'Goldblum, M.', 'Geiping, J.', 'Goldstein, T.']
  year: '2023'
  doi: null
  arxiv_id: '2305.20086'
- title: 'Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models'
  authors: ['Somepalli, G.', 'Singla, V.', 'Goldblum, M.', 'Geiping, J.', 'Goldstein, T.']
  year: '2023'
  doi: null
  arxiv_id: '2212.03860'
- title: 'Classifier-Free Guidance inside the Attraction Basin May Cause Memorization'
  authors: ['Jain, A.', 'Kobayashi, Y.', 'Shibuya, T.', 'Takida, Y.', 'Memon, N.', 'Togelius, J.', 'Mitsufuji, Y.']
  year: '2025'
  doi: null
  arxiv_id: '2411.16738'
- title: 'Differentially Private Diffusion Models'
  authors: ['Dockhorn, T.', 'Cao, T.', 'Vahdat, A.', 'Kreis, K.']
  year: '2023'
  doi: null
  arxiv_id: '2210.09929'
- title: 'Diffusion Probabilistic Models Generalize when They Fail to Memorize'
  authors: ['Yoon, T.', 'Choi, J. Y.', 'Kwon, S.', 'Ryu, E. K.']
  year: '2023'
  doi: null
  arxiv_id: null
~~~
