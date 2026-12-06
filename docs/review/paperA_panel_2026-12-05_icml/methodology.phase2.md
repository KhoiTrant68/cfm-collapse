contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Proofs that are correct in substance but have local gaps"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Local overstatements, inconsistent quantifiers or terminology between sections, or main-text claims that are only verifiable from the appendix"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Seat: Peer Reviewer 1 (methodology). I come from nonlinear and nonautonomous ODE dynamics and validated numerics. I read the 8-page main text as the primary object and checked the appendix proofs in this order: C.2 to C.5 (the template, Theorems 5.1 and 5.2), C.6 (Theorem 5.3 and Remark C.6), C.7 (Theorem 5.4 and Remark C.7), C.8 (Proposition 5.5), C.9 (Lemmas C.8 to C.10, Theorems C.11 and C.12, Corollary C.13), D (Proposition D.1), and F.2 (stopping rules, certified sinks, Propositions F.3, F.4, F.9 and F.11, Corollary F.10). I did not re-derive the hard-conditioning results of Appendix B.3 line by line.

Overall view. As far as I can follow them, the mathematics is sound, and it is more careful than most work in this area. The parts that would fail first in a weaker paper hold up. (i) The template steps (S1) and (S2) are genuine lemmas. The proof of Lemma C.2 by ω-limit set and kinetic energy is correct. Lemma C.3 is a clean Liouville and Fatou argument. In Lemma C.4, integration by parts against a bounded-variation coefficient correctly absorbs the time dependence: the remainders r_k are integrable because ∫|α̇| = α(τ0). (ii) The step from the scalar profile F_w to d dimensions and N atoms is rigorous, not a heuristic. Equation (31) gives an exact logit identity. Step 2 of Theorem 5.4 gives explicit constants (r D_A ≤ δ_min/8, and c = δ_min/16), and I checked the arithmetic, which closes at −βδ_min/16. Step 3 removes the need for a bound on ξ along converging trajectories. Lemma C.8 gives a quantitative Lipschitz bound on the off-pair remainder. (iii) The "exactly when" claim for the symmetric two-atom conjunction is proved in both directions in every dataset with nn(z) = {a_i, a_j}. For w > w_c it follows from Theorem 5.4(a) through Corollary C.13(b). For w < w_c it follows from Theorem 5.4(c). The critical case w = w_c needs a separate argument, and the paper supplies one: pinning (Lemma C.10) plus a cone estimate (Theorem C.11). I checked the cone inequality φ′(τ1) ≥ λθγ(4 − 3θ) > 0, the decay contradiction e^τ α → 0, and the Fubini step. I also re-derived the closed form of F_w in (21), the barrier computation of Step 4 of Theorem 5.3, the cubic lower bound of Step 7, both cases of Proposition 5.5 (including the quadratic q(x) = (x − m−)(x − m+) argument), the regular-simplex covariances behind w_c = (1 − m²)/m², the numbers w_c = 1.160 and 4.802 at B = 2, the 1.368 w_c triangle edge threshold, the trace column of Table 14, and the Clopper–Pearson intervals in Appendix F.2. All are consistent.

My reservations are about local completeness and about how the main text words its claims. They are not about correctness. Hence warn on D1 and D3, not block.

### S1: The shared two-step template is proved once, and the proof is rigorous
The (S1) and (S2) template with Lemmas C.2, C.3 and C.4 covers positive mixtures, every fixed two-field affine combination, and bounded nonnegative BV schedules under a single argument. The guided-trace identity Θ = r² − |m_w|² + w(1+w)|m_c − m_u|² + o(1) is exact up to the e_p terms, and the mean-square smallness of m_w along a converging trajectory turns it into (25) with a unit-interval argument that handles Θ < 0 at isolated times.
**Evidence Anchor**: text: Table 4 "the shared template: finite kinetic energy"

### S2: The two-atom threshold is proved in both directions, including at w = w_c, in any training set
The non-hyperbolic case is often left unresolved in work like this. Here Lemma C.10 shows that the repelling s/t term pins the profile. Theorem C.11 then gives a 1-Lipschitz graph for the basin of a monotone profile by a cone-invariance argument, with the explicit weight θ = e^{−7I}, and Corollary C.13 assembles the "exactly when" claim with the correct source hypothesis (a source charging every open set) for part (c).
**Evidence Anchor**: text: Appendix C.9 "Corollary C.13 (The exact threshold in every training set)"

### S3: The reduction from N atoms in d dimensions to the tie is quantitative
The off-tie posterior mass is bounded by N exp(Λ + D_A max|ξ|) e^{−βδ_min/16} on compacts. The C¹ smallness of R and E follows from the affine dependence of the logits. The off-pair remainder has the Lipschitz bound 3D_A² β Σ|c_k| μ_k. None of this is asymptotic hand-waving.
**Evidence Anchor**: text: Appendix C.9 "Lemma C.8 (Lipschitz bound for the off-pair remainder)"

### S4: The numerics are scoped honestly, with a positive control that exposes an integrator artefact
The fixed-step RK4 positive control shows that apparent capture by the tie comes from logits that no longer resolve x1 near 10^{-17}, and that the blow-up coding ejects those trajectories. The paper then removes fixed-step RK4 from every reported basin. Few papers in this area report an artefact that flatters them and then discard it.
**Evidence Anchor**: text: Appendix F.2 "This agreement is a rounding effect."

### S5: The sign rule has a short, complete proof
Proposition 5.5 reduces to the identity F′ = 1 − Σ c_k m_k² together with Σ c_k m_k = 0 at a profile. Part (a) uses a quadratic that vanishes at the extreme means. Part (b) uses a direct sign argument. Both are correct, and the paper says plainly that the rule is necessary and not sufficient.
**Evidence Anchor**: equation: Eq. (13)

### W1: The Lyapunov–Perron step of Theorem 5.4 is compressed, with constants left implicit
**Problem**: Theorem 5.4(a) and (b) rest on Step 4. There the contraction constant is written "Cδ max{λ0^{-1},1}", the cutoff Lipschitz constant is "δ + Cϱ^{-1}·2δϱ ≤ Cδ", and the fixed-point size is "C(|s0| + |η0| + δϱ)". Each C is a different, unspecified constant, and δ is shrunk after κ has already been fixed using δ. The argument is the standard one for an exponential dichotomy, and I believe it closes: the kernel bound ∫β e^{−λ0∫β} ≤ λ0^{-1} absorbs the fast rate β, and the coupling enters only through small Lipschitz constants. But the order in which constants are chosen should be stated explicitly. This matters most for the coupling term: the η-derivative of the off-tie logits is β(a_j − a_i), so the smallness of D_η f depends on e^{−cβ} beating β².
**Evidence Anchor**: text: Appendix C.7 Step 4 "Two inputs at sup-distance"
**Why it matters**: This step is the only route to (a) and (b) in d > 1, which the abstract calls "in any dimension".
**Suggestion**: Name the constants: C_χ from the cutoff, C_N from the max norm. Fix δ from them once, and show in one line that sup_{|(y,η)|≤ϱ} |D_η f| ≤ δ for τ ≥ T_δ follows from Step 2. Alternatively, cite a specific nonautonomous invariant-manifold theorem whose hypotheses you verify.
**Severity**: Minor
**Confidence**: 4 — core expertise: invariant manifolds and Lyapunov–Perron methods

### W2: Nonhyperbolic (fold) profiles and degenerate faces are disclosed but not resolved, so thresholds beyond the symmetric case are only sufficient
**Problem**: Theorem 5.4(c) gives a two-sided criterion only when every profile is hyperbolic and the face condition holds. Theorem 5.4(d) gives a sufficient threshold. Folds, which occur at the threshold for asymmetric priors (Theorem 5.3(c), Figure 7(b), Table 6 rows "can blend"), are not classified. The only supporting evidence for an embedded critical tie is a floating-point run whose results file is labelled "partial". The paper states all of this, but the result is that every "exactly above" statement is confined to the symmetric conjunction. For instance, the unequal conjunction (1.2, 0.8) at B = 2 and the 18 interior cells of Figure 7(b) with probability below 0.01 sit near unclassified boundaries.
**Evidence Anchor**: text: Appendix C.9 "other nonhyperbolic profiles, such as folds"
**Why it matters**: The headline contribution is a characterisation. Outside the symmetric case it is one-sided at the boundary.
**Suggestion**: Either prove the fold case (a saddle-node in the profile equation with the s/t term should yield a null centre-stable set by an argument like Theorem C.11's cone argument applied on one side), or state in the abstract and in Section 5.4 that exactness holds only for the symmetric conjunction. Also report the partial check as incomplete in the text, not only in a file name.
**Severity**: Minor
**Confidence**: 5 — core expertise: bifurcation at nonhyperbolic equilibria

### W3: The headline "composition is the only intervention that leaves the training set" conflicts with Table 1's endpoint-noise row
**Problem**: Contribution 1, Figure 3 and the Conclusion all say that with positive priors composition is the only intervention "in this map" that leaves the training set. The main text's map, Table 1, lists endpoint noise ρ > 0 with endpoint support "atoms convolved with N(0, ρ² I_d)", which also leaves the training set. The Conclusion itself names endpoint noise as the change that moves the support. A reader of the main text alone sees two contradictory statements about the same table.
**Evidence Anchor**: table: Table 1, row "Endpoint noise ρ > 0"
**Why it matters**: The quantifier "only" is the main claim of the paper.
**Suggestion**: Restrict the claim to "interventions that combine exact fields of the unmodified data", or move endpoint noise out of Table 1 into a separate "changes to the data" block.
**Severity**: Minor
**Confidence**: 4 — reading the main text against its own table

### W4: The near-threshold law is presented in the main text as an observed fact, without saying it is formal
**Problem**: The Figure 2(b) caption says the computations "collapse on the law P0 ≃ √(2/π)(w/w_c − 1)/cosh B", and Section 7 says the probability "grows linearly just above it". Appendix C.6 says correctly that this is a formal asymptotic law with unbounded neglected terms and that Theorem 5.3 proves neither continuity nor linearity. The main text omits this caveat, and the ratios 0.9975 to 0.99995 come from floating-point Radau integration plus bisection without error bounds (Table 15 says so).
**Evidence Anchor**: text: Figure 2 caption "Exact-flow computations (Table 15) collapse on the law"
**Why it matters**: A main-text reader will take continuity of the endpoint law at w_c as established.
**Suggestion**: Add "formal" to the caption and to Section 7. Better, prove continuity, which seems within reach: the basin interval is monotone in w, and Theorem 5.3(b) gives an empty basin at w_c.
**Severity**: Minor
**Confidence**: 5 — core expertise: formal versus rigorous asymptotics

### W5: Section 7's numerics have little power to falsify, and the main text does not say which checks could have failed
**Problem**: The main text says "where they can fail they agree with the theorems". The checks fall into three groups. (a) The fixed-step RK4 stress test cannot fail, and the paper says so. (b) The positivity results that can be certified (the interval Cholesky of Γ(0) and the Proposition F.4 balls) certify the hypothesis Γ(0) ≺ 0, after which positivity is Theorem 5.4(a). The bounds 1.257×10^{-39} and 1.446×10^{-29} for the simplex add no information beyond that. (c) The CIFAR-10 statement that every pair gets a positive midpoint fraction at 2w_c is implied by Corollary C.13 for any pair with nn(z) = {a_i, a_j}. The measured fractions come from a full-field Bogacki–Shampine integration at relative tolerance 10^{-6} whose error before the handoff is not bounded. Only the post-handoff drift is controlled (Proposition F.9, evaluated in floating point). The one-dimensional Radau computations with stopping rules derived from the proofs are the only exact-field numbers that could have contradicted a theorem, and they test the implementation rather than the mathematics.
**Evidence Anchor**: text: Section 7 "proofs; where they can fail they agree with the theorems"
**Why it matters**: The numerics are illustrative, which is fine for a theory paper, but the main text currently suggests they corroborate the theorems.
**Suggestion**: In Section 7, list the checks that could fail and what each one tests: implementation, the formal law, or the size of a basin. Describe the CIFAR fractions as uncertified magnitudes of a probability that is positive by Corollary C.13. Describe the certified bounds as a certificate of the hypothesis Γ(0) ≺ 0.
**Severity**: Minor
**Confidence**: 4 — core expertise: validated numerics

### W6: Reproducibility gaps in the archived computations
**Problem**: The orientation of the triangle and the simplex in Table 14 depends on the linear-algebra build and was not recorded. It was recovered afterwards by an angle scan. The script that wrote the d = 8 and d = 32 summaries was not kept and has been rebuilt. One check of the critical case is archived as a "partial" file. Appendix references point to internal paths under results/, which do not resolve for an anonymous reviewer.
**Evidence Anchor**: text: Appendix F.2 "it depends on the linear-algebra build, and it was not recorded for Table 14"
**Why it matters**: The qualitative conclusions are robust (the orientation ranges stay within sampling error), but ICML reproducibility review expects deterministic regeneration.
**Suggestion**: Fix the rotation by construction, for example with vertices at prescribed angles, and rerun Table 14. Ship the rebuilt summary script as the canonical one. Either finish the critical-tie check or drop it. Map every results/ path to the supplementary archive.
**Severity**: Minor
**Confidence**: 4 — standard reproducibility practice

### W7: The abstract's "a spectral test decides at hyperbolic profiles" omits the hypotheses under which it decides Pr(X1 = z)
**Problem**: Parts (a) and (b) of Theorem 5.4 decide the basin of one profile. Deciding Pr(X1 = z) needs part (c), which also requires that every profile be hyperbolic and that P_L z lie off the affine hull of every proper face. Section 5.4 states these conditions, but the abstract and Contribution 1 do not.
**Evidence Anchor**: text: Abstract "tral test decides at hyperbolic profiles"
**Why it matters**: The abstract slightly overstates the quantifier. A single sink profile is enough for positivity, but "decides" also claims the converse.
**Suggestion**: Write "when every profile is hyperbolic (and a face condition holds), a spectral test decides".
**Severity**: Minor
**Confidence**: 4 — direct comparison of abstract and theorem

### W8: Several load-bearing claims can be verified only from the appendix
**Problem**: Theorems 5.1 and 5.2 have no formal statement in the main text. Their hypotheses (measurability, bounded variation only near t = 1, and C versus C′) appear only in Appendix A.3. The extension of "exactly above w_c" from the two-atom dataset of Theorem 5.3 to any dataset (Theorem C.12, Corollary C.13) is cited in the main text but is neither stated nor sketched there. ICML reviewers need not read the appendices, so the main text currently relies on trust for half of Table 1.
**Evidence Anchor**: text: Section 5.1 "are stated in full in Ap-"
**Why it matters**: Contribution 3 and the "in every dataset" claim behind Table 6 cannot be checked from the eight pages.
**Suggestion**: Add a compact formal statement of Theorem 5.2(a) and (c) and a one-sentence statement of Corollary C.13 to the main text, perhaps by shortening the related-work and practice paragraphs.
**Severity**: Minor
**Confidence**: 3 — applying general venue standards; the D5 owner may weigh this differently

## Arithmetic Receipts

no_recomputable_statistics: The manuscript reports no test statistics, p-values, degrees of freedom or integer-scale means; its quantities are exact-flow probabilities, fractions out of 2048/4096/65536 sources, population SDs over 3-5 seeds and Clopper-Pearson intervals (checked by hand in prose: [3.9e-7, 8.5e-5] for 1/65536 and 5.6e-5 for 0/65536 are consistent), none of which falls under p_from_test_statistic, grim, grimmer or n_from_df.
