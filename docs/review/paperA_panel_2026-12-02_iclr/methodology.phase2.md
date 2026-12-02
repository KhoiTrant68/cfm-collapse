contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "proof steps that are correct but compressed enough that a careful referee must reconstruct them"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Main-text phrasing that drops a hypothesis or blurs proved versus formal status in a way the appendix corrects, without changing the core claim"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 1 (methodology seat). Applied mathematician working on nonautonomous ODEs and invariant-manifold theory (fast–slow systems, Lyapunov–Perron constructions, blow-up at degenerate equilibria) and on validated and stiff numerical integration. For this theory paper the seat checks whether the proofs are correct and whether the numerical checks support the proved claims. I did not judge the literature position, whether the exact field is the right object for ML practice, or the learned-network experiments beyond what they say about the exact-field claims.

### Overall Recommendation (this seat)
Accept with minor revisions on methodological grounds. Confidence 4 of 5: I re-derived the central proofs line by line (Lemmas C.2–C.4, Theorems 5.1–5.4, Proposition 5.5 and the Appendix C.1 deduction). I could not check the cited 2026 preprints, so I relied on how the paper states their results.

### Summary Assessment
The paper proves the following about the exact conditional flow-matching field on a finite training set. With strictly positive priors on a common support, positive mixtures, fixed affine combinations of two fields and bounded nonnegative bounded-variation guidance schedules all end on a training atom for Lebesgue-almost every initial point. A signed three-field combination (the score-sum conjunction) can instead put an atom of the endpoint law at the midpoint of two training points. All positive results follow one two-step template: finite kinetic energy gives convergence to a finite candidate set, and Liouville volume expansion makes off-support basins null. The negative result is a blow-up and Lyapunov–Perron analysis at a tie.

I checked the template, the identity for the guided covariance trace, the moving-barrier and cubic lower-barrier arguments for Theorem 5.3, the time-dependent-rate Lyapunov–Perron graph and the profile-potential argument for Theorem 5.4, and the identity F′ = 1 − Σ c_k m_k² behind Proposition 5.5. I found no gap that a short local fix could not close. In particular, Theorem 5.3(b) handles the nonhyperbolic threshold w = w_c with its own barrier, so "exactly above w_c" is proved in that setting. The near-threshold law is correctly labelled formal.

My concerns are about scope and evidence rather than correctness:
- The abstract states the threshold result more broadly than Theorem 5.3 proves it.
- Some main-text summaries of the numerics overstate how much the numerics can discriminate.
- The fixed-step stress test cannot see the phenomenon it is meant to rule out.
- The CIFAR-10 computation uses an uncontrolled two-atom handoff.
- Several cross-references are stale.
- The main text carries almost none of the argument for Theorem 5.4.

The paper itself discloses each of these limitations somewhere in the appendices, which is why I score warn rather than block.

### S1: A single, correct two-step template carries every positive result
Lemma C.2 (finite energy ⇒ convergence to the finite set C′, with the aff/conv refinement) and Lemma C.3 (Liouville plus Fatou on injective C¹ flow maps ⇒ null off-support basins, transferred to time 0 by a C¹ diffeomorphism) are stated with checkable hypotheses and proved cleanly. The Carathéodory well-posedness paragraph covers measurable bounded-variation coefficients correctly. The integration by parts in Lemma C.4 is justified by the right-continuous modification of the coefficients and by the bounds |h_k| ≤ H̄. The guided-trace identity Θ = r² − |m_w|² + w(1+w)|m_c − m_u|² + (1+w)e_pc − w e_pu is exact, and with the mean-square smallness of m_w on unit intervals it gives (23) without a pointwise lower bound. The Chebyshev "good times" argument in Theorem 5.1 is also correct.
**Evidence Anchor**: text: Appendix C.3 "All intervention proofs follow the same two steps"

### S2: Theorem 5.3 is complete, including the nonhyperbolic threshold
Part (a) uses a moving barrier b(t) = κε²/t that moves inward faster than the boundary, and part (b) a cubic lower bound F_w(ζ) ≥ κ min{ζ³, 1} with a lower barrier (κβ³)^(−1/2). Together they decide every w ≥ 0, including w = w_c, where the profile is nonhyperbolic and Theorem 5.4 is silent. Part (c), persistence, is a correct implicit-function argument. I verified w_c = 1/sinh²B, w_c ≈ 4e^(−2B) and the closed form (21).
**Evidence Anchor**: equation: Appendix C.6, Step 7 of the proof of Theorem 5.3(b), F_w(ζ) ≥ κ min{ζ³, 1}

### S3: Theorem 5.4 is a sound fast–slow argument with a time-dependent rate
Blow-up coordinates ξ = βP_L(x − tz) and η = P_{L⊥}(x − z) give (27). The off-tie mass is O(e^(−cβ)) with derivatives O(β²e^(−cβ)), and the Lyapunov–Perron map for (29) contracts using ∫β = ∞ in the kernel bounds. The potential Ψ with ∇Ψ = G, together with ξ = o(τ̃), rules out escape of profiles under the proper-face condition. The genericity remark is a valid parametric-transversality argument. Proposition 5.5 rests on a short and correct quadratic argument.
**Evidence Anchor**: equation: Eq. (29), Appendix C.7, Step 4 (Lyapunov–Perron graph)

### S4: Proved and formal statements are kept apart
The near-threshold law P_0 ≈ √(2/π)(w/w_c − 1)/cosh B is derived from a Bernoulli reduction and explicitly labelled not a theorem. The main text presents the linear growth only as a numerical observation.
**Evidence Anchor**: text: Appendix C.6 "We have not bounded the neglected terms, so this is a formal asymptotic law, not a theorem."

### S5: The stopping rules are derived from the proof and the numerical limitations are disclosed
Algorithm 1's rules are forward invariant in exact arithmetic. For ζ beyond the outer root, ζ̇ = βF + ζ/t > 0. Inside the trapping window, β·min{F(ζ⋆ − δ), −F(ζ⋆ + δ)} > (1 + ε/t)(|ζ⋆| + δ) persists because β increases. The paper also runs a positive control, admits that the fixed-step agreement is a rounding artefact, and states that nothing is interval-verified.
**Evidence Anchor**: text: Appendix F.2 "it checks two stopping rules, each forward invariant"

### S6: The fixed-strength deduction from prior work is spelled out and, as stated, sound
Appendix C.1 proceeds in four steps:
1. Jensen gives Z_T ≥ 1, and µ^p/µ^q is a weighted average of the ratios p_j/q_j, so µ^w_s ≤ M^{w+} µ^q_s holds uniformly in heat time.
2. Bounded convergence along the trajectories of Liu & Zuazua gives E f(Y_0) = 0.
3. A positive reference density turns "almost surely under H_T/Z_T" into "Lebesgue-null".
4. A diffeomorphism transfers the null set to CFM time 0.

I found no gap, on the assumption that the cited theorems say what the paper reports. Theorem 5.2(a) also has an independent proof in the paper, so the main claim does not depend on these preprints.
**Evidence Anchor**: text: Appendix C.1 "can also be deduced from Jiang & Ma (2026) and Liu & Zuazua (2026), as follows."

### W1: The abstract states the threshold law more broadly than Theorem 5.3 proves it
**Problem**: The abstract places the conjunction result in the general setting of exact fields with positive priors on a common finite support, in any dimension, and says it holds exactly above an explicit threshold. Theorem 5.3, which includes the equality case w = w_c, is proved only for d = k = 1 with two atoms; by the decoupling used in the positive control it extends to two atoms in any d. For N > 2 atoms (e.g. the CIFAR-10 pairs), w < w_c follows from Theorem 5.4(c) and w > w_c from Theorem 5.4(a)/(d), but at w = w_c the profile is nonhyperbolic and nothing is proved. Appendix F.2 says so itself.
**Evidence Anchor**: text: Abstract, lines 014–015, "to the midpoint of two training examples exactly above an explicit threshold"; Appendix F.2, "does not establish the outcome at equality in the full CIFAR field."
**Why it matters**: A reader who relies on the abstract would take the equality case as settled for general finite data.
**Suggestion**: Write "for w > w_c, and not for w < w_c" in the abstract, or add "for two atoms (Theorem 5.3)". Alternatively, extend the cubic barrier to N > 2 using the O(e^(−cβ)) off-tie estimates of Theorem 5.4, Steps 2–3, which looks feasible.
**Severity**: Minor
**Confidence**: 5 — core expertise: barrier and nonhyperbolic-equilibrium arguments

### W2: The Lyapunov–Perron step of Theorem 5.4 is compressed
**Problem**: Step 4 of the proof of Theorem 5.4 leaves three things for the referee to reconstruct:
- That the map sends bounded continuous functions tending to zero into themselves. It only says "split each integral into a fixed initial piece".
- The constant C coming from the cutoff derivative Dχ. Its dependence on ϱ cancels only because |f| ≤ 2δϱ on the ball, and this should be stated.
- The ordering of the choices δ → ϱ_δ → T. κ is defined before C appears, and the text only says "after shrinking δ".

The claim that every decaying solution is a fixed point also uses boundedness of y_u as T̄ → ∞ without stating the needed uniform bound.
**Evidence Anchor**: text: Appendix C.7, Step 4, "after shrinking δ it is a contraction"
**Why it matters**: The argument is standard and, as far as I can reconstruct it, correct. But the rate β(τ) → ∞ together with a slow normal direction η at rate 1 is not the textbook setting. The positive-mass result in any dimension rests on this step.
**Suggestion**: State the contraction estimate with explicit constants, fix the order δ, then ϱ, then T, and add a short lemma for the self-mapping of C_0([T′, ∞)), or cite a nonautonomous invariant-manifold theorem whose hypotheses (29) satisfies.
**Severity**: Minor
**Confidence**: 4 — core expertise: Lyapunov–Perron constructions

### W3: The fixed-step stress test cannot detect blends, yet the main text cites it as agreement
**Problem**: Section 7 reports that wherever the theorems exclude a blend the computed endpoints lie at the atoms (Table 13). Appendix F.2 shows that fixed-step log-time RK4 detects an attracting tie only through rounding, and misses it entirely in the ζ coding or after translating the atoms. A scheme biased towards the atoms would pass the test, so it has essentially no power against the alternative the theorems exclude.
**Evidence Anchor**: text: Section 7, line 413, "Wherever the theorems exclude a blend, the computed endpoints lie at the atoms up"; Appendix F.2, "fixed-step stress test does not detect attracting ties"
**Why it matters**: The main-text sentence "Exact-field computations ... agree with every theorem" counts a test with no power as corroboration. The theorems do not need it, but the evidential claim is overstated.
**Suggestion**: Either rerun the stress-test arms with the stiff integrator and the proof-derived stopping rules (or the candidate classifier of Algorithm 2), or say in Section 7 that Table 13 is a consistency check that cannot detect attracting ties.
**Severity**: Minor
**Confidence**: 5 — core expertise: stiff and validated integration

### W4: The spectral-criterion check is summarised selectively and uses a finite-time proxy
**Problem**: The main text says the spectral classification "agrees in four configurations up to d = 8", citing Table 7, whose caption says that sinks keep a positive fraction. The full Table 14 lists two sink profiles of the simplex (1.1 w_c and 2 w_c) with an observed fraction of 0.0000. That is consistent with Theorem 5.4(a) only in the weak sense of "below resolution 1/2048". The estimator, |ξ| < 5 at τ̃ = 10⁴, is a finite-time proxy for convergence to z. Also, "Every source or saddle profile ends with no source at z" is not a consequence of Theorem 5.4(b) alone, because other profiles may exist.
**Evidence Anchor**: table: Table 14, simplex rows at 1.1 w_c and 2 w_c (sink, fraction 0.0000 at τ̃ = 10²and 10⁴)
**Why it matters**: The selected rows overstate the agreement. A zero estimate at a proved sink is a non-detection, not a confirmation.
**Suggestion**: Show all rows, or state the exception in the caption of Table 7. Report the sample size for which a basin of the predicted magnitude would be detectable, and state that the bounded-profile criterion is a proxy.
**Severity**: Minor
**Confidence**: 4 — core expertise: numerical basin estimation

### W5: The CIFAR-10 result rests on an uncontrolled two-atom handoff and adds magnitude, not existence
**Problem**: Each trajectory is followed in the 2000-atom field until the pair mass exceeds 1 − 10⁻¹², and then replaced by the two-atom reduction. The neglected off-pair contribution is not bounded along the rest of the trajectory, although Theorem 5.4, Steps 2–3, provides the O(e^(−cβ)) estimate that would bound it. The archived runs also start at τ = 10⁻⁴ with an unevolved Gaussian source. Separately, positive probability at 2w_c for each mutual-nearest pair already follows from Theorem 5.4(d) with |S| = 2, so the computation measures how large the basin is rather than confirming that it exists. Everything is floating point.
**Evidence Anchor**: text: Appendix F.2, "we approximate the remaining field by the two-atom field"
**Why it matters**: The main-text sentence on the CIFAR pairs reads as independent evidence, but its real content is the size of the basin (0.224 at 2w_c), and that number is not certified.
**Suggestion**: Bound the off-pair field after handoff using Step 3 of the proof of Theorem 5.4 and show the bound is below the trapping-wall margin, or label the CIFAR fractions as approximate magnitudes. State in Section 7 that existence follows from Theorem 5.4(d).
**Severity**: Minor
**Confidence**: 4 — core expertise: validated numerics and reduction errors

### W6: "Only reweight" holds as t → 1, with no bound at a finite cutoff
**Problem**: Theorems 5.1 and 5.2 are statements about the limit. The abstract and the Broader Impact statement say that these interventions "only reweight" with no qualifier. Only the Limitations section notes that at a positive cutoff, mass near a tie is not bounded uniformly in h. Figure 8(b) shows sources at h = 0.05 still at the tie at a terminal gap of 10⁻⁸, beyond any practical cutoff.
**Evidence Anchor**: text: Section 8, "at a positive cutoff, sources near a tie"; "we give no bound on that mass uniform in h"
**Why it matters**: Deployed samplers stop at a finite ε. The almost-sure statement is correct but does not by itself control the finite-cutoff law that practice sees.
**Suggestion**: Add "in the limit t ↑ 1" to the abstract. If possible, give a bound on the π_0-mass within distance δ of an off-support candidate at gap ε, at least for the two-atom field, where Example A.1 makes it explicit.
**Severity**: Minor
**Confidence**: 4 — core expertise: asymptotics of nonautonomous flows

### W7: Stale theorem references in Figure 5
**Problem**: The right column of Figure 5(a) cites "Thm 5.3(a), (c)" for guidance, "Thm 5.3(a)" for the negative prompt by substitution, "Prop 5.6(b)" for prompt a with negative prompt b, and "Thm 5.4(b)" for the conjunction at w ≤ w_c. The intended results appear to be Theorem 5.2(a)/(c), Theorem 5.2(a), Proposition 5.5(b) and Theorem 5.3(b). There is no Proposition 5.6.
**Evidence Anchor**: figure: Figure 5(a), right-column theorem citations for the guidance, negative-prompt, prompt-a/negative-b and conjunction w ≤ w_c rows
**Why it matters**: A reader checking which result forces probability 0 is sent to the wrong statement.
**Suggestion**: Regenerate the figure labels from the current numbering.
**Severity**: Minor
**Confidence**: 5 — direct cross-check against the theorem list

### W8: The threshold of Theorem 5.4(d) is only sufficient, but it is called the threshold of the configuration
**Problem**: Theorem 5.4(d) proves positive probability for w > w_c only. It does not prove probability zero for w < w_c, because other profiles may exist; Theorem 5.4(c) would need every profile to be hyperbolic and the profiles to be enumerated. The notation table and several captions (triangle, simplex) call w_c "the threshold". Numerical zero below w_c for the triangle centre is reported alongside proved statements.
**Evidence Anchor**: text: Table 3 (Notation), "threshold of the configuration at hand"
**Why it matters**: For the triangle and the simplex, "threshold" suggests an if-and-only-if result that is proved only on the line (Theorem 5.3 and Proposition 5.5(c)).
**Suggestion**: Call it a sufficient threshold in the statement and the notation, or prove the converse for the regular simplex. Symmetry and the face condition may make the profile set computable.
**Severity**: Minor
**Confidence**: 4 — core expertise: equilibrium enumeration

### W9: The main text carries the statements but almost none of the argument
**Problem**: Every proof is in the appendix. The main text gives a two-line description of the template and the slope computation for Theorem 5.3. Nothing in the main text indicates why Theorem 5.4 holds: blow-up coordinates, a fast–slow Lyapunov–Perron graph, and boundedness of profiles under the face condition. Reviewers at this venue need not read the appendices, so the hardest result cannot be assessed from the main text.
**Evidence Anchor**: absence: main-text Sections 5.3–5.5 — expected a short proof idea for Theorem 5.4 (blow-up coordinates, rate β → ∞ against a slow normal decay, the potential Ψ for boundedness of profiles); checked main-text pages 4–8, the paragraph after Theorem 5.4, Section 5.5 and the Limitations
**Why it matters**: Because the main text omits the mechanism, its claim to proofs "in any dimension" can only be judged by reading the appendix.
**Suggestion**: Move the four-sentence proof sketch of Appendix C.7 into Section 5.4, shortening Table 1 or the related-work paragraph to make room.
**Severity**: Minor
**Confidence**: 3 — methodological judgement on main-text verifiability; venue presentation norms belong to another seat

### Questions for Authors
1. Can the cubic lower-barrier argument of Theorem 5.3(b) be carried over to N > 2 atoms with the off-tie estimates of Theorem 5.4, Step 3, so that the equality case is settled for a general finite training set?
2. For the CIFAR-10 handoff, what is an explicit bound on the neglected off-pair field after the pair mass exceeds 1 − 10⁻¹², and does it stay below the margin a + λ²F_w(a) < 0 used for trapping?
3. Do the stress-test arms of Table 13 give the same verdicts when run with the stiff integrator and Algorithm 2?
4. For the regular simplex below w_c, is ξ = 0 the only profile, which would turn w_c into an if-and-only-if threshold through Theorem 5.4(c)?

### Minor Issues
- Proposition 5.5(c) gives the existence of a profile with F′ < 0. For a reader of the main text, connect it explicitly to Pr(X_1 = z) > 0 through Theorem 5.4(a).
- Table 2 and Table 16 report a population SD over five seeds. Say so where they are first cited in the main text, or switch to the sample SD.
- Algorithm 1, line 5: state why ζ > max(0, ζ_max) implies limit +1 and not convergence to 0 with ζ → ∞. The reason is that inf F > 0 on [ζ, ∞) gives ẋ ≥ c − x. It is one line and closes the argument.

## Arithmetic Receipts

no_recomputable_statistics: the manuscript reports no test statistics, p-values, degrees of freedom or integer-scale means; its numbers are closed-form thresholds, source-count fractions and seed means of such fractions, which none of the four bounded procedures covers. I checked by hand: w_c = 0.7241, 0.0760, 0.0100 for B = 1, 2, 3; simplex w_c = 1.160 and 4.802; 1/sinh²2 = 0.076 and 1/sinh²(1/2) = 3.68; the triangle edge factor 1.368; and the CIFAR fractions 917/4096 = 0.224, 2608/4096 = 0.637 and 309/6144 = 0.050. All are consistent.
