contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "proofs are correct in substance but leave constant-ordering, unnamed constants, or step titles looser than the step proves"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "individual step titles, remarks or summary sentences claim somewhat more than is proved, or scope qualifiers are dropped in places, while the central thesis remains supported"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewer identity: Peer Reviewer 1 (methodology). Applied mathematician working on non-autonomous and stiff ODEs, stable and centre manifolds (Lyapunov–Perron), and measure theory for flows. My blind spot is the ML literature and practical significance, which I do not assess. No target-venue criteria were bound for this panel, so I make no venue-fit claim.

Summary assessment. This is a theory paper. Its evidence is the set of proofs in Appendices A–D, and the numerics of Section 7 and Appendix E support them. I checked the following proofs line by line:
- the shared template, Lemmas B.2 and B.3;
- Theorem 5.1(a)–(c), the energy W and the compactness argument for V on K_δ;
- the guidance case of Theorem 5.3, including the identity for Θ and the unit-interval estimate;
- the Gibbs bound for Theorem 5.3(b) and the schedule extension with γ below 2;
- Theorem 5.4(a)–(c), the barriers, the lower bound F_w ≥ κ min{ζ³, 1}, and the implicit-function step;
- the formal near-threshold law, where C = x0 cosh B / g gives P0 ≈ (2/π)^{1/2} g / cosh B;
- Theorem 5.5(a)–(d), the off-tie logits, the Lyapunov–Perron graph, the profile potential Ψ, and the simplex threshold. I re-derived 1.160 and 4.802 at B = 2, and the 1.368 and 1.407 multipliers.
- Proposition 5.6 and Proposition 6.1.

I found no error that changes a statement. The hypotheses of Theorems 5.1–5.5 are used where they are needed:
- strict positivity of the priors enters through Lemma B.1(b) and the vertex argument for V;
- w ≥ 0 enters through the sign of w(1+w)|m_c − m_u|²;
- hyperbolicity and the face condition enter through Steps 8–10 of B.7.

The weaknesses below concern the order in which constants are chosen in the Lyapunov–Perron step, constants that are left implicit, step claims slightly stronger than what the step proves, and a few places where the numerics or summary sentences claim more than they test. All are repairable without changing any theorem, so D1 and D3 score warn, not block.

On focus (3), the one-dimensional basin computations are adequate tests of Theorem 5.4. They use Radau, and the stopping rules of Algorithm 1 are proof-based and forward-invariant (I re-derived the ζ equation from the time τ). Other parts do not test the theorems with the same power:
- The fixed-step RK4 stress test has no power against an attracting tie, as the authors' own positive control shows.
- The bounded-profile readout |ξ| below 5 at fast time 10⁴ is not certified.
- The learned-network ROS2 runs are under-specified.
None of these affects a proved statement.

### S1: A single two-step proof template, applied consistently
The convergence step (finite kinetic energy, Lemma B.2) and the volume step (Liouville plus Fatou, Lemma B.3) are separated once and reused. Each intervention then differs only in how it controls the energy and Θ (Table 2, Table 7). This makes the hypothesis use auditable. The Θ identity in the guidance proof and the averaged log-partition energy in Theorem 5.1 are both correct as written.
**Evidence Anchor**: text: Appendix B.3 "All intervention proofs follow the same two steps"

### S2: Proof-based stopping rules for the one-dimensional basins
Algorithm 1 integrates ζ̇ = βF(ζ) + (1 + ε/t)ζ. I re-derived this from ẋ = F − x and ζ = tx/ε². The rules are forward-invariant because β increases and ε/t decreases along the flow. The escape rule is valid because F stays positive beyond its largest root and tends to 1. The basin probabilities of Table 15 are therefore computed with exit criteria justified by the proof rather than by ad hoc cut-offs.
**Evidence Anchor**: text: Appendix E.2, guided label averaging "checks two stopping rules, each forward invariant"

### S3: The authors disclose why a solver failed
The positive control shows that the logit-coded fixed-step RK4 appears to detect the tie only through floating-point symmetry (|x1| ≈ 10⁻¹⁷). In the blow-up coordinate the same RK4 ejects these trajectories. The authors report this instead of claiming detection.
**Evidence Anchor**: text: Appendix E.2, positive control "This agreement is a rounding"

### S4: The formal asymptotic law is labelled as formal
The near-threshold law is derived from a limiting Bernoulli equation. The paper states that the neglected terms are not bounded, and checks the law numerically against the proof-based computation.
**Evidence Anchor**: text: Appendix B.6 "so this is a formal asymptotic law, not a theorem"

### S5: The matrix threshold is correct and checkable
Theorem 5.5(d) reduces the sink condition to a congruence with D^{-1/2}. The closed forms check out: 1/sinh²B for two atoms and (1 − m²)/m² for the regular simplex. The printed values agree with my recomputation: wc = 1.160 for the triangle and 4.802 for the nine-vertex simplex at B = 2, and 0.7241, 0.0760, 0.0100 in Table 15.
**Evidence Anchor**: equation: Eq. (19), wc = λmax(D^{-1/2} C_av D^{-1/2}) and Appendix B.7 Step 4 of the proof of (d)

### S6: A short, complete proof of the two-atom sign rule
Proposition 5.6 rests on the identity F′ = 1 − Σ c_k m_k², the quadratic q(x) = (x − m₋)(x − m₊), and the case split of part (b). I verified each inequality, including the case c1 m1 above (c1 − 1) m1, which forces m1 below 0.
**Evidence Anchor**: equation: Eq. (22), F(ζ) = Σ c_k tanh(ζ + B(p_k)) and Appendix B.8 Steps 2–4

### W1: Loose order of constant choices in the Lyapunov–Perron step
**Problem**: In Step 4 of the proof of Theorem 5.5, the text says "Fix, in this order" δ (with κ = 4δ max{λ0⁻¹, 1} below 1/2), then ϱ = ϱ_δ, then T. Two later sentences then shrink δ again:
- "after shrinking δ it is a contraction";
- the fixed point is below ϱ/2 "for small data and small δ".

Shrinking δ after ϱ_δ and T_δ have been fixed in terms of δ would require choosing ϱ and T again. The constant C that sets the real smallness condition (Cκ below 1) is never named. That constant comes from |Dχ| of the cut-off and from the norm conventions. Step 5 also never states how this step's constants couple to Step 2: ϱ must not exceed the radius r of Step 2, the compact K must contain the ϱ-ball around ξ⋆, and T must be at least the τ0 of Step 2.

The argument is repairable, because C does not depend on δ, ϱ or T. But as written, the proof's own stated order does not support the contraction claim.
**Evidence Anchor**: text: Appendix B.7, proof of Theorem 5.5, Step 4 "after shrinking δ it is a contraction"
**Why it matters**: Theorem 5.5(a)–(b) is the paper's most general result. A Lyapunov–Perron argument for a fast–slow system with β(τ) → ∞ is exactly where a reader needs the dependency chain to be explicit.
**Suggestion**: Fix the cut-off χ first and name C₁ = 1 + 2 sup|Dχ|. Choose δ so that C₁ δ max{λ0⁻¹, 1} ≤ 1/4 and C₁ δ max{λ0⁻¹, 1} ≤ 1/8 (for the cut-off to be inactive). Then set ϱ = min{ϱ_δ, r, dist(ξ⋆, ∂K)} and T = max{T_δ, τ0(K), T with sup|f(0,0)| + |g(0,0)| ≤ δϱ}. State the size bound of the fixed point with explicit constants.
**Severity**: Minor
**Confidence**: 4 — core expertise: Lyapunov–Perron and invariant manifolds of non-autonomous systems

### W2: The Step 4 claim is stated for the ϱ-ball but proved for the ϱ/2-ball
**Problem**: The Claim of Step 4 asserts the graph property for "the states at time T′ in the ϱ-ball whose trajectories stay in it". The proof ends by saying it has proved the claim with ϱ/2 in place of ϱ, since the cut-off is the identity only on the ϱ/2-ball. Step 7 then invokes the ϱ-ball. A solution that stays in the ϱ-ball but leaves the ϱ/2-ball does not solve the cut-off system, so the step proves less than its title claims.
**Evidence Anchor**: text: Appendix B.7, proof of Theorem 5.5, Step 4 "This proves the claim with ϱ/2 in place of ϱ"
**Why it matters**: The result is correct after renaming, but this is the step-title overstatement that the Setup/Step/Conclusion structure is meant to prevent.
**Suggestion**: State the Claim for the ϱ/2-ball, or define the cut-off as the identity on the ϱ-ball, and make Step 7 refer to the same radius.
**Severity**: Minor
**Confidence**: 5 — direct reading of the proof

### W3: The constant c of the off-tie bound is implicit along trajectories
**Problem**: Step 2 states "there are r, c > 0". For S a proper subset of A, it sets c = δ_min/16 with a K-dependent prefactor N exp(Λ + D_A max_K |ξ|). Step 3 then asserts that the off-S mass is O(e^{-cβ}) along any trajectory with x_t → z, with no bound on ξ, but does not say which c this is.

From (28), the bound actually obtained there is Λ − βtδ_min/2 + o(β). This gives any c below δ_min/2 after a trajectory-dependent time, with a trajectory-dependent prefactor; it is not the uniform constant of Step 2. Step 10 relies on this bound for the integrability of |R|² in fast time, and Table 7 cites an "off-tie bound" whose constant the main text never states.
**Evidence Anchor**: text: Appendix B.7, proof of Theorem 5.5, Step 3 "No bound on ξ is needed"
**Why it matters**: The integrability in Step 10 and the C¹ smallness in Step 5 rest on this bound. A reader cannot tell whether c depends on the trajectory, on K, or only on the atom geometry.
**Suggestion**: State in Step 3: "for every c below δ_min/2 there is τ_c (depending on the trajectory) such that the off-S mass is at most N e^{Λ} e^{-cβ} for τ ≥ τ_c". Fix c = δ_min/4 for use in Step 10. In the Step 2 statement, name c = δ_min/16 and make the K-dependence of the prefactor explicit.
**Severity**: Minor
**Confidence**: 4 — core expertise: exponential-dichotomy and concentration estimates

### W4: Summary sentences state a necessity result broader than Theorems 5.1 and 5.3 prove
**Problem**: Section 5.5 closes with this sentence: with positive priors an exact sampler leaves the atoms with positive probability only when it combines three or more fields. The practice bullet of Section 1 says the same thing ("only combining three or more fields changes the support"). The two-field results proved are narrower:
- fixed affine combinations;
- nonnegative bounded schedules of bounded variation (Theorem 5.3(c));
- fixed-Π positive mixtures (Theorem 5.1).

Time-varying two-field combinations whose coefficient changes sign, or whose mixture weight varies in time inside (0, 1), are not covered. Section 8 lists sign-changing schedules as not covered.

Separately, the text after Theorem 5.3 cites schedules that are withheld "or reversed" early as covered by part (c). But (c) assumes w(t) ∈ [0, w̄] on all of [0, 1). The proof needs the hypothesis only on [t0, 1), because the flow up to t0 is a C¹ diffeomorphism, but the statement does not say so.
**Evidence Anchor**: text: Section 5.5, final paragraph "an exact sampler leaves the training atoms with positive probability only when it"
**Why it matters**: The two-field versus three-field dichotomy is the central thesis. Stated without its qualifiers, it claims a universal necessary condition that is not proved.
**Suggestion**: Add "for fixed coefficients, or nonnegative bounded schedules of bounded variation" to the two summary sentences. In Theorem 5.3(c), weaken the hypothesis to w: [0, 1) → R bounded and measurable, with values in [0, w̄] and of bounded variation on [t0, 1). This also covers early reversal, as the proof already allows. Optionally, note that time-varying mixture weights in [0, 1] follow from the V-on-K_δ argument of Theorem 5.1, since min{V_p, V_q} is positive off the vertices.
**Severity**: Minor
**Confidence**: 4 — direct comparison of statements with proofs

### W5: The spectral numerics cannot test the sink prediction where basins are small, and the readout is not certified
**Problem**: Table 5 and Section 7 state that the classification "agrees in all four configurations" and that the exact-field computations "agree with every theorem". But for the nine-vertex simplex at 1.1 wc and 2 wc, both sink profiles where Theorem 5.5(a) predicts positive mass, 0 of 2048 sources reach z.

The criterion is also only a finite-time proxy: the profile stays in |ξ| below 5 at τ̃ = 10⁴ (about ε ≈ 0.007). It has no forward-invariant trapping test, although one is available here. For Γ(ξ⋆) ≺ 0 and S = A, a ball around ξ⋆ on which |Q| + |R| is below λ0 times the radius is forward-invariant. The same trapping logic underlies Algorithm 1. The bound 5 is not related to the locations of the other profiles.
**Evidence Anchor**: table: Table 14, simplex rows at 1.1 wc and 2 wc — sink profile with τ̃ = 10⁴ fraction 0.0000
**Why it matters**: A null count at a predicted sink is uninformative, not agreement. Calling it agreement overstates what the experiment tests (focus 3).
**Suggestion**: For the sink rows, add a certified trapping test (a Lyapunov ball from Γ(ξ⋆) plus a bound on R). Estimate the small basins by targeted sampling: pull back a small ball around the profile through the flow, or bisect along rays. Otherwise report these rows as "not resolved at 1/2048" rather than as agreement, and remove "in all four configurations" from the Table 5 caption.
**Severity**: Minor
**Confidence**: 4 — core expertise: numerical classification of basins in stiff flows

### W6: The fixed-step stress test has no power against the outcome it is counted as excluding
**Problem**: The authors' own positive control shows that fixed-step log-time RK4 misses an attracting tie: it ejects the trajectories in the blow-up coding and catches them only through rounding in the logit coding. The text concedes that a scheme biased towards the atoms would pass the test. Yet Section 7 lists the 200 stress-test cells as agreement with the theorems that exclude a blend. A test that cannot produce a blend cannot corroborate Theorems 5.1 and 5.3.
**Evidence Anchor**: text: Appendix E.2, stress test "a scheme biased towards the atoms would pass the test as well"
**Why it matters**: Corroboration from this test is close to nil. Counting it inflates the numerical support (focus 3). The Limitations section discloses this, but the Section 7 summary does not.
**Suggestion**: Either remove the stress test from the "agree with every theorem" sentence, or rerun a subset with the stiff integrator and stopping rules of the Algorithm 1 kind. For example, start sources at offsets 10⁻⁸ to 10⁻⁴ from the off-support candidates of each random geometry, so that a blend could in principle be detected.
**Severity**: Minor
**Confidence**: 4 — direct reading of the positive control

### W7: ROS2 settings for the learned composites are under-specified, and the compared quantities differ
**Problem**: The learned composites are integrated with "a per-source adaptive Rosenbrock method (ROS2)" at two relative tolerances. The following are not stated:
- the absolute tolerance, which matters because the midpoint is at x = 0 and ζ passes through 0;
- whether the Jacobian of the network field is exact (autodiff) or approximated, which affects the order and stability of a Rosenbrock scheme;
- the switch time from x to ζ.

Learned "occupancy" is a finite-cutoff count (within 0.05 at ε = 10⁻⁵). It is set against exact limit probabilities from Algorithm 1, but these are different quantities, and in one seed the occupancy is still rising between ε = 10⁻³ and 10⁻⁵ (0.680 to 0.735). For the off-tie network, the endpoint classes differ between tolerances for up to 53% of sources, so its solver output is not converged.
**Evidence Anchor**: text: Appendix E.2, learned guided label averaging "by a per-source adaptive Rosenbrock method (ROS2) at relative tolerances"
**Why it matters**: Reproducibility, and the interpretation of Figure 7 and Table 16. These results do not test a theorem, so the core claims are unaffected.
**Suggestion**: Report the absolute tolerance, the Jacobian source, the switch time, and the number of rejected steps. Report occupancy at two or more ε together with its change. Mark the off-tie network as solver-unresolved rather than reporting its occupancy.
**Severity**: Minor
**Confidence**: 4 — core expertise: Rosenbrock and stiff integrators

### W8: Figure 6 cites result numbers that do not exist in the manuscript
**Problem**: The right column of Figure 6(a) supports its "probability 0" entries with "Thm 4.4", "Cor 5.5", "Prop 5.4, Thm 5.6", "Cor 5.7", "Prop 5.13(b)" and "Thm 5.8(b)". None of these exists; the current numbering is Theorem 4.2, Theorems 5.1 and 5.3, and Proposition 5.6. The caption says that where "the cited theorem forces zero", the result holds for the whole class. A reader therefore cannot check which result supports each zero.
**Evidence Anchor**: figure: Figure 6(a), right column labels "Thm 4.4", "Cor 5.5", "Prop 5.13(b)", "Thm 5.8(b)"
**Why it matters**: These are stale cross-references in a figure that states class-wide theorem-backed conclusions.
**Suggestion**: Regenerate Figure 6 with the current numbering, and check every figure label against the result numbers.
**Severity**: Minor
**Confidence**: 5 — direct comparison with the numbered statements

### W9: The two-atom handoff on CIFAR-10 is not backed by a quantitative bound
**Problem**: The CIFAR-10 pair runs replace the 2000-atom field by the two-atom field once the pair mass exceeds 1 − 10⁻¹². They then classify with the reduced ζ equation, whose drift carries the factor λ² and so amplifies any neglected term. The text acknowledges that other atoms still have positive mass at the handoff. Sensitivity runs (handoff tolerances 10⁻⁹ and 10⁻¹⁴, and three to six full-field reruns) support the assignments, but no bound shows that the neglected O(e^{-cβ}) term cannot move a source across the wall or escape test. The paper already has such a bound in Step 2 of B.7.

The archived runs also start at τ = 10⁻⁴ with the unevolved Gaussian source rather than at τ = 0. Only three near-boundary sources were checked against τ = 0.
**Evidence Anchor**: text: Appendix E.2, guided label averaging on CIFAR-10 "Other atoms still have positive mass at a"
**Why it matters**: The image-scale exact-field basins are used as evidence that the blend persists in d = 3072. Their reliability rests on a reduction whose error is controlled only empirically.
**Suggestion**: At the handoff, verify a sufficient margin condition using the explicit off-tie bound of Step 2 (with the explicit c and prefactor). For example, require that λ² times the off-pair perturbation is below |a + λ²F_w(a)| at the wall. Report the number of sources for which the margin fails.
**Severity**: Minor
**Confidence**: 3 — adjacent: I could not inspect the archived states

Questions for authors:
1. In Step 4 of B.7, is the Lipschitz constant of the cut-off nonlinearity meant to be (1 + 2 sup|Dχ|)δ, and is that the C in "Cκ"?
2. For Theorem 5.5(b), is the codimension-n₊ graph uniform in T′, or does its Lipschitz constant depend on T′ through β? The countable union in Step 7 needs only measurability, but the claim as stated reads as uniform.
3. Which Jacobian does the ROS2 implementation use for the network fields?

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 14, triangle at 2 wc, τ̃ = 10⁴ column, 0.1396 of 2048 sources
reported_inputs: fraction 0.1396; sources 2048; binary per-source outcome (profile bounded or not)
assumptions: each source contributes 0 or 1 (licensed by the definition of the fraction); precision is the four printed decimals
n: 2048
reported_mean: 0.1396
scale_min: 0
scale_max: 1
rounding_rule: unstated
derivation: k/2048 must lie in [0.13955, 0.13965); k = 286 gives 0.139648, k = 285 gives 0.139160, k = 287 gives 0.140137
derived_value_or_range: k = 286 is the only attainable count; 286/2048 = 0.139648
comparison_rule: reported value reachable if some integer k has k/n inside the rounding interval; the result does not change under any rounding convention since 0.139648 is not at a boundary
status: consistent
rounding_interval: [0.13955, 0.13965)
nearest_achievable: 285/2048 = 0.139160 and 286/2048 = 0.139648

### AR2
procedure_id: grim
evidence_anchor: table: Table 14, simplex at 5 wc, τ̃ = 10⁴ column, 0.0186 of 2048 sources
reported_inputs: fraction 0.0186; sources 2048; binary per-source outcome
assumptions: each source contributes 0 or 1; precision is the four printed decimals
n: 2048
reported_mean: 0.0186
scale_min: 0
scale_max: 1
rounding_rule: unstated
derivation: k/2048 must lie in [0.01855, 0.01865); k = 38 gives 0.018555, k = 39 gives 0.019043
derived_value_or_range: k = 38 is the only attainable count; 38/2048 = 0.018555
comparison_rule: reported value reachable if some integer k has k/n inside the rounding interval; 0.018555 lies 0.000005 above the lower edge, which rounds to 0.0186 under half-up and half-even alike
status: consistent
rounding_interval: [0.01855, 0.01865)
nearest_achievable: 38/2048 = 0.018555 and 39/2048 = 0.019043

### AR3
procedure_id: grim
evidence_anchor: table: Table 14, box at w = 5, τ̃ = 10⁴ column, 0.0020 of 512 sources
reported_inputs: fraction 0.0020; sources 512; binary per-source outcome; text states one of 512 sources
assumptions: each source contributes 0 or 1; precision is the four printed decimals
n: 512
reported_mean: 0.0020
scale_min: 0
scale_max: 1
rounding_rule: unstated
derivation: k/512 must lie in [0.00195, 0.00205); k = 1 gives 0.001953, k = 2 gives 0.003906
derived_value_or_range: k = 1 is the only attainable count; 1/512 = 0.001953, matching the stated one of 512
comparison_rule: reported value reachable if some integer k has k/n inside the rounding interval
status: consistent
rounding_interval: [0.00195, 0.00205)
nearest_achievable: 1/512 = 0.001953 and 2/512 = 0.003906

### AR4
procedure_id: grim
evidence_anchor: text: Appendix E.2, CIFAR-10 pairs "917 of 4096 pair–source combinations (0.224)"
reported_inputs: count 917; total 4096; fraction 0.224
assumptions: each pair–source combination contributes 0 or 1; precision is the three printed decimals
n: 4096
reported_mean: 0.224
scale_min: 0
scale_max: 1
rounding_rule: unstated
derivation: 917/4096 = 0.223877, which lies in [0.2235, 0.2245)
derived_value_or_range: 0.223877
comparison_rule: reported value reachable and equal to the stated count over the stated total after rounding to three decimals
status: consistent
rounding_interval: [0.2235, 0.2245)
nearest_achievable: 917/4096 = 0.223877 and 918/4096 = 0.224121
