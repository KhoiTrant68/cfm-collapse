contract_role: da
## Dimension Scores

### D1: methodology_rigor

score: not_assessed

### D2: domain_accuracy

score: not_assessed

### D3: argumentative_coherence

score: warn
trigger: "The central chain holds but a non-central link is loose"

### D4: cross_disciplinary_relevance

score: not_assessed

### D5: writing_and_structure

score: not_assessed

### D6: venue_fit_and_contribution

score: not_assessed

## Review Body

### Calibration Status

`NOT_CALIBRATED`. This is a seat report. The final panel topology is not known until every seat has completed.

### Criterion-Bound Judgements

No venue criteria were bound for this panel. The rows below use my Phase 1 scoring plan and the challenge list of my role, and they make no claim of conformance with formal venue criteria. These judgements are not totalled, weighted or mapped to severity.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D3 argumentative_coherence (scored) | Phase 1 scoring plan, D3 | PARTLY_MEETS | see Minor A to D and the D3 assessment below | The central chain verified; four non-central links are loose | Appendix proofs checked for logic and structure, not every line | yes: sets the D3 warn |
| Challenge 1, core thesis | DA role, challenge 1 | MEETS | see the D3 assessment below | Theorems 5.1 to 5.4, Proposition 5.5 and Corollary 5.6 survive my checks | Theorems 5.4, C.13 and C.14 checked at the level of proof structure | yes: no Critical finding |
| Challenge 2, evidence selection | DA role, challenge 2 | MEETS | see Tables 2 and 21 (pp. 8, 92) | Failed seeds and missed blends are reported, not hidden | none identified | no |
| Challenge 3, confirmation bias | DA role, challenge 3 | MEETS | see Section 7 (p. 8) | Numerics that cannot fail are labelled as agreement, not as tests | none identified | no |
| Challenge 4, logic chain | DA role, challenge 4 | MEETS | see the D3 assessment below | Each headline claim maps to a stated result with its hypotheses, apart from the drift in Minor A | none identified | yes: supports warn rather than block |
| Challenge 5, overgeneralisation | DA role, challenge 5 | PARTLY_MEETS | see Minor A, B and D below | Three peripheral sentences are broader than their support | each is resolvable from nearby text | yes: the warn trigger |
| Challenge 6, alternative paths | DA role, challenge 6 | PARTLY_MEETS | see Ignored Alternatives below | Stochastic samplers and finite-cutoff behaviour above the threshold are not analysed | both are disclosed as out of scope | no |
| Challenge 7, stakeholders | DA role, challenge 7 | PARTLY_MEETS | see Missing Stakeholder Perspectives below | The deployed shared-label user and the privacy auditor get little usable guidance | judgement call | no |
| Challenge 8, so-what | DA role, challenge 8 | PARTLY_MEETS | see the M1 row of the MAJOR table | The significance claims outrun the regimes in which the results are shown to be visible | significance is a judgement; the EIC seat owns D6 | yes: input to D6, not scored here |
| Challenge 9, field-norm calibration | DA role, challenge 9 | MEETS | applied to the M1 row | M1 rests on the paper's own statements, not on a field norm | none identified | no |

### Strengths

The mathematics holds as far as I could check it. The closed-form thresholds re-derive by hand, and the one interval I could recompute matches the printed value. The paper separates the regression target from the fitted network. It reports in the abstract and in Table 2 that its standard networks miss the blends it predicts. Its scope statements are unusually explicit: Table 1 sets out three regimes, Section 8 lists what is not covered, and Section 9 restates the limits.

### Strongest Counter-Argument

A scholar holding the opposite view would grant every theorem and deny that the classification tells readers anything about the samplers they use. The complete answer needs priors strictly positive on a common finite support and combined across records, and the introduction says no deployed pipeline is known to average, guide or compose such labels across records. Where guidance and composition are deployed, under hard conditioning on shared labels, the paper has only local results and none for three or more fields. The classification is a property of a singular limit. By Proposition D.1, every network with integrable Lipschitz bounds has an atomless endpoint law, and Section 6 concedes that the dichotomy does not survive regular approximation. Even for the exact field, "only reweight" is a limit t → 1 at fixed h that is not uniform in h. At the cutoff ε = 10^-3 with h = 0.05, label averaging, which the theory says only reweights, leaves 0.3235 of its sources within 0.05 of the midpoint (Table 16). At fixed ε that fraction tends to essentially one as h → 0. When h is small against the label spacing, wc ≈ 4e^(-2B) is exponentially small, and by the paper's own account the two classes separate at a cutoff ε only where εB is small. The experiments do not close the gap: standard velocity networks miss every blend, and networks reach one in more than one seed only when told where the tie is. On this view the paper characterises an idealised target, in a regime nobody is known to deploy, by a distinction no trained sampler is shown to exhibit. Its best reply, that it claims only the target and says so throughout, is accurate. But that reply concedes the significance question rather than answering it.

### D3 Assessment

I mapped each headline claim of the abstract, the contributions and the conclusion to the result meant to carry it, and re-derived the parts the thesis rests on:

- the closed forms wc = 1/sinh²B and cosh ζu = √(w/wc) behind Theorem 5.3 and Corollary 5.6;
- the quadratic argument of Proposition 5.5(a), and its case (b);
- the two-field identity behind Theorem 5.2. This identity makes the guided covariance term asymptotically nonnegative for two fields, and it shows why the term can turn negative for three;
- the logic of Lemmas C.2 to C.4 and of the C.1 deduction from Jiang & Ma and Liu & Zuazua, and the proof structure of Theorems 5.4, C.13 and C.14;
- the triangle and simplex thresholds 1.160 and 4.802 at κ = 2, and the edge-midpoint threshold 1.368 wc;
- the interval of Proposition 5.7, by a small CPU computation of my own. I recover (3.407, 6.055) at s = 0.91, against the printed (3.41, 6.06).

I found no error in the central chain. No headline claim is transferred to trained models: the abstract and Sections 1, 6, 7, 8 and 9 all disclaim transfer. No characterisation is stated in a direction it does not prove. Proposition 5.5 is labelled necessary only, and the spectral test is labelled exact only for the central profile of symmetric configurations.

I score warn, not pass and not block. The central chain holds, but four non-central links are loose (Minor A to D below). Each can be repaired by a phrase, and in each case the theorem statements already carry the correct hypothesis. That matches the warn trigger I committed in Phase 1. None meets the block trigger, because no headline result depends on the loose wording.

The significance challenge (M1) is not a D3 defect, because the paper states its scope accurately. It bears on D6, which I do not score.

### Minor Issues

**Minor A: the sign rule drops "summing to one".** D3; this is term drift that a careful reader can resolve.
- The claim. The abstract, Contribution 1 and the Conclusion state the sign rule for all combinations with constant coefficients. Every theorem behind it (Theorem 5.2(a), Section 5.4, Proposition 5.5) assumes coefficients that sum to one.
- Read literally, the headline is false. The field v_p − v_q has coefficients 1 and −1. Its x-terms cancel, so dx/dt = (m_p − m_q)/ε, and the endpoint is a smooth function of the source.
- My check. On atoms ±1, with priors (0.7, 0.3) and (0.3, 0.7), none of 200 Gaussian sources ended within 10^-3 of an atom.
- Why it is only minor. A careful reader resolves the scope from the theorem statements, and in the abstract from the preceding sentence, which speaks of affine combinations. Every practical recipe is affine; Appendix C.1 notes that the coefficients of guidance sum to one. So no headline result is affected.
- Fix. Say affine combinations, or add summing to one, in all three places.
- Anchor: text: p. 1, Abstract, "Among combinations with constant coeﬀicients, leaving the training set needs three or more fields, some subtracted"; p. 7, Prop. 5.5, "and constant coeﬀicients summing to one".
- Confidence 5 (my own algebra and computation).

**Minor B: the Conclusion contradicts the introduction on where positive priors arise.** D3; it also bears on D6.
- The Conclusion says that no known deployed pipeline produces strictly positive priors.
- The introduction implies otherwise. It says such priors arise whenever a label that identifies each example is noised with a Gaussian of bandwidth h > 0, and that noise augmentation does exactly this to a per-record conditioning signal.
- The Impact Statement also says the results cover the arm of Somepalli et al. (2023a) that adds Gaussian noise to text embeddings during training.
- What the introduction says is missing is narrower: a deployed pipeline that then averages, guides or composes such labels across records.
- Fix. Replace the Conclusion's sentence with the narrower statement from the introduction.
- Anchor: text: p. 8, Sec. 9, "These blend results need strictly positive priors, which no known deployed pipeline produces."; p. 1, Sec. 1, "Noise augmentation (Ho et al., 2022) noises a per-record conditioning signal with a known bandwidth"; p. 9, Impact Statement, "this covers the arm of Somepalli et al. (2023a) that adds Gaussian noise to the text embedding during training".
- Confidence 4 (an internal comparison of the paper's own sentences; I did not check the cited pipelines).

**Minor C: the novelty attribution is stated two ways.** This is an unscored input to D2 and D6.
- The preamble of Appendix A groups Theorems 5.1 and 5.2 as results whose fixed-strength core follows from prior work.
- Contribution 3 names positive mixtures (Theorem 5.1) as new, and Appendix C.1 shows why. The deduction from Jiang & Ma and Liu & Zuazua needs w+ ≥ 1, or w+ ≤ 0 after a swap. The remaining range, w+ strictly between 0 and 1, is Theorem 5.1 with two priors.
- So only Theorem 5.2 at a fixed w ≥ 0 has a core in prior work. The preamble under-claims rather than over-claims, but the originality judgement reads from these sentences.
- Fix. Restrict that clause of the preamble to Theorem 5.2 and point to Appendix C.1.
- Anchor: text: p. 14, App. A, "Theorems 5.1 and 5.2, whose fixed-strength core follows from prior work"; p. 2, Contribution 3, "new are positive mixtures, not fields of a mixed prior"; p. 36, App. C.1, "the comparison below fails, and that range is Theorem 5.1 with two priors".
- Confidence 3 (the preamble can also be read as referring only to the fixed-strength guidance case).

**Minor D: the abstract drops the limit qualifier that the body carries.** D3.
- The abstract says that positive mixtures, schedules and fixed two-field combinations "only reweight the training examples".
- Contribution 3, Section 8 and Section 9 qualify this as a limit t → 1 at fixed h. They also warn that at a positive cutoff the mass near a tie is not bounded uniformly in h. Table 16 shows 0.3235 of the sources within 0.05 of the midpoint at h = 0.05 and ε = 10^-3, under label averaging.
- The word "endpoints" in the abstract's first sentence implies t → 1, so a careful reader recovers the limit. The non-uniformity in h cannot be recovered from the abstract.
- Fix. Add "as t → 1 at fixed h" to that sentence of the abstract.
- Anchor: text: p. 1, Abstract, "and fixed aﬀine combinations of two fields only reweight the training examples"; p. 8, Sec. 9, "only reweight the training examples as t → 1 at fixed h".
- Confidence 4.

### Ignored Alternative Explanations/Paths

1. Stochastic samplers. Every result concerns the deterministic flow. An SDE sampler driven by the same guided or composed score could keep or lose an attracting tie. The paper does not test whether its blends survive sampler noise. Section 8 discloses this, but it is not examined.
2. Finite-cutoff behaviour on the blend side. Table 16 quantifies the mass near a tie only for w = 0. The corresponding finite-cutoff fractions just below and above wc are not reported for large B. Those fractions decide whether a stopped sampler can see the threshold of Corollary 5.6 at all. Figure 2(b) and Tables 18 and 19 use stopping rules taken from the proofs, that is, the limit classification.
3. A global bandwidth on CIFAR-10. The CIFAR-10 runs tune h per pair so that B = 1. With one global bandwidth, as a training procedure would use, B varies across pairs, and the paper says it has not computed that configuration. The reported midpoint fractions therefore illustrate the theorem at a chosen B, not at the B values a trained model would face.

### Missing Stakeholder Perspectives

- Practitioners of negative prompting and compositional generation with shared text labels. This is the deployed regime, and Table 1 has only local results for it. The paper does not say what such a practitioner should take from the sign rule.
- Privacy auditors. The Impact Statement treats blends as leaks, but the paper does not connect its endpoint probabilities to any extraction or membership metric that an auditor could compute on a trained model.

### Unexamined Premise

The framing treats leaving the training set as the event of interest, and the blend as its instance. This invites the reader to see blends as a step from memorisation towards generalisation; the paragraph on what the answer changes addresses "memorisation and generalisation theory". Yet every off-support endpoint the paper exhibits is an affine function of training records, a midpoint or a centroid, and the Impact Statement itself calls these endpoints combinations of training records that leak. On the paper's own results, leaving the training set in this sense is a deterministic recombination of records, not generalisation. The support-based frame should say so wherever it claims relevance to generalisation theory. The authors do note in Appendix A.1 that atomic support is compatible with a small distance to the posterior at large N, so they see that support alone is a coarse lens.

### Observations (Non-Defects)

- Some numerics in Section 7 check proved statements, and these cannot fail except through error. One example is the 143 of 3841 random combinations that all subtract an intermediate prior. Another is the source and saddle rows, which agree with Theorem 5.4 but do not test it. The text labels both this way. The certified lower bounds for the simplex sinks prove only that those basins are nonempty, and the text says so too.
- On p. 2, the paper attributes any reduction of the copy share in a trained sampler to the fit, the finite cutoff or the discretisation. For a deterministic sampler this follows from the limit result by exhaustion. It locates the reduction but does not explain it, and the authors separate the three sources only for their own networks.
- For the reductions in copying reported by two earlier studies, the Impact Statement infers that "such a reduction comes from elsewhere", although neither study measures the copy share. The inference holds for any copy metric that the limiting target saturates. It should be read as a statement about the limit, not about those samplers.

### Issue List

There is no Critical finding. The one Major finding is a so-what challenge to the significance claims. It is an unscored input to D6, and the mathematics survives it.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| M1 | D6 venue_fit_and_contribution (unscored so-what input) | The paper's significance claims reach further than any regime in which its distinctions are shown to be visible. Three facts drive this. First, the complete answer needs priors strictly positive on a common support and combined across records, a combination that the introduction says no deployed pipeline is known to perform. Second, in the deployed regime, hard conditioning on shared labels, the paper has only local results and none for three or more fields. Third, the atom-versus-blend distinction is a t → 1, fixed-h property that no regular network shares (Prop. D.1); by the paper's own account it separates at a cutoff ε only where εB is small. The p. 2 paragraph on what the answer changes, for memorisation theory and for guidance and composition, therefore rests on an object whose distinctions no trained or practically stopped sampler is shown to exhibit. Minimum remedy: restate the significance claims at the scale of what is proved, and carry the finite-cutoff qualification (Sec. 8, Table 16) into that paragraph. Stronger, costlier option: a finite-cutoff version of Corollary 5.6 that gives the range of ε and B in which the threshold is visible, or a global result for shared labels. | text: p. 1, Sec. 1, "we know of no deployed pipeline that then averages, guides or composes such labels across records"; p. 8, Sec. 9, "for shared labels we have only local results, none for three or more fields"; p. 7, Sec. 6, "the atom-versus-blend dichotomy of Section 5 does not survive regular approximation" | 3 (a significance judgement drawn from the paper's own scope statements; no survey of practice) | Not norm-based: the band rests on the paper's own significance claims (p. 2) set against its own scope statements (Secs. 1, 6, 8, 9) | Not applicable: no field norm is invoked |
