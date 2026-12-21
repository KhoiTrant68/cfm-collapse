contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Secondary claims overreach their evidence, some assumptions are under-justified or only stated in a deferred location"

The formal headline claims (Theorems 4.1 to 4.4, Proposition 4.5, Corollary 4.6) are restated in the abstract and introduction with the hypotheses they carry, and I found no core formal claim stated more broadly than its result. The overreach lies in the interpretive layer: the significance claimed for memorisation theory and trained samplers, a limit-order qualifier that changes the practical reading of the sign rule but is absent from the abstract, and a scope premise (that the positive-prior regime is the regime of identifying labels) that the theorems themselves do not draw. None of these breaks the central argument, so the score is warn, not block.

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D3: formal claims match their informal restatements | Phase 1 scoring plan, D3 what_to_look_for | MEETS | Abstract p. 1; Contributions p. 2; Theorems 4.1 to 4.3 pp. 4 to 5; Proposition 4.5 and Corollary 4.6 p. 7 | Each headline is restated with positive priors, the two-atom tie and the log-odds plus or minus 2B; the necessity of three fields with a subtracted one follows directly from Theorem 4.1 (nonnegative coefficients) plus Theorem 4.2 (any two fields) | Appendix proofs were read for structure, not re-derived line by line | no |
| D3: evidence carries the significance claims | Phase 1 scoring plan, D3 what_to_look_for | PARTLY_MEETS | "What the answer changes" p. 2; Section 4.3 p. 8; Section 6 p. 8; Impact Statement p. 9 | Claims about trained samplers and memorisation rest on the limit t to 1 at fixed h, which the paper itself shows is non-uniform in h and not shared by regular networks | none identified | yes: rows M1 and M2 |
| D3: premises a core claim depends on are supported, including who is in scope | Phase 1 scoring plan, D3 what_to_look_for | PARTLY_MEETS | Section 1 p. 1; Table 1 p. 3; Section 6 p. 8 | The deployment boundary is drawn at identifying labels, whereas Section 4.2 needs only strictly positive priors | Derived from the stated label weights; not checked against the supplement | yes: row M3 |
| D3: alternative explanations of empirical observations | Phase 1 scoring plan, D3 what_to_look_for | PARTLY_MEETS | Table 2 p. 7; Section 5.2 p. 8 | Guidance-independent learned midpoint mass and the oracle input are not discussed as rival explanations | Learned-field evidence is not a core claim | no: minor points below |

### What the paper does well

The formal layer is unusually disciplined. Every theorem statement names its hypotheses, and the main text repeatedly declines to extend the exact-field results to trained networks. My spot checks all agreed with the printed values: the closed form (21), the threshold algebra F'_w(0) = (1 + w) sech^2 B - w, the triangle threshold wc = 1.160 at kappa = 2, the edge-midpoint threshold 1.368 wc in Table 6, and the bar fractions of Figure 1(c). A one-dimensional recomputation of the exact two-atom flow (scratch script) reproduced the exact column of Table 2 to the printed precision (B = 1: 0.406 at 2wc and 0.878 at 5wc; B = 2: 0.182 at 2wc).

### Strongest Counter-Argument

The paper's object is the point-mass structure of the t to 1 limit of an exact, memorising field at fixed label bandwidth. Everything the headline classifies, whether a tie carries positive probability, the threshold wc, the sign rule, is a property of that singular limit, and the paper's own results show it is fragile in each direction one would need to leave it. Toward trained models: Proposition D.1 shows that any learned field with an integrable Lipschitz constant has an atomless endpoint law, so no regular network has atoms or blends at all; Table 2 shows networks reach a blend only when handed an input centred at the known tie, and even then they miss the triangle's edge midpoints (at most 3/2048 against an exact 0.426). Toward small bandwidth: at any positive cutoff the near-tie mass grows as h decreases toward the hard average, where a two-field average already blends, so the contrast between two-field reweighting and three-field blending, the paper's headline, depends on taking t to 1 before h to 0. Toward deployment: by the authors' own account no known pipeline uses the blend regime. Where composition is used (hard conditioning, shared labels) there is no threshold, only local results, and Theorem B.7(b) gives extrapolated limits that the main text never mentions. What remains for practice is the statement that any reduction in copying by a trained sampler comes from the fit, the finite cutoff or the discretisation. That is true of every deviation from the exact limit, and so it tells the reader nothing. On this reading the paper is a correct, careful classification of endpoint atoms for signed combinations of Nadaraya–Watson velocity fields. It is a genuine contribution to the ODE theory and settles part of what Liu and Zuazua left open, but it does not answer the question its title asks about the interventions practitioners use.

### Ignored Alternative Explanations/Paths

1. Guidance-independent midpoint mass in learned fields. At B = 3 the standard velocity networks put 0.048 of their sources at the midpoint at w = 0, where the exact field puts none, and 0.049 and 0.051 at 2wc and 5wc (Table 2; Section 5.2). A fraction that does not depend on w is not the threshold mechanism. The simpler explanation is smooth interpolation between modes (the mode-interpolation account the paper itself cites in Section 2), which the criterion "within 0.05 of the target" cannot tell apart from a blend. Section 5.2 reports the number without discussing this explanation.
2. Input design rather than learnability. The oracle input asinh(tx/epsilon^2) centred at the known tie hands the network the profile coordinate of Theorem 4.3. Its success at the centred tie and its failure at the triangle's edge midpoints, where it is not centred (at most 3/2048 against an exact 0.426, Table 2), fit the reading that the input, not the training, places the blend.
3. Stochastic sampling as a fourth source of departure from the exact limit. It is missing from the list "fit, finite cutoff, discretisation" on p. 2, although the paper notes elsewhere that its results concern only the deterministic flow.

### Missing Stakeholder Perspectives

- Practitioners who train with noise on shared conditioning signals (noise augmentation, text-embedding noise) and then compose prompts at sampling time. For them the positive-prior results would be predictions, not properties of an unused regime; row M3 takes this up as a premise defect.
- Data subjects whose records sit at a two-atom tie. The Impact Statement discusses them, so this is noted only for completeness.

### Unexamined Premise

The paper takes the t to 1 point-mass structure of the exact field as the reference for "leaving the training set". Replication criteria instead measure mass within a distance delta of the atoms at a finite cutoff, as Section 4.3 concedes, and Section 6 says no bound uniform in h is available for that quantity. This premise carries the significance claims and is recorded as rows M1 and M2.

### Minor Points (non-blocking)

- p. 2, "for these interventions we say which carry positive probability": broader than proven. The individual atom weights of positive mixtures are not identified ("the endpoint weights q̃ are not identified", p. 18); ties are decided only at hyperbolic profiles under the face condition; Proposition 4.5 is only a necessary condition. Narrow the sentence to ties. Confidence 4 (close reading of the theorem statements).
- Abstract, "Among combinations with constant coefficients": the results assume coefficients summing to one (Section 4.2.4); the abstract should say affine combinations. Confidence 4.
- p. 2, "which our trained networks reproduce only with an input centred at the known tie": "reproduce" overstates, given alternative explanation 2 above. Confidence 4.
- Impact Statement, p. 9, the median probability 0.93 at h = 4 for the inpainting adversary: querying the exact field requires holding the training set, so the number measures how concentrated the label weights are, not leakage to an outsider. Confidence 3 (reading of the Impact Statement only).

### Observations (Non-Defects)

- The 143 of 3841 random signed combinations that all subtract an intermediate prior (Section 5.1) check the code against a proven necessary condition. They cannot add evidence beyond the proof, and the paper does not claim that they do.
- Theorem B.7(b) (hard conjunction with class labels) gives positive mass at extrapolated virtual atoms outside the hull of the training set. That is a stronger form of leaving the training set, in the regime where composition is deployed, than anything the abstract reports.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | D3 | Limit order carries the headline. The atom-or-blend dichotomy and the sign rule (two fields only reweight, three signed fields can blend) hold in the limit t to 1 at fixed h. Section 6 concedes that at any positive cutoff the near-tie mass grows as h decreases toward the hard average, where Eq. (5) shows that two fields already blend, and that no bound uniform in h is given. The two-field versus three-field contrast therefore depends on the order of limits. The abstract states "only reweight the training examples" without this qualifier, and the submission does not quantify the near-tie mass (it defers to SF.2). Remedy: state the limit order in the abstract and Contributions, and characterise in the main text the near-tie mass as a function of the cutoff, h and B, so that a reader can tell when the sign rule applies. | text: Section 6 Limitations, p. 8 "grows as h decreases, tending to that of the hard average, so no bound uniform in h is small" | 4 (close reading of Sections 1, 4 and 6) | n/a: not norm-based | n/a: not norm-based |
| M2 | D3 | The significance claim for trained samplers is close to a tautology. Because the exact limit only reweights, every non-copy output of a trained sampler is by construction a departure from that limit. Naming the fit, the cutoff and the discretisation (and omitting stochastic sampling) attributes the reduction to no particular mechanism. Proposition D.1 shows that no regular network shares the atomic structure, so the exact-field partition cannot separate rival mechanisms. The Impact Statement nonetheless applies the same reasoning to third-party mitigations (Somepalli et al. 2023a; Jain et al. 2025), concluding that such a reduction comes from elsewhere. Remedy: derive a testable consequence, for example a bound on the mass within delta of the atoms at a cutoff for networks with a stated Lipschitz profile, or recast both passages as statements about the target alone. | text: Section 1 What the answer changes, p. 2 "A reduction of that share in a trained sampler, measured at a threshold (Table S9), comes from the fit, the finite cutoff or the discretisation" | 4 (logic of the paper's own Proposition D.1 and Section 4.3) | n/a: not norm-based | n/a: not norm-based |
| M3 | D3 | Unsupported scope premise about who is covered. The paper treats blends as properties of an unused regime because positive priors come from noise on identifying labels and no deployed pipeline composes those labels across records. Yet Theorems 4.1 to 4.4 and Corollary 4.6 are stated for arbitrary priors with all entries positive, which need only h greater than 0, not identifying labels. Gaussian noise on shared class or text labels also gives strictly positive priors on the common support, and at a cross-class tie with label distance Delta the two class conditions have half log-odds plus or minus Delta^2/(4h^2), so Corollary 4.6 appears to apply. Table 1 has no column for noised shared labels. The boundary between the theorems' scope and the regime where composition is deployed is thus asserted, not established, and the abstract's closing link to trained compositional samplers rests on it. Remedy: state whether noised shared labels fall under Section 4.2, add that regime to Table 1, and revise the statements about deployment accordingly. | text: Section 1, p. 1 "We know of no deployed pipeline that then averages, guides or composes such labels across records" and Table 1 caption, p. 3 "label noise h > 0 on identifying labels, priors positive on a common" | 3 (derived from the stated Nadaraya–Watson label weights; not checked against the appendix proofs) | n/a: not norm-based | n/a: not norm-based |
