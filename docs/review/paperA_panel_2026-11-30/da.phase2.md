contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "claims in discussion sections that go beyond the formal results"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Calibration status: NOT_CALIBRATED. Criteria binding was unavailable for this panel, so no venue-alignment claim is made; the judgement below concerns argumentative coherence only (D3), with findings outside that remit reported but not scored.

Criterion-bound judgement (D3, argumentative coherence; source: sprint contract D3 and my Phase 1 scoring plan): PARTLY_MEETS. The formal results (Fact 4.1, Theorems 4.2, 5.1, 5.3, 5.4, 5.5, Proposition 5.6) are stated with their hypotheses, and the main text is unusually candid about scope (Limitations, Sec. 5.4 closing paragraph, the repeated "these are statements about the exact field"). I found no internal contradiction between two theorems and no circular step, so the fatal and block triggers are not met. The defects are in the inferential layer between the theorems and the "What this means in practice" bullets, the end-of-Section-5 summary sentence, and the abstract framing, where claims run past what is proved. Uncertainty: I did not re-derive the appendix proofs; my reading of the theorem statements is taken at face value. Decision bearing: yes, a warn on a mandatory dimension.

What the paper genuinely does well: it separates a clean exact-field question (where do endpoints go) from the trained-network question, proves both a positive and a negative direction (Theorem 5.4 gives an explicit threshold, Proposition 5.6 a necessary sign rule), and its numerical section checks each theorem with stopping rules drawn from the proofs. The Limitations section pre-empts several attacks a referee would otherwise make.

Strongest counter-argument. The paper's organising claim, in the title, the abstract, contribution 1 to 3, and the summary "Composition marks the boundary", is that the number of combined exact fields decides whether the endpoint can leave the training set: two fields only reweight, three can blend. A sceptic would argue that field count is not the operative variable. Theorem 5.1 shows that a positive mixture of arbitrarily many fields stays on the atoms, Section 5.1 shows that under hard conditioning a positive average of two fields already blends, and Proposition 5.6 shows that what matters at a two-atom tie is a sign pattern (a subtracted field with intermediate restricted log-odds) under strict positivity of the priors. Count enters only because an intermediate value needs three distinct log-odds. The honest one-line result is therefore "with strictly positive priors, a blend needs a signed combination that subtracts an intermediate field", and the dichotomy by count is a corollary that the abstract presents as the main finding (the abstract even files "positive mixtures of fields" under "Two fields"). The sceptic would push further: strict positivity is itself the whole hinge, and it is only a limit statement. The paper's own Figure 9(b) shows that at small label noise (h = 0.05, 0.2) a field average is still at the tie at the cutoff. Because the hard-conditioning limit h = 0 blends, the "only reweight" conclusion for small h holds only as epsilon goes to zero at fixed h, with no bound on how slowly; at any finite sampler cutoff, a small-h label average can leave a non-negligible set of sources near the midpoint. The practical reading ("these knobs carry no guarantee against replication", "the reduction comes from the error of the learned field, not from the knob") then rests on an order of limits that a practitioner does not take. If both points hold, what survives is a correct and useful set of exact-field limit theorems with a sign rule, but not the practical boundary the paper advertises.

Ignored alternative explanations. (1) For the observation that label randomisation reduces copying in trained models, the paper's own theory admits an alternative it does not weigh in the practice bullet: reweighting can lower the probability of returning a particular (for example duplicated) record, which the introduction itself acknowledges, so a reduction in measured copying is compatible with the knob acting through the weights, not only through learned-field error. (2) Finite-cutoff, small-bandwidth behaviour of the exact field, discussed above, is an alternative source of near-blends that is not separated from learned-field error in the CIFAR-10 off-support fractions.

Missing stakeholder perspectives. The auditor framing assumes the auditor holds labels, bandwidth and training set; an external auditor with only black-box sampler access is not addressed (left to the perspective seat).

Minor issues (not tabled). (a) Figure 6(a) cites results that do not exist under the current numbering ("Thm 4.4", "Cor 5.5", "Cor 5.7", "Prop 5.13(b)", "Thm 5.8(b)"); the summary figure of the sign rule thus points readers to wrong results (anchor: figure: Figure 6(a), right-column result labels). (b) The abstract says "a spectral test classiﬁes such blends in any" dimension, while Theorem 5.5 classifies only when every profile is hyperbolic and the face condition holds, and its threshold (d) needs a common equilibrium that the text says holds in symmetric configurations; "classifies" should be qualified in the abstract and contribution 2. (c) The practice bullet asserts that guidance strengths "used in practice exceed it", but the confidence B of a real text condition under the exact field is not defined in the paper, and the paper's own trained networks do not reach the blend; this is an extrapolation of an exact-field threshold to deployed samplers. (d) The learned-network claims rest on d at most 2 with five seeds and incomplete d = 8 and 32 runs (10 of 27 finished); the abstract's "standard velocity networks miss these blends" is scoped to low dimension, which is appropriate, but the conclusion should keep that scope.

Unexamined premise. The paper treats the epsilon to zero endpoint law as the object that answers the practitioner's and auditor's question. Samplers stop at a positive cutoff with finite steps; the relevant object for replication is the law at that cutoff, whose dependence on h and B is not analysed.

Observations (non-defects). The paper's statement that the conjunction threshold is exponentially small in B is a sharp, falsifiable prediction, and the CIFAR-10 exact-field pairs show it is not an artefact of one dimension. The Liu and Zuazua comparison in related work is careful about what is and is not new.

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | D3 | Non sequitur from exact-field theory to trained networks: the practice bullet concludes that the copying reduction seen in trained text-to-image models comes from learned-field error and not from the knob. The theorems constrain only the support of the exact field; they say nothing about the mechanism in a trained model (which the paper shows does not follow the exact field), and reweighting can itself reduce copying of particular records, as the introduction concedes. Remedy: restate as "under the exact field the knob cannot move the support; any change in trained models is not explained by the exact field". | text: Sec. 1, What this means in practice, bullet 1 "so a reduction of copying in trained networks (Somepalli et al., 2023a) comes from the error" | 4 (direct reading of the inference against the stated theorem scope) | — | — |
| M2 | D3 | Universal necessity claim exceeds coverage. The end-of-Section-5 sentence (repeated in the practice bullet "only combining three or more fields changes the support") states that any exact sampler with positive priors leaves the atoms only with three or more fields. The proved cases are fixed-measure positive mixtures, fixed two-field affine combinations, and bounded nonnegative schedules of bounded variation; the Limitations section itself excludes unbounded and sign-changing schedules, and state-dependent or time-varying mixing weights are not treated. The sentence should be restricted to the classes proved. | text: Sec. 5.5, closing sentence "With positive priors, an exact sampler leaves the training atoms with positive probability only when it" | 4 (theorem hypotheses compared with Limitations bullet 2) | — | — |
| M3 | D3 | Field count is presented as the organising variable, but the paper's own results show it is neither necessary nor sufficient: positive mixtures of any number of fields stay on the atoms (Thm. 5.1), two fields blend under hard conditioning (Sec. 5.1, eq. 12), and the operative condition is the sign pattern plus strict prior positivity (Prop. 5.6). The abstract lists positive mixtures of many fields under "Two fields", an internal inconsistency in the headline framing. Remedy: reframe title, abstract and contributions around signed combinations with a subtracted intermediate field. | text: Abstract "Two ﬁelds only reweight the training examples: positive mixtures" | 4 (comparison of abstract with Thm. 5.1 and eq. 12) | — | — |
| M4 | D3 | The two-field "only reweight" conclusion is a limit as the cutoff goes to zero at fixed h and is not uniform in h: at h = 0 the same average blends, and the paper's own diagnostic shows field averages still at the tie at the cutoff for small h. Since samplers stop at a positive cutoff, the practical claims ("no guarantee against replication", "comes from the error of the learned field") need either a bound on the near-midpoint mass at cutoff as a function of h and B, or an explicit statement that they hold only after the cutoff limit. My own heuristic from eq. 17 suggests the near-tie mass at cutoff scales like the cutoff times B, which is not small when h is small; this is unverified by the paper. | figure: Figure 9(b) — at h = 0.05 and 0.2 the field-average source is still at the tie at the cutoff | 3 (heuristic scaling argument from the stated profile equation; appendix proofs not re-derived) | — | — |
