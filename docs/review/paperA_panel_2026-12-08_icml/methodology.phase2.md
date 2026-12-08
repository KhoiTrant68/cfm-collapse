contract_role: methodology

## Dimension Scores

### D1: methodology_rigor

score: warn
trigger: "secondary experiments have incomplete statistical reporting or reproducibility details"

The proofs of the main results hold as written in my reading; the warn rests on W3 to W6, all Minor, chiefly the reporting of the learned-network runs.

### D2: domain_accuracy

score: not_assessed

### D3: argumentative_coherence

score: warn
trigger: "scope qualifications stated in the body are dropped from the abstract, introduction or conclusion without changing the thesis"

The thesis follows from the theorems; the warn rests on W1 and W2, two places where a stated claim is wider than its support.

### D4: cross_disciplinary_relevance

score: not_assessed

### D5: writing_and_structure

score: not_assessed

### D6: venue_fit_and_contribution

score: not_assessed

## Review Body

### Reviewer Identity

Peer Reviewer 1, methodology seat. Applied mathematician working on nonautonomous and singularly perturbed ODE dynamics (blow-up rescaling, slow–fast systems, Lyapunov–Perron and invariant-manifold arguments, Carathéodory solutions with coefficients of bounded variation) and on interval-arithmetic computer-assisted proofs. For this theoretical paper I reviewed definitions, hypotheses, proof structure, uniformity of estimates, critical cases, and the proof status of every numerical claim. Outside my competence: relevance to ML practice, precedence, the practice of training samplers, and privacy semantics.

### Overall Recommendation

Minor Revision, from the methodology seat only. This is not an editorial decision.

### Confidence Score

4. I checked the proofs that the main results depend on in the appendices and recomputed the numbers listed under Verification Notes. I did not run the released code.

### Calibration Status

`NOT_CALIBRATED`. Seat reports always carry this status, because the final panel topology is not known until every seat has finished.

### Criterion-Bound Judgements

None. No criteria binding was resolved for this panel, so this card makes no claim of conformance with formal venue criteria. Against the general standard for an 8-page main text with appendices for verification: the main text states Theorems 5.2 to 5.4 and Proposition 5.5 with their hypotheses. It states Theorem 5.1 with its hypothesis and its conclusions, and refers to Appendix A.3 for the full statements and constants. It gives a proof idea for each result. The proofs themselves are all in the appendices. The main text alone therefore carries the claims, and the appendix is needed only to verify them.

### Summary Assessment

The paper asks which combinations of exact conditional flow-matching fields move the endpoints of the exact flow off a finite training set. Its answer uses a two-step template: (S1) finite kinetic energy gives convergence, and (S2) Liouville volume growth makes off-support basins Lebesgue-null. A slow–fast blow-up at ties then shows that signed combinations of three or more fields break the template. I read every proof that a main result depends on: Lemmas C.1–C.4, Theorems 5.1–5.4, Proposition 5.5, the critical case of Appendix C.9, Proposition D.1, Lemma F.2 and Propositions F.3–F.4. I found no invalid step. The uniformity that the nonautonomous arguments need is stated and proved rather than assumed: C1 o(1) bounds along trajectories, explicit contraction constants in the Lyapunov–Perron step, and integration by parts against a schedule of bounded variation.

The paper also labels the status of its evidence with unusual care. Finite-time and floating-point computations are labelled as such where they are used, and the checks that cannot fail are marked. The only certificates, for the sink basins, use interval arithmetic with directed rounding. My concerns are minor. The abstract states that three fields are needed without the constant-coefficient scope that the conclusion keeps. The introduction says networks reach the blend only with a tie-centred input, but Table 2 and its appendix show one plain-input seed doing so. The reporting of the learned runs is adequate for illustration but not for inference.

### Verification Notes

- Template. Lemma C.2 (convergence from finite kinetic energy) and Lemma C.3 (null off-support basins) are sound. The null-set conclusion goes through a flow map that is C1 up to every finite time, so null sets are handled correctly.
- Theorem 5.1. The energy argument and the lower bound on the averaged covariance trace near off-support limits are sound.
- Theorem 5.2. Part (c) uses Lemma C.4 (integration by parts against a signed coefficient of bounded variation), and the covariance-trace identity is correct. One display looks wrong in the text extraction but is correct in the source. In manuscript.txt, review line 2393 (Appendix C.5, Step 2) appears to give the squared norm of m_u a minus sign. The source has large brackets around (1+w) times the squared norm of m_c minus w times the squared norm of m_u, and pdftotext drops them. The display therefore agrees with the next line, and this is not an error in the paper.
- Theorem 5.3. The barrier construction covers w = wc as well. Persistence under perturbation follows from the implicit function theorem.
- Theorem 5.4. The Lyapunov–Perron graph has the right codimension, and the C1 estimates are uniform on compact sets of profiles and along the trajectory. The potential argument for part (c) is sound.
- Proposition 5.5. I checked the sign rule algebra.
- Appendix C.9. Lemma C.10 (pinning), Theorem C.11 (the cone argument), Theorem C.12 and Corollary C.13 are sound.
- Proposition D.1. Integrable Lipschitz bounds give a bi-Lipschitz flow map, so every absolutely continuous source has an atomless push-forward.
- Proposition F.4. The trapping certificate needs only an eigenvalue bound on a ball, so no validated ODE integration is required. Lemma F.2's Lipschitz bound is correct.
- Recomputed numbers (outside the four bounded receipt procedures):
  - The t-intervals of Table 12 match at h = 4 and h = 5, and at h = 6 they match within the rounding of the inputs.
  - The Clopper–Pearson bounds for 1 and 0 events in 65536 trials match: 3.86e-7 to 8.50e-5, and an upper bound of 5.63e-5.
  - The factor sqrt(5/4) is 1.12.
  - The tr Γ column of Table 15. With unit circumradius and Γ = Cav − wD, I get tr Γ = (1 − m²)(1 − w/wc) and wc = (1 − m²)/m², where m = (Nq − 1)/(N − 1) and q = e^B/(e^B + N − 1). At B = 2 this gives wc = 1.1596 for the triangle and 4.8017 for the simplex, and it reproduces all ten triangle and simplex tr Γ entries.
  - The edge-midpoint threshold N/(2 tanh²(B/2)) − 1 at N = 3, B = 2 is 1.5861, which is 1.368 wc, as in Table 7 and the Table 15 caption.
- Scope limits that are disclosed. Nonhyperbolic profiles other than the two-atom conjunction and degenerate faces are not classified. Proposition 5.5 is necessary only. The matrix threshold of Theorem 5.4(d) is sufficient but not exact outside symmetric configurations. Section 8 states all three, so I do not list them as weaknesses.

### Strengths

1. **Evidence status is labelled where the evidence is used.** Section 7 says plainly that exact-field computations are not proofs, and it separates the checks that could fail from those that cannot. The Table 15 caption calls its fractions a finite-time proxy and points to the certified bounds.
   **Evidence Anchor**: text: Section 7, review lines 412–413, "Exact-field computations are finite-time evaluations, not proofs"
2. **Checks that cannot fail are marked as such.** The RK4 endpoint test cannot see an attracting tie, and the paper says so at the point of use, both in the main text (review lines 436–438) and in the appendix.
   **Evidence Anchor**: text: Appendix A.4, "This is a consistency check, not a test: it uses fixed-step RK4, which cannot detect an attracting tie."
3. **The computer-assisted part is a genuine certificate.** The sink-basin bounds use interval Cholesky with directed rounding and an analytic trapping lemma. They settle the two simplex sinks that 2048 samples cannot separate from an empty basin.
   **Evidence Anchor**: table: Table 15 caption, certified lower bounds 1.257e-39 and 1.446e-29 for the simplex sinks at 1.1 wc and 2 wc
4. **Quantifiers are precise.** The paper distinguishes almost-sure from every-initial-point statements and shows that the exceptional set can be large in dimension.
   **Evidence Anchor**: text: Table 1 caption, "the exceptional set can be a hyperplane (Example A.1)"
5. **Hypotheses are shown to be needed.** The paper gives counterexamples for Proposition D.1, for strict positivity of the priors (equation (5)) and for the sign rule.
   **Evidence Anchor**: text: Appendix D, review line 3693, "The hypotheses are needed."
6. **The critical case is proved, not excluded.** At w = wc the profile is nonhyperbolic, and Appendix C.9 settles this case with a cone argument rather than leaving it out of the statement.
   **Evidence Anchor**: text: Section 5.4, review line 306, "at a two-atom tie has probability 0 in every dataset"
7. **Uniformity in the slow–fast analysis is explicit.** The fast-time profile equation, the e^(−τ) decay transverse to L and the contraction constants of the Lyapunov–Perron step are all made explicit.
   **Evidence Anchor**: text: Section 5.4 proof idea, review line 298, "makes the basin of a hyperbolic profile a Lipschitz graph"
8. **The bridge to learned fields is stated rather than assumed.** Proposition D.1 says what the exact-field results do not transfer to.
   **Evidence Anchor**: text: Section 6, review lines 399–400, "has an atomless endpoint law under every absolutely continuous source"

### W1: The abstract states that three fields are needed without the coefficient scope

The abstract (review lines 021–026) lists positive mixtures, bounded nonnegative schedules of bounded variation, and every fixed affine combination of two fields as interventions that only reweight. It then says that leaving the training set needs a signed combination of three or more fields. That necessity is proved only within the listed classes. Theorem 5.2(a) fixes the coefficient c, Theorem 5.2(c) requires w(t) in [0, w̄] of bounded variation, and Section 8 says that schedules that are unbounded, change sign or depend on the state are not covered. A two-field combination (1 + w(t)) v_p − w(t) v_q with a bounded schedule that changes sign is therefore neither covered nor excluded, and the abstract's "needs" is wider than the theorems. The Conclusion (review lines 433–436) keeps "with constant coefficients". The abstract should carry the same qualifier, for example "among fixed-coefficient combinations and bounded nonnegative schedules". The thesis is unchanged.

**Severity**: Minor
**Evidence Anchor**: text: Abstract, review lines 025–026, "Leaving the training set needs a signed combination of three or more fields"; Section 8, review line 420, "change sign or depend on the state are not covered"
**Confidence**: 4 — I read the abstract against the statements of Theorems 5.1 and 5.2 and Lemma C.4

### W2: The introduction says networks reach the blend only with a tie-centred input, but Table 2 shows otherwise

Section 1 cites Table 2 for the claim that networks reach the exact blend only with an input centred at a known tie. In Table 2, the plain-input data predictor at two atoms, B = 1, 2wc, reports 0.083 ± 0.166 over five seeds. For five nonnegative values, the population standard deviation is at most twice the mean, with equality only when exactly one value is nonzero. This entry is at that bound up to rounding, so it can only come from one seed near 0.41 and four seeds near 0. The appendix says the same thing: one seed places 0.415 and the others none (Appendix F.2, review line 4309), and the plain predictor reaches the midpoint in a single seed (review line 1262). Appendix F.2 nevertheless states "In these runs the rescaled input is necessary" (review line 4311). The appendix may intend to exclude these endpoints as fixed points of the network's prediction (Proposition D.1(b)). If so, the claim should say what "reach" excludes, or say "reliably". Learned fields are secondary to the thesis, so the impact is limited.

**Severity**: Minor
**Evidence Anchor**: text: Section 1, review lines 138–139, "networks reach it only with an input centred at a known tie"
**Confidence**: 4 — the bound on the standard deviation plus the appendix's own per-seed statement; the open point is what "reach" is meant to cover

### W3: Table 2 summarises outcomes that differ sharply across seeds by a mean and population standard deviation

Table 2 gives the mean ± population s.d. over five seeds. The outcomes differ sharply from seed to seed: see W2, the tie-centred velocity entry 0.294 ± 0.152, and the per-seed ranges in Appendix F.2 (review lines 4304–4312), so a mean and an s.d. describe them poorly. Section 7 makes per-seed claims ("in every seed shown, and in all but one seed at B = 3"). The main text gives no per-seed values and no tolerance for what it means to "follow" the exact probability. It also does not say whether the 2048 sources are shared across seeds. The exact column is a probability under the Gaussian source, while the learned columns are fractions of 2048 sources. With independent sources, one such fraction has a binomial standard error of about 0.0075 near 0.13 and about 0.011 near 0.41. This is the same size as the triangle-centre gap of 0.143 ± 0.004 against 0.133. Three changes would make the table informative: per-seed counts out of 2048 in an appendix table, a stated tolerance, and the exact field's fraction on the same sources or a binomial interval on the exact probability.

**Severity**: Minor
**Evidence Anchor**: table: Table 2, two atoms B = 1 midpoint 2wc row, data and velocity-oracle columns (mean ± population s.d. over five seeds)
**Confidence**: 4 — standard reporting of a small number of seeds; I did not see the per-seed files

### W4: Two analysis scripts were lost and replaced

The analysis script for the off-support targets of the CIFAR-10 label-noise samples (Appendix F.1) was not kept. Nor was the script that ran the d = 8 and d = 32 learned grid (Appendix F.2, review line 4614). The paper discloses both at the point of use. The replacement scripts recompute every reported entry from stored samples or archived runs, and the rebuilt training script reproduces the archived losses only to within 0.6% under another PyTorch version. These tables are therefore reproducible only from the archived outputs, not from the original pipeline. The reproducibility statement should name the two cases and say whether the stored samples and archived runs that the replacement scripts read are released with the code.

**Severity**: Minor
**Evidence Anchor**: text: Appendix F.1, review line 3806, "The analysis script of the original pass was not kept"
**Confidence**: 3 — I did not check what the released artefacts contain

### W5: Table 7's regular-simplex edge-midpoint row does not say what happens at the threshold

The row gives positive probability above N/(2 tanh²(B/2)) − 1 and probability 0 "for smaller w". It says nothing about the threshold itself. I verified the threshold: with B/2 in place of B and w' = 2(1 + w)/N − 1, the condition w' > 1/sinh²(B/2) is equivalent to the stated bound. At equality the reduced profile is nonhyperbolic, so Theorem 5.4 does not decide the case. Theorem C.12 settles the critical case for the two-atom conjunction. If the edge-midpoint reduction falls under it, the row can say "probability 0 for w at or below the threshold". Otherwise the threshold case should be marked open.

**Severity**: Minor
**Evidence Anchor**: table: Table 7, last row (conjunction of N conditions on the regular simplex, at an edge midpoint)
**Confidence**: 3 — I did not check whether the pinning argument of Lemma C.10 survives the exponentially small terms from the other N − 2 atoms

### W6: For source and saddle rows, the claimed agreement rests on the ξ = 0 profile alone

Section 7 says the spectral classification agrees in every row that can test it, and the Table 8 caption says sources and saddles put no source at z. By Theorem 5.4(c), Pr(X1 = z) = 0 requires that no profile at z is a sink, and the theorem assumes that every profile is hyperbolic. Table 15 classifies only ξ = 0. For the two-atom case below threshold, ξ = 0 is the only profile, because the pitchfork occurs at wc. For the triangle, simplex, rectangle and box rows, I could not find where ξ = 0 is shown to be the only profile, or the only one that is not repelling. Without that, the zero fractions in those rows agree with the theorem only under an unverified premise. The sink rows are unaffected, because Theorem 5.4(a) needs only the sink profile. Either enumerate the profiles at z for these configurations, or restrict the agreement claim to the sink rows.

**Severity**: Minor
**Evidence Anchor**: text: Table 15 caption, review line 4240, "The class of the profile and tr Γ are computed from Γ(0)."
**Confidence**: 3 — the appendix may establish uniqueness somewhere I did not find it

### Questions for Authors

1. For each source and saddle row of Table 15, is ξ = 0 the only profile with M(ξ) = z? If not, are the other profiles hyperbolic, and what are their classes?
2. In Table 2, are the 2048 sources shared across seeds? What difference from the exact probability still counts as "follow"?
3. Does Theorem C.12 apply to the edge-midpoint reduction of Table 7 at the threshold itself?
4. Consider a two-field combination with a bounded schedule of bounded variation that changes sign. Lemma C.4 already handles signed coefficients of bounded variation for (S1). Is the only obstacle the lower bound on the covariance trace in (S2) on the times where w(t) lies in (−1, 0)? If so, a remark saying where the proof stops would narrow the gap that Section 8 leaves.

## Arithmetic Receipts

### AR1

procedure_id: grim
evidence_anchor: table: Table 15, triangle row (d = 2, N = 3) at w = 2 wc, column tau = 10^4
reported_inputs: reported fraction 0.1406; sources N = 2048; four decimals as printed
assumptions: the caption defines the entry as the fraction of the row's 2048 Gaussian sources, so it equals k/2048 for an integer count k; the paper states no rounding rule
derivation: 0.1406 x 2048 = 287.95; k = 288 gives 288/2048 = 0.140625, which prints as 0.1406 under half-up, half-even and truncation
derived_value_or_range: k = 288, 288/2048 = 0.140625
comparison_rule: the reported value must equal k/2048 rounded to four decimals for some integer k in [0, 2048]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.14055, 0.14065); truncation [0.1406, 0.1407)
nearest_achievable: 287/2048 = 0.140137 (below) and 288/2048 = 0.140625 (above, inside both intervals)
status: consistent

### AR2

procedure_id: grim
evidence_anchor: table: Table 15, triangle row (d = 2, N = 3) at w = 5 wc, column tau = 10^4
reported_inputs: reported fraction 0.6777; sources N = 2048; four decimals as printed
assumptions: the entry equals k/2048 for an integer count k of the row's 2048 sources; the paper states no rounding rule
derivation: 0.6777 x 2048 = 1387.93; k = 1388 gives 1388/2048 = 0.677734, which prints as 0.6777 under half-up, half-even and truncation
derived_value_or_range: k = 1388, 1388/2048 = 0.677734375
comparison_rule: the reported value must equal k/2048 rounded to four decimals for some integer k in [0, 2048]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.67765, 0.67775); truncation [0.6777, 0.6778)
nearest_achievable: 1387/2048 = 0.677246 (below) and 1388/2048 = 0.677734 (above, inside both intervals)
status: consistent

### AR3

procedure_id: grim
evidence_anchor: table: Table 15, simplex row (d = 8, N = 9) at w = 5 wc, column tau = 10^4
reported_inputs: reported fraction 0.0205; sources N = 2048; four decimals as printed
assumptions: the entry equals k/2048 for an integer count k of the row's 2048 sources; the paper states no rounding rule
derivation: 0.0205 x 2048 = 41.98; k = 42 gives 42/2048 = 0.020508, which prints as 0.0205 under half-up, half-even and truncation
derived_value_or_range: k = 42, 42/2048 = 0.0205078125
comparison_rule: the reported value must equal k/2048 rounded to four decimals for some integer k in [0, 2048]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.02045, 0.02055); truncation [0.0205, 0.0206)
nearest_achievable: 41/2048 = 0.020020 (below) and 42/2048 = 0.020508 (above, inside both intervals)
status: consistent

### AR4

procedure_id: grim
evidence_anchor: table: Table 15, rectangle row (d = 2, N = 4) at w = 5, column tau = 10^4
reported_inputs: reported fraction 0.2461; sources N = 2048; four decimals as printed
assumptions: the entry equals k/2048 for an integer count k of the row's 2048 sources; the paper states no rounding rule
derivation: 0.2461 x 2048 = 504.01; 504/2048 = 0.24609375 prints as 0.2461 under half-up and half-even but as 0.2460 under truncation, and no integer k puts k/2048 in [0.2461, 0.2462)
derived_value_or_range: k = 504, 504/2048 = 0.24609375
comparison_rule: the reported value must equal k/2048 rounded to four decimals for some integer k in [0, 2048]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.24605, 0.24615); truncation [0.2461, 0.2462)
nearest_achievable: 504/2048 = 0.246094 (below) and 505/2048 = 0.246582 (above)
status: not_computable
not_computable_reason: rounding_rule_ambiguous

### AR5

procedure_id: grim
evidence_anchor: table: Table 15, triangle row (d = 2, N = 3) at w = 1.1 wc, column tau = 10^4
reported_inputs: reported fraction 0.0015; sources N = 2048; four decimals as printed
assumptions: the entry equals k/2048 for an integer count k of the row's 2048 sources; the paper states no rounding rule
derivation: 0.0015 x 2048 = 3.07; 3/2048 = 0.00146484 prints as 0.0015 under half-up and half-even but as 0.0014 under truncation, and no integer k puts k/2048 in [0.0015, 0.0016)
derived_value_or_range: k = 3, 3/2048 = 0.00146484375
comparison_rule: the reported value must equal k/2048 rounded to four decimals for some integer k in [0, 2048]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.00145, 0.00155); truncation [0.0015, 0.0016)
nearest_achievable: 3/2048 = 0.001465 (below) and 4/2048 = 0.001953 (above)
status: not_computable
not_computable_reason: rounding_rule_ambiguous

### AR6

procedure_id: grim
evidence_anchor: table: Table 15, box row (d = 8, N = 256) at w = 5, column tau = 10^2
reported_inputs: reported fraction 0.0039; sources N = 512; four decimals as printed
assumptions: the entry equals k/512 for an integer count k of the row's 512 sources; the paper states no rounding rule
derivation: 0.0039 x 512 = 2.00; k = 2 gives 2/512 = 0.00390625, which prints as 0.0039 under half-up, half-even and truncation
derived_value_or_range: k = 2, 2/512 = 0.00390625
comparison_rule: the reported value must equal k/512 rounded to four decimals for some integer k in [0, 512]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.00385, 0.00395); truncation [0.0039, 0.0040)
nearest_achievable: 1/512 = 0.001953 (below) and 2/512 = 0.003906 (above, inside both intervals)
status: consistent

### AR7

procedure_id: grim
evidence_anchor: table: Table 15, box row (d = 8, N = 256) at w = 5, column tau = 10^4
reported_inputs: reported fraction 0.0020; sources N = 512; four decimals as printed
assumptions: the entry equals k/512 for an integer count k of the row's 512 sources; the paper states no rounding rule
derivation: 0.0020 x 512 = 1.02; 1/512 = 0.001953125 prints as 0.0020 under half-up and half-even but as 0.0019 under truncation, and no integer k puts k/512 in [0.0020, 0.0021)
derived_value_or_range: k = 1, 1/512 = 0.001953125
comparison_rule: the reported value must equal k/512 rounded to four decimals for some integer k in [0, 512]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.00195, 0.00205); truncation [0.0020, 0.0021)
nearest_achievable: 1/512 = 0.001953 (below) and 2/512 = 0.003906 (above)
status: not_computable
not_computable_reason: rounding_rule_ambiguous

### AR8

procedure_id: grim
evidence_anchor: table: Table 10, row h = 4, off-support column, upper end of the range over three seeds
reported_inputs: reported fraction 0.177 (upper end of 0.155–0.177); samples N = 768 per network; three decimals as printed
assumptions: the caption defines the off-support entry as the fraction of the 768 samples of one network and gives ranges over three seeds, so each range end equals k/768 for an integer k; the paper states no rounding rule
derivation: 0.177 x 768 = 135.94; k = 136 gives 136/768 = 0.177083, which prints as 0.177 under half-up, half-even and truncation
derived_value_or_range: k = 136, 136/768 = 0.1770833
comparison_rule: the reported value must equal k/768 rounded to three decimals for some integer k in [0, 768]; with the rule unstated, a verdict is taken only when half-up, half-even and truncation agree
rounding_interval: half-up [0.1765, 0.1775); truncation [0.177, 0.178)
nearest_achievable: 135/768 = 0.175781 (below) and 136/768 = 0.177083 (above, inside both intervals)
status: consistent
