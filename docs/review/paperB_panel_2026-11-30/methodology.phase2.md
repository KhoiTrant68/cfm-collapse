contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "uncertainty reporting, seed counts, or threshold sensitivity is incomplete"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "some conclusions overreach the tested scope or rely on unstated robustness"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity and Summary

Reviewer 1 (methodology): numerical analyst of ODE samplers for diffusion models (EDM schedule, Heun steps, local error analysis) with experience designing intervention experiments. Known blind spot: the privacy literature, which I do not assess.

The paper proves a relative landing condition (Theorem 4.1), an endpoint transfer bound (Theorem 4.2), and EDM and Heun versions (Propositions B.1 and B.2). It then tests the picture on class-conditional EDM models of CIFAR-10 with a denoiser swap protocol (net to exact and exact to net at a level s, plus window swaps with an exact field between sigma_lo and sigma_hi). The experimental work is careful and unusually candid about what holds by construction. The by-construction ending of net to exact, the bookkeeping at sigma = 0.002, and the certificate that holds by construction are all stated. My concerns are about how far the numbers carry the headline wording. The "at least 88% by sigma about 1" figure rests on its floor model, its nominal level and its metric. The theorem hypotheses cannot separate landers from non-landers on the measured finite schedule. The pre-stated predictions are only weakly falsifiable. Replication across seeds and models is thin, and the off-atom threshold is not stress-tested on the swap results. None of these overturns the core qualitative finding that choice and landing separate under intervention. Together they call for a substantial re-analysis and tighter wording, so both eligible mandatory dimensions receive warn.

### S1: Two-directional swap intervention with explicit by-construction caveats
Running net to exact and exact to net on the same latents separates which image is reached from whether it is reached. The paper states plainly that the off-atom column of net to exact carries no information, because the final Euler step returns the exact field's output, and it uses only the =L column there. This is the right reading of the design.
**Evidence Anchor**: table: Table 1, net→exact and exact→net columns for the three models

### S2: Predictive anchor removes look-ahead from the AUC comparison
Re-anchoring the relative error at the nearest training image of the denoiser output at the current level, which uses no information after sigma, and comparing it against the nearest-image distance baseline with paired bootstrap intervals, is a sound control for the endpoint-anchor leakage the authors themselves flag.
**Evidence Anchor**: table: Table 10, predictive anchor and baseline rows for the subset model

### S3: Step-count robustness of the Heun certificate and of the outcome
The certificate failure at 18 steps is shown to be a looseness of the bound and not of the sampler: with 36 and 64 steps the off-atom fraction (4.1, 4.0, 3.9%) and the image reached barely change while the certificate holds at every step. This is the right numerical-analysis check.
**Evidence Anchor**: table: Table 9, number of Heun steps 18, 36 and 64

### S4: Interval reporting on the swap curves
Choice and landing curves carry Wilson 95% intervals, and the interpolated clock levels carry bootstrap intervals over samples with the resample count stated, which lets a reader judge sampling error at the per-model level.
**Evidence Anchor**: figure: Figure 8, Wilson 95% intervals on the choice and landing curves

### S5: Sharpness result makes the threshold of the landing condition precise
Part (d) of Theorem 4.1 shows by an explicit one-atom linear field that the constant below one cannot be replaced by one, and the text adds that the condition is sufficient but not necessary. This fixes what a measurement would have to show.
**Evidence Anchor**: equation: Theorem 4.1 part d and its proof in Appendix B.1

### W1: The "at least 88% by sigma about 1" figure depends on the floor model, the nominal level, and a near-tie metric
**Problem**: The 88% floor is set by the 1000-image model at the nominal swap level s = 1 (=L 0.880, i.e. 440 of 500). That model is the snapshot after 0.5 Mimg, which the authors expect to be undertrained. The public model gives 0.896 and the memorising model 0.996. On n = 500 the Wilson 95% interval for 0.880 is about 0.849 to 0.906, so the stated "at least 88%" is a point estimate, not a bound. The level is nominal: the switch happens at the first schedule level at or below s, and with the geometric-mean convention the public model's 90% level moves from 0.95 to 0.76, "just below the range". The metric =L asks whether two endpoints share their nearest training image. On the public and 1000-image models the learned endpoint is nearly equidistant from its two nearest images (median d1/d2 0.977 and 0.949). The identity of the nearest image is therefore close to a tie for most samples, and a small perturbation of the metric could change =L. No alternative metric is reported: top-2 agreement, a margin-filtered subset, or a perceptual or feature distance in place of Euclidean pixel distance.
**Evidence Anchor**: text: Abstract "the exact denoiser ends on the image nearest to the network’s own sample for at least 88% of samples"
**Why it matters**: The figure is in the abstract, the contributions and the conclusion as a property of every model. Its value hinges on one undertrained model, on the level convention and on a metric that is ill-conditioned when d1/d2 is near one.
**Suggestion**: Report =L at s = 1 with Wilson intervals for each model. State the effective level under both conventions. Add =L restricted to samples whose learned endpoint has d1/d2 below, say, 0.9, plus a top-2 variant and one non-pixel distance. Either drop the undertrained model from the floor or say explicitly that the floor comes from it. Reword "at least 88%" as a point estimate with its interval.
**Severity**: Major
**Confidence**: 5 — core expertise: EDM sampling schedules and intervention design

### W2: The measured relative error satisfies the finite-schedule form of the landing hypothesis also for samples that do not land
**Problem**: Part (b) of Theorem 4.1, and part (ii) of its EDM form in Proposition B.1, need a constant ratio bar below one together with γ and ζ tending to zero. Part (ii) also needs a trapping ball: n at sigma_1 below R, R at most g/4, and γ + ζ̄ below (1 − ϱ̄)R. On the 18-step schedule, 34 of 41 off-atom samples and 195 of 200 public-model samples keep the ratio below one at every level from 0.585 down. So a finite-schedule check of hypothesis (b) cannot tell landers from non-landers. The no-landing part (c) is asymptotic and, as the paper says, cannot be checked on a finite schedule. The trapping-ball conditions are not evaluated: the capture curve is listed as planned experiment (ii). The measurements also use EDM coordinates and not the coordinates of Theorem 4.1 (planned experiment iv). In practice the theory makes contact with data only through the integrated contraction C. C is a quantity of degree, and the theorem does not give a threshold for it.
**Evidence Anchor**: text: Section 5.4 "keep ϱt < 1 at every level from σ = 0.585 to 0.002"
**Why it matters**: Focus point (1) of this review asks whether the theorem hypotheses hold for the quantities actually measured. They hold for both groups, so the data neither verify nor refute the theorem. The phrase "consistent with Theorem 4.1" therefore carries little evidential weight.
**Suggestion**: Evaluate the Proposition B.1 trapping conditions per sample (R, g, ϱ̄ as the running maximum, and γ taken as the excess of e over ϱ̄n). Report the level at which each on-atom sample is provably trapped and the share of off-atom samples for which no such level exists. Also give a finite-horizon corollary of Theorem 4.1 that bounds the endpoint distance by the integrated contraction, so that C has a theorem-backed threshold that can be tested against the 1/3 criterion.
**Severity**: Major
**Confidence**: 5 — core expertise: ODE local error and contraction analysis

### W3: The predictions written before the run are only weakly falsifiable
**Problem**: Only two predictions were registered, and only for the window swaps on the public model. The first restated earlier exact to net runs on the same latents, so it was not independent, and by its own range for d1 over sigma_lo (20 to 35) it failed at sigma_lo 0.5 and 1. The second, that for sigma_hi at least 0.5 the median d1 depends only on sigma_lo, was refuted. Neither prediction is derived from Theorem 4.1 or Proposition B.1. No prediction about the headline quantities (the choice level, the landing level, or the difference between memorising and non-memorising models) was written down before the swaps that produced them. After the refutation, the conclusion that landing depends on the handed state is drawn from the same run, which is post hoc. The paper gives no timestamp, hash or registry for the predictions.
**Evidence Anchor**: text: Section 5.3 "Two predictions were written down before the run, and the only one that did not restate earlier runs"
**Why it matters**: Focus point (2) asks whether the swap protocol and its predictions are genuinely falsifiable. As reported, no outcome of the swaps could have contradicted "chosen early, landed late", because a single refuted side prediction was absorbed into the narrative.
**Suggestion**: State, for the swaps already run and for the planned runs (i), (iii) and (v), which outcome would refute the two-decision picture. One example: =E below a stated level at s = 1 on a held-out model. Derive at least one quantitative prediction from Proposition B.1 or from the measured contraction, register it with a verifiable timestamp, and test it on the 2000-image model and the second 500-image model. Report the refutation as a limitation rather than as a finding.
**Severity**: Major
**Confidence**: 4 — core expertise: intervention-experiment design

### W4: The off-atom threshold of 1/3 is not stress-tested on the swap landing results
**Problem**: Landing in the swaps is defined by the relative criterion d1/d2 below 1/3. Sensitivity to 0.2 and 0.5 is reported only for the AUC analyses of Section 5.4. The landing columns of Tables 1, 2 and 7 and the landing clocks (half land from s = 0.51 on the public model, 1.33 on the 1000-image model) are reported only at 1/3. The criterion is lenient near the end. Median d1 at s = 0.02 on the public model is still 0.61, and the relative error reaches about 0.99 at the last step, so "on-atom" at small s is not landing in the sense of the theorem, as the authors themselves say. Whether the landing clocks move under a stricter relative cutoff, or under an absolute cutoff on d1, is not shown.
**Evidence Anchor**: table: Table 2, bottom row half land from s, public model 0.51 with bootstrap interval 0.47 to 0.54
**Why it matters**: The "landed late" half of the thesis and the memorising versus non-memorising contrast are read from these landing curves. Their location in s may be an artefact of the threshold.
**Suggestion**: Recompute the landing columns and clocks of Tables 1 and 2 at thresholds 0.2 and 0.5 and at one absolute d1 cutoff. Show the full distribution of d1/d2 at each swap level, for example as an empirical CDF.
**Severity**: Major
**Confidence**: 5 — core expertise: threshold sensitivity of discrete outcome metrics

### W5: The swap evidence rests on one latent seed, one training seed per model, and an undertrained comparator
**Problem**: Each swap model is a single training run. The swaps use one latent seed (50 per class). The balanced 2000-image model, the only model on which landing is mixed, and the second 500-image model are left out. The non-memorising comparator besides the public model is the 1000-image model stopped at 0.5 Mimg, and its behaviour may reflect undertraining rather than training-set size. Table 1 has no intervals. The bootstrap intervals on the clocks resample samples only, so they exclude variation across training runs, which on EXP-1 accounts for most of the spread.
**Evidence Anchor**: text: Section 6 "The swaps use one latent seed and 500 samples per model."
**Why it matters**: Focus point (3) asks for seeds and confidence intervals. The difference between memorising and non-memorising models is a comparison between two or three single runs whose between-run variance is unknown.
**Suggestion**: Run the swaps on the second 500-image model and the 2000-image model (planned experiment iii), and add a fully trained 1000-image model and at least two training seeds at one size. Report Table 1 with Wilson intervals and add a between-run component to the clock intervals.
**Severity**: Major
**Confidence**: 4 — core expertise: experimental replication design

### W6: Causal attribution of landing to the late field conflicts with the window result
**Problem**: Section 5.4 says the exact to net swaps, which change only the field below the switch, tie landing to the late field causally. But exact to net changes two things: the field below s, and the state handed to it, which differs from the network's own state. The window swaps show that, with the same network below sigma_lo, landing changes with the upper end of the exact window: 21% off-atom for the window 0.1 to 0.5 against 0.4% for the window 0.1 to 2. The paper concludes from this that landing depends on the state handed over and not on the late field alone. The swaps therefore do not isolate the late field as the cause, and the two statements pull against each other.
**Evidence Anchor**: text: Section 5.4 "are what tie landing to the late ﬁeld causally"
**Why it matters**: The causal reading of "landed late" is central to the thesis. As stated, the intervention confounds the handed state with the late field.
**Suggestion**: Replace the causal sentence with the factorial reading the window design supports: landing is a joint function of the handed state and the late field. Add a control that holds the handed state fixed and varies only the late field. One option is to hand the same exact-field state to the public model and to the 500-image model, which already gives part of this, and report it as the identifying contrast.
**Severity**: Major
**Confidence**: 4 — core expertise: intervention design in samplers

### W7: AUCs are reported without intervals where the positive class is small, and late AUCs are partly mechanical
**Problem**: Table 3 reports AUCs of 0.999 to 1.000 for the 500-image model with only 41 off-atom samples and no intervals. The late columns share the endpoint anchor with the label, which the authors call partly bookkeeping. Intervals are given for the 2000-image model's C but not uniformly.
**Evidence Anchor**: table: Table 3, AUC of ϱ rows for the subset and 2000-image models
**Why it matters**: With 41 positives an AUC of 1.000 has a wide lower bound, and readers cannot tell informative separation from the mechanical kind.
**Suggestion**: Add stratified bootstrap or DeLong intervals to every AUC and grey out the columns where anchor and label share the endpoint.
**Severity**: Minor
**Confidence**: 4 — core expertise: discrimination metric reporting

### W8: The hand-over distance was not recorded, so the late-contraction estimate rests on an assumption
**Problem**: The factor of about 2 to 3 by which the public network shortens the distance after late swaps assumes that the hand-over distance is sigma times the square root of d. This distance was not measured.
**Evidence Anchor**: text: Appendix D "the hand-over distance was not recorded"
**Why it matters**: This estimate is used to place the public model near the boundary case of Theorem 4.1(d).
**Suggestion**: Record n at the hand-over level in the stored swap trajectories and report the measured ratio of endpoint distance to hand-over distance.
**Severity**: Minor
**Confidence**: 4 — core expertise: Heun step error propagation

### W9: The last-step hypothesis of Proposition B.2 has been checked only by model-based audits
**Problem**: The last-step hypothesis added to Proposition B.2(b) and (e) has not been verified by the authors. The paper uses the last-step identity to interpret the bookkeeping at sigma = 0.002.
**Evidence Anchor**: text: LLM statement "which so far has been checked only by model-based audits"
**Why it matters**: An unverified proof step in a result the experiments lean on weakens confidence in its stated scope.
**Suggestion**: Verify this step by hand before resubmission, or remove part (e) from the claims.
**Severity**: Minor
**Confidence**: 3 — adjacent: proof checking of sampler bounds

### Questions for Authors

1. What is =L at s = 1 for each model when restricted to samples whose learned endpoint has d1/d2 below 0.9?
2. Which observed swap outcome, stated before the runs, would have falsified "chosen early, landed late"?
3. Do the landing clocks of Table 2 move under an off-atom threshold of 0.2 or 0.5?
4. Can the Proposition B.1 trapping conditions be evaluated per sample from the stored trajectories?

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 1, 1000 images column net→exact =L at s = 1
reported_inputs: =L 0.880; n 500 samples; binary per-sample indicator
assumptions: each sample contributes 0 or 1; n is 500 as stated in the caption; three printed decimals
derivation: 0.880 times 500 equals 440, an integer, so 440 of 500 gives exactly 0.880
derived_value_or_range: 440/500 = 0.880
comparison_rule: reported value must fall inside the rounding interval of some k/500
rounding_interval: 0.8795 to 0.8805
nearest_achievable: 439/500 = 0.878; 440/500 = 0.880; 441/500 = 0.882
status: consistent

### AR2
procedure_id: grim
evidence_anchor: table: Table 1, public column net→exact =L at s = 1
reported_inputs: =L 0.896; n 500 samples; binary per-sample indicator
assumptions: each sample contributes 0 or 1; n is 500 as stated in the caption; three printed decimals
derivation: 0.896 times 500 equals 448, an integer, so 448 of 500 gives exactly 0.896
derived_value_or_range: 448/500 = 0.896
comparison_rule: reported value must fall inside the rounding interval of some k/500
rounding_interval: 0.8955 to 0.8965
nearest_achievable: 447/500 = 0.894; 448/500 = 0.896; 449/500 = 0.898
status: consistent

### AR3
procedure_id: grim
evidence_anchor: table: Table 7, off-atom share for the window 0.1 to 0.5
reported_inputs: off-atom 0.214; n 500 latents; binary per-sample indicator
assumptions: each sample contributes 0 or 1; n is 500 as stated in the caption; three printed decimals
derivation: 0.214 times 500 equals 107, an integer, so 107 of 500 gives exactly 0.214
derived_value_or_range: 107/500 = 0.214
comparison_rule: reported value must fall inside the rounding interval of some k/500
rounding_interval: 0.2135 to 0.2145
nearest_achievable: 106/500 = 0.212; 107/500 = 0.214; 108/500 = 0.216
status: consistent

### AR4
procedure_id: grim
evidence_anchor: table: Table 1, 500 images no-swap learned off-atom 0.038
reported_inputs: learned off-atom 0.038; n 500 samples; binary per-sample indicator; text states 19 samples
assumptions: each sample contributes 0 or 1; n is 500 as stated in the caption; three printed decimals
derivation: 0.038 times 500 equals 19, matching the 19 samples stated in Appendix D
derived_value_or_range: 19/500 = 0.038
comparison_rule: reported value must fall inside the rounding interval of some k/500
rounding_interval: 0.0375 to 0.0385
nearest_achievable: 18/500 = 0.036; 19/500 = 0.038; 20/500 = 0.040
status: consistent

### AR5
procedure_id: n_from_df
evidence_anchor: text: Section 5 Setup "A bracket after a mean is a 95% Student-t interval over the seeds"
reported_inputs: Student-t interval with four degrees of freedom; five seeds
assumptions: one-sample t interval for a mean over seeds, as stated in the paper
derivation: df equals N minus 1 gives N equals 4 plus 1 equals 5
derived_value_or_range: N = 5
comparison_rule: derived N must equal the stated number of seeds
df_identity: df=N-1
status: consistent
