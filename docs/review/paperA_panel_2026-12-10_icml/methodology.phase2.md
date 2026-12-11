# Peer Review Report: Methodology Seat (Peer Reviewer 1)

## Reviewer Information

Reviewer role: methodology (Reviewer Configuration Card #2, Peer Reviewer 1).

Reviewer identity: applied mathematician working on nonautonomous and singularly perturbed ODE dynamics (blow-up rescaling, slow-fast systems, Lyapunov-Perron constructions and invariant manifolds, Carathéodory solutions with BV coefficients) and on interval-arithmetic computer-assisted proofs.

Review focus: definitions and hypotheses, proof structure, faithfulness of proof sketches, and the proof status of numerical evidence (proved, interval-certified, a posteriori floating point, formal, finite-time proxy). Out of scope for this seat: venue fit, precedence and novelty against the literature, the learned-network experiments as machine learning, and privacy.

## Overall Assessment

**Recommendation**: Minor Revision

**Confidence**: 4 of 5. The mathematics is within my core expertise, and I checked every proof listed below line by line. My confidence is lower on the learned experiments and on the paper's place in the memorisation literature, which are outside this seat.

**Summary Assessment**: The submission studies the exact conditional flow-matching field of a finite training set and asks which interventions can move the endpoint law of the probability-flow ODE off the training atoms. The interventions are label noise, positive mixtures, guidance with bounded-variation schedules, two- and multi-field combinations, and negative prompts. The method is a two-step template, verified for each intervention: convergence from finite kinetic energy, then volume expansion off the support. At ties it adds a blow-up profile analysis with a Lyapunov-Perron spectral criterion. I checked Lemmas C.2-C.4, Theorems 5.1-5.4, Proposition 5.5, Proposition C.8, Lemmas C.9-C.12, Theorems C.13-C.14, Corollary C.15, Proposition D.1 and Proposition F.2. I found no gap that affects a stated result. Explicit counterexamples show that the hypotheses are needed. The critical case w = wc is settled in every training set. The proof status of the numerical evidence is labelled with unusual care.

The weaknesses are presentation defects that can be repaired:
- B has two normalisations, one of them in the headline threshold.
- The main text does not carry the w = wc half of the claim "exactly above wc, in every training set".
- The Theorem 5.2 sketch leaves out its key step.
- Some numerical statements cannot fail by construction, yet they sit beside checks that can.
- Several claims in the prose are broader than what is proved.

None of these needs new mathematics, so I recommend minor revision.

## Proof Verification Log

What I checked, and what status I give it. "Checked" means I followed every step against the stated hypotheses.

- **Lemma C.2 (convergence from finite kinetic energy). Checked.** The ω-limit argument uses a uniform speed bound off C′, which is stated.
- **Lemma C.3 (volume expansion makes off-support basins null). Checked.** The Liouville formula and Fatou's lemma are applied on the bounded image, using the stated bound on the flow map (the larger of |ξ| and the bound on m̄). The set is Borel. The paper also covers how null sets travel back to the source. With a Carathéodory right-hand side, the flow maps are C¹ diffeomorphisms by Sontag (1998), Theorem 54, Proposition C.3.6 and Lemma/Exercise C.4.1(f), as cited in the paragraph on solutions in Appendix C.2. This is exactly the regularity the null-set transfer needs.
- **Lemma C.4. Checked.** Integration by parts against a BV schedule, with the relative-entropy bound log(1/p_min).
- **Theorem 5.1. Checked.** This includes the compactness argument for an arbitrary mixing measure on the closed simplex, and the good-times plus Chebyshev step.
- **Theorem 5.2. Checked.**
  - (a) and (c): the identity for Θ, the mean-square smallness of m_w on unit intervals of τ, and the bounded growth of β per interval.
  - (b): the Gibbs bound (27).
- **Theorem 5.3. Checked.** The barriers, and the cubic bound at w ≤ wc.
- **Theorem 5.4. Checked.**
  - The off-tie estimates of order e^{−cβ}, with derivatives of order β²e^{−cβ}, are uniform.
  - The Lyapunov-Perron contraction in Step 4 holds.
  - The null set is a countable union of Lipschitz graphs.
  - The potential and face-condition steps hold, and so does the simplex value of wc in (d).
- **Proposition 5.5, Proposition C.8, Lemmas C.9-C.12, Theorems C.13-C.14 and Corollary C.15. Checked.** Theorem C.14 uses cubic pinning plus a cone estimate.
- **Proposition D.1. Checked.**
- **Proposition F.2 and Lemma F.1 (interval-certified lower bounds on sink basins). Checked.** This covers the forward-invariance bootstrap and the stopping rules of Algorithm 1.
- **Status of the numbers.** Interval-certified: the sink lower bounds of Proposition F.2. Floating point, with stopping rules from the proofs: Table 17 and the two-atom column of Table 2. Finite-time proxies: the triangle and simplex fractions, and the CIFAR-10 classifications after the handoff. Formal: the near-threshold law of Figure 2(b).
- **Independent recomputation.** All of these agree with the manuscript:
  - wc for B = 1, 2, 3, and the triangle and simplex thresholds 1.160 and 4.802.
  - The Table 14 interval (3.41, 6.06) at s = 0.91.
  - The Table 17 entry 0.406 at B = 1, w = 2wc. My own bisection gives 0.4059.
  - The absence of a sink profile in the opposing-preferences example, for w up to 10^4.
  - The six nonzero learned cells of Table 2, from Table 19.

contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "a numerical check whose epistemic status is mislabelled or not separated from tautological checks"
Basis: Every headline proof I checked is complete. Three defects are repairable without new mathematics: W4 (a column labelled "exact" that holds floating-point and finite-time proxy values), W5 (statements that cannot fail by construction, presented beside checks that can) and W3 (a main-text sketch that leaves out the step a reader must verify). W8 adds a smaller problem: results that are proved only in the supplementary extended version.

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "a quantifier or scope stated more loosely in prose than in the theorem, terminology used in two senses"
Basis: B and "log-odds" are each used in two senses, one of them in the headline threshold (W1). The main text claims exactness at wc in every training set but does not carry the argument (W2). Several sentences in the introduction and in Sections 1 and 6 are broader than the theorems behind them (W6, W7, W9). None of these changes what the paper contributes.

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### S1: One template, checked per intervention, with a proof roadmap
Every intervention result rests on the same two steps. (S1) is convergence from finite kinetic energy (Lemma C.2). (S2) is volume expansion off the support, via div = βΘ − d (Lemma C.3). Table 4 lists what each result uses, and Table 5 shows where the interventions differ: in how the energy and the divergence are controlled. A reader can therefore check one lemma pair once, and then only the per-intervention bounds on energy and Θ. I did this, and every route closed.
**Evidence Anchor**: table: p. 15, Table 4, Proof roadmap, review lines 770-783

### S2: Null sets are carried back to the source correctly
The almost-every claims need more than a measure-zero set at a late time. They need it pulled back to time 0 through flow maps whose right-hand side is only measurable in time. Lemma C.3 proves that the bad set is null at a late time, using Liouville's formula and Fatou's lemma on a bounded image. The paragraph on solutions in Appendix C.2 gives C¹ flow maps for Carathéodory right-hand sides, with exact citations to Sontag, and Step 3 of Lemma C.3 transfers the null set. This is the regularity point that papers on flows with nonsmooth-in-time coefficients most often skip.
**Evidence Anchor**: text: p. 37, App. C.3, review line 2010 "Lemma C.3 (Volume expansion makes off-support basins null)."

### S3: The spectral criterion rests on a genuine Lyapunov-Perron construction
Theorem 5.4 builds the attracting set at a nondegenerate profile from these parts:
- uniform off-tie estimates of order e^{−cβ}, with derivatives of order β²e^{−cβ};
- a contraction argument in Step 4;
- a countable union of Lipschitz graphs for the null part.

The estimates are uniform in the variables that the conclusions quantify over. I found no hidden uniformity assumption.
**Evidence Anchor**: text: p. 54, App. C.7, review line 2931 "Step 4 (Lyapunov–Perron graph)."

### S4: The critical, degenerate case is settled in every training set, with the right quantifier
At w = wc the profile is nonhyperbolic and Theorem 5.4 does not apply. Theorem C.14 handles this case in any training set by cubic pinning of the profile plus a cone estimate, and Corollary C.15 states the conclusion with the correct measure qualifier. Part (c) requires the source to charge every nonempty open set, and the conclusion notes that an absolutely continuous source may put no mass on the basin.
**Evidence Anchor**: text: p. 65, App. C.9, review line 3525 "Theorem C.14 (The conjunction at the critical guidance, in any training set)."

### S5: Explicit counterexamples show the hypotheses are needed
- Example A.1 shows that the exceptional set of Theorem 5.1 can be a hyperplane.
- Remark B.6 shows that under hard conditioning the limit need not lie in C′.
- The opposing-preferences example shows that Proposition 5.5's necessary condition is not sufficient. I confirmed numerically that it has no sink profile for any w in a grid up to 10^4.
- The paragraph "The hypotheses are needed" in Appendix D shows that integrability of the Lipschitz bound cannot be dropped.
**Evidence Anchor**: text: p. 22, App. A.3, review line 1131 "Opposing preferences alone can leave the midpoint repelling for every w ≥ 0."

### S6: The interval-certified sink bounds are correct and honestly scoped
Proposition F.2 gives interval-certified lower bounds on the basin probability of every sink row. This includes the simplex at 1.1wc and 2wc, where no sampled source lands. The paper says explicitly that these bounds are not estimates of basin size. The forward-invariance bootstrap in Lemma F.1 is correct.
**Evidence Anchor**: text: p. 75, App. F.2, review line 4097 "they come from a ball around x0 = 0 and are not estimates of the basin size"

### S7: The status of each numerical claim is labelled throughout the appendices
Examples of these labels:
- Table 17 says its entries are not verified by interval arithmetic.
- The near-threshold law is called "a formal law, not a theorem" (line 2653).
- Table 7 says its source and saddle rows agree with Theorem 5.4(c) "without testing it" (line 1250).
- The CIFAR-10 envelope check is called "a floating-point evaluation on stored trajectories, not a certification" (line 4292).
- The stress test is called a sanity check, not evidence.

W4 and W5 below concern the few places where the main text does not keep up this standard.
**Evidence Anchor**: text: p. 70, App. F.1, review line 3844 "The stress test is a sanity check of theorems that exclude blends, not evidence"

### S8: Per-seed counts make the learned results recomputable, and they recompute
Table 19 gives the per-seed counts behind Table 2. From these counts I recomputed the six nonzero learned cells of Table 2 (mean and population s.d. over five seeds of count/2048). Every value agrees with the printed digits. For example, velocity-oracle at B = 1, 2wc gives 0.294 ± 0.152, and data-oracle on the triangle gives 0.143 ± 0.004. The thresholds, the Table 14 interval and the Table 17 entry also recompute (see the Proof Verification Log).
**Evidence Anchor**: table: p. 81, Table 19, review line 4382

### W1: The symbol B and the word "log-odds" each carry two normalisations, including in the headline threshold
**Problem**: Equation (12) defines B(p) = ½ log(p(a)/p(b)) but calls it the "log-odds restricted to the tie". The paper then uses both readings:
- The abstract (line 031) and Theorem 5.3(c) (line 248) say the conditions have log-odds ±2B and 2B_k, so there B is half the log-odds.
- Contribution 2 (lines 105-106) says the two examples have "log-odds B, 0, −B", so there B is the log-odds itself.
- The appendix (line 2716) calls the same quantity "half log-odds".
- In the triangle and simplex configurations the priors are p_{k,j} ∝ e^{B·1{j=k}} (line 3180). There B is the full log-odds at an edge, which is why Table 6 (line 1172) has to substitute "B/2 for B".
- Table 2 uses the two conventions in adjacent rows ("two atoms, B = 1" and "triangle, B = 2").

**Evidence Anchor**: text: p. 2, Contribution 2, review lines 105-106 "their midpoint, with log-odds B, 0, −B, the conjunction"
**Why it matters**: The headline threshold wc = 1/sinh²B is exponentially sensitive to B: wc is 0.724 at B = 1 and 0.076 at B = 2. A reader who takes Contribution 2 at its word and sets B equal to the log-odds gets a threshold that is off by roughly a factor of ten at moderate log-odds. Abstract and introduction disagree on this. The theorem statements themselves are precise.
**Suggestion**: Call B(p) the "half log-odds" everywhere, including at (12) and in Contribution 2. Alternatively, write the log-odds as 2B, 0, −2B wherever they are named. Use a separate symbol for the prior parameter of the triangle and simplex configurations, so that Table 2 and Table 16 do not mix the two conventions.
**Severity**: Minor
**Confidence**: 5 — core expertise: checked by reading (12), Theorem 5.3(c), the appendix at line 2716 and the simplex construction side by side

### W2: The main text does not carry the w = wc half of "exactly above wc, in every training set"
**Problem**: Contribution 2 says the conjunction gives the midpoint positive probability "exactly above wc ... in every training set", citing Theorem 5.3 and Corollary C.15. Theorem 5.3 is the one-dimensional two-atom case. Theorem 5.4, the general-dimension tool in the main text, needs a hyperbolic profile. At w = wc the profile is nonhyperbolic, so in a general training set the "at or below" half rests on Theorem C.14 (pinning plus a cone estimate). Theorem C.14 is neither stated nor sketched in the main text, which only points to it.
**Evidence Anchor**: text: p. 7, Sec. 5.3, review line 365 "a null basin, and at wc Theorem C.14 applies."
**Why it matters**: Under the venue's rule that the main text must carry its claims, the exactness of the threshold is a headline claim. Its hardest case is the degenerate one, and that case is proved only in the appendix. The claim is true. I checked Theorem C.14 and Corollary C.15.
**Suggestion**: State Corollary C.15 in Section 5.3 with a two-line sketch: below wc the profile repels; at wc, F_w(ζ) = κζ³ + O(ζ⁵) with κ > 0 pins the profile, and a cone estimate keeps the trajectory from approaching the tie. Alternatively, qualify Contribution 2 to "positive above wc, null below; the critical case is App. C.9".
**Severity**: Minor
**Confidence**: 5 — core expertise: degenerate equilibria and blow-up at nonhyperbolic points

### W3: The main-text sketch of Theorem 5.2 leaves out the step that makes (S2) work, and the appendix sketch sits under the wrong result
**Problem**: In the main text, the (S2) sketch for Theorem 5.2 stops at the identity Θ = r² − |m_w|² + w(1+w)|m_c − m_u|² + o(1) and the remark that the last term is nonnegative. It does not say why |m_w|² is small near an off-support limit. In the proof, m_w is small only in mean square on unit intervals of τ, and β grows by a bounded factor per interval. That is what turns the identity into volume expansion. The sketch also does not say that c < 0 reduces to w ≥ 0 by exchanging p and q. Separately, the appendix "Proof sketch. For (a), (S1) survives the negative coefficient" (p. 44, line 2416) follows Proposition C.5 and its parts (a) and (b), but its content concerns Theorem 5.2(a) and (b).
**Evidence Anchor**: text: p. 5, Sec. 5.2, review line 268 "the last term is nonnegative for w ≥ 0."
**Why it matters**: A nonnegative term only lowers the requirement to −|m_w|². Without the mean-square step, the sketch suggests the bound is pointwise, and a reader cannot check (S2) from the main text. The misplaced appendix sketch sends a reader looking for the argument to the wrong result.
**Suggestion**: Add one sentence to the main-text sketch: m_w is small in mean square on unit τ-intervals and β grows by a bounded factor per interval, so the average of Θ over each interval stays above a positive multiple of r²; the case c < 0 follows by exchanging p and q. Move the appendix sketch to just before "Proof of the guidance case of Theorem 5.2(a), and of (b)", and give it that heading.
**Severity**: Minor
**Confidence**: 5 — core expertise: Carathéodory flows and averaged divergence estimates

### W4: Main-text Table 2 labels floating-point and finite-time-proxy values as "exact"
**Problem**: The column header of Table 2 is "exact".
- The two-atom entries are floating-point bisection on a stiff ODE, with stopping rules taken from the proofs. Table 17's caption says these are not verified by interval arithmetic.
- The triangle entries are Monte Carlo fractions of the finite-time proxy |ξ| < 5 at τ̃ = 10⁴. Appendix F.2 (line 4050) says this proxy is not forward invariant.

The caption explains the triangle sampling but does not give the status of either kind of entry.
**Evidence Anchor**: text: p. 8, Table 2 caption, review line 386 "exact: probability under π0 , for the triangle the fraction of 4096 sources"
**Why it matters**: The table compares learned networks with these entries ("within 0.012 of the exact field's fraction"). A reader of the main text alone cannot tell that the reference values are computed, not proved. The two-atom value 0.406 is right: I recomputed 0.4059 independently. The problem is the label, not the number.
**Suggestion**: Rename the column "exact field (computed)". In the caption, state that the two-atom entries are floating-point bisections with stopping rules from the proofs, not interval-verified, and that the triangle entries are fractions of a finite-time proxy. Add that Proposition F.2 certifies positivity, but not the size, of the triangle sink basin.
**Severity**: Minor
**Confidence**: 5 — core expertise: interval-arithmetic computer-assisted proofs

### W5: Statements that cannot fail by construction are presented beside checks that can
**Problem**: Three statements cannot fail by construction:
- The headline sentence of Figure 9 says the exact field sends no CIFAR-10 source to the midpoint below wc. But below threshold the classifier "assigns every nonzero projection to a pair atom by Theorem 5.3(b)" (Appendix F.2, lines 4256-4257), so this outcome is an input of the method, not an output.
- Section 7 (lines 415-416) lists "the midpoint probability of Theorem 5.3 is zero below wc" as numerical evidence. This is the statement of Theorem 5.3(b), as Table 17's caption itself says.
- The 143 of 3841 random signed combinations with F′ < 0 that all subtract an intermediate prior (lines 422-424) check a proved implication, Proposition 5.5(a). They can fail only through a coding error.

Section 7 opens with "where they can fail they agree with the theorems", but it marks only the source and saddle rows as checks that do not test the theory.
**Evidence Anchor**: text: p. 79, Figure 9 caption, review line 4327 "exact guided label averaging sends no source to the midpoint"
**Why it matters**: Results that hold by design, consistency checks of code, and genuinely falsifiable checks all appear in one evidence list. The falsifiable checks are the agreement across handoff tolerances, backward integration from the trapping wall and outer root, and the learned networks. Mixing them overstates how much the numerics test the theory. The paper's own appendix discipline (S7) shows the authors can keep these apart.
**Suggestion**: In Section 7 and the Figure 9 caption, split the numerical statements into three groups:
1. Outcomes fixed by a theorem that is used as a stopping rule or classifier.
2. Code-consistency checks of proved implications.
3. Checks that could have failed.

Drop the below-wc clause from the headline sentence of Figure 9, or mark it "by construction".
**Severity**: Minor
**Confidence**: 4 — core expertise for the logic; the CIFAR-10 pipeline itself was read, not rerun

### W6: The ε⁻² Lipschitz requirement is informal, and Section 1 states it more broadly than the argument supports
**Problem**: The paper says that matching the exact field at a tie needs a spatial Lipschitz constant "of order ε−2" (Section 6, line 400; Section 1, line 138).
- "Matching" is not defined: no norm, no tolerance, no neighbourhood is given.
- The Appendix D argument (lines 3688-3690) is a mean-value bound on the data predictor. It gives a lower bound of order ε⁻², not an order, and the corresponding bound for the velocity field (m − x)/ε would be of order ε⁻³.
- Section 1 says "the exact blend needs a Lipschitz constant of order ε−2". Yet Appendix D itself shows that a time-independent predictor with bounded derivatives reproduces the same attraction threshold (line 3685), and Proposition D.1 says that attracting fixed points of a one-dimensional data predictor carry mass. So reaching a blend does not need ε⁻². Matching the exact field near the tie does.

**Evidence Anchor**: text: p. 8, Sec. 6, review line 400 "Matching the exact field at a tie requires a spatial Lipschitz"
**Why it matters**: This is the paper's main bridge from exact fields to learned ones. As written, it reads as a theorem about what any learned field needs in order to blend, which the paper does not prove and its own example contradicts.
**Suggestion**: State it as a lemma. If an approximation of the posterior mean is uniformly within δ of the exact mean on a neighbourhood of width Cε² around the tie, with δ less than half the variation of the exact mean there, then its spatial Lipschitz constant is at least c/ε². For the velocity field the bound is c/ε³. Then reword Section 1 to say that matching the exact field near a tie, not blending, needs this scale.
**Severity**: Minor
**Confidence**: 4 — core expertise for the analysis; the learned-network side is outside this seat

### W7: Three sentences in the introduction are broader than the results they summarise
**Problem**: 
- "The support of the regression target is fixed by the number and signs of the combined fields" (line 100). Proposition 5.5 makes number and signs necessary, not sufficient. With three fields and one subtracted, whether the support leaves the training set also depends on intermediate log-odds and on magnitudes (Proposition 5.5(b), the opposing-preferences example, and Limitations line 421: "Proposition 5.5 is necessary only"). The phrase also says "regression target", which is the field, where "endpoint law" is meant.
- Contribution 1 (lines 097-098) says "among combinations of exact fields with constant coefficients" but omits the normalisation Σc_k = 1, which Proposition 5.5 assumes (lines 373-374). Without it the sentence cannot hold as written: for the single subtracted field −v_p, dx/dτ = x − m_p, so the atoms become repelling rest points.
- "Every endpoint is determined there" (line 082) can be read as a claim that the theory determines every endpoint law. The Limitations section says nonhyperbolic profiles and degenerate faces are not classified.

**Evidence Anchor**: text: p. 2, Sec. 1, review line 100 "t → 1 the support of the regression target is fixed by the"
**Why it matters**: Each is a scope or quantifier that is looser in the prose than in the theorem. The first is the summary a memorisation theorist will quote.
**Suggestion**: Write "as t → 1, whether the endpoint law can leave the training set is constrained by the number and signs of the combined fields". Add "summing to one" (or "affine") to Contribution 1. Replace "every endpoint is determined there" with "the field is explicit and each endpoint is a deterministic function of the source".
**Severity**: Minor
**Confidence**: 5 — core expertise: reading formal statements against their informal summaries

### W8: The reproducibility statement says all results are proved in the appendices, but several are proved only in the supplementary extended version
**Problem**: The reproducibility paragraph says all results are proved in the appendices. But several results are only sketched in the appendices, with the full proof deferred to the supplement:
- Theorem B.7 (line 1631, "The supplementary material gives the full proof").
- Example A.1 (line 2197).
- The post-handoff envelope and the single-atom retention rule behind the CIFAR-10 classifications (lines 4286-4287).
- The per-source trapping test (line 4100).

I confirmed that the supplementary extended version states and proves them, as Proposition F.10, Corollary F.11, Proposition F.12, Propositions F.4-F.5 and Theorem B.7. However, its result numbering differs from the manuscript's. For example, the supplement's Proposition F.1 is the manuscript's Proposition C.8.
**Evidence Anchor**: text: p. 16, reproducibility statement, review line 844 "Every assumption is stated where it is used, and all results are proved in the appendices."
**Why it matters**: No headline theorem depends on these results. The CIFAR-10 fractions they support are correctly called "uncertified magnitudes" of a probability that Corollary C.15 makes positive. Still, the statement is inaccurate, and the differing numbering makes cross-checking error-prone.
**Suggestion**: Change the statement to "proved in the appendices or, where marked, in the supplementary extended version". Cite each deferred result by its supplement number, or align the numbering of the two documents.
**Severity**: Minor
**Confidence**: 5 — core expertise; I read the deferred statements and proofs in the supplement

### W9: Two quantitative statements in the prose disagree with what is proved
**Problem**: 
- Appendix A says the bound under hard conditioning exceeds the rate ε "only by a factor of order log(1/ε)". But (27), and the sketch at line 2422, bound the squared distance by ε²(C + 2w log N log(1/ε)). The distance therefore exceeds ε by a factor of order (log(1/ε))^{1/2}, which is better than stated.
- Section 5.3 (lines 374-375) says equal scales "s_neg = s ≤ 10 never blend there". Appendix C.8 (lines 3375-3376) proves that they never blend "at any s > 0". The main text reports the grid range instead of the theorem.

**Evidence Anchor**: text: p. 20, App. A, review line 1095 "Our bound exceeds the rate ε of the unguided"
**Why it matters**: Both statements understate the proved result. They are harmless for correctness, but a careful reader comparing the main text with the appendix will stop at each.
**Suggestion**: Write "a factor of order (log(1/ε))^{1/2}". In Section 5.3, write "equal scales never blend there, at any s > 0 (Appendix C.8)".
**Severity**: Minor
**Confidence**: 5 — core expertise: read directly off (27) and the cubic in Appendix C.8

## Questions for Authors

1. **Uniformity in Theorem 5.2.** In the (S2) step, is the o(1) in (26) uniform along a trajectory once it is within a fixed distance of its off-support limit? For schedules, how does the mean-square bound on m_w depend on the upper bound of w? A one-line statement of these dependencies would let a reader check the main-text sketch.
2. **Table 2, triangle column.** For the triangle column, how many of the 4096 sources pass the per-source certified trapping test, as opposed to the finite-time proxy? Could the column report the certified count, with the proxy count in parentheses?
3. **Normalisation of B.** Which normalisation of B is intended in Contribution 2 and in the "triangle, B = 2" rows of Table 2? Would you adopt a separate symbol for the simplex prior parameter?
4. **The ε⁻² claim.** Can it be stated as a lemma with an explicit norm, tolerance and neighbourhood of the tie, separately for the data predictor and for the velocity field?

## Minor Issues

- The symbol wc means 1/sinh²B for two atoms and (1 − m²)/m² for the triangle and simplex, and Table 2 uses wc for both in adjacent rows. A subscript, or a note in the caption, would help.
- The result numbering differs between Appendix F of the manuscript and the supplementary extended version (see W8). A concordance table would remove the ambiguity.

## Criterion-Bound Judgements

Calibration Status: NOT_CALIBRATED

This seat cannot know the final panel topology and does not upgrade itself from a candidate profile. Judgements are criterion-bound and are not summed or ranked.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Reasoning | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | contract D6, journal-fit seat | NOT_ASSESSED | none | Precedence is a blind spot of this seat | Out of scope | No |
| Methodological Rigor | contract D1 | MEETS | S1-S6; W3, W4, W5, W8 | Every headline proof checks. The defects are in sketches and labels, not in proofs | Learned experiments read, not rerun | Yes, repairable |
| Evidence Sufficiency | contract D1 | MEETS | S6, S8; W4 | Theorems carry the claims; the numerics are illustrations and are mostly labelled as such | Proxy fractions not re-derived | No |
| Argument Coherence | contract D3 | PARTLY_MEETS | W1, W2, W6, W7, W9 | Prose is looser than the theorems in a few places, including the headline threshold's B | None beyond the text | Yes, repairable |
| Writing Quality | contract D5, journal-fit seat | NOT_ASSESSED | none | Not this seat's remit | Out of scope | No |
| Literature Integration | contract D2, domain seat | NOT_ASSESSED | none | Blind spot of this seat | Out of scope | No |
| Significance and Impact | contract D6, journal-fit seat | NOT_ASSESSED | none | Not this seat's remit | Out of scope | No |

What remains unresolved and bears on the decision is methodological rigor (W3-W5) and argument coherence (W1, W2, W6, W7). Each item can be fixed by rewriting text, tables or captions, and none needs new proofs or new computation. That is the basis for recommending minor revision.

## Arithmetic Receipts

no_recomputable_statistics: The manuscript reports no t, F, chi-square or z statistic with degrees of freedom or a p-value, and no mean of integer-scale responses; its quantities are Monte Carlo proportions, binomial standard errors and population standard deviations over five seeds. The Table 2 means average five per-seed proportions with denominator 2048, so their granularity of 1/10240 is finer than the printed precision of 0.001 and GRIM or GRIMMER cannot discriminate. I nevertheless recomputed the six nonzero learned cells of Table 2 from the per-seed counts of Table 19, and every mean and population standard deviation agrees with the printed digits (Strength S8).
