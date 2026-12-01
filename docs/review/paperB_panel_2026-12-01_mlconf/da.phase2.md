contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "a plausible rival explanation of the main result is unaddressed"
block_class: repairable

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status
`NOT_CALIBRATED`

### Scope of this seat
Devil's Advocate seat, reviewing against general top-ML-conference standards (novelty, significance, soundness, clarity, reproducibility). No criteria binding was resolved, so no claim is made about any single venue's call for papers. I score only D3 (argumentative coherence); the findings below are not restricted to D3.

### Criterion-Bound Judgements
- D3 core thesis ("choosing a training image and landing on it are separate events"): PARTLY_MEETS. The landing half is supported for the one memorising model; the choice half has a simpler rival reading the paper does not rule out (C1). Decision bearing: yes, it carries the block.
- D3 logic chain from the theory to the experiments: DOES_NOT_MEET as a chain, though the authors say so openly. The paper calls Theorem 4.1 its main result, but it also says the measurements neither test the theorem nor separate the outcomes (M2). Decision bearing: yes, for significance. It is not a soundness contradiction.
- D3 internal consistency of reported numbers: MEETS. Abstract, main-text and appendix figures that I cross-checked agree: 0.830/0.831 and 0.880/0.896 in Table 12, 0.51 and 95.6% in Table 2, and 7.0% off-atom at s = 0.2. Decision bearing: no.
- D3 scope of conclusions against tested settings: PARTLY_MEETS. The limitations section is candid, but the title and the first sentence of the abstract reach further than the evidence (M5). Decision bearing: partly.
- D3 rival explanations named and addressed: PARTLY_MEETS. The authors flag outcomes that hold by construction and the bookkeeping in their readouts. They do not address that the choice clock follows the geometry of the training set (C1) or that the landing level follows the hand-over distance (M1). Decision bearing: yes.

### Genuine strengths (brief)
The paper is unusually honest. It marks readouts that hold by construction (net→exact always ends on-atom), reports a pre-written prediction that its own run refuted, says the relative error is not a better detector than the nearest-image distance, and lists the confounds in training budget. It is internally consistent, and the hybrid-sampler design is clean. The memorising-model result is a crisp intervention result: handed the exact field's state at any level, the 500-image model lands every sample, and on the exact field's image, not its own.

### Strongest Counter-Argument
The title result is "chosen early, landed late". For the models that do not memorise, it can be explained without saying that the network chooses anything. Net→exact asks one question: is the training image nearest to the network's state, judged by the exact posterior at level s, the same as the training image nearest to the network's final output? Once the denoiser's prediction stops changing, by about σ ≈ 1, the answer is yes for almost any smooth sampler. This would be true even of a model that had never seen the training set. Appendix D supports this reading. The share of samples ending on the network's image (90% and 96% at s = 1 and 0.5) matches the share of noised *test* points at which the exact posterior has concentrated (85% and 96%). That makes the "choice clock" a property of how densely the training set covers image space. It is not a decision the network makes. On the public model the network's own outputs are almost equidistant from their two nearest training images (median d1/d2 = 0.977), and only 23 of 500 are not near-tied. So for 95% of samples, the "image the network chose and failed to reach" is a nearest-neighbour label on a novel image.

On the landing side, a denoiser trained on 50,000 images does not map a noised training image back to itself at σ ≈ 1. That is the known large-N generalisation of denoisers. The level at which exact→net starts to "land" follows how close the exact field had already brought the state (the hand-over distance was not recorded) and the relative 1/3 threshold. It does not follow a measured property of the late network field. Theorem 4.1, which the paper presents as its main result, is explicitly untested and does not separate the outcomes on the finite schedule. What remains is a careful but narrow measurement on one dataset, and most of its distinctive content reduces to known facts.

### Ignored Alternative Explanations/Paths
1. The choice clock may be determined by the training set. Rerun net→exact with the exact field built from a disjoint reference set: the CIFAR-10 test images of the class, or a held-out half of the class. Then rerun with a network that never saw the training set. If =L and its 50% and 90% levels barely change, the "choice" belongs to nearest-neighbour geometry, not to memorisation. This control is cheap: the exact field is closed-form.
2. The landing level may be set by hand-over distance and the criterion. Record the state's distance to the exact image at the swap. Report the network's contraction ratio (distance at the endpoint divided by distance at the hand-over) as a function of s. Do not report the share under a relative threshold. The authors' own estimate (a shortening of about 2 to 3 times) suggests a ratio near one, independent of s, which would make the "landing level" mostly a threshold crossing.
3. Training budget and augmentation, not memorisation status, may separate the public model from the 500-image model. Swap a public-size model trained without augmentation for 10 Mimg, or a 500-image model trained with augmentation.

### Missing Stakeholder Perspectives
- Owners of training data in deployed text-to-image systems, where copying is a practical concern. The evidence here is class-conditional CIFAR-10 without guidance.
- Auditors without double-precision access to the full training set. The paper names this group as the audience for the relative-error explanation, but the explanation needs the exact field.

### Unexamined Premise
The paper assumes that "the training image nearest to the endpoint" is a meaningful target for every sample, including novel ones. That assumption makes "chose an image but did not reach it" well defined for a model whose outputs are equidistant from their two nearest neighbours. Without it, for the public model, the second decision cannot be told apart from "generates a novel image", and the two-decision picture reduces to the known picture of one early commitment and a non-memorising late field.

### Minor issues (not decision-bearing on their own)
- Section 2 equates the paper's first decision with the collapse time of Biroli et al. (2024). Appendix D, however, finds the public model's choice (s ≈ 2.5 to 0.95) later than posterior concentration at noised training images (σ = 5.1 and 3.4), and Biroli et al. define collapse at noised training points. The correspondence should be weakened to "at or near concentration at test points".
- The EDM measurements use EDM coordinates, not the coordinates of Theorem 4.1 (the paper says those quantities were not recorded). This loosens the claim that Section 5.4 "describes the mechanism" of the theorem.
- The use-of-LLM statement says the last-step hypothesis added to Proposition B.2(b) and (e) has been checked only by model-based audits. A conference version should verify it or remove that part.
- Section 5.1 (collapse at hard conditioning with identifying labels) shows convergence to a target that is a point mass by construction. It is tangential to the title and is the natural cut for a 9-page version.
- "by intervention, not only by correlation" (Section 5.3) is too strong for net→exact, whose off-atom readout holds by construction. Only =L and exact→net are interventional readouts.

### Conference-length check
A 9-page main text must keep Figure 6 and Tables 1 and 2 (the swaps), together with the near-tie and switch-placement caveats now in Table 12 and the criterion dependence in Table 13. Without those caveats the headline numbers overstate the result. Theorem 4.1 can be stated in half a page with proofs in the appendix. Section 5.1, Theorem 4.2(b) and the Heun certificate move to the appendix. After that cut the paper is an empirical swap study with a conditional theorem attached. The paper survives the cut structurally, but its significance then rests almost entirely on the swaps, which is where C1 and M1 hit.

### Issue List

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| C1 | D3 | The headline claim that the network chooses its training image early has an unaddressed, more parsimonious rival explanation. The =L clock tracks how far the exact posterior has concentrated at generic noised test points, which is a property of the training set's geometry. On the public model the "chosen" image is a near-tied nearest-neighbour label of a novel output. For non-memorising models "chose but did not reach" may therefore be close to tautological. A control with a disjoint reference set or an unrelated network is needed before the title claim stands. Repairable: requires that control plus reframing. | text: Appendix D "is close to the share of points whose largest weight at σ = s is at least 0.9, 85 and 96%" and Section 5.3 "the learned endpoint is almost equidistant from its two nearest training images" | 4 - adversarial logic check on the paper's own appendix numbers | not norm-based | not norm-based |

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | D3 | The exact→net landing level ("half land only from σ ≈ 0.5") is confounded. The hand-over distance was never recorded, the threshold is relative, and at late swaps the exact field has already done most of the contraction. The level may follow the threshold and the hand-over rather than a property of the late network field. The window swaps show that landing depends on the handed state, which weakens the second-decision reading further. | text: Appendix D "the hand-over distance was not recorded" and "this is partly because little time is left" | 4 - reading of the paper's own reverse-swap analysis | not norm-based | not norm-based |
| M2 | D3 | The declared main result (Theorem 4.1) does no work in the experiments. Its sufficient condition holds for most samples that do not land (34 of 41, and 195 of 200). Its converse is asymptotic and cannot be checked on a finite schedule. The one new pre-written prediction was refuted and was not derived from the theorem. The theorem is also not a better detector than the nearest-image distance. Calling it the main result fails the "so what?" test unless it yields a tested, falsifiable prediction (for example planned item ii). | text: Section 6 "No prediction derived from Theorem 4.1 was registered and tested" and "these measurements do not separate the two outcomes" | 5 - the authors state it directly | not norm-based | not norm-based |
| M3 | D3 | The model-level contrast "a memorising model lands from every swap level; a non-memorising one does not" rests on one swapped memorising model. The public model differs from it in training budget (200 vs 10 Mimg) and augmentation. The third model is undertrained (0.5 Mimg), and the balanced 2000-image model, the only one between the extremes, is left out of the swaps. The paper attributes the contrast to memorisation status, which these comparisons cannot isolate. | text: Section 6 "the contrast between them is therefore not a contrast in training-set size alone" and "They leave out the 2000-image model, on which half of the samples land" | 4 - design reading from the stated limitations | not norm-based | not norm-based |
| M4 | D3 | The abstract headline "at least 97% of samples whose output is not nearly equidistant" is computed on a filtered subset. On the public model the subset keeps 23 of 500 samples (4.6%), on the 1000-image model 133 of 500. The unfiltered figure also depends on the switch-placement convention (0.83 against 0.88 to 0.90). Putting the filtered number in the abstract selects the samples on which the choice reading is meaningful and drops the others. | table: Table 12, row "samples kept" (23, 133 and 488 of 500) and row "=L at σ = 1, geom. mean" | 4 - direct table reading | not norm-based | not norm-based |
| M5 | D3 | The title and opening claims ("When Trained Diffusion Models Copy", "Flow and diffusion models") go beyond the evidence. The evidence covers one 32x32 dataset, class-conditional EDM denoisers only, one deterministic sampler and one latent seed. No flow-matching-trained image model, no guided or text-conditioned model and no second dataset are tested, although the theory is written for flow matching. | absence: Sections 5.2-5.4 and Appendix D — expected a second dataset, a flow-matching-trained image model or a guided model; checked Section 5 setup, Section 6 planned items (v) to (viii), Appendix D models paragraph | 4 - scope comparison between claims and tested settings | not norm-based: scope mismatch between the paper's own claims and its tested settings | not norm-based |
| M6 | D3 | The incremental contribution over prior work is thin. Exact→net hybrids and their switch times are prior work (Bertrand et al. 2025, Liu et al. 2026). The medium-noise decision band and the effect of swapping networks are prior work (Dodson et al. 2026). The early/late split matches the speciation and collapse picture (Biroli et al. 2024). The paper itself calls its addition "narrower": the net→exact direction, which C1 suggests may be near-trivial, plus an untested condition. | text: Section 2 "What we add is narrower." | 3 - adversarial novelty reading against the paper's own related-work account, not a literature search | not norm-based | not norm-based |
