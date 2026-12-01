contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Theorems are sound in substance but some hypotheses, boundary cases, or numerical protocol details"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Some secondary claims or framing sentences overreach the evidence"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Seat: Peer Reviewer 1 (Methodology), applied mathematician in ODE dynamics and measure transport. Criteria binding was unavailable for this panel; no venue-specific claim is made here, and the review applies general top-ML-conference standards of soundness and reproducibility.

Summary of what I checked. I read the main text in full and, in the appendix, the shared template (Lemmas B.2 and B.3), the positive-mixture proof (Theorem 5.1), the signed-combination lemma and the guidance proof (Lemma B.4, Theorem 5.3), the Lyapunov–Perron part of the spectral proof (Theorem 5.5, Steps 1 to 7), the genericity argument of Remark B.6, and all of Appendix E (protocols, solver settings, the positive control, Tables 9 to 17).

Soundness of the theorems. The convergence-plus-volume template is a correct and economical device. Lemma B.2 (finite kinetic energy plus a limit-point condition on the drift forces convergence to the finite candidate set) and Lemma B.3 (Liouville plus Fatou gives a null set of off-support limits) are proved cleanly, and I found no gap in how Theorems 5.1 and 5.3 verify them. The energy argument for signed coefficients (integration by parts against a bounded-variation schedule, with the KL term bounded by log of one over the smallest prior entry) is the right tool and is where positivity of all priors genuinely enters. The guidance identity for the covariance trace (r squared minus the squared guided mean plus w times one plus w times the squared difference of means) is verified algebraically in the appendix and the mean-square smallness argument over unit intervals is correct. The Lyapunov–Perron construction in Step 4 of the spectral proof is standard; the kernel bounds use only that the integral of beta diverges, and the constant bookkeeping (a contraction constant fixed before the cutoff constant is known, repaired by "after shrinking" delta) is acceptable though it should be written with the dependence order explicit. The hypotheses that matter, namely strictly positive priors on a common support, hyperbolicity, and the proper-face condition, are stated in the theorems, and the paper is candid that nonhyperbolic profiles and degenerate faces are open. I found no false theorem statement.

Where the almost-sure statements meet practice. My main concern is not correctness but the distance between a Lebesgue-null exceptional set and what a finite-time, finite-precision sampler does. Example 5.2 shows the exceptional set can be a hyperplane through the source mean, and Figure 9(b) shows sources near a repelling tie still sitting at the tie at very small gaps for small h. The theorems give no rate, and the Limitations admit no bound uniform in h. The positive control in Appendix E.2 also shows that in logit coding the computed field becomes exactly symmetric once the tie coordinate falls below about 1e-17, which means that in floating point a null set acquires a positive-measure neighbourhood; in float32 that neighbourhood is much larger. The practice bullets of Section 1 and the Broader Impact statement draw auditing conclusions from limit statements, so they need either a finite-epsilon bound on near-blend mass or an explicit caveat next to each practical claim (W2).

Do the numerics test the theorems. For the attracting-tie results, yes, and well: the one-dimensional basins use Radau with stopping rules that are forward invariant by the proof, root bracketing, and bisection to 1e-12; the spectral configurations report class stability across fast times 1e2 to 1e4; and the authors ran a positive control that exposed that fixed-step RK4 cannot see attracting ties, then removed RK4 from every basin number. That is unusually careful. The fixed-step stress test (Table 13), however, is acknowledged to have no power against a scheme biased towards atoms, yet it is still cited in Section 7 as agreement with the theorems (W3). The near-threshold linear law in Figure 4(b) is a formal asymptotic, not a theorem, and the main text should say so (W5). The CIFAR-10 pair computations are a sound use of the exact field with a controlled two-atom handoff, but the selected pairs give 0.224 at 2wc against 0.050 for random pairs, so the selection effect is large and the random-pair numbers should be primary (W8).

Learned-network experiments. In d at most 2 the design is reasonably controlled: there are ablations that separate the output parametrisation from the rescaled input, an off-centre input control, a distillation positive control, two solver tolerances, and occupancy at two cutoffs. Three weaknesses remain. First, hyperparameters were chosen on one seed and one network type, with one architecture, so "standard velocity networks miss these blends" is a statement about one configuration (W4). Second, by Proposition 6.1(a) any standard MLP has an atomless endpoint law, so the experiment can only measure finite-cutoff concentration; and the standard network leaves up to 0.79 of sources far from every candidate, so "misses the blend" partly reflects unconverged or wandering trajectories rather than a decided endpoint (W7). Third, and most important, the d = 8 and d = 32 evidence is incomplete: 10 of 27 planned runs finished, d = 128 failed entirely, unfinished runs are excluded (a completion filter), trajectories leave the unit ball by orders of magnitude in four finished runs, and no tie-centred network was trained. Section 7 rightly calls this "a negative check only", but the abstract states it as a finding (W1).

Statistics and arithmetic. Across-seed spreads are population SDs with n = 5 or n = 3 and are labelled as such; I would prefer sample SDs or intervals. I recomputed the three 95 percent t-intervals of Table 11 from the printed per-draw slopes with t at 2 degrees of freedom: 0.34, 0.32, 0.43 gives about 0.22 to 0.51; 0.28, 0.55, 0.46 gives about 0.09 to 0.77; 0.08, 0.41, 0.60 gives about -0.29 to 1.02, matching the printed values within rounding of the displayed slopes. These intervals are outside the bounded receipt procedures, so they are reported here and not as receipts.

Conference compression. For a 9-page main text, the following must stay: the setting with the positivity and common-support hypotheses, Theorems 5.1 and 5.3 with Example 5.2, Theorem 5.4 with its threshold, Theorem 5.5 with the hyperbolicity and face conditions stated in full, Proposition 5.6, the one-dimensional basin numerics with the solver positive control, and a scoped paragraph on learned networks in d at most 2. Section 4's label-noise comparison, the CIFAR label-noise study, the stress test, and the d = 8/32 runs can move to the appendix without weakening the core. Methodologically the paper stands after that cut, provided the boundary-case caveats of W2 travel with the theorems rather than staying in the appendix.

### S1: A single convergence-plus-volume template carries every intervention proof
The two-step structure makes it transparent which hypothesis does the work in each result and where composition breaks it (step S2 fails at an attracting tie). This is good methodology for a theory paper: the hypotheses that fail are named, not hidden.
**Evidence Anchor**: text: Section 5 "All results of this section follow one two-step template"

### S2: Solver choice was validated with a positive control and RK4 was removed from basin estimates
The authors tested their integrator against a known attracting tie, discovered that fixed-step RK4 detects it only through rounding and misses it after translation, and then used stiff or adaptive solvers for every reported basin.
**Evidence Anchor**: text: Section 7 "detect attracting ties, so no reported basin uses it"

### S3: Basin estimation uses stopping rules that are forward invariant by the proof
Classifying a trajectory as converged by a proof-derived invariant region rather than by proximity at a cutoff is the correct way to estimate a basin of a singular flow, and bisection on an interval basin gives the probability to high precision.
**Evidence Anchor**: text: Appendix E.2, Algorithm 1 "each rule is forward invariant"

### S4: Exceptional sets are exhibited, not just asserted to be null
The paper shows the null set of Theorem 5.1(b) can be a full hyperplane, which is the honest way to present an almost-sure result.
**Evidence Anchor**: text: Example 5.2 "The exceptional set can be a hyperplane"

### S5: Learned experiments in low dimension include genuine controls
The off-centre rescaled input, the plain data-predictor ablation, and the distillation network act as negative and positive controls that separate parametrisation from input design.
**Evidence Anchor**: text: Appendix E.2, Tie-centring "receives the rescaled input centred at"

### W1: The d = 8 and d = 32 learned-network result is stated in the abstract but rests on a filtered, incomplete set of runs
**Problem**: Only 10 of 27 planned runs finished; all d = 128 runs failed; unfinished runs are dropped, which filters on solver completion; four finished runs have trajectories that leave the unit ball by orders of magnitude; no network with the tie-centred input, the one configuration that succeeded in d at most 2, was run. Section 7 calls this a negative check only, but the abstract presents "none of our networks does" as a finding.
**Evidence Anchor**: text: Abstract "in d = 8 and d = 32 none of our"; Appendix E.2 "every run in d = 128 ran out of GPU memory"
**Why it matters**: The claim is uninformative about whether learned fields can reach blends in higher dimension, because the one input that worked was not tested and the runs that remain may be the least stiff ones.
**Suggestion**: Either complete the grid with the tie-centred input and report all runs including unfinished ones, or remove the d = 8/32 sentence from the abstract and contributions and keep it as an appendix pilot.
**Severity**: Major
**Confidence**: 4 — core expertise: numerical integration of stiff flows and experimental design for basin estimation

### W2: Almost-sure and limit statements are used for auditing and practice claims without a finite-cutoff or finite-precision bound
**Problem**: The theorems say the off-atom set of initial points is Lebesgue-null and that endpoints reweight atoms in the limit as t tends to 1. Samplers stop at a positive cutoff and run in finite precision. Example 5.2 shows the exceptional set can be a hyperplane through the source mean; Figure 9(b) shows sources near a tie remaining there at very small gaps for small h; the positive control shows that in logit coding the field becomes exactly symmetric near the tie, so in floating point the null set has a positive-measure neighbourhood. The paper gives no rate.
**Evidence Anchor**: text: Section 8, Limitations "we give no bound on that mass uniform in h"
**Why it matters**: The practice bullets and Broader Impact statement rely on "only reweight" and on computable record probabilities; at the cutoffs and precisions used in practice, the near-blend mass could be non-negligible for small h, which is the regime of interest for auditing.
**Suggestion**: Give a finite-epsilon bound on the mass within a given distance of off-atom candidates, at least for two atoms as a function of h and epsilon, or measure it numerically in float32 and float64 at practical cutoffs; attach the caveat to each practical claim in the main text.
**Severity**: Major
**Confidence**: 4 — core expertise: almost-sure statements for flows with singular drift

### W3: The fixed-step stress test has no power yet is cited as agreement with the theorems
**Problem**: The appendix shows the stress-test scheme cannot detect attracting ties and would pass a scheme biased towards atoms, but Section 7 opens its exact-field paragraph with the stress-test result as evidence.
**Evidence Anchor**: text: Appendix E.2 "so a scheme biased towards the atoms would pass the test as well"
**Why it matters**: A check that cannot fail does not test the theorem.
**Suggestion**: Rerun the stress test with the stiff solver and proof-based stopping rules, or present it only as an implementation sanity check.
**Severity**: Minor
**Confidence**: 4 — core expertise: numerical verification protocols

### W4: Learned-network conclusions in low dimension come from one architecture with hyperparameters tuned on a single seed
**Problem**: The learning rate was selected on held-out CFM loss for one seed at 5e4 steps and reused for all parametrisations; width and depth are fixed; time reweighting was tried only at B = 1. Across-seed spreads are population SDs with no intervals.
**Evidence Anchor**: text: Appendix E.2 "the lowest held-out CFM loss among"
**Why it matters**: "Standard velocity networks miss these blends" may reflect under-resolution of the boundary layer by this configuration rather than a property of velocity parametrisation.
**Suggestion**: Add a capacity and training-budget sweep for the plain velocity network, tune hyperparameters per parametrisation, and report sample SDs or bootstrap intervals over seeds.
**Severity**: Minor
**Confidence**: 3 — adjacent field: applying general ML experimental standards

### W5: The near-threshold linear law is formal but is presented in the main text as a prediction the numerics confirm
**Problem**: Section 7 and the Figure 4 caption describe the linear growth above wc as predicted by the law of Appendix B.6, but the appendix states the neglected terms are not bounded.
**Evidence Anchor**: text: Appendix B.6 "We have not bounded the neglected terms, so this is a formal asymptotic law, not a theorem."
**Why it matters**: Readers may take the law as proved; the numerics support it but do not establish it.
**Suggestion**: Label it formal in the main text and figure caption.
**Severity**: Minor
**Confidence**: 5 — core expertise: asymptotic analysis of bifurcations

### W6: The claim that practical guidance strengths exceed the conjunction threshold is unsupported
**Problem**: The threshold depends on the restricted log-odds B of each condition at a tie of two training examples; the paper gives no estimate of B for deployed conditioners, and its own experiments show trained networks do not reach the blend.
**Evidence Anchor**: text: Section 1, practice bullets "so guidance strengths used in practice exceed it"
**Why it matters**: It suggests a practical risk that the evidence does not establish.
**Suggestion**: Rephrase as a statement about the exact field at the B values studied, or estimate B for a real conditioner.
**Severity**: Minor
**Confidence**: 3 — adjacent field: significance for ML practice is outside my core expertise

### W7: "Missing the blend" is conflated with non-convergence and its link to Proposition 6.1 is left implicit
**Problem**: By Proposition 6.1(a), standard MLPs have atomless endpoint laws, so the experiment measures finite-cutoff occupancy only. The standard network also leaves a large share of sources far from every atom and from the centre, so the zero occupancy does not show that sources were sent elsewhere by a decided flow.
**Evidence Anchor**: text: Appendix E.2 "leaves 0.16, 0.70 and 0.79 of its sources"
**Why it matters**: The comparison with exact probabilities is valid only as a finite-cutoff statement, and the unclassified mass weakens the interpretation.
**Suggestion**: State in Section 7 that occupancy is a finite-cutoff proxy justified by Proposition 6.1, and report the unclassified fraction next to every occupancy in Table 4.
**Severity**: Minor
**Confidence**: 4 — core expertise: endpoint maps of Lipschitz flows

### W8: CIFAR-10 pair selection inflates the headline blend fraction
**Problem**: The eight pairs chosen for largest margin give 0.224 at 2wc, while twelve random mutual-nearest-neighbour pairs give 0.050.
**Evidence Anchor**: text: Appendix E.2 "over the eight pairs selected for their margin"
**Why it matters**: The figure and main-text summary use the selected pairs, which overstates typical blend mass at image scale.
**Suggestion**: Make the random pairs the primary result and report per-pair fractions with intervals.
**Severity**: Minor
**Confidence**: 4 — core expertise: basin-estimation protocols

## Arithmetic Receipts

no_recomputable_statistics: Checked Tables 4, 9 to 17 and Section 7; the paper reports seed means with population SDs, slopes with HC3 standard errors and t-intervals, and exact-flow probabilities, but no test statistic with df and p, no integer-scale mean, and no df-based N claim, so none of the four bounded procedures applies; the Table 11 t-intervals were checked by hand in the Review Body.
