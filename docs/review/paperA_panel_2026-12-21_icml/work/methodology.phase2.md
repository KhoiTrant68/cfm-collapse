contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "Reporting is incomplete but not misleading, such as single-seed numbers without spread, metrics or estimators described only loosely, missing hyperparameters"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Local overstatement, inconsistent terminology or notation, or a secondary claim whose support is thin, none of which changes the central conclusion"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Methodology Review Report (Peer Reviewer 1)

**Reviewer identity.** Applied mathematician in nonautonomous ODEs and singular perturbation theory (blow-up analysis, Lyapunov–Perron invariant graphs, measure-theoretic statements about basins). For this theory paper I checked the proofs in Appendices B–E and the main-text claims tied to them. I did not open the supplement or the extended version; every statement that points to an S-numbered item is judged on what this 67-page build contains.

**Overall recommendation (seat-level, not an editorial decision).** Minor Revision.

**Confidence.** 4 of 5. Core expertise for the dynamical-systems proofs, which I read step by step and partly recomputed. I did not rerun the learned-network experiments, whose protocol the submission does not contain.

**Calibration status.** `NOT_CALIBRATED`

**Criterion-bound judgements.** Source for every row: the panel contract (`contract.json`) and my Phase 1 scoring plan. No venue criteria were bound, so none of these rows claims conformance with venue criteria.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D1 methodology_rigor: proofs | contract D1; Phase 1 plan | MEETS | equation: Lemmas C.2–C.4, Theorems 4.1–4.4, C.13–C.14 | Assumptions are stated before use. Every step I checked holds, and the edge cases (w = wc, degenerate scales, faces) are either proved or flagged. | I read the steps and did not formally verify them. Lemma SF.3 and Propositions SF.4, SF.5, SF.10–SF.12 are not in the build. | yes: carries the core claims |
| D1 methodology_rigor: numerical and empirical reporting | contract D1; Phase 1 plan | PARTLY_MEETS | table: Table 2 caption and columns velocity/data | The exact values I recomputed match. The learned-network and integration protocols are deferred to the supplement. | The supplement was not reviewed. | yes, weakly: only secondary claims rest on it |
| D3 argumentative_coherence | contract D3; Phase 1 plan | PARTLY_MEETS | figure: Figure 4(a) right column; table: Table 4, row Prop. SF.5 | Theorem scope matches the prose and the limits are explicit. There are local inconsistencies: stale theorem numbers, completeness claims, and the certified-sink claim. | none identified | no: the central conclusion is unaffected |

These rows are not totalled or mapped to the recommendation.

**Summary assessment.** The paper studies the exact conditional flow-matching field on a finite training set. It asks which interventions move the endpoints of its deterministic flow off the training atoms: label noise, label averaging, guidance with fixed or bounded-variation schedules, two-field affine combinations, and signed combinations of three or more fields such as the score-sum conjunction. The proofs rest on a single template: finite kinetic energy gives convergence (Lemma C.2), and divergence of the integrated volume expansion makes off-support basins null (Lemma C.3). A blow-up and Lyapunov–Perron analysis then gives a spectral criterion at ties (Theorem 4.4), a sign rule at two-atom ties (Proposition 4.5) and an exact threshold wc = 1/sinh²B in any finite training set (Corollary 4.6, with the nonhyperbolic case w = wc settled by a cone estimate in Theorem C.14). I checked every step of Appendices C.3–C.9 and most of B and D. I found no error that affects a stated result, and the numbers I recomputed agree with the paper to the printed precision. The weaknesses concern this build and its reporting, not its mathematics. The completeness statements point to S-numbered proofs that the build does not contain. One main-text numerical claim (interval-certified sinks) rests on one of those proofs. The learned-network protocol behind Table 2 is absent. A figure cites theorem numbers that do not exist in this build. All six weaknesses are rated Minor. My recommendation is Minor Revision.

### S1: A single proof template, applied in the same way to every intervention

Every intervention result goes through Lemma C.2 and Lemma C.3, and only the verification of (S1) and (S2) differs (Table 5). I checked each verification against its table entry:

- **Theorem 4.1.** The Lyapunov function W = ½|x|² − F + ½εR² satisfies Ẇ ≤ −|ẋ|² and W ≥ 0. Volume expansion follows from compactness of K_δ and the Chebyshev "good times" argument.
- **Lemma C.4 and Theorem 4.2.** Lemma C.4 integrates by parts against bounded-variation coefficients, with the remainder |r_k| ≤ ½R²ε + log(1/p_min)|α̇| integrable. Theorem 4.2 uses the exact identity (1+w)|u|² − w|v|² = |(1+w)u − wv|² − w(1+w)|u − v|², which I verified.
- **Theorem 4.4.** Here the eigenvalue signs replace (S2).

The paper is clear about where (S2) fails, namely at the guided tie of Theorem 4.3, and why.

**Evidence Anchor**: text: §4.2 "All results of this subsection follow one two-step template,"

### S2: The nonhyperbolic critical case is proved in every training set, not left to numerics

At w = wc the tie profile is degenerate, so Theorem 4.4 does not apply. Appendix C.9 closes this gap in three steps:

1. Lemma C.12 pins the profile, using the repelling s/t term and a cubic lower bound on F_w.
2. Theorem C.13 gives a cone estimate. I checked that φ′(τ₁) ≥ λθγ(4 − 3θ) > 0, which contradicts the growth bound e^τ α ≥ e^n α(n) e^(−1/5) when |α| ≤ 2ρ/(rβ).
3. A Fubini argument shows that the resulting graph is null.

This is what makes "exactly when w > wc … in any finite training set and dimension" (Corollary 4.6) a theorem rather than an extrapolation from two atoms.

**Evidence Anchor**: text: Appendix C.9, p. 60 "We show that the midpoint has probability 0 at w = wc inside any finite training set."

### S3: Formal and proved statements are kept apart

The near-threshold law P₀ ≃ √(2/π)(w/wc − 1)/cosh B is labelled formal and is not used as a theorem. The limitations section also lists what is not covered: nonhyperbolic profiles other than the conjunction at wc, degenerate faces, and Proposition 4.5 being necessary only. Remark C.7 justifies the genericity claim by parametric transversality, and I found that argument sound.

**Evidence Anchor**: text: Appendix C.6, p. 47 "We have not bounded the neglected terms, so this is a formal law, not a theorem."

### S4: The reported exact values are reproducible from the stated formulas

In my scratch folder I recomputed several values on CPU. Integrating dY/ds = F_w(sY) (Remark C.6(iii)) and bisecting for the separatrix gave P₀ = 0.4059, 0.8783, 0.1824, 0.0694 and 0.2208 for (B, w/wc) = (1,2), (1,5), (2,2), (3,2) and (3,5). The paper prints 0.406, 0.878, 0.182, 0.069 and 0.221. The ratios of exact to formal P₀ at g = 0.3 came out as 0.928, 0.951 and 0.955, as printed. Other values also matched:

- the regular-simplex threshold wc = (1 − m²)/m² = 1.160 at κ = 2;
- the edge-midpoint value N/(2 tanh²(κ/2)) − 1 = 1.368 wc;
- the opposing-preferences numerator, which equals 10·P(x) with exactly one sign change for w ≥ 0.

**Evidence Anchor**: table: Table 2, column exact, rows two atoms B = 1, 2, 3

### S5: The negative-prompt result checks out symbolically and numerically

For Proposition C.8 I verified symbolically that g_s = −H/Δ in x = e^(2ζ) and that u′v − uv′ = Q_s, with κ_s = r₊² + r₋ − 2s(r₊ − 1)(r₊ − r₋). Descartes' rule then gives at most two positive critical points. Numerically, at B(p_pos) = 2, B(p_neg) = 1/4 and s = 0.91, the positive zeros of Q_s are 0.0586 and 0.6205, so I_s = (3.407, 6.055). The no-blend bound comes out as s ≤ 0.5255. The paper prints (3.41, 6.06) and 0.525. I also verified the equal-scale cubic and the condition (r₊ − 2)(r₋ − 2) ≤ 3.

**Evidence Anchor**: text: §4.2.5, p. 8 "Is is (3.41, 6.06) at s ="

### W1: The completeness statements are not true of the submitted build

**Problem**:
- The Reproducibility statement says every result "is proved in full in its appendices", and names Proposition SF.4, Proposition SF.10, Corollary SF.11 and Proposition SF.12.
- The proof roadmap (Table 4) lists "Prop. SF.5 (certified sinks)" as proved in "SF.2", using "Lemma SF.3".
- The organization paragraph (p. 13) says "This appendix contains the proofs of every result stated in the main text".

None of the SF items is in the 67-page document. Appendix SF exists only in the extended version, which this build cites but does not contain.

**Evidence Anchor**: text: Reproducibility statement, p. 15 "theorem, proposition, lemma, corollary and example of this paper is proved in full in its appendices, including the"

**Why it matters**: A reader of the submission cannot check these four propositions, a corollary and a lemma. The roadmap presents them as part of the proof structure of this paper.

**Suggestion**: Restrict the statement to the results whose proofs this build contains. Mark the SF items in Table 4 as proved in the supplement. Alternatively, move Lemma SF.3 and Proposition SF.5 into the conference appendix, since a main-text claim relies on them (W2).

**Severity**: Minor

**Confidence**: 5 — direct check of the appendix contents against the stated list

### W2: A main-text certification claim rests on a proof that is not in the submission

**Problem**: §5.1 states that in every sink row of the spectral configurations, interval arithmetic certifies Γ(0) ≺ 0 and a positive basin probability. §6 exempts "the interval-certified sink balls of Appendix SF.2" from the statement that the numerics are proxies. The table this certification covers is Table S7. The certificate's soundness depends on Proposition SF.5 and Lemma SF.3, according to Table 4: a ball on which Γ ≺ 0 that sources with |x₀| below an explicit radius never leave. Neither the table nor these two results is in this build. Theorem 4.4(d) does give positive probability analytically for the regular simplex. For the other sink rows, however, the submission offers no checkable argument.

**Evidence Anchor**: text: §5.1, p. 8 "interval arithmetic certifies Γ(0) ≺ 0 and a positive"

**Why it matters**: This is the only evidence offered for positive basin probability at those configurations in d ≥ 2 outside the theorems. It is stated as certified rather than as numerical.

**Suggestion**: Include Proposition SF.5, Lemma SF.3 and the certified rows of Table S7 in the conference appendix. Otherwise, rephrase §5.1 and §6 so that the claim is attributed to the supplement and is not called certified in the paper itself.

**Severity**: Minor

**Confidence**: 4 — the logic of the dependency is clear from Table 4; the certificate itself was not available to check

### W3: The protocol behind the main-text numerical and learned-network results is absent

**Problem**: Table 2 and §5.2 report learned-field fractions (mean ± population s.d. over five seeds), and the abstract draws a conclusion from them ("our velocity networks (d ≤ 2) miss them"). The submission does not state:

- the network architectures beyond "two MLP types";
- the training-set size per configuration, the loss and optimiser, the training length, or the definition of the "standard network" versus the "oracle" input beyond asinh(tx/ε²);
- the integration scheme and cutoff used for the learned samplers;
- the exact-field protocol behind Figure 2(b), the 143/3841 signed combinations and the CIFAR-10 fractions ("stopping rules taken from the proofs (stiff Radau and bisection)").

All of these are deferred to Tables S20, S21 and S23 and Appendix SF.

**Evidence Anchor**: absence: §5, Table 2 and Appendices A–E — expected network architectures, training hyperparameters, sampler cutoff and the exact-field stopping rule behind Table 2, Figure 2(b) and §5.1; checked §5.1, §5.2, §6, the Table 2 and Figure 2 captions, the Reproducibility statement on pp. 14–15, and Appendices A–E

**Why it matters**: The authors present these results as a scope result, not a contribution, so the core theorems do not depend on them. Still, a reader cannot rerun or assess the learned-field comparison from the submission. It also cannot be judged whether "miss the blend" reflects capacity, training budget or the 0.05 threshold at ε = 10⁻⁵.

**Suggestion**: Add a short protocol paragraph or table to the conference appendix. It should give the architecture, width and depth, number of training pairs, optimiser, steps, the sampler and its step count, the stopping rule of the exact-field integrations, and how the five seeds differ.

**Severity**: Minor

**Confidence**: 4 — reporting completeness is directly checkable; the impact is judged against the paper's own framing of the experiments

### W4: Figure 4 and other cross-references cite theorem numbers that do not exist in this build

**Problem**:
- The right column of Figure 4(a) attributes its zero probabilities to "Thm 5.1(d)", "Thm 5.1(e)", "Thm 5.2(a), (c)", "Prop 5.5(b)" and "Thm 5.3(b)". The results in this build are numbered 4.1, 4.2, 4.5 and 4.3.
- §4.2.2 says "Appendix A.1 sketches the proofs" of Theorem 4.2. A.1 only restates the theorem; the sketch is in Appendix C.5 (p. 42).
- Table 6 attributes the triangle edge-midpoint threshold 1.368 wc to Theorem 4.4. That value comes from the reduction to Proposition 4.5(c) and Corollary 4.6 with w′ = 2(1 + w)/N − 1.

**Evidence Anchor**: figure: Figure 4(a), right column labels "Thm 5.1(d)", "Prop 5.5(b)", "Thm 5.3(b)"

**Why it matters**: Figure 4's caption says that when "the cited theorem forces zero", the result holds for the entire class the theorem covers. With the numbers wrong, the reader cannot tell which hypotheses apply.

**Suggestion**: Regenerate Figure 4 with the conference numbering. Point §4.2.2 to Appendix C.5, and cite Corollary 4.6 or Proposition 4.5(c) in the last row of Table 6.

**Severity**: Minor

**Confidence**: 5 — direct reading of the rendered page 20 and of the theorem numbering

### W5: The privacy-harm premises in the Impact Statement are not argued in the submission

**Problem**: The Impact Statement says a blend gives both records to an adversary who holds one of them. It also says that "midpoints along an odd cycle of pairs give every record on it to" an adversary who holds none, citing Appendix SA.1, which is not in this build. The linear algebra is right: an odd cycle's midpoint system is invertible. But the harm claim also needs premises that are not stated:

- the adversary knows which outputs are midpoints, and of which pairs;
- the outputs are exact midpoints, which holds only in the limit t → 1 of the exact field;
- such outputs occur at all, whereas §5.2 reports that trained networks miss the blends.

**Evidence Anchor**: text: Impact Statement, p. 9 "midpoints along an odd cycle of pairs give every record on it to"

**Why it matters**: This is a claim about who bears a cost, and it rests on an unstated identification step. The surrounding hedge ("This risk is not shown for deployed samplers") limits the overreach but does not state the identification premise.

**Suggestion**: State the identification and exactness premises explicitly. Alternatively, move the argument from SA.1 into the appendix of this build.

**Severity**: Minor

**Confidence**: 3 — the mathematics is checked; the threat-model framing is adjacent to my expertise

### W6: The "exact" triangle entries are Monte Carlo fractions without standard errors, and two of them disagree slightly

**Problem**: For the triangle, Table 2's exact column is a "fraction of 4096 sources": centre 0.133 and edge midpoints 0.426 at 2wc. Figure 1(c) shows the same configuration (κ = 2, w = 2.32 = 2wc) with 32768 sources: centre 13%, edge midpoints 41%, atoms 46%. The edge-midpoint figures differ by about 1.6 points. That is roughly twice the binomial standard error of the 4096-source estimate (about 0.008). This is plausibly sampling noise or a different cutoff, but neither entry carries an uncertainty, and the column header calls both "exact".

**Evidence Anchor**: table: Table 2, row triangle: edge midpoints, column exact, value 0.426 at 2wc

**Why it matters**: The learned columns are judged against this reference. Unreported Monte Carlo error in the reference makes small differences, such as "0.055 over", hard to interpret.

**Suggestion**: Report a binomial standard error for the triangle entries, use one source set for Figure 1(c) and Table 2, or explain the difference.

**Severity**: Minor

**Confidence**: 3 — arithmetic on the printed values; I did not recompute the triangle fractions

### Detailed comments (proof-check log by focus item)

**1. Template and Table 5.**
- **Lemma C.2.** The proof is correct. Steps 2–3 use finiteness of C′ and connectedness of the ω-limit set.
- **Lemma C.3.** Correct. The Fatou step needs the uniform bound |Φₙ(ξ)| ≤ max{|ξ|, M̄}, which Step 1 of Lemma C.2 provides. The measurable-set form is used legitimately in Remark C.7 and in the trace remark after Theorem 4.4.
- **Theorems 4.1 and 4.2.** The (S1)/(S2) verifications match Table 5 (see S1).
- **Theorem 4.3.** Here (S2) fails exactly as stated: Θ = F_w′(0) = (1+w)sech²B − w, which is negative iff w > 1/sinh²B. Its replacement by the eigenvalue signs in Theorem 4.4 is coherent.

**2. Theorem 4.4.**
- **Fast-time reduction (30).** I re-derived dξ/dτ̃ = (ε²/t²)ξ + P_L(m̄ − z) and dη/dτ = P_L⊥(m̄ − z) − η.
- **Off-tie logits (31).** I re-derived them, including the factor βt/2 on δ_j. The off-S mass bound O(e^(−βδ_min/16)) follows from r·D_A ≤ δ_min/8 and ε|P_L⊥z|·D_A ≤ δ_min/16.
- **Lyapunov–Perron step.** The kernel bounds give contraction constant q ≤ 1/16. The fixed-point size bound relies on the cutoff, which gives |f̂| ≤ 2δϱ. This could be said explicitly, since the displayed bound ‖(y,η)‖∞ ≤ |s₀| + |η₀| + 2C_N K₀ δϱ uses it silently. Decaying solutions are fixed points, and the Lipschitz constant of the graph is C_N/(1 − q).
- **Part (c).** The face condition is used exactly once, in (33). The potential Ψ with ∇_LΨ = G, together with ξ = o(β) and τ̃ ∼ β/2, excludes unbounded ξ. Step 10 correctly bounds ∫|R|² dτ̃, not ∫|R| dτ̃, which would diverge.
- **Part (d).** Both the congruence argument and the two-atom and simplex evaluations are correct.
- **Remark C.7.** The transversality argument is adequate for "almost every prior". Its statement that symmetric families can be exceptional is accurate.

**3. Critical case.**
- **Lemma C.9.** The equation is correct.
- **Lemma C.12.** It needs F_w ≥ 0 on [0, ∞), which holds for w sinh²B ≤ 1 by Step 7 of Theorem 4.3, and the doubly exponential decay of the off-pair forcing.
- **Theorem C.13.** The cone estimate is correct, and Step 3's graph is null.
- **Corollary 4.6.** The "in any finite training set and dimension" claim holds under its stated hypotheses: nn(z) = {a, b}, and grouped half log-odds B, 0, −B with coefficients (1+w)/2, −w, (1+w)/2. Off-pair priors enter only through ω, as claimed. Part (a) for w < 0 correctly falls back on Proposition 4.5 and Theorem 4.4(c).

**4. Theorem 4.2(c) and Theorem 4.3.**
- **Theorem 4.2(c).** Lemma C.4 needs bounded-variation coefficients only on [t₀, 1), and Steps 2–4 of the guidance proof are pointwise in t, so schedules are covered as stated.
- **Hard-conditioning parts (b) and (b′).** The Gibbs bound 2t·u·(a_i − m) ≤ 2ε² log N and the integrated estimate (27) are correct, including the factor 2 in (b′).
- **Theorem 4.3(a).** The moving barrier gives v − b′ = ε⁻¹[−γ + κ(ε²/t + ε³/t²)]. I checked this.
- **Theorem 4.3(b).** Correct with c⋆ = 1/(cosh 2 + cosh 2B), including w = wc.
- **Theorem 4.3(c).** Persistence via a barrier pair and the implicit function theorem is correct.
- **Remark C.6(iii).** I verified the r-free rescaling dY/ds = F(sY).

**5. Completeness for this build.** See W1 and W2.
- **Lemma SF.3 and Propositions SF.4, SF.5, SF.10–SF.12.** Their proofs are not present.
- **"Stopping rules taken from the proofs".** The phrase is plausible for the one-dimensional computations: trapping once |ζ| is below ζ_u is exactly the barrier of Theorem 4.3(a). The rule itself is not written in the build.

**6. Propositions 4.5, 4.7 and C.8.**
- **Line reduction.** M − z = νF(ζ) and Γ = F′νν^⊤ are correct.
- **Identity.** F′ = 1 − Σc_k m_k² is correct.
- **Quadratic argument.** Σc_k q(m_k) = V + m₋m₊ ≤ 0 gives V ≤ −m₋m₊ < 1. It is correct and does not need sign conditions on the extreme coefficients.
- **Case (b).** The argument (m₁ < 0, hence V < 0) is correct, including the boundary cases c₃ = 0 and c₁ = 0 by symmetry.
- **Case (c).** Correct.
- **Proposition C.8.** Verified (S5). "At most two" degenerate scales is right: one double zero of Q_s, or the two endpoints of I_s.
- **"Necessary only" (§6).** This is reflected where the rule is stated as a contribution. Contribution 1 says "needs", and p. 8 says "this is necessary, not sufficient". The verb "qualifies" in Contribution 1 is ambiguous. It should say that the conjunction and the negative-prompt interval actually blend, by Corollary 4.6 and Proposition C.8, which the paper does prove.

**Methodological fallacies.** None found in the theory. The 143/3841 check in §5.1 is a consistency check that cannot fail unless there is a coding error, because Proposition 4.5 guarantees it. It is reported as agreement, which is fair, but it carries no evidential weight beyond testing the code.

**Arithmetic receipts.** All 32 computed receipts are `not_computable` (scale_support_unknown) on the Table 2 learned columns, and I agree with that outcome. Each seed value is a count over 2048 sources, so a five-seed mean has granularity 1/10240. That is finer than the printed three decimals, so a GRIM-type test could not detect an inconsistency in any case. As a separate plausibility check, every reported pair satisfies the population-s.d. bound √(m(1−m)) for five values in [0, 1]: for example 0.769 ± 0.378 against a bound of 0.421, and 0.083 ± 0.166 against 0.276. The 0.083 ± 0.166 entry equals one seed at 0.415 and four at 0, as the caption's "one seed blends" implies.

### Questions for authors
1. Can Lemma SF.3 and Proposition SF.5 be moved into the conference appendix? Otherwise, can §5.1 describe the sink rows as numerical rather than certified?
2. For Table 2, what are the architectures, the training budgets and the sampler step counts? Does "miss the blend" persist with larger networks or longer training at B ≤ 2 without the oracle input?
3. Are Figure 1(c) and the triangle rows of Table 2 computed from the same sources and with the same cutoff? If so, what explains the 1.6-point difference at the edge midpoints?
4. In Theorem 4.4(c), can the face condition be dropped when every profile is hyperbolic and G is proper? Or is there a configuration in which a profile escapes to infinity along a face through P_L z?

### Minor issues
- In Step 4 of Theorem 4.4, state that the fixed-point size bound uses |f̂| ≤ 2δϱ from the cutoff.
- In the proof of Theorem 4.4(d), Step 1 says "Theorem 4.4(a) applies" before Step 2 establishes hyperbolicity. Reorder the sentence.
- In Contribution 1, replace "qualifies" with "blends (Cor. 4.6; Prop. C.8)".
- The Lyapunov–Perron claim in Step 4 is proved with ϱ/2 in place of ϱ. The statement could say so directly.


## Arithmetic Receipts

### AR1
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 2wc, column velocity
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR2
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 5wc, column velocity
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR3
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 2: midpoint, w = 2wc, column velocity
reported_inputs: 0.001 ± 0.001; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR4
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 2wc, column velocity
reported_inputs: 0.049 ± 0.088; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR5
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 5wc, column velocity
reported_inputs: 0.051 ± 0.094; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR6
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 2wc, column velocity
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR7
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 5wc, column velocity
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR8
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 10wc, column velocity
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR9
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 2wc, column velocity, oracle
reported_inputs: 0.294 ± 0.152; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR10
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 5wc, column velocity, oracle
reported_inputs: 0.881 ± 0.003; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR11
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 2: midpoint, w = 2wc, column velocity, oracle
reported_inputs: 0.038 ± 0.066; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR12
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 2wc, column velocity, oracle
reported_inputs: 0.038 ± 0.076; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR13
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 5wc, column velocity, oracle
reported_inputs: 0.044 ± 0.087; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR14
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 2wc, column velocity, oracle
reported_inputs: 0.146 ± 0.077; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR15
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 5wc, column velocity, oracle
reported_inputs: 0.579 ± 0.262; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR16
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 10wc, column velocity, oracle
reported_inputs: 0.769 ± 0.378; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR17
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 2wc, column data
reported_inputs: 0.083 ± 0.166; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR18
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 5wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR19
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 2: midpoint, w = 2wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR20
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 2wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR21
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 5wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR22
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 2wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR23
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 5wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR24
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 10wc, column data
reported_inputs: 0.000 ± 0.000; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR25
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 2wc, column data, oracle
reported_inputs: 0.401 ± 0.006; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR26
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 1: midpoint, w = 5wc, column data, oracle
reported_inputs: 0.878 ± 0.001; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR27
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 2: midpoint, w = 2wc, column data, oracle
reported_inputs: 0.177 ± 0.007; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR28
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 2wc, column data, oracle
reported_inputs: 0.056 ± 0.030; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR29
procedure_id: grimmer
evidence_anchor: table: Table 2, row two atoms, B = 3: midpoint, w = 5wc, column data, oracle
reported_inputs: 0.167 ± 0.084; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR30
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 2wc, column data, oracle
reported_inputs: 0.143 ± 0.004; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR31
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 5wc, column data, oracle
reported_inputs: 0.692 ± 0.023; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown

### AR32
procedure_id: grimmer
evidence_anchor: table: Table 2, row triangle, κ = 2: centre, w = 10wc, column data, oracle
reported_inputs: 0.962 ± 0.005; caption: mean ± population s.d. over five seeds; fraction of the same 2048 sources within 0.05 of the target at ε = 10−5
assumptions: n is the five seeds the Table 2 caption states; SD convention is the caption's population s.d.; no integer response scale is stated (each seed value is a fraction of 2048 sources), so scale bounds are unavailable; rounding rule not stated
derivation: stopped before derivation: the response-scale support is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: scale_support_unknown
