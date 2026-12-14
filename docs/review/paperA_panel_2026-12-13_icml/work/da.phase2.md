contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Every core claim keeps an intact chain of support, but secondary or peripheral claims outrun their evidence or local coherence defects appear"

Basis: each headline claim in the abstract, Contributions 1 to 4 and the Conclusion traces to a stated theorem whose hypotheses it carries, or whose adjacent text carries them, and the one proof I re-derived (Proposition 5.5) holds. Five peripheral defects keep the score at warn: a definition that drifts from the hard-conditioning results (m1), an understated limitation (m3), and three Impact Statement inferences that outrun their support (m2, m4, m5). The MAJOR row M1 bears on significance (D6) and does not break this chain.

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body
criteria_binding_unavailable

### Calibration status

`NOT_CALIBRATED`. This is a seat report; the final panel topology is not knowable at seat time.

### What the paper does well

The scoping is unusually disciplined. Claims that could be read as statements about trained samplers are fenced off where they are made (Section 1, Section 6, Section 8, Impact Statement), and the abstract itself reports that the authors' standard velocity MLPs miss the blends. Every intervention result runs through one two-step template (finite kinetic energy gives convergence; volume expansion gives null off-support basins), so the reader can see exactly where composition departs from it (Table 5). The sign rule at a two-atom tie has a short, checkable proof. With coefficients summing to one, F′ = 1 − V at a profile, where V is the signed sum of squared tilted means, and a quadratic that vanishes at the two extreme means gives V below one whenever every intermediate coefficient is nonnegative; I re-derived Steps 3 and 4 of Appendix C.8. The claim that the conjunction threshold is exact in every training set is not left to numerics: Theorem C.14 closes the nonhyperbolic case w = w_c. The debt of the fixed-strength case to Jiang & Ma (2026) with Liu & Zuazua (2026) is stated candidly (Contribution 3; Appendix C.1).

### Strongest counter-argument

The paper answers its title question for an object whose distinguishing property exists only in an ordered limit, and that property is lost at each step that connects the object to how samples are produced or judged. The partition that organises the paper is a statement about t → 1 at a fixed bandwidth h > 0: positive mixtures, fixed two-field combinations and bounded nonnegative schedules only reweight, while a signed combination of three or more fields can blend. Appendix F.2 shows that at any fixed cutoff a two-field label average sends essentially every source to within 0.05 of the midpoint as h → 0. Its flow tends to the hard average, which blends with probability one by (5) and Theorem B.5(e), and the conjunction threshold 1/sinh²B also tends to zero. The partition is therefore visible only where εB is small, and Appendix A.1 says B is not estimated and has no direct analogue for class or text conditioning. A fixed-step explicit integrator of the exact field does not reproduce the blends either. In the blow-up coordinate RK4 ejects the basin trajectories, except 0.049 of sources in one setting; in the logit coding it puts basin sources at the coordinate origin and none at a translated midpoint (Appendix F.2). No velocity field with an integrable Lipschitz bound has endpoint atoms (Proposition D.1(a)). The trained velocity MLPs miss the blend at every guidance strength, yet put 0.048 of their sources at a midpoint where the exact field puts none, and networks reproduce a blend in more than one seed only when given an input centred at the known tie. Finally, the authors know of no deployed instance of the regime itself: Gaussian noise on identifying labels that are then averaged, guided or composed across records. A sceptic concludes that the paper maps a singular limit of an idealised target carefully and correctly. That map does not tell theory or practice which recipes move a sampler's outputs off its training set at any resolution where outputs are produced or measured. What survives the objection is still real: an exact description of that limit (sign rule, two-atom threshold, spectral test) that a finite-cutoff theory could start from.

### Rebuilding the chain behind each headline claim (D3)

1. Positive mixtures, fixed two-field affine combinations and bounded nonnegative schedules of bounded variation only reweight as t → 1 (abstract, Contribution 3, Conclusion). Support: Theorems 5.1 and 5.2 through the (S1)/(S2) template. Theorem 5.2(a) covers every real c directly; for guidance, the covariance-trace identity of Section 5.2 has a last term that is nonnegative for w ≥ 0, and for w in [−1, 0) both coefficients are nonnegative, so Theorem 5.1 applies. The chain is intact.
2. Leaving the training set needs three or more fields, some subtracted. This restates item 1 for constant coefficients as a necessary condition, and the paper presents it as necessary only. Intact.
3. At a two-atom tie a subtracted field with intermediate half log-odds is necessary (Proposition 5.5(a), (b)). The proof holds. Section 8 says the proposition is necessary only, Appendix A.4 says it is not sufficient, and Appendix A.3 gives the odds-3 and odds-4/5 example, where the subtracted unconditional field is intermediate yet the midpoint repels for every w ≥ 0; my scratch check finds a single root with F′ > 0 at every tested w. Intact.
4. The conjunction blends exactly above w_c = 1/sinh²B in every training set (abstract, Contribution 2). The setting of Corollary C.15 fixes the grouped half log-odds B, 0, −B with coefficients (1+w)/2, −w, (1+w)/2, and part (c) needs a source that charges every open set. The abstract compresses these hypotheses, but the adjacent sentence names the tie, Section 3 fixes a Gaussian source and Section 5 fixes a uniform unconditional prior. Intact.
5. Eigenvalue signs decide at nondegenerate profiles (Theorem 5.4). Γ is a signed sum of covariance matrices and hence symmetric, so a hyperbolic profile is either a sink or has a positive eigenvalue; parts (a) and (b) exhaust the hyperbolic case, and (c) adds the face condition. The matrix threshold of (d) is correctly called sufficient outside symmetric configurations. Intact.
6. Under hard conditioning a two-field average already blends, and shared labels get only local results ((5), Theorems B.5 and B.7). Intact, and stated with its limits.
7. Learned fields: Proposition D.1 and Section 7 are reported as evidence against transfer, and the abstract says so. Intact.

Fallacy screen. I found no circularity: the definition of a blend does not presuppose the sign rule. The core does not equivocate between support and copy share: the Impact Statement defines replication as the copy share and keeps it at one only in the limit. Proposition 5.5 is never upgraded from necessary to sufficient in the core. Frame-lock check: the one unexamined premise I found is that the order ε → 0 before h → 0 is the relevant one. It bears on significance rather than validity, and it is row M1.

### Peripheral defects that set D3 at warn (band: minor; no core claim rests on any of them)

**m1. Definition drift for blend.** Table 3 glosses a blend as arising only under a signed combination of fields, and Appendix A.2 (p. 18) says a blend needs a subtracted field. Both drop the positive-prior qualifier, so they contradict the Conclusion's own "hard conditioning a two-field average already blends", together with (5) and Theorem B.5(e). Adding the qualifier fixes it; no result changes. Anchor: text: Table 3, p. 14, "but of the exact field and only under a signed combination of fields". Confidence: 5, a verbatim contradiction inside the manuscript.

**m2. Mitigation inference from the positive control.** The Impact Statement says fixed-step sampling is not a reliable mitigation because fixed-step RK4 ended at the blend in the logit coding. Appendix F.2 (p. 74) says that agreement holds "but only by a rounding effect". When both atoms are translated, the logit-coded runs put every basin source at the origin, with "none within 0.05 of the translated midpoint at all three cutoffs". So the logit run did not reach the blend through the flow. The control shows that fixed-step RK4 does not resolve an attracting tie in either coding; whether that helps or harms a deployed sampler is untested, and the sentence should say that instead. Anchor: text: Impact Statement, p. 9, "in our positive control, fixed-step RK4 ended at the blend when the field was coded through logits". Confidence: 4, checked against Appendices A.1 and F.2.

**m3. An established limit stated as an open one.** Section 1 reports that at ε = 10^−3 label averaging at h = 0.05 leaves 0.32 of the sources near the midpoint, and the Impact Statement calls this some mass near a tie at a positive cutoff. Appendix F.2 argues by dominated convergence that, at fixed ε, the fraction tends to essentially one as h → 0, and Section 8 says "so no bound uniform in h is small". The introduction and the Impact Statement should carry that limit rather than wording that sounds open. This is the framing facet of M1; its own repair is a sentence. Anchor: text: Section 1, p. 3, "leaves 0.32 of the sources within 0.05 of their midpoint, a mass we do not bound uniformly". Confidence: 4, all three passages read.

**m4. Coverage of a cited study asserted without its bridge.** The Impact Statement and Appendix A.1 say the exact-field result covers the Gaussian-noise arm of Somepalli et al. (2023a). The theorems assume the linear interpolant (Assumption 1(ii)) and concern the deterministic flow (Section 8). The manuscript does not state which interpolant, noise schedule or sampler that arm used, and the change of variables in Appendix C.1 is stated for the heat-flow probability-flow ODE. One sentence that names the bridge, or narrows the claim to the case where those conditions hold, closes the gap. Anchor: text: Impact Statement, p. 9, "this covers the arm of Somepalli et al. (2023a)". Confidence: 3; I checked the manuscript for any statement of that arm's sampler and found none, and I did not open the cited study.

**m5. A premise about who can exploit the exposure.** The Impact Statement says a data holder needs the query, the bandwidth and the training labels to rank the records the exact field returns, and that an adversary would too. Under the exact field the sampler returns the training records themselves (Theorem 4.2(a)), and Appendix A.1 frames exposure through "a one-query membership test by an adversary who holds" a record. Anyone with sampling access can therefore rank the records they observe by return frequency without the labels or the bandwidth, so the premise understates who can exploit the exposure. No core claim rests on it, so it stays in this list rather than in the issue tables. Anchor: text: Impact Statement, p. 9, "needs all three to rank the records, and so would an adversary". Confidence: 4, derived from the manuscript's own Theorem 4.2 and Appendix A.1.

### Premises about who gains, who pays and who is left out

I checked whether any core claim rests on a premise about who benefits, who bears the cost or who is left out. The core claims are statements about the limit of the exact field and carry no such premise. The Impact Statement's premises (m5) and its dual-use remark carry no core claim. Data subjects whose two records are blended are discussed in Appendix A.1, which notes that an exact midpoint and one record give the other. No absent party bears on a core claim, so no premise row is required in the issue tables.

### Alternatives and paths not taken

A finite-time version of the partition was within reach. The authors could compute the near-tie mass of the two-field label average, and of the conjunction at fixed multiples of w_c, over a grid of (h, ε); Table 15 already covers the first for two bandwidths. They could then state the region where the two classes separate. A cheaper step: say beside Table 2 that its rows sit at εB of order 10^−5, where the estimate of Table 15 puts the two-field fraction near the midpoint at about 10^−5. That is why comparing finite-cutoff network fractions with the limit probabilities of its exact column is legitimate there. The rival explanation for the learned-field gap, that a network with small loss cannot resolve the ε^−2 Lipschitz scale at a tie, is addressed in Section 6 and Appendix A.4 (small held-out loss does not decide the endpoint), so I do not count it as ignored.

### Observations (not defects)

B has two meanings: half log-odds at a two-atom tie, and the log-weight of the favoured vertex on the triangle and simplex (Table 3). The rows two atoms, B = 2 and triangle, B = 2 of Table 2 are therefore not comparable, and the caption already sends the reader to Table 3. The abstract compresses the hypotheses of the conjunction threshold into adjacent sentences without losing any of them.

### Checks on my own bands

Field norm: the band of M1 rests on the manuscript's own Appendix F.2 argument and Table 15, not on a claim about what the field should do, so its field-norm columns are marked not applicable. Parity: restated informally (the two-versus-three-field split exists only if t goes to 1 before h goes to 0), M1 has the same substance and is still checkable on p. 78, so the verdict does not depend on phrasing. m1 to m5 stay minor because a sentence repairs each one and no core claim rests on any of them. Singleton test: M1 alone does not invalidate a core claim, so it is not CRITICAL. The CRITICAL table is empty because no defect I found, alone, invalidates a result or makes acceptance impossible.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| M1 | D6 significance (its framing facet is counted under D3 as m3) | The partition that answers the title question is proved for the ordered limit t → 1 at a fixed bandwidth h > 0: positive mixtures, fixed two-field combinations and bounded nonnegative schedules only reweight, while a signed combination of three or more fields can blend. The manuscript's own Appendix F.2 shows the partition is not uniform in h at any fixed cutoff. Under two-field label averaging the flow up to t = 1 − ε tends to the hard average as h → 0, so the fraction of sources within 0.05 of the midpoint tends to essentially one (Table 15 estimates it as 2Φ(Bε) − 1), and the conjunction threshold w_c = 1/sinh²B also tends to 0 (Section 1). On the two-atom configuration the classes can therefore be told apart at a cutoff ε only when εB is small, and Appendix A.1 says B is not estimated and has no direct analogue for class or text conditioning. The abstract, Contribution 1, Table 1 and the Conclusion state the rule without this condition, while the paragraph What the answer changes offers it to memorisation theory and the Impact Statement offers it to privacy reasoning. Decision impact: no theorem is affected, but the claim that the rule marks which recipes move outputs off the training set holds only in a regime the paper does not delimit, which materially weakens its stated significance. Minimum remedy: wherever the rule is stated, say that it is a limit at fixed h, give the εB condition, and note that Tables 2 and 18 sit at εB of order 10^−5. Stronger, costlier option: a finite-cutoff comparison of the two classes over (h, ε). | text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | 4: I checked the limit argument, Table 15 and Theorem B.5(e) in the manuscript; weighing significance is a judgement | not applicable: the band rests on the manuscript's own Appendix F.2, not on a field standard | not applicable |
