contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: block
trigger: "a key comparison co-varies an uncontrolled factor that could produce the effect"
block_class: repairable

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Individual claims overreach their tested scope or omit a plausible alternative explanation, but the central thesis survives once wording is tightened"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewer role: Peer Reviewer 1 (Methodology). Identity: methodologist for empirical deep learning (intervention and ablation design, statistical reporting for per-sample readouts, reproducibility). Review focus: confounds of the swap protocol, statistical adequacy of the per-sample readouts, and whether the headline numbers can be recomputed. Criteria binding was unavailable for this panel; I review against general top-ML-conference standards and make no venue-specific claim.

Overall recommendation from the methodology seat: Major Revision. Confidence 4 of 5 (core expertise in intervention design and statistical reporting; the theory in Appendices A and B is outside my focus and I did not audit the proofs).

Summary assessment. The paper swaps the trained EDM denoiser for the exact posterior-mean denoiser at a level s of the 18-step schedule, in both directions, on class-conditional CIFAR-10 models, and reads off which training image is reached (net then exact) and whether the network lands (exact then net). The design is genuinely interventional, the authors are unusually candid about what is bookkeeping and what is evidence, and the per-sample outputs were stored so that the threshold and level-convention tables (Tables 12 to 15) could be recomputed. The arithmetic I could check is internally consistent. The weaknesses are in the design of the model contrast, not in the bookkeeping. Every swap readout rests on one network per condition and one latent seed. The memorising model, the non-memorising public model and the undertrained 1000-image model differ in training recipe as well as in training-set size, so the contrast that the abstract attributes to memorisation cannot be separated from the recipe. The two models that would give a within-recipe replicate and a within-recipe non-memorising contrast, the second 500-image model and the balanced 2000-image model, already exist and were not swapped. The headline "at least 83% on every model" covers three models, one of them undertrained. The "half from σ ≈ 0.5" number moves by about a factor of seven across the on-atom criteria in Table 13. Running the swaps on the existing checkpoints, plus one same-recipe replicate, is inference-scale work that fits one revision cycle, so I score D1 as a repairable block and D3 as warn.

### S1: Two-direction swap is a real intervention, not a correlation
The net-then-exact and exact-then-net hybrids from the same latents separate which image is reached from whether it is reached. The authors also say plainly that the off-atom column of net-then-exact is uninformative by construction and use only its =L column.
**Evidence Anchor**: text: §5.3 "Net→exact ends on a training image by construction, so it tells only which image the network’s state had chosen at the swap level."

### S2: Bookkeeping is separated from evidence throughout
Wherever a readout is forced by construction (last Euler step, the baseline at σ = 0.002, the Heun bound measured along the trajectory, the final scaled error equal to d1) the text says so and does not count it as support.
**Evidence Anchor**: text: §5.4 "this checks the implementation, not the model"

### S3: Threshold and level-convention sensitivity recomputed from stored per-sample outputs
Tables 12 to 15 recompute the swap readouts under four on-atom criteria and two level conventions, with Wilson and paired-bootstrap intervals, and the abstract quotes the conservative geometric-mean figure rather than the nominal one.
**Evidence Anchor**: table: Table 12, the rows for =L at σ = 1 on the nominal and geometric-mean axes

### S4: The claimed mechanism is tested against a simple baseline and loses
Table 4 compares the field error and the late contraction with the distance from Dθ to its nearest training image, with paired bootstrap intervals and a cross-validated incremental logistic regression. The paper then withdraws any detector claim.
**Evidence Anchor**: table: Table 4, the paired-difference rows for the baseline against C

### S5: Sampler-discretisation check
The off-atom fraction and the image reached are compared at 18, 36 and 64 Heun steps on the same latents, which rules out that the 18-step certificate failure drives the outcome.
**Evidence Anchor**: table: Table 9, off-atom fraction and same-image share for 18, 36 and 64 steps

### W1: The memorising versus non-memorising contrast is confounded with the training recipe
**Problem**: The models that land from every swap level are trained for 10 Mimg without augmentation. The public model is trained for 200 Mimg with non-leaking augmentation, and the other non-memorising model in the swaps is an undertrained 0.5 Mimg snapshot. Training length, augmentation and convergence all change together with N, so "a model that memorises lands from every swap level while the public model does not" cannot be attributed to memorisation. Section 6 acknowledges this, but the abstract, the contributions and the Implications paragraph still read it as a memorisation contrast.
**Evidence Anchor**: text: §6 Scope of the experiments "the contrast between them is therefore not a contrast in training-set size alone"
**Why it matters**: The reverse-swap result is the paper's main empirical evidence that a non-memorising network "fixes an image and still does not reach it". If augmentation or the much longer training of the public model changes the late field, the late-landing failure is a property of that recipe and not of non-memorisation.
**Suggestion**: Run exact-then-net on the balanced 2000-image model, which shares the subset recipe and leaves half its samples off-atom, and report landing separately for its on-atom and off-atom samples. If possible, add one model at N of 5000 per class or larger trained with the subset recipe, or a 500-image model trained with augmentation (planned item vi), so that recipe and N are crossed at least once.
**Severity**: Major
**Confidence**: 4 — core expertise: confound analysis in ablation design

### W2: No model-level replication behind any swap number
**Problem**: Each swap readout comes from one network, one latent seed and 500 latents. All intervals are bootstraps or Wilson intervals over samples, so they are conditional on the specific trained network and the specific latents. The second 500-image model, which exists and is used elsewhere, is not swapped, and neither is the 2000-image model.
**Evidence Anchor**: text: §6 "swaps use one latent seed and 500 samples per model. They leave out the 2000-image model"
**Why it matters**: The claims are phrased about models ("on every model", "a model that memorises lands from every swap level"), but the variance across training seeds and subsets, which is the unit those claims are about, is unmeasured. Appendix E.1 shows that on EXP-1 the instance accounts for about 78% of the variance, so between-run variance can dominate.
**Suggestion**: Swap the second 500-image model and the 2000-image model with a second latent seed, and report the spread across models next to the within-model intervals. This needs no training.
**Severity**: Major
**Confidence**: 4 — core expertise: statistical reporting for per-sample readouts

### W3: "Lands half from σ ≈ 0.5" is criterion-specific and does not survive the robustness table as a number
**Problem**: Under the four on-atom criteria of Table 13, the half-landing level of the public model is 0.166, 0.506, 1.132 and 0.148, a range of about seven-fold. On the geometric-mean level axis the paper's own criterion gives about 0.42 rather than 0.5. Table 14 shows the d1/d2 distribution of exact-then-net endpoints has no gap near the 1/3 threshold, so the threshold is arbitrary on this population. What survives every criterion is an ordering: half landing comes after half choice (2.48). The specific value does not survive.
**Evidence Anchor**: table: Table 13, rows for the half-landing level under the four on-atom criteria
**Why it matters**: The abstract and conclusion quote σ ≈ 0.5 (and t = 0.67, set against the switch times of prior work in Table 15) as if it were a property of the model. A reader comparing with Bertrand et al. or Liu et al. will take it as one.
**Suggestion**: In the abstract, state the robust ordering and report the half-landing level as a range across criteria, for example "between σ ≈ 0.15 and 1.1 depending on the copy criterion". Add a criterion that does not depend on a ratio threshold, such as the full d1/d2 curve or an AUC-type summary over s.
**Severity**: Major
**Confidence**: 5 — core expertise: threshold sensitivity of operational definitions

### W4: The "≥ 97% when not near-tied" figure rests on a small, selected subgroup for the public model, with an understated interval
**Problem**: On the public model only 23 of 500 samples have d1/d2 below 0.9, so the not-near-tied figure for the model the paper is mainly about is computed on 4.6% of its samples, chosen by an outcome of the network's own trajectory. The interpolated geometric-mean value 0.991 carries a bootstrap interval of 0.974 to 1.000. The Wilson interval at the adjacent nominal level for the same 23 samples is 0.857 to 1.000. A percentile bootstrap of an all-or-nearly-all-success sample of 23 is degenerate and understates the uncertainty.
**Evidence Anchor**: table: Table 12, the public-model column restricted to d1/d2 below 0.9 with 23 samples kept
**Why it matters**: The abstract states "at least 97% of samples whose output is not nearly equidistant" without saying that the subgroup is tiny and selected on the endpoint, and the interval readers would infer is too tight.
**Suggestion**: Report subgroup sizes in the abstract or main text. Use a Wilson or Clopper-Pearson bound or a Bayesian interval for the subgroup shares, or drop the subgroup figure for the public model and quote the 1000-image figure of 0.970 with n = 133 explicitly.
**Severity**: Major
**Confidence**: 4 — core expertise: interval estimation for proportions

### W5: Compute, checkpoints and per-sample outputs are not stated as released
**Problem**: The reproducibility statement lists scripts and says the code "regenerates every number", but regenerating the swap numbers needs the three trained subset checkpoints and the 1000-image snapshot, which are not stated to be released. No compute budget, GPU type or wall-clock is given for 10 Mimg trainings or for the double-precision exact-field evaluation over up to 5000 images per class. The stored per-sample outputs keep only d1, d2 and the nearest index, so top-2 and non-pixel variants of =L cannot be recomputed even by the authors. The original inpainting weights were not kept.
**Evidence Anchor**: absence: Reproducibility statement and Appendices D and E — expected a compute budget and a release statement for the subset-model checkpoints and the per-sample swap outputs; checked the Reproducibility statement, Appendix D Models and sampling, Appendix D Swap protocol, Appendix E and Section 6
**Why it matters**: The swap results cannot be recomputed by a third party without retraining models whose exact configuration and seeds matter (W2), and the cost of the requested replicates cannot be judged.
**Suggestion**: Release the subset checkpoints and the per-sample swap JSON files, report compute per training run and per swap sweep, and store at least the top-k indices and distances per endpoint.
**Severity**: Major
**Confidence**: 4 — core expertise: reproducibility auditing

### W6: "On every model" overstates the scope of the headline number
**Problem**: The abstract and conclusion state the 83% and 88% figures "on every model". Only three models were swapped: the public model, one 500-image model and the 1000-image model that the authors themselves expect to be undertrained. The 2000-image model and the second 500-image model, both used elsewhere, are not included.
**Evidence Anchor**: text: Abstract "the exact denoiser then reaches for at least 83% of samples on every model"
**Why it matters**: Readers will read "every model" as every model in the study, including the balanced 2000-image model. "At least" also reads as a bound, when it is the minimum point estimate over three models (lower Wilson or bootstrap ends near 0.80).
**Suggestion**: Write "on each of the three swapped models (one undertrained)" and give the interval, or run the missing swaps (W2).
**Severity**: Major
**Confidence**: 5 — direct reading of the abstract against Section 5.3 and Section 6

### W7: Interpolated swap levels report precision finer than the schedule grid
**Problem**: The switch happens at the first schedule level at or below s, so all nominal s between two schedule levels give identical runs. For example, nominal s = 1 hands over at 0.585 and s = 0.5 at 0.296. The levels 2.48, 0.95 and 0.51 are linear interpolations in log s between grid points, and their bootstrap intervals, such as 0.47 to 0.54, reflect only sample resampling and not the fact that nothing between grid points was run.
**Evidence Anchor**: text: §5.3 "Interpolated in log s between swap levels, this share passes 50% at s = 2.48 and"
**Why it matters**: Narrow intervals on an interpolated quantity suggest a resolution the design does not have.
**Suggestion**: State that the intervals are conditional on interpolation, report the bracketing schedule levels, or run a finer schedule for the swaps, since the 36- and 64-step samplers already exist.
**Severity**: Minor
**Confidence**: 4 — core expertise: measurement resolution

### W8: No reference level for the =L "choice" readout
**Problem**: =L must approach one as s goes to zero, because the state then sits close to its own endpoint. Whether σ ≈ 1 is "early" needs a reference curve, for example the share whose nearest training image of Dθ at level s, or of the state itself, already equals that of the endpoint.
**Evidence Anchor**: text: §5.3 "So =L does not mean that the network’s sample comes close to a training image."
**Why it matters**: Without a reference curve, the exact-field basin readout cannot be shown to add information over a trivial nearest-neighbour proxy at the same level.
**Suggestion**: Add the nearest-image-of-Dθ agreement curve to Figure 6b. It is computable from stored trajectories.
**Severity**: Minor
**Confidence**: 3 — methodological judgement; may already be implicit in the Table 4 baseline

### W9: The script behind the robustness tables is missing from the reproducibility statement
**Problem**: Tables 12 to 15 are produced by a dated robustness script that is named in Appendix D but not in the reproducibility statement's script list.
**Evidence Anchor**: text: Appendix D "Tables 12–15 recompute them from the stored per-sample outputs"
**Why it matters**: The tables that carry the threshold claims should be traceable from the reproducibility statement.
**Suggestion**: Add it to the list.
**Severity**: Minor
**Confidence**: 5 — direct comparison of two passages

### W10: Pre-written predictions without a verifiable record
**Problem**: The window-swap predictions are described as written before the run but have no timestamp, and one of the two restates earlier runs. The paper is candid about this, but it should not be presented as a pre-registered test.
**Evidence Anchor**: text: §5.3 "Two predictions were written down before the run"
**Why it matters**: Unverifiable pre-commitment gives little evidential weight.
**Suggestion**: Either drop the framing or deposit future predictions with a timestamp, for example a hashed commit, before running planned items (i) and (ii).
**Severity**: Minor
**Confidence**: 4 — core expertise: confirmatory design

### W11: One proof hypothesis has been verified only by model-based audits
**Problem**: The disclosure states that the last-step hypothesis added to Proposition B.2 has been checked only by model-based audits. Proposition B.2 underpins the Heun certificate measured in Section 5.4.
**Evidence Anchor**: text: Use of large language models "which so far has been checked only by model-based audits"
**Why it matters**: Results that a reader relies on should be human-verified before acceptance.
**Suggestion**: Verify it by hand and state so, or move the dependent certificate claims to a remark.
**Severity**: Minor
**Confidence**: 3 — outside my core focus; flagged for the domain seat

### W12: The state-versus-late-field decomposition is asserted without the control that isolates it
**Problem**: The window swaps change both the handed state and the duration of the network's late segment. The control that fixes the handed state and varies only the late field is not run, so "landing depends on the state it is handed" rests on a design that does not isolate the state.
**Evidence Anchor**: text: §5.4 "A control that holds the handed state"
**Why it matters**: This is the causal reading of Table 2.
**Suggestion**: Hand the same stored states at one σ to two networks, for example the public model and the 2000-image model, which also helps with W1.
**Severity**: Minor
**Confidence**: 4 — core expertise: intervention design

### W13: The main-text robustness evidence would not survive a 9-page cut as written
**Problem**: The convention and criterion checks that the abstract numbers depend on are in appendix Tables 12 to 15. In the main text they appear as one sentence each.
**Evidence Anchor**: text: §5.3 Reading "Both readouts depend on conventions."
**Why it matters**: At conference length, Section 5.1, Appendix C and much of Section 4's discussion would have to shrink. The swap tables, a compact robustness summary and the confound statement must stay in the main text, or the headline numbers will appear without their caveats.
**Suggestion**: Put a four-row robustness summary (both conventions, criteria range) under Table 2 and move Section 5.1 to the appendix.
**Severity**: Minor
**Confidence**: 3 — judgement about the page budget

### Detailed comments

Research design. The bidirectional swap is the right instrument, and the authors correctly restrict inference from net-then-exact to its =L column. The design problem is the comparison set (W1, W2): a contrast between "a model that memorises" and "a model that does not" needs at least one pair that differs only in N, and the balanced 2000-image model is the obvious within-recipe candidate.

Sampling. 500 latents with 50 per class and stratified bootstrap are adequate for within-model shares (Wilson half-widths of about 3 points). The sampling unit missing from the claims is the trained model.

Analysis. Interval methods are stated for every quoted figure, which is good practice. Two caveats: percentile bootstrap on degenerate small subgroups (W4), and intervals on interpolated levels conditional on interpolation (W7). The AUC comparisons with paired bootstrap and the cross-validated incremental regression in Table 4 are well done.

Results integrity. The numbers I recomputed agree with the tables (see the receipts below). The log-s interpolations also reproduce: the choice share crosses one half at s ≈ 2.48 and 0.9 at s ≈ 0.955, and the landing share crosses one half at s ≈ 0.506, from the Table 1 columns. Wilson intervals for 107 of 500 and 448 of 500 reproduce the printed 0.180 to 0.252 and 0.866 to 0.920.

Methodological fallacies. Attributing the swap contrast to memorisation rather than to the recipe (W1) is a confounded-comparison error that the paper partly self-reports. There is no evidence of p-hacking. The refuted window prediction is reported, which counts in the paper's favour.

Questions for the authors. (1) What does exact-then-net give on the 2000-image model, split by its own on-atom and off-atom samples? (2) What is the spread of the 83% figure and of the half-landing level across the two 500-image models and a second latent seed? (3) Are the subset checkpoints and per-sample swap files part of the supplement? (4) What compute did one 10 Mimg training and one full swap sweep on the public model take?

## Arithmetic Receipts

### AR1
procedure_id: n_from_df
evidence_anchor: text: §5 Setup "a 95% Student-t interval over the seeds (four degrees of freedom)"
reported_inputs: df = 4 described as four degrees of freedom; five seeds
assumptions: one-sample t interval for a mean over seeds as stated in Section 5 and Appendix E
derivation: df = N - 1 gives N = 4 + 1 = 5
derived_value_or_range: N = 5
comparison_rule: derived N equals stated number of seeds
status: consistent
df_identity: df=N-1

### AR2
procedure_id: grim
evidence_anchor: table: Table 7, off-atom share for the window from 0.1 to 0.5 on the public model
reported_inputs: off-atom share 0.214 over 500 latents, binary off-atom indicator
assumptions: unweighted share of a 0 or 1 indicator over n = 500 as stated in the caption; reported to three decimals
derivation: 0.214 times 500 = 107.0; 107 over 500 = 0.214
derived_value_or_range: 107 of 500
comparison_rule: reported value must lie within the rounding interval of an attainable k over 500
status: consistent
rounding_interval: 0.2135 to 0.2145
nearest_achievable: 106/500 = 0.212, 107/500 = 0.214, 108/500 = 0.216

### AR3
procedure_id: grim
evidence_anchor: text: §5.3 "a switch at s = 1 ends on the network’s image for 379 (87.9%)"
reported_inputs: 379 of 431 samples reported as 87.9%; n = 431 samples whose learned and exact images differ
assumptions: unweighted share of a 0 or 1 indicator over n = 431; reported to one decimal in percent
derivation: 379 over 431 = 0.87935 = 87.94%
derived_value_or_range: 87.94%
comparison_rule: reported value must lie within the rounding interval of an attainable k over 431
status: consistent
rounding_interval: 87.85% to 87.95%
nearest_achievable: 378/431 = 87.70%, 379/431 = 87.94%, 380/431 = 88.17%

### AR4
procedure_id: grim
evidence_anchor: table: Table 12, public-model not-near-tied column at s = 2 with 23 samples kept
reported_inputs: share 0.957 with 23 samples kept
assumptions: unweighted share of a 0 or 1 indicator over n = 23 as stated in the caption; reported to three decimals
derivation: 22 over 23 = 0.95652
derived_value_or_range: 22 of 23
comparison_rule: reported value must lie within the rounding interval of an attainable k over 23
status: consistent
rounding_interval: 0.9565 to 0.9575
nearest_achievable: 21/23 = 0.91304, 22/23 = 0.95652, 23/23 = 1.000

### AR5
procedure_id: grim
evidence_anchor: table: Table 12, 1000-image not-near-tied column at s = 1 with 133 samples kept
reported_inputs: share 0.992 with 133 samples kept
assumptions: unweighted share of a 0 or 1 indicator over n = 133 as stated in the caption; reported to three decimals
derivation: 132 over 133 = 0.99248
derived_value_or_range: 132 of 133
comparison_rule: reported value must lie within the rounding interval of an attainable k over 133
status: consistent
rounding_interval: 0.9915 to 0.9925
nearest_achievable: 131/133 = 0.98496, 132/133 = 0.99248, 133/133 = 1.000
