contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "intervals, seed counts, or threshold sensitivity are reported for some but not all headline numbers"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "hypotheses are checked only partially or on a subset of settings"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Seat: Peer Reviewer 1 (methodology). I read this as a numerical analyst of diffusion ODE samplers (EDM, Heun, local error) who also designs intervention experiments. I focused on three questions. Do the hypotheses of Theorems 4.1 and 4.2 hold for the quantities actually measured? Are the swap protocol and the predictions written down before the run falsifiable? Are the seeds, intervals and AUCs reported adequately? The 'at least 88%' figure got particular attention. Privacy and auditing implications are outside my competence and I do not assess them.

Overall view. The design is unusually honest, and the authors flag many of their own bookkeeping and by-construction artefacts. The core experimental idea, a denoiser swap run in both directions on the same latents, is a real intervention. The main problems are about calibration of the claims. Two headline numbers are point estimates from one latent seed and one trained network per configuration. One of them depends on a single similarity metric applied to near-tied nearest neighbours, and the other on a single relative threshold. The theory is matched to the measurements only through an EDM-coordinate analogue whose trapping hypothesis is never checked. On a finite schedule, the measured hypothesis of Theorem 4.1(b) does not separate samples that land from samples that do not. None of this invalidates the paper. Together these issues justify warn on D1 and D3 and fall short of block. Every headline number has at least some interval, so the D1 block trigger (no interval and no sensitivity analysis) is not met. The relative error is estimated, though in EDM coordinates, so the D3 block trigger (hypothesis neither verified nor estimated) is not met either.

Arithmetic I checked by hand (prose only; one bounded receipt below). The Wilson intervals for 0.214, 0.024 and 0.004 at n = 500 in Table 7 recompute to [0.180, 0.252], [0.014, 0.041] and [0.001, 0.014], matching the paper. The stated Student-t half-width of 1.39 population SDs for five seeds recomputes to 2.776 x sqrt(5/4) / sqrt(5) = 1.388. The '12% larger' sample SD is sqrt(5/4) = 1.118. In Section 5.3, 379/431 = 87.9%, 11/431 = 2.6% and 431/500 = 1 - 0.138. All of these are consistent.

### S1: A genuine two-direction intervention separates the choice of image from the landing on it
Net-to-exact and exact-to-net run from identical latents, with every denoiser evaluation using the rule of its own level, including the Heun predictor. This is a clean manipulation rather than a correlational probe. The authors also state which direction is uninformative on which model. For example, net-to-exact is off-atom for no sample by construction, and exact-to-net cannot tell anything apart on a memorising model.
**Evidence Anchor**: text: Section 5.3 "landing on it by intervention, not only by correlation"

### S2: By-construction and bookkeeping artefacts are disclosed rather than counted as findings
The paper explains that the last Euler step returns the denoiser output. It says the Heun certificate holds by construction when the relative error is measured along the trajectory, and that the baseline at sigma = 0.002 equals d1. Each of these is labelled as bookkeeping. Few submissions in this area are this careful about circularity.
**Evidence Anchor**: text: Section 5.3 "This holds by construction rather than as a"

### S3: Anchor and threshold controls for the detection comparison
Table 10 repeats the AUCs with a predictive anchor that uses no information after sigma, and Appendix D reports off-atom thresholds of 0.2 and 0.5 for the Section 5.4 AUCs. The authors also report that the relative error does not beat the nearest-image baseline, which is an honest negative.
**Evidence Anchor**: table: Table 10, predictive anchor and baseline AUCs with paired bootstrap intervals

### S4: Step-count refinement separates a loose bound from a property of the sampler
Rerunning at 36 and 64 Heun steps shows that the certificate's failure at 18 steps comes from the bound's step-ratio threshold (r < 1/2) and not from the sampler. This is the right numerical-analysis check: the off-atom fraction (4.1, 4.0, 3.9%) and the image reached are stable as the step count changes.
**Evidence Anchor**: table: Table 9, Heun steps 18/36/64 with off-atom fraction and certification share

### S5: Reproducibility affordances
Seeds are named for every model and the swap latents. The paper lists scripts per figure and table and states that the code regenerates every number. Double-precision evaluation of the exact field is also stated.
**Evidence Anchor**: text: Reproducibility statement "The anonymised supplementary code regenerates every number in the paper."

### S6: Interval conventions are stated explicitly
The paper states the five-seed Student-t intervals, the population-SD convention, Wilson intervals for shares, and stratified or paired bootstrap intervals for differences and clock levels, with resample counts. I recomputed several of them (see above) and they are consistent.
**Evidence Anchor**: text: Appendix E "with four degrees of freedom and a half-width of 1.39 population standard deviations"

### W1: The 'at least 88%' figure is a single-metric, single-seed point estimate whose 'every model' scope covers three of five models
**Problem**: The 88% is the =L share at the nominal swap level s = 1 on the 1000-image model (0.880). The public model gives 0.896 and the 500-image model 0.996 (Table 1). Four issues affect how far it generalises.
(i) It is a minimum over three point estimates from one latent seed. The Wilson interval for 0.880 at n = 500 is about [0.849, 0.906], so 'at least 88%' is not a lower bound.
(ii) 'Every model' refers only to the three models that were swapped. The balanced 2000-image model and the second 500-image model were not swapped (Section 6 says so). The 1000-image model that sets the minimum is a 0.5 Mimg snapshot that the authors themselves describe as likely undertrained.
(iii) =L is an exact match of argmin indices under pixel-space Euclidean distance. No other metric is tried, such as a perceptual or copy-detection embedding of the kind used in the copying literature, or a downsampled or cropped L2. No relaxed version is reported either, such as membership in the top-2 or top-k, or restricting to samples whose learned endpoint has a clear nearest-neighbour margin.
(iv) 'By sigma about 1' compresses a switch that actually happens between the schedule levels 1.09 and 0.585, with a mixed Heun step at the hand-over. The off-atom threshold of 1/3 does not enter =L, so the figure is threshold-free in that sense, but it depends entirely on metric and index.
**Why it matters**: The figure appears in the abstract, the contributions and the conclusion as the quantitative support for 'chosen early'. Readers will take it as a robust, model-general lower bound, and the evidence shows something narrower.
**Suggestion**: Give the Wilson interval wherever the figure is quoted, and say 'on the three swapped models'. Add =L under at least one alternative similarity metric. Add a top-k version (k = 2, 5) and a version restricted to samples with d1/d2 below a stated margin at the learned endpoint. Run the swap on the 2000-image and second 500-image models, which is already planned item (iii). Report the clock level for 90% (0.95 [0.74, 1.05] on the public model), not the share at a nominal s.
**Severity**: Major
**Confidence**: 4 — core expertise: EDM sampling and intervention design; metric sensitivity judged from general nearest-neighbour practice

### W2: The 'choice' reading of =L is not separated from nearest-neighbour persistence under small late displacements
**Problem**: =L asks whether the nearest training image of the state handed to the exact field at s matches the nearest training image of the network's own endpoint from the same state. The exact field below s effectively picks the atom nearest the state. Some agreement is therefore expected whenever the network's remaining displacement after s is small compared with the gaps between atoms, whatever the network 'chose'. The paper's own data fit this geometric account. The =E share is 1.000 for every s ≤ 1 on all three models, so below sigma about 1 neither field changes the nearest image. On the public model the learned endpoint is almost equidistant from its two nearest images (median d1/d2 0.977), so the 'image the network is headed for' is an argmin over a near-tie. Figure 8 compares the choice level with posterior concentration at noised test images, which is a step toward this null, but it is not a matched null for the =L statistic itself.
**Why it matters**: 'Which training image a trajectory is headed for is fixed by sigma about 1' is phrased as a mechanism of the network. If nearest-neighbour persistence alone predicts most of the 0.88 to 0.90, the claim reduces to a statement about the geometry of the noise schedule and the training set. That is still interesting, but it is a different claim.
**Suggestion**: Add a geometric null. Replace the network's trajectory below s with a displacement of matched norm in a random direction (or along the exact field's direction), then report =L under that null and plot =L against the ratio of the late displacement norm to the nearest-neighbour gap at the state. Alternatively, report =L only for samples where the late displacement is large relative to that gap.
**Severity**: Major
**Confidence**: 3 — core expertise in sampler geometry; I have not rerun the trajectories, so the size of the null effect is my estimate
**Evidence Anchor**: table: Table 1, =E column for exact→net at s ≤ 1 (1.000 on all three models) against =L for net→exact

### W3: The landing clocks depend on the 1/3 relative criterion, and the swap tables report no threshold sensitivity
**Problem**: 'The public model lands half of them only from sigma about 0.5' (abstract) rests on 49.2% off-atom at s = 0.5 under d1/d2 ≥ 1/3. At that swap level the median d1 of the exact-to-net endpoints is 6.45, and it is still 4.22 at s = 0.2, where only 7% are off-atom. 'Landing' here is therefore relative closeness, not arrival, as the paper concedes in Section 5.3. Appendix D gives threshold variants (0.2, 0.5) only for the Section 5.4 AUCs on the 500-image and 2000-image models, which the swaps do not include. No threshold variants are given for Tables 1, 2 or 7, the clock levels (0.51 [0.47, 0.54], 1.33 [1.29, 1.37]), or the 'every swap level' claim for the memorising model, whose median d1 is still 0.45 to 1.67.
**Why it matters**: The 'land late' half of the main thesis and the abstract's contrast between the memorising and public models are both stated as threshold-dependent shares, and their sensitivity is unknown.
**Suggestion**: Report the exact-to-net off-atom shares and the half-land clock levels at thresholds of 0.2 and 0.5, and an absolute criterion such as d1 below a fixed fraction of the median inter-atom gap. Alternatively, report the full distribution of d1/d2 per swap level.
**Severity**: Major
**Confidence**: 4 — core expertise: intervention readout design
**Evidence Anchor**: table: Table 2, exact→net off-atom (%) and median d1 columns for the public model, s = 0.5 and 0.2

### W4: The pre-run predictions have no verifiable provenance, and only one of them was a genuine test
**Problem**: The paper says two predictions 'were written down before the run'. No timestamp, commit hash or registry entry is given. The first prediction restated earlier data, and it also failed its own criterion at sigma_lo = 0.5 and 1 (12.9 and 9.2 against [20, 35]). The second, the only new test, was refuted. After the refutation, the paper offers a post hoc reading ('landing thus depends on the state it is handed ... the image reached is set by the window's upper end') that is not itself tested against a held-out prediction. The main swaps (Tables 1 and 2), from which 'chosen early, landed late' is drawn, came with no stated advance predictions. The design of the swap protocol could falsify the thesis: =L near the no-swap baseline of 0.138 at every s would have contradicted 'chosen early'. But the paper never wrote down that falsification criterion in advance.
**Why it matters**: Reporting the refutation openly is commendable. But calling the predictions pre-registered gives them credibility that cannot be verified. The surviving conclusion of the window experiment is exploratory.
**Suggestion**: Give a verifiable record of the predictions (commit hash or timestamped file in the supplement). Label the post-refutation interpretation as exploratory. For the planned window run on the memorising and balanced models, state a numeric prediction with a falsification band before the run, as Section 6 item (i) proposes.
**Severity**: Major
**Confidence**: 4 — core expertise: intervention experiment design
**Evidence Anchor**: text: Appendix D "were written down before the run"

### W5: The theorem hypotheses are not checked for the measured quantities, and the finite-schedule form of 4.1(b) does not discriminate
**Problem**: Theorem 4.1 is stated in t-coordinates with Z = t x. The EDM measurements are in sigma-coordinates through Proposition B.1, and the paper says the Theorem 4.1 quantities were not recorded. Proposition B.1(ii) requires the state to enter and stay in a ball of radius R ≤ g/4 with γ + ζ̄ < (1 - ϱ̄) R. That entry is never measured; it is the planned capture curve (ii). On the 18-level schedule, 34 of 41 off-atom samples and 195 of 200 public-model samples have ϱ < 1 at every level from 0.585 to 0.002. So the measured form of the (b) hypothesis holds both for samples that land and for samples that do not. The hypothesis of 4.1(c) is asymptotic and the paper rightly says it cannot be checked. The quantity that actually separates the groups, the late contraction C, is motivated by the proof of 4.1(b), but its discriminating threshold is empirical and does not come from the theorem. Theorem 4.2(a) does not apply because class labels do not identify atoms, as the paper states.
**Why it matters**: The abstract says the relative error is 'consistent with the theorem'. As measured, none of the stated hypotheses of 4.1(b) or 4.1(c) is shown to hold or fail for any trajectory, so the experiments are compatible with the theorem but do not test it. The paper partly says this in Section 5.4. The abstract and conclusion should match that strength.
**Suggestion**: Recompute n, e and ϱ with Z = t x from the stored trajectories (planned item (iv); no new inference needed). For each on-atom sample, report the first level at which the state enters the Proposition B.1 ball with the measured ϱ̄ and γ. State in the abstract that the finite-schedule hypothesis does not separate landers from non-landers, and that C is an empirical, proof-motivated statistic.
**Severity**: Major
**Confidence**: 5 — core expertise: ODE sampler error analysis
**Evidence Anchor**: text: Section 5.2 measurement protocol "we did not record those"

### W6: Uncertainty is quantified only over latents; training-seed and latent-seed variance are absent from every EDM claim
**Problem**: Each EDM configuration is a single trained network, except the two 500-image models, which differ in both subset and seed. The swaps use one latent seed. All EDM intervals (Wilson, bootstrap over samples) therefore condition on one network and one latent draw. N is also confounded with training budget: the 1000-image model is a 0.5 Mimg snapshot, while the others are trained to 10 Mimg. The memorising-versus-public contrast also confounds training-set size with training recipe, since the public model was trained with augmentation and the subset models without. The paper acknowledges these limits in Section 6, but the abstract's comparative statements ('the memorising model lands every sample', 'the public model lands half of them only from ...') are worded as properties of model classes.
**Why it matters**: A between-model comparison with n = 1 per arm cannot separate the effect of N from network-specific variance. The second 500-image model is the only replicate, and it was not swapped.
**Suggestion**: Swap the second 500-image model and the 2000-image model. Train at least one more seed at 1000 images to 10 Mimg, or drop the 1000-image model from model-class claims. State in the abstract that comparisons are between single networks.
**Severity**: Major
**Confidence**: 4 — core expertise: experimental design for trained-model comparisons
**Evidence Anchor**: text: Section 6 "The swaps use one latent seed and 500 samples per model."

### W7: AUCs in Tables 3 and 11 have no intervals, and several rest on 41 to 44 positives
**Problem**: Only the C AUC on the 2000-image model ([0.977, 0.988]) and the Table 4 and Table 10 differences carry intervals. The per-level ϱ AUCs (for example 0.999, 1.000, 0.995) and the Table 11 AUCs on the 500-image models rest on 41 or 44 off-atom samples and have none.
**Why it matters**: With about 40 positives, an AUC of 1.000 or 0.995 has a non-trivial lower bound. Some claims of separation 'at every level' may not be distinguishable from about 0.97.
**Suggestion**: Add stratified bootstrap or DeLong intervals to every AUC in Tables 3 and 11.
**Severity**: Minor
**Confidence**: 4 — standard reporting practice
**Evidence Anchor**: table: Table 3, AUC of ϱ rows for the subset model and the 2000-image model

### W8: The integration window of the late contraction C may have been chosen after seeing the data
**Problem**: C integrates over sigma in [0.002, 0.585]. The paper does not say whether the lower edge of 0.585 was fixed before the AUCs were computed, and does not report AUC as a function of the window start.
**Why it matters**: The 0.983 against 0.990 comparison with the baseline at sigma = 0.585 depends on where the window starts.
**Suggestion**: Report the AUC of C for window starts at every schedule level, or say that the window was fixed in advance.
**Severity**: Minor
**Confidence**: 3 — inferred from the absence of a stated rationale
**Evidence Anchor**: equation: Algorithm 2, line 10 (late contraction over σk ∈ [0.002, 0.585])

### W9: Part of Proposition B.2 has been checked only by model-based audits
**Problem**: The use-of-LLMs statement says the last-step hypothesis added to Proposition B.2(b) and (e) has been checked only by model-based audits. Part (e) supplies the theoretical link to the 1/3 on-atom criterion used throughout.
**Why it matters**: A result that the experiments evaluate along 1500 trajectories should be verified by a human.
**Suggestion**: Have the authors verify the revised last-step argument and say so, or mark Proposition B.2(e) as unverified where it is used.
**Severity**: Minor
**Confidence**: 3 — I read the proof sketch but did not re-derive the last-step bound
**Evidence Anchor**: text: Use of large language models "which so far has been checked only by model-based audits"

### W10: Nominal swap levels are quoted in place of the effective switch interval
**Problem**: In Algorithm 1, a swap at s acts between two schedule levels, and the Heun step at the hand-over mixes the two fields. The paper converts the clock levels to geometric means (2.8 and 0.76) only in Appendix D, while the main text and abstract say 'sigma about 1'.
**Why it matters**: On the 18-step schedule this is a factor of up to about 1.9 in sigma. That matters when the clock is compared with Bertrand et al. and Liu et al.
**Suggestion**: Quote the effective interval (for example, between 1.09 and 0.585) wherever 'sigma about 1' is used, or report clocks in geometric-mean levels throughout.
**Severity**: Minor
**Confidence**: 4 — core expertise: EDM schedule
**Evidence Anchor**: text: Appendix D "These are nominal swap levels"

## Arithmetic Receipts

### AR1
procedure_id: n_from_df
evidence_anchor: text: Section 5 Setup "a 95% Student-t interval over the seeds (four degrees of freedom)"
reported_inputs: five-seed EXP-1 mean; 95% Student-t interval; four degrees of freedom; five seeds
assumptions: one-sample Student-t interval for a mean over seeds, as the paper states
derivation: df = N - 1 with N = 5 seeds gives 5 - 1 = 4
derived_value_or_range: 4
comparison_rule: derived df equals reported df exactly
status: consistent
df_identity: df=N-1
