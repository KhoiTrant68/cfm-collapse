contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Conclusions are stated more broadly than the proofs or experiments support"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Devil's Advocate Review

### Calibration Status
`NOT_CALIBRATED`

Seat report; final panel topology is not knowable at seat time. Criteria binding was unavailable for this panel, so no venue-alignment claim is made; judgements below are against general top-ML-conference standards (novelty, significance, soundness, clarity, reproducibility).

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Core thesis (DA challenge 1) | DA agent file, challenge 1 | PARTLY_MEETS | see M1, M4 | The exact-field theorems follow from their assumptions as far as I checked; the step from exact-field support to practical guidance on trained samplers is the weak link | proofs in Appendix B not re-derived line by line | yes: drives the D3 warn |
| Cherry-picking (challenge 2) | DA agent file, challenge 2 | MEETS | see minor items | Selection of CIFAR pairs and of B=1 is disclosed and a random-pair control is reported; selection inflates the headline fraction but does not reverse it | exact-field illustration only | no |
| Confirmation bias (challenge 3) | DA agent file, challenge 3 | MEETS | see M6 | Negative learned results are reported prominently, including in the abstract | none identified | no |
| Logic chain (challenge 4) | DA agent file, challenge 4 | PARTLY_MEETS | see M1, M3 | Limit-support statements are used to motivate practice bullets that need finite-cutoff proximity bounds the paper does not give | none identified | yes |
| Overgeneralisation (challenge 5) | DA agent file, challenge 5 | DOES_NOT_MEET | see M2, M3, M5 | Title, "Composition marks the boundary" and the practice-strength remark reach past what the positive-prior, two-atom-tie, exact-field results cover | the hedges exist elsewhere in the text, so this is a framing problem more than a false statement | yes |
| Alternative paths (challenge 6) | DA agent file, challenge 6 | PARTLY_MEETS | see M4 | Conjunctions of compatible conditions, the actual use of compositional generation, are not analysed | none identified | yes |
| Stakeholder blind spots (challenge 7) | DA agent file, challenge 7 | NOT_ASSESSED | — | Out of my scope beyond noting that practitioners using class-conditional CFG without label noise fall outside the theorems (M2) | not applicable | no |
| So what (challenge 8) | DA agent file, challenge 8 | PARTLY_MEETS | see M6, M7 | Contribution 1 overlaps concurrent results; the novel three-field result is a regime that trained networks were not shown to reach | significance judgement is the editor seat's to score | yes |

Do not total or average these judgements; they do not map mechanically to severity.

### Genuine Strengths (brief)
The paper is unusually disciplined about labelling what concerns the exact field versus a trained network, the Limitations section concedes most of the gaps I raise, the abstract reports the negative learned-network outcome, and the three-field mechanism (a subtracted intermediate field turning a repelling tie into an attracting one, with a clean threshold and a spectral generalisation) is a genuinely crisp dynamical statement. My challenges therefore target framing, scope and significance, not the internal mathematics.

### Strongest Counter-Argument
A skeptical reviewer would argue that the paper answers a question nobody's sampler poses. Every positive statement concerns the exact empirical field, an object that the paper's own Proposition 6.1(a) shows no Lipschitz-integrable network can realise: such networks have atomless endpoint laws, so they put mass neither on training examples nor on blends. Whether a trained sampler copies is therefore a finite-cutoff proximity question, and on that question the theory is silent; the Limitations concede that no bound uniform in h is given. The empirical bridge does not rescue it: the CIFAR-10 networks do not track the label-noise reference (slopes 0.32 to 0.43 against 1) and leave 17 to 28 percent of samples off the training images; learned composites miss every blend unless the network is handed a coordinate centred at a tie known in advance; in d = 8 and 32 nothing is reproduced and most runs did not finish. On the theory side, the "only reweight" half largely follows from concurrent work (Liu and Zuazua 2026 with Jiang and Ma 2026, as the paper itself notes for fixed guidance), and it holds only under strictly positive priors on a common support, which excludes ordinary class-conditional guidance without label noise. The "blend" half is the exact-field version of a simple fact: averaging two targets that favour different examples and subtracting the field that is indifferent between them produces an attracting midpoint. Conjunctions of compatible conditions, which are what compositional generation is used for, are not analysed. Stripped of framing, the paper contributes an elegant two-atom bifurcation and a local spectral test, with no demonstrated consequence for trained models; at a top ML conference that is a narrow theory contribution whose practical headline is not earned.

### Ignored Alternative Explanations / Paths
1. Compatible conjunctions: if both conditions favour a common training example, the composite plausibly ends there, and blends would be confined to conjunctions that are unsatisfiable on the training set; this would recast the "boundary" as a property of contradictory prompts rather than of three-field composition per se.
2. Different supports: class-conditional CFG with a conditional prior supported on a class subset (no label noise) is the dominant practical case; the two-field versus three-field boundary may move or vanish there, as it already does under hard conditioning where two fields blend.
3. Finite-cutoff mass: the practically relevant quantity (mass near a training record or near a blend at the cutoff samplers actually use) might be governed by the learned field's smoothness rather than by the exact-field limit; the experiments point that way.

### Missing Stakeholder Perspectives
- Practitioners using standard class-label or text conditioning without label noise (outside the positive-prior theorems).
- Privacy auditors who need finite-cutoff, trained-model quantities rather than limit support of the exact field.

### Unexamined Premise
The introduction motivates the work by the possibility that a copying reduction "may disappear with a closer fit", i.e. that trained samplers approach the exact field as fitting improves. The paper never tests this approach; its own image-scale evidence shows trained networks departing from the exact-field reference. If the premise fails, the exact field is not the relevant reference for practitioners, and the practice bullets lose their motivation.

### Minor Issues
- Title overgeneralisation: the title asks which interventions keep "a conditional flow" on its training set, but every answer concerns the exact empirical field under positive priors; a qualifier such as "exact" belongs in the title. Evidence Anchor: text: title "Which Interventions Keep a Conditional Flow". Confidence: 4 (direct reading).
- CIFAR exact-composition pairs are the eight mutual-nearest-neighbour pairs with the largest margin and the bandwidth is tuned per pair to B = 1; the random-pair control reaches the midpoint far less often (309 of 6144 at 2wc versus 917 of 4096). The selection is disclosed, but Figure 2(d) presents CIFAR as the hero illustration. Evidence Anchor: text: Appendix E.2 "these eight are the ones with the largest margin". Confidence: 4 (numbers read from the appendix).
- Finite-cutoff mass near ties is unbounded uniformly in h, which matters for the "only reweight" practice bullet at small bandwidth. Evidence Anchor: text: Section 8 "we give no bound on that mass uniform in h." Confidence: 4 (stated by the authors).
- Image-scale label-noise evidence contradicts the motivating premise rather than merely failing to confirm it. Evidence Anchor: text: Section 7 "Networks retrained on three draws of the training set give slopes from 0.32 to 0.43 at h = 4". Confidence: 3 (interpretive).
- Higher-dimensional learned runs are incomplete (10 of 27 finished, none in d = 128), so even the negative check is thin. Evidence Anchor: text: Section 8 "in d = 8 and d = 32 only 10 of 27". Confidence: 4 (stated by the authors).
- Conference compression (observation, not a defect of the current text): the practice bullets are hedged by qualifiers spread across Sections 1, 7, 8 and Appendix B.1; a 9-page cut that keeps Theorems 5.3 to 5.5 and Proposition 5.6 will be tempted to drop those qualifiers, which would turn the M1 to M5 framing issues into outright overclaims. Evidence Anchor: text: Section 1 "Every statement below concerns the exact". Confidence: 3 (judgement about a future revision).

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Logic chain (D3) | The theory is about limit support (atom versus blend as t goes to 1), but the paper's own Proposition 6.1(a) shows any network with integrable Lipschitz bounds has an atomless endpoint law. For every trained model the atom/blend dichotomy is therefore empty, and the practice bullets (no guarantee against replication, which record is returned, composition returns blends) need finite-cutoff proximity statements that the paper does not prove. Remedy: either add a finite-cutoff or approximation-error bound linking a learned field to the exact-field conclusions, or recast the practice bullets explicitly as statements about the regression target only. | text: Proposition 6.1(a) "absolutely continuous and has no atom" | 4 (direct reading of the stated proposition and the practice bullets) | | |
| M2 | Overgeneralisation (D3) | The two-field versus three-field boundary is proved only for strictly positive priors on a common support (label noise h above 0). The most common practical setting, class-conditional guidance with a conditional prior that is zero outside the class, is excluded, and under hard conditioning two fields already blend. The boundary is therefore an artefact of the positivity assumption as much as of field count, yet the title, abstract framing and "Composition marks the boundary" read as general. Remedy: state the positivity scope in the title or first contribution, and either analyse a different-support case or show the boundary fails there. | text: Appendix B.1 "General pairs of supports, compact supports that are not" | 4 (assumption stated in theorems; scope gap acknowledged only in appendix and limitations) | | |
| M3 | Overgeneralisation (D3) | "Composition marks the boundary" asserts a classification of interventions, but sufficiency is shown only in symmetric or equal-tilt configurations (Theorem 5.5(d) needs a common equilibrium of the averaged and unconditional means), and necessity (Proposition 5.6) only at two-atom ties. Ties of three or more atoms, unequal configurations and non-constant coefficients remain open, so the boundary is not established beyond these cases. Remedy: restate as "at a two-atom tie, a signed combination blends only if..." and present the general case as conjecture. | text: Section 8 "Proposition 5.6 concerns ties of two atoms and gives necessary conditions only" | 4 (stated limits versus headline wording) | | |
| M4 | Alternative paths / counter-narrative (D3) | The blend arises when the averaged conditions favour different training examples and the subtracted field is indifferent between them. Compositional generation is normally used for compatible conditions that share satisfying examples, a case the paper does not analyse. A more parsimonious reading is that exact-field conjunction blends only for conjunctions unsatisfiable on the training set, which weakens the identification of Theorem 5.4 with practical composition and the privacy reading of blends. Remedy: analyse or at least compute the compatible-condition case (conditions sharing a favoured atom) and state when blends cannot occur. | absence: Sections 5.3 and 5.5 — expected analysis of conjunctions whose conditions favour a common training example; checked Sections 5.3, 5.5, Table 3, Figure 6, Section 8 and Appendix E.2 | 3 (inference about the unanalysed case; not proved either way) | | |
| M5 | Overgeneralisation (D3) | The claim that the conjunction threshold is exponentially small "so guidance strengths used in practice exceed it" transfers an exact-field, label-noise quantity B to practical guidance on trained samplers, where the paper's own experiments find no blend at any guidance strength without an oracle input. The sentence implies practical relevance that the evidence does not support. Remedy: remove or qualify it as an exact-field statement and report the learned-network outcome alongside it. | text: Section 1 "so guidance strengths used in practice exceed it." | 4 (sentence versus Section 7 results) | | |
| M6 | So what (D3, feeds D6) | The only learned-network reproduction of a blend uses an input coordinate centred at a tie whose location is supplied in advance, and that network reproduces only that tie (edge midpoints stay empty). Standard networks miss all blends, and d = 8 and 32 runs reproduce none. Contribution 4 is thus a negative result, and the paper offers no evidence that the novel three-field phenomenon occurs in any trained sampler, which leaves the significance of the main novelty to the reader's interest in the exact field alone. Remedy: frame contribution 4 as negative evidence and either test a tie-agnostic architecture or remove the implied practical stakes. | text: Section 7 "The networks reproduce a blend only at the tie their input is centred on" | 4 (results as reported) | | |
| M7 | So what / novelty (D3, feeds D6) | Contribution 1 (mixtures and two-field combinations only reweight) is listed first, but for fixed guidance strength the paper itself shows it follows from concurrent work (Jiang and Ma 2026 combined with Liu and Zuazua 2026), and the single-field case from Wan et al. 2025. The novel increment is arbitrary probability mixtures and bounded-variation schedules, a technical extension. Presenting it as the first headline contribution overstates novelty. Remedy: lead with the three-field blend and spectral criterion and present the reweighting results as consolidation with explicit credit. | text: Section 2 "Combined with the pathwise convergence of Liu & Zuazua (2026)," | 3 (relies on authors' own account of the concurrent work; not checked against those papers) | | |

