contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: block
block_class: repairable
trigger: "a headline quantitative claim rests on a single training run or single threshold with no replicate or sensitivity check"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "some claims are phrased slightly beyond their evidence or scope qualifiers are missing in places, while the central conclusions remain supported"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity

Peer Reviewer 1 (Methodology). Methodologist for empirical deep learning: intervention and ablation design, statistical reporting for per-sample readouts, reproducibility. Theoretical novelty is outside this seat and is not assessed here.

### Overall Recommendation

Major Revision (seat-level view only; the panel decision belongs to the synthesizer).

### Confidence Score

4. Confidence is an uncertainty/scope disclosure only. I read the full extracted manuscript, including Appendices C to E and Tables 1, 2 and 7 to 15. I did not open the code or the stored outputs, and I did not check the proofs.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

criteria_binding_unavailable applies: no venue criterion is bound, so the rows below use the seat's configuration-card focus areas as the criterion source and make no claim about any venue's CFP.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Confounds of the swap protocol | Card focus (1) | PARTLY_MEETS | W2, W4, Table 12, Table 13 | Switch-level and on-atom conventions get sensitivity checks. The training-recipe confound and the undertrained non-memorising subset model are only acknowledged, not tested | Recipe effect size unknown | yes: it limits the memorising versus non-memorising contrast |
| Statistical adequacy | Card focus (2) | PARTLY_MEETS | W1, W3, W7, Tables 2, 12, 13 | Within-run intervals (Wilson, bootstrap) are given throughout. Between-run variance (model seed, subset, latent seed) is never estimated for the swaps | Two 500-image seeds hint at small seed variance for the plain sampler only | yes: the headline precision depends on it |
| Reproducibility | Card focus (3) | PARTLY_MEETS | W5, W9 | Scripts are named for every number. Compute, checkpoint release and per-sample output release are not stated, and some original weights were not kept | I did not inspect the supplement | yes for the conference reproducibility bar, but repairable |

### Summary Assessment

The paper swaps the trained EDM denoiser for the exact class posterior mean partway through sampling, in both directions and from shared latents. It reads off when the target training image is fixed (net→exact, =L) and whether the network lands from a handed state (exact→net, off-atom). The design is clever, and it is reported with unusual candour. The authors flag by-construction artefacts (net→exact always lands), bookkeeping AUCs at σ = 0.002, a refuted prediction, and the fact that the theorem is not tested. They recompute the swap readouts under four on-atom criteria and two switch-level conventions.

The headline quantitative claims, "at least 83% on every model" and "lands half of its samples only from σ ≈ 0.5", still rest on a thin evidence base:
- one trained network per condition and one latent seed;
- only three swap models. The only non-memorising subset model is undertrained (0.5 Mimg), and the memorising model and the public model differ in training recipe as well as in training-set size;
- confidence intervals that resample samples within a single run.

The robustness tables close the threshold question for the ordering claim (land later than choose). They do not close it for the stated levels: the half-landing level spans 0.15 to 1.13 across criteria, far wider than the quoted bootstrap interval. The cheapest repairs need inference only: replicate swaps on the second 500-image model and the 2000-image model, and a second latent seed. Other parts need training: a recipe-matched non-memorising model. In a 9-page conference version, the robustness evidence from Tables 12 and 13 must move into the main text, at least as a compact table. Section 5.1 and most of Section 5.4 can move to the appendix without weakening the swap claims.

### Strengths

1. **Two-direction intervention, with its artefacts stated**: running net→exact and exact→net from the same latents separates "which image" from "whether it lands" by intervention rather than correlation. The authors state plainly that the off-atom readout of net→exact is uninformative. Evidence Anchor: text: §5.3 "This holds by construction rather than as a ﬁnding."
2. **Sensitivity analysis of the two conventions that drive the readouts**: Table 12 (switch at the nominal level versus the geometric mean of the schedule levels) and Table 13 (four on-atom criteria, including an absolute one) recompute every swap readout from the stored per-sample outputs, with paired bootstrap intervals. Evidence Anchor: table: Table 13, top and bottom panels (four on-atom criteria, half and 90% landing levels).
3. **Transparent reporting of a failed prediction and of what the data do not test**: the window-swap prediction is reported as refuted. The lack of a verifiable timestamp is disclosed, and the paper states that its measurements are compatible with Theorem 4.1 but are not evidence for it. Evidence Anchor: text: §5.3 "is refuted"
4. **Careful interval conventions for the seed-level experiments**: Student-t intervals with stated degrees of freedom, and an explicit note on the population versus sample SD convention, including its size. Evidence Anchor: text: Appendix E "A ± across seeds divides by n, not n − 1"
5. **Separating bookkeeping from information in the detection analysis**: the paper identifies where the baseline equals the endpoint distance by construction, and it uses a predictive anchor that uses no information after σ. Evidence Anchor: table: Table 4 caption and Table 10 (predictive anchor, baseline at σ = 0.585).

### W1: Swap results rest on one training run and one latent seed per model, and inference-only replicates were not run

The swap tables (Tables 1, 2, 7, 12 to 15) use one network per condition, one latent seed (seed 0, 50 latents per class) and three models. The second 500-image model and the balanced 2000-image model already exist. Running the swaps on them needs inference only, yet it was not done; it is listed as planned item (iii). The 2000-image model is the most informative case: half of its samples copy, so per-sample swap outcomes could be compared with per-sample copying within one model. The claims "at least 83% of samples on every model" and "a model that memorises lands from every swap level" therefore each rest on n = 1 model per type. The between-model and between-seed variance of the choice and landing levels is unknown.

Recommendation: run net→exact and exact→net on the second 500-image model and the 2000-image model, and repeat all models with at least one more latent seed. Then report the choice and landing levels per run, with the spread across runs.
- **Severity**: Major
- **Evidence Anchor**: text: §6 "The swaps use one latent seed and 500 samples per model. They leave out the 2000-image model, on which half of the samples land"
- **Confidence**: 5 (the protocol is fully described in Appendix D)

### W2: The memorising versus non-memorising contrast is confounded with training recipe, and the only non-memorising subset model is undertrained

The memorising 500-image models were trained for 10 Mimg without augmentation. The public model was trained for 200 Mimg with non-leaking augmentation. The only other non-memorising swap model was stopped at 0.5 Mimg, which the authors describe as likely undertrained. So the contrast "a memorising model lands from every swap level, the public model does not" may reflect training duration, augmentation or under-fitting, and not training-set size or a memorisation regime. An undertrained network that fails to land from a handed state is not evidence about generalising networks. Its late field may just be poorly fit everywhere.

Recommendation: add at least one non-memorising model trained with the subset recipe to convergence (for example 5000 or 50000 images at 10 Mimg without augmentation). Alternatively, add a 500-image model trained with augmentation. Then rerun the reverse swap. Until then, restrict the generality of the model-level claims.
- **Severity**: Major
- **Evidence Anchor**: text: §5.3 "The 1000-image model is likely undertrained." and §6 "the contrast between them is therefore not a contrast in training-set size alone"
- **Confidence**: 4 (standard confound logic; the size of the effect is unknown)

### W3: Quoted intervals understate the uncertainty of the landing and choice levels

The half-landing level of the public model is reported as 0.51 [0.47, 0.54]. That interval is a bootstrap over 500 samples within one run, interpolated linearly in log s between 8 swap levels. Across the four on-atom criteria the same level is 0.166, 0.506, 1.132 and 0.148, a factor of about 7.6. The switch-level convention shifts it further: the nominal s = 0.5 swap hands over between the schedule levels 0.59 and 0.30, so the geometric-mean level is about 0.42. The interval also excludes interpolation error and run-to-run variance. Table 13 shows that the ordering claim (landing after choice) is robust, and the abstract qualifies the level with "under our criterion". Even so, the bracketed interval invites readers to treat σ ≈ 0.5 as a precisely estimated quantity.

Recommendation: report the landing level as a criterion- and convention-dependent range in the abstract and main text. Label bootstrap intervals as within-run sampling intervals. State the headline as the ordering, which is what survives.
- **Severity**: Major
- **Evidence Anchor**: table: Table 13, bottom panel, row "half land from s =" (0.166, 0.506, 1.132, 0.148 for the public model)
- **Confidence**: 4 (read directly from the tables; the geometric-mean value is my reading of the 18-step schedule)

### W4: The =L choice readout has a construct-validity gap on the non-memorising models, and the not-near-tied subset is small and selected on the outcome

On the public and 1000-image models the network's own endpoint is nearly equidistant from its two nearest training images (median d1/d2 0.977 and 0.949). "The image the network chose" is then the pixel-space top-1 of a near-tie. The "at least 97% when not near-tied" figure keeps 23 of 500 public-model samples and 133 of 1000-image samples. These subsets are selected on the outcome: they are the samples closest to copying, and are not representative of the model's behaviour. With n = 23, a percentile bootstrap of an interpolated share near 1 is unreliable. A second, unquantified concern is that late in sampling the network contracts weakly (relative error near 1). Its endpoint may then simply stay near its state at the switch, so =L at small s could partly reflect a late field that barely moves, not an early commitment. The paper says that top-2 and non-pixel variants cannot be computed from the stored outputs.

Recommendation: store and report top-k membership and a feature-space (for example DINO or Inception) nearest-neighbour identity. Add a null baseline for =L, for example the expected share when the network's state at s is replaced by a matched perturbation. Report the n of the not-near-tied subset next to every percentage that uses it, including in the abstract.
- **Severity**: Major
- **Evidence Anchor**: table: Table 12, row "samples kept" (23, 133, 488) and the d1/d2 < 0.9 columns
- **Confidence**: 3 (the mechanical-agreement concern is a hypothesis that the stored outputs cannot test)

### W5: Reproducibility affordances for the swap numbers are incomplete

The reproducibility statement says the supplementary code regenerates every number. It does not say whether the four trained subset EDM checkpoints, the per-sample swap outputs (swap_summary.json and the robustness inputs) or the exact-field evaluations will be released. Without the checkpoints, recomputing any swap number means retraining four EDM models at 10 Mimg (0.5 Mimg for one), and no compute budget is given anywhere (GPU type, GPU-hours for training, cost of the double-precision exact field over up to 5000 images per class). The robustness script named in Appendix D (paperB_robustness_20261130.py) does not appear in the reproducibility statement's script list.

Recommendation: release the checkpoints and the per-sample outputs, add a compute table, and reconcile the script list.
- **Severity**: Major
- **Evidence Anchor**: absence: Reproducibility statement and Appendices D–E — expected compute budget and a release statement for subset checkpoints and per-sample swap outputs; checked Reproducibility statement, Appendix D Models and sampling, Appendix E, Broader impact statement
- **Confidence**: 4 (I did not inspect the supplement itself)

### W6: Scope words in the abstract and conclusion exceed the set of models that were swapped

"On every model" and "a model that memorises" read as covering all trained models and memorising models in general. They actually refer to three swap models, one of them memorising. The abstract introduces models "trained on 500 to 50000 images". A reader will assume the 2000-image and second 500-image models are included, but they are not.

Recommendation: write "on each of the three swapped models (500, 1000 and 50000 images)" and "the memorising 500-image model".
- **Severity**: Minor
- **Evidence Anchor**: text: Abstract "for at least 83% of samples on every model" and "Run second, a model that memorises lands from every swap level"
- **Confidence**: 5

### W7: Choice levels at the edge of the swept range are reported as point values

For the 1000-image model the half-choice level is reported as s = 4.74 without an interval. Yet =L at s = 5 is 0.492 [0.448, 0.536], which straddles one half, so the level may lie above the largest swap level. The 500-image model's choice level is also unresolved (93% already at s = 5).

Recommendation: extend the swap grid above s = 5 (for example 10 and 20), or report these levels as "≥ 5 not excluded".
- **Severity**: Minor
- **Evidence Anchor**: table: Table 2, bottom panel, entry "half chosen by s =" 4.74 for the 1000-image model
- **Confidence**: 4

### W8: No control that holds the handed state fixed and varies only the late field

The windows change the handed state while keeping the late network fixed. The complementary control is missing: the same handed state passed to different late fields (for example the public network versus the 500-image network below s). That control would separate "state" from "late field" in the claim that a non-memorising model fixes an image and does not reach it. The authors acknowledge the gap.
- **Severity**: Minor
- **Evidence Anchor**: text: §5.4 "A control that holds the handed state ﬁxed and varies only the late ﬁeld is not run."
- **Confidence**: 4

### W9: Section 5.1 and Appendix C use networks whose original weights were not kept, and instance and optimisation randomness are confounded

The Appendix C transfer numbers come from networks retrained after the originals were lost. The inpainting runs vary the training subset and the training seed together. This does not threaten the swap claims, but it lowers the recomputability of Section 5.1.
- **Severity**: Minor
- **Evidence Anchor**: text: Appendix C "whose original weights were not kept"
- **Confidence**: 4

### Detailed Comments

#### Research Design

The two-direction swap is an appropriate intervention for separating choice from landing. Its informativeness is asymmetric, and the authors handle this correctly: net→exact carries information only through =L, and exact→net only on non-memorising models. The remaining design weaknesses are the confounds in W2 and the missing replicate units in W1.

#### Analysis Methods

Linear interpolation in log s over 8 levels sets the reported clock levels. The grid is coarse around the decisions of interest (2 to 0.5), so the interpolated levels carry an interpolation error that the bootstrap does not capture. The paired bootstrap for differences between levels and the Wilson intervals for shares are appropriate within a run. I spot-checked the reported Student-t half-width of 1.39 population SDs for five seeds: t(0.975, 4) times the square root of 5/4, divided by the square root of 5, equals 1.388. I also spot-checked the Wilson interval for 107 of 500 ([0.180, 0.252]). Both are consistent.

#### Results Integrity

The numbers I cross-checked between the text, Table 1 and Tables 12 to 15 agree (for example 58%, 22% and 5% re-selection at s = 5; 12% and 77% landing of the 1000-image model; "at least 0.97" over the not-near-tied subsets). I see no sign of selective reporting. Negative and bookkeeping results are reported prominently.

#### Conference-length cut

In a 9-page main text, the evidence that must stay is Figure 6 (or Table 1), Table 2, and a compact version of Tables 12 and 13. The headline numbers are not interpretable without the conventions they depend on. Section 5.1 (collapse in trained networks), the Heun certificate and most of Section 5.4 can move to the appendix. After that cut the swap results still stand as the paper's empirical contribution. However, the thin replication base (W1, W2) becomes more visible, not less.

### Questions for Authors

1. What are the choice and landing levels on the second 500-image model and on the 2000-image model, and with a second latent seed?
2. How do the swap results change for a non-memorising model trained to convergence with the subset recipe?
3. What share of public-model samples have the net→exact image within the top-2 of the learned endpoint, and what is the =L share in a feature space?
4. Will the subset checkpoints and per-sample swap outputs be released, and what compute did training and exact-field evaluation take?

### Minor Issues

- Section 5.2 first lists three subset models and then introduces a fourth (the 1000-image model) for the swaps. Stating all four in the setup sentence would avoid the mismatch with Figure 6 ("thin: 1000-image model").
- Table 2's =L column for windows repeats 0.138 from the no-swap agreement. A short note in the caption would prevent misreading.

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 12, 1000-image model, column =L with d1/d2 < 0.9, row s = 1 (0.880) with 133 samples kept
reported_inputs: binary indicator (=L), n = 133 samples kept, reported share 0.880, three-decimal precision
assumptions: unweighted share of a 0/1 indicator over the 133 kept samples, as the caption states
derivation: 133 * 0.880 = 117.04; integer counts 116, 117 and 118 give 116/133 = 0.87218, 117/133 = 0.87970, 118/133 = 0.88722
derived_value_or_range: 117/133 = 0.87970 lies in the rounding interval
comparison_rule: an achievable count k/133 must round to 0.880 at three decimals
rounding_interval: [0.8795, 0.8805)
nearest_achievable: 116/133 = 0.87218; 117/133 = 0.87970; 118/133 = 0.88722
status: consistent

### AR2
procedure_id: grim
evidence_anchor: table: Table 12, public model, column =L with d1/d2 < 0.9, row s = 5 (0.696) with 23 samples kept
reported_inputs: binary indicator (=L), n = 23 samples kept, reported share 0.696, three-decimal precision
assumptions: unweighted share of a 0/1 indicator over the 23 kept samples, as the caption states
derivation: 23 * 0.696 = 16.008; integer counts 15, 16 and 17 give 0.65217, 0.69565, 0.73913
derived_value_or_range: 16/23 = 0.69565 lies in the rounding interval
comparison_rule: an achievable count k/23 must round to 0.696 at three decimals
rounding_interval: [0.6955, 0.6965)
nearest_achievable: 15/23 = 0.65217; 16/23 = 0.69565; 17/23 = 0.73913
status: consistent

### AR3
procedure_id: grim
evidence_anchor: table: Table 12, 500-image model, column =L with d1/d2 < 0.9, row s = 5 (0.943) with 488 samples kept
reported_inputs: binary indicator (=L), n = 488 samples kept, reported share 0.943, three-decimal precision
assumptions: unweighted share of a 0/1 indicator over the 488 kept samples, as the caption states
derivation: 488 * 0.943 = 460.18; integer counts 459, 460 and 461 give 0.94057, 0.94262, 0.94467
derived_value_or_range: 460/488 = 0.94262 lies in the rounding interval
comparison_rule: an achievable count k/488 must round to 0.943 at three decimals
rounding_interval: [0.9425, 0.9435)
nearest_achievable: 459/488 = 0.94057; 460/488 = 0.94262; 461/488 = 0.94467
status: consistent

### AR4
procedure_id: grim
evidence_anchor: text: §5.3 "a switch at s = 1 ends on the network’s image for 379 (87.9%)"
reported_inputs: binary indicator, n = 431 samples whose learned and exact images differ, count 379, reported 87.9%, one-decimal percentage precision
assumptions: unweighted share of a 0/1 indicator over the 431 samples, as the text states
derivation: 379/431 = 0.879350; adjacent counts 378/431 = 0.877030 and 380/431 = 0.881671
derived_value_or_range: 379/431 = 87.935% lies in the rounding interval
comparison_rule: an achievable count k/431 must round to 87.9% at one decimal of a percentage
rounding_interval: [0.8785, 0.8795)
nearest_achievable: 378/431 = 0.877030; 379/431 = 0.879350; 380/431 = 0.881671
status: consistent

### AR5
procedure_id: grim
evidence_anchor: table: Table 7, window (0.1, 0.5], off-atom share 0.214 [0.180, 0.252] over 500 latents
reported_inputs: binary off-atom indicator, n = 500 latents, reported share 0.214, three-decimal precision
assumptions: unweighted share of a 0/1 indicator over the 500 latents, as the caption states
derivation: 500 * 0.214 = 107 exactly; adjacent counts give 106/500 = 0.212 and 108/500 = 0.216
derived_value_or_range: 107/500 = 0.214 lies in the rounding interval
comparison_rule: an achievable count k/500 must round to 0.214 at three decimals
rounding_interval: [0.2135, 0.2145)
nearest_achievable: 106/500 = 0.212; 107/500 = 0.214; 108/500 = 0.216
status: consistent

### AR6
procedure_id: n_from_df
evidence_anchor: text: §5 Setup "a 95% Student-t interval over the seeds (four degrees of freedom)"
reported_inputs: Student-t interval for a mean over seeds, df = 4, stated five seeds
assumptions: one-sample t interval for the mean over seeds, as Appendix E states
derivation: df = N - 1 gives N = 4 + 1 = 5
derived_value_or_range: N = 5
comparison_rule: the derived N must equal the stated number of seeds
df_identity: df=N-1
status: consistent
