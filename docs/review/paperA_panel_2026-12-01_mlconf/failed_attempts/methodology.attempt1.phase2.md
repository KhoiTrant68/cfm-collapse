contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "experiments that are adequately designed but under-report settings, seeds, or uncertainty"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Overstated wording in summaries or conclusions relative to what was proved or run"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewer role: Peer Reviewer 1 (Methodology). Identity: applied mathematician in ODE dynamics and measure transport (basins of attraction, Lyapunov–Perron and invariant-manifold arguments, almost-sure statements for flows with singular drift; numerical continuation and basin estimation). Review focus: soundness of Theorems 4.2, 5.1, 5.3, 5.4, 5.5 and Proposition 5.6 under their stated hypotheses; whether the numerics test those theorems; whether the learned-network experiments are controlled and scoped to what was run. Overall confidence 4 (core expertise for the dynamics; adjacent for ML-practice significance, which I do not weigh).

### Summary assessment

The paper asks which interventions on the exact conditional flow-matching field for a finite training set can move the endpoint law off the training atoms. With strictly positive priors on a common support it proves that positive field mixtures, every fixed affine combination of two fields, and bounded nonnegative guidance schedules of bounded variation end on an atom from Lebesgue-almost every initial point, and that a signed three-field combination (the conjunction of compositional generation) sends positive mass to a two-atom midpoint exactly above an explicit threshold wc = 1/sinh^2 B; a spectral criterion on the signed tilted covariance Γ classifies hyperbolic profiles in any dimension, and a sign rule says a two-atom blend needs a subtracted intermediate field.

I checked the shared template (Lemma B.2 kinetic energy, Lemma B.3 Liouville volume expansion), the proofs of Theorem 5.1(a)–(c), the guidance case of Theorem 5.3(c) and its reduction for general p, q, the barrier computations of Theorem 5.4(a)–(c), the Lyapunov–Perron graph construction and profile-potential argument of Theorem 5.5(a)–(c), Proposition 5.6 and Proposition 6.1. I found no error. The t → 1 singularity is handled cleanly by the logarithmic time and the blow-up coordinate ξ = βP_L(x − tz); the off-tie remainders are controlled by explicit O(e^{−cβ}) bounds; the trace test is correctly identified as weaker than the eigenvalue test (saddles with negative trace). The exact-field numerics are unusually disciplined: stiff integration with forward-invariant stopping rules taken from the proofs, bisection on an interval basin, and a positive control showing that fixed-step RK4 detects an attracting tie only through a rounding artefact.

The weaknesses are of scope and of the learned-network evidence, not of the mathematics. The positive-prior/common-support hypothesis excludes the hard class-label guidance that practitioners actually run; the almost-sure statements are limit statements whose finite-cutoff and degenerate-source behaviour is not quantified; and the learned-network experiments (especially d = 8 and d = 32, where 10 of 27 runs finished and several diverged) support narrower conclusions than the abstract states. From this seat I would recommend major revision, mainly to rescope claims and to either complete or drop the high-dimensional learned runs.

On the conference cut: Theorems 5.1, 5.3, 5.4 and 5.5, Proposition 5.6, the template statement, Figure 4(b) and Table 5 must stay in a 9-page main text; the learned-network section can be compressed to the d ≤ 2 ablation (Table 4) with the d = 8/32 runs moved to an appendix and removed from the abstract. The paper stands after that cut because its core contribution is the theory.

### S1: A single two-step template that correctly handles the singular drift
The finite-kinetic-energy step (Lemma B.2) and the Liouville volume step (Lemma B.3) cover all positive results, and each intervention only changes how the energy and the divergence βΘ − d are controlled. The averaged-over-unit-intervals lower bound on Θ (Theorem 5.1 Step 6; Theorem 5.3(c) Steps 3–4) is exactly what is needed when the posterior is not uniformly spread near an off-support limit. I verified these steps line by line.
**Evidence Anchor**: `text: Appendix B.3 "All intervention proofs follow the same two steps"`

### S2: A sharp threshold proved in both directions, including the critical case
Theorem 5.4 gives an open basin for w > wc via the moving barrier |x| < κε^2/t, and for w ≤ wc a cubic lower bound F_w(ζ) ≥ κ min{ζ^3, 1} with a lower barrier, so the nonhyperbolic case w = wc is settled rather than excluded. Part (c) gives persistence by the implicit function theorem. The barrier derivative computations check out.
**Evidence Anchor**: `equation: Eq. (15)–(17), Theorem 5.4(a)–(c), Appendix B.6`

### S3: A correct Lyapunov–Perron argument with the right spectral object
Theorem 5.5 reduces the fast–slow system to dξ/dτ̃ = G(ξ) + R with slow normal decay, and builds a Lipschitz graph of codimension n+ for the profile basin; part (c) excludes escape of ξ to infinity through the potential Ψ and the proper-face condition. Using eigenvalues of Γ instead of tr Γ is necessary, and the rectangle/box saddles with negative trace demonstrate why.
**Evidence Anchor**: `equation: Eq. (27)–(30), Appendix B.7`

### S4: Basin numerics designed around stiffness, with a positive control
The authors show that fixed-step log-time RK4 cannot see an attracting tie (rounding in the logit coding; ejection in the blow-up coding; failure under translation) and therefore compute every reported basin with Radau plus forward-invariant stopping rules from the proof, bisection on the interval basin, and Brent root refinement. This is the right protocol and the negative control is well chosen.
**Evidence Anchor**: `text: Appendix E.2 "The stress test cannot see an attracting tie."`

### S5: Formal versus proved results kept separate
The near-threshold law P0 ≈ sqrt(2/π)(w/wc − 1)/cosh B is labelled formal, and the numerics are presented as agreement, not proof; similar care appears throughout Section 8.
**Evidence Anchor**: `text: Appendix B.6 "We have not bounded the neglected terms, so this is a formal asymptotic law, not a theorem."`

### S6: The d = 3072 exact-field computation is validated by independent checks
The CIFAR-10 pair computation hands off from the full 2000-atom field to the two-atom reduction only once the pair carries posterior mass above 1 − 10^−12 (justified by the O(e^{−cβ}) off-tie bound of Theorem 5.5 Step 2), and the forward classifier is checked by backward integration and by tolerance and handoff sweeps.
**Evidence Anchor**: `text: Appendix E.2 "independent backward integration from an inner trapping wall and an outer escape root"`

### S7: Reproducibility affordances
Every figure and table is mapped to a named script, with seeds, tolerances, step counts, source counts and artifact directories stated.
**Evidence Anchor**: `text: Reproducibility statement "All numbers are produced by code in the supplementary material"`

### W1: The common-support positive-prior hypothesis excludes standard class-label guidance
**Problem**: Theorems 5.1, 5.3(a),(c), 5.5 and Proposition 5.6 require every combined prior to lie in P_N^+ (strictly positive on the same finite support), and the hard-conditioning results require identifying labels (Assumption 1(iii)). Classifier-free guidance with class labels at h = 0, where many images share a label, combines a conditional prior supported on the class with an unconditional prior on all atoms: different supports, neither positive-common nor identifying. That case is covered by no theorem here, yet Table 1's "Guidance w ≥ 0" row and the practice bullets read as if guidance generally keeps the atoms. The paper itself shows (Eq. 12) that support mismatch is exactly where blends appear for two fields at h = 0, so the hypothesis is not cosmetic. Lemma B.1(c), used in every convergence step, needs the prior of the nearest atom to be positive.
**Evidence Anchor**: `text: Section 8 "The positive-bandwidth results need strictly positive priors on a common support."`
**Why it matters**: The most deployed configuration falls outside the theorems, and a conference reader will take the guidance row as covering it.
**Suggestion**: Either prove the nested-support case (conditional support contained in the unconditional one; a short argument at ties between a class atom and a non-class atom suggests the guided mean points away from the tie, and the restricted problem inside a class is again positive-prior), or state in Table 1, the abstract and Section 1 that class-label guidance at h = 0 is not covered.
**Severity**: Major
**Confidence**: 4 — core expertise: hypotheses of convergence theorems for gradient-like flows

### W2: The d = 8 and d = 32 learned-network result is incomplete but stated in the abstract
**Problem**: The abstract states that in d = 8 and d = 32 none of the networks reaches the blend. Appendix E.2 reports that 10 of 27 planned runs finished, all d = 128 runs ran out of memory, some trajectories in four of the finished runs leave the unit ball by orders of magnitude, no network had the tie-centred input, and Table 17 covers 2–3 seeds per row. With diverging trajectories and unfinished solves, a zero midpoint occupancy cannot be distinguished from training or solver failure.
**Evidence Anchor**: `text: Abstract "in d = 8 and d = 32 none of our networks does." and Appendix E.2 "some trajectories leave the unit ball by orders of magnitude"`
**Why it matters**: An abstract-level claim rests on a run set that Section 7 itself calls a negative check only.
**Suggestion**: Remove the d = 8/32 sentence from the abstract and contributions, or complete the grid (all seeds, the tie-centred-input network as positive control, solver completion), report per-seed diagnostics (held-out loss near t = 1, field error in the boundary layer), and exclude or flag diverged runs.
**Severity**: Major
**Confidence**: 4 — core expertise: numerical basin estimation; adjacent: network training

### W3: Controls for the d ≤ 2 learned experiments are too narrow for the general claim
**Problem**: The statement that standard velocity networks miss the blends rests on one MLP (width 128, depth 4), one training length, a learning rate chosen on one seed at 5 × 10^4 steps, and evaluation at ε = 10^−5 only, with occupancy changing between ε = 10^−3 and 10^−5. Numerical precision of training and integration is not stated (only the label-average network is said to keep a float32 time embedding), although the critical layer at the tie has width O(ε^2). There is no capacity, training-length or float64 control, so "miss" may reflect this architecture and budget rather than standard velocity parametrisations.
**Evidence Anchor**: `text: Appendix E.2 "Every network is an MLP of width 128 and depth 4" and Abstract "standard velocity networks miss these blends"`
**Why it matters**: It bounds how far Contribution 4 generalises; the positive result needs an oracle input centred at the known tie.
**Suggestion**: State dtype; add at least one width or depth sweep and one longer-training or float64 control for the velocity network; report occupancy at several ε; and word the abstract as "our MLP velocity networks".
**Severity**: Minor
**Confidence**: 3 — adjacent field: training protocols for flow-matching networks

### W4: Almost-sure statements leave degenerate and low-temperature sources and finite cutoffs unquantified
**Problem**: All atomicity results are limits t ↑ 1 from Lebesgue-almost every initial point. The exceptional set can be a hyperplane through the source mean (Example 5.2), and in Theorem 5.4(b) the source x0 = 0 reaches the midpoint. Samplers that use reduced-temperature or zero-temperature sources (x0 scaled towards 0), symmetric or antithetic source batches, or a finite cutoff put mass on or near these sets, which the theorems do not exclude. Section 8 notes that no bound uniform in h is given for the finite-cutoff mass near a tie, and Figure 9(b) shows sources still at the tie at gap 10^−6 for h = 0.05.
**Evidence Anchor**: `text: Section 5.1 "The hyperplane passes through the source mean, not through the midpoint"`
**Why it matters**: For the auditor use case, what matters is the mass within δ of an off-support candidate at the sampler's cutoff and temperature.
**Suggestion**: State that the results need an absolutely continuous source and exclude degenerate or zero-temperature sampling. Add a quantitative bound (even for the two-atom case) on the source-measure of {endpoint at cutoff ε within δ of a tie}, as a function of ε, h and source scale.
**Severity**: Minor
**Confidence**: 4 — core expertise: exceptional sets of almost-sure convergence statements

### W5: Genericity of hyperbolicity does not cover the symmetric recipes actually used
**Problem**: Remark B.6 proves hyperbolicity for Lebesgue-almost every prior when one prior varies freely, but notes that symmetric or linked families can lie in the exceptional set. The practical conjunction recipes (equal-confidence conditions, uniform unconditional prior, regular simplex) are such families. Theorem 5.5(c)'s "exactly when" is therefore silent on structured nonhyperbolic configurations, and the CIFAR-10 runs skip w = wc.
**Evidence Anchor**: `text: Remark B.6 "A prescribed family of symmetric or otherwise linked priors can be contained in an exceptional parameter set."`
**Why it matters**: Genericity over the simplex is weaker than the main-text wording "non-generic in the priors" suggests for the recipes studied.
**Suggestion**: Restate genericity relative to the parameter family used (e.g. in (B, w) for the symmetric conjunction, where nonhyperbolicity occurs only at w = wc), and list the nonhyperbolic set for the simplex family.
**Severity**: Minor
**Confidence**: 4 — core expertise: transversality and hyperbolicity

### W6: Theorem 5.3(c) appears to under-claim for schedules that are negative early
**Problem**: Theorem 5.3(c) requires w(t) ∈ [0, w̄] on all of [0, 1), and Section 8 lists sign-changing schedules as not covered. In the proof the sign w ≥ 0 enters only through the late-time Θ lower bound, and the early flow is a C^1 diffeomorphism for any bounded measurable schedule, so schedules that are negative or withheld early and nonnegative on [t1, 1) (the Jain et al. 2025 recipe cited in Section 1) seem to be covered by the same argument.
**Evidence Anchor**: `equation: Theorem 5.3(c), schedule hypothesis w : [0, 1) → [0, w̄], Appendix B.5`
**Why it matters**: A one-line extension would cover a recipe the introduction motivates.
**Suggestion**: Check and, if correct, weaken the hypothesis to w bounded, measurable, of bounded variation on [t0, 1) and nonnegative on [t1, 1).
**Severity**: Minor
**Confidence**: 3 — proof read once; extension not written out

### W7: Spectral numerics count two sink cases with zero observed mass as agreement
**Problem**: The simplex at 1.1 wc and 2 wc is a sink, where Theorem 5.5(a) predicts positive probability, but 0 of 2048 sources end at z. Pr(X1 = z) is estimated by |ξ| < 5 at τ̃ = 10^4, a finite-time proxy, without the certified trapping test used for CIFAR-10.
**Evidence Anchor**: `table: Table 14, simplex rows at 1.1 wc and 2 wc`
**Why it matters**: "Agrees in all four configurations" overstates what a zero count can confirm.
**Suggestion**: Use importance sampling near the profile or a barrier-based certificate (as in the CIFAR handoff) to estimate the small basin, or report these as not resolved.
**Severity**: Minor
**Confidence**: 4 — core expertise: basin estimation

### W8: Statistical reporting of learned runs is thin
**Problem**: Learned results use 3–5 seeds, report population standard deviations, and summarise bimodal seed outcomes (e.g. 0.083 ± 0.166) by mean ± SD; no intervals are given and the learning rate was tuned on one seed.
**Evidence Anchor**: `table: Table 16, mean ± population standard deviation over seeds`
**Why it matters**: Conclusions such as "in most seeds" need per-seed counts with binomial intervals per source set.
**Suggestion**: Report per-seed occupancies with Wilson intervals over the 2048 sources and the number of seeds that match the exact value within a stated tolerance.
**Severity**: Minor
**Confidence**: 4 — core expertise: Monte Carlo reporting

### W9: The theorem's object and the empirical metric differ
**Problem**: Proposition 6.1(a) shows that any network with integrable Lipschitz bounds has an atomless endpoint law, so no regular network can "reproduce" an atom; the experiments instead measure δ-occupancy (δ = 0.05) at ε = 10^−5, and the CIFAR off-support criterion uses a 1/3 distance ratio. Sensitivity to δ (0.02, 0.1) is only in the artifacts.
**Evidence Anchor**: `text: Appendix E.2 "Occupancy is the fraction of sources within"`
**Why it matters**: The link between "atom of the exact law" and "occupancy of a learned law" is a modelling choice that should be explicit.
**Suggestion**: Define reproducing a blend as δ-occupancy matching the exact basin mass, and report results at all three δ in the main tables.
**Severity**: Minor
**Confidence**: 4 — core expertise: measure-level statements

### W10: The image-scale label-noise departure is not separated from under-training
**Problem**: The CIFAR-10 slope 0.32–0.43 against 1 comes from one configuration trained for 60000 iterations; a variance floor from learning error compresses log–log slopes, and no training-length control is reported.
**Evidence Anchor**: `text: Appendix E.1 "A DDPM U-Net with 35.75M parameters is trained for 60000 iterations on CIFAR-10 inpainting"`
**Why it matters**: The paper says it does not identify the cause, but the result is used in the practice discussion.
**Suggestion**: Add one longer-training checkpoint or report the slope against training iterations.
**Severity**: Minor
**Confidence**: 3 — adjacent field: image-scale diffusion training

### Detailed comments

Theory. The hypotheses are stated where they are used, and the proof roadmap (Table 7) is accurate. I found no hidden regularity gap: Carathéodory well-posedness for BV schedules is handled through Sontag's framework, Liouville's formula is invoked for absolutely continuous Jacobians, and Lemma B.3's Fatou argument needs only injectivity of the C^1 flow. Lemma B.1(c) is where positivity of priors enters every convergence proof, which is why W1 matters. In Theorem 5.5 Step 2 the term βε⟨P_L⊥ z, aj − ai⟩ grows like t/ε but is absorbed by choosing τ0 with ε|P_L⊥ z|D_A ≤ δmin/16; this is correct but worth a sentence in the sketch.

Numerics. The exact-field protocol is the strongest part of the empirical work. The fixed-step stress test (Table 13) is correctly demoted to a consistency check of cases the theorems already exclude.

Learned networks. Section 7 and Section 8 are candid; the main issue is that the abstract and contributions list do not carry the same caveats (W2, W3).

### Questions for Authors

1. Does the guidance result extend to a conditional prior whose support is a strict subset of the unconditional support (class-label CFG at h = 0)? If not, is there a counterexample?
2. Are the d ≤ 2 learned networks trained and integrated in float32 or float64? Does a float64 velocity network change Table 16?
3. For the symmetric two-atom case, can you bound the π0-mass of sources that are within δ of the midpoint at cutoff ε, as a function of h and of a source scale (temperature)?
4. Would the proof of Theorem 5.3(c) go through unchanged for schedules negative on [0, t1) and nonnegative on [t1, 1)?

### Minor issues

- Table 4 reports edge-midpoint exact mass 0.426 and 0.306 on the first 4096 sources, while Appendix E.2 gives 0.409 and 0.294 from 32768 sources; say these are different source samples.
- The main text says every random CIFAR-10 pair has a positive midpoint fraction at 2 wc; give per-pair counts for the twelve random pairs.

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 14, triangle row at 2 wc, column τ̃ = 10^4
reported_inputs: fraction 0.1396; 2048 sources; per-source binary outcome; 4 decimals
assumptions: the fraction is an unweighted mean of 2048 binary indicators as the caption states; round to nearest at the printed 4-decimal precision
derivation: 0.1396 × 2048 = 285.90; 285/2048 = 0.1391602 and 286/2048 = 0.1396484; 0.1396484 lies in [0.13955, 0.13965)
derived_value_or_range: 286/2048 = 0.1396484
comparison_rule: reachable iff some k/2048 with integer k lies in the rounding interval
status: consistent
rounding_interval: [0.13955, 0.13965)
nearest_achievable: 285/2048 = 0.1391602; 286/2048 = 0.1396484; 287/2048 = 0.1401367

### AR2
procedure_id: grim
evidence_anchor: table: Table 14, box row at w = 5, column τ̃ = 10^4
reported_inputs: fraction 0.0020; 512 sources; per-source binary outcome; 4 decimals
assumptions: the fraction is an unweighted mean of 512 binary indicators as the caption states; round to nearest at the printed 4-decimal precision
derivation: 0.0020 × 512 = 1.024; 1/512 = 0.0019531 lies in [0.00195, 0.00205)
derived_value_or_range: 1/512 = 0.0019531
comparison_rule: reachable iff some k/512 with integer k lies in the rounding interval
status: consistent
rounding_interval: [0.00195, 0.00205)
nearest_achievable: 0/512 = 0.0000000; 1/512 = 0.0019531; 2/512 = 0.0039063

### AR3
procedure_id: grim
evidence_anchor: text: Appendix E.2 "917 of 4096 pair–source combinations (0.224)"
reported_inputs: count 917; total 4096; fraction 0.224; 3 decimals
assumptions: the fraction is the count divided by the stated total; round to nearest at the printed 3-decimal precision
derivation: 917/4096 = 0.2238770, which lies in [0.2235, 0.2245)
derived_value_or_range: 917/4096 = 0.2238770
comparison_rule: the stated count over the stated total must lie in the rounding interval of the printed fraction
status: consistent
rounding_interval: [0.2235, 0.2245)
nearest_achievable: 916/4096 = 0.2236328; 917/4096 = 0.2238770; 918/4096 = 0.2241211

### AR4
procedure_id: grim
evidence_anchor: table: Table 14, simplex row at 5 wc, column τ̃ = 10^4
reported_inputs: fraction 0.0186; 2048 sources; per-source binary outcome; 4 decimals
assumptions: the fraction is an unweighted mean of 2048 binary indicators as the caption states; round to nearest at the printed 4-decimal precision
derivation: 0.0186 × 2048 = 38.09; 38/2048 = 0.0185547 lies in [0.01855, 0.01865)
derived_value_or_range: 38/2048 = 0.0185547
comparison_rule: reachable iff some k/2048 with integer k lies in the rounding interval
status: consistent
rounding_interval: [0.01855, 0.01865)
nearest_achievable: 37/2048 = 0.0180664; 38/2048 = 0.0185547; 39/2048 = 0.0190430
