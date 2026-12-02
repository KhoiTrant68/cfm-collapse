contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "a simpler rival explanation fits the same evidence at least as well and is not ruled out"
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

Seat report; the final panel topology is not knowable at seat time. Criteria binding was unavailable for this panel, so no judgement below claims conformance with formal venue criteria.

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Core thesis ("chosen early, landed late") | DA challenge 1 (agent file) | DOES_NOT_MEET | see C1, M1 | For the public model, the paper's own unseen-reference control fits a geometric reading of "chosen"; "landed late" has an untested generic-denoising rival | The control is a single run on seed-0 latents | yes, it bears on the title claim |
| Cherry-picking / selective reporting | DA challenge 2 | PARTLY_MEETS | see M2 | The fully trained 2000-image model, which does not fit the main-text ordering, is summarised as giving "the same ordering" | Ordering wording is ambiguous | yes |
| Logic chain (theory to measurement) | DA challenge 4 | DOES_NOT_MEET | see M3, M4 | "Explains" is claimed for a theorem whose hypothesis the non-landing samples also meet | Authors flag it as untested | yes |
| Overgeneralisation | DA challenge 5 | PARTLY_MEETS | see M2, minor items | One dataset, one sampler, contrast confounded by training regime; title is general | Limitations section acknowledges much of this | partly |
| Alternative paths | DA challenge 6 | PARTLY_MEETS | see M1 | No disjoint-data denoiser or unseen-reference exact→net control | none identified | yes |
| "So what?" | DA challenge 8 | PARTLY_MEETS | see M5 | After the paper's own concessions, the novel residue is narrow | Significance judgement is partly subjective | yes |

No totals, weights or mappings to an editorial recommendation are implied by this table.

### What the paper does well

The paper is unusually candid. It runs the intervention in both directions, reports a refuted expectation (window swaps) instead of hiding it, reports a registered control that came out inconclusive, gives Wilson and bootstrap intervals, reruns with a second latent seed and two extra models, and tests four copy criteria. The numbers I spot-checked (379 of 431 = 87.9%; 95.6% off-atom at s = 1; half-landing at s = 0.506; Table 14 against Table 2) are internally consistent. These strengths make the challenges below sharper, not weaker: the paper's own controls supply most of the counter-evidence.

### Strongest Counter-Argument

The title says the trained sampler "chooses" a training image early and "lands" late. A sceptic can explain both halves without any choice of a training image and without any special property of the late network field.

On "chosen early": by sec. 5.2's own definition, =L means only that the network's state at σ ≈ 1 lies in the exact field's basin of the reference image nearest to the network's final output. Every state lies in some basin, so =L is high whenever the trajectory moves little, relative to the spacing of the reference images, between σ ≈ 1 and the end. That is the long-known observation that coarse image content is set at medium noise. The paper's own registered control supports this reading for the public model: with the exact field built from 10000 test images the public network never saw, =L at s = 1 is 0.896 against 0.900 for the seen set, and "all five models reach about the same share" (0.808 to 0.914) against unseen images. For the public model, the image "chosen" is any nearby reference image, seen or unseen. "It fixes an image and does not reach it" then reduces to: the state is close to the output, and the model does not memorise.

On "landed late": handed the exact state at σ = 1, the state still carries noise of norm about σ√d ≈ 55 (d = 3072), well above the public network's own median endpoint distance to its nearest training image (20.04). A generalising denoiser removes that noise and returns a plausible new image. As s falls, the handed state carries more information about the image, so any good denoiser ends closer to it. The paper's own data fit this: the late endpoint distance falls roughly in proportion to s, and the public network's relative error along its own late trajectory sits at the EDM parameterisation null. The fully trained 2000-image model, half of whose own samples are new images, lands 86% of samples from the exact state at s = 5, which is not late at all. Late landing therefore appears only in the public model (200 Mimg, augmentation) and in an undertrained 0.5 Mimg model. So it may reflect training regime or plain denoising, not a mechanism separating memorisers from generalisers.

Under this reading the paper's surviving contribution is a careful measurement of two curves whose ordering has a generic explanation, plus a conditional theorem that the authors themselves say the measurements do not test.

### Ignored alternative explanations

1. Proximity, not choice: =L measures how close the σ ≈ 1 state is to the endpoint, relative to the reference set's Voronoi scale. The unseen-reference result for the public model fits this reading and does not discriminate in favour of "choice". See C1.
2. Generic denoising, not a non-contracting learned late field: a denoiser that never saw the training set would also "land late" from exact states, because landing tracks the information the exact field left in the handed state. The decisive control (exact→net with an unseen reference set, or a disjoint-data denoiser) is not run. See M1.
3. Training regime, not memorisation status: augmentation, 20x longer training (public) and undertraining (1000-image model) coincide with late landing. The only same-regime, fully trained, half-novel model (2000 images) does not land late. See M2.
4. Parameterisation, not learned error: the rise of the relative error to one, which the theorem reads as loss of contraction, matches the EDM c_skip null field on the off-atom and public samples. See M3.

### Missing stakeholder perspectives

The paper frames the relative error as an audit tool for "a party holding the training set". It does not consider the data subjects whose images are copied: for them, what matters is how close a copy is, not when the trajectory "chose" it. This is noted only; elaboration belongs to the perspective seat.

### Unexamined premise

The paper assumes that "which training image" is a meaningful latent decision for a model that never copies. For the public model, every endpoint is near-tied between its two nearest training images (median d1/d2 = 0.977), and only 23 of 500 samples are not near-tied. The identity of "the network's image" is therefore close to arbitrary for exactly the model about which the headline claim is made. The premise that a non-memorising model "heads for" a particular training image is never argued; it is imported from the exact-score picture.

### Minor issues (not decision-bearing alone)

- m1 (Overgeneralisation). The title and abstract speak of "trained diffusion models" in general, while the evidence is one dataset (CIFAR-10 32x32), one architecture family, one deterministic 18-step sampler and class-conditional models only. Anchor: text: sec. 6 l.274 "The EDM experiments use one dataset". Confidence 4 (direct reading).
- m2 (Confound, acknowledged). Memorising and non-memorising models differ in training length and augmentation, not only in training-set size. The paper acknowledges this, but the abstract's contrast "a model that memorises ... while the public model" invites a size reading. Anchor: text: sec. 6 l.279 "trained for 10 Mimg without augmentation (the 1000-image model for 0.5 Mimg), while the public". Confidence 5.
- m3 (Registration language). The abstract says "registered criterion". The window-swap expectations were "noted before the run but without a verifiable timestamp", and the unseen-set registration has no stated registry or timestamp either. Anchor: text: App. E l.1198 "noted before the run but without a verifiable timestamp". Confidence 4.
- m4 (Incommensurable thresholds). "Half chosen" uses argmin agreement, which needs no margin; "half land" uses a ratio threshold with a margin (d1/d2 < 1/3). Even a single smooth convergence process tends to settle its argmin before it clears a margin, which partly pre-orders the comparison. The four-criteria table mitigates but does not remove this, since every criterion has a margin. Anchor: text: sec. 5.1 l.179 "less than 1/3 of the distance d2". Confidence 3 (argument, not measured).
- m5 (Headline statistic). The "83% or more on each of the three main swapped models" headline pools a memoriser (trivially near 1) and a model the authors call likely undertrained. On the public model the robust, non-near-tied version "rests on 23 samples". Anchor: text: sec. 5.2 l.239 "on 23 samples". Confidence 4.
- m6 (Main-text sufficiency). The unseen-reference control, the 2000-image swaps and the criterion robustness that decide how the headline claims should be read are all in appendices. A reader of the 9 main pages alone sees only one sentence on each. Anchor: text: sec. 6 l.293 "which matches neither reading as we had registered them (Appendix F)". Confidence 4.

### Observations (non-defects)

- The refuted window-swap expectation is reported honestly and is the most informative experiment for landing. It deserves main-text weight, along with the missing fixed-state control it points to.
- "Not a better detector" is a credible, well-supported negative result. It removes the main practical use case, which bears on the "so what?" question (M5).

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| C1 | Core thesis / data-conclusion mismatch | The headline claim that the public model "fixes an image and does not reach it", the "chosen early" half of the title, is not supported for the public model by the paper's own control. With the exact field built from images the network never saw, the public model's =L at s = 1 is unchanged (0.896 vs 0.900), and the authors' registered design itself expected no fall there. The "choice" is therefore not a choice of a training image; it is indistinguishable from the geometric reading (the σ ≈ 1 state is already close to the endpoint, relative to reference spacing). Under that reading, "fixes an image and does not reach it" restates that the state is near the output and that the model does not memorise. Repairable only by reframing the title, abstract and contributions, or by a new experiment that separates choice from proximity for the public model. | text: Abstract l.11 "only after half of its images are chosen: it fixes an image"; App. F l.1301 "Against unseen images all five models reach about the same" | 4 (core: argument analysis; adjacent: diffusion empirics) | not norm-dependent | Severity rests on the paper's own Table 18 and registered readings, not on a field norm |

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Alternative explanation (late landing) | "Landed late" is read as a property of the non-memorising network's late field. A simpler rival is not excluded: from the exact state at σ = 1 the residual noise (about σ√d ≈ 55) far exceeds the public network's own median distance to its nearest training image (20.04), so any generalising denoiser, including one that never saw the training set, would end off the training image and approach it only as s falls. The paper's own observations, endpoint distance roughly proportional to s at late swaps and relative error at the parameterisation null, fit this rival. Needed: exact→net with the exact field built from unseen images, or with a denoiser trained on disjoint data. | absence: sec. 5.2, App. E–F — expected an exact→net run with an unseen reference set or a disjoint-data denoiser; checked sec. 5.2, Tables 1, 2, 8, 14, 17, 18, App. A.7 planned list | 4 (core: argument analysis) | not norm-dependent | Rival explanation built from the paper's own reported quantities |
| M2 | Cherry-picking / overgeneralisation | The main text says a second seed and two more models "give the same ordering", and sec. 2 generalises to "a network that does not memorise ... lands only late". Yet the fully trained 2000-image model (about half of its own samples are new images) lands from s = 1 and 86% from s = 5, with =L only about 0.56 at s = 5: landing does not follow choice there. Late landing is shown only for the public model (different training regime) and an undertrained 0.5 Mimg model, so the claim's scope is not established. | text: sec. 5.2 l.249 "a second latent seed and two more models give the same ordering (Appendix F)"; App. F l.1287 "the 2000-image model from s = 1 (with 14 to 15% off-atom from s = 5)" | 4 (direct reading of Table 17) | not norm-dependent | Internal inconsistency between the main-text summary and appendix data |
| M3 | Logic chain (theory to evidence) | The paper says the theorem "explains the measurement", but also concedes that the theorem's landing hypothesis holds for most samples that do not land, so the measurements do not separate the outcomes. Part (c) is asymptotic and cannot be checked on a finite schedule, and the quantities are measured in EDM coordinates rather than the theorem's. On off-atom and public samples the network's relative error sits at the c_skip parameterisation null. Read together, the theorem has no demonstrated explanatory link to the swaps; "explains" should be "is compatible with", and the theorem's weight as a contribution should drop accordingly. | text: sec. 1 l.42 "The theorem explains the measurement"; sec. 6 l.286 "so these measurements do not separate the two outcomes" | 4 (core: logic; adjacent: ODE analysis) | not norm-dependent | Contradiction between two of the paper's own statements |
| M4 | Logic chain ("decided late") | The claim that whether the endpoint lands is "decided late" by the field below the switch is not isolated. The window swaps show that landing depends on the handed state. For the memorising model, the off-atom samples' "failure to land is set by the state the network reaches above" σ = 5, an early decision. The control that holds the handed state fixed and varies only the late field is explicitly not run. The "landed late" half of the thesis therefore rests on an untested attribution. | text: sec. 5.2 l.260 "a control that holds the handed state fixed and varies only the late"; App. E l.1229 "their failure to land is set by the state the network reaches above" | 4 (core: causal attribution) | not norm-dependent | The paper's own data show state-dependence; the isolating control is absent |
| M5 | "So what?" test | After the paper's own concessions, the residue is narrow. The choice level is "close to what this concentration predicts" and not claimed as new. Early/late decisions are already described by prior hybrid samplers and collapse-time work. The theorem is untested and rests on a classical vanishing-perturbation argument. The relative error is not a better detector. What remains is the network-first readout (see C1 for its interpretation problem) and a late-landing pattern with an unexcluded generic rival (M1). The contribution bullets claim more than this residue supports. | text: sec. 2 l.77 "is thus close to what this concentration predicts, and we do not claim it as new." | 3 (significance judgement partly subjective) | not norm-dependent: rests on the paper's own concessions, not on a venue standard | The paper's contribution list exceeds what its own disclaimers leave standing |

