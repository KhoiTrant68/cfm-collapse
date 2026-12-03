contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Design limitations or sensitivity gaps are present and acknowledged but only partially addressed"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "scope hedges are inconsistent across sections"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Methodology Review Report (Peer Reviewer 1)

Reviewer identity: an ML evaluation methodologist with a statistics background in experimental design and causal identification, working on interventional analyses of trained networks (activation-patching and component-swap designs) and on resampling-based inference for generative-model metrics. I do not judge the correctness or novelty of Theorem 4.1 or how the paper sits in the diffusion-theory literature.

Overall recommendation (this seat only, not a panel decision): Major Revision. Confidence: 4 (the swap design, the reference-set control and the inference are in my core area; the theory is outside my remit).

Calibration status: `NOT_CALIBRATED`.

Criterion-bound judgements: no criteria binding was resolved for this panel, so I make no claim of conformance with formal venue criteria. Against the contract dimensions I own or am eligible for: D1 (methodology rigor) PARTLY_MEETS, decision-bearing; D3 (argumentative coherence) PARTLY_MEETS, decision-bearing. Both judgements rest on the findings W1 to W12 below.

### Summary assessment

The paper swaps the trained EDM denoiser for the exact posterior-mean denoiser at one of eight noise levels, in both directions, on class-conditional CIFAR-10 models trained on 500, 1000 (undertrained), 2000 and 50000 (public checkpoint) images. Its main methodological contribution is a control: the exact field is built once from the model's training images and once from the same number of images the model never saw. Only the seen-minus-unseen difference is read as training-set-specific. The control is a real improvement over the hybrid-sampler literature, and the paper is unusually open about by-construction artefacts, conventions and post hoc analyses. The appendices also report robustness checks over the on-atom criterion and the switch placement.

The inferential layer does not yet match the claims. (1) The headline "the public model behaves the same on both sets" is an absence of a detected difference. No interval is given on the paired seen-minus-unseen difference and no margin is stated (W1). (2) The control itself was run on one latent seed, one on-atom criterion and one switch convention; the robustness and replicate analyses cover only the seen set (W3). (3) For the public model the "seen" set is a 1000-per-class subsample of its 5000-per-class training set. This pulls the seen arm toward the unseen arm, and reference-set density alone moves the readouts by amounts comparable to the effects being contrasted (W4). (4) The memorising/non-memorising contrast is confounded with training recipe. The only matched-recipe model without copies (the undertrained 1000-image model) shows a large seen–unseen landing gap, which complicates the reading "grows with memorisation" (W2). The paper says most of this itself, but the abstract, the title framing and the conclusion are stated more firmly than the evidence allows. Most of these issues can be fixed by re-analysing stored outputs plus a few cheap swap runs (about 4 minutes per run on one A30, as the paper reports).

### S1: A control that targets the right confound
The seen/unseen design asks the question a swap readout cannot answer by itself: whether a readout reflects the training set or the geometry of any dense reference set. Set sizes are matched within each model (Appendix F), so the most obvious density confound is controlled within each comparison. This is the paper's strongest methodological asset and it changes the interpretation of the earlier hybrid-sampler readouts.
**Evidence Anchor**: text: Section 1, line 34 "Only the difference between the two"

### S2: By-construction artefacts are identified and excluded
The paper shows that net→exact is on-atom by construction, because the final Euler step returns the exact field's output with 2σ² = 8×10⁻⁶. It drops the off-atom column of that direction from inference, and it labels the last-step AUC comparisons as bookkeeping. Few swap/patching papers check their readouts for this kind of trivial determination.
**Evidence Anchor**: table: Table 1 caption and Appendix E "Swap protocol" paragraph

### S3: Sensitivity analyses over criterion and switch convention
Tables 13 and 14 recompute the seen-set readouts under four on-atom criteria and two switch-placement conventions, with paired bootstrap intervals. Table 17 adds a second latent seed on five models, and the near-tie stratification of =L explains the shortfall from one. I recomputed the internal consistency of the near-tie bins: 23 + 90 + 167 + 220 = 500, and (23 + 90 + 164 + 171)/500 = 0.896 matches Table 1.
**Evidence Anchor**: table: Appendix E, Tables 13 and 14

### S4: Pre-stated and post hoc readings are separated
The paper records what it expected before the control and before the window swaps. It reports that the window prediction was refuted and that neither stated reading for =L held as written, and it says that the landing comparison was not pre-stated. This is a level of disclosure the field rarely reaches.
**Evidence Anchor**: text: Section 6, line 296 "The readings we stated before the control concerned =L"

### S5: Numbers are regenerable from stored outputs
Every table maps to a named script, and a verification script checks the printed tables against the saved runs.
**Evidence Anchor**: text: Reproducibility statement, line 489 "The anonymised supplementary code regenerates every number in the paper"

### W1: "Same for seen and unseen" is asserted without an equivalence margin or an interval on the difference
**Problem**: The thesis-bearing statement for the public model is that both readouts are the same on training and unseen images: =L 0.900 vs 0.896 at s = 1, 0.384 vs 0.396 at s = 5, and half-landing level 0.56 vs 0.56. Table 3 gives no intervals at all. Table 18 gives Wilson intervals only for the unseen arm and none for the paired difference. The half-landing equality has no interval. No margin is stated for what would count as "the same".
**Evidence Anchor**: text: Section 1, line 38 "give the same curves for the two sets"
**Why it matters**: With 500 samples, a back-of-envelope unpaired SE on a 0.9 share is about 0.019 per arm, so the difference is only resolved to roughly ±4 points (a paired analysis would be tighter). That excludes a gap the size of the memorising models' gap (10–14 points at s = 1) but not a smaller training-specific effect. The data probably support a bounded-difference claim. As written, the paper claims equality.
**Suggestion**: For each readout, report the paired seen-minus-unseen difference with a paired bootstrap interval over latents (same latents are used in both arms), including the half-landing level. Pre-specify a margin anchored to the memorising models' effect (for example, one quarter of the 500-image gap) and run a TOST or interval-inclusion test. Then rephrase the abstract and Section 7 as "no difference larger than X".
**Severity**: Major
**Confidence**: 5 — core expertise: equivalence testing and resampling inference

### W2: The memorising/non-memorising contrast is not attributable to memorisation
**Problem**: The non-memorising arm consists of the public model (200 Mimg, augmentation, N = 50000) and a 1000-image model stopped at 0.5 Mimg. No model trained with the subset recipe to convergence produces only new images. The one matched-architecture model that produces no copies, the undertrained 1000-image model, still shows a large seen–unseen landing gap (half-land 1.33 vs 0.39, Table 3). So the landing gap is present without copying, and the public model's null could come from N, training length or augmentation. The paper acknowledges the recipe confound (Section 6), yet Section 5.2 concludes that the training-specific part grows with memorisation.
**Evidence Anchor**: text: Section 5.2, line 245 "what is specific to the training set grows with memorisation"
**Why it matters**: The paper's interpretive arc (memorising models lock in early; the public model's early choice is generic) is a cross-model contrast. With recipe, N and training length varying together, and one model per condition, the design does not identify which factor removes the seen–unseen gap.
**Suggestion**: Either (a) run the paper's own proposed experiment (vi): a subset model trained with the public recipe, and/or a 5000-image or 50000-image model trained with the subset recipe, then compare seen-minus-unseen gaps at matched recipe; or (b) restate the claim as a description of these specific models, drop "grows with memorisation", and discuss the 1000-image model's gap as evidence against a copying-only reading.
**Severity**: Major
**Confidence**: 4 — core expertise: causal identification in multi-factor comparisons

### W3: The control is run on one latent seed, one criterion and one switch convention
**Problem**: The robustness tables (13, 14) and the replicate seed (Table 17) cover only seen-set runs. Table 3 and Table 18, which carry the control, use latent seed 0 only and the d1/d2 < 1/3 criterion only. The text says the seen and unseen runs share each convention, but no seen-vs-unseen comparison is reported under the alternative criteria (half-land ranges 0.148–1.132 across them) or under the geometric-mean switch placement (=L at σ = 1 falls from 0.896 to 0.830).
**Evidence Anchor**: text: Table 3 caption "500 samples per model, latent seed 0."
**Why it matters**: The paper's central contribution is the difference, and the difference is the quantity with no sensitivity analysis. A convention that shifts both arms equally leaves the claim intact, but that has to be shown, especially for landing, where criteria change the level by a factor of eight.
**Suggestion**: Recompute Table 3 under all four criteria and both switch conventions from the stored per-sample outputs (the paper says these are kept), and rerun the unseen arm with latent seed 1. Report the paired differences with intervals (see W1).
**Severity**: Major
**Confidence**: 5 — core expertise: sensitivity analysis of evaluation pipelines

### W4: For the public model the "seen" arm is a 20% subsample of the training set, which pulls it toward the unseen arm
**Problem**: For the public model the seen reference set is 1000 of the 5000 training images per class. It is matched in size to the test set, which is a sound choice for density. But =L asks whether the state and the endpoint share their nearest reference image. If the network were heading toward a specific training image, that image is absent from the seen subsample with probability 0.8, so the seen arm then measures nearest-neighbour geometry over images that are, locally, as good as unseen. Density matters in its own right too: going from 5000 to 1000 images per class changes =L at s = 5 from 0.306 (Table 1) to 0.384 (Table 3) and half-land from 0.51 to 0.56. These shifts are as large as the memorising models' seen–unseen fall at s = 0.5 (5.0–5.8 points).
**Evidence Anchor**: text: Section 5.2, line 211 "for the public model the 10000 test images, against 1000 of its training images"
**Why it matters**: The design is weakest exactly where the paper draws its headline null. A subsampled seen arm biases the public-model comparison toward "no difference" for =L, and the reported equality partly reflects that construction.
**Suggestion**: Report the public model's =L and landing against several disjoint 1000-per-class training subsamples, giving the subsample-to-subsample spread as a reference distribution for the seen–unseen gap. Also report a density-matched variant: the test set against a training subsample chosen to match the test set's nearest-neighbour distance distribution. For the subset models, repeat with more than one unseen draw.
**Severity**: Major
**Confidence**: 4 — core expertise: reference-set construction for nearest-neighbour metrics

### W5: Known CIFAR-10 test/train near-duplicates are not handled in the unseen set
**Problem**: Several percent of CIFAR-10 test images have near-duplicates in the training set (a known property of the dataset). For the public model, unseen images with a trained near-twin contaminate the unseen arm with effectively seen images. For the subset models, the unseen set drawn from the rest of the training set can also contain near-duplicates of subset images.
**Evidence Anchor**: absence: Section 5.2, Section 6 and Appendix F — expected deduplication or a near-duplicate audit of the unseen reference sets; checked main text, Appendix E, Appendix F, Tables 3 and 18 and a full-text search for duplicate terms
**Why it matters**: The contamination biases toward the null. It is probably small in magnitude, but it is about the size of the resolution of the equality claim (W1).
**Suggestion**: Remove test images with a training near-duplicate (pixel or feature-space threshold) and recompute Table 3. Report how many were removed.
**Severity**: Minor
**Confidence**: 4 — applying a known dataset property to the design

### W6: The "chosen early" readout is mostly a nearest-neighbour statistic on near-tied endpoints, yet title and Figure 1 present it as a choice
**Problem**: For the public model, the swap adds little to the state: the argmax of the exact posterior at the handed state already gives 88.6% against 89.6% after the swap. The learned endpoints are almost equidistant from their two nearest images (median d1/d2 = 0.977), and =L is 0.777 on the 220 samples with d1/d2 ≥ 0.98. The image "chosen" by a model that makes no copies is the nearest reference image to a non-copy sample, and that label is unstable under near-ties. Section 5.2 concedes that =L is not a choice of a training image, but the title and the Figure 1 caption describe the public model as choosing its image early.
**Evidence Anchor**: text: Figure 1 caption "The trained sampler chooses its image early and lands late"
**Why it matters**: The framing is in effect a construct-validity question about the readout. The main readout for the non-memorising model is not a choice of an image, and the paper's own analysis shows this.
**Suggestion**: Reframe "choice" as "nearest-reference-image stability", restrict the =L claims to samples that are not near-tied (Table 13 already does this), and align the title, abstract and Figure 1 with the Section 5.2 reading.
**Severity**: Major
**Confidence**: 4 — core expertise: construct validity of intervention readouts

### W7: Exact→net landing mixes the hand-over state with the late field
**Problem**: The hand-over distance was not recorded, so a landing level combines how far the exact field has contracted the state by s with how well the network contracts afterwards. The appendix estimate of an effective relative error between 0.55 and 0.9 depends on an assumed hand-over distance.
**Evidence Anchor**: text: Section 5.2, line 252 "so its landing level reflects that hand-over as well as the late field"
**Why it matters**: The seen and unseen arms share this mechanism and have matched set sizes, so the contrast is less affected than the absolute levels. Still, the hand-over distance could differ between arms if the network's late field interacts with reference-set geometry.
**Suggestion**: Record n at the hand-over step for both arms (cheap to rerun) and report landing conditional on it, or the hand-over distribution per arm.
**Severity**: Minor
**Confidence**: 4 — core expertise: swap/patching designs

### W8: The abstract's landing levels are single numbers from a criterion-dependent readout
**Problem**: The abstract and conclusion state σ ≈ 0.56 and σ ≈ 0.15 as landing levels. Under the paper's four on-atom criteria the public model's half-landing level spans 0.148 to 1.132. The ordering (choice before landing) is robust; the levels are not.
**Evidence Anchor**: table: Appendix E, Table 14 bottom block, half land from s under four criteria
**Why it matters**: Readers will take σ ≈ 0.56 as a property of the model rather than of the d1/d2 < 1/3 convention.
**Suggestion**: Report the level as conditional on the criterion in the abstract, or report the criterion-robust ordering instead.
**Severity**: Minor
**Confidence**: 5 — direct reading of the reported tables

### W9: Uncertainty is quantified over samples only, with one or two training runs per configuration
**Problem**: The 2000-image, 1000-image and public models are single training runs. For the two 500-image models, subset seed and training seed are confounded (seed 0 with seed 0, seed 1 with seed 1). All bootstrap and Wilson intervals resample generated samples. There is one dataset, one deterministic 18-step sampler and two latent seeds.
**Evidence Anchor**: text: Section 6, line 276 "The EDM experiments use one dataset, three fully trained"
**Why it matters**: Statements about classes of models ("models that memorise", "within one training recipe") need between-run variance. The very large memorising-model effects (≥ 5 vs 0.15) replicate across the two 500-image models, so this mainly limits the 2000-image and cross-model claims.
**Suggestion**: Add at least two more training seeds for the 2000-image configuration with separate subset and training seeds, and label sample-level intervals as conditional on the trained model.
**Severity**: Minor
**Confidence**: 5 — core expertise: levels of replication in ML evaluation

### W10: The main text does not say that the pre-stated readings failed
**Problem**: Appendix F reports that neither stated reading held as written: the 500-image falls of 9.8 and 13.6 points straddle the 10-point threshold, and the 1000-image model rises. Section 6 says only which readings were pre-stated. Section 5.2 then gives a post hoc reading of =L ("the control decides what =L means") without telling the reader that this reading was not the pre-stated one.
**Evidence Anchor**: text: Appendix F "Neither stated reading holds as written."
**Why it matters**: Main-text readers, who are not obliged to read the appendix, cannot see that the interpretation of the control is post hoc.
**Suggestion**: Add one sentence in Section 5.2 stating that the pre-stated readings were not met as written and that the reading given is post hoc.
**Severity**: Minor
**Confidence**: 5 — direct reading

### W11: Landing and settling levels are interpolated on a coarse eight-level grid
**Problem**: The half and 90% levels are interpolated linearly in log s between swap levels that are a factor of 2 to 2.5 apart, and these interpolated values are what the paper compares (0.56 vs 0.56). The bootstrap resamples latents but not the interpolation, so the intervals understate the uncertainty about where the curve actually crosses.
**Evidence Anchor**: text: Table 3 caption "Half land from s: swap level,"
**Why it matters**: Equal interpolated values between the same two grid points (1 and 0.5) carry less information than they appear to.
**Suggestion**: Add swap levels between σ = 1 and 0.2 (for example by finer schedules or by switching mid-step), or compare the full landing curves level by level instead of interpolated crossings.
**Severity**: Minor
**Confidence**: 4 — core expertise: curve-summary inference

### W12: The subset model weights are not released
**Problem**: The supplement regenerates numbers from stored outputs, but rerunning the control needs retraining the subset models, since their weights are not part of the submission.
**Evidence Anchor**: text: Reproducibility statement, line 490 "the weights of the subset EDM"
**Why it matters**: Independent groups cannot rerun the seen/unseen control on the same networks. Retraining at single-A30 cost is feasible, but it adds training-run variance (W9).
**Suggestion**: Release the four subset checkpoints with the camera-ready version.
**Severity**: Minor
**Confidence**: 4 — reproducibility norms at the venue

### Detailed comments

Research question and design. The question (which property of the learned field's error decides landing, and when the outcome is fixed) is well posed. The bidirectional swap is an appropriate interventional design, and the paper correctly identifies that net→exact can only report which image was reached, while exact→net is uninformative on a memorising model. The seen/unseen control is the right idea; W2 to W5 concern how well it isolates its target.

Analysis and reporting. I recomputed several reported Wilson intervals (for example 0.896 with n = 500 gives [0.866, 0.920]; 0.214 with n = 500 gives [0.180, 0.252]; 16/23 gives [0.491, 0.844]) and they match. Reported shares are reachable at their stated denominators (Arithmetic Receipts below). No arithmetic inconsistency was found. The intervals are, however, all marginal or over samples (W1, W9).

Methodological fallacies checked: absence of evidence as evidence of absence (W1); confounded comparison across conditions that differ in several factors (W2); construct drift between readout and label (W6); HARKing risk, mitigated by disclosure but not in the main text (W10). No p-hacking pattern is present, since no significance tests are used.

Main text versus appendix. The main text carries the claims, but the control's sensitivity, the replication and the failed pre-stated readings are visible only in the appendices.

### Questions for authors
1. What is the paired bootstrap interval on the public model's seen-minus-unseen =L at s = 1 and on the half-landing level difference, and what margin would you accept as "the same"?
2. Across disjoint 1000-per-class training subsamples, how much does the public model's =L and half-landing level vary?
3. Does the seen–unseen equality for the public model hold under the d1/d2 < 0.2, < 0.5 and absolute-distance criteria, and under the geometric-mean switch placement?
4. How do you reconcile the 1000-image model's large landing gap (1.33 vs 0.39) without copies with the reading that the training-specific part grows with memorisation?
5. How many CIFAR-10 test images used in the unseen arm have a near-duplicate in the training set?

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: text: Section 5.2, line 220 "already equals that of the learned endpoint for 88.6%"
reported_inputs: share 88.6% (0.886) of public-model samples at s = 1; N = 500 samples; binary per-sample outcome; reported to 3 significant decimals
assumptions: share is an unweighted count over the stated 500 samples; conventional round-half-up to the reported precision
derivation: 0.886 x 500 = 443.0; 443/500 = 0.886000
derived_value_or_range: 443/500 = 0.886
comparison_rule: reported value must lie in the rounding interval and equal k/500 rounded to 3 decimals for some integer k
rounding_interval: [0.8855, 0.8865)
nearest_achievable: 442/500 = 0.884, 443/500 = 0.886, 444/500 = 0.888
status: consistent

### AR2
procedure_id: grim
evidence_anchor: table: Appendix E, Table 13, public column "=L, d1/d2 < 0.9", s = 5 row
reported_inputs: share 0.696; N = 23 samples kept; binary outcome; 3 decimals
assumptions: unweighted count over the stated 23 samples; round-half-up
derivation: 0.696 x 23 = 16.008; 16/23 = 0.695652, which rounds to 0.696
derived_value_or_range: 16/23 = 0.69565
comparison_rule: some integer k with k/23 inside the rounding interval
rounding_interval: [0.6955, 0.6965)
nearest_achievable: 15/23 = 0.65217, 16/23 = 0.69565, 17/23 = 0.73913
status: consistent

### AR3
procedure_id: grim
evidence_anchor: text: Appendix F, line 1325 "0.982 (167, [0.95, 0.98)) and 0.777 (220, at least 0.98)"
reported_inputs: shares 0.982 with N = 167 and 0.777 with N = 220; binary outcome; 3 decimals
assumptions: unweighted counts over the stated bin sizes; round-half-up
derivation: 0.982 x 167 = 163.99 so k = 164, 164/167 = 0.982036; 0.777 x 220 = 170.94 so k = 171, 171/220 = 0.777273; bin totals 23 + 90 + 167 + 220 = 500 and (23 + 90 + 164 + 171)/500 = 0.896 as in Table 1
derived_value_or_range: 164/167 = 0.98204; 171/220 = 0.77727
comparison_rule: some integer k with k/N inside the rounding interval for each reported share
rounding_interval: [0.9815, 0.9825) and [0.7765, 0.7775)
nearest_achievable: 163/167 = 0.97605, 164/167 = 0.98204, 165/167 = 0.98802; 170/220 = 0.77273, 171/220 = 0.77727, 172/220 = 0.78182
status: consistent

### AR4
procedure_id: grim
evidence_anchor: table: Appendix F, Table 18, row "2000", s = 1, unseen
reported_inputs: share 0.808; N = 500; binary outcome; 3 decimals
assumptions: unweighted count over 500 samples; round-half-up
derivation: 0.808 x 500 = 404.0; 404/500 = 0.808
derived_value_or_range: 404/500 = 0.808
comparison_rule: some integer k with k/500 inside the rounding interval
rounding_interval: [0.8075, 0.8085)
nearest_achievable: 403/500 = 0.806, 404/500 = 0.808, 405/500 = 0.810
status: consistent

### AR5
procedure_id: grim
evidence_anchor: table: Appendix E, Table 13, 500-image column "=L, d1/d2 < 0.9", s = 5 row
reported_inputs: share 0.943; N = 488 samples kept; binary outcome; 3 decimals
assumptions: unweighted count over the stated 488 samples; round-half-up
derivation: 0.943 x 488 = 460.18; 460/488 = 0.942623, which rounds to 0.943
derived_value_or_range: 460/488 = 0.94262
comparison_rule: some integer k with k/488 inside the rounding interval
rounding_interval: [0.9425, 0.9435)
nearest_achievable: 459/488 = 0.94057, 460/488 = 0.94262, 461/488 = 0.94467
status: consistent
