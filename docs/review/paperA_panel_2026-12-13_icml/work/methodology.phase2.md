# Methodology Review (Peer Reviewer 1), Phase 2

contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Gaps confined to auxiliary or non-load-bearing material"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "secondary or discussion-level claims stated more strongly than their support"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body
criteria_binding_unavailable

Calibration status: NOT_CALIBRATED. Seat confidence: 4 of 5 (I checked the proofs in my focus line by line and re-ran the one-dimensional computations; I did not re-run the d = 2 interval cover, the learned networks or the CIFAR-10 runs). Seat-level view, advisory only (the decision rests with the synthesis): minor revision.

**Summary assessment.** This is a theory paper about the exact conditional flow-matching field, so the proofs are its study design. The mathematical core holds up under a line-by-line check. That core comprises the two-step template (Lemma C.2: finite kinetic energy gives convergence to a candidate; Lemma C.3: divergence of the integrated divergence makes off-support basins null), Theorem 5.1, Lemma C.4 with Theorem 5.2(c), the barrier proofs of Theorem 5.3(a)–(c), the Lyapunov–Perron graph and profile potential of Theorem 5.4, and the pinning lemma and cone estimate of Theorems C.13–C.14. Hypotheses are explicit and actually used, quantifiers and exceptional sets are tracked, the singular endpoint t → 1 is handled by an explicit blow-up (τ = −log ε, ξ = βP_L(x − tz), fast time τ̃), and no stability conclusion is read off frozen-time eigenvalues. I could reproduce the numbers I recomputed. The weaknesses are all local: one corollary part is false as worded; a remark wrongly asserts that a probability depends on scale; a template gloss and the Theorem 5.1 proof sketch are wrong as worded; several summary sentences drop a hypothesis, and the paper's own example contradicts one of them; and a few numerical statements cannot be reproduced from the text. None of them touches a theorem the core thesis depends on, and each can be fixed by rewording, restating or reporting more fully. Hence warn, not block, on both dimensions I score.

**What I checked.** Section 5 template box and Table 5; App. C.2 (Lemma C.1, the paragraph on solutions); C.3 (Lemmas C.2, C.3) in full; C.4 (Theorem 5.1(a)–(d), Example A.1) in full; C.5 (Lemma C.4, Theorem 5.2(a)–(c), the hard-conditioning bound (27) and its time-dependent extension, Proposition C.5) in full; C.6 (Theorem 5.3(a)–(c), the formal near-threshold law, Remark C.6) in full; C.7 (Theorem 5.4 Steps 1–10, part (d), Remark C.7 and the genericity argument) in full; C.8 (Proposition 5.5 Steps 1–5; the statement of Proposition C.8); C.9 (Lemmas C.9–C.12, Theorem C.13 including the cone step, Theorem C.14, Corollary C.15) in full; F.2 (Algorithm 1, Lemma F.1, Lemma F.2, Proposition F.3, Tables 16 and 17, the paragraphs on guided label averaging and signed combinations). Independent recomputation, CPU only, with my own stiff integrator and the stopping rules of Algorithm 1: Table 17 entries 0.406 (B = 1, 2w_c), 0.891 (B = 2, w = 1) and 0.182 (B = 2, 2w_c) are reproduced as 0.4059, 0.8912 and 0.1824. The Proposition F.3 lower bound for the nine-vertex simplex at 2w_c comes out as 1.447 × 10^−29 from Lemma F.2 (printed, rounded down: 1.446 × 10^−29). The paper's own three single-perturbation values 0.742, 0.781 and 0.863 are reproduced.

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D1 methodology_rigor | sprint contract D1; configuration card focus 1–5 | PARTLY_MEETS | anchors of W1, W2, W3, W4, W8, W9, W10, W11, W12, W13 | All load-bearing proofs are complete and correct. The defects sit in a corollary part, remarks, proof sketches, a table pointer and the reporting of some numerical statements. | d = 2 interval certificates and learned-network results not re-run | yes: sets warn |
| D3 argumentative_coherence | sprint contract D3 | PARTLY_MEETS | anchors of W5, W6, W7, W14 | Abstract, contributions and theorem statements carry the right hypotheses. Some summary and discussion sentences state more than is proved, and the paper's own A.3 example refutes one of them. | the adversarial stress test of the thesis is left to the DA seat | yes: sets warn |

### S1: One two-step template, proved once and verified result by result
The (S1)/(S2) template is a clean decomposition, and its two lemmas are correct. Lemma C.2's compactness-plus-kinetic-energy argument (a passage through K costs at least η_K² r/(2V_max)) and Lemma C.3's Liouville-plus-Fatou volume argument are both sound. Each intervention result verifies the hypotheses as Table 5 claims: the energy W in C.4, integration by parts against a BV coefficient in Lemma C.4, and the Θ identity with the C_β ratio bound in the proof of Theorem 5.2(c).
**Evidence Anchor**: text: Section 5, template box, p. 4 "All results of this section follow one two-step template"

### S2: A non-autonomous invariant-manifold argument done correctly
Theorem 5.4 does not infer stability from frozen-time eigenvalues. The slow tie-span dynamics (rate β) and the fast normal decay (rate 1) are put into a single Lyapunov–Perron map with β-weighted kernels, so only D_η f, not βD_η f, has to be small. The constants are explicit (contraction factor q ≤ 1/16, fixed point of size at most 3ρ/8), decaying solutions are shown to be fixed points, and the graph is Lipschitz uniformly in T′. For part (c), escape to infinity is excluded by the profile potential Ψ together with the face condition, and Barbalat's lemma gives convergence to a single profile. I found no gap in Steps 1–10.
**Evidence Anchor**: text: App. C.7, proof of Theorem 5.4, p. 55 "Step 4 is a Lyapunov–Perron graph theorem"

### S3: The nonhyperbolic threshold is proved, not assumed
At w = w_c the tie profile is degenerate. The paper does not treat it as generic. It proves pinning: Lemma C.12, using the cubic lower bound F_w ≥ κ min{ζ³, 1}, shows that a trajectory reaching the tie has s(τ) → 0. A cone estimate (Theorem C.13, Step 2) then places the sources that reach the tie on 1-Lipschitz graphs over the normal space. I checked the cone inequality φ′(τ₁) ≥ λθγ(4 − 3θ) > 0 and the e^τ α(τ) contradiction. This carries the threshold to any training set and dimension.
**Evidence Anchor**: text: App. C.9, Theorem C.14, p. 68 "The conjunction at the critical guidance, in any training set"

### S4: Numerics kept separate from proofs, with proof-derived stopping rules
The one-dimensional computations stop only on forward-invariant conditions taken from the proofs: Algorithm 1 has three rules, and the third is the barrier of Theorem 5.3, which stays valid as β increases and 1/t decreases. The spectral sinks get certified lower bounds (Lemma F.2, Proposition F.3) rather than finite-time proxies. Finite-time proxies are labelled as such throughout.
**Evidence Anchor**: text: Section 7, p. 7 "Exact-field computations are finite-time evaluations, not proofs"

### S5: Limitations state the unclassified cases
The paper states which cases its results do not cover: nonhyperbolic profiles other than the conjunction at w_c, degenerate faces, and the necessary-only status of Proposition 5.5. It also states that its schedule results do not cover schedules that are unbounded, of unbounded variation, or take values in (−1, 0) near t = 1.
**Evidence Anchor**: text: Section 8, p. 8 "Nonhyperbolic profiles other than the conjunction at wc and degenerate faces (Remark C.7) are not classified"

### S6: Reported exact-field probabilities reproduce
Recomputing with my own integrator reproduced every Table 17 entry I tried, to the printed precision, and the basin edges agree to nine digits across my runs.
**Evidence Anchor**: table: Table 17 — entries 0.406 (B = 1, 2w_c), 0.891 (B = 2, w = 1), 0.182 (B = 2, 2w_c)

### W1: Remark C.6(iii) wrongly asserts that the midpoint probability depends on the pair separation r
**Severity**: Minor
**Evidence Anchor**: text: App. C.6, Remark C.6(iii), p. 53 "the basin interval, and hence the probability of z, depend on r"
**Confidence**: 5 — explicit change of variables checked by hand and numerically

Remark C.6(iii) labels r = 1 an "extra hypothesis for an exact reduction" and ends by saying that the basin interval and the probability of z depend on r. Write (29) for q = r q̃, so that dq/dτ = rF(rβq) − q with q(0) = ⟨x₀, e⟩. Set λ(t) = 1 − t + rt and s(t) = rt/λ(t). If y solves the r = 1 equation, then q(t) = λ(t) y(s(t)) solves the r-equation with the same initial value, and s(1) = 1, λ(1) = r. The set of ⟨x₀, e⟩ that end at z therefore does not depend on r, and Pr(X₁ = z) equals the r = 1 value for every r; only the interval written in the coordinate q̃(0) = ⟨x₀, e⟩/r scales, as I/r. Numerically, at B = 2 and w = 1 the basin edge in ⟨x₀, e⟩ is 1.6036625 for r = 0.5, 1 and 2, with P₀ = 0.8912 each time. No stated theorem is wrong, but the remark both understates and misstates what is proved: Theorem 5.3(a)–(c), Table 17 and Figure 2(b) hold verbatim for any two atoms in R^d under N(0, I_d). The modified barriers for r ≠ 1 are harmless but not needed. Suggested fix: replace the last clause by the r-invariance statement and its two-line proof, and drop "extra hypothesis". Bears on D1.

### W2: Corollary C.15(c) drops the absolute-continuity hypothesis it needs
**Severity**: Minor
**Evidence Anchor**: text: App. C.9, Corollary C.15(c), p. 68 "if the source charges every nonempty open set"
**Confidence**: 5 — explicit counterexample from the paper's own Theorem 5.3(b)

Part (c) asserts "Pr(X₁ = z) > 0 exactly when w > w_c" for every source that charges all nonempty open sets. The direction w ≤ w_c ⇒ Pr = 0 comes from part (a), which holds only for absolutely continuous sources. Counterexample: the two-atom instance (d = 1, atoms ±1). For every w the point x₀ = 0 is a trajectory that converges to z = 0, since F_w(0) = 0 (Theorem 5.3(b) itself says that 0 converges to 0). The source ½N(0, 1) + ½δ₀ charges every open set, yet Pr(X₁ = 0) ≥ ½ for w ≤ w_c. The main text uses N(0, I_d), which is both absolutely continuous and of full support, so no main-text claim is affected. Fix: "if the source is absolutely continuous and charges every nonempty open set". Bears on D1.

### W3: The main-text proof idea of Theorem 5.1 misstates the Lyapunov function and the volume mechanism
**Severity**: Minor
**Evidence Anchor**: text: Section 5.1, proof idea after Theorem 5.1, p. 5 "whose time dependence only lowers the"
**Confidence**: 4 — direct computation from Lemma C.1(a) with a one-atom example

The sketch calls the flow the gradient flow of E = ½|x|² − F and says that F's time dependence only lowers E. By Lemma C.1(a), the explicit τ-derivative of E is (ε/2)∫Σ_j q_{p,j}|a_j|² Π(dp) + α̇ ∫KL(q_p‖p) Π(dp). The first term is nonnegative and can dominate. Example: N = 1, a ≠ 0. Along x = εx₀ + ta one has E = (ε²/2)|x₀ − a|² − (ε/2)|a|², which increases for large τ. The appendix proof (C.4, Step 2) is correct only because it uses W = E + ½εR², whose extra −½εR² rate cancels the bad term; the main text never mentions that correction. The (S2) half of the same sentence, "keeps Θ away from zero near off-support limits", also fails pointwise: in Example A.1, Θ = A₀ sech²(βζ) → 0 near the midpoint wherever βζ → ∞. C.4 Steps 5–6 obtain the lower bound only at good times, when m_Π is away from the atoms, which is the right mechanism. Fix: state the energy with the ½εR² term, and say that Θ is bounded below whenever m_Π is away from the atoms, which holds on most of each late unit time interval. Make the same edit in Table 5 and in the C.4 overview. Bears on D1.

### W4: The gloss on (S2) offers a sufficient condition that fails for signed Θ
**Severity**: Minor
**Evidence Anchor**: text: App. A.3, remark before Theorem 5.1, p. 20 "may hold only on average over unit intervals of"
**Confidence**: 4 — explicit counterexample computed in closed form

The template explicitly admits signed combinations, so Θ can be negative (it is negative at the tie in Theorem 5.3). Then a positive liminf of unit-interval averages of Θ does not give ∫ⁿ(βΘ − d) dτ → +∞, because β grows by a factor of about e² across a unit interval and so weights the end of each interval more heavily. Take Θ = 3 on [n, n + ½) and Θ = −2 on [n + ½, n + 1). Each unit-interval average is ½, but with β = e^{2τ} − e^τ the integral ∫ₙ^{n+1} βΘ dτ = −2.09 e^{2n} + O(eⁿ) → −∞. No proof relies on the gloss as worded: C.4 Step 6 has Θ ≥ 0, and C.5 Steps 2–4 combine a pointwise lower bound with L¹ smallness of |m_w|² and the ratio bound β(n+1)/β(n) ≤ C_β. Fix: restrict the gloss to Θ ≥ 0, or state the condition actually used (the positive part bounded below on average, and the integral of the negative part over each unit interval tending to 0). Bears on D1.

### W5: Section 5.4 implies that the matrix threshold of Theorem 5.4(d) is exact in symmetric configurations, which is proved only at two-atom ties
**Severity**: Minor
**Evidence Anchor**: text: Section 5.4, paragraph after Theorem 5.4, p. 6 "such as a regular simplex; elsewhere the wc of (d) is sufficient, not exact"
**Confidence**: 4 — follows from the paper's own C.7 Step 4 formulas and the scope of Theorem C.14

Read in context, the sentence says that w_c of (10) is the exact threshold for Pr(X₁ = z) > 0 in symmetric configurations such as the regular simplex. The proof of (d) gives only Γ_w(ξ⋆) = C_av − wD ≺ 0 ⇔ w > w_c, and hence positive probability for w > w_c. That spectral equivalence holds in every configuration with a common equilibrium, symmetric or not. The converse (probability 0 for w ≤ w_c) is proved only for two-atom ties (Theorem C.14, Corollary C.15). For the regular simplex with N ≥ 3, C.7 Step 4 gives C_av = (1 − m²)/(N − 1)·I_L and D = m²/(N − 1)·I_L, so at w = w_c, Γ(0) = 0 on the whole of L. That fully degenerate profile lies outside (a)–(c) and outside Theorems C.13–C.14, and for w below w_c any other profiles would need classifying before Theorem 5.4(c) applies. The Introduction states this carefully ("exact for the central profile ξ = 0, which need not be the only one"); Section 5.4 drops the qualifier. Fix: say that in every configuration with a common equilibrium, w_c is exactly where ξ⋆ becomes a sink and is sufficient for a blend, and that exactness for Pr(X₁ = z) is proved for two-atom ties (Corollary C.15). Bears on D3.

### W6: A summary sentence and the Table 1 conjunction cell drop the symmetric log-odds hypothesis, and the paper's own example refutes the broader claim
**Severity**: Minor
**Evidence Anchor**: text: Section 1, What the answer changes, p. 3 "a conjunction of two conditions that favour different examples at a tie blends them"
**Confidence**: 4 — the paper's own A.3 example, re-checked numerically

Theorem 5.3, Proposition 5.5(c) and Corollary C.15 all assume half log-odds ±B and 0 at the tie, and the Abstract and Contribution 2 say so. The Introduction sentence instead assumes only "two conditions that favour different examples" and claims blending above w_c ≈ 4e^{−2B}. The Table 1 cell for the conjunction row states "positive probability exactly for w > w_c" with no hypothesis. App. A.3 gives a counterexample: conditional odds 3 and 4/5 with a uniform unconditional prior is a conjunction of two conditions that favour different examples, and its midpoint repels for every w ≥ 0. I confirmed that this F_w has a single upward-crossing root for every w from 0 to 10⁶. With asymmetric log-odds, w_c(B) is not even defined. Fix: write "two conditions with half log-odds ±B at a tie" in the Introduction, and add the same hypothesis to the Table 1 cell, with Proposition 5.5 and Theorem 5.4 as the pointer otherwise. Bears on D3.

### W7: Hard-conditioning guidance: the w ≥ 0 hypothesis is dropped in two places, and the schedule result has no numbered statement
**Severity**: Minor
**Evidence Anchor**: text: Impact Statement, p. 9 "if the prompt identifies one training image, then fixed guidance, or guidance withheld up to a fixed time"
**Confidence**: 4 — proof step inspected; counterexample integrated numerically

Theorem 5.2(b) is proved for fixed w ≥ 0, and Step 3 of its proof (C.5) uses w ≥ 0 in the Gibbs bound. The Impact Statement says "fixed guidance" with no sign condition, while the same paragraph discusses guidance with w ∈ [−1, 0) as a separate case. Under an identifying hard label and w ∈ [−1, 0), the field is a positive combination of the hard field and the unconditional field, and it blends as in (5). With atoms ±1, the label at +1 and w = −3/4, the flow is dx/dτ = ¼ + ¾ tanh(βx) − x, and the sources x₀ ∈ {−10, −3, −1} all end at −½. Two related gaps:
- App. A.3 says "Under hard conditioning, schedules w(t) = O(ε^{−γ}) with γ < 2 still collapse" without w ≥ 0.
- Table 1 credits "(Thm. 5.2)" for bounded nonnegative schedules under hard identifying labels. But Theorem 5.2(b) is for fixed w, and Theorem 5.2(c) requires p, q in P_N^+. The schedule case is proved only in the unnumbered paragraph that closes the proof in C.5.

The intended claims are true, but no numbered statement carries them. Fix: promote the C.5 paragraph to a numbered part (b′) for measurable w with 0 ≤ w(t) ≤ W₀ε^{−γ} on [t₀, 1); cite it in Table 1 and A.3; add "w ≥ 0" to the Impact Statement. Bears on D3.

### W8: The robustness claim for the combined perturbation in F.2 is unspecified and does not reproduce under the stated sign convention
**Severity**: Minor
**Evidence Anchor**: text: App. F.2, Guided label averaging, p. 75 "or a combination of all three keep basin probabilities between 0.71 and 0.86, as Theorem 5.3(c) predicts"
**Confidence**: 4 — recomputed with my own stiff integrator and the paper's stopping rules

The text does not say which weight goes with which B_k, nor the sign of B_u, in the combined perturbation, and the result depends strongly on both. In the convention of Theorem 5.3(c) (all log-odds of atom 1 against atom −1, so 2B_u = 0.6 means B_u = +0.3), with w = 1 and B = 2, I get:
- P₀ = 0.661 for weights (0.6, 0.4) on (B₁, B₂) = (2, −1.5);
- P₀ = 0.289 for weights (0.4, 0.6), with basin [0.451, 1.791], which does not contain 0.

With B_u = −0.3 the same two pairings give 0 (no root with F′ < 0) and 0.759. My single-perturbation values match the paper's (0.742, 0.781, 0.863). So only a reading that contradicts the stated convention falls in [0.71, 0.86], and a perturbation of this size can remove the basin entirely. Theorem 5.3(c) is a local existence statement and predicts no numerical range. Also, Algorithm 1 seeds its bisection with x₀ = 0, which is valid for the symmetric F_w but not for these asymmetric F, and the text does not say how those runs were seeded. Fix: state the exact configuration, report its value and the observed range, replace "as Theorem 5.3(c) predicts" with "consistent with Theorem 5.3(c)", and describe the bisection seed for asymmetric F. Bears on D1.

### W9: The near-threshold points of Figure 2(b), which support the linear onset, are not tabulated anywhere
**Severity**: Minor
**Evidence Anchor**: text: App. F.2, Guided label averaging, p. 75 "Table 17 lists the probabilities shown in Figure 2(b)"
**Confidence**: 4 — figure and table compared directly

Figure 2(b) plots about ten points per B, at w/w_c − 1 from about 10^{−3.5} up to 9, plus w = 1 and w = 3. Table 17 lists only w/w_c ∈ {≤ 0.9, 1.1, 2, 10} and w ∈ {1, 3}. Appendix C.6 gives ratios to the formal law only at w/w_c − 1 = 0.3 and 3 × 10^{−4}. So the plotted values that carry Section 7's "grows linearly just above it" (w/w_c − 1 between 10^{−3} and 3 × 10^{−2}) have no numerical source in the paper, and the F.2 sentence overstates what Table 17 contains. The law is labelled formal and no theorem rests on it, so this is a traceability gap only. Fix: tabulate the plotted near-threshold probabilities for B = 1, 2, 3, or reword the F.2 sentence. Bears on D1.

### W10: No protocol for the count of 143 of 3841 random signed combinations
**Severity**: Minor
**Evidence Anchor**: absence: App. F.2, Signed combinations paragraph — expected the sampling law, profile-detection rule and full counts behind the 143 of 3841 random signed combinations; checked Section 7, App. A.4, App. F.2 and the Reproducibility statement
**Confidence**: 4 — searched every mention of the count

Section 7 and A.4 cite "143 of 3841" as evidence for Proposition 5.5 and for its insufficiency. The paper does not say how the number of fields, the log-odds B(p) and the coefficients were drawn; whether the coefficients sum to one; how a profile with F′ < 0 was detected (grid, range, tolerance); or how many sampled combinations subtract an intermediate prior without having a sink. That last number is the one that would quantify "not sufficient". Proposition 5.5 is proved, so this is a sanity check that cannot be reproduced from the text, not a gap in a result. Fix: add two or three sentences with these details to F.2. Bears on D1.

### W11: Three different estimates of the triangle's edge-midpoint mass, and the Table 16 caption traces to none of them
**Severity**: Minor
**Evidence Anchor**: text: Table 16 caption, App. F.2, p. 80 "take a further 0.42 and 0.29"
**Confidence**: 3 — comparison of printed values; the underlying samples are not available to me

The Table 16 caption gives 0.42 and 0.29 at 2 and 5 w_c and points to F.2. F.2 reports 0.409 and 0.294 on 32768 sources, and Table 2 and the Table 18 caption give 0.426 and 0.306 on 4096 sources. The caption's 0.42 does not round from either. The estimates agree within about two binomial standard errors, so no conclusion changes, but a reader cannot trace the caption's pair. Fix: print F.2's values, or name the sample behind the caption and give its counts. Bears on D1.

### W12: Table 6 cites Theorem C.14 for a range of guidance it does not cover
**Severity**: Minor
**Evidence Anchor**: text: Table 6, last row, p. 23 "probability 0 at or below it (Thm. C.14, which allows any"
**Confidence**: 3 — algebra of the grouped coefficients

At a simplex edge midpoint the grouped coefficients are of conjunction form with effective strength w′ = 2(1 + w)/N − 1. Theorem C.14 assumes 0 ≤ w′ ≤ w_c, but w′ < 0 for 0 ≤ w < N/2 − 1 (for the triangle, w < ½). The claim of probability 0 is still true there, because the B = 0 group then has a positive coefficient and Proposition 5.5(a) applies. Only the pointer is incomplete. Fix: cite Proposition 5.5(a) for w′ ≤ 0 and Theorem C.14 for 0 ≤ w′ ≤ w_c, or extend the C.9 setting to w′ ≥ −1 (Lemmas C.11–C.12 hold unchanged there). Bears on D1.

### W13: The remark after Example A.1 misplaces the exceptional hyperplane relative to the midpoint
**Severity**: Minor
**Evidence Anchor**: text: App. A.3, remark after Example A.1, p. 21 "The hyperplane passes through the source mean, not through the midpoint"
**Confidence**: 4 — one-line computation

The exceptional set is {x₀ : ν·x₀ = 0}. Writing c for the midpoint, ν·c = (‖a₁‖² − ‖a₂‖²)/4. So the hyperplane passes through the midpoint exactly when the two atoms have equal norm, for example a₁,₂ = ±ν, where the source mean and the midpoint coincide. This does not affect the nullity or the ½–½ split. Fix: add "unless ‖a₁‖ = ‖a₂‖". Bears on D1.

### W14: The Lipschitz order quoted for matching the exact field at a tie is that of the data predictor, not the velocity
**Severity**: Minor
**Evidence Anchor**: text: Section 6, p. 7 "Matching the exact field at a tie requires a spatial Lipschitz constant of order"
**Confidence**: 3 — direct differentiation of the two-atom field

At a two-atom tie with a uniform prior the exact velocity is v = (tanh(tx/ε²) − x)/ε, so ∂ₓv(0, t) = (t/ε² − 1)/ε, which is of order ε^{−3}. Only the posterior mean, i.e. the data predictor regressed with the asinh input, has slope of order ε^{−2}. Read as a lower bound the sentence is not false, and either order is non-integrable, which is the point of Proposition D.1. But "the exact field" is the velocity, which Section 6 calls v_θ. Fix: say "of order ε^{−2} for a data predictor (ε^{−3} for the velocity)". Bears on D3.

### Dimension rationale
**D1 (warn).** Every load-bearing proof I checked is complete and correct, so the block trigger (a missing or gapped proof behind a core claim, or a core claim resting on unreported numerics) is not met. The fatal trigger is not met either: no core theorem is false under its stated hypotheses. Defects remain in auxiliary material and in how some numerical evidence is reported (W1–W4, W8–W13), which is my Phase 1 warn condition.

**D3 (warn).** The headline claims in the Abstract, the Contributions and the theorem statements match the proofs in quantifiers ("every trajectory", "Lebesgue-null", "almost surely under every absolutely continuous source"), in object (the exact field, not trained samplers, a distinction drawn repeatedly) and in logical form (Proposition 5.5 is stated as necessary only). Some summary and discussion-level sentences (W5, W6, W7, W14) state more than is proved, and the paper's own example refutes one of them. None is a premise the core thesis depends on.

### Questions for Authors
1. In F.2, which configuration is "a combination of all three" (weight-to-B pairing, sign of B_u), and how was the bisection seeded when the basin of 0 does not contain 0?
2. How were the 3841 signed combinations sampled, and how many subtract an intermediate prior without having a profile with F′ < 0?
3. For the regular simplex with N ≥ 3, do you have an argument that the centre has probability 0 at w = w_c, where Γ(0) vanishes on L, and below w_c, where other profiles may exist? If not, would you restrict the exactness wording to two-atom ties?
4. Would you restate Remark C.6(iii) as invariance in r? That makes the probabilities of Theorem 5.3 and Table 17 valid for every pair of atoms.

### Note on the computed arithmetic receipts
The receipts below were computed by script from my extraction. All 182 are GRIM checks on endpoint fractions: 137 are consistent, and 45 are not computable because the analytic N is ambiguous. With 32768, 4096, 2048 or 512 binary outcomes, every percentage or fraction at the printed precision is reachable, so the consistent verdicts say little. Some receipts quote, as the derived sum, a value on a rounding boundary. For example, AR1's 2572288/32768 = 78.5 rounds to 79 only under half-up. The consistent verdict still holds through interior sums, such as the 79.0000 listed among the nearest achievable values. None of the receipts is a mismatch, and none of my findings rests on them.

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: figure: Figure 1(a) One exact field, endpoint-fraction bar, label 79% on the segment of atom a1
reported_inputs: 79%; bars: endpoint fractions of 32768 sources
assumptions: percentage of the 32768 Gaussian sources whose endpoint is atom a1, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 2572288 gives 2572288/32768 = 78.5000, which rounds to 79
comparison_rule: the reported mean 79 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 78.5 <= mean <= 79.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2572288; adjacent sums 2588672/32768 = 79.0000; 2588673/32768 = 79.0000

### AR2
procedure_id: grim
evidence_anchor: figure: Figure 1(a) One exact field, note under the bar a2, a3: 11% each
reported_inputs: a2, a3: 11% each; bars: endpoint fractions of 32768 sources
assumptions: the one printed value is the percentage of the 32768 sources ending at each of atoms a2 and a3, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 344064 gives 344064/32768 = 10.5000, which rounds to 11
comparison_rule: the reported mean 11 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 10.5 <= mean <= 11.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 344064; adjacent sums 360448/32768 = 11.0000; 360449/32768 = 11.0000

### AR3
procedure_id: grim
evidence_anchor: figure: Figure 1(b) Guidance, endpoint-fraction bar, label 99.6% on the segment of atom a1
reported_inputs: 99.6%; w = 2.32; bars: endpoint fractions of 32768 sources
assumptions: percentage of the 32768 Gaussian sources whose endpoint is atom a1 under guidance, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 3262055 gives 3262055/32768 = 99.5500, which rounds to 99.6
comparison_rule: the reported mean 99.6 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 99.55 <= mean <= 99.65 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3262055; adjacent sums 3263692/32768 = 99.6000; 3263693/32768 = 99.6000

### AR4
procedure_id: grim
evidence_anchor: figure: Figure 1(b) Guidance, note under the bar a2, a3: 0.2% each
reported_inputs: a2, a3: 0.2% each; bars: endpoint fractions of 32768 sources
assumptions: the one printed value is the percentage of the 32768 sources ending at each of atoms a2 and a3 under guidance, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 4916 gives 4916/32768 = 0.1500, which rounds to 0.2
comparison_rule: the reported mean 0.2 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.15 <= mean <= 0.25 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 4916; adjacent sums 6553/32768 = 0.2000; 6554/32768 = 0.2000

### AR5
procedure_id: grim
evidence_anchor: figure: Figure 1(c) Conjunction, note under the bar a1, a2, a3: 16%, 15%, 15%, value for atom a1
reported_inputs: a1, a2, a3: 16%, 15%, 15%; same w; bars: endpoint fractions of 32768 sources
assumptions: percentage of the 32768 Gaussian sources whose endpoint is atom a1 under the conjunction at 2wc, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 507904 gives 507904/32768 = 15.5000, which rounds to 16
comparison_rule: the reported mean 16 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 15.5 <= mean <= 16.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 507904; adjacent sums 524288/32768 = 16.0000; 524289/32768 = 16.0000

### AR6
procedure_id: grim
evidence_anchor: figure: Figure 1(c) Conjunction, note under the bar a1, a2, a3: 16%, 15%, 15%, value for atom a2
reported_inputs: a1, a2, a3: 16%, 15%, 15%; same w; bars: endpoint fractions of 32768 sources
assumptions: percentage of the 32768 Gaussian sources whose endpoint is atom a2 under the conjunction at 2wc, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 475136 gives 475136/32768 = 14.5000, which rounds to 15
comparison_rule: the reported mean 15 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 14.5 <= mean <= 15.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 475136; adjacent sums 491520/32768 = 15.0000; 491521/32768 = 15.0000

### AR7
procedure_id: grim
evidence_anchor: figure: Figure 1(c) Conjunction, note under the bar a1, a2, a3: 16%, 15%, 15%, value for atom a3
reported_inputs: a1, a2, a3: 16%, 15%, 15%; same w; bars: endpoint fractions of 32768 sources
assumptions: percentage of the 32768 Gaussian sources whose endpoint is atom a3 under the conjunction at 2wc, an unweighted mean of 32768 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=32768 integer responses on [0,100] must be an integer sum divided by 32768; candidate sums range over [0,3276800]
derived_value_or_range: sum 475136 gives 475136/32768 = 14.5000, which rounds to 15
comparison_rule: the reported mean 15 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 14.5 <= mean <= 15.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 475136; adjacent sums 491520/32768 = 15.0000; 491521/32768 = 15.0000

### AR8
procedure_id: grim
evidence_anchor: table: Table 2, row triangle, B = 2: centre at w = 2wc, column exact
reported_inputs: 0.133; exact: probability under π0 (triangle: fraction of 4096 sources)
assumptions: triangle entry of the exact column, the fraction of the 4096 Gaussian sources ending at the centre at 2wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 543 gives 543/4096 = 0.1326, which rounds to 0.133
comparison_rule: the reported mean 0.133 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1325 <= mean <= 0.1335 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 543; adjacent sums 544/4096 = 0.1328; 545/4096 = 0.1331

### AR9
procedure_id: grim
evidence_anchor: table: Table 2, row triangle, B = 2: centre at w = 5wc, column exact
reported_inputs: 0.673; exact: probability under π0 (triangle: fraction of 4096 sources)
assumptions: triangle entry of the exact column, the fraction of the 4096 Gaussian sources ending at the centre at 5wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 2755 gives 2755/4096 = 0.6726, which rounds to 0.673
comparison_rule: the reported mean 0.673 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6725 <= mean <= 0.6735 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2755; adjacent sums 2756/4096 = 0.6729; 2757/4096 = 0.6731

### AR10
procedure_id: grim
evidence_anchor: table: Table 2, row triangle, B = 2: centre at w = 10wc, column exact
reported_inputs: 0.952; exact: probability under π0 (triangle: fraction of 4096 sources)
assumptions: triangle entry of the exact column, the fraction of the 4096 Gaussian sources ending at the centre at 10wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 3898 gives 3898/4096 = 0.9517, which rounds to 0.952
comparison_rule: the reported mean 0.952 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9515 <= mean <= 0.9525 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3898; adjacent sums 3899/4096 = 0.9519; 3900/4096 = 0.9521

### AR11
procedure_id: grim
evidence_anchor: table: Table 2, row triangle: edge midpoints at w = 2wc, column exact
reported_inputs: 2wc, 5wc 0.426, 0.306; exact: probability under π0 (triangle: fraction of 4096 sources)
assumptions: fraction of the 4096 Gaussian sources ending at an edge midpoint at 2wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 1743 gives 1743/4096 = 0.4255, which rounds to 0.426
comparison_rule: the reported mean 0.426 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.4255 <= mean <= 0.4265 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1743; adjacent sums 1744/4096 = 0.4258; 1745/4096 = 0.4260

### AR12
procedure_id: grim
evidence_anchor: table: Table 2, row triangle: edge midpoints at w = 5wc, column exact
reported_inputs: 2wc, 5wc 0.426, 0.306; exact: probability under π0 (triangle: fraction of 4096 sources)
assumptions: fraction of the 4096 Gaussian sources ending at an edge midpoint at 5wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 1252 gives 1252/4096 = 0.3057, which rounds to 0.306
comparison_rule: the reported mean 0.306 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3055 <= mean <= 0.3065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1252; adjacent sums 1253/4096 = 0.3059; 1254/4096 = 0.3062

### AR13
procedure_id: grim
evidence_anchor: text: §A.4 "For held-out test images, which lie about three times as far from the training images" "this share is 0.002 at cosine 0.5 and 0 at the 99% quantile"
reported_inputs: this share is 0.002 at cosine 0.5
assumptions: share of held-out test images with cosine above 0.5 to a pair average and higher than to either image, a proportion of binary outcomes on a 0-1 scale; the paper does not state how many held-out images this share is taken over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR14
procedure_id: grim
evidence_anchor: text: §A.4 "For held-out test images, which lie about three times as far from the training images" "this share is 0.002 at cosine 0.5 and 0 at the 99% quantile"
reported_inputs: 0 at the 99% quantile
assumptions: the same held-out share at the 99% quantile threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not state how many held-out images it is taken over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR15
procedure_id: grim
evidence_anchor: text: §A.4 "without the cosine floor more of them (0.46) than of the off-support samples (0.29 and 0.32) are nearer a pair average"
reported_inputs: (0.46)
assumptions: share of held-out test images nearer a pair average than either image without the cosine floor, a proportion of binary outcomes on a 0-1 scale; the paper does not state how many held-out images it is taken over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR16
procedure_id: grim
evidence_anchor: text: §F.1 "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the off-support samples of the second pass" "389 and 622 of 2304" "at h = 4 and h = 6 are feature-space copies of a training image"
reported_inputs: 0.715; 389 and 622 of 2304; at h = 4
assumptions: share of the 389 off-support second-pass samples at h = 4 that are SSCD feature-space copies of a training image at cosine 0.5, an unweighted mean of 389 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 278 gives 278/389 = 0.7147, which rounds to 0.715
comparison_rule: the reported mean 0.715 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7145 <= mean <= 0.7155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 278; adjacent sums 278/389 = 0.7147; 279/389 = 0.7172

### AR17
procedure_id: grim
evidence_anchor: text: §F.1 "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the off-support samples of the second pass" "389 and 622 of 2304" "at h = 4 and h = 6 are feature-space copies of a training image"
reported_inputs: 0.752; 389 and 622 of 2304; at h = 6
assumptions: share of the 622 off-support second-pass samples at h = 6 that are SSCD feature-space copies of a training image at cosine 0.5, an unweighted mean of 622 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 468 gives 468/622 = 0.7524, which rounds to 0.752
comparison_rule: the reported mean 0.752 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7515 <= mean <= 0.7525 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 468; adjacent sums 467/622 = 0.7508; 468/622 = 0.7524

### AR18
procedure_id: grim
evidence_anchor: text: §F.1 "(389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6"
reported_inputs: 389 and 622 of 2304, fractions 0.169 and 0.270; at h = 4
assumptions: second-pass off-support fraction at h = 4, 389 of 2304 samples, an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 389 gives 389/2304 = 0.1688, which rounds to 0.169
comparison_rule: the reported mean 0.169 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1685 <= mean <= 0.1695 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 389; adjacent sums 389/2304 = 0.1688; 390/2304 = 0.1693

### AR19
procedure_id: grim
evidence_anchor: text: §F.1 "(389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6"
reported_inputs: 389 and 622 of 2304, fractions 0.169 and 0.270; at h = 6
assumptions: second-pass off-support fraction at h = 6, 622 of 2304 samples, an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 621 gives 621/2304 = 0.2695, which rounds to 0.270
comparison_rule: the reported mean 0.270 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2695 <= mean <= 0.2705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 621; adjacent sums 622/2304 = 0.2700; 623/2304 = 0.2704

### AR20
procedure_id: grim
evidence_anchor: text: §F.1 "(389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6"
reported_inputs: against 0.168 and 0.276 in the first; of 2304; at h = 4
assumptions: first-pass off-support fraction at h = 4, which the paper sets against the second pass fraction of the same 2304 samples (three networks of 768 samples each, Table 9), an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale; the paper also reports it as a mean over three seeds
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 386 gives 386/2304 = 0.1675, which rounds to 0.168
comparison_rule: the reported mean 0.168 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1675 <= mean <= 0.1685 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 386; adjacent sums 387/2304 = 0.1680; 388/2304 = 0.1684

### AR21
procedure_id: grim
evidence_anchor: text: §F.1 "(389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6"
reported_inputs: against 0.168 and 0.276 in the first; of 2304; at h = 6
assumptions: first-pass off-support fraction at h = 6, which the paper sets against the second pass fraction of the same 2304 samples (three networks of 768 samples each, Table 9), an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale; the paper also reports it as a mean over three seeds
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 635 gives 635/2304 = 0.2756, which rounds to 0.276
comparison_rule: the reported mean 0.276 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2755 <= mean <= 0.2765 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 635; adjacent sums 635/2304 = 0.2756; 636/2304 = 0.2760

### AR22
procedure_id: grim
evidence_anchor: text: §F.1 "are feature-space copies of a training image, against 0.999 and 1.000 of the on-support ones"
reported_inputs: 0.999 and 1.000 of the on-support ones; at h = 4
assumptions: share of the on-support second-pass samples at h = 4 that are SSCD copies at cosine 0.5, a proportion of binary outcomes on a 0-1 scale; the paper does not print the number of on-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR23
procedure_id: grim
evidence_anchor: text: §F.1 "are feature-space copies of a training image, against 0.999 and 1.000 of the on-support ones"
reported_inputs: 0.999 and 1.000 of the on-support ones; at h = 6
assumptions: share of the on-support second-pass samples at h = 6 that are SSCD copies at cosine 0.5, a proportion of binary outcomes on a 0-1 scale; the paper does not print the number of on-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR24
procedure_id: grim
evidence_anchor: text: §F.1 "For 72–85% of the off-support samples (by seed) the nearest training image in feature space is an endpoint of the nearest pair"
reported_inputs: 72–85% of the off-support samples (by seed)
assumptions: lower end of the per-seed percentages of off-support samples whose nearest training image in feature space is an endpoint of the nearest pair, each a mean of binary outcomes on the percent scale (0 or 100); the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR25
procedure_id: grim
evidence_anchor: text: §F.1 "For 72–85% of the off-support samples (by seed) the nearest training image in feature space is an endpoint of the nearest pair"
reported_inputs: 72–85% of the off-support samples (by seed)
assumptions: upper end of the per-seed percentages of off-support samples whose nearest training image in feature space is an endpoint of the nearest pair, each a mean of binary outcomes on the percent scale (0 or 100); the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR26
procedure_id: grim
evidence_anchor: text: §F.1 "The pixel average of a pair is itself a feature-space copy of its nearer endpoint for 97% of the pairs"
reported_inputs: 97% of the pairs
assumptions: percentage of the pairs whose pixel average is a feature-space copy of its nearer endpoint, a mean of binary outcomes on the percent scale (0 or 100); the paper does not state the number of pairs
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR27
procedure_id: grim
evidence_anchor: text: §F.1 "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for off-support samples" "389 and 622 of 2304"
reported_inputs: 0.170 at both bandwidths; 389 and 622 of 2304; h = 4
assumptions: share of the 389 off-support second-pass samples at h = 4 nearer in feature space to the pair pixel average than to either endpoint with cosine above 0.5 (the one printed value applies to both bandwidths), an unweighted mean of 389 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 66 gives 66/389 = 0.1697, which rounds to 0.170
comparison_rule: the reported mean 0.170 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1695 <= mean <= 0.1705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 66; adjacent sums 66/389 = 0.1697; 67/389 = 0.1722

### AR28
procedure_id: grim
evidence_anchor: text: §F.1 "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for off-support samples" "389 and 622 of 2304"
reported_inputs: 0.170 at both bandwidths; 389 and 622 of 2304; h = 6
assumptions: share of the 622 off-support second-pass samples at h = 6 nearer in feature space to the pair pixel average than to either endpoint with cosine above 0.5 (the one printed value applies to both bandwidths), an unweighted mean of 622 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 106 gives 106/622 = 0.1704, which rounds to 0.170
comparison_rule: the reported mean 0.170 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1695 <= mean <= 0.1705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 106; adjacent sums 105/622 = 0.1688; 106/622 = 0.1704

### AR29
procedure_id: grim
evidence_anchor: text: §F.1 "At the 99% quantile, 0.608, the copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077" "389 and 622 of 2304"
reported_inputs: 0.560; 389 and 622 of 2304; h = 4
assumptions: copy share of the 389 off-support second-pass samples at h = 4 at the 0.608 threshold, an unweighted mean of 389 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 218 gives 218/389 = 0.5604, which rounds to 0.560
comparison_rule: the reported mean 0.560 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.5595 <= mean <= 0.5605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 218; adjacent sums 217/389 = 0.5578; 218/389 = 0.5604

### AR30
procedure_id: grim
evidence_anchor: text: §F.1 "At the 99% quantile, 0.608, the copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077" "389 and 622 of 2304"
reported_inputs: 0.571; 389 and 622 of 2304; h = 6
assumptions: copy share of the 622 off-support second-pass samples at h = 6 at the 0.608 threshold, an unweighted mean of 622 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 355 gives 355/622 = 0.5707, which rounds to 0.571
comparison_rule: the reported mean 0.571 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.5705 <= mean <= 0.5715 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 355; adjacent sums 355/622 = 0.5707; 356/622 = 0.5723

### AR31
procedure_id: grim
evidence_anchor: text: §F.1 "At the 99% quantile, 0.608, the copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077" "389 and 622 of 2304"
reported_inputs: 0.082; 389 and 622 of 2304; h = 4
assumptions: pair-average share of the 389 off-support second-pass samples at h = 4 at the 0.608 threshold, an unweighted mean of 389 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 32 gives 32/389 = 0.0823, which rounds to 0.082
comparison_rule: the reported mean 0.082 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0815 <= mean <= 0.0825 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 32; adjacent sums 31/389 = 0.0797; 32/389 = 0.0823

### AR32
procedure_id: grim
evidence_anchor: text: §F.1 "At the 99% quantile, 0.608, the copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077" "389 and 622 of 2304"
reported_inputs: 0.077; 389 and 622 of 2304; h = 6
assumptions: pair-average share of the 622 off-support second-pass samples at h = 6 at the 0.608 threshold, an unweighted mean of 622 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 48 gives 48/622 = 0.0772, which rounds to 0.077
comparison_rule: the reported mean 0.077 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0765 <= mean <= 0.0775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 48; adjacent sums 47/622 = 0.0756; 48/622 = 0.0772

### AR33
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: falls from 1.00 to 0; threshold 0.3
assumptions: off-support copy share at the 0.3 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR34
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: falls from 1.00 to 0; threshold 0.95
assumptions: off-support copy share at the 0.95 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR35
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: 0.82–0.86 at 0.45
assumptions: lower value of the off-support copy share at the 0.45 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR36
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: 0.82–0.86 at 0.45
assumptions: upper value of the off-support copy share at the 0.45 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR37
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: 0.51 at 0.65
assumptions: off-support copy share at the 0.65 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR38
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: 0.22–0.24 at 0.8
assumptions: lower value of the off-support copy share at the 0.8 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR39
procedure_id: grim
evidence_anchor: text: §F.1 "Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0 (0.82–0.86 at 0.45, 0.51 at 0.65, 0.22–0.24 at 0.8)"
reported_inputs: 0.22–0.24 at 0.8
assumptions: upper value of the off-support copy share at the 0.8 threshold, a proportion of binary outcomes on a 0-1 scale; the paper does not say which bandwidth, so whether its off-support count of 389 or of 622 applies is not stated
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR40
procedure_id: grim
evidence_anchor: text: §F.1 "at the 99.9% quantile, 0.874, only 0.79–0.83 of the on-support samples pass"
reported_inputs: 0.79–0.83 of the on-support samples
assumptions: lower end of the shares of on-support samples passing the copy test at the 0.874 threshold, a proportion of binary outcomes on a 0-1 scale; the paper prints neither the number of on-support samples nor what the range runs over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR41
procedure_id: grim
evidence_anchor: text: §F.1 "at the 99.9% quantile, 0.874, only 0.79–0.83 of the on-support samples pass"
reported_inputs: 0.79–0.83 of the on-support samples
assumptions: upper end of the shares of on-support samples passing the copy test at the 0.874 threshold, a proportion of binary outcomes on a 0-1 scale; the paper prints neither the number of on-support samples nor what the range runs over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR42
procedure_id: grim
evidence_anchor: text: §F.1 "make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: 0.048; of all 2304 samples at h = 4
assumptions: share of the 2304 samples at h = 4 that are both off-support and not copies at cosine 0.5, an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 110 gives 110/2304 = 0.0477, which rounds to 0.048
comparison_rule: the reported mean 0.048 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0475 <= mean <= 0.0485 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 110; adjacent sums 110/2304 = 0.0477; 111/2304 = 0.0482

### AR43
procedure_id: grim
evidence_anchor: text: §F.1 "make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: by seed 0.036 to 0.061; fraction of the 768 samples per network (Table 9)
assumptions: lowest per-seed share at h = 4, taken over one network of 768 samples (Table 9), an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 28 gives 28/768 = 0.0365, which rounds to 0.036
comparison_rule: the reported mean 0.036 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0355 <= mean <= 0.0365 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 28; adjacent sums 27/768 = 0.0352; 28/768 = 0.0365

### AR44
procedure_id: grim
evidence_anchor: text: §F.1 "make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: by seed 0.036 to 0.061; fraction of the 768 samples per network (Table 9)
assumptions: highest per-seed share at h = 4, taken over one network of 768 samples (Table 9), an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 47 gives 47/768 = 0.0612, which rounds to 0.061
comparison_rule: the reported mean 0.061 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0605 <= mean <= 0.0615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 47; adjacent sums 46/768 = 0.0599; 47/768 = 0.0612

### AR45
procedure_id: grim
evidence_anchor: text: §F.1 "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5" "of all 2304 samples"
reported_inputs: 0.067; of all 2304 samples; at h = 6
assumptions: share of the 2304 samples at h = 6 that are both off-support and not copies at cosine 0.5, an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 154 gives 154/2304 = 0.0668, which rounds to 0.067
comparison_rule: the reported mean 0.067 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0665 <= mean <= 0.0675 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 154; adjacent sums 154/2304 = 0.0668; 155/2304 = 0.0673

### AR46
procedure_id: grim
evidence_anchor: text: §F.1 "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5" "of all 2304 samples"
reported_inputs: by seed 0.049 to 0.083; fraction of the 768 samples per network (Table 9)
assumptions: lowest per-seed share at h = 6, taken over one network of 768 samples (Table 9), an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 38 gives 38/768 = 0.0495, which rounds to 0.049
comparison_rule: the reported mean 0.049 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0485 <= mean <= 0.0495 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 38; adjacent sums 37/768 = 0.0482; 38/768 = 0.0495

### AR47
procedure_id: grim
evidence_anchor: text: §F.1 "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5" "of all 2304 samples"
reported_inputs: by seed 0.049 to 0.083; fraction of the 768 samples per network (Table 9)
assumptions: highest per-seed share at h = 6, taken over one network of 768 samples (Table 9), an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 64 gives 64/768 = 0.0833, which rounds to 0.083
comparison_rule: the reported mean 0.083 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0825 <= mean <= 0.0835 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 64; adjacent sums 63/768 = 0.0820; 64/768 = 0.0833

### AR48
procedure_id: grim
evidence_anchor: text: §F.1 "and 0.074 ([0.064, 0.086]) and 0.116 ([0.103, 0.130]) at 0.608" "of all 2304 samples"
reported_inputs: 0.074; of all 2304 samples; h = 4; at 0.608
assumptions: share of the 2304 samples at h = 4 that are both off-support and not copies at the 0.608 threshold, an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 170 gives 170/2304 = 0.0738, which rounds to 0.074
comparison_rule: the reported mean 0.074 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0735 <= mean <= 0.0745 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 170; adjacent sums 170/2304 = 0.0738; 171/2304 = 0.0742

### AR49
procedure_id: grim
evidence_anchor: text: §F.1 "and 0.074 ([0.064, 0.086]) and 0.116 ([0.103, 0.130]) at 0.608" "of all 2304 samples"
reported_inputs: 0.116; of all 2304 samples; h = 6; at 0.608
assumptions: share of the 2304 samples at h = 6 that are both off-support and not copies at the 0.608 threshold, an unweighted mean of 2304 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2304 integer responses on [0,1] must be an integer sum divided by 2304; candidate sums range over [0,2304]
derived_value_or_range: sum 267 gives 267/2304 = 0.1159, which rounds to 0.116
comparison_rule: the reported mean 0.116 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1155 <= mean <= 0.1165 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 267; adjacent sums 267/2304 = 0.1159; 268/2304 = 0.1163

### AR50
procedure_id: grim
evidence_anchor: text: §F.1 "14, 17 and 24 of the off-support test images (0.0014 to 0.0024) have cosine above 0.5 to the pair’s pixel average"
reported_inputs: 14, 17 and 24 of the off-support test images (0.0014 to 0.0024)
assumptions: lowest per-draw share of off-support test images with cosine above 0.5 to the pair pixel average and higher than to either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper prints the counts but not the number of off-support test images per draw
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR51
procedure_id: grim
evidence_anchor: text: §F.1 "14, 17 and 24 of the off-support test images (0.0014 to 0.0024) have cosine above 0.5 to the pair’s pixel average"
reported_inputs: 14, 17 and 24 of the off-support test images (0.0014 to 0.0024)
assumptions: highest per-draw share of off-support test images with cosine above 0.5 to the pair pixel average and higher than to either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper prints the counts but not the number of off-support test images per draw
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR52
procedure_id: grim
evidence_anchor: text: §F.1 "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint"
reported_inputs: 0.455 to 0.465 of the test images
assumptions: lower end of the shares of test images nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not state the number of test images each share is taken over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR53
procedure_id: grim
evidence_anchor: text: §F.1 "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint"
reported_inputs: 0.455 to 0.465 of the test images
assumptions: upper end of the shares of test images nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not state the number of test images each share is taken over
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR54
procedure_id: grim
evidence_anchor: text: §F.1 "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the off-support samples" "389 and 622 of 2304"
reported_inputs: 0.290; 389 and 622 of 2304; h = 4
assumptions: share of the 389 off-support second-pass samples at h = 4 nearer the pair average than either endpoint without the cosine floor, an unweighted mean of 389 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 113 gives 113/389 = 0.2905, which rounds to 0.290
comparison_rule: the reported mean 0.290 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2895 <= mean <= 0.2905 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 113; adjacent sums 112/389 = 0.2879; 113/389 = 0.2905

### AR55
procedure_id: grim
evidence_anchor: text: §F.1 "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the off-support samples" "389 and 622 of 2304"
reported_inputs: 0.318; 389 and 622 of 2304; h = 6
assumptions: share of the 622 off-support second-pass samples at h = 6 nearer the pair average than either endpoint without the cosine floor, an unweighted mean of 622 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 198 gives 198/622 = 0.3183, which rounds to 0.318
comparison_rule: the reported mean 0.318 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3175 <= mean <= 0.3185 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 198; adjacent sums 197/622 = 0.3167; 198/622 = 0.3183

### AR56
procedure_id: grim
evidence_anchor: text: §F.1 "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the off-support samples clear it" "389 and 622 of 2304"
reported_inputs: 0.645; 389 and 622 of 2304; h = 4
assumptions: share of the 389 off-support second-pass samples at h = 4 whose cosine to the pair pixel average clears 0.5, an unweighted mean of 389 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 251 gives 251/389 = 0.6452, which rounds to 0.645
comparison_rule: the reported mean 0.645 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6445 <= mean <= 0.6455 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 251; adjacent sums 250/389 = 0.6427; 251/389 = 0.6452

### AR57
procedure_id: grim
evidence_anchor: text: §F.1 "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the off-support samples clear it" "389 and 622 of 2304"
reported_inputs: 0.641; 389 and 622 of 2304; h = 6
assumptions: share of the 622 off-support second-pass samples at h = 6 whose cosine to the pair pixel average clears 0.5, an unweighted mean of 622 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 399 gives 399/622 = 0.6415, which rounds to 0.641
comparison_rule: the reported mean 0.641 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6405 <= mean <= 0.6415 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 399; adjacent sums 398/622 = 0.6399; 399/622 = 0.6415

### AR58
procedure_id: grim
evidence_anchor: text: §F.1 "against 0.007 to 0.008 of the off-support test images"
reported_inputs: 0.007 to 0.008 of the off-support test images
assumptions: lower end of the per-draw shares of off-support test images that clear the cosine floor of 0.5, a proportion of binary outcomes on a 0-1 scale; the paper does not print the number of off-support test images per draw
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR59
procedure_id: grim
evidence_anchor: text: §F.1 "against 0.007 to 0.008 of the off-support test images"
reported_inputs: 0.007 to 0.008 of the off-support test images
assumptions: upper end of the per-draw shares of off-support test images that clear the cosine floor of 0.5, a proportion of binary outcomes on a 0-1 scale; the paper does not print the number of off-support test images per draw
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR60
procedure_id: grim
evidence_anchor: text: §F.1 "and of those that clear it 0.263 ([0.212, 0.321]) and 0.266 ([0.225, 0.311]) of the samples and 0.197 to 0.300 of the test images"
reported_inputs: 0.263; of those that clear it
assumptions: first of the two printed shares, among off-support samples that clear the cosine floor, of those nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not print how many samples clear the floor
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR61
procedure_id: grim
evidence_anchor: text: §F.1 "and of those that clear it 0.263 ([0.212, 0.321]) and 0.266 ([0.225, 0.311]) of the samples and 0.197 to 0.300 of the test images"
reported_inputs: 0.266; of those that clear it
assumptions: second of the two printed shares, among off-support samples that clear the cosine floor, of those nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not print how many samples clear the floor
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR62
procedure_id: grim
evidence_anchor: text: §F.1 "and of those that clear it 0.263 ([0.212, 0.321]) and 0.266 ([0.225, 0.311]) of the samples and 0.197 to 0.300 of the test images"
reported_inputs: 0.197 to 0.300 of the test images
assumptions: lower end of the shares, among off-support test images that clear the cosine floor, of those nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not print how many test images clear the floor
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR63
procedure_id: grim
evidence_anchor: text: §F.1 "and of those that clear it 0.263 ([0.212, 0.321]) and 0.266 ([0.225, 0.311]) of the samples and 0.197 to 0.300 of the test images"
reported_inputs: 0.197 to 0.300 of the test images
assumptions: upper end of the shares, among off-support test images that clear the cosine floor, of those nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not print how many test images clear the floor
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR64
procedure_id: grim
evidence_anchor: text: §F.1 "At 0.608, 23, 20 and 19 test images clear the floor" "against 0.235 and 0.251 of the samples that clear it"
reported_inputs: 0.235 and 0.251 of the samples that clear it; at 0.608
assumptions: first of the two printed shares, among off-support samples that clear the 0.608 floor, of those nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not print how many samples clear the floor
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR65
procedure_id: grim
evidence_anchor: text: §F.1 "At 0.608, 23, 20 and 19 test images clear the floor" "against 0.235 and 0.251 of the samples that clear it"
reported_inputs: 0.235 and 0.251 of the samples that clear it; at 0.608
assumptions: second of the two printed shares, among off-support samples that clear the 0.608 floor, of those nearer the pair average than either endpoint, a proportion of binary outcomes on a 0-1 scale; the paper does not print how many samples clear the floor
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR66
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column off-support
reported_inputs: 0.155–0.177; Off-support: fraction of the 768 samples per network; ranges over three seeds
assumptions: lower end of the per-network off-support fraction at h = 4, an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 119 gives 119/768 = 0.1549, which rounds to 0.155
comparison_rule: the reported mean 0.155 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1545 <= mean <= 0.1555 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 119; adjacent sums 119/768 = 0.1549; 120/768 = 0.1563

### AR67
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column off-support
reported_inputs: 0.155–0.177; Off-support: fraction of the 768 samples per network; ranges over three seeds
assumptions: upper end of the per-network off-support fraction at h = 4, an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 136 gives 136/768 = 0.1771, which rounds to 0.177
comparison_rule: the reported mean 0.177 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1765 <= mean <= 0.1775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 136; adjacent sums 135/768 = 0.1758; 136/768 = 0.1771

### AR68
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column pair midpoint, 1/3
reported_inputs: 0.000; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: the one printed per-seed fraction of off-support samples near the target of column pair midpoint, 1/3 at h = 4, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR69
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column pair midpoint, 1/2
reported_inputs: 0.007–0.029; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: lower end of the per-seed fraction of off-support samples near the target of column pair midpoint, 1/2 at h = 4, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR70
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column pair midpoint, 1/2
reported_inputs: 0.007–0.029; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: upper end of the per-seed fraction of off-support samples near the target of column pair midpoint, 1/2 at h = 4, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR71
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column hull, 1/3
reported_inputs: 0.21–0.37; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: lower end of the per-seed fraction of off-support samples near the target of column hull, 1/3 at h = 4, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR72
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column hull, 1/3
reported_inputs: 0.21–0.37; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: upper end of the per-seed fraction of off-support samples near the target of column hull, 1/3 at h = 4, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR73
procedure_id: grim
evidence_anchor: table: Table 9, row h = 4, column label average, 1/3
reported_inputs: 0.000; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: the one printed per-seed fraction of off-support samples near the target of column label average, 1/3 at h = 4, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR74
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column off-support
reported_inputs: 0.260–0.281; Off-support: fraction of the 768 samples per network; ranges over three seeds
assumptions: lower end of the per-network off-support fraction at h = 6, an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 200 gives 200/768 = 0.2604, which rounds to 0.260
comparison_rule: the reported mean 0.260 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2595 <= mean <= 0.2605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 200; adjacent sums 199/768 = 0.2591; 200/768 = 0.2604

### AR75
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column off-support
reported_inputs: 0.260–0.281; Off-support: fraction of the 768 samples per network; ranges over three seeds
assumptions: upper end of the per-network off-support fraction at h = 6, an unweighted mean of 768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 216 gives 216/768 = 0.2813, which rounds to 0.281
comparison_rule: the reported mean 0.281 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2805 <= mean <= 0.2815 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 216; adjacent sums 215/768 = 0.2799; 216/768 = 0.2813

### AR76
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column pair midpoint, 1/3
reported_inputs: 0.000–0.005; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: lower end of the per-seed fraction of off-support samples near the target of column pair midpoint, 1/3 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR77
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column pair midpoint, 1/3
reported_inputs: 0.000–0.005; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: upper end of the per-seed fraction of off-support samples near the target of column pair midpoint, 1/3 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR78
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column pair midpoint, 1/2
reported_inputs: 0.014–0.019; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: lower end of the per-seed fraction of off-support samples near the target of column pair midpoint, 1/2 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR79
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column pair midpoint, 1/2
reported_inputs: 0.014–0.019; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: upper end of the per-seed fraction of off-support samples near the target of column pair midpoint, 1/2 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR80
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column hull, 1/3
reported_inputs: 0.13–0.27; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: lower end of the per-seed fraction of off-support samples near the target of column hull, 1/3 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR81
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column hull, 1/3
reported_inputs: 0.13–0.27; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: upper end of the per-seed fraction of off-support samples near the target of column hull, 1/3 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR82
procedure_id: grim
evidence_anchor: table: Table 9, row h = 6, column label average, 1/3
reported_inputs: 0.000; Other columns: fraction of the off-support samples near each target; ranges over three seeds
assumptions: the one printed per-seed fraction of off-support samples near the target of column label average, 1/3 at h = 6, a proportion of binary outcomes on a 0-1 scale; the paper does not print the per-seed number of off-support samples
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR83
procedure_id: grim
evidence_anchor: text: §F.2 "and 4096 Gaussian sources, the same fixed-step scheme agrees with the exact basin" "no source ends at the midpoint, except 0.049 at w = 1.1 wc with 512 steps"
reported_inputs: 4096 Gaussian sources; except 0.049 at w = 1.1 wc with 512 steps
assumptions: fraction of the 4096 Gaussian sources of the positive control ending at the midpoint under the fixed-step scheme in the blow-up coordinate at w = 1.1 wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 199 gives 199/4096 = 0.0486, which rounds to 0.049
comparison_rule: the reported mean 0.049 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0485 <= mean <= 0.0495 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 199; adjacent sums 200/4096 = 0.0488; 201/4096 = 0.0491

### AR84
procedure_id: grim
evidence_anchor: text: §F.2 "917 of 4096 pair–source combinations (0.224) over the eight pairs selected for their margin"
reported_inputs: 917 of 4096 pair–source combinations (0.224)
assumptions: fraction of the 4096 pair–source combinations of the eight selected CIFAR-10 pairs reaching the midpoint at 2wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 916 gives 916/4096 = 0.2236, which rounds to 0.224
comparison_rule: the reported mean 0.224 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2235 <= mean <= 0.2245 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 916; adjacent sums 917/4096 = 0.2239; 918/4096 = 0.2241

### AR85
procedure_id: grim
evidence_anchor: text: §F.2 "and 309 of 6144 (0.050) over the twelve random ones"
reported_inputs: 309 of 6144 (0.050)
assumptions: fraction of the 6144 pair–source combinations of the twelve random CIFAR-10 pairs reaching the midpoint at 2wc, an unweighted mean of 6144 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=6144 integer responses on [0,1] must be an integer sum divided by 6144; candidate sums range over [0,6144]
derived_value_or_range: sum 305 gives 305/6144 = 0.0496, which rounds to 0.050
comparison_rule: the reported mean 0.050 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0495 <= mean <= 0.0505 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 305; adjacent sums 307/6144 = 0.0500; 308/6144 = 0.0501

### AR86
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)"
reported_inputs: With 32768 sources; 0.131 of the mass at the centre at 2wc
assumptions: fraction of the 32768 Gaussian sources ending at the centre at 2wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 4277 gives 4277/32768 = 0.1305, which rounds to 0.131
comparison_rule: the reported mean 0.131 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1305 <= mean <= 0.1315 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 4277; adjacent sums 4292/32768 = 0.1310; 4293/32768 = 0.1310

### AR87
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)"
reported_inputs: With 32768 sources; 0.409 of the mass at the edge midpoints at 2wc
assumptions: fraction of the 32768 Gaussian sources ending at the edge midpoints at 2wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 13386 gives 13386/32768 = 0.4085, which rounds to 0.409
comparison_rule: the reported mean 0.409 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.4085 <= mean <= 0.4095 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 13386; adjacent sums 13402/32768 = 0.4090; 13403/32768 = 0.4090

### AR88
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)"
reported_inputs: With 32768 sources; 0.460 of the mass at the training atoms at 2wc
assumptions: fraction of the 32768 Gaussian sources ending at the training atoms at 2wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 15057 gives 15057/32768 = 0.4595, which rounds to 0.460
comparison_rule: the reported mean 0.460 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.4595 <= mean <= 0.4605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 15057; adjacent sums 15073/32768 = 0.4600; 15074/32768 = 0.4600

### AR89
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)" "0.681, 0.294 and 0.025 at 5wc, and 0.950, 0.050 and 0.0001 at 10wc"
reported_inputs: With 32768 sources; 0.681 at 5wc; order centre, edge midpoints, training atoms
assumptions: fraction of the 32768 Gaussian sources ending at the centre at 5wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 22299 gives 22299/32768 = 0.6805, which rounds to 0.681
comparison_rule: the reported mean 0.681 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6805 <= mean <= 0.6815 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 22299; adjacent sums 22315/32768 = 0.6810; 22316/32768 = 0.6810

### AR90
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)" "0.681, 0.294 and 0.025 at 5wc, and 0.950, 0.050 and 0.0001 at 10wc"
reported_inputs: With 32768 sources; 0.294 at 5wc; order centre, edge midpoints, training atoms
assumptions: fraction of the 32768 Gaussian sources ending at the edge midpoints at 5wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 9618 gives 9618/32768 = 0.2935, which rounds to 0.294
comparison_rule: the reported mean 0.294 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2935 <= mean <= 0.2945 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 9618; adjacent sums 9633/32768 = 0.2940; 9634/32768 = 0.2940

### AR91
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)" "0.681, 0.294 and 0.025 at 5wc, and 0.950, 0.050 and 0.0001 at 10wc"
reported_inputs: With 32768 sources; 0.025 at 5wc; order centre, edge midpoints, training atoms
assumptions: fraction of the 32768 Gaussian sources ending at the training atoms at 5wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 803 gives 803/32768 = 0.0245, which rounds to 0.025
comparison_rule: the reported mean 0.025 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0245 <= mean <= 0.0255 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 803; adjacent sums 819/32768 = 0.0250; 820/32768 = 0.0250

### AR92
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)" "0.681, 0.294 and 0.025 at 5wc, and 0.950, 0.050 and 0.0001 at 10wc"
reported_inputs: With 32768 sources; 0.950 at 10wc; order centre, edge midpoints, training atoms
assumptions: fraction of the 32768 Gaussian sources ending at the centre at 10wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 31114 gives 31114/32768 = 0.9495, which rounds to 0.950
comparison_rule: the reported mean 0.950 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9495 <= mean <= 0.9505 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 31114; adjacent sums 31129/32768 = 0.9500; 31130/32768 = 0.9500

### AR93
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)" "0.681, 0.294 and 0.025 at 5wc, and 0.950, 0.050 and 0.0001 at 10wc"
reported_inputs: With 32768 sources; 0.050 at 10wc; order centre, edge midpoints, training atoms
assumptions: fraction of the 32768 Gaussian sources ending at the edge midpoints at 10wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 1623 gives 1623/32768 = 0.0495, which rounds to 0.050
comparison_rule: the reported mean 0.050 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0495 <= mean <= 0.0505 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1623; adjacent sums 1638/32768 = 0.0500; 1639/32768 = 0.0500

### AR94
procedure_id: grim
evidence_anchor: text: §F.2 "With 32768 sources, each classified by the candidate it converges to (Algorithm 2), the exact flow ends 0.131, 0.409 and 0.460 of the mass" "at the centre, the edge midpoints and the training atoms at 2wc (Figure 1c)" "0.681, 0.294 and 0.025 at 5wc, and 0.950, 0.050 and 0.0001 at 10wc"
reported_inputs: With 32768 sources; 0.0001 at 10wc; order centre, edge midpoints, training atoms
assumptions: fraction of the 32768 Gaussian sources ending at the training atoms at 10wc, an unweighted mean of 32768 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=32768 integer responses on [0,1] must be an integer sum divided by 32768; candidate sums range over [0,32768]
derived_value_or_range: sum 2 gives 2/32768 = 0.00006, which rounds to 0.0001
comparison_rule: the reported mean 0.0001 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00005 <= mean <= 0.00015 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2; adjacent sums 3/32768 = 0.00009; 4/32768 = 0.00012

### AR95
procedure_id: grim
evidence_anchor: text: §F.2 "with the integration and the numbers of sources of Table 16" "these other blends take 0.954 of the mass of the simplex at 2 wc and 0.979 at 5 wc (and 0.002 at 1.1 wc)"
reported_inputs: 0.954 at 2 wc; sources 2048 (Table 16, simplex rows)
assumptions: fraction of the 2048 Gaussian sources of the simplex rows of Table 16 ending at centroids of other faces at 2 wc, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1953 gives 1953/2048 = 0.9536, which rounds to 0.954
comparison_rule: the reported mean 0.954 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9535 <= mean <= 0.9545 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1953; adjacent sums 1953/2048 = 0.9536; 1954/2048 = 0.9541

### AR96
procedure_id: grim
evidence_anchor: text: §F.2 "with the integration and the numbers of sources of Table 16" "these other blends take 0.954 of the mass of the simplex at 2 wc and 0.979 at 5 wc (and 0.002 at 1.1 wc)"
reported_inputs: 0.979 at 5 wc; sources 2048 (Table 16, simplex rows)
assumptions: fraction of the 2048 Gaussian sources of the simplex rows of Table 16 ending at centroids of other faces at 5 wc, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 2004 gives 2004/2048 = 0.9785, which rounds to 0.979
comparison_rule: the reported mean 0.979 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9785 <= mean <= 0.9795 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2004; adjacent sums 2004/2048 = 0.9785; 2005/2048 = 0.9790

### AR97
procedure_id: grim
evidence_anchor: text: §F.2 "with the integration and the numbers of sources of Table 16" "these other blends take 0.954 of the mass of the simplex at 2 wc and 0.979 at 5 wc (and 0.002 at 1.1 wc)"
reported_inputs: 0.002 at 1.1 wc; sources 2048 (Table 16, simplex rows)
assumptions: fraction of the 2048 Gaussian sources of the simplex rows of Table 16 ending at centroids of other faces at 1.1 wc, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 4 gives 4/2048 = 0.0020, which rounds to 0.002
comparison_rule: the reported mean 0.002 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0015 <= mean <= 0.0025 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 4; adjacent sums 4/2048 = 0.0020; 5/2048 = 0.0024

### AR98
procedure_id: grim
evidence_anchor: text: §F.2 "with the integration and the numbers of sources of Table 16" "0.895 and 0.754 of the rectangle at w = 1 and 5"
reported_inputs: 0.895 of the rectangle at w = 1; sources 2048 (Table 16, rectangle rows)
assumptions: fraction of the 2048 Gaussian sources of the rectangle rows of Table 16 ending at the midpoints of the long edges at w = 1, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1832 gives 1832/2048 = 0.8945, which rounds to 0.895
comparison_rule: the reported mean 0.895 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8945 <= mean <= 0.8955 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1832; adjacent sums 1832/2048 = 0.8945; 1833/2048 = 0.8950

### AR99
procedure_id: grim
evidence_anchor: text: §F.2 "with the integration and the numbers of sources of Table 16" "0.895 and 0.754 of the rectangle at w = 1 and 5"
reported_inputs: 0.754 of the rectangle at w = 5; sources 2048 (Table 16, rectangle rows)
assumptions: fraction of the 2048 Gaussian sources of the rectangle rows of Table 16 ending at the midpoints of the long edges at w = 5, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1544 gives 1544/2048 = 0.7539, which rounds to 0.754
comparison_rule: the reported mean 0.754 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7535 <= mean <= 0.7545 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1544; adjacent sums 1544/2048 = 0.7539; 1545/2048 = 0.7544

### AR100
procedure_id: grim
evidence_anchor: text: §F.2 Table 16 caption "on the triangle the edge midpoints" "take a further 0.42 and 0.29 of the mass at 2 and 5 wc"
reported_inputs: 0.42 and 0.29 of the mass at 2 and 5 wc; sources 2048 (Table 16, triangle rows)
assumptions: fraction of the 2048 Gaussian sources of the triangle rows of Table 16 ending at an edge midpoint at 2 wc, the paper stating that every endpoint of Table 16 is also classified by face, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 850 gives 850/2048 = 0.4150, which rounds to 0.42
comparison_rule: the reported mean 0.42 at 2 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.415 <= mean <= 0.425 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 850; adjacent sums 860/2048 = 0.4199; 861/2048 = 0.4204

### AR101
procedure_id: grim
evidence_anchor: text: §F.2 Table 16 caption "on the triangle the edge midpoints" "take a further 0.42 and 0.29 of the mass at 2 and 5 wc"
reported_inputs: 0.42 and 0.29 of the mass at 2 and 5 wc; sources 2048 (Table 16, triangle rows)
assumptions: fraction of the 2048 Gaussian sources of the triangle rows of Table 16 ending at an edge midpoint at 5 wc, the paper stating that every endpoint of Table 16 is also classified by face, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 584 gives 584/2048 = 0.2852, which rounds to 0.29
comparison_rule: the reported mean 0.29 at 2 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.285 <= mean <= 0.295 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 584; adjacent sums 593/2048 = 0.2896; 594/2048 = 0.2900

### AR102
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 0.5 wc, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR103
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 0.5 wc, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR104
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 0.9 wc, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR105
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 0.9 wc, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR106
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 1.1 wc, column τ̃ = 10^2
reported_inputs: 0.0015; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 3 gives 3/2048 = 0.00146, which rounds to 0.0015
comparison_rule: the reported mean 0.0015 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00145 <= mean <= 0.00155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3; adjacent sums 3/2048 = 0.00146; 4/2048 = 0.00195

### AR107
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 1.1 wc, column τ̃ = 10^4
reported_inputs: 0.0015; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 3 gives 3/2048 = 0.00146, which rounds to 0.0015
comparison_rule: the reported mean 0.0015 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00145 <= mean <= 0.00155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3; adjacent sums 3/2048 = 0.00146; 4/2048 = 0.00195

### AR108
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 2 wc, column τ̃ = 10^2
reported_inputs: 0.1406; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 288 gives 288/2048 = 0.14063, which rounds to 0.1406
comparison_rule: the reported mean 0.1406 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.14055 <= mean <= 0.14065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 288; adjacent sums 287/2048 = 0.14014; 288/2048 = 0.14063

### AR109
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 2 wc, column τ̃ = 10^4
reported_inputs: 0.1406; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 288 gives 288/2048 = 0.14063, which rounds to 0.1406
comparison_rule: the reported mean 0.1406 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.14055 <= mean <= 0.14065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 288; adjacent sums 287/2048 = 0.14014; 288/2048 = 0.14063

### AR110
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 5 wc, column τ̃ = 10^2
reported_inputs: 0.6777; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1388 gives 1388/2048 = 0.67773, which rounds to 0.6777
comparison_rule: the reported mean 0.6777 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.67765 <= mean <= 0.67775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1388; adjacent sums 1387/2048 = 0.67725; 1388/2048 = 0.67773

### AR111
procedure_id: grim
evidence_anchor: table: Table 16, row triangle w = 5 wc, column τ̃ = 10^4
reported_inputs: 0.6777; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1388 gives 1388/2048 = 0.67773, which rounds to 0.6777
comparison_rule: the reported mean 0.6777 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.67765 <= mean <= 0.67775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1388; adjacent sums 1387/2048 = 0.67725; 1388/2048 = 0.67773

### AR112
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 0.5 wc, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR113
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 0.5 wc, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR114
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 0.9 wc, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR115
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 0.9 wc, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR116
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 1.1 wc, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR117
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 1.1 wc, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR118
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 2 wc, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR119
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 2 wc, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR120
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 5 wc, column τ̃ = 10^2
reported_inputs: 0.0205; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 42 gives 42/2048 = 0.02051, which rounds to 0.0205
comparison_rule: the reported mean 0.0205 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.02045 <= mean <= 0.02055 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 42; adjacent sums 41/2048 = 0.02002; 42/2048 = 0.02051

### AR121
procedure_id: grim
evidence_anchor: table: Table 16, row simplex w = 5 wc, column τ̃ = 10^4
reported_inputs: 0.0205; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 42 gives 42/2048 = 0.02051, which rounds to 0.0205
comparison_rule: the reported mean 0.0205 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.02045 <= mean <= 0.02055 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 42; adjacent sums 41/2048 = 0.02002; 42/2048 = 0.02051

### AR122
procedure_id: grim
evidence_anchor: table: Table 16, row rectangle w = 1, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR123
procedure_id: grim
evidence_anchor: table: Table 16, row rectangle w = 1, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.00000; 1/2048 = 0.00049

### AR124
procedure_id: grim
evidence_anchor: table: Table 16, row rectangle w = 5, column τ̃ = 10^2
reported_inputs: 0.2461; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 504 gives 504/2048 = 0.24609, which rounds to 0.2461
comparison_rule: the reported mean 0.2461 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.24605 <= mean <= 0.24615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 504; adjacent sums 504/2048 = 0.24609; 505/2048 = 0.24658

### AR125
procedure_id: grim
evidence_anchor: table: Table 16, row rectangle w = 5, column τ̃ = 10^4
reported_inputs: 0.2461; sources: 2048
assumptions: fraction of the row's 2048 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 504 gives 504/2048 = 0.24609, which rounds to 0.2461
comparison_rule: the reported mean 0.2461 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.24605 <= mean <= 0.24615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 504; adjacent sums 504/2048 = 0.24609; 505/2048 = 0.24658

### AR126
procedure_id: grim
evidence_anchor: table: Table 16, row box w = 1, column τ̃ = 10^2
reported_inputs: 0.0000; sources: 512
assumptions: fraction of the row's 512 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 0 gives 0/512 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/512 = 0.00000; 1/512 = 0.00195

### AR127
procedure_id: grim
evidence_anchor: table: Table 16, row box w = 1, column τ̃ = 10^4
reported_inputs: 0.0000; sources: 512
assumptions: fraction of the row's 512 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 0 gives 0/512 = 0.00000, which rounds to 0.0000
comparison_rule: the reported mean 0.0000 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.00005 <= mean <= 0.00005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/512 = 0.00000; 1/512 = 0.00195

### AR128
procedure_id: grim
evidence_anchor: table: Table 16, row box w = 5, column τ̃ = 10^2
reported_inputs: 0.0039; sources: 512
assumptions: fraction of the row's 512 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^2, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 2 gives 2/512 = 0.00391, which rounds to 0.0039
comparison_rule: the reported mean 0.0039 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00385 <= mean <= 0.00395 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2; adjacent sums 1/512 = 0.00195; 2/512 = 0.00391

### AR129
procedure_id: grim
evidence_anchor: table: Table 16, row box w = 5, column τ̃ = 10^4
reported_inputs: 0.0020; sources: 512
assumptions: fraction of the row's 512 Gaussian sources whose profile stays in |ξ| < 5 at fast time τ̃ = 10^4, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 1 gives 1/512 = 0.00195, which rounds to 0.0020
comparison_rule: the reported mean 0.0020 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00195 <= mean <= 0.00205 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1; adjacent sums 1/512 = 0.00195; 2/512 = 0.00391

### AR130
procedure_id: grim
evidence_anchor: text: §F.2 "where it is still rising in one data-predicting seed at 5wc (0.680 to 0.735)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: (0.680 to 0.735); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of one data-predicting seed on the triangle at 5wc at the earlier cutoff ε = 10^-3, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1392 gives 1392/2048 = 0.6797, which rounds to 0.680
comparison_rule: the reported mean 0.680 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6795 <= mean <= 0.6805 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1392; adjacent sums 1392/2048 = 0.6797; 1393/2048 = 0.6802

### AR131
procedure_id: grim
evidence_anchor: text: §F.2 "where it is still rising in one data-predicting seed at 5wc (0.680 to 0.735)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: (0.680 to 0.735); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of the same data-predicting seed on the triangle at 5wc at the reported cutoff ε = 10^-5, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1505 gives 1505/2048 = 0.7349, which rounds to 0.735
comparison_rule: the reported mean 0.735 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7345 <= mean <= 0.7355 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1505; adjacent sums 1505/2048 = 0.7349; 1506/2048 = 0.7354

### AR132
procedure_id: grim
evidence_anchor: text: §F.2 "at B = 1 all five seeds give 0.877–0.885 at 5wc and four give 0.299–0.406 at 2wc while one gives 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.877–0.885 at 5wc; 0.299–0.406 at 2wc; one gives 0; first 2048 of 16384 shared Gaussian sources
assumptions: lowest of the five per-seed occupancies at B = 1, 5wc of the velocity network with the rescaled input, the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1796 gives 1796/2048 = 0.8770, which rounds to 0.877
comparison_rule: the reported mean 0.877 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8765 <= mean <= 0.8775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1796; adjacent sums 1796/2048 = 0.8770; 1797/2048 = 0.8774

### AR133
procedure_id: grim
evidence_anchor: text: §F.2 "at B = 1 all five seeds give 0.877–0.885 at 5wc and four give 0.299–0.406 at 2wc while one gives 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.877–0.885 at 5wc; 0.299–0.406 at 2wc; one gives 0; first 2048 of 16384 shared Gaussian sources
assumptions: highest of the five per-seed occupancies at B = 1, 5wc of the velocity network with the rescaled input, the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1812 gives 1812/2048 = 0.8848, which rounds to 0.885
comparison_rule: the reported mean 0.885 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8845 <= mean <= 0.8855 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1812; adjacent sums 1812/2048 = 0.8848; 1813/2048 = 0.8853

### AR134
procedure_id: grim
evidence_anchor: text: §F.2 "at B = 1 all five seeds give 0.877–0.885 at 5wc and four give 0.299–0.406 at 2wc while one gives 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.877–0.885 at 5wc; 0.299–0.406 at 2wc; one gives 0; first 2048 of 16384 shared Gaussian sources
assumptions: lowest of the four matching per-seed occupancies at B = 1, 2wc of the velocity network with the rescaled input, the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 612 gives 612/2048 = 0.2988, which rounds to 0.299
comparison_rule: the reported mean 0.299 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2985 <= mean <= 0.2995 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 612; adjacent sums 612/2048 = 0.2988; 613/2048 = 0.2993

### AR135
procedure_id: grim
evidence_anchor: text: §F.2 "at B = 1 all five seeds give 0.877–0.885 at 5wc and four give 0.299–0.406 at 2wc while one gives 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.877–0.885 at 5wc; 0.299–0.406 at 2wc; one gives 0; first 2048 of 16384 shared Gaussian sources
assumptions: highest of the four matching per-seed occupancies at B = 1, 2wc of the velocity network with the rescaled input, the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 831 gives 831/2048 = 0.4058, which rounds to 0.406
comparison_rule: the reported mean 0.406 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.4055 <= mean <= 0.4065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 831; adjacent sums 831/2048 = 0.4058; 832/2048 = 0.4063

### AR136
procedure_id: grim
evidence_anchor: text: §F.2 "at B = 1 all five seeds give 0.877–0.885 at 5wc and four give 0.299–0.406 at 2wc while one gives 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.877–0.885 at 5wc; 0.299–0.406 at 2wc; one gives 0; first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of the fifth seed at B = 1, 2wc of the velocity network with the rescaled input, the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.0000, which rounds to 0
comparison_rule: the reported mean 0 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.5 <= mean <= 0.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.0000; 1/2048 = 0.0005

### AR137
procedure_id: grim
evidence_anchor: text: §F.2 "On the triangle four of five seeds match the exact probabilities at the centre (0.687–0.735 against 0.673 at 5wc, 0.948–0.971 against 0.952 at 10wc)" "and one fails (0.055 and 0.013)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.687–0.735 at 5wc; 0.948–0.971 at 10wc; one fails (0.055 and 0.013); first 2048 of 16384 shared Gaussian sources
assumptions: lowest of the four matching per-seed occupancies at 5wc of the velocity network with the rescaled input on the triangle, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1406 gives 1406/2048 = 0.6865, which rounds to 0.687
comparison_rule: the reported mean 0.687 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6865 <= mean <= 0.6875 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1406; adjacent sums 1406/2048 = 0.6865; 1407/2048 = 0.6870

### AR138
procedure_id: grim
evidence_anchor: text: §F.2 "On the triangle four of five seeds match the exact probabilities at the centre (0.687–0.735 against 0.673 at 5wc, 0.948–0.971 against 0.952 at 10wc)" "and one fails (0.055 and 0.013)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.687–0.735 at 5wc; 0.948–0.971 at 10wc; one fails (0.055 and 0.013); first 2048 of 16384 shared Gaussian sources
assumptions: highest of the four matching per-seed occupancies at 5wc of the velocity network with the rescaled input on the triangle, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1505 gives 1505/2048 = 0.7349, which rounds to 0.735
comparison_rule: the reported mean 0.735 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7345 <= mean <= 0.7355 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1505; adjacent sums 1505/2048 = 0.7349; 1506/2048 = 0.7354

### AR139
procedure_id: grim
evidence_anchor: text: §F.2 "On the triangle four of five seeds match the exact probabilities at the centre (0.687–0.735 against 0.673 at 5wc, 0.948–0.971 against 0.952 at 10wc)" "and one fails (0.055 and 0.013)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.687–0.735 at 5wc; 0.948–0.971 at 10wc; one fails (0.055 and 0.013); first 2048 of 16384 shared Gaussian sources
assumptions: lowest of the four matching per-seed occupancies at 10wc of the velocity network with the rescaled input on the triangle, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1941 gives 1941/2048 = 0.9478, which rounds to 0.948
comparison_rule: the reported mean 0.948 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9475 <= mean <= 0.9485 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1941; adjacent sums 1941/2048 = 0.9478; 1942/2048 = 0.9482

### AR140
procedure_id: grim
evidence_anchor: text: §F.2 "On the triangle four of five seeds match the exact probabilities at the centre (0.687–0.735 against 0.673 at 5wc, 0.948–0.971 against 0.952 at 10wc)" "and one fails (0.055 and 0.013)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.687–0.735 at 5wc; 0.948–0.971 at 10wc; one fails (0.055 and 0.013); first 2048 of 16384 shared Gaussian sources
assumptions: highest of the four matching per-seed occupancies at 10wc of the velocity network with the rescaled input on the triangle, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1988 gives 1988/2048 = 0.9707, which rounds to 0.971
comparison_rule: the reported mean 0.971 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9705 <= mean <= 0.9715 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1988; adjacent sums 1988/2048 = 0.9707; 1989/2048 = 0.9712

### AR141
procedure_id: grim
evidence_anchor: text: §F.2 "On the triangle four of five seeds match the exact probabilities at the centre (0.687–0.735 against 0.673 at 5wc, 0.948–0.971 against 0.952 at 10wc)" "and one fails (0.055 and 0.013)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.687–0.735 at 5wc; 0.948–0.971 at 10wc; one fails (0.055 and 0.013); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of the failing seed at 5wc of the velocity network with the rescaled input on the triangle, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 112 gives 112/2048 = 0.0547, which rounds to 0.055
comparison_rule: the reported mean 0.055 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0545 <= mean <= 0.0555 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 112; adjacent sums 112/2048 = 0.0547; 113/2048 = 0.0552

### AR142
procedure_id: grim
evidence_anchor: text: §F.2 "On the triangle four of five seeds match the exact probabilities at the centre (0.687–0.735 against 0.673 at 5wc, 0.948–0.971 against 0.952 at 10wc)" "and one fails (0.055 and 0.013)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.687–0.735 at 5wc; 0.948–0.971 at 10wc; one fails (0.055 and 0.013); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of the failing seed at 10wc of the velocity network with the rescaled input on the triangle, the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 26 gives 26/2048 = 0.0127, which rounds to 0.013
comparison_rule: the reported mean 0.013 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0125 <= mean <= 0.0135 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 26; adjacent sums 26/2048 = 0.0127; 27/2048 = 0.0132

### AR143
procedure_id: grim
evidence_anchor: text: §F.2 "at B = 1 and 2wc one seed places 0.415 and the others none" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.415; first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of one seed of the data-predicting network without the rescaled input at B = 1, 2wc, the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 849 gives 849/2048 = 0.4146, which rounds to 0.415
comparison_rule: the reported mean 0.415 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.4145 <= mean <= 0.4155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 849; adjacent sums 849/2048 = 0.4146; 850/2048 = 0.4150

### AR144
procedure_id: grim
evidence_anchor: text: §F.2 "the two solver tolerances disagree on the endpoint class of 4% and 27% of the sources already at w = 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 4% and 27% of the sources; first 2048 of 16384 shared Gaussian sources
assumptions: first printed percentage of the 2048 integrated cfm_x_a sources whose endpoint class differs between the two solver tolerances at w = 0, an unweighted mean of 2048 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=2048 integer responses on [0,100] must be an integer sum divided by 2048; candidate sums range over [0,204800]
derived_value_or_range: sum 7168 gives 7168/2048 = 3.5000, which rounds to 4
comparison_rule: the reported mean 4 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 3.5 <= mean <= 4.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 7168; adjacent sums 8192/2048 = 4.0000; 8193/2048 = 4.0005

### AR145
procedure_id: grim
evidence_anchor: text: §F.2 "the two solver tolerances disagree on the endpoint class of 4% and 27% of the sources already at w = 0" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 4% and 27% of the sources; first 2048 of 16384 shared Gaussian sources
assumptions: second printed percentage of the 2048 integrated cfm_x_a sources whose endpoint class differs between the two solver tolerances at w = 0, an unweighted mean of 2048 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=2048 integer responses on [0,100] must be an integer sum divided by 2048; candidate sums range over [0,204800]
derived_value_or_range: sum 54272 gives 54272/2048 = 26.5000, which rounds to 27
comparison_rule: the reported mean 27 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 26.5 <= mean <= 27.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 54272; adjacent sums 55296/2048 = 27.0000; 55297/2048 = 27.0005

### AR146
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy at the centre of the first cfm_x_sq seed at 5wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1470 gives 1470/2048 = 0.7178, which rounds to 0.718
comparison_rule: the reported mean 0.718 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7175 <= mean <= 0.7185 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1470; adjacent sums 1470/2048 = 0.7178; 1471/2048 = 0.7183

### AR147
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy at the centre of the second cfm_x_sq seed at 5wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1673 gives 1673/2048 = 0.8169, which rounds to 0.817
comparison_rule: the reported mean 0.817 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8165 <= mean <= 0.8175 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1673; adjacent sums 1673/2048 = 0.8169; 1674/2048 = 0.8174

### AR148
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy at the centre of the third cfm_x_sq seed at 5wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1529 gives 1529/2048 = 0.7466, which rounds to 0.747
comparison_rule: the reported mean 0.747 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7465 <= mean <= 0.7475 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1529; adjacent sums 1529/2048 = 0.7466; 1530/2048 = 0.7471

### AR149
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)
assumptions: exact composite of the three cell fields at the centre at 5wc(BQ), a proportion of sources ending at the centre on a 0-1 scale; the paper does not state how many sources this exact value is computed on
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR150
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: lowest per-seed cfm_x_sq occupancy at the centre at 10wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 2013 gives 2013/2048 = 0.9829, which rounds to 0.983
comparison_rule: the reported mean 0.983 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9825 <= mean <= 0.9835 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2013; adjacent sums 2013/2048 = 0.9829; 2014/2048 = 0.9834

### AR151
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: highest per-seed cfm_x_sq occupancy at the centre at 10wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 2025 gives 2025/2048 = 0.9888, which rounds to 0.989
comparison_rule: the reported mean 0.989 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9885 <= mean <= 0.9895 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2025; adjacent sums 2025/2048 = 0.9888; 2026/2048 = 0.9893

### AR152
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)
assumptions: exact composite of the three cell fields at the centre at 10wc(BQ), a proportion of sources ending at the centre on a 0-1 scale; the paper does not state how many sources this exact value is computed on
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR153
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy at the centre of the first cfm_x_sq seed at 2wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 276 gives 276/2048 = 0.1348, which rounds to 0.135
comparison_rule: the reported mean 0.135 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1345 <= mean <= 0.1355 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 276; adjacent sums 276/2048 = 0.1348; 277/2048 = 0.1353

### AR154
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy at the centre of the second cfm_x_sq seed at 2wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 462 gives 462/2048 = 0.2256, which rounds to 0.226
comparison_rule: the reported mean 0.226 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2255 <= mean <= 0.2265 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 462; adjacent sums 462/2048 = 0.2256; 463/2048 = 0.2261

### AR155
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ); first 2048 of 16384 shared Gaussian sources
assumptions: occupancy at the centre of the third cfm_x_sq seed at 2wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the centre, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 0 gives 0/2048 = 0.0000, which rounds to 0
comparison_rule: the reported mean 0 at 0 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.5 <= mean <= 0.5 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/2048 = 0.0000; 1/2048 = 0.0005

### AR156
procedure_id: grim
evidence_anchor: text: §F.2 "0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ), 0.983 to 0.989 against 0.972 at 10wc(BQ), and 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)"
reported_inputs: 0.718, 0.817 and 0.747 against 0.757 at 5wc(BQ); 0.983 to 0.989 against 0.972 at 10wc(BQ); 0.135, 0.226 and 0 against 0.179 at 2wc(BQ)
assumptions: exact composite of the three cell fields at the centre at 2wc(BQ), a proportion of sources ending at the centre on a 0-1 scale; the paper does not state how many sources this exact value is computed on
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR157
procedure_id: grim
evidence_anchor: text: §F.2 "but only 0.14 to 0.64 of the sources end within 0.05 of an atom at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.14 to 0.64 of the sources; first 2048 of 16384 shared Gaussian sources
assumptions: lowest per-seed fraction of the 2048 integrated sources of single-label guidance (cfm_x_sq) ending within 0.05 of an atom at 2wc(BQ), an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 277 gives 277/2048 = 0.1353, which rounds to 0.14
comparison_rule: the reported mean 0.14 at 2 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.135 <= mean <= 0.145 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 277; adjacent sums 286/2048 = 0.1396; 287/2048 = 0.1401

### AR158
procedure_id: grim
evidence_anchor: text: §F.2 "but only 0.14 to 0.64 of the sources end within 0.05 of an atom at 2wc(BQ)" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.14 to 0.64 of the sources; first 2048 of 16384 shared Gaussian sources
assumptions: highest per-seed fraction of the 2048 integrated sources of single-label guidance (cfm_x_sq) ending within 0.05 of an atom at 2wc(BQ), an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1301 gives 1301/2048 = 0.6353, which rounds to 0.64
comparison_rule: the reported mean 0.64 at 2 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.635 <= mean <= 0.645 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1301; adjacent sums 1310/2048 = 0.6396; 1311/2048 = 0.6401

### AR159
procedure_id: grim
evidence_anchor: text: §F.2 "one seed places 0.92 of its sources at the midpoint" "Composites are integrated from the first 2048 of 16384 shared Gaussian sources"
reported_inputs: 0.92 of its sources; first 2048 of 16384 shared Gaussian sources
assumptions: occupancy of one cfm_x_sq single-label guidance seed at 10wc(BQ), the fraction of the 2048 integrated sources within 0.05 of the midpoint, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1874 gives 1874/2048 = 0.9150, which rounds to 0.92
comparison_rule: the reported mean 0.92 at 2 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.915 <= mean <= 0.925 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1874; adjacent sums 1884/2048 = 0.9199; 1885/2048 = 0.9204

### AR160
procedure_id: grim
evidence_anchor: text: §F.2 "out of 4096 pair–source combinations per strength, the midpoint counts are 109, 917, 2075 and 2608" "Thus the measured fraction increases from 0.224 at 2wc to 0.637 at 10wc"
reported_inputs: out of 4096 pair–source combinations per strength; 2608; 0.637 at 10wc
assumptions: fraction of the 4096 pair–source combinations of the eight selected CIFAR-10 pairs reaching the midpoint at 10wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 2608 gives 2608/4096 = 0.6367, which rounds to 0.637
comparison_rule: the reported mean 0.637 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6365 <= mean <= 0.6375 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2608; adjacent sums 2609/4096 = 0.6370; 2610/4096 = 0.6372

### AR161
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.037; first pair; w/wc = 1.1; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the first near-duplicate pair at w/wc = 1.1, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 19 gives 19/512 = 0.0371, which rounds to 0.037
comparison_rule: the reported mean 0.037 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0365 <= mean <= 0.0375 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 19; adjacent sums 18/512 = 0.0352; 19/512 = 0.0371

### AR162
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.125; first pair; w/wc = 2; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the first near-duplicate pair at w/wc = 2, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 64 gives 64/512 = 0.1250, which rounds to 0.125
comparison_rule: the reported mean 0.125 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1245 <= mean <= 0.1255 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 64; adjacent sums 64/512 = 0.1250; 65/512 = 0.1270

### AR163
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.107; first pair; w/wc = 5; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the first near-duplicate pair at w/wc = 5, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 55 gives 55/512 = 0.1074, which rounds to 0.107
comparison_rule: the reported mean 0.107 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1065 <= mean <= 0.1075 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 55; adjacent sums 54/512 = 0.1055; 55/512 = 0.1074

### AR164
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.086; first pair; w/wc = 10; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the first near-duplicate pair at w/wc = 10, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 44 gives 44/512 = 0.0859, which rounds to 0.086
comparison_rule: the reported mean 0.086 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0855 <= mean <= 0.0865 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 44; adjacent sums 44/512 = 0.0859; 45/512 = 0.0879

### AR165
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.039; second pair; w/wc = 1.1; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the second near-duplicate pair at w/wc = 1.1, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 20 gives 20/512 = 0.0391, which rounds to 0.039
comparison_rule: the reported mean 0.039 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0385 <= mean <= 0.0395 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 20; adjacent sums 19/512 = 0.0371; 20/512 = 0.0391

### AR166
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.357; second pair; w/wc = 2; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the second near-duplicate pair at w/wc = 2, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 183 gives 183/512 = 0.3574, which rounds to 0.357
comparison_rule: the reported mean 0.357 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3565 <= mean <= 0.3575 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 183; adjacent sums 182/512 = 0.3555; 183/512 = 0.3574

### AR167
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.869; second pair; w/wc = 5; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the second near-duplicate pair at w/wc = 5, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 445 gives 445/512 = 0.8691, which rounds to 0.869
comparison_rule: the reported mean 0.869 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8685 <= mean <= 0.8695 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 445; adjacent sums 444/512 = 0.8672; 445/512 = 0.8691

### AR168
procedure_id: grim
evidence_anchor: text: §F.2 "the same 512 sources and the settings above" "at w/wc = 1.1, 2, 5, 10" "the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair" "and 0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: 0.992; second pair; w/wc = 10; the same 512 sources
assumptions: fraction of the 512 shared Gaussian sources reaching the midpoint of the second near-duplicate pair at w/wc = 10, an unweighted mean of 512 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 508 gives 508/512 = 0.9922, which rounds to 0.992
comparison_rule: the reported mean 0.992 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9915 <= mean <= 0.9925 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 508; adjacent sums 507/512 = 0.9902; 508/512 = 0.9922

### AR169
procedure_id: grim
evidence_anchor: table: Table 18, row triangle exact, column w/wc = 0
reported_inputs: 0.000; triangle: fraction of the first 4096 sources ending at the centre
assumptions: fraction of the first 4096 Gaussian sources ending at the centre under the exact field at w/wc = 0, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 0 gives 0/4096 = 0.0000, which rounds to 0.000
comparison_rule: the reported mean 0.000 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: -0.0005 <= mean <= 0.0005 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 0; adjacent sums 0/4096 = 0.0000; 1/4096 = 0.0002

### AR170
procedure_id: grim
evidence_anchor: table: Table 18, row triangle exact, column w/wc = 1.1
reported_inputs: 0.002; triangle: fraction of the first 4096 sources ending at the centre
assumptions: fraction of the first 4096 Gaussian sources ending at the centre under the exact field at w/wc = 1.1, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 7 gives 7/4096 = 0.0017, which rounds to 0.002
comparison_rule: the reported mean 0.002 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0015 <= mean <= 0.0025 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 7; adjacent sums 8/4096 = 0.0020; 9/4096 = 0.0022

### AR171
procedure_id: grim
evidence_anchor: text: §F.2 Table 18 caption "0.138, 0.681 and 0.951 on the 2048 sources of the networks at 2, 5 and 10 wc"
reported_inputs: 0.138, 0.681 and 0.951 on the 2048 sources of the networks at 2, 5 and 10 wc
assumptions: exact-field fraction of the networks' 2048 sources ending at the triangle centre at 2 wc, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 282 gives 282/2048 = 0.1377, which rounds to 0.138
comparison_rule: the reported mean 0.138 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1375 <= mean <= 0.1385 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 282; adjacent sums 282/2048 = 0.1377; 283/2048 = 0.1382

### AR172
procedure_id: grim
evidence_anchor: text: §F.2 Table 18 caption "0.138, 0.681 and 0.951 on the 2048 sources of the networks at 2, 5 and 10 wc"
reported_inputs: 0.138, 0.681 and 0.951 on the 2048 sources of the networks at 2, 5 and 10 wc
assumptions: exact-field fraction of the networks' 2048 sources ending at the triangle centre at 5 wc, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1394 gives 1394/2048 = 0.6807, which rounds to 0.681
comparison_rule: the reported mean 0.681 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6805 <= mean <= 0.6815 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1394; adjacent sums 1394/2048 = 0.6807; 1395/2048 = 0.6812

### AR173
procedure_id: grim
evidence_anchor: text: §F.2 Table 18 caption "0.138, 0.681 and 0.951 on the 2048 sources of the networks at 2, 5 and 10 wc"
reported_inputs: 0.138, 0.681 and 0.951 on the 2048 sources of the networks at 2, 5 and 10 wc
assumptions: exact-field fraction of the networks' 2048 sources ending at the triangle centre at 10 wc, an unweighted mean of 2048 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1947 gives 1947/2048 = 0.9507, which rounds to 0.951
comparison_rule: the reported mean 0.951 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9505 <= mean <= 0.9515 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1947; adjacent sums 1947/2048 = 0.9507; 1948/2048 = 0.9512

### AR174
procedure_id: grim
evidence_anchor: text: §F.2 Table 18 caption "The exact triangle composite ends a further 0.426, 0.306 and 0.048 of these 4096 sources at the edge midpoints"
reported_inputs: 0.426, 0.306 and 0.048 of these 4096 sources; 10 wc
assumptions: fraction of the 4096 Gaussian sources ending at an edge midpoint under the exact triangle composite at 10 wc, an unweighted mean of 4096 binary outcomes (each counted 0 or 1) on a 0-1 scale
derivation: an unweighted mean of N=4096 integer responses on [0,1] must be an integer sum divided by 4096; candidate sums range over [0,4096]
derived_value_or_range: sum 195 gives 195/4096 = 0.0476, which rounds to 0.048
comparison_rule: the reported mean 0.048 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0475 <= mean <= 0.0485 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 195; adjacent sums 196/4096 = 0.0479; 197/4096 = 0.0481

### AR175
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 1 at 10wc
reported_inputs: 18.0%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 1 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 9191 gives 9191/512 = 17.9512, which rounds to 18.0
comparison_rule: the reported mean 18.0 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 17.95 <= mean <= 18.05 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 9191; adjacent sums 9216/512 = 18.0000; 9217/512 = 18.0020

### AR176
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 2 at 10wc
reported_inputs: 31.6%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 2 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 16154 gives 16154/512 = 31.5508, which rounds to 31.6
comparison_rule: the reported mean 31.6 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 31.55 <= mean <= 31.65 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 16154; adjacent sums 16179/512 = 31.5996; 16180/512 = 31.6016

### AR177
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 3 at 10wc
reported_inputs: 33.4%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 3 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 17076 gives 17076/512 = 33.3516, which rounds to 33.4
comparison_rule: the reported mean 33.4 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 33.35 <= mean <= 33.45 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 17076; adjacent sums 17100/512 = 33.3984; 17101/512 = 33.4004

### AR178
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 4 at 10wc
reported_inputs: 54.3%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 4 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 27776 gives 27776/512 = 54.2500, which rounds to 54.3
comparison_rule: the reported mean 54.3 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 54.25 <= mean <= 54.35 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 27776; adjacent sums 27801/512 = 54.2988; 27802/512 = 54.3008

### AR179
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 5 at 10wc
reported_inputs: 85.2%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 5 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 43597 gives 43597/512 = 85.1504, which rounds to 85.2
comparison_rule: the reported mean 85.2 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 85.15 <= mean <= 85.25 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 43597; adjacent sums 43622/512 = 85.1992; 43623/512 = 85.2012

### AR180
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 6 at 10wc
reported_inputs: 94.9%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 6 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 48564 gives 48564/512 = 94.8516, which rounds to 94.9
comparison_rule: the reported mean 94.9 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 94.85 <= mean <= 94.95 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 48564; adjacent sums 48588/512 = 94.8984; 48589/512 = 94.9004

### AR181
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 7 at 10wc
reported_inputs: 95.1%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 7 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 48666 gives 48666/512 = 95.0508, which rounds to 95.1
comparison_rule: the reported mean 95.1 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 95.05 <= mean <= 95.15 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 48666; adjacent sums 48691/512 = 95.0996; 48692/512 = 95.1016

### AR182
procedure_id: grim
evidence_anchor: figure: Figure 9(a), percentage printed below column 8 at 10wc
reported_inputs: 96.9%; (b) Fraction of 512 shared sources reaching the midpoint; Each pair uses the same 512 Gaussian sources
assumptions: percentage of the 512 shared Gaussian sources reaching the midpoint of pair 8 at 10wc, an unweighted mean of 512 binary outcomes on the percent scale (each scored 0 or 100), printed digits kept and percent sign dropped
derivation: an unweighted mean of N=512 integer responses on [0,100] must be an integer sum divided by 512; candidate sums range over [0,51200]
derived_value_or_range: sum 49588 gives 49588/512 = 96.8516, which rounds to 96.9
comparison_rule: the reported mean 96.9 at 1 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 96.85 <= mean <= 96.95 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 49588; adjacent sums 49612/512 = 96.8984; 49613/512 = 96.9004
