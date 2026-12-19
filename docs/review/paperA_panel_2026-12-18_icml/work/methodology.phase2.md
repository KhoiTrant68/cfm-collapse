contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "a proof step is correct but omits a verification that the reader must reconstruct"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "a summary table, figure or caption that misstates the scope or hypotheses of a result whose formal statement is correct"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

**Manuscript.** "Which Interventions Keep the Exact Conditional Flow on Its Training Set?", an ICML 2027 submission (93 pages: an 8-page main text, references and Appendices A–F). I reviewed the main PDF and its text layer only. I did not open the supplementary material or the extended version.

**Reviewer.** Peer Reviewer 1 (Methodology). I am an applied mathematician working on nonautonomous ODEs and singular perturbation theory. My speciality is blow-up analysis, invariant-manifold (Lyapunov–Perron) constructions and measure-theoretic statements about basins of attraction.

**Review focus.**
- The two-step template and Lemmas C.2–C.4.
- Theorem 5.4: the profile reduction, the invariant-manifold construction, the face condition and Remark C.7.
- The critical case w = wc: Theorems C.13–C.14 and Corollary 5.6.
- Theorem 5.2(c) and the barriers of Theorem 5.3.
- The computations of Appendix F: Propositions F.3–F.10, Algorithm 1, Tables 7 and 17–19, and Figures 2(b) and 9.

**Recommendation (my seat's view; the panel decision belongs to the synthesizer).** Minor Revision.

**Overall Confidence.** 4 of 5. I checked the proofs in my focus line by line. I reran the certified bounds and the one-dimensional tables independently, using CPU scripts I wrote. I did not rerun the CIFAR-10 or trained-network experiments.

**Calibration status.** NOT_CALIBRATED. No criteria binding was available, so the judgements below use general standards for a machine-learning theory paper. They make no claim of conformance with formal venue criteria.

### Summary Assessment

The paper asks which modifications of the exact conditional flow-matching field keep the endpoint law on the training atoms and which create blends (off-atom points with positive probability). Its answer has three parts.
1. With positive priors, positive mixtures and fixed two-field combinations only reweight the atoms (Theorems 5.1–5.2), through a two-step template: finite kinetic energy, then volume expansion.
2. A signed combination of three or more fields can blend. Guided label averaging and the conjunction have an explicit threshold wc = 1/sinh²B (Theorem 5.3, Corollary 5.6), and a spectral criterion decides nondegenerate ties in any dimension (Theorem 5.4).
3. A sign rule makes a subtracted intermediate field necessary (Proposition 5.5).

**What I checked.** I verified the template lemmas, Theorems 5.2–5.4, Proposition 5.5 and the critical case (Theorems C.13–C.14), and recomputed the certified bounds of Appendix F.2 and the one-dimensional tables. No gap I found changes a main result.

**The weaknesses are of two kinds.**
- Places where the reader has to reconstruct a hypothesis or a proof step: the boundedness hypothesis behind the template, the w < 0 half of Corollary 5.6(a), and the per-profile use of Lemma C.3.
- Figures, tables and remarks that state a result more broadly or more narrowly than its theorem, such as the Figure 4 labels, the wc scope remark and the glossary row on negative guidance, whose open hard-conditioning case I show does blend.

All are fixable in revision; the two short arguments needed are supplied below.

### Scoring rationale

**D1 = warn**, under clause (w1).
- The appendix proof of Corollary 5.6(a) covers only 0 ≤ w ≤ wc (W5).
- The remark after Theorem 5.4 applies the global Lemma C.3 to a single profile (W6).
- Clauses (w5) (W4), (w2) (W13) and (w4) (W11, W16) also apply.
- No block clause applies. Every gap I found can be closed from the submission in a few lines, and I give the closures. No main result uses a hypothesis that its statement omits. The certified numbers reproduce to the printed digits.

**D3 = warn**, under clause (w3).
- Figure 4 (W1), the Table 3 glossary row (W3), Table 6 (W8) and Figure 5(a) (W9) misstate the scope of correct theorems.
- Clauses (w1) (W14), (w2) (W12) and (w5) (W10) also apply.
- No headline claim rests on a broader version than its theorem. The one scope conflict between a remark and a proof (W2) understates a result rather than overstating it.

The appended receipt section has 44 recomputations, computed from my extraction: 40 are consistent, 4 are not computable, and none is a mismatch. So no weakness below links to a receipt.

### S1: The two-step template is proved once and carefully

Three lemmas are correct as stated, and I checked every step:
- **Lemma C.2:** finite kinetic energy gives convergence to the finite candidate set C′, through an ω-limit argument.
- **Lemma C.3:** volume expansion makes off-support basins null.
- **Lemma C.4:** integration by parts against a bounded-variation guidance schedule.

I also checked two arguments built on them: the identity for Θ behind Theorem 5.2(c), and the Gibbs bound used at h = 0. Proving the shared steps once and reusing them keeps the long appendix checkable.

**Evidence Anchor**: text: Appendix C.3 (p. 40), Lemma C.3 "Volume expansion makes off-support basins null"

### S2: The spectral criterion is a genuine invariant-manifold theorem

Theorem 5.4 is proved by real dynamical-systems machinery, and I verified each part:
- The flow is blown up to the tie span in fast time.
- A Lyapunov–Perron construction makes the basin of a hyperbolic profile a Lipschitz graph. Its codimension equals the number of positive eigenvalues of Γ. I checked the contraction constant chain (q ≤ 1/16) and the codimension count.
- A potential argument with Barbalat's lemma excludes escape of profiles for (c).
- A congruence argument gives the matrix threshold of (d).

This is the paper's strongest technical contribution.

**Evidence Anchor**: text: Section 5.4 (p. 6) "makes the basin of a hyperbolic profile a Lipschitz graph of"

### S3: The critical case is closed in every finite training set

Theorems C.13–C.14 treat the nonhyperbolic threshold w = wc, which the spectral criterion leaves out:
- the cone estimate of Lemma C.12 (with θ = e^(−7I));
- a 1-Lipschitz graph built through a McShane extension;
- Fubini's theorem.

So Corollary 5.6 is sharp in every finite training set and dimension. Few papers close the degenerate case. I checked these steps.

**Evidence Anchor**: text: Corollary 5.6(c) (p. 69) "Pr(X1 = z) > 0 exactly when w > wc"

### S4: A clean necessary condition for blending

Proposition 5.5 is simple to apply and correctly proved. It says that a blend at a two-atom tie needs a subtracted field whose half log-odds lie strictly between those of added fields. Table 6 and Proposition 5.7 turn it into checks on common recipes. These checks are useful to practitioners who compose prompts.

**Evidence Anchor**: text: Proposition 5.5 as restated in Appendix C (p. 64) "Blending two examples needs a subtracted intermediate field"

### S5: The computer-assisted part is rigorous and reproduces to the printed digits

The certificate combines four ingredients: Proposition F.4, which turns a sink ball into a basin bound from t = 0; Lemma F.2; an interval Cholesky factorisation at the centre; and box covers in d = 2. I recomputed the bounds independently.
- **Analytic-ball bounds.** The simplex at 1.1, 2 and 5 wc gives 1.2578e-39, 1.4469e-29 and 2.0247e-25, against the printed 1.257, 1.446 and 2.024, rounded down as stated. The box at w = 5 gives 7.4847e-38 against the printed 7.484.
- **tr Γ(0).** My values match Tables 7 and 17 in every configuration, for example −0.5724 and −3.7171 for the box at w = 1 and 5.
- **Box covers.** For the triangle and the rectangle, the printed certified bounds (7.415e-6, 2.937e-3, 1.868e-2 and 4.551e-4) lie between the analytic-ball value and a floating-point grid optimum of the same Proposition F.4 bound, as they must.

**Evidence Anchor**: text: Appendix F.2 (p. 83) "They prove that every sink basin of Table 17 has positive probability"

### S6: The one-dimensional exact-flow tables reproduce exactly

My own integration of the Theorem 5.3 flow, with stiff integration and bisection on the separatrix, reproduces both tables.
- **Table 18.** For B = 1: 0.0504, 0.4059 and 0.9915 at 1.1, 2 and 10 wc. At 2wc: 0.1824 for B = 2 and 0.0694 for B = 3. At 0.9 wc: 0.
- **Table 19.** The ratios are 0.9753 at δ = 0.1 and 0.9282 at δ = 0.3.

In the appended receipts, GRIM-type reachability checks of reported fractions against their stated sample sizes find no mismatch.

**Evidence Anchor**: table: Table 18 (p. 84) and Table 19 (p. 85), midpoint probabilities of the guided label average below, near and above wc

### S7: The paper labels its scope and evidence honestly

The limitations section separates what is proved from what is numerical. The Table 18 caption says its entries are floating point and not interval-verified. The learned-field results are framed as a scope result, not a contribution. The conclusion says that strictly positive priors come from no known deployed pipeline. This labelling makes the claims easy to audit.

**Evidence Anchor**: text: Section 8 (p. 8) "Outside one dimension the numerics are proxies, except the interval-certified sink balls of Appendix F.2"

### W1: Figure 4 labels saddle and source profiles with Pr(X1 = z) = 0, which Theorem 5.4(b) does not give

- **Problem**: Panels (b) and (c) of Figure 4 carry the label "null basin: Pr(X1 = z) = 0".
  - The caption opens with "The signs of the eigenvalues of Γ at a profile decide whether a blend has positive probability".
  - Theorem 5.4(b) proves only that the set of sources converging to z through that profile is null. The probability of z sums the basins of all profiles at the tie, and the paper itself stresses that a tie can carry several profiles ("which need not be the only one", Contribution 2).
  - A tie with one sink profile has positive probability whatever its saddles do. So at such a tie the label of panel (b) is false, and the opening sentence of the caption is false for every tie with more than one profile.
- **Evidence Anchor**: figure: Figure 4 (p. 23), panels (b) and (c) labelled "null basin: Pr(X1 = z) = 0", caption "The signs of the eigenvalues of Γ at a profile decide whether a blend has positive probability"
- **Why it matters**: Figure 4 is the visual summary of the spectral criterion. A reader will take "saddle ⇒ probability 0" away as the theorem, but this holds only when the saddle is the only profile at z.
- **Suggestion**:
  - Relabel (b) and (c) "basin of this profile is null".
  - Rewrite the first caption sentence along these lines: "The signs decide whether this profile's basin has positive measure. When every profile at z is hyperbolic and (c) applies, Pr(X1 = z) > 0 exactly when some profile is a sink."
- **Severity**: Minor
- **Confidence**: 5. I rendered page 23 and compared it with the statement of Theorem 5.4 on p. 56.

### W2: The scope remark calls wc of Theorem 5.4(d) only sufficient outside symmetric configurations, but Step 2 proves it exact

- **Problem**: The paragraph "Scope of Theorem 5.4" (p. 57) says that wc is exactly where the common equilibrium becomes a sink only in symmetric configurations, and "elsewhere the wc of (d) is sufficient for that, not exact". Contribution 2 (p. 2) makes the same split.
  - Step 2 of the proof of (d) (p. 62) uses congruence by D^(−1/2). It proves, for every configuration that (d) covers (a common equilibrium ξ⋆ and D ≻ 0), that Γw(ξ⋆) ≺ 0 on L if and only if w > wc = λmax(D^(−1/2) Cav D^(−1/2)).
  - So the threshold is exact for ξ⋆ becoming a sink in every such configuration. What is only sufficient is w > wc as a condition for Pr(X1 = z) > 0, and that holds in symmetric and asymmetric configurations alike, because another profile at z may be a sink below wc.
- **Evidence Anchor**: text: Appendix C, Scope of Theorem 5.4 (p. 57) "In symmetric configurations, such as a regular simplex, wc is exactly where the common equilibrium of (d) becomes a sink" against Step 2 (p. 62) "So Γw (ξ⋆ ) ≺ 0 on L exactly when w > wc"
- **Why it matters**: The remark contradicts the proof next to it. It understates a proved result and puts the real limitation (several profiles per tie) on the wrong axis.
- **Suggestion**: Write: "For ξ⋆ the threshold is exact in every configuration covered by (d) (Step 2). As a threshold for Pr(X1 = z) > 0 it is sufficient, and it is exact when no other profile at z is a sink." Adjust Contribution 2 to match.
- **Severity**: Minor
- **Confidence**: 5. I read the proof of (d), Steps 1–4.

### W3: The glossary credits Theorem 5.1 with negative guidance without positive priors; the case left open blends under hard conditioning

- **Problem**: The Table 3 row on guidance scales below one calls them "a convex combination of the conditional and the unconditional field, covered by Theorem 5.1". But Theorem 5.1 needs every prior to be strictly positive.
  - At h = 0, Appendix B.3 states that this case is not analysed, and the hard columns of Table 1 are silent on it.
  - **My computation shows that the open case fails.** Take two atoms ±1 on the line, identifying labels, h = 0, conditioning on the label of +1 and a uniform unconditional prior.
    - In τ the guided field reads ẋ = (1 + w) + |w| tanh(βx) − x with β = t/ε².
    - As β → ∞ it tends to 1 + 2w − x on x < 0. So for −1 < w < −1/2, the off-atom point 1 + 2w attracts every source below a separatrix. At w = −1/2 these sources end at the tie 0.
  - I integrated this field in CPU-only runs (Radau, rtol 1e-10, up to τ = 14, separatrix found by bisection).
    - At w = −0.6, −0.75 and −0.9, it sends 0.251, 0.358 and 0.447 of N(0, 1) sources to −0.2, −0.5 and −0.8 respectively.
    - At w = −0.3 and −0.45 no source ends off the atoms.
- **Evidence Anchor**: text: Table 3 (p. 14) "a convex combination of the conditional and the unconditional field, covered by Theorem 5.1" with Appendix B.3 (p. 32) "the priors are not positive; we do not analyse it"
- **Why it matters**:
  - Read alone, the glossary row says that negative guidance always keeps the training set. Under hard conditioning it does not, once w ≤ −1/2.
  - The conclusion itself notes that no deployed pipeline produces strictly positive priors, so the hard case is the practical one.
  - The example also gives a second, cleaner illustration of the paper's point that strict positivity is essential.
- **Suggestion**:
  - Qualify the row: "with positive priors, for example h > 0".
  - Add the two-atom computation to Appendix B.3 and the hard columns of Table 1, stating that at h = 0 the flow blends for −1 < w ≤ −1/2.
- **Severity**: Minor
- **Confidence**: 4. The fixed point is in closed form and the fractions are my own computation. I treated only this one-dimensional example.

### W4: The template step (S1) leaves its hypotheses to Lemma C.2 and drops the boundedness hypothesis

- **Problem**: (S1) on p. 4 says that under "the continuity and limit-point conditions on m̄ of Lemma C.2", finite kinetic energy implies x(τ) → z ∈ C′.
  - Lemma C.2 also assumes that m̄ is bounded by M̄, and Step 1 of its proof uses this to bound |x| by max{|x(τ0)|, M̄}. Lemma C.3 assumes the same bound.
  - Without the bound, (S1) is false. A trajectory can drift to infinity with finite kinetic energy (x(τ) = log τ has finite ∫ ẋ² dτ). The limit-point condition then holds vacuously, because it only concerns sequences xn → z.
  - The template's own setting, "a combination, possibly signed, of posterior means", does not exclude unbounded coefficient schedules.
  - All theorems in the paper have bounded coefficients, and posterior means lie in conv A, so no result changes.
- **Evidence Anchor**: text: Section 5 template (p. 4) "(S1) Convergence. Under the continuity" with Lemma C.2 (p. 40) "continuous in x and bounded by"
- **Why it matters**: The template is presented as the reusable backbone of the intervention results. As printed, it can be read correctly only with the appendix lemma in hand, and in one respect not even then.
- **Suggestion**: State (S1) for bounded m̄, and list its hypotheses in one line in the main text: measurable in τ, continuous in x, bounded, and the limit-point condition.
- **Severity**: Minor
- **Confidence**: 5. I checked against the statement and proof of Lemma C.2.

### W5: Corollary 5.6(a) is stated for every w ≤ wc, but its proof covers only 0 ≤ w ≤ wc

- **Problem**: Part (a) covers every w ≤ wc, including w < 0. Its appendix proof is "Step 1 (part (a)). This is Theorem C.14.", but Theorem C.14 assumes 0 ≤ w ≤ wc.
  - The main-text proof idea says that below wc the only profile, ζ = 0, repels. For w < 0 the paper never shows that ζ = 0 is the only profile.
  - **The gap closes in a few lines.** Put g(ζ) = ½[tanh(ζ + B) + tanh(ζ − B)].
    - Then g(ζ) = sinh 2ζ/(cosh 2ζ + cosh 2B) ≤ tanh ζ for ζ ≥ 0.
    - So F_w = (1 + w)g − w tanh ζ = g + |w|(tanh ζ − g) > 0 on (0, ∞) for every w < 0.
    - F_w is odd, and F_w′(0) = sech²B + |w| tanh²B > 0.
    - Hence ζ = 0 is the only profile and it repels, so Theorem 5.4(c) applies.
- **Evidence Anchor**: text: Corollary 5.6(a) (p. 69) "If w ≤ wc , the initial points with xt → z form a Lebesgue-null set" with Theorem C.14 (p. 69) "Assume the conjunction with 0 ≤ w ≤ wc"
- **Why it matters**: Corollary 5.6 is a headline result ("in every training set"), so its formal proof should cover the stated range.
- **Suggestion**: Add the argument above as a step of the proof of (a), or restrict (a) to 0 ≤ w ≤ wc and treat w < 0 in a remark.
- **Severity**: Minor
- **Confidence**: 4. I did the algebra by hand and did not re-derive the face condition of Theorem 5.4(c) for this case.

### W6: Lemma C.3 is stated globally but applied to the basin of a single profile

- **Problem**: Lemma C.3 is a global statement. Its field must be one along which every trajectory converges. If the divergence integral diverges along every trajectory with an off-support limit, the lemma concludes that the set of such initial points is null.
  - The remark after the restated Theorem 5.4 applies the lemma to one profile: the sources that approach z through a given ξ⋆ with tr Γ(ξ⋆) > 0.
  - At the same tie, another profile with tr Γ ≤ 0 can violate the global hypothesis.
  - The localised statement is true, since the Liouville argument works on any measurable set of initial points along which the integral diverges. But the paper neither states nor proves it.
- **Evidence Anchor**: text: Appendix C, remark after Theorem 5.4 (p. 56) "Lemma C.3 uses only Θ = tr Γ: a profile with tr Γ > 0 already has a null basin." with Lemma C.3 (p. 40) "along which every trajectory converges"
- **Why it matters**: The reader has to rebuild the localised lemma, and with it the step from the trace sign to a null basin, which the remark presents as immediate.
- **Suggestion**: State Lemma C.3 for an arbitrary measurable set E of initial points: if the divergence integral diverges along every trajectory from E and those trajectories converge, then E is null. Cite this form wherever a single profile is treated.
- **Severity**: Minor
- **Confidence**: 4. The localisation is standard, but I checked it only against the proof as written.

### W7: Proposition C.8(b) contradicts itself at the two endpoints of the interval

- **Problem**: In Proposition C.8(b), the interval Is is defined to be open. Its two endpoints therefore belong to the values sneg ∉ Is.
  - For those values, the first sentence asserts a single profile with F′ > 0.
  - The next sentence says that a profile is degenerate at the endpoints.
  - The main-text Proposition 5.7 ("for every other sneg but at most two") and the Table 15 caption ("outside its closure") state the result correctly.
- **Evidence Anchor**: text: Proposition C.8(b) (p. 65) "it has one profile, with F ′ > 0, and Pr(X1 = z) = 0" followed by "At the two endpoints of Is a profile is degenerate"
- **Why it matters**: The appendix restatement is the version that is proved, and as written it is inconsistent at two points.
- **Suggestion**: Write "For sneg outside the closure of Is ...".
- **Severity**: Minor
- **Confidence**: 5. I compared the statement with Proposition 5.7 and the Table 15 caption.

### W8: Table 6 gives a false reason for the positive/negative-prompt recipe on an unconditional base

- **Problem**: In vunc + s(vpos − vunc) − sneg(vneg − vunc) the coefficients are:
  - s on vpos, with B > 0;
  - −sneg on vneg, with B < 0;
  - 1 − s + sneg on vunc, the intermediate field with B = 0.

  For s > 1 + sneg the intermediate field is subtracted too, so the cell "subtracted field is the extreme one" is false in that regime. The recipe with coefficients (3, −1, −1) in Appendix F.2 (p. 79) is such a case.

  The verdict "no" still holds: then only vpos is added, so no subtracted field lies between two added ones (Proposition 5.5(b)).
- **Evidence Anchor**: table: Table 6 (p. 24), row "Positive prompt for a, negative prompt for b, unconditional base", column Intermediate field, entry "subtracted field is the extreme one"
- **Why it matters**: Table 6 teaches the sign rule through its reasons. A wrong reason invites misapplying the rule to other recipes.
- **Suggestion**: Replace the cell with: "no subtracted field between two added ones: vneg is subtracted, and vunc is added if s < 1 + sneg and subtracted otherwise".
- **Severity**: Minor
- **Confidence**: 5. I rendered page 24 to confirm the row alignment.

### W9: Figure 5(a) extends the guidance zero to every schedule

- **Problem**: The guidance row of Figure 5(a) reads "fixed or scheduled" with the entry 0 (Thm 5.2(a), (c)). The caption adds that a zero forced by the cited theorem "holds for the entire class".
  - Theorem 5.2(c) covers only bounded nonnegative schedules of bounded variation, as the abstract and Section 5.2 say.
  - The figure therefore claims the zero for schedules that the theorem does not cover.
- **Evidence Anchor**: figure: Figure 5(a) (p. 25), guidance row "fixed or scheduled" with entry "0 (Thm 5.2(a), (c))", caption "When the cited theorem forces zero, the result holds for the entire class"
- **Why it matters**: Figure 5 is the paper's summary of which recipes blend. The schedule hypothesis is exactly what a practitioner would need to check.
- **Suggestion**: Relabel the row "fixed, or a bounded nonnegative schedule of bounded variation".
- **Severity**: Minor
- **Confidence**: 5. I checked against the statement of Theorem 5.2.

### W10: The Figure 2(b) caption cites Table 18 for the near-threshold points, which are in Table 19

- **Problem**: The caption says that exact-flow computations from Table 18 collapse on the law 2/π (w/wc − 1)/cosh B.
  - The near-threshold points are tabulated in Table 19, whose caption says they "are the near-threshold points of Figure 2(b)".
  - Table 18 gives the probabilities on a coarser grid of strengths.
  - The data themselves are right: I reproduce both tables (S6).
- **Evidence Anchor**: figure: Figure 2(b) caption (p. 6) "exact-flow computations (Table 18) collapse on that law"
- **Why it matters**: A reader who checks the collapse against Table 18 finds too few points near the threshold.
- **Suggestion**: Cite Table 19, or Tables 18 and 19.
- **Severity**: Minor
- **Confidence**: 5. I compared the two table captions.

### W11: The handoff audit totals cannot be rebuilt from the per-run figures reported

- **Problem**: Some of the totals check, but the midpoint/atom split does not.
  - **What checks.** The 59,390 stored handoffs decompose as stated (20,464 + 6,683 + 9,244 + 9,390 + 6,749 + 6,860), and 19,129 midpoint plus 40,261 atom also gives 59,390.
  - **What does not.** The per-strength midpoint counts give 109 + 917 + 2075 + 2608 = 5709 for the eight selected pairs (p. 86) and 41 + 309 + 874 = 1224 for the twelve random pairs (p. 86). That leaves 12,196 midpoints for the four sensitivity runs, whose class counts are not reported.
  - **The decision count.** The 95,232 source decisions compared (p. 86) have no breakdown. My attempt to rebuild this count from the run descriptions gives 184 × 512 = 94,208, two blocks of 512 short. This may reflect a run I could not identify.
- **Evidence Anchor**: text: Appendix F.2 (p. 89) "passes the post-handoff test with the class of the replay (19,129 midpoint, 40,261 atom)"
- **Why it matters**: These totals support the statement that every stored handoff passes the a-posteriori test, and a reader cannot check them. No conclusion depends on them.
- **Suggestion**: Add a per-run table with these columns: run, pairs, strengths, sources, handoffs, midpoint, atom, unresolved, decisions compared.
- **Severity**: Minor
- **Confidence**: 3. This is bookkeeping from the text alone. The sensitivity-run class counts are not reported, so I cannot locate the difference.

### W12: The standing assumption that labels identify examples is silently dropped for shared labels

- **Problem**: Assumption 1 is labelled "Standing", and its part (iii) requires pairwise distinct labels.
  - Yet Table 1's last column, Section 5.5 ("Under hard conditioning on class labels the threshold disappears"), Lemma B.3 and Theorem B.7 all work with labels shared by several examples.
  - The proof of Fact A.1(b) uses (iii) explicitly (p. 29).
  - The text never says where (iii) is replaced, or which results hold without it.
- **Evidence Anchor**: text: Table 1 caption (p. 3) "Hard: h = 0, at identifying labels or at class labels shared by several" against Assumption 1 (p. 4) "Labels identify"
- **Why it matters**: A reader checking the shared-label results against the standing assumptions finds a contradiction and has to work out which facts still apply.
- **Suggestion**: Make (iii) a named hypothesis of Sections 4–5.4. At Section 5.5 and before Lemma B.3, state that it is replaced by the class-label setting.
- **Severity**: Minor
- **Confidence**: 5

### W13: The sufficient condition stated for template step (S2) is vacuous as written

- **Problem**: The second sufficient condition requires Θ ≥ 0 together with "Θ is bounded below" on a subset of each late unit interval of τ.
  - Every nonnegative function is bounded below, so the condition reduces to Θ ≥ 0. That does not make the divergence integral of βΘ − d diverge: for Θ ≡ 0 it equals −d per unit time.
  - The argument in Appendix C.4 uses a positive lower bound on good times of measure at least 1/2 per unit interval (p. 43).
- **Evidence Anchor**: text: Appendix A.3 (p. 21) "or if Θ ≥ 0 and Θ is bounded below on a subset of each late unit interval of τ whose"
- **Why it matters**: A reader who tries to apply (S2) to a new intervention through this sentence would apply a false criterion.
- **Suggestion**: Write: "Θ ≥ 0, and Θ ≥ c > 0 on a subset of each late unit interval whose measure is at least δ > 0".
- **Severity**: Minor
- **Confidence**: 5. I compared the sentence with the proof in Appendix C.4.

### W14: The claim that all results follow one template overstates its reach

- **Problem**: Section 5, the Table 4 caption and Appendix C.3 ("All intervention proofs follow the same two steps") all present the template as universal. Several results take other routes:
  - Remark B.6 says the template step (S1) "is specific to positive priors". So the hard-conditioning Theorems B.5 and B.7, which Section 5 cites, use a convex-potential argument instead.
  - The h = 0 parts of Theorem 5.2 rest on a Gibbs inequality.
  - The positive-probability parts (Theorems 5.3(a) and 5.4(a), Corollary 5.6(b)) construct open basins and use no volume expansion.
- **Evidence Anchor**: text: Section 5 (p. 4) "All results of this section follow one two-step template" with the Table 4 caption (p. 15) "The intervention results all rest on Lemmas C.2 and C.3"
- **Why it matters**: The overstatement misleads a reader about which proofs share their failure modes. It is also inconsistent with Remark B.6.
- **Suggestion**: Write "The null-set results with positive priors follow one two-step template". In Table 4, mark which lemma each result uses.
- **Severity**: Minor
- **Confidence**: 4

### W15: The conclusion says no shared-label result covers three or more fields, but Theorem B.7 does

- **Problem**: Theorem B.7 is stated for the generalised conjunction (22): K conditions with pairwise disjoint supports plus the unconditional field. That is K + 1 fields for any K, so a local result for three or more fields exists.
  - The introduction's version ("there we have no global result and none for three or more fields", p. 2) carries the same ambiguity.
- **Evidence Anchor**: text: Section 9 (p. 8) "for shared labels we have only local results, none for three or more fields"
- **Why it matters**: The conclusion understates the reach of a theorem in the appendix, and it conflicts with that theorem's setting.
- **Suggestion**: Write: "for shared labels we have only local results (Theorem B.7) and no global one".
- **Severity**: Minor
- **Confidence**: 4. The authors may count fields differently, but (22) allows any K.

### W16: The claim of a positive fraction on every one of twenty CIFAR-10 pairs is backed only by a pooled count for twelve of them

- **Problem**: Section 7 states the result pair by pair.
  - Per-pair fractions appear only for the eight selected pairs (Figure 9).
  - For the twelve random pairs, Appendix F.2 reports a pooled count, which is compatible with some pairs at zero.
- **Evidence Anchor**: text: Section 7 (p. 8) "At 2wc the exact field also gives the midpoint a positive fraction on twenty CIFAR-10 pairs" with Appendix F.2 (p. 78) "309 of 6144 (0.050) over the twelve random ones"
- **Why it matters**: The random pairs exist to show that the selection does not decide the result. A pooled count cannot show that for every pair.
- **Suggestion**: Report the twelve per-pair fractions, or reword the claim as a positive pooled fraction.
- **Severity**: Minor
- **Confidence**: 4. I found no per-pair table for the random pairs in the main PDF.

### Questions for Authors

1. Do you agree that under hard conditioning (h = 0), the two-atom example in W3 has the attracting off-atom endpoint 1 + 2w for −1 < w < −1/2? If so, would you state the h = 0 case of negative guidance in Appendix B.3 and in Table 1?
2. In Theorem 5.4(d), is "sufficient, not exact" meant for the event Pr(X1 = z) > 0, where other profiles may be sinks below wc, rather than for ξ⋆ becoming a sink, which Step 2 settles exactly?
3. Can the per-profile use of Lemma C.3 be stated as a lemma? I have in mind this form: the set of sources whose profile converges to a given ξ⋆ with tr Γ(ξ⋆) > 0 is null, whatever the other profiles at z are.
4. What are the per-pair midpoint fractions of the twelve random CIFAR-10 pairs at 2wc, and is any of them zero?

### Minor Issues

- The appendix restates Proposition 5.7 under the name Proposition C.8 (p. 65). This breaks the rule on p. 14 that each main-text result is restated with its original number. Table 15 and Appendix F.2 then cite only C.8.
- Figure 5(a), label-noise row: the entry "0 (Thm 4.2)" cites a theorem that the paper does not contain. It presumably means Theorem 5.1 or Theorem A.2.
- Step 4 of the proof of Theorem 5.4(d) (p. 63): "For B ≠ 0, m ≠ 0" should read κ ≠ 0. The simplex is parametrised by κ, with m = (e^κ − 1)/(e^κ + N − 1).
- Appendix F.2 (p. 79): "here with B/2 for B" should read κ/2, the half log-odds at an edge (Table 3).
- Appendix B.3 (p. 32): for F(ζ) = −w tanh(ζ + Bu), the stated slope −w sech² Bu is the slope at ζ = 0. The profile is ζ = −Bu, where the slope is −w. The conclusion is unchanged.
- Appendix B.3 (p. 33): "at each w ∈ {0, 0.5, 2}" also covers the second example. Its virtual atom vJ = 1 − 0.4w equals 0.8 only at w = 1/2.
- Introduction (p. 1): "a data predictor ends at the attracting fixed points of its prediction (Proposition D.1)" leaves out what Proposition D.1(b) needs: a bounded predictor with finitely many fixed points. It also leaves out that D.1(b) says nothing about fixed points with g′ = 1.
- Table 9 (p. 74): "a regular learned field (Proposition D.1)" relies on "regular", which is defined only through the hypotheses of Proposition D.1(a). Write "a learned field as in Proposition D.1(a)".

### Criterion-Bound Judgements

Calibration status: NOT_CALIBRATED. Criteria binding was unavailable, so every row is judged against general standards for a machine-learning theory submission and claims no conformance with formal venue criteria.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | general standards (binding unavailable) | NOT_ASSESSED | none | Novelty and fit belong to the Journal-Fit Reviewer (D6) | not applicable | no |
| Methodological Rigor | general standards (binding unavailable) | MEETS | S1, S2, S3, S5; W4, W5, W6, W13 | Proofs in my focus are correct; the gaps are omitted verifications that close in a few lines | low | yes |
| Evidence Sufficiency | general standards (binding unavailable) | MEETS | S5, S6; W11, W16 | Certified and one-dimensional numbers reproduce exactly; CIFAR-10 bookkeeping and per-pair data are incomplete but illustrative | low to moderate | yes |
| Argument Coherence | general standards (binding unavailable) | PARTLY_MEETS | W1, W2, W3, W8, W9, W10, W12, W14, W15 | Several figures, tables and remarks state results more broadly or more narrowly than the theorems | moderate | yes |
| Writing Quality | general standards (binding unavailable) | NOT_ASSESSED | none | D5 belongs to the Journal-Fit Reviewer; I report presentation only where it hides scope | not applicable | no |
| Literature Integration | general standards (binding unavailable) | NOT_ASSESSED | none | D2 belongs to the domain seat | not applicable | no |
| Significance & Impact | general standards (binding unavailable) | NOT_ASSESSED | none | Outside the methodology seat | not applicable | no |

## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 4, lower end of the printed range 0.155–0.177
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 4, fail ratio test "0.155–0.177"; value transcribed 0.155 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 4 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 119 gives 119/768 = 0.1549, which rounds to 0.155
comparison_rule: the reported mean 0.155 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1545 <= mean <= 0.1555 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 119; adjacent sums 119/768 = 0.1549; 120/768 = 0.1563

### AR2
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 4, upper end of the printed range 0.155–0.177
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 4, fail ratio test "0.155–0.177"; value transcribed 0.177 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 4 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 136 gives 136/768 = 0.1771, which rounds to 0.177
comparison_rule: the reported mean 0.177 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1765 <= mean <= 0.1775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 136; adjacent sums 135/768 = 0.1758; 136/768 = 0.1771

### AR3
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 6, lower end of the printed range 0.260–0.281
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 6, fail ratio test "0.260–0.281"; value transcribed 0.260 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 6 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 200 gives 200/768 = 0.2604, which rounds to 0.260
comparison_rule: the reported mean 0.260 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2595 <= mean <= 0.2605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 200; adjacent sums 199/768 = 0.2591; 200/768 = 0.2604

### AR4
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 6, upper end of the printed range 0.260–0.281
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 6, fail ratio test "0.260–0.281"; value transcribed 0.281 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 6 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 216 gives 216/768 = 0.2813, which rounds to 0.281
comparison_rule: the reported mean 0.281 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2805 <= mean <= 0.2815 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 216; adjacent sums 215/768 = 0.2799; 216/768 = 0.2813

### AR5
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass"
reported_inputs: "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass (389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6 are feature-space copies of a training image"; value transcribed 0.715 (h = 4) with N = 389
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is a feature-space copy at cosine 0.5 or not and the share is an unweighted mean of N binary items; the sentence pairs 0.715 with h = 4, where it states 389 failures; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 278 gives 278/389 = 0.7147, which rounds to 0.715
comparison_rule: the reported mean 0.715 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7145 <= mean <= 0.7155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 278; adjacent sums 278/389 = 0.7147; 279/389 = 0.7172

### AR6
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass"
reported_inputs: "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass (389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6 are feature-space copies of a training image"; value transcribed 0.752 (h = 6) with N = 622
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is a feature-space copy at cosine 0.5 or not and the share is an unweighted mean of N binary items; the sentence pairs 0.752 with h = 6, where it states 622 failures; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 468 gives 468/622 = 0.7524, which rounds to 0.752
comparison_rule: the reported mean 0.752 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7515 <= mean <= 0.7525 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 468; adjacent sums 467/622 = 0.7508; 468/622 = 0.7524

### AR7
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5, does: it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.170 (h = 4) with N = 389
assumptions: the pair-average statistic of Table 9 holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; "at both bandwidths" makes 0.170 the h = 4 value, where the paragraph states 389 failures; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 66 gives 66/389 = 0.1697, which rounds to 0.170
comparison_rule: the reported mean 0.170 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1695 <= mean <= 0.1705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 66; adjacent sums 66/389 = 0.1697; 67/389 = 0.1722

### AR8
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5, does: it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.170 (h = 6) with N = 622
assumptions: the pair-average statistic of Table 9 holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; "at both bandwidths" makes 0.170 also the h = 6 value, where the paragraph states 622 failures; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 106 gives 106/622 = 0.1704, which rounds to 0.170
comparison_rule: the reported mean 0.170 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1695 <= mean <= 0.1705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 106; adjacent sums 105/622 = 0.1688; 106/622 = 0.1704

### AR9
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"
reported_inputs: "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304" and "at h = 4 and h = 6"; value transcribed 0.560 (h = 4) with N = 389
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is above 0.608 or not and the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.560 goes with the 389 failures at h = 4; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 218 gives 218/389 = 0.5604, which rounds to 0.560
comparison_rule: the reported mean 0.560 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.5595 <= mean <= 0.5605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 218; adjacent sums 217/389 = 0.5578; 218/389 = 0.5604

### AR10
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"
reported_inputs: "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304" and "at h = 4 and h = 6"; value transcribed 0.571 (h = 6) with N = 622
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is above 0.608 or not and the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.571 goes with the 622 failures at h = 6; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 355 gives 355/622 = 0.5707, which rounds to 0.571
comparison_rule: the reported mean 0.571 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.5705 <= mean <= 0.5715 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 355; adjacent sums 355/622 = 0.5707; 356/622 = 0.5723

### AR11
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (pp. 74–75), "At the 99% quantile, 0.608" and "this share is 0.082 and 0.077"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5"; "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.082 (h = 4) with N = 389
assumptions: the pair-average statistic of Table 9 at the 0.608 threshold holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.082 goes with the 389 failures at h = 4; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 32 gives 32/389 = 0.0823, which rounds to 0.082
comparison_rule: the reported mean 0.082 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0815 <= mean <= 0.0825 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 32; adjacent sums 31/389 = 0.0797; 32/389 = 0.0823

### AR12
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (pp. 74–75), "At the 99% quantile, 0.608" and "this share is 0.082 and 0.077"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5"; "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.077 (h = 6) with N = 622
assumptions: the pair-average statistic of Table 9 at the 0.608 threshold holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.077 goes with the 622 failures at h = 6; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 48 gives 48/622 = 0.0772, which rounds to 0.077
comparison_rule: the reported mean 0.077 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0765 <= mean <= 0.0775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 48; adjacent sums 47/622 = 0.0756; 48/622 = 0.0772

### AR13
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"
reported_inputs: "At δ = 1.273, 0.973 (95% Wilson interval [0.966, 0.979]; h = 4) and 0.963 ([0.954, 0.970]; h = 6) of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"; value transcribed 0.841 (h = 4)
assumptions: each ratio-test failure is or is not an extraction at δ = 1.273, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the sentence's h = 4, h = 6 order; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR14
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"
reported_inputs: "At δ = 1.273, 0.973 (95% Wilson interval [0.966, 0.979]; h = 4) and 0.963 ([0.954, 0.970]; h = 6) of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"; value transcribed 0.862 (h = 6)
assumptions: each ratio-test failure is or is not an extraction at δ = 1.273, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the sentence's h = 4, h = 6 order; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR15
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"
reported_inputs: "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"; value transcribed 0.584 (h = 4)
assumptions: each ratio-test failure is or is not an extraction at δ = 0.899, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR16
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"
reported_inputs: "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"; value transcribed 0.566 (h = 6)
assumptions: each ratio-test failure is or is not an extraction at δ = 0.899, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR17
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"
reported_inputs: "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint, against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.290 (h = 4) with N = 389
assumptions: each ratio-test failure is or is not nearer the pair average than either endpoint, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (389 at h = 4), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 113 gives 113/389 = 0.2905, which rounds to 0.290
comparison_rule: the reported mean 0.290 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2895 <= mean <= 0.2905 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 113; adjacent sums 112/389 = 0.2879; 113/389 = 0.2905

### AR18
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"
reported_inputs: "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint, against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.318 (h = 6) with N = 622
assumptions: each ratio-test failure is or is not nearer the pair average than either endpoint, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (622 at h = 6), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 198 gives 198/622 = 0.3183, which rounds to 0.318
comparison_rule: the reported mean 0.318 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3175 <= mean <= 0.3185 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 198; adjacent sums 197/622 = 0.3167; 198/622 = 0.3183

### AR19
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"
reported_inputs: "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.645 (h = 4) with N = 389
assumptions: each ratio-test failure does or does not clear the cosine floor of 0.5 to its pair's pixel average, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (389 at h = 4), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 251 gives 251/389 = 0.6452, which rounds to 0.645
comparison_rule: the reported mean 0.645 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6445 <= mean <= 0.6455 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 251; adjacent sums 250/389 = 0.6427; 251/389 = 0.6452

### AR20
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"
reported_inputs: "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.641 (h = 6) with N = 622
assumptions: each ratio-test failure does or does not clear the cosine floor of 0.5 to its pair's pixel average, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (622 at h = 6), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 399 gives 399/622 = 0.6415, which rounds to 0.641
comparison_rule: the reported mean 0.641 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6405 <= mean <= 0.6415 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 399; adjacent sums 398/622 = 0.6399; 399/622 = 0.6415

### AR21
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.036 (lowest seed at h = 4) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 4, so 0.036 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 28 gives 28/768 = 0.0365, which rounds to 0.036
comparison_rule: the reported mean 0.036 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0355 <= mean <= 0.0365 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 28; adjacent sums 27/768 = 0.0352; 28/768 = 0.0365

### AR22
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.061 (highest seed at h = 4) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 4, so 0.061 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 47 gives 47/768 = 0.0612, which rounds to 0.061
comparison_rule: the reported mean 0.061 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0605 <= mean <= 0.0615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 47; adjacent sums 46/768 = 0.0599; 47/768 = 0.0612

### AR23
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048"; "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.049 (lowest seed at h = 6) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 6, so 0.049 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 38 gives 38/768 = 0.0495, which rounds to 0.049
comparison_rule: the reported mean 0.049 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0485 <= mean <= 0.0495 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 38; adjacent sums 37/768 = 0.0482; 38/768 = 0.0495

### AR24
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048"; "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.083 (highest seed at h = 6) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 6, so 0.083 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 64 gives 64/768 = 0.0833, which rounds to 0.083
comparison_rule: the reported mean 0.083 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0825 <= mean <= 0.0835 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 64; adjacent sums 63/768 = 0.0820; 64/768 = 0.0833

### AR25
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.037 (first pair, w/wc = 1.1) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 19 gives 19/512 = 0.0371, which rounds to 0.037
comparison_rule: the reported mean 0.037 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0365 <= mean <= 0.0375 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 19; adjacent sums 18/512 = 0.0352; 19/512 = 0.0371

### AR26
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.125 (first pair, w/wc = 2) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 64 gives 64/512 = 0.1250, which rounds to 0.125
comparison_rule: the reported mean 0.125 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1245 <= mean <= 0.1255 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 64; adjacent sums 64/512 = 0.1250; 65/512 = 0.1270

### AR27
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.107 (first pair, w/wc = 5) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 55 gives 55/512 = 0.1074, which rounds to 0.107
comparison_rule: the reported mean 0.107 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1065 <= mean <= 0.1075 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 55; adjacent sums 54/512 = 0.1055; 55/512 = 0.1074

### AR28
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.086 (first pair, w/wc = 10) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 44 gives 44/512 = 0.0859, which rounds to 0.086
comparison_rule: the reported mean 0.086 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0855 <= mean <= 0.0865 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 44; adjacent sums 44/512 = 0.0859; 45/512 = 0.0879

### AR29
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.039 (second pair, w/wc = 1.1) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 20 gives 20/512 = 0.0391, which rounds to 0.039
comparison_rule: the reported mean 0.039 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0385 <= mean <= 0.0395 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 20; adjacent sums 19/512 = 0.0371; 20/512 = 0.0391

### AR30
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.357 (second pair, w/wc = 2) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 183 gives 183/512 = 0.3574, which rounds to 0.357
comparison_rule: the reported mean 0.357 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3565 <= mean <= 0.3575 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 183; adjacent sums 182/512 = 0.3555; 183/512 = 0.3574

### AR31
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.869 (second pair, w/wc = 5) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 445 gives 445/512 = 0.8691, which rounds to 0.869
comparison_rule: the reported mean 0.869 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8685 <= mean <= 0.8695 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 445; adjacent sums 444/512 = 0.8672; 445/512 = 0.8691

### AR32
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.992 (second pair, w/wc = 10) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 508 gives 508/512 = 0.9922, which rounds to 0.992
comparison_rule: the reported mean 0.992 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9915 <= mean <= 0.9925 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 508; adjacent sums 507/512 = 0.9902; 508/512 = 0.9922

### AR33
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 1.1 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 1.1 wc: sources "2048", τ̃ = 10^2 "0.0015"; value transcribed 0.0015 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 3 gives 3/2048 = 0.00146, which rounds to 0.0015
comparison_rule: the reported mean 0.0015 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00145 <= mean <= 0.00155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3; adjacent sums 3/2048 = 0.00146; 4/2048 = 0.00195

### AR34
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 1.1 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 1.1 wc: sources "2048", τ̃ = 10^4 "0.0015"; value transcribed 0.0015 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 3 gives 3/2048 = 0.00146, which rounds to 0.0015
comparison_rule: the reported mean 0.0015 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00145 <= mean <= 0.00155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3; adjacent sums 3/2048 = 0.00146; 4/2048 = 0.00195

### AR35
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 2 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 2 wc: sources "2048", τ̃ = 10^2 "0.1406"; value transcribed 0.1406 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 288 gives 288/2048 = 0.14063, which rounds to 0.1406
comparison_rule: the reported mean 0.1406 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.14055 <= mean <= 0.14065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 288; adjacent sums 287/2048 = 0.14014; 288/2048 = 0.14063

### AR36
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 2 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 2 wc: sources "2048", τ̃ = 10^4 "0.1406"; value transcribed 0.1406 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 288 gives 288/2048 = 0.14063, which rounds to 0.1406
comparison_rule: the reported mean 0.1406 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.14055 <= mean <= 0.14065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 288; adjacent sums 287/2048 = 0.14014; 288/2048 = 0.14063

### AR37
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 5 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 5 wc: sources "2048", τ̃ = 10^2 "0.6777"; value transcribed 0.6777 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1388 gives 1388/2048 = 0.67773, which rounds to 0.6777
comparison_rule: the reported mean 0.6777 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.67765 <= mean <= 0.67775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1388; adjacent sums 1387/2048 = 0.67725; 1388/2048 = 0.67773

### AR38
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 5 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 5 wc: sources "2048", τ̃ = 10^4 "0.6777"; value transcribed 0.6777 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1388 gives 1388/2048 = 0.67773, which rounds to 0.6777
comparison_rule: the reported mean 0.6777 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.67765 <= mean <= 0.67775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1388; adjacent sums 1387/2048 = 0.67725; 1388/2048 = 0.67773

### AR39
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row simplex (d = 8, N = 9 atoms, w = 5 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row simplex, d 8, N 9, w 5 wc: sources "2048", τ̃ = 10^2 "0.0205"; value transcribed 0.0205 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 42 gives 42/2048 = 0.02051, which rounds to 0.0205
comparison_rule: the reported mean 0.0205 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.02045 <= mean <= 0.02055 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 42; adjacent sums 41/2048 = 0.02002; 42/2048 = 0.02051

### AR40
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row simplex (d = 8, N = 9 atoms, w = 5 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row simplex, d 8, N 9, w 5 wc: sources "2048", τ̃ = 10^4 "0.0205"; value transcribed 0.0205 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 42 gives 42/2048 = 0.02051, which rounds to 0.0205
comparison_rule: the reported mean 0.0205 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.02045 <= mean <= 0.02055 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 42; adjacent sums 41/2048 = 0.02002; 42/2048 = 0.02051

### AR41
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row rectangle (d = 2, N = 4 atoms, w = 5), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row rectangle, d 2, N 4, w 5: sources "2048", τ̃ = 10^2 "0.2461"; value transcribed 0.2461 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 504 gives 504/2048 = 0.24609, which rounds to 0.2461
comparison_rule: the reported mean 0.2461 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.24605 <= mean <= 0.24615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 504; adjacent sums 504/2048 = 0.24609; 505/2048 = 0.24658

### AR42
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row rectangle (d = 2, N = 4 atoms, w = 5), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row rectangle, d 2, N 4, w 5: sources "2048", τ̃ = 10^4 "0.2461"; value transcribed 0.2461 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 504 gives 504/2048 = 0.24609, which rounds to 0.2461
comparison_rule: the reported mean 0.2461 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.24605 <= mean <= 0.24615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 504; adjacent sums 504/2048 = 0.24609; 505/2048 = 0.24658

### AR43
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row box (d = 8, N = 256 atoms, w = 5), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row box, d 8, N 256, w 5: sources "512", τ̃ = 10^2 "0.0039"; value transcribed 0.0039 with N = 512 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (512; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 2 gives 2/512 = 0.00391, which rounds to 0.0039
comparison_rule: the reported mean 0.0039 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00385 <= mean <= 0.00395 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2; adjacent sums 1/512 = 0.00195; 2/512 = 0.00391

### AR44
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row box (d = 8, N = 256 atoms, w = 5), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row box, d 8, N 256, w 5: sources "512", τ̃ = 10^4 "0.0020"; value transcribed 0.0020 with N = 512 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (512; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 1 gives 1/512 = 0.00195, which rounds to 0.0020
comparison_rule: the reported mean 0.0020 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00195 <= mean <= 0.00205 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1; adjacent sums 1/512 = 0.00195; 2/512 = 0.00391
