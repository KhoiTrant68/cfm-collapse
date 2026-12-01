contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "claims about learned models phrased more broadly than the evidence supports without contradicting it"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Domain Review Report (Peer Reviewer 2)

Reviewer Identity: researcher in diffusion and flow-matching theory, familiar with the exact-score memorisation literature (Biroli and coauthors, Bonnaire et al., Kadkhodaie et al., Liu and Zuazua) and with guidance and composition (Bradley et al., Skreta et al., CompFlow). Proof rigour is outside this seat's remit and was not checked.

Overall Recommendation: Major Revision (seat view only; the panel decision belongs to the synthesizer).

Confidence Score: 4. Confidence is an uncertainty/scope disclosure only.

Calibration Status: `NOT_CALIBRATED`

Criterion-Bound Judgements (no #684 binding was supplied; the only criterion is contract dimension D2):

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | contract reviewer/reviewer_full/v2, D2 | PARTLY_MEETS | Table 8; Table 17; abstract; Section 1 practice bullets | Prior convergence theorems are represented carefully and the three-field delta is real; claims about trained networks and one practice inference go beyond the evidence | Several 2026 preprints could not be checked beyond their abstracts; proofs not checked | yes: drives the warn |

#### Summary Assessment

The paper asks which modifications of the exact conditional flow-matching field on a finite training set can move its endpoints off the atoms. With strictly positive priors on a common support, positive mixtures, fixed affine combinations of two fields and bounded nonnegative guidance schedules of bounded variation end on atoms almost surely. A three-field signed combination, the conjunction of compositional generation, sends positive mass to a tie above an explicit threshold. A spectral test classifies such ties, and at a two-atom tie a blend needs a subtracted intermediate field. The paper places itself against the closest convergence theorems with unusual care (Appendix B.1, Table 8). It concedes that its fixed-strength two-field result follows from Jiang and Ma (2026) plus Liu and Zuazua (2026). The genuine delta is the three-field positive-mass result, the sign rule and the spectral classification. These answer a question that Liu and Zuazua (2026) leave open. My concerns are about where the paper sits between "the exact field memorises" and "trained models generalise". First, the abstract's sentence on learned networks is only supported for d at most 2. The new d=8/d=32 runs use a network whose extra input is not described, so whether they bear on that sentence cannot be decided. Second, one practice bullet attributes reduced copying in trained text-to-image models to "error of the learned field". That reading collapses the inductive-bias literature into error and transfers a label-noise theorem to text conditioning. Both points can be repaired by rewording and by one added description. Hence warn, not block.

#### Strengths

### S1: Honest positioning against the closest convergence theorems
Appendix B.1 derives the fixed-strength case of Theorem 5.3(a) from Jiang and Ma (2026) and Liu and Zuazua (2026). Table 8 lays out each prior theorem's dynamics, hypotheses and conclusion beside the paper's. The paper thereby concedes part of its own novelty. This is the right practice and lets a reader check the delta.
**Evidence Anchor**: table: Appendix B.1, Table 8 (prior results and endpoint claims on finite data)

### S2: A genuine new mechanism beyond two-field results
Theorem 5.4, Theorem 5.5 and Proposition 5.6 show that a constant-coefficient signed combination of three exact fields gives a non-atom tie positive endpoint mass. They also identify the subtracted intermediate prior as necessary at a two-atom tie. Liu and Zuazua (2026) leave open which equilibria are reached (their Remark 2.7 and Section 7, as the paper reports). This result answers that question for the conjunction and is new to my knowledge. The identification with the Liu et al. (2022) conjunction in Eq. (20) is correct for velocities.
**Evidence Anchor**: equation: Proposition 5.6 and Eq. (22), Section 5.5

### S3: Explicit exact-field versus trained-model disclaimer
The paper repeatedly states that its theorems concern the exact field, not a trained network. It also reports that its trained image networks do not follow the label-noise reference. This keeps the main theorems from being read as claims about deployed models.
**Evidence Anchor**: text: Section 1, "Every statement below concerns the exact"

### S4: Correct reading of the composition literature
The paper correctly states the following. Du et al. (2023) show that summed scores are not the scores of the noised product. The conjunction of Liu et al. (2022) adds guidance terms. Bradley et al. (2025) ask when linear composition is projective. The contrast drawn, "where it ends on the exact empirical field" against "whether composition samples the intended law", is accurate.
**Evidence Anchor**: text: Section 2, "These works ask whether composition samples the intended"

#### Weaknesses

### W1: The d=8/d=32 learned-composition runs cannot be related to the abstract and contribution 4 as described
**Problem**: The abstract and contribution 4 say that a network reproduces a blend reliably only when given an input centred at the tie. Table 17 reports two networks in d=8 and d=32, the velocity network and a "data-predicting network (cfm_x_a)", and both miss the midpoint. The manuscript does not say whether cfm_x_a receives the rescaled input, or where that input is centred. In Appendix E.2 the same name denotes a 2-D variant with one rescaled input centred at each vertex, which "could not be evaluated". There are two cases. If the d=8/d=32 cfm_x_a has a tie-centred input, then a tie-centred network fails in d=8 and d=32, and this contradicts the abstract sentence beyond d=2. If its input is atom-centred or absent, the runs say nothing about the tie-centred claim. The sentence then rests only on d at most 2, while the abstract says "low-dimensional experiments" without bound. The Limitations section also still says "d ≤ 2" for learned composition, while Section 7 reports d=8 and d=32. (I also note, from the LaTeX source the brief allowed for locating content, that it contains an unresolved author TODO on exactly this point.) Contribution 4, the abstract and Table 17 are not in direct conflict as currently written. They are, however, not demonstrably consistent.
**Evidence Anchor**: table: Table 17 (tab:learned-composition-nd), rows "data (cfm_x_a)" in d = 8 and d = 32
**Why it matters**: This is the only result that places the paper's learned-network claim beyond d=2. The abstract sentence is the paper's main statement about trained models.
**Suggestion**: State exactly what input cfm_x_a receives in d=8/d=32, and rename it if it differs from the 2-D cfm_x_a. If no tie-centred network was trained in d at least 8, say that the tie-centred claim is tested only for d at most 2, and qualify the abstract ("in experiments with d ≤ 2"). If one was trained and failed, revise the abstract and contribution 4 accordingly. Align the Limitations bullet with Section 7.
**Severity**: Major
**Confidence**: 4 — core expertise in learned versus exact flow fields; depends only on what the manuscript states

### W2: "Error of the learned field" misplaces the paper between exact memorisation and trained generalisation
**Problem**: A practice bullet concludes that reduced copying in trained networks under randomised conditioning comes from the error of the learned field, not from the knob. This has two problems. First, Somepalli et al. (2023a) randomise or augment text captions in text-to-image models. Theorem 4.2 concerns Gaussian noise on a continuous label with strictly positive priors on a finite support. The transfer is asserted, not shown. Second, the knob changes the regression problem and therefore what the network learns. The paper itself shows that trained networks depart from the exact field through inductive bias and training dynamics, and its Related work cites the works that establish this (Kadkhodaie et al., 2024; Kamb and Ganguli, 2025; Bonnaire et al., 2025). A reduction can therefore be caused by the knob acting through the learned field's departure from the exact one. Calling that departure "error" erases the distinction between generalisation and approximation error that this literature draws.
**Evidence Anchor**: text: Section 1, practice bullets, "so a reduction of copying in trained networks (Somepalli et al., 2023a) comes from the error"
**Why it matters**: The bullet turns an exact-field theorem into a causal claim about deployed models. The broader-impact paragraph repeats the claim. A practitioner reading it would discount an intervention that may work for structural reasons.
**Suggestion**: Rephrase as follows. Under the exact field, the knob does not move the support, so any reduction observed in trained models must arise from how the learned field departs from the exact one (inductive bias, finite training, approximation), not from the exact target. Mark the transfer from label noise to caption randomisation as an analogy.
**Severity**: Major
**Confidence**: 4 — core expertise in the memorisation/generalisation literature

### W3: The contribution list does not flag that the fixed two-field result is recoverable from prior work
**Problem**: Contribution 1 and the abstract present "every fixed affine combination of two fields" ending on an atom as a result of the paper. Appendix B.1 shows that the fixed w ≥ 0 case follows from Jiang and Ma (2026) and Liu and Zuazua (2026). The case c in [0,1] is a positive mixture, and c < 0 is the same statement with p and q swapped. The real two-field delta is the bounded-variation schedule case, Theorem 5.3(c), together with arbitrary mixtures, Theorem 5.1.
**Evidence Anchor**: text: Appendix B.1, "can also be deduced from Jiang & Ma (2026) and Liu & Zuazua (2026), as follows"
**Why it matters**: Readers who stop at the introduction will overestimate the novelty of the two-field part.
**Suggestion**: In contribution 1, say that the fixed-strength case is recoverable from these two works and that the new parts are schedules, arbitrary mixtures and the unified template.
**Severity**: Minor
**Confidence**: 4 — follows from the paper's own appendix

### W4: The closest support-under-guidance theorem is discussed only in the appendix
**Problem**: Cao, Wu and Chandramoorthy (2026), on robustness of distribution support under diffusion guidance, is the theorem closest in spirit to Theorem 5.3. It appears only in Appendix B.1. Section 2 cites a different 2026 paper, Cai, Su and Wang, under the near-identical label "Cai et al. (2026)". Readers will confuse the two.
**Evidence Anchor**: absence: Section 2 Related work, Guidance and Convergence paragraphs — expected discussion of Cao et al. (2026, Theorem 3.1) on support under guidance; checked Section 2, Table 8 and Appendix B.1
**Why it matters**: Domain readers look for the closest support-preservation result in the main text.
**Suggestion**: Move one sentence on Cao et al. (2026) into Section 2 and distinguish it explicitly from Cai et al. (2026).
**Severity**: Minor
**Confidence**: 3 — known from the paper's own description; not checked against the preprint

### W5: The "boundary" claim omits the constant- or time-only-coefficient qualifier
**Problem**: The theorems treat combinations whose coefficients are constant, or depend only on time (Theorem 5.3(c)). The practice bullet states without qualification that only combining three or more fields changes the support. State-dependent combinations of two fields are outside the theorems. Examples are SuperDiff-type AND of Skreta et al. (2025), which the paper cites, and the state-dependent guidance of Azangulov et al. (2026), also cited.
**Evidence Anchor**: text: Section 1, "Composition marks the boundary. With positive priors, only combining three or more"
**Why it matters**: Composition operators used in practice often have adaptive, state-dependent weights. The bullet reads as covering them.
**Suggestion**: Add "with constant (or time-only) coefficients" to the bullet, to the end of Section 5 and to the Conclusion. Mention state-dependent weights in Limitations.
**Severity**: Minor
**Confidence**: 4 — core expertise in guidance and composition

### W6: The abstract's "reliably only" sentence overstates the learned evidence even within d ≤ 2
**Problem**: With the tie-centred input, velocity networks succeed in most seeds but not all. At B=3, one data-predicting seed misses the midpoint at 2 and 5 wc, and the velocity networks fail. A data predictor without the input reaches the midpoint in one seed (0.415 at B=1, 2 wc). "Only" is a universal claim, but it is supported by a handful of architectures. "Reliably" holds for data predictors at B in {1, 2}.
**Evidence Anchor**: text: Abstract, "a network reproduces one reliably only when given an input centred at the tie"
**Why it matters**: This abstract sentence is the one most likely to be quoted about trained models.
**Suggestion**: Write "in our runs, data-predicting networks reproduced it reliably only when given...", with the d range stated.
**Severity**: Minor
**Confidence**: 4 — read directly from Table 4, Table 16 and Appendix E.2

### W7: The abstract groups positive mixtures under "two fields"
**Problem**: The abstract lists positive mixtures of any number of fields under the heading that two fields only reweight. The paper's actual dichotomy is about signed combinations, which are atomic with two fields and can blend with three. Positive mixtures of any number of fields are atomic.
**Evidence Anchor**: text: Abstract, "only reweight the training examples: positive mixtures"
**Why it matters**: The abstract states the paper's central dichotomy imprecisely.
**Suggestion**: Write "Positive mixtures of any number of fields, and signed combinations of two fields, only reweight...".
**Severity**: Minor
**Confidence**: 5 — terminology

#### Detailed Comments

Literature coverage. Coverage of exact-score memorisation, convergence and guidance theory is strong and current. Missing are works on the compositional ability of trained diffusion models, which would sharpen the paper's closing open question about trained compositional samplers. One example is Okawa et al. (2023) on how compositional abilities emerge during training on synthetic tasks. The geometric-memorisation line (work by Achilli, Ambrogioni and coauthors) is a further lead, marked [UNVERIFIED] below.

Theoretical framework. The change of variables to the heat-flow probability-flow ODE in Appendix B.1 is the right bridge to the score-based literature. Hypotheses of cited works are stated with theorem numbers and versions. This is good practice for fast-moving preprints.

Argument accuracy. I could not verify, beyond the abstract, that Azangulov et al. (2026, Theorem 3) is a support theorem with a strength bound of −1/2. The arXiv abstract describes guidance-strength formalisation and stochastic optimal control and does not mention a support result. The authors should double-check the theorem number and statement. The Liu and Zuazua (2026) v2 abstract is consistent with the paper's description: convex and extrapolative combinations, and finiteness of equilibria for finite atomic measures.

Contribution. The incremental contribution is this: for exact deterministic fields with positive priors on a finite support, the paper locates the exact boundary between atomic and non-atomic endpoints at three-field signed combinations. It gives a usable threshold, wc = 1/sinh² B, and a spectral criterion. This advances understanding of when sampler-side composition, rather than learning, can produce off-training-set outputs from the exact field.

Note for the editor. The dispatch asked about "contribution 5". The manuscript lists four contributions, and the learned-fields claim is contribution 4. W1 addresses that item.

#### Missing Key References
- Okawa, Lubana, Dick, Tanaka (2023), "Compositional abilities emerge multiplicatively: exploring diffusion models on a synthetic task", NeurIPS 2023. This trained-model counterpart to the exact-field composition results is relevant to the open question in Section 9.
- [UNVERIFIED] search lead: geometric memorisation in diffusion models (Achilli, Ambrogioni and coauthors, 2024), on partial memorisation along data subspaces.

~~~yaml suggested-references
- title: "Compositional abilities emerge multiplicatively: exploring diffusion models on a synthetic task"
  authors: ["Okawa, M.", "Lubana, E. S.", "Dick, R. P.", "Tanaka, H."]
  year: "2023"
  doi: null
  arxiv_id: null
~~~

#### Questions for Authors
1. What extra input, if any, does cfm_x_a receive in d=8 and d=32, and where is it centred?
2. Did any tie-centred network train in d ≥ 8? If not, can the abstract be restricted to d ≤ 2?
3. Which statement of Azangulov et al. (2026) is cited as Theorem 3, and in which version?
4. Do the two-field results extend to state-dependent coefficients, for example SuperDiff-type AND? If not, can the paper say so?

#### Minor Issues
- "Cai et al. (2026)" and "Cao et al. (2026)" are easily confused. Consider adding first initials or short titles.
- Somepalli et al. (2023a) is cited for both "randomising the conditioning" and label noise. Say that their intervention acts on text captions.
