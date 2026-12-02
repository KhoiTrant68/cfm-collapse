contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: block
trigger: "a key comparison is confounded by an uncontrolled factor that the design cannot separate from the claimed cause"
block_class: repairable

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Specific claims overreach their evidence or main-text and appendix statements are inconsistent in ways that require rewording but leave the central thesis intact."

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 1 (methodology). Methodologist for empirical deep-learning science: interventional designs on trained networks (component swapping, patching, ablation) and the statistics of ML evaluation (resampling intervals, threshold-dependent readouts, confounds between model families). Out of scope for this seat: correctness and novelty of Theorem 4.1 and Propositions C.1 and C.2; literature coverage.

### Overall Recommendation
Major Revision. Confidence 4 of 5 (all tables needed for the checks below are printed in the manuscript; I could not rerun code). Calibration status: `NOT_CALIBRATED`. No venue criteria were bound (criteria_binding_unavailable), so I make no claim of formal venue conformance.

### Summary Assessment
The two-direction denoiser swap is a well-built intervention, and it is reported unusually candidly. The authors flag every by-construction readout: net→exact always lands, the Heun certificate is never violated, the AUC at sigma = 0.002 is bookkeeping. None of these comes back as evidence in the main text. A refuted prediction and an inconclusive control are reported rather than buried. The ordering "half of images chosen before half land" holds at the raw swap grid points and under all four copy criteria. So it is not an artefact of log-s interpolation or of the nominal versus geometric-mean level convention.

Four problems limit what the design supports:
- **The choice readout =L.** For the public model it is indistinguishable from the nearest-reference geometry: the share against images the network never saw is the same as against its training images. It is also defined through network endpoints that are almost all near-tied.
- **The memorising versus non-memorising contrast.** It is confounded with the training recipe and training length. The one same-recipe model that produces many new images, the 2000-image model, lands from the earliest swap level, unlike the public model. The main text nevertheless says two more models "give the same ordering".
- **The landing readout.** The exact field contracts the handed state before the network takes over, so the landing level largely measures how much contraction the exact field has already done plus where the copy threshold sits. It is not, as the main text reads it, where the network's field stops contracting.
- **Per-trajectory wording.** The abstract's per-trajectory phrasing rests on marginal curves taken from different hybrid trajectories.

These are repairable with existing stored outputs plus one or two additional trained models.

### Strengths

### S1: Bidirectional intervention with by-construction readouts named as such
The net→exact direction is used only for which image is reached, never for whether it lands, and this is stated in the main text, in the Figure 1 caption and in the Table 1 caption. That is the correct reading of an intervention whose last step returns the exact field's output.
**Evidence Anchor**: text: Section 5.2, line 195 "so it tells only which image the network’s state had chosen at the swap level"

### S2: The ordering survives the conventions at the grid points
On the public model, =L already exceeds 0.5 at the s = 2 switch (0.560), while exact→net is still 100% off-atom there and 49.2% off-atom at s = 0.5. On the 1000-image model, =L is 0.632 at s = 2 while 88.2% are still off-atom. Both readouts share the same switch position, so the nominal versus geometric-mean relabelling cannot reverse the ordering. Across the four criteria the half-landing level (0.148 to 1.132 on the public model) stays below the half-choice level (2.48).
**Evidence Anchor**: table: Table 14, bottom block — half-land levels 0.166, 0.506, 1.132, 0.148 (public) against half chosen at 2.48

### S3: Refutations and null results are reported
The window-swap expectation is reported as refuted, with its criterion. The unseen-reference control is reported as matching neither pre-stated reading.
**Evidence Anchor**: text: Section 5.2, line 227 "which was not derived from Theorem 4.1, is refuted"

### S4: Self-declared bookkeeping is kept out of the evidence chain
The sigma = 0.002 baseline AUC, the Heun-certificate non-violation and the net→exact off-atom column are each labelled as bookkeeping or as holding by construction. The main-text detector comparison uses sigma = 0.585, not the bookkeeping level.
**Evidence Anchor**: text: Table 7 caption "that comparison is bookkeeping"

### S5: Replication on a second latent seed and different hardware
The swaps are rerun on two latent seeds and five models, and Table 1 is reproduced to three decimals except for one sample.
**Evidence Anchor**: text: Appendix F, line 1283 "it reproduces every entry of Table 1 to three decimals except one sample of 500"

### Weaknesses

### W1: On the public model the choice readout =L is not separated from nearest-reference geometry
The paper frames =L as the training image the network's state has chosen. The control built to separate this from geometry used an exact field made of images the network never saw. In that control the public model's =L at s = 1 is 0.896 against unseen images, versus 0.900 against seen training images. Every model sits at 0.808 to 0.914 against unseen images. So, for the public model, "the state at sigma ≈ 1 fixes which reference image the exact field reaches" holds equally for images that were never in training. The headline phrase "fixes the training image" therefore attaches no training-set-specific content to the public model, which is the paper's principal non-memorising model. For the 1000-image model =L even rises against unseen images.

The pre-stated decision rule pooled the models: a fall below 5 points everywhere would mean geometry, a fall of 10 or more on the 500-image models with none on the public model would mean choice. That rule could not deliver this per-model reading. The abstract and contributions keep the choice language, and the limitation is stated only as "we claim neither".

Suggested repair:
- Report, per model, =L against seen minus =L against unseen as the training-specific component of choice.
- Rephrase the public-model claim as state determinacy of the nearest reference image.
- Add a geometry-only baseline: the nearest image of the noised state, or of the exact posterior mean at the switch level, compared with the network endpoint's nearest image, without running either sampler further.

**Severity**: Major
**Evidence Anchor**: text: Appendix F, lines 1301–1302 "Against unseen images all five models reach about the same share (0.808 to 0.914 at s = 1)"
**Confidence**: 4 — interventional-design expertise; the numbers are read directly from Table 18

### W2: The headline 83% depends on near-tied labels and on the level convention
=L compares the exact endpoint's image with the nearest training image of the network's own endpoint. On the public model that endpoint is almost equidistant from its two nearest images: the median `d1/d2` is 0.977, and only 23 of 500 samples are below 0.9. For about 95% of public-model samples, "the network's image" is decided by a distance margin of a few percent, so =L partly measures agreement with a near-arbitrary tie-break.

The 23-sample subset that is not near-tied gives =L = 1.000 [0.857, 1.000]. That subset is selected on an outcome property and is too small to carry the public-model claim; the paper concedes the second point in the main text. The headline figure also moves from 0.896 to 0.830 when the nominal s is replaced by the geometric mean of the bracketing schedule levels.

The "by sigma ≈ 1" label hides that s = 1 means the network runs to sigma = 1.09 and the exact field from 0.585. The switch between 1.92 and 1.09 is never tested.

Suggested repair:
- State the level as an interval of schedule positions rather than a nominal s.
- Report =L stratified by `d1/d2` deciles of the learned endpoint.
- Add a tie-robust version: the exact endpoint is among the network endpoint's two nearest images. The stored `d1`, `d2` and index may not suffice, so store top-k indices on a rerun.

**Severity**: Major
**Evidence Anchor**: table: Table 3 — =L at sigma = 1 is 0.896 nominal against 0.830 geometric-mean (public); the not-near-tied row keeps 23 of 500 samples
**Confidence**: 4 — threshold- and convention-sensitivity analysis is core to this seat's remit

### W3: Memorising versus non-memorising is confounded with recipe, and the clean same-recipe model contradicts the pattern
The contrast "a model that memorises lands from every swap level, while the public model lands late" compares two groups:
- fully trained subset models: 10 Mimg, no augmentation;
- the public model (200 Mimg, with augmentation) and a 1000-image model stopped at 0.5 Mimg, which the authors themselves call likely undertrained.

So the non-memorising group contains exactly one fully trained model, and it differs in recipe. The authors acknowledge the confound.

The appendix holds a same-recipe test case that bears directly on this: the fully trained 2000-image model. 47–49% of its own samples are new images, yet it lands about 86% of samples when handed the exact state at s = 5 (off-atom 0.138 and 0.152 on the two seeds). Its =L at s = 5 is 0.558, so its choice and landing levels are both unresolved above the grid, and it does not show "chosen early, landed late". The first 500-image model behaves the same way: its 19 off-atom samples all land from the exact state at s = 5, which the paper reads as non-landing being set before sigma = 5. Late non-landing from a chosen state is therefore observed only on the two models that differ from the subset models in recipe or training length.

The main text (line 249) says "two more models give the same ordering (Appendix F)". In Appendix F that sentence refers to the order of landing across models, not to choice preceding landing.

Suggested repair:
- Train at least one subset model with the public recipe (augmentation, long schedule), or the public architecture on N = 5000 to 10000 for 10 Mimg. Appendix A.7(vi) already plans such a grid.
- Report choice and landing levels for the 2000-image model in the main text.
- Restate the landing claim as a property of the public model, not of non-memorising models.

**Severity**: Major
**Evidence Anchor**: table: Table 17 — 2000-image model, learned off 0.472/0.490, exact→net off-atom at s = 5 0.138/0.152, =L at s = 5 0.558/0.602
**Confidence**: 4 — confound analysis between model families; read from the reported tables

### W4: The landing level mostly measures how much the exact field has contracted the state, not where the network stops contracting
In exact→net the state handed over at s has already been contracted by the exact field, whose posterior concentrates by sigma ≈ 1 to 2. For a late field that barely contracts, the endpoint distance therefore scales with the hand-over level. Appendix E reports this: median `d1` falls roughly in proportion to s for s ≤ 0.1, the network shortens the distance by only a factor of 1.4 to 3, and "this is partly because little time is left".

The off-atom indicator is a relative threshold applied to a continuum. Table 15 shows no gap in `d1/d2` near 1/3, and the half-landing level moves by a factor of 7.6 (0.148 to 1.132) across four criteria. So the swap levels at which landing goes from almost none to almost all are set mainly by the hand-over geometry and the threshold. The main text's reading, that they "indicate where the network's late field stops contracting", does not follow from the intervention. The informative content is the contrast with a strongly contracting model, and W3 limits that contrast.

Suggested repair:
- Record the hand-over distance (the appendix says it was not recorded).
- Report the network's contraction factor, endpoint `d1` divided by hand-over distance, as a function of s. This number isolates the network's late field and does not depend on the copy criterion.

**Severity**: Major
**Evidence Anchor**: text: Section 5.2, lines 246–248 "indicate where the network’s late field stops contracting"
**Confidence**: 4 — the argument follows from the reported median distances and quartiles; exact magnitudes need the unrecorded hand-over distances

### W5: The per-trajectory headline rests on marginal curves from different hybrid trajectories
"Chosen" is measured on net→exact trajectories and "landed" on exact→net trajectories. The ordering compares the 50% crossings of two marginal curves. The introduction correctly says the separation holds "at the level of a model". The abstract instead says of the public model that "it fixes an image and does not reach it", which reads as a per-trajectory claim. No sample is shown both to have chosen an image under its own network-run state and to fail to reach that image from that same state, apart from the network-alone run, where every public sample is off-atom anyway.

The window swaps are the closest test. They show landing depends on the handed state, which cuts against reading the two curves as stages of one trajectory.

Suggested repair:
- From the stored per-sample outputs, report the joint distribution of each sample's choice level (the largest s from which =L holds at all lower s) and landing level, with the share of samples whose choice precedes landing.
- Reword the abstract to model-level language.

**Severity**: Major
**Evidence Anchor**: text: Abstract, lines 11–12 "it fixes an image and does not reach it"
**Confidence**: 3 — the joint analysis may already be feasible from stored outputs, which I could not inspect

### W6: "Regenerates every number" overstates reproducibility
The reproducibility statement says the code regenerates every number. The checklist concedes that this applies to numbers from stored per-sample outputs and that subset-model weights are not released. Retraining under single-run training randomness, including a 0.5 Mimg snapshot of an undertrained model, will not reproduce the swap tables exactly. The weights are small; release them or narrow the statement.

**Severity**: Minor
**Evidence Anchor**: text: Reproducibility statement, line 484 "The anonymised supplementary code regenerates every number in the paper."
**Confidence**: 5 — direct comparison of two statements in the manuscript

### W7: Intervals capture latent resampling only
Wilson and bootstrap intervals resample the 500 latents of one checkpoint per condition. They omit training-seed variance, which is needed for claims about "a model that memorises" or "the public model" as model types. The interpolated-level intervals are also conditional on linear interpolation in nominal log s across schedule gaps; for example, no switch between sigma = 1.92 and 1.09 is tested. The seed-to-seed shift of public =L at s = 2 (0.560 against 0.500) is at the edge of the Wilson interval. State the variance source in each caption and add the discretisation width to the level intervals. The five-seed Student-t intervals are internally consistent: a half-width of 1.39 population SDs matches t at 4 df.

**Severity**: Minor
**Evidence Anchor**: text: Appendix E, lines 1164–1165 "interpolate the swap curves linearly in log s between swap levels, with 95% intervals from a bootstrap over samples"
**Confidence**: 4 — resampling-design expertise

### W8: "Registered" is used without a verifiable registration
The abstract invokes a "registered criterion". The window expectations were "noted before the run but without a verifiable timestamp", and Appendix F gives no registration mechanism for the unseen control. Use "pre-stated" unless a timestamped record such as a commit hash or an OSF entry can be cited. The conclusions do not change.

**Severity**: Minor
**Evidence Anchor**: text: Abstract line 9 "under our registered criterion"; Appendix E line 1198 "noted before the run but without a verifiable timestamp"
**Confidence**: 5 — direct reading

### W9: Main-text robustness claims depend on appendix tables
The main text cites robustness ranges and near-tie-restricted shares whose definitions (geometric-mean axis, four criteria, the 0.9 near-tie cut) are only in Tables 13 and 14. A reader of the nine pages alone cannot check them. Move the definition of the convention and the four criteria into the Table 3 caption, or into the text.

**Severity**: Minor
**Evidence Anchor**: text: Section 5.2, lines 237–238 "at least 0.970 [0.951, 0.985] on either axis (appendix Table 13)"
**Confidence**: 3 — presentation judgement within the methodology remit

### Detailed Comments
**Design.** The swap intervention is sound as a manipulation of which field runs at which levels. The validity questions concern the readouts (W1, W2, W4) and the model sample (W3), not the manipulation itself.

**Sampling.** The main analyses use one dataset, one deterministic 18-step sampler, two latent seeds and 500 samples per model. The window swaps cover the public model only. The scope statement in Section 6 is accurate. The issue is that claims are phrased at the level of model types (W3).

**Analysis.** Wilson intervals are correctly computed: I checked 0.896 with n = 500, giving [0.866, 0.920], and 1.000 with n = 23, giving a lower bound of 0.857. The four-criterion sensitivity is a good practice. The criteria were chosen after the fact, but the ordering holds under all of them.

**By-construction audit.** None of the four self-flagged results (net→exact landing, Heun non-violation, final scaled error equal to `d1`, sigma = 0.002 AUC) is used as evidence in the main text.

**Fallacies.** These are present in the main-text wording, not in the analyses: a population-to-individual inference (W5) and an attribution of a landing level to the network's contraction (W4).

### Questions for Authors
1. What is =L on the public model against a geometry-only baseline that runs neither sampler past the switch level?
2. What is the per-sample joint distribution of choice level and landing level?
3. What hand-over distances and network contraction factors does exact→net give as a function of s?
4. Can a subset model trained with the public recipe be added? If not, will the landing claim be confined to the public model?
5. Was any timestamped record made for the "registered" criteria?

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 13 — public model, d1/d2 below 0.9 column, s = 5, =L 0.696 with 23 samples kept
reported_inputs: reported share 0.696; n = 23 samples kept; binary indicator per sample
assumptions: share is an unweighted mean of a 0/1 indicator over the 23 kept samples, as the caption defines; rounding to 3 decimals, rule unstated
derivation: candidates k/23 near 0.696 are 15/23 = 0.652174, 16/23 = 0.695652, 17/23 = 0.739130; 16/23 lies in the rounding interval
derived_value_or_range: 16/23 = 0.695652
comparison_rule: reported value reachable iff some k/23 lies in the rounding interval of 0.696 at 3 decimals; no candidate sits on an interval boundary so the rounding rule does not matter
status: consistent
rounding_interval: [0.6955, 0.6965)
nearest_achievable: 15/23 = 0.652174; 16/23 = 0.695652; 17/23 = 0.739130

### AR2
procedure_id: grim
evidence_anchor: table: Table 13 — public model, d1/d2 below 0.9 column, s = 2, =L 0.957 with 23 samples kept
reported_inputs: reported share 0.957; n = 23; binary indicator
assumptions: unweighted mean of a 0/1 indicator over 23 samples; 3-decimal rounding, rule unstated
derivation: 21/23 = 0.913043, 22/23 = 0.956522, 23/23 = 1.000000; 22/23 lies in the rounding interval
derived_value_or_range: 22/23 = 0.956522
comparison_rule: reachable iff some k/23 lies in the rounding interval of 0.957; 0.956522 is not on a boundary
status: consistent
rounding_interval: [0.9565, 0.9575)
nearest_achievable: 21/23 = 0.913043; 22/23 = 0.956522; 23/23 = 1.000000

### AR3
procedure_id: grim
evidence_anchor: table: Table 13 — 1000-image model, d1/d2 below 0.9 column, s = 5, =L 0.737 with 133 samples kept
reported_inputs: reported share 0.737; n = 133; binary indicator
assumptions: unweighted mean of a 0/1 indicator over 133 samples; 3-decimal rounding, rule unstated
derivation: 97/133 = 0.729323, 98/133 = 0.736842, 99/133 = 0.744361; 98/133 lies in the rounding interval
derived_value_or_range: 98/133 = 0.736842
comparison_rule: reachable iff some k/133 lies in the rounding interval of 0.737; candidate not on a boundary
status: consistent
rounding_interval: [0.7365, 0.7375)
nearest_achievable: 97/133 = 0.729323; 98/133 = 0.736842; 99/133 = 0.744361

### AR4
procedure_id: grim
evidence_anchor: text: Section 5.2, lines 216–217 "among the 431 public-model samples whose learned and exact images differ, a switch at s = 1 ends on the network’s image for 379 (87.9%)"
reported_inputs: count 379; n = 431; reported percentage 87.9
assumptions: percentage is 379/431 rounded to one decimal of a percent, rule unstated
derivation: 378/431 = 0.877030, 379/431 = 0.879350, 380/431 = 0.881671; 0.879350 lies in the rounding interval
derived_value_or_range: 379/431 = 87.935%
comparison_rule: reachable iff some k/431 lies in the rounding interval of 87.9% at one decimal; candidate not on a boundary
status: consistent
rounding_interval: [0.8785, 0.8795)
nearest_achievable: 378/431 = 0.877030; 379/431 = 0.879350; 380/431 = 0.881671

### AR5
procedure_id: grim
evidence_anchor: table: Table 13 — 500-image model, d1/d2 below 0.9 column, s = 5, =L 0.943 with 488 samples kept
reported_inputs: reported share 0.943; n = 488; binary indicator
assumptions: unweighted mean of a 0/1 indicator over 488 samples; 3-decimal rounding, rule unstated
derivation: 459/488 = 0.940574, 460/488 = 0.942623, 461/488 = 0.944672; 460/488 lies in the rounding interval
derived_value_or_range: 460/488 = 0.942623
comparison_rule: reachable iff some k/488 lies in the rounding interval of 0.943; candidate not on a boundary
status: consistent
rounding_interval: [0.9425, 0.9435)
nearest_achievable: 459/488 = 0.940574; 460/488 = 0.942623; 461/488 = 0.944672

### AR6
procedure_id: n_from_df
evidence_anchor: text: Appendix G, lines 1311–1312 "a 95% Student-t interval for the mean, with four degrees of freedom"
reported_inputs: df = 4; five seeds; half-width 1.39 population standard deviations
assumptions: one-sample t interval for a mean over seeds, as the paper states
derivation: df = N - 1 gives N = 5; check of half-width: t(0.975, 4) = 2.7764 times sample SD over sqrt(5), with sample SD = population SD times sqrt(5/4), gives 1.388 population SDs
derived_value_or_range: N = 5; half-width 1.388 population SDs
comparison_rule: derived N equals stated number of seeds; derived half-width rounds to the reported 1.39
status: consistent
df_identity: df=N-1
