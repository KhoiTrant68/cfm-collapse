contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "secondary prior work is described imprecisely"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 2 (domain): theory of diffusion and flow-matching models; memorisation versus generalisation of the closed-form (empirical-optimum) field; guidance and compositional generation; the statistical-physics work on symmetry breaking and spurious attractors. Criteria binding: `criteria_binding_unavailable`. I make no claim that the paper conforms to formal ICML criteria.

### Overall Recommendation (domain seat only)
Minor Revision on domain accuracy. Significance and venue fit belong to the editor seat. My Major finding (W1) bears on significance more than on accuracy.

### Confidence Score
4. This is my core area. I did not check proofs. I checked two cited 2026 preprints against their arXiv pages (see below). The other version-specific claims are unverified.

### Calibration Status
`NOT_CALIBRATED`

### Summary Assessment
The paper studies the exact conditional flow-matching field for a finite training set, with priors that are strictly positive on a common support. Under that assumption, positive mixtures of fields, any fixed affine combination of two fields, and bounded nonnegative guidance schedules of bounded variation all end on training atoms almost surely. The paper then shows that a guided label average, which it identifies with the conjunction of Liu et al. (2022), can put positive mass on a tie between atoms, with an exact two-atom threshold wc = 1/sinh^2 B. It gives a spectral criterion at hyperbolic profiles in any dimension, and a sign rule at two-atom ties: a blend needs a subtracted field with intermediate prior log-odds.

The positioning against the closest prior work is careful and, where I could check it, accurate. Liu & Zuazua (2026, v2) does treat exactly two finite atomic laws with weights λ, 1−λ, λ ≥ 0, in its Theorem 2.5. Its Remark 2.7 is a midpoint example, and it does not classify which equilibria are reached with positive probability. The paper says plainly that the fixed-strength part of Thm 5.2(a) can be deduced from Jiang & Ma (2026) together with Liu & Zuazua (2026). The new elements are mixtures, schedules of bounded variation, the three-field reversal of symmetry breaking, and the sign rule. They are correctly delimited and, to my knowledge, new.

The main domain concern is the modelling regime. The global blend results hold for positive priors that come from Gaussian noise on labels that identify single examples. Practical compositional generation composes shared class or text attributes under hard conditioning. There the paper has only local results (Thm B.7), and under hard conditioning a plain average of two fields already blends. Smaller issues: the learned-field proposition is presented as a contribution, terms from the spurious-attractor literature are mapped loosely, and the classical Hopfield mixture-state analogue is not mentioned.

### Strengths

- **S1: Accurate, version-specific account of the closest convergence theorems.** The description of Liu & Zuazua (2026, v2) matches the preprint's Theorem 2.5 setup (two finite atomic laws, constant λ ≥ 0, λ > 1 being CFG) and its Remark 2.7 midpoint example, which I checked on arXiv. The paper also says what that work leaves open. Evidence Anchor: text: App. A.2, l. 851–852 "with weights λ and 1 − λ for a constant λ ≥ 0, every trajectory converges to one of finitely many nearest-support equilibria,"
- **S2: Honest about what is borrowed.** The paper says the fixed-strength atomicity follows from earlier work, and Appendix C.1 writes out that deduction (the Jiang & Ma density bound plus Liu & Zuazua's pathwise convergence). This is the right way to handle concurrent 2026 preprints. Evidence Anchor: text: App. C.1, l. 1782–1783 "The fixed-strength atomicity claim in Theorem 5.2(a) can also be deduced"
- **S3: A substantive link to the symmetry-breaking literature.** At a two-atom tie, the instability that Raya & Ambrogioni (2023) and Biroli et al. (2024) describe for a single exact score is reversed by subtracting an intermediate field, and the reversal comes with an exact threshold. This is a clean, new mechanism that people working in that line can use. Evidence Anchor: figure: Figure 4 caption, l. 1054 — tie turns from repelling into attracting
- **S4: The identification with the conjunction is algebraically correct.** With equal weights wk = (1+w)/K, the Liu et al. (2022) conjunction written for velocities equals guidance applied to the average of the conditional fields. Evidence Anchor: equation: Eq. (11), Section 5.5

### W1: The regime in which blends are proved globally is not the regime in which compositional generation is used
**Problem**: The global results (Thms 5.1–5.4, Prop 5.5) need priors that are strictly positive on a common finite support. These arise from Gaussian label noise on labels that each identify one example: one label per example, or the top half of a CIFAR-10 image. Composable diffusion (Liu et al., 2022; Du et al., 2023) composes attributes shared by many examples, under hard conditioning with condition dropout. For that regime the paper has only local, open-set statements (Thm B.7). For identifying labels under hard conditioning, a plain average of two fields already blends (Eq. 5), so composition is not the distinguishing intervention there. The parameter B that sets wc "has no direct analogue for class or text conditioning".
**Evidence Anchor**: text: Table 1 caption, l. 110 "For shared class or text labels only local results hold (Theorem B.7)."
**Why it matters**: The headline, that composition is the only intervention that leaves the training set, is true only in a regime chosen for tractability. It is not the regime in which the field asks whether compositional samplers create off-data or replicated content. The authors do state this restriction. But for a reader in this field, the significance of the main result depends on whether it says anything about shared-label conjunctions.
**Suggestion**: In the main text, say what B.7 implies for two-class conjunctions at ties: positive probability for every w ≥ 0, which is a stronger blend statement than the positive-prior one. Then put the positive-prior threshold result next to it as the soft-label counterpart, rather than leading with "the only intervention". If possible, discuss how a smoothed class posterior, such as classifier-based label smoothing, gives positive priors with an effective B.
**Severity**: Major
**Confidence**: 4 — core expertise: compositional generation and CFG theory

### W2: Proposition D.1(a) is a standard flow fact presented as a contribution
**Problem**: Contribution 4 and the abstract present "a network with integrable Lipschitz bounds has an atomless endpoint law" as something that transfers to learned fields. A flow with integrable spatial Lipschitz constant is a bi-Lipschitz homeomorphism and so preserves absolute continuity. That is a classical ODE fact (Grönwall; the DiPerna–Lions/Ambrosio transport theory). Every finite-step sampler is likewise a continuous map, so its output law has no atoms either. The O(ε^-2) Lipschitz scale at a tie follows directly from the inverse temperature β = t/ε^2 of the posterior over atoms. The paper concedes that atomlessness is no evidence against replication.
**Evidence Anchor**: text: App. D, l. 3490 "A velocity MLP with Lipschitz activations and a smooth time embedding on [0, 1] satisfies (a)"
**Why it matters**: It overstates the novelty of one of the four listed contributions. The informative part for practitioners is D.1(b), which concerns data predictors and attracting fixed points with open basins, together with the oracle-input experiment.
**Suggestion**: Label D.1(a) as standard and cite a reference for it. Rename contribution 4 around D.1(b) and the velocity-versus-data-predictor contrast. That contrast is the part the field can use: parametrisations with a 1/ε factor can carry endpoint atoms, and velocity MLPs cannot.
**Severity**: Minor
**Confidence**: 4 — core expertise: flow ODE theory

### W3: The term "spurious attractor" is mapped loosely to Pham et al. (2025)
**Problem**: Table 3 equates a blend, meaning an off-support point that the exact signed-combination field charges with positive mass, with a spurious attractor in the sense of Pham et al. (2025) and relates it to mode interpolation (Aithal et al., 2024). In Pham et al., spurious states are emergent attractors of trained models near the memorisation–generalisation transition, by analogy with associative memory. Aithal et al. attribute mode interpolation to the smoothness of learned scores. The paper notes the second point but not the first.
**Evidence Anchor**: text: Table 3, l. 698 "attractor (Pham et al., 2025), related to mode interpolation (Aithal et al., 2024)"
**Why it matters**: The paper uses the term outside its usual meaning without saying so. Readers may take the exact-field blends to be the same phenomenon as the spurious states of trained models.
**Suggestion**: Write "analogous to" rather than "a", and say what differs: exact field rather than learned field, and blends that need a signed combination of fields.
**Severity**: Minor
**Confidence**: 3 — familiar with the associative-memory line; did not re-read Pham et al.

### W4: The classical analogue in associative memory is not mentioned
**Problem**: The exact field at a tie behaves like a Hopfield/dense-associative-memory energy, and the blends resemble the symmetric mixture (spurious) states of Hopfield networks, which are stable only in certain parameter windows. The paper cites Pham et al. but not this classical result. It also does not cite the diffusion-as-associative-memory work (Ambrogioni).
**Evidence Anchor**: absence: Section 2 and App. A.2 — expected a pointer to Hopfield mixture states and diffusion-as-associative-memory work; checked Sections 1–2, App. A.2, reference list
**Why it matters**: This analogy would place the sign rule (stability of a mixture state that needs a subtracted intermediate field) within the statistical-physics tradition that the paper already draws on.
**Suggestion**: Add a sentence with these references, and say whether the sign rule has an analogue for mixture-state stability.
**Severity**: Minor
**Confidence**: 3 — adjacent expertise: statistical physics of associative memory

### W5: The necessity of a Lipschitz bound is attributed to Benton et al. (2024)
**Problem**: Section 6 says that small regression loss controls the endpoint "only with" a Lipschitz bound, citing Benton et al. (2024, Thm 1). That theorem gives a sufficient condition, a Wasserstein bound under a Lipschitz assumption. It does not show necessity.
**Evidence Anchor**: text: Section 6, l. 351–352 "Small regression loss controls the endpoint only with a"
**Why it matters**: It attributes to Benton et al. a claim they do not make.
**Suggestion**: Write "is known to control the endpoint under a Lipschitz bound (Benton et al., 2024, Thm 1)". If necessity is meant, give a counterexample, for instance the one in Appendix D.
**Severity**: Minor
**Confidence**: 4 — core expertise: flow-matching error bounds

### W6: The product-of-experts contrast does not cover the Bayes-composed target that the conjunction aims at
**Problem**: The main text says blends belong to the score-sum conjunction, not to the product, because a product of strictly positive priors is again strictly positive. That is correct for the Hinton product. The target that Liu et al.'s conjunction aims at, however, is p(x|c1,...,cK) ∝ Π p(x|ck) / p(x)^{K−1}. On a common support that is also a strictly positive prior, so the same argument applies, but the text does not say so. The contrast as written may suggest that the blend comes from the missing division by p(x).
**Evidence Anchor**: text: Section 2, l. 144 "the score-sum conjunction, not to the product."
**Why it matters**: It is a small precision issue in the paper's central positioning claim: what the conjunction aims at versus what it does on the exact field.
**Suggestion**: Add one clause: the Bayes-composed target is also a positive prior and ends on an atom, so the blend comes from the conjunction failing to sample its own target (cf. Du et al., 2023).
**Severity**: Minor
**Confidence**: 4 — core expertise: compositional generation

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | contract.json D2 (criteria binding unavailable) | PARTLY_MEETS | text: App. A.2 l. 851; text: Table 3 l. 698 | The closest prior work is described accurately and the novelty claims hold up. Secondary terms and two attributions are imprecise. | Only two of the many 2026 preprints were checked on arXiv. | yes — gives warn, not block |

### Detailed Comments

#### Literature review
- **Coverage**: Good for the closed-form, guidance-convergence and composition lines. Missing: Hopfield mixture states and diffusion-as-associative-memory (W4). Also a standard reference for D.1(a) (W2).
- **Integration**: Critical synthesis, not a list. Table 8 and Appendix C.1 are a model of careful comparison. They are in the appendix, though, and the main-text Section 2 is too compressed for an ICML reader to judge the size of the advance on Thm 5.2 without them.
- **Gap**: The claim that no one has analysed where composition ends on the exact empirical field holds as far as I know. Liu & Zuazua (2026) leave open which equilibria are reached, and Cai et al. (2026) locate trajectories only within sets. The claim appears only in Appendix A.2 and should also be in the main text.

#### Theoretical framework
- The positive-prior regime suits the proofs. Under hard conditioning, though, the field's question about composition sits in Thm B.7 (W1).
- Calling the blend a reversal of symmetry breaking is the right frame, and this is the paper's most transferable insight.

#### Academic argument accuracy
- Verified: Liu & Zuazua (2026, v2, revised 29 Oct 2026) — Theorem 2.5 covers two finite atomic laws with λ ≥ 0 (CFG when λ > 1); Remark 2.7 uses (δ−1+3δ1)/4 and (3δ−1+δ1)/4 at λ = 2 and keeps the zero trajectory at the midpoint; Corollary 3.7 concerns nested supports, and Lemma 5.5 gives energy estimates. The paper uses all of these correctly. The arXiv abstract page did not show the v1 title, so the bibliography note that v1 had a different title is unverified.
- Verified: Jiang & Ma (2026, v2 revised 6 Aug 2026) gives analytic path-integral distributions for constant and time-dependent CFG. I did not check the theorem numbers 4.2 and 4.3.
- Not verified: Cao et al. (2026 v2, Thm 3.1), Cai et al. (2026 v1), Azangulov et al. (2026, Thm 3, Remark 4), and Wan et al. (2025, Thm 5.3).

#### Contribution to the field
- New: the three-field blend with an exact threshold, the spectral criterion, the sign rule, and arbitrary mixtures and schedules of bounded variation.
- Incremental: fixed-strength two-field atomicity, which the paper concedes, and D.1(a).
- Overclaiming risk: "composition is the only intervention" without the regime qualifier in the abstract (W1).

#### Missing key references
- Classical spurious and mixture states of Hopfield networks (Amit, Gutfreund & Sompolinsky, 1985).
- Ambrogioni, on generative diffusion models as associative memory networks (Entropy, 2024).
- DiPerna & Lions (1989), or any standard ODE/transport text, for flows with integrable Lipschitz constant preserving absolute continuity.

~~~yaml suggested-references
- title: "Spin-glass models of neural networks"
  authors: ["Amit, D. J.", "Gutfreund, H.", "Sompolinsky, H."]
  year: "1985"
  doi: null
  arxiv_id: null
- title: "In search of dispersed memories: Generative diffusion models are associative memory networks"
  authors: ["Ambrogioni, L."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Ordinary differential equations, transport theory and Sobolev spaces"
  authors: ["DiPerna, R. J.", "Lions, P.-L."]
  year: "1989"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. Thm B.7(c) gives two-class conjunctions at ties positive probability for every w ≥ 0 under hard conditioning. Does this not make hard conditioning the stronger blend regime? Why does the main text lead with the positive-prior threshold?
2. In Appendix C.1, the Jiang & Ma density bound works because, for two fields with w+ ≥ 1, the source term −w+(w+−1)|∇log(µp/µq)|² has a fixed sign. For a three-field signed combination, the corresponding quadratic form in the score differences is indefinite. Does its signature match the sign rule of Prop 5.5? That would give the rule a second, density-level explanation.
3. Can B be estimated for a classifier-smoothed class posterior, for instance from a trained classifier's logits on two near-tied images? Without that, the threshold cannot be compared with deployed guidance strengths.

### Minor Issues
- Table 1 lists "guidance against another exact field, as in autoguidance" as a two-field combination. Autoguidance uses a weaker trained model, not an exact field. The wording is fine, but say explicitly that this does not cover autoguidance as practised.
- The bibliography note that Liu & Zuazua (2026) v1 had a different title could not be confirmed from the arXiv abstract page. Please check it.
