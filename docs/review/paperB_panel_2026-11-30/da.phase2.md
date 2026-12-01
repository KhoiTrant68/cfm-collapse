contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "A central claim in the abstract or conclusion relies on an inferential step that the manuscript's own theory or evidence does not license"
block_class: repairable

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status

`NOT_CALIBRATED`. Criteria binding was unavailable for this run (`criteria_binding_unavailable`), so no venue-alignment claim is made anywhere in this report.

### Rationale for the D3 score

The D3 score is block, class repairable. The headline thesis ("chosen early, landed late") is stated per trajectory in the abstract and the conclusion. On the one model where copying varies from sample to sample, the manuscript's own appendix says that whether a sample lands is set early, by the state the network reaches above sigma = 5. Section 5.4 and the conclusion also say that which samples copy can already be read at sigma of about 1. That is the inferential step the evidence does not license (C1). The contradiction can be repaired by narrowing the claim. A model-level reading survives: a memorising network's late field lands from any state it is handed, and a generalising one does not. Restoring coherence therefore needs reframing, not abandoning the contribution, so the block is repairable and not fatal. The MAJOR rows below each weaken a core claim on their own but do not reach rejection level alone.

### What the paper does well

The authors are unusually candid about bookkeeping. They say that net-to-exact landing holds by construction, that the endpoint-anchored separation near sigma = 0.002 is partly circular, that the Heun certificate check validates the implementation and not the model, and that the relative error is not a better detector than the nearest-image distance. They also report a refuted pre-registered prediction (window swap). These concessions make the critique below sharper but also show good faith. Theorem 4.1 and Propositions B.1 and B.2 are short and checkable. I re-derived the last-step clause of Proposition B.2(b) and (e), which the disclosure says was checked only by model-based audits, and it holds: the last step returns D at sigma_{K-1}, so its distance to the atom is at most rho times n plus gamma plus zeta, and g minus n_K exceeds 3 n_K once n_K is below g/4.

### Strongest Counter-Argument

A sceptic would say that the paper's two "decisions" are one geometric fact seen from two sides, and that the "mechanism" is an identity.

First, the "choice". Appendix D and Figure 8 show that the time when the network's net-to-exact endpoint settles on an image (half at s of about 2.5, 90% at about 0.95) is close to the time when the exact posterior at noised test points concentrates on one image (largest weight at least 0.9 for 85% and 96% of points at sigma = 1 and 0.5). That is a property of the training set's geometry at noise level sigma. Any trajectory, from any field, whose state at sigma = 1 lies in a region where the exact posterior has concentrated will "have chosen" in this sense. The public model's own endpoints are nearly equidistant from their two nearest training images (median d1/d2 0.977), so the trajectory is not "headed for" that image in any ordinary sense.

Second, the "landing". Theorem 4.1(a) is the time derivative of a distance. Late in sampling m-star is essentially the nearest image, so the relative error is essentially the distance of the denoiser output from the image divided by the distance of the state from it. A sample that ends near an image must, by the radial identity, have had this ratio below one along the way, and a sample that does not must not. The reported correlations of at least 0.993 between the decrease of log n and the integral of one minus the radial ratio are the discretised identity, not a test.

Third, the paper's own data say that which samples copy is fixed early: AUC 0.988 at sigma of about 1 from the nearest-image distance, AUC 0.999 for rho already at sigma = 1.92 on the 500-image model, and the memorising model's 19 non-copies all land from the exact state, even at s = 5. On this reading, "landed late" describes when the distance is closed, not when the outcome is decided, and the per-trajectory thesis reduces to a model-level statement: some networks contract late onto training images and some do not. The swaps support that model-level statement, but it is much weaker than the abstract's framing.

### Ignored alternative explanations

1. For the public model, "landing from s = 0.5" under exact-to-net is mostly the exact field's residual distance at hand-over. The median d1/sigma_lo stays between 21 and 30 for sigma_lo up to 0.2, and the network shortens the distance by a factor of only about 2 to 3 (Appendix D). The landing clock therefore measures where the exact field's hand-over state falls inside the relative one-third ball, not a capacity of the network (MAJOR M3).
2. The memorising and non-memorising models differ in training-set size, training length, augmentation and, for the 1000-image model, training completion. Any of these could explain the contrast in late contraction that the paper attributes to memorisation (MAJOR M4).

### Unexamined premise

The paper assumes that the relative off-atom criterion (d1/d2 below 1/3) is a faithful stand-in for "lands on a training image" in a 3072-dimensional space. Every landing statement on EDM models, including the swap clocks, inherits that threshold. The paper reports threshold robustness only for AUCs (0.2 and 0.5 in Appendix D), not for the swap clocks that carry the "landed late" timing.

### Minor points (non-blocking)

Minor: the EDM measurements use Proposition B.1 in EDM coordinates, while the abstract presents Theorem 4.1 as the main result. The paper itself says these "are not the quantities of Theorem 4.1" (§5.2, Coordinates). Anchor: text: §5.2 Measurement protocol "These are not the quantities of Theorem 4.1 in the coordinates". Confidence 4 (stated by the authors).

Minor: the title and opening sentence speak of flow and diffusion models in general. The image evidence is one dataset, one EDM architecture, one deterministic 18-step sampler and one latent seed, and no image model trained with the flow-matching loss. The Limitations section concedes this, but the title does not. Anchor: text: §6 "The swaps use one latent seed and 500 samples per model." Confidence 4.

Minor: Theorem 4.2(a) is close to an identity when measured, as the authors say after its statement. Its role as a contribution bullet ("What the loss cannot certify") rests mainly on Proposition A.2, a constructed field that is not shown to be realised by trained networks (Appendix A.2 says so). Anchor: text: App. A.2 "it is not evidence that trained networks realise this field". Confidence 4.

Minor: the reproducibility statement says that every result is proved, while the LLM disclosure says that a hypothesis added to Proposition B.2(b) and (e) was checked only by model-based audits. I checked it and found it correct (above), but the two statements should agree. Anchor: text: LLM statement "which so far has been checked only by model-based audits". Confidence 5 (re-derived).

### Issue List

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| C1 | D3 | Data-conclusion mismatch on the headline thesis. The abstract and conclusion state per trajectory that whether a sample reaches its image is decided later than the choice of the image. On the only model where copying varies per sample (500 images), Appendix D finds that all 19 non-copies land when handed the exact state even at s = 5, so their failure is set early. The paper's detectors read the outcome at sigma of about 1 (AUC 0.988), and rho separates the groups already at sigma = 1.92 (Table 3, AUC 0.999). The window swap (0.1, 0.5] leaves 21% off-atom against 0.2% for (0.1, inf), so the network's field above 0.5 changes landing. The evidence supports a model-level claim (memorising networks contract late from any handed state; generalising ones do not), not the per-trajectory timing in the title and abstract. Repairable by restating the thesis at model level and separating "decided" from "carried out". | text: Abstract "Whether the trajectory reaches that image is decided later." ; App. D "their failure to land is set by the state the network reaches above σ = 5." | 4 (direct reading of the paper's own appendix and tables) | not norm-based | not norm-based |

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | D3 | "Which property decides" is overclaimed. Theorem 4.1 gives two sufficient conditions that are not complementary. Landing (b) uses the relative error with a uniform constant below one and vanishing slack. Non-landing (c) uses a different quantity, the radial ratio, with an integrability rate. Neither is necessary: Appendix B.1 notes that a rotating field can land with relative error equal to one. Between (b) and (c) lies a gap that the theorem does not decide, so the conclusion's "decides the outcome" does not follow. | text: §7 Conclusion "This paper states which property of that error decides the outcome." ; App. B.1 "is sufficient, not necessary" | 5 (theorem statement read directly) | not norm-based | not norm-based |
| M2 | D3 | The empirical "consistency with the theorem" cannot fail as tested. The radial identity holds for any field, so the reported correlation of at least 0.993 between the decrease of log n and the integrated radial ratio is the discretised identity. On the 18-step schedule, the hypothesis of Theorem 4.1(b) (relative error below one at every level) holds for 34 of 41 non-copies and 195 of 200 public-model samples, which do not land. Part (c) is asymptotic and the paper says it cannot be checked. No outcome of these measurements could have contradicted Theorem 4.1, so the abstract's "consistent with the theorem" carries no evidential weight for the mechanism claim. | text: Abstract "The relative error describes how landing happens and is consistent with the theorem." ; §5.4 "since 34 of the 41 off-atom samples, and 195 of the 200 samples of" | 4 (follows from the paper's own statements and Table 3) | not norm-based | not norm-based |
| M3 | D3 | The public model's "landing clock" is attributed to the network but tracks the exact field's hand-over distance. Under exact-to-net, median d1/sigma_lo stays between about 21 and 30 for sigma_lo from 0.02 to 0.2 (Table 2), and Appendix D estimates that the network shortens the remaining distance only by a factor of about 2 to 3, near the neither-contract-nor-expand boundary. The on-atom share at small s therefore measures how close the exact field got before hand-over, against a relative one-third threshold, and not when the network lands. The abstract's "the public model lands half of them only from sigma of about 0.5", and the timing gap between choice (2.48) and landing (0.51) built on it, are misattributed. | text: Abstract "the public model lands half of them only from σ ≈ 0.5" ; App. D "this is partly because little time is left" | 4 (from Table 2 and the paper's own estimate) | not norm-based | not norm-based |
| M4 | D3 | The contrast between memorising and non-memorising models is confounded. The memorising 500-image models were trained here without augmentation for 10 Mimg. The comparison models are the public checkpoint, whose training regime differs and is not reported in the manuscript, and a 1000-image model stopped at 0.5 Mimg that the authors expect to be undertrained. An undertrained model that does not contract late is not evidence about generalising models. The balanced 2000-image model, the only one where half the samples land and the per-sample question is testable, is left out of all swaps. The inference that late contraction distinguishes memorisation, rather than training length or augmentation, is not isolated. | text: App. D "we expect it to be undertrained" ; §6 "They leave out the 2000-image model, on which half of the samples land" | 4 (training details as reported; public-checkpoint regime from the cited EDM paper) | not norm-based | not norm-based |
| M5 | D3 | The "choice" is credited to the network but coincides with exact-posterior concentration, a property of the training set's geometry. Appendix D shows that the share of net-to-exact endpoints on the network's image (90% and 96% at s = 1 and 0.5) matches the share of noised test points whose largest exact posterior weight is at least 0.9 (85% and 96%). Public-model endpoints are nearly equidistant from their two nearest images (median d1/d2 0.977), so the trajectory is not headed for that image. A more parsimonious reading is that any state at sigma of about 1 lies in an already concentrated posterior basin, and that "choice" measures where the network's state sits in that geometry, not a decision the sampler makes. The abstract's "headed for" wording outruns this. | text: Abstract "Which training image a trajectory is headed for is fixed by σ ≈ 1" ; App. D "is close to the share of points whose largest weight at σ = s is at least 0.9, 85 and 96%" | 3 (alternative reading; the 87.9% vs 2.6% latent-control result partly counters it) | not norm-based | not norm-based |
