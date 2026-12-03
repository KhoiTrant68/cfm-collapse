contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Confounds or design limits that are acknowledged but not controlled, thin replication (few seeds or one dataset)"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "post hoc analyses that are labelled but still drive the narrative, or pre-stated predictions that failed and are reported but whose failure is under-weighted in the conclusions"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Methodology Review Report (Peer Reviewer 1)

Reviewer identity: an ML evaluation methodologist with a statistics background in experimental design and causal identification, specialising in interventional analyses of trained networks (activation-patching and component-swap designs) and resampling-based inference for generative-model metrics. Focus of this review: whether the seen/unseen control isolates what it claims to, whether confounds and the level of uncertainty quantification match the claims, and whether the claims of sameness have the inferential status the abstract gives them. I do not judge the correctness or novelty of Theorem 4.1 or the placement in the diffusion-theory literature.

Overall recommendation: Major Revision (by general NeurIPS standards of soundness and reproducibility; no formal venue criteria were bound for this review, criteria_binding_unavailable).

Confidence score: 4 (core expertise for the interventional design and resampling inference; the EDM-specific sampler details are checked against the appendix rather than from independent experience). Confidence is an uncertainty/scope disclosure only.

Calibration status: `NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D1 methodology_rigor | sprint contract D1 (no venue criteria bound) | PARTLY_MEETS | Section 5.2 control; Tables 3, 13, 14, 17, 18 | The seen/unseen control is a genuine identification device with matched set sizes, but uncertainty is over samples only, the public-model seen arm is one 1000-per-class draw, test-train near-duplicates are not handled, and the recipe confound is acknowledged rather than controlled | Repairs are mostly re-analyses of stored outputs plus cheap reruns of the swap | yes, warn on a mandatory dimension |
| D3 argumentative_coherence | sprint contract D3 (no venue criteria bound) | PARTLY_MEETS | Abstract; Section 5.2 Reading; Section 6; Appendix F | Sameness on the public model is asserted in the abstract without a margin or a paired interval; the pre-stated readings failed and the main narrative rests on comparisons that were not pre-stated | Point estimates are close, so equivalence at a reasonable margin is plausible but not shown | yes, warn on a mandatory dimension |

These judgements are not totalled or mapped mechanically to the recommendation.

### Summary Assessment

The paper swaps a trained class-conditional EDM denoiser for the exact empirical posterior-mean denoiser at a noise level s, in both directions, on CIFAR-10 models trained on 500, 1000, 2000 and 50000 images, and repeats each swap with the exact field built from an equal number of images the network never saw. The seen-minus-unseen contrast is the paper's key methodological idea and it is well motivated: it separates readouts that any denoiser near any image would produce from readouts specific to the training set. The reporting is unusually transparent: by-construction artefacts of net→exact are flagged, conventions and criteria are varied in appendix tables, a second latent seed is run, and failed pre-stated readings are reported in Appendix F. Every proportion I recomputed is arithmetically consistent with its stated sample size. The main weaknesses concern inference rather than arithmetic. The headline claim that the public model "behaves the same" on seen and unseen images is supported by close point estimates but not by a paired interval or an equivalence margin; the seen arm for the public model is one 1000-per-class subsample of 5000, and reference-set density alone moves the readouts more than the seen/unseen difference does; test-train near-duplicates are not removed; uncertainty is quantified over 500 samples of one network rather than over training runs or reference subsamples; and the comparisons that drive the main-text reading (s = 5, landing) were not the pre-stated ones, which failed. These are repairable, mostly from stored outputs, so I recommend major revision rather than rejection.

### Strengths

### S1: A control that targets the right counterfactual
Building the exact field from an equal number of unseen images, with the same latents, sampler and criterion, directly addresses the main threat to every earlier hybrid-sampler readout, namely that the readout reflects the geometry of any dense image set rather than the training set. Equal set sizes on every model (Appendix F) remove the most obvious density confound from the contrast itself.
**Evidence Anchor**: text: Section 5.2, lines 209-210, "As a control we repeat every swap with the exact field built from as many images that the model never saw"

### S2: Pre-stated readings and refuted predictions are reported, not hidden
Appendix F states the comparison and two readings before the unseen-reference run and reports that neither held; Appendix E reports that the only new window prediction was refuted. This is good practice and makes the forking-path concerns below auditable at all.
**Evidence Anchor**: text: Appendix F, lines 1305-1306, "Before the run we stated the comparison of =L at s = 1 and 0.5, and two readings"

### S3: Measurement-validity reasoning about by-construction outcomes
The paper recognises that net→exact ends on a training image by construction (the final Euler step returns the exact field's output) and therefore reads only =L from that direction, and that the late-step separation of the relative error is partly bookkeeping. These are the right cautions for an interventional design.
**Evidence Anchor**: text: Section 5.2, line 199, "Net→exact ends on a training image by construction"

### S4: Sensitivity analyses on conventions and criteria, with intervals and a latent-seed replicate
Tables 13 and 14 vary the switch-placement convention and four on-atom criteria with Wilson and paired-bootstrap intervals, and Table 17 repeats the swaps on a second latent seed for five models. The ordering "settled before landed" on the non-memorising models holds under every criterion.
**Evidence Anchor**: table: Table 14, half-land and 90%-land levels under four on-atom criteria with paired bootstrap intervals

### Weaknesses

### W1: Sameness on the public model is asserted without a paired interval or an equivalence margin
**Problem**: The abstract, Section 5.2 and the Conclusion state that the public model behaves the same on seen and unseen images (=L 0.900 vs 0.896 at s = 1; 0.384 vs 0.396 at s = 5; half-landing 0.56 vs 0.56). Table 3 reports point values only; Table 18 gives a Wilson interval for the unseen marginal but none for the seen value and none for the difference; the half-landing levels of Table 3 carry no interval at all. Seen and unseen runs share latents, so a paired analysis is available but not reported. An unpaired back-of-envelope standard error for a difference of two shares near 0.9 at n = 500 is about 0.019 (95% half-width about 3.7 points), and about 6 points near 0.39, so the data are compatible with small seen-specific effects that the paper's wording excludes.
**Evidence Anchor**: text: Abstract, lines 9-10, "The public model behaves the same on both sets"
**Why it matters**: This is the paper's central empirical claim, and absence of a detected difference is not evidence of sameness unless a margin is stated and the interval for the difference lies inside it.
**Suggestion**: Report paired differences (seen minus unseen) for =L at every s and for the half-landing level, with paired bootstrap intervals over latents, and a TOST-style equivalence statement at a margin justified in advance, for example a fixed fraction of the memorising models' seen-minus-unseen gap (48 points at s = 5, about 10 points at s = 1). Put the intervals in Table 3.
**Severity**: Major
**Confidence**: 5 — core expertise: equivalence testing and resampling inference

### W2: The public model's seen arm is one subsample, and reference-set density moves the readouts more than the contrast does
**Problem**: For the public model, the seen reference is 1000 of 5000 training images per class and the unseen reference is the test set. With all 5000 training images per class, =L at s = 5 is 0.306 (Table 1) and half-landing is 0.51 with interval 0.47 to 0.54 (Table 2); with the 1000-per-class seen subsample these become 0.384 and 0.56 (Table 3). The density effect (about 8 points on =L; 0.56 lies outside the 0.51 interval) is larger than the seen-minus-unseen difference being interpreted (about 1 point). The main text quotes both densities as if they were one quantity (89.6% in the Figure 1 caption from Table 1, 90.0% "against training images" in line 38; 0.51 in line 231 and 0.56 in the abstract). Variability over which 1000-per-class subsample is drawn is never quantified, and 80% of the model's training images are excluded from the seen arm, which could dilute a training-specific =L signal toward the excluded images.
**Evidence Anchor**: text: Section 5.2, lines 211-212, "and for the public model the 10000 test images, against 1000 of its training images"
**Why it matters**: The control is only as good as the match between its two arms. When density shifts the readout more than the effect of interest, the reference subsample becomes a source of variance the reported intervals do not cover, and readers cannot tell which public-model numbers are comparable.
**Suggestion**: Repeat the seen arm on the five disjoint 1000-per-class folds of the training set and report the spread; optionally split both arms into matched halves to obtain a reference-subsample variance for the unseen arm too. Label every public-model number with its reference density and compare seen and unseen only at matched density in the main text.
**Severity**: Major
**Confidence**: 4 — core expertise: design of matched control conditions

### W3: Test-train near-duplicates are not removed from the unseen reference
**Problem**: The CIFAR-10 test set is known to contain a few percent of images that are near-duplicates of training images (as reported in the dataset-cleaning literature). For the public model these test images are effectively seen, which biases the unseen arm toward the seen arm, exactly in the direction of the sameness claim. The manuscript does not mention deduplication.
**Evidence Anchor**: absence: Section 5.2 control and Appendix F unseen reference set — expected deduplication of CIFAR-10 test images against the training set, or a sensitivity check excluding near-duplicates; checked Section 5.2, Section 6, Appendix E, Appendix F, Table 3 and Table 18 captions
**Why it matters**: The likely contamination is a few percent, too small to explain the absence of a large effect but of the same order as any equivalence margin under W1.
**Suggestion**: Remove known near-duplicate test images (or the nearest-neighbour matches below a pixel or perceptual threshold) from the unseen reference and rerun the public-model control; report the change.
**Severity**: Minor
**Confidence**: 4 — core expertise in evaluation-set contamination; the exact contamination rate is from memory of the dataset-cleaning literature

### W4: The comparisons that drive the main-text reading are not the pre-stated ones, and the main text does not say the pre-stated readings failed
**Problem**: Appendix F pre-stated a comparison of =L at s = 1 and 0.5 with two readings; neither held (the first 500-image model falls 9.8 points at s = 1, just short of the stated 10). The main-text reading then rests on =L at s = 5 (0.93 vs 0.45) and on the landing comparison, neither of which was pre-stated. Section 6 says the stated readings "concerned =L only" and that landing was not stated in advance, but does not say that the stated readings did not hold, and Table 3 does not mark which columns are exploratory.
**Evidence Anchor**: text: Appendix F, line 1311, "Neither stated reading holds as written." and Section 6, line 296, "The readings we stated before the control concerned =L only"
**Why it matters**: With eight swap levels, two directions, two conventions and four criteria, the space of possible contrasts is large; readers need to know which result was confirmatory to weigh the conclusion.
**Suggestion**: State in the main text, next to Table 3, that the pre-stated readings at s = 1 and 0.5 did not hold as written and that the s = 5 and landing contrasts are exploratory; mark exploratory columns in Table 3; present the s = 1 and 0.5 results first.
**Severity**: Major
**Confidence**: 5 — core expertise: confirmatory versus exploratory reporting

### W5: Uncertainty is quantified over samples, while several claims are about models and training regimes
**Problem**: All intervals (bootstrap and Wilson) are over the 500 latents of one network and one reference set. There are two training runs at 500 images (with subset and training seed tied), one at 2000, one undertrained run at 1000, and one public checkpoint. The two 500-image runs differ by 3.8 points on unseen =L at s = 1 (0.898 vs 0.860), which is of the same order as the public model's seen/unseen difference and as plausible equivalence margins. The claim that the training-specific part "grows with memorisation, within one training recipe too" rests on two training-set sizes with one run at 2000 images.
**Evidence Anchor**: text: Appendix E, lines 1132-1133, "50 images per class with subset and training seed 0 (the first 500-image model) and seed 1 (the second)"
**Why it matters**: Between-run variance is the relevant variance for statements about what models of a given configuration do; sample-level intervals understate it and the subset draw and initialisation cannot be separated.
**Suggestion**: Report per-run values side by side with a between-run spread where two runs exist, separate subset seeds from training seeds, add at least one more 2000-image run, and phrase the scaling claim as an observation on these runs (the grid of Appendix A.7(vi) would settle it).
**Severity**: Major
**Confidence**: 4 — core expertise: levels of replication in ML experiments

### W6: The abstract juxtaposes memorising and public models without the recipe confound
**Problem**: The memorising subset models were trained for 10 Mimg without augmentation; the public model for 200 Mimg with augmentation; the 1000-image comparator was stopped at 0.5 Mimg and is described as likely undertrained. Section 5.2 and Section 6 state this clearly, but the abstract presents "a model that memorises" against "the public model" without it, inviting attribution of the contrast to memorisation or N.
**Evidence Anchor**: text: Abstract, lines 8-9, "A model that memorises lands on its training images from every swap level"
**Why it matters**: The abstract is what most readers take away; the contrast cannot currently be attributed to memorisation rather than recipe.
**Suggestion**: Add one clause to the abstract naming the recipe difference, and avoid using the undertrained 1000-image model as evidence for what non-memorising models do.
**Severity**: Minor
**Confidence**: 4 — core expertise: confound reporting

### W7: Sensitivity of the seen-minus-unseen contrast is not reported, only sensitivity of the seen levels
**Problem**: The half-landing level ranges from 0.148 to 1.132 across four criteria and =L at σ = 1 falls from 0.896 to 0.830 under the geometric-mean convention, but Tables 13 and 14 cover the seen reference only. The contrast that carries the paper's conclusions is reported under one criterion and one convention.
**Evidence Anchor**: table: Table 14, half-land levels under four criteria, seen reference only, no unseen columns
**Why it matters**: A contrast can be stable when levels move, or not; the paper asserts the former implicitly ("the seen and unseen runs share each convention") without showing it.
**Suggestion**: Recompute the seen and unseen half-landing levels and =L under all four criteria and both conventions from stored outputs, and report the paired differences. The absolute criterion d1 below 3.396 is density-free and is a useful check against W2.
**Severity**: Minor
**Confidence**: 5 — core expertise: sensitivity analysis

### W8: Exact→net landing levels confound the hand-over state with the late field
**Problem**: The hand-over distance was not recorded, and the window swaps show that the handed state changes the outcome (median d1 4.16 after the window from 0.1 to 0.5 against 2.48 after the window from 0.1 to 2). The landing level is therefore a joint property of the exact field's contraction before the switch and of the network after it.
**Evidence Anchor**: text: Section 5.2, lines 252-253, "its landing level reflects that hand-over as well as the late field; we did not record the hand-over distance"
**Why it matters**: The title and the "late landing" language attribute the outcome to the late field; the design cannot isolate it. Because both arms share the hand-over mechanism, the seen/unseen difference is less affected than the absolute levels.
**Suggestion**: Record the hand-over distance in the reruns, and report landing conditional on hand-over distance bins, or run the control the paper names (fixed handed state, varied late field).
**Severity**: Minor
**Confidence**: 4 — core expertise: component-swap designs

### W9: The early "choice" readout is mostly the nearest-image argmax of the noisy state
**Problem**: The nearest image of the network's state at s = 1 already matches the learned endpoint for 88.6% of public-model samples against 89.6% after the swap, and the shortfall sits on near-tied endpoints (median d1/d2 0.977). The net→exact readout therefore measures nearest-neighbour stability of the state, which is largely set by forward-noising geometry (Figure 8), rather than a decision of the network.
**Evidence Anchor**: text: Section 5.2, line 219, "The swap adds little to the state itself"
**Why it matters**: The paper is candid about this, but "chosen early" in the title and "determines" in the abstract suggest a network property; a cheaper state-argmax readout gives the same information.
**Suggestion**: Report the state-argmax readout alongside =L in Table 3, and phrase the choice level as a property of the state geometry for non-memorising models.
**Severity**: Minor
**Confidence**: 4 — core expertise: interpreting intervention readouts

### W10: The contribution bullet overstates the 2000-image model's settling
**Problem**: The contribution list says models that memorise settle on and land on training images from σ = 5 and that the 2000-image model does so too. For the 2000-image model, =L at s = 5 is 0.558 seen against 0.294 unseen: it lands from s = 5 (86%), but only about half of its images are settled there.
**Evidence Anchor**: text: Contributions, lines 53-55, "Models that memorise settle on and land on training images from σ = 5" and "and so does the 2000-image model"
**Why it matters**: A small wording mismatch between the contribution list and Table 3.
**Suggestion**: Restrict the 2000-image clause to landing, as the Conclusion already does.
**Severity**: Minor
**Confidence**: 5 — direct comparison with Table 3

### W11: Subset-model weights are not released
**Problem**: The supplement regenerates numbers from stored per-sample outputs, but rerunning the subset-model swaps requires retraining them.
**Evidence Anchor**: text: Reproducibility statement, lines 490-491, "the weights of the subset EDM models are not released with the submission"
**Why it matters**: Independent replication of the central contrast on the memorising models depends on retraining, which also reintroduces run-to-run variance (W5).
**Suggestion**: Release the subset checkpoints (they are small) with the camera-ready version.
**Severity**: Minor
**Confidence**: 5 — direct reading of the statement

### Detailed comments

Research questions and design. The question (which part of the early choice and the late landing is specific to the training set) is well posed for a seen/unseen contrast. The design's main asset is that the same latents, sampler and criterion are used in both arms; its main liability is that the public model's arms differ in provenance (training subsample against test set) and that the comparison of models confounds N with recipe.

Analysis methods. Interpolation of the swap levels in log s is reproducible: from Table 1, half-landing on the public model interpolates to s = 0.506 and the 50% and 90% =L levels to 2.48 and 0.955, matching the reported values; the Wilson intervals I checked in Table 13 (0.306 with 0.267 to 0.348) and Table 18 (0.808 with 0.771 to 0.840; 0.896 with 0.866 to 0.920) are correct. The bin counts of Appendix F (23, 90, 167, 220) sum to 500 and their =L values reproduce the 0.896 aggregate. No arithmetic inconsistency was found.

Results presentation. Table 3, which carries the paper's main inference, has no intervals and no paired differences; the checklist answer on statistical significance points to Tables 13, 14 and 18, which do not cover the differences or the unseen landing levels.

Methodological fallacies. Absence of evidence read as evidence of absence (W1); exploratory contrasts presented in the confirmatory register (W4); pseudo-replication risk where sample-level intervals stand in for run-level variability (W5).

### Questions for Authors

1. What is the paired bootstrap interval for the seen-minus-unseen difference in =L at s = 1 and s = 5, and for the half-landing level, on the public model?
2. How much do =L and the half-landing level vary across disjoint 1000-per-class training subsamples used as the seen reference?
3. Were any CIFAR-10 test images that are near-duplicates of training images excluded, and how does excluding them change Table 3?
4. Under the geometric-mean convention and the four criteria of Table 14, does the public model's seen-minus-unseen difference remain within the same margin?

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 18, public model, unseen =L at s = 1 equal to 0.896 with 500 samples
reported_inputs: proportion 0.896 reported to three decimals; N = 500 latents; binary outcome per sample
assumptions: each sample contributes 0 or 1 to the share, as the paper defines =L per sample; conventional half-up rounding to three decimals
derivation: 0.896 times 500 = 448; attainable shares are k/500 in steps of 0.002; 448/500 = 0.896 exactly; Appendix F bins 23 + 90 + 164 + 171 = 448 also reproduce it
derived_value_or_range: k = 448, share 0.896
comparison_rule: reported value must lie within the rounding interval of some attainable k/500
rounding_interval: 0.8955 <= value < 0.8965
nearest_achievable: 447/500 = 0.894, 448/500 = 0.896, 449/500 = 0.898
status: consistent

### AR2
procedure_id: grim
evidence_anchor: text: Section 5.2, line 224, "0.777 on the 220 with d1 /d2 ≥ 0.98"
reported_inputs: proportion 0.777 to three decimals; N = 220 samples; binary =L per sample
assumptions: binary per-sample outcome as defined by the paper; half-up rounding to three decimals
derivation: 0.777 times 220 = 170.94; k = 171 gives 171/220 = 0.77727, which rounds to 0.777
derived_value_or_range: k = 171, share 0.77727
comparison_rule: reported value must lie within the rounding interval of some attainable k/220
rounding_interval: 0.7765 <= value < 0.7775
nearest_achievable: 170/220 = 0.77273, 171/220 = 0.77727, 172/220 = 0.78182
status: consistent

### AR3
procedure_id: grim
evidence_anchor: text: Appendix F, line 1325, public-model bin of 167 samples, "0.982"
reported_inputs: proportion 0.982 to three decimals; N = 167 samples in the d1/d2 bin from 0.95 to 0.98; binary =L per sample
assumptions: binary per-sample outcome as defined by the paper; half-up rounding to three decimals
derivation: 0.982 times 167 = 163.99; k = 164 gives 164/167 = 0.98204, which rounds to 0.982
derived_value_or_range: k = 164, share 0.98204
comparison_rule: reported value must lie within the rounding interval of some attainable k/167
rounding_interval: 0.9815 <= value < 0.9825
nearest_achievable: 163/167 = 0.97605, 164/167 = 0.98204, 165/167 = 0.98802
status: consistent

### AR4
procedure_id: grim
evidence_anchor: table: Table 13, public model, =L at s = 5 restricted to samples with d1/d2 below 0.9, value 0.696 on 23 samples
reported_inputs: proportion 0.696 to three decimals; N = 23 samples kept; binary =L per sample
assumptions: binary per-sample outcome as defined by the paper; half-up rounding to three decimals
derivation: 0.696 times 23 = 16.008; k = 16 gives 16/23 = 0.69565, which rounds to 0.696
derived_value_or_range: k = 16, share 0.69565
comparison_rule: reported value must lie within the rounding interval of some attainable k/23
rounding_interval: 0.6955 <= value < 0.6965
nearest_achievable: 15/23 = 0.65217, 16/23 = 0.69565, 17/23 = 0.73913
status: consistent

### AR5
procedure_id: grim
evidence_anchor: table: Table 13, 1000-image model, =L at s = 5 restricted to samples with d1/d2 below 0.9, value 0.737 on 133 samples
reported_inputs: proportion 0.737 to three decimals; N = 133 samples kept; binary =L per sample
assumptions: binary per-sample outcome as defined by the paper; half-up rounding to three decimals
derivation: 0.737 times 133 = 98.02; k = 98 gives 98/133 = 0.73684, which rounds to 0.737
derived_value_or_range: k = 98, share 0.73684
comparison_rule: reported value must lie within the rounding interval of some attainable k/133
rounding_interval: 0.7365 <= value < 0.7375
nearest_achievable: 97/133 = 0.72932, 98/133 = 0.73684, 99/133 = 0.74436
status: consistent

### AR6
procedure_id: grim
evidence_anchor: table: Table 8, public model window from 0.1 to 0.5, off-atom share 0.214 on 500 latents
reported_inputs: proportion 0.214 to three decimals; N = 500 latents; binary off-atom per sample
assumptions: binary per-sample outcome as defined by the paper; half-up rounding to three decimals
derivation: 0.214 times 500 = 107; 107/500 = 0.214 exactly; its Wilson 95% interval recomputes to 0.180 to 0.252 as printed
derived_value_or_range: k = 107, share 0.214
comparison_rule: reported value must lie within the rounding interval of some attainable k/500
rounding_interval: 0.2135 <= value < 0.2145
nearest_achievable: 106/500 = 0.212, 107/500 = 0.214, 108/500 = 0.216
status: consistent
