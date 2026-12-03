contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "unverified floating-point results presented with appropriate caveats, or reductions justified only heuristically"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Overstatement or ambiguity in wording of claims"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 1 (methodology). Applied mathematician in nonlinear dynamical systems and ODE theory (non-autonomous and singularly perturbed flows, blow-up and fast-slow coordinates, Lyapunov-Perron constructions, Caratheodory solution theory), with secondary expertise in stiff numerical integration. For this theory paper, "methodology" means the logic and rigour of the proofs and the soundness of the computational verification. I do not judge ML relevance, modelling fidelity to deployed samplers, or related-work completeness.

### Overall Recommendation
Seat view (non-binding; the synthesizer decides): minor revision. The mathematics is in good shape; the issues are about how far the numerical evidence and some wording reach.

### Confidence Score
4. The proofs sit within my core expertise and I checked them line by line. Confidence is below 5 only because I did not rerun the CIFAR-10 or the learned-network pipelines. I did independently recompute the one-dimensional basin probabilities.

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
No venue criteria were bound (`criteria_binding_unavailable`). The judgements below are made against the sprint-contract dimensions only.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D1 methodology_rigor | sprint contract D1 | PARTLY_MEETS | Appendix C.3-C.8; Appendix F.2; Tables 7, 14, 15 | The proofs hold up at every invocation I checked. The numerics outside the 1-D case rely on proxies or reductions that carry no error bounds, and the main text describes them more strongly than the appendix does. | I did not rerun the CIFAR-10 code or the trained networks | yes: drives the warn |
| D3 argumentative_coherence | sprint contract D3 | PARTLY_MEETS | Section 1; Section 5.4; Section 7; Table 6 | The theorem statements match their proofs. Several summary sentences reach further than those statements. | none identified | yes: drives the warn |

### Summary Assessment
The paper studies whether exact conditional flow-matching fields, under label noise, mixtures, guidance schedules and compositions, end on the training atoms. Its central results are (i) atomic endpoints almost surely for positive mixtures and for any two-field combination, including bounded-variation guidance schedules (Thms 5.1-5.2); (ii) a sharp threshold wc = 1/sinh^2 B above which a three-field conjunction gives a two-atom midpoint positive probability (Thm 5.3); and (iii) a spectral criterion in any dimension (Thm 5.4), plus a sign rule at two-atom ties (Prop. 5.5).

I checked the shared template (Lemmas C.2-C.4) and the proofs of Theorems 5.1-5.4 and Proposition 5.5 in detail. I found no gap between a theorem as stated and its proof. Specific checks:
- The volume argument is valid for Caratheodory fields with measurable time dependence.
- The "on average over unit intervals" variants in Thm 5.1 Step 6 and Thm 5.2 Step 4 are handled correctly.
- In the Lyapunov-Perron step the contraction constant is uniform, because the kernel absorbs the growing β.
- Decaying solutions are shown to be fixed points.
- The nonhyperbolic case w = wc of Theorem 5.3 is settled by a cubic lower barrier.

My independent recomputation of the Theorem 5.3 basin probabilities reproduces Table 15.

The weaknesses are all Minor:
- Outside one dimension, the numerical evidence uses heuristic classifiers (|ξ| < 5 at a finite fast time; a two-atom handoff at posterior mass 1 - 10^-12) with no error bounds.
- Two of the predicted sink cases give 0/2048 sources, so they confirm nothing.
- The main text summarises these computations as using "stopping rules from the proofs" and as agreeing "with every theorem".
- The "exactly when" wording is carried beyond the setting where the w = wc case is proved.
None of this affects a proved statement.

### S1: A correct, reusable two-step template that covers Caratheodory dynamics
Lemma C.2 turns finite kinetic energy plus a limit-point condition on m̄ into convergence to the finite candidate set. Its proof is the standard ω-limit argument: the set is connected, the candidates are finite, and kinetic energy is bounded below away from them. It is correct, and Step 2 uses the hypothesis on limit points exactly as needed. Lemma C.3 is the Liouville/Fatou argument. Its chain of steps is valid for fields that are C^1 in x and measurable in t: the flow maps are C^1 diffeomorphisms (via Sontag), the images of a ball stay in a fixed ball, and Fatou gives Leb(E) = 0. Lemma C.4 handles bounded-variation coefficients by integration by parts against a continuous, locally absolutely continuous h_k, with no jump term, and that step is correct.
**Evidence Anchor**: text: Appendix C.3 "All intervention proofs follow the same two steps"

### S2: The threshold of Theorem 5.3 is sharp, and the nonhyperbolic case is proved
Part (a) traps an open interval with a moving barrier b(t) = κε^2/t; I re-derived the identity v - b' = (1/ε)[-γ + κ(ε^2/t + ε^3/t^2)]. Part (b) covers w ≤ wc, including w = wc, through the lower bound Fw(ζ) ≥ κ min{ζ^3, 1} and the barrier b0 = (κβ^3)^(-1/2). So "only the initial point 0 converges to 0" holds at equality, and the one-dimensional biconditional is a theorem rather than a numerical observation.
**Evidence Anchor**: equation: Appendix C.6, proof of Theorem 5.3, Step 7 (Fw ≥ κ min{ζ^3, 1})

### S3: The blow-up and Lyapunov-Perron construction of Theorem 5.4 is uniform where it needs to be
The kernel bounds ∫ e^{-λ0∫β} β ds ≤ 1/λ0 absorb the growing factor β(τ). So a C^1-smallness of R and E that is not uniform in time still yields a contraction constant independent of the start time T'. Step 2 shows the η-derivatives of the off-tie weights are O(β e^{-cβ}), and multiplying by β in the y-equation is harmless. Decaying solutions are shown to be fixed points by sending the terminal time to infinity in the unstable component. Part (c) rules out escape of the profile through a potential Ψ with ∇Ψ = G that grows linearly, against ξ = o(β), so the classification is complete under the stated face and hyperbolicity hypotheses.
**Evidence Anchor**: text: Appendix C.7, proof of Theorem 5.4, Step 4 "Every decaying solution is a fixed point"

### S4: Numerical self-scrutiny in one dimension is unusually careful and reproduces
The authors give fixed-step RK4 a positive control. They show that its apparent success there is a rounding artefact: the logits stop resolving x1 near 1e-17, and the scheme is beyond its stability bound by a factor of about 27. They then compute the reported 1-D basins with Radau, stopping rules that are forward invariant by the proof, and bisection. I reimplemented Algorithm 1 independently (Radau, rtol 1e-11, the proof's trapping and escape rules, bisection). For B = 1 I obtained P0 = 0.0504, 0.4059 and 0.9915 at w/wc = 1.1, 2 and 10, against 0.050, 0.406 and 0.991 in Table 15.
**Evidence Anchor**: text: Appendix F.2, positive control "This agreement is a rounding effect."

### S5: Formal and rigorous content are kept apart
The near-threshold law P0 ≈ sqrt(2/π)(w/wc - 1)/cosh B is explicitly labelled formal. Its agreement with the computations is presented as numerical, not as proof. Theorem 5.4(d) is stated as a sufficient threshold, and Remark C.6 is presented as an argument with its exceptional families named.
**Evidence Anchor**: text: Appendix C.6 "so this is a formal asymptotic law, not a theorem"

### W1: The spectral-configuration checks use an uncertified proxy, and two predicted sinks are uninformative
**Problem**: The Theorem 5.4 checks classify a source as "at z" when |ξ| < 5 at fast time 10^4. They integrate with a non-stiff adaptive Runge-Kutta method and have no forward-invariant stopping rule like the 1-D one. For the 8-D simplex at 1.1 wc and 2 wc, where Theorem 5.4(a) predicts a sink with positive probability, 0 of 2048 sources are classified at z. Those two rows cannot separate "small positive basin" from "no basin", yet the main text says the classification "agrees in four configurations up to d = 8".
**Evidence Anchor**: table: Table 14 (Appendix F.2), simplex rows at w = 1.1 wc and 2 wc
**Why it matters**: The positive-measure half of Theorem 5.4 is then confirmed numerically only in d = 2 and in one d = 8 cell per configuration. The text counts the uninformative cells as agreement.
**Suggestion**: For hyperbolic sinks, build a certified trapping test from the Step 4 constants: a ball around ξ⋆ that is forward invariant once |R| and |DR| are below the stated δ. Alternatively, raise the sample size for the simplex until the predicted basin is resolved. In either case, say that the simplex rows at 1.1 and 2 wc do not test the theorem.
**Severity**: Minor
**Confidence**: 4 — core expertise: numerical verification of invariant-manifold dynamics

### W2: The CIFAR-10 two-atom handoff has no error bound, and two classification shortcuts are not justified
**Problem**: Once every posterior gives the pair mass above 1 - 10^-12, the CIFAR-10 basins replace the 2000-atom field with the two-atom field. In the profile equation the neglected term is β times the off-pair mass. The paper gives no bound showing that its integrated effect cannot move a source across the basin boundary, although Step 3 of the proof of Theorem 5.4 supplies the O(e^{-cβ}) decay needed for one. Two more shortcuts are unproved for the full field:
- Sources whose posteriors concentrate on one atom first keep that atom assignment.
- Below threshold, the reduced model assigns every nonzero projection to an atom "by Theorem 5.3(b)", a theorem about the two-atom field, not the full one.
**Evidence Anchor**: text: Appendix F.2, "Guided label averaging on CIFAR-10", "we approximate the remaining field by the two-atom field"
**Why it matters**: The d = 3072 numbers (0.224 and 0.050 at 2 wc) are the paper's only high-dimensional exact-field evidence for the blend. They are floating-point, not interval-verified, and they depend on this reduction. The tolerance sweeps (10^-9, 10^-14 on subsets) help, but they are not a bound.
**Suggestion**: Derive an explicit bound from (28) for how much the off-pair remainder can shift ζ after the handoff, and check it per source. Alternatively, report how many sources lie within that shift of the computed basin boundary. Present the single-atom retention rule as a heuristic, or justify it by a forward-invariance argument.
**Severity**: Minor
**Confidence**: 4 — core expertise: perturbation of fast-slow reductions

### W3: The "exactly when" biconditional is stated beyond the setting where the boundary case is proved
**Problem**: The biconditional is proved in two places:
- Theorem 5.3, for a training set of two atoms on the line. The d > 1 two-atom case reduces to it exactly, through the ν-projection used in Example A.1, but the paper does not say so.
- Proposition 5.5(c), which proves only that a profile with F' < 0 exists exactly when w > wc.
For a two-atom tie inside a larger dataset, Theorems 5.4(a) and 5.4(c) give positive probability above wc and zero below it. At w = wc the profile is nonhyperbolic and nothing is proved, as Appendix F.2 concedes for CIFAR-10. Table 6, however, lists the conjunction at a general tie as "yes, exactly when w > wc".
**Evidence Anchor**: text: Appendix A.3, Table 6, Conjunction row "yes, exactly when w > wc (13)"
**Why it matters**: My card asks specifically whether the "exactly above wc" and "exactly when" statements match what is proved. They do in Theorem 5.3. They do not at the boundary value for general ties.
**Suggestion**: Restrict "exactly when" to N = 2 and state the dimension reduction. Elsewhere write "positive probability for w > wc, probability zero for w < wc; w = wc open", or extend the cubic barrier of Step 7 using the off-tie decay bound of Step 3.
**Severity**: Minor
**Confidence**: 5 — core expertise: bifurcation at nonhyperbolic equilibria

### W4: The main text overstates how the reported blend basins were computed
**Problem**: Section 1 says the blend basins "were computed with stiff integrators and stopping rules from the proofs". Only the one-dimensional basins (Algorithm 1) use proof-derived stopping rules. The other computations use:
- an explicit adaptive Runge-Kutta method with the |ξ| < 5 proxy (spectral configurations);
- Bogacki-Shampine with a two-atom handoff (CIFAR-10);
- ROS2 with an occupancy radius of 0.05 at ε = 10^-5 (learned composites).
Section 7 similarly says exact-field computations "agree with every theorem".
**Evidence Anchor**: text: Section 1, "What this means in practice", "its blend basins were computed with stiff integrators and"
**Why it matters**: A reader of the main text alone, which this venue does not require reviewers to go beyond, gets a stronger picture of how certified the evidence is than Appendix F.2 supports.
**Suggestion**: Name which computations use proof-derived stopping rules and which use finite-time proxies, and drop "every" from the agreement claim or qualify it as in W1.
**Severity**: Minor
**Confidence**: 5 — direct comparison of the main text with Appendix F.2

### W5: Genericity of hyperbolicity is claimed in the priors, but the thresholds are exactly where hyperbolicity fails along the guidance parameter
**Problem**: Remark C.6 shows, by parametric transversality, that for fixed coefficients almost every prior gives only hyperbolic profiles. The argument is sound (G is a submersion in the log-ratio block of any prior with c_k ≠ 0). But the natural parameter in the paper is the guidance strength w. Along a one-parameter path in w, nonhyperbolic profiles occur generically at isolated bifurcation values, and every threshold the paper studies (wc, 1.368 wc, 1.407 wc) is such a value. Section 5.4 states the genericity sentence without that caveat.
**Evidence Anchor**: text: Section 5.4 "Nonhyperbolic profiles are non-generic in the priors"
**Why it matters**: It suggests that the unclassified case is negligible. In fact it is exactly the transition of interest whenever the exact threshold is sought outside Theorem 5.3, which is why Theorem 5.4(d) can only give a sufficient threshold.
**Suggestion**: Add one sentence noting that, along a family in w, nonhyperbolic profiles occur at the threshold values themselves, and that only Theorem 5.3 resolves the critical case.
**Severity**: Minor
**Confidence**: 4 — core expertise: genericity and transversality in parametrised flows

### W6: The learned-network evidence is thin and partly incomplete
**Problem**: The learned-composition results use three to five seeds. The learning rate was selected on one seed. Spread is reported as population standard deviation, with no interval. In d = 8 and d = 32 only 10 of 27 planned runs finished, and several finished runs have trajectories leaving the unit ball by orders of magnitude. The CIFAR-10 label-noise slope rests on three training draws (a t-interval with 2 degrees of freedom), and at h = 6 it is undetermined.
**Evidence Anchor**: text: Appendix F.2 "Of the 27 planned runs, 10 finished"
**Why it matters**: These experiments are offered as negative checks, and the paper reads them that way. Still, the conclusion that "standard velocity networks miss the blend at every guidance strength" in higher dimension rests on runs whose solver did not finish or whose trajectories diverged.
**Suggestion**: Report the unfinished runs and the solver failures in the main-text table caption. Use an interval (for example a bootstrap over seeds) rather than a population SD. Either complete the d = 8 and d = 32 grid or drop the higher-dimension claim to an anecdote.
**Severity**: Minor
**Confidence**: 3 — adjacent field: applying general experimental-reporting standards to ML training runs

### W7: The main text does not convey the proof mechanisms of the two key theorems
**Problem**: Every proof is in the appendix. The main text gives the two-step template in one paragraph and one sentence on the slope Fw'(0), but no sketch of the moving-barrier argument (Theorem 5.3) or the blow-up and Lyapunov-Perron argument (Theorem 5.4). Both are where the paper departs from the template and where a reader would most want to check soundness.
**Evidence Anchor**: absence: main text Sections 4-5 — expected a short proof sketch of the barrier argument of Theorem 5.3 and the Lyapunov-Perron graph of Theorem 5.4; checked Sections 4-5, the template paragraph after equation (8), and Section 7
**Why it matters**: Under the venue's convention that appendices are optional, the main text alone does not let a reviewer assess the soundness of the headline theorems.
**Suggestion**: Add three or four sentences after Theorems 5.3 and 5.4 summarising the barrier and the graph construction. Appendix Figure 4 could serve here.
**Severity**: Minor
**Confidence**: 4 — core expertise: exposition of dynamical-systems proofs

### Detailed Comments

#### Research Questions & Hypotheses
The question (which interventions on the exact field change the endpoint support) is precise. The standing assumption of positive priors on a common finite support is stated up front, and the authors repeat where it is essential (eq. (11), hard conditioning).

#### Research Design (proof architecture)
- The template is well chosen. Table 5 makes clear which step each theorem verifies and how.
- Theorem 5.1, Step 6: the good-times argument correctly gets lim inf Θ > 0 on average. Chebyshev's inequality bounds the bad times by 16 r0^-2 ∫|ẋ|^2, and β(n-1) grows exponentially.
- Theorem 5.2(c), Steps 2-4: the identity Θ = r^2 - |mw|^2 + w(1+w)|mc - mu|^2 + (1+w)e_pc - w e_pu is correct. Together with the mean-square smallness of mw on unit intervals and the bounded growth factor Cβ, it gives (23). The sign w ≥ 0 enters exactly through the third term, as claimed.
- Lemma C.4: making the coefficients right-continuous does not change the Caratheodory solution or the variation. With h_k continuous, the Stieltjes integration by parts has no jump term.
- Theorem 5.2(b): the Gibbs bound 2t u·(ai - m) ≤ 2ε^2 log N and the integration giving (25) are correct.
- Proposition 5.5: the quadratic q(x) = (x - m-)(x - m+) argument in (a) and the sign argument in (b) are correct, and (c) follows from the closed form (21).

#### Data Collection / Numerical Protocols
- Fixed-step RK4 is correctly demoted to a consistency check for arms without an attracting tie. The admission that RK4's agreement in the positive control is a rounding artefact is to the authors' credit.
- The 1-D basin probabilities are trustworthy at the reported precision (S4). The spectral, CIFAR-10 and learned-composite numbers rest on finite-time proxies (W1, W2, W4).

#### Analysis Methods
Descriptive statistics only. Table 11 uses HC3 standard errors and a t-interval over three draws, which is very few (W6). No hypothesis tests are run, and the paper says so (Table 12 caption).

#### Results Presentation
Table 15 states clearly that its entries are floating-point and not interval-verified, which is good practice. The main-text summary in Section 7 should carry the same caveats (W4).

#### Reproducibility
Every number is mapped to a named script and a results directory, and the seeds are stated. The algorithms for the stopping rules and the candidate classification are given in pseudocode. My recomputation of Table 15 (B = 1) needed nothing beyond Appendix F.2 and Algorithm 1.

#### Methodological Fallacies Detected
- No circularity between remarks and theorems.
- The one risk is the "agreement" framing: a check that cannot fail, either because RK4 cannot detect attracting ties or because a sink row gives 0/2048, is counted as agreement. The paper partly flags this for RK4 but not for the simplex rows.

### Questions for Authors
1. In Step 2 of the proof of Theorem 5.4, "derivatives uniformly Lipschitz" is asserted on K × {|η| ≤ r}. Please confirm the second-derivative bound O(β^2 e^{-cβ}) also covers the mixed (ξ, η) derivatives, which Step 4 needs for the cutoff.
2. Can the cubic barrier of Theorem 5.3(b) be carried over to a two-atom tie in a larger dataset, using the off-tie decay of Step 3, to settle w = wc there?
3. For the CIFAR-10 runs, how many sources at handoff lie within the largest shift that the neglected off-pair remainder could cause?

### Minor Issues
- Theorem 5.3 is stated for d = k = 1. Add a sentence that any two-atom dataset in R^d reduces to it, as Example A.1 shows for the uncomposed field.
- Section 5.4's statement that the face condition "covers all our configurations" could point directly to the |S| = 2 and relative-interior cases of Remark C.6.

## Arithmetic Receipts

no_recomputable_statistics: The manuscript reports no test statistic with a p-value, no df-and-N pair, and no mean of integer-scale item data. I checked Tables 2, 7, 10-17 and Sections 7 and A.4. Its numbers are basin probabilities, occupancy fractions with population SDs over seeds, regression slopes with HC3 standard errors and t-intervals but no reported test statistic, and ODE-derived constants. None of these falls under p_from_test_statistic, grim, grimmer or n_from_df. The 1-D basin probabilities were instead recomputed by independent integration (Review Body S4).
