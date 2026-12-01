contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: block
trigger: "on a threshold or metric choice whose sensitivity is not shown, so that the central number could change materially under a reasonable alternative"
block_class: repairable

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "the link between a formal statement and an experiment needs an additional unstated assumption"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewer identity: Peer Reviewer 1 (methodology), configured as a numerical analyst of ODE samplers for diffusion models (EDM, Heun, local error) with experience designing intervention experiments. Blind spot declared: privacy literature; I make no judgement on the audit or privacy framing.

Summary assessment. The manuscript proves a relative landing condition for learned flows (Theorem 4.1), an endpoint transfer bound (Theorem 4.2), EDM-coordinate trapping and one-step Heun versions (Propositions B.1, B.2), and then studies class-conditional EDM models of CIFAR-10 through a bidirectional denoiser swap (net to exact, exact to net, and windows) plus measurements of the relative error along the sampler's own trajectories. The intervention design is genuinely good, and the authors are unusually candid about which measurements hold by construction (net to exact always landing, the Heun bound with measured relative error, the endpoint-anchored AUCs near sigma = 0.002). My concerns are about what the experiments can establish given that candour. (1) On an 18-step schedule the hypothesis of Theorem 4.1(b) is met by most samples that do not land, so the experiments cannot test the theorem's hypothesis as stated; the paper substitutes a post hoc integrated contraction C. (2) The headline "at least 88% chosen by sigma about 1" rests on one latent seed, one pixel-space nearest-neighbour identity on endpoints that are almost equidistant from two training images, a nominal-level convention that the appendix itself shows moves the 90% level from 0.95 to 0.76, and a minimum set by an undertrained model; no interval or metric sensitivity is given for it. (3) The off-atom threshold of 1/3 drives every landing fraction and the "half land from s about 0.5" clock, but its sensitivity is reported only for the detection AUCs. (4) The pre-written predictions are reported honestly, including a refutation, but their pre-registration is not verifiable and the positive conclusions drawn after the refutation are post hoc. (5) The memorising versus non-memorising contrast is carried by one model per regime, with training-set size confounded with training length. Arithmetic I could recompute is consistent (receipts below). I score D1 as a repairable block and D3 as warn; all items look addressable with existing models and moderate extra compute.

### S1: Bidirectional swap separates choice from landing by intervention
**Evidence Anchor**: text: §5.3 "we can separate the choice of the image from the"
Running both swap directions from the same latents, and stating plainly that net to exact lands by construction so that only its =L column is informative (Table 1 caption, Appendix D), is a well-designed intervention. It turns a correlational story into a manipulation of which field runs at which noise level.

### S2: Honest, paired comparison against a simple baseline
**Evidence Anchor**: table: Table 4 — paired bootstrap difference of AUC, baseline minus C, [0.004, 0.010] at sigma = 0.585
The paper reports that its theory-motivated quantities do not beat the nearest-image distance, with paired bootstrap intervals and an incremental cross-validated logistic regression. This is the right comparison and the right uncertainty for it.

### S3: A refuted prediction is reported rather than dropped
**Evidence Anchor**: text: Appendix D "the median is 4.16 for the window (0.1, 0.5] and 2.48 for (0.1, 2]"
The window-swap prediction is stated with a numeric tolerance (at most 20% change), tested, and reported as refuted with a bootstrap interval on the ratio.

### S4: Seed variance is decomposed on the synthetic problem
**Evidence Anchor**: text: Appendix E.1 "The instance accounts for about 78% of the combined variance."
Separating instance randomness from training randomness on EXP-1, and stating the population versus sample standard deviation convention, is careful statistical practice.

### S5: Step-count refinement of the Heun analysis
**Evidence Anchor**: table: Table 9 — off-atom 4.1%, 4.0%, 3.9% at 18, 36, 64 Heun steps; certified 0%, 99.5%, 99.5%
Showing that the certificate failure at 18 steps is a looseness of the bound (rk below 1/2 on the last five Heun steps) and not a change in outcome is exactly the local-error check I would ask for.

### W1: The hypotheses of Theorem 4.1 are not discriminating on the measured quantities
**Problem**: Theorem 4.1(b) asks for e_t at most rho-bar n_t plus a vanishing term with a constant rho-bar below one. On the 18-step schedule, 34 of 41 off-atom samples of the 500-image model and 195 of 200 public-model samples keep the measured rho below one at every level from 0.585 to 0.002, yet do not land. The hypothesis of (b) is therefore satisfied, at the resolution available, by most non-landing trajectories, so the measurement cannot distinguish landing from non-landing through the theorem's own hypothesis. The paper then moves to the integrated late contraction C, which is not a hypothesis of any stated result and whose window was chosen by the authors (see W7). Part (c), the no-landing direction that the off-atom story leans on, concerns the radial ratio with an integrability condition on lambda-plus over epsilon; it is not restated in EDM coordinates (Proposition B.1 covers only trapping), and the main comparison (Table 3, Figure 7a) reports the relative error rho, not the radial ratio. Proposition B.1(ii) also needs n(sigma_1) < R with R at most g/4 and gamma plus zeta-bar below (1 minus rho-bar) R; whether any trajectory satisfies this ball condition, and at what sigma_1, is never evaluated, although the off-atom criterion (d1/d2 at least 1/3) is close to this geometry.
**Evidence Anchor**: text: §5.4 "since 34 of the 41 oﬀ-atom samples, and 195 of the 200 samples of"
**Why it matters**: The abstract says the measurements are consistent with the theorem. Consistency is trivially available if the hypothesis holds for both outcome groups; the theorem then does no discriminating work on trained models.
**Suggestion**: State a finite-horizon corollary that the data can test: for example evaluate the right-hand side of Proposition B.1(ii) with the measured rho (variable in sigma), gamma and zeta-bar, from the first level at which n < R, and report for each sample whether the predicted bound at sigma = 0.002 is below the on-atom threshold. Give the EDM-coordinate analogue of Theorem 4.1(c) (it follows in two lines from the radial identity with integral of lambda-plus d log(1/sigma) finite) and report the radial ratio, not only rho, for the on/off comparison.
**Severity**: Major
**Confidence**: 4 — core expertise: ODE sampler error analysis

### W2: The "at least 88% chosen by sigma about 1" figure lacks interval, metric and convention sensitivity
**Problem**: The figure is the minimum over three models of the net to exact =L share at s = 1 (0.896 public, 0.880 for the 1000-image model, 0.996 for the 500-image model), from one latent seed, 500 latents per model, and no interval in Table 1. It depends on (i) the pixel-space Euclidean identity of the nearest training image of the network's own endpoint, which is ill-conditioned when the median d1/d2 of that endpoint is 0.977 (public) and 0.949 (1000-image model), so a different but reasonable metric (for example a feature-space or normalised distance) could change which image is "the network's own" for many samples; (ii) the nominal swap-level convention, since s = 1 switches at the first schedule level at or below 1 and the appendix shows the 90% level moving from 0.95 to 0.76 under a geometric-mean placement; (iii) linear interpolation in log s across an eight-point grid whose points map onto a handful of schedule levels, so the bootstrap interval [0.74, 1.05] reflects sample variability only; (iv) the minimum being set by the 1000-image model that the authors describe as likely undertrained, while the balanced 2000-image model and the second 500-image model are not swapped. There is also no null control for =L: one would like the =L share obtained when the field below s is replaced by a non-selecting map (for example the network with a different latent, or a field with rho fixed near one), to show that the share reflects a choice made by the network rather than persistence of the state's nearest neighbour under weak late dynamics.
**Evidence Anchor**: table: Table 1 — net→exact =L column at s = 1: 0.896 public, 0.880 1000-image, 0.996 500-image, no interval reported
**Why it matters**: This number is in the abstract and conclusion as the quantitative form of "the image is chosen early". As reported, neither its sampling uncertainty nor its dependence on metric, convention or model set is quantified.
**Suggestion**: Report Wilson intervals for every =L entry; repeat s = 1 and s = 0.5 with at least two further latent seeds; recompute =L with an alternative nearest-image metric and report the fraction of samples whose "own image" changes; report the clock under both level conventions in the main text; add the 2000-image and second 500-image models; add a null control as above. State the claim per model rather than as a minimum across a heterogeneous set.
**Severity**: Major
**Confidence**: 4 — core expertise: intervention design and sampler discretisation

### W3: Landing fractions and landing clocks are not checked for off-atom threshold sensitivity
**Problem**: Every "off" fraction in Tables 1, 2 and 7, the statement that the public model "lands half of them only from sigma about 0.5" (interpolated 0.51 [0.47, 0.54]), the 1000-image clock 1.33, and "the memorising model lands every sample from every swap level" use d1/d2 below 1/3 as "landed". The authors note that this criterion is relative and that on-atom at small s is not exact landing (median d1 0.61 at s = 0.02 on the public model, 0.45 on the 500-image model), but sensitivity to the threshold is reported only for the detection AUCs (0.2 and 0.5 in Appendix D and Table 4), not for the swap outcomes. Because exact to net endpoints at intermediate s lie at intermediate d1/d2, the half-landing level may move materially with the threshold.
**Evidence Anchor**: absence: Tables 1, 2, 7 and the Appendix D swap protocol — expected landing fractions and half/90% landing levels under off-atom thresholds other than 1/3 (or an absolute d1 criterion); checked §5.3, §5.4, Table 1, Table 2, Table 7, Figure 6(b), Figure 8, Appendix D thresholds paragraph, §6
**Why it matters**: "Landing is decided late" is half of the paper's empirical thesis, and its quantitative timing rests on one threshold.
**Suggestion**: Report the landing curve for thresholds 0.2, 1/3 and 0.5 and for an absolute d1 threshold, or report the full distribution of d1/d2 per swap level so readers can apply their own threshold.
**Severity**: Major
**Confidence**: 4 — core expertise: experimental design for threshold-based outcomes

### W4: Pre-written predictions are not verifiable, and the post-refutation conclusions are post hoc
**Problem**: The paper states that two predictions were written before the window run, but gives no time-stamped artefact, hash or registry, so a reader cannot verify the ordering. The first prediction restated earlier runs and, by the appendix's own criterion, also fails at sigma_lo = 0.5 and 1; the main text presents only the second as the test. After the refutation, the paper draws two positive conclusions (landing depends on the state handed over; the image reached is set by the window's upper end) that were not predicted and were evaluated on one model (public) on which almost nothing lands without help. The first conclusion is close to a property of any deterministic ODE (the endpoint depends on the state at the hand-over), so it does not by itself discriminate between hypotheses about the late field. The one prediction that would directly test the paper's mechanism, predicting a memorisation rate from a window intervention on memorising and balanced models, is listed as planned and not run.
**Evidence Anchor**: text: §5.3 "were written down before the run, and the only one that did not restate earlier runs"
**Why it matters**: My review focus (2) asks whether the swap protocol and predictions are genuinely falsifiable. The protocol is, but as executed only one falsifiable prediction was tested, it failed, and the conclusions drawn afterwards have not been exposed to a test.
**Suggestion**: Deposit the prediction text with a verifiable timestamp (for example in the supplementary repository history), report both predictions' outcomes with equal prominence in §5.3, label the post-refutation readings as hypotheses, and run planned experiment (i) on the 500-image and 2000-image models with a registered numeric prediction.
**Severity**: Major
**Confidence**: 4 — core expertise: design of pre-specified intervention tests

### W5: Memorising versus non-memorising contrast rests on one model per regime with a training-length confound
**Problem**: The claim that exact to net "separates memorising from non-memorising models" compares one memorising model (500 images, 10 Mimg), one undertrained intermediate model (1000 images, stopped at 0.5 Mimg, all samples off-atom), and the public model (50000 images, its own training schedule). Training-set size and training duration move together, and the authors cite work showing that memorisation emerges late in training on a time scale that grows with N. The balanced 2000-image model, which is the only one where both outcomes occur in comparable numbers, is not swapped. With one model per condition, the separation cannot be attributed to memorisation rather than to training length or a specific seed.
**Evidence Anchor**: dataset: 1000-image swap model (Appendix D) — class-balanced 1000-image subset, snapshot after 0.5 Mimg, described as likely undertrained
**Why it matters**: The intermediate model provides the "at least 88%" minimum, the 1.33 landing clock, and the evidence that a non-memorising trained network contracts more than the public model; a confounded single model limits all three.
**Suggestion**: Swap the 2000-image and second 500-image models (planned item iii), train the 1000-image model to 10 Mimg, and, if feasible, include one model at fixed N with two training lengths to separate N from duration.
**Severity**: Major
**Confidence**: 4 — core expertise: experimental design

### W6: Uncertainty is missing for several reported medians and AUCs
**Problem**: Table 1 gives no intervals. Table 3 gives medians of rho without interquartile ranges or intervals and AUCs on the 500-image model (41 positives) of 0.999 to 1.000 without intervals; the late-contraction AUC of 1.000 likewise. The worst-direction Jacobian comparison uses 200 samples with 13 off-atom and reports AUCs of 0.86, 0.52 and 0.47 without intervals. Only the 2000-image AUCs and some differences carry bootstrap intervals.
**Evidence Anchor**: table: Table 3 — row "AUC of ϱ, subset model" (0.999, 1.000, 1.000, 1.000, 0.995) with 41 off-atom samples and no interval
**Why it matters**: With 13 or 41 positives, AUC intervals are wide, and near-ceiling values can be driven by a handful of samples.
**Suggestion**: Add bootstrap or DeLong intervals for every AUC and Wilson intervals for every share, and give interquartile ranges for medians in Table 3.
**Severity**: Minor
**Confidence**: 5 — core expertise: statistical reporting

### W7: The late-contraction window is a free choice without sensitivity analysis
**Problem**: C integrates (1 minus rho) d log(1/sigma) over sigma in [0.002, 0.585], that is, from schedule level k = 11 to the end. The lower limit of 0.585 is not motivated by Proposition B.1 (which would start from the level at which the trajectory enters the trapping ball), and no alternative windows are reported, although C is the quantity on which the on/off separation (AUC 0.983, 1.000) and the comparison with the baseline rest.
**Evidence Anchor**: equation: Algorithm 2, line 10 — trapezoidal rule for the integral of (1 − ϱ) d log(1/σ) over σk ∈ [0.002, 0.585]
**Why it matters**: A post hoc integration window on a discrete 18-level schedule can be tuned to separate groups.
**Suggestion**: Report C and its AUC for several start levels (for example 1.92, 1.09, 0.585, 0.296, 0.14) and tie the window to a quantity defined in advance.
**Severity**: Minor
**Confidence**: 4 — core expertise: numerical integration on sampler schedules

### W8: Theorem 4.1 quantities were not recorded in its own coordinates
**Problem**: The EDM measurements use n = |x − a| in EDM coordinates; the quantities of Theorem 4.1 in its coordinates (t = 1/(1+sigma), Z = t x) were not recorded. At sigma = 0.585, t is about 0.63, so |t x − a| and |x − a| differ substantially. Because Proposition B.1 is proved directly in EDM coordinates, the measurements match B.1, but statements that connect the data to Theorem 4.1 itself rely on that translation.
**Evidence Anchor**: text: §5.2 measurement protocol "we did not record those"
**Why it matters**: It is a small gap, but the text repeatedly ties the data to Theorem 4.1 rather than to Proposition B.1.
**Suggestion**: Either recompute from stored trajectories (planned item iv) or consistently refer to Proposition B.1 in §5.4 and the abstract.
**Severity**: Minor
**Confidence**: 4 — core expertise: change of variables for diffusion ODEs

### W9: Part of a proof used in the sampler certificate is verified only by model-based audits
**Problem**: The last-step hypothesis added to Proposition B.2(b) and (e) is stated to have been checked only by model-based audits, while the certificate built on B.2 is used in §5.4. I checked the displayed proof of B.2(b) and (e) and found the last-step argument short and plausible (nK at most rho nK−1 + gamma + zeta, then the g/4 margin gives d1/d2 below 1/3), but the paper should not rely on a reader for this.
**Evidence Anchor**: text: LLM-use statement "which so far has been checked only by model-based audits"
**Why it matters**: A formal result used in the empirical section should carry the authors' own verification.
**Suggestion**: Have an author verify and state that the last-step hypothesis has been checked by hand.
**Severity**: Minor
**Confidence**: 3 — adjacent: proof checking of short sampler lemmas

### W10: One deterministic sampler and one dataset limit the timing claims
**Problem**: All EDM results use the deterministic 18-step Heun sampler (with 36 and 64 steps only for the certificate) and CIFAR-10. Stochastic EDM sampling, which re-injects noise at intermediate levels, could change both when the image is chosen and whether it is landed; the "two decisions" timing is stated without this qualifier in the abstract.
**Evidence Anchor**: text: §5.3 "swaps are interventions on one latent seed, one deterministic sampler"
**Why it matters**: Generality of the sigma values (about 1 for choice, about 0.5 for landing) is limited to this sampler and schedule.
**Suggestion**: Qualify the abstract, and if possible repeat the s = 1 and s = 0.5 swaps with EDM's stochastic sampler on one model.
**Severity**: Minor
**Confidence**: 4 — core expertise: EDM samplers

### Questions for Authors
1. With the =L metric replaced by a normalised or feature-space distance, what fraction of public-model samples change their "own" nearest image, and what does =L at s = 1 become?
2. What are the half-landing levels under off-atom thresholds 0.2 and 0.5?
3. Where and when were the two window predictions recorded, and can that record be shared?
4. For how many samples, and from which level, does the trajectory satisfy the ball condition of Proposition B.1(ii) with the measured rho?
5. Why does the late-contraction window start at sigma = 0.585?

## Arithmetic Receipts

### AR1
procedure_id: n_from_df
evidence_anchor: text: §5 Setup "a 95% Student-t interval over the seeds (four degrees of freedom)"
reported_inputs: five seeds; Student-t interval with four degrees of freedom; df = 4
assumptions: one-sample interval for a mean over seeds, as the paper states (Student-t interval for the mean)
derivation: df = N - 1 gives N = 4 + 1 = 5
derived_value_or_range: N = 5
comparison_rule: derived N equals stated number of seeds
df_identity: df=N-1
status: consistent

### AR2
procedure_id: grim
evidence_anchor: table: Table 7 — window (0.1, 0.5] off-atom 0.214 [0.180, 0.252], 500 latents
reported_inputs: off-atom share 0.214; n = 500 latents; binary outcome (off-atom or not)
assumptions: share is an unweighted mean of a 0/1 indicator over the 500 latents, as the caption states; rounding rule unstated
derivation: 0.214 x 500 = 107; 107/500 = 0.214 exactly; neighbours 106/500 = 0.212 and 108/500 = 0.216
derived_value_or_range: 107/500 = 0.214
rounding_interval: [0.2135, 0.2145] at three decimals
nearest_achievable: 106/500 = 0.212, 107/500 = 0.214, 108/500 = 0.216
comparison_rule: an attainable k/500 lies in the rounding interval; verdict does not depend on the rounding rule because 107/500 equals the reported value exactly
status: consistent

### AR3
procedure_id: grim
evidence_anchor: text: §5.3 "image for 379 (87.9%) and on the exact ﬁeld’s for 11 (2.6%)"
reported_inputs: 379 of 431 samples; reported 87.9%
assumptions: share is an unweighted 0/1 mean over 431 samples, as the text states; rounding rule unstated
derivation: 379/431 = 0.879350; neighbours 378/431 = 0.877030 and 380/431 = 0.881671
derived_value_or_range: 0.879350
rounding_interval: [0.8785, 0.8795] at one decimal of a percentage
nearest_achievable: 378/431 = 0.877030, 379/431 = 0.879350, 380/431 = 0.881671
comparison_rule: 0.879350 lies strictly inside the rounding interval, so any standard rounding rule gives 87.9%
status: consistent

### AR4
procedure_id: grim
evidence_anchor: table: Table 1, 1000 images 0.5 Mimg block — net→exact =L 0.880 at s = 1, 500 samples
reported_inputs: =L share 0.880; n = 500 samples
assumptions: share is an unweighted 0/1 mean over 500 samples, as the caption states; rounding rule unstated
derivation: 0.880 x 500 = 440; 440/500 = 0.880 exactly; neighbours 439/500 = 0.878 and 441/500 = 0.882
derived_value_or_range: 440/500 = 0.880
rounding_interval: [0.8795, 0.8805] at three decimals
nearest_achievable: 439/500 = 0.878, 440/500 = 0.880, 441/500 = 0.882
comparison_rule: an attainable k/500 equals the reported value exactly, so the verdict does not depend on the rounding rule
status: consistent
