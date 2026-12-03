contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Positioning is incomplete or imprecise"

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
Peer Reviewer 2 (domain). Senior researcher in the theory of diffusion and flow-matching models: memorisation versus generalisation of the empirical-score and empirical-velocity minimiser, closed-form flow matching, score smoothing, and the theory of classifier-free guidance and compositional generation (product-of-experts, score-sum composition, projective composition, superposition operators). As the card states, I did not check the measure-theoretic and invariant-manifold details of the proofs.

### Overall Recommendation
Major Revision (domain view only; the editorial decision belongs to the synthesis). The mathematics I checked at the level of statements is correct and fairly attributed. My concern is how the results are framed for the CFG and composition community, not whether they are true.

### Confidence Score
4. I know this literature well. Several 2026 preprints that carry the "new here" claims appeared close to or after my knowledge horizon; I confirmed only their existence and abstracts (see below).

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | sprint contract (no venue criteria bound; `criteria_binding_unavailable`) | PARTLY_MEETS | W1, W3, W4, W5; S1, S2 | Prior work is described accurately and the deltas are honest. However, the modelling regime is not justified against practice, and the main text omits the symmetry-breaking and CFG-theory context. | Content of very recent preprints verified at abstract level only | yes: supports `warn`, not `block` |

### Summary Assessment
The paper asks which modifications of the exact (empirical-minimiser) conditional flow-matching field move its endpoints off a finite training set. It gives a map (Table 1) with three parts. Positive mixtures, guidance with any fixed or bounded-variation nonnegative schedule, and any fixed affine combination of two positive-prior fields only reweight the atoms. A three-field signed combination, identified via Eq. (17) with the equal-weight conjunction of Liu et al. (2022), sends positive mass to the midpoint of two atoms exactly above wc = 1/sinh^2 B. At a two-atom tie, a blend requires subtracting a field with intermediate restricted log-odds (Prop. 5.5).

From the domain side, the positioning is unusually careful. Appendix C.1 shows explicitly that the fixed-strength part of Thm 5.2 already follows from Jiang & Ma (2026) with Liu & Zuazua (2026), and the main text says so. The score-sum versus product-of-experts distinction is drawn correctly. The two-field/three-field dichotomy and the sign rule are, to my knowledge, new statements about signed combinations of exact fields. Technically they are a linear-stability (pitchfork-type) computation at a tie in a one-dimensional tanh profile.

The main domain problem is model fidelity (W1). Every blend result requires strictly positive priors on a common support with identifying labels and Gaussian label noise. CFG and composition in practice are trained under hard conditioning on shared class or text labels, which gives different supports per condition. The paper states that this regime is not covered, but it gives no argument that the positive-prior regime is a meaningful stand-in, so the headline "composition is where the exact field leaves its training set" depends on the regime. Smaller issues: the bifurcation reading and its literature are kept out of the main text (W3); some CFG-theory and composition references are missing (W4); the taxonomy leaves out time-varying and state-dependent conditioning (W5); the three-field delta must be checked against the October 2026 revision of Liu & Zuazua (W6); some terminology is nonstandard (W7).

### Detailed Comments

Literature review.
- Coverage is broad and current for exact-field memorisation and for convergence of guided flows. The closest concurrent works (Jiang & Ma 2026; Liu & Zuazua 2025, 2026; Azangulov et al. 2026; Cao et al. 2026; Cai et al. 2026; Wan et al. 2025; Baptista et al. 2025; Bertrand et al. 2025) are each described precisely, with theorem numbers.
- I confirmed on arXiv that the following exist and that their titles, authors and version dates match the bibliography: Liu & Zuazua arXiv:2605.12231 (v1 12 May 2026, v2 29 Oct 2026), Jiang & Ma arXiv:2607.19725 (v2 6 Aug 2026), Cai et al. arXiv:2609.06947 (v1 7 Sep 2026) and Cao et al. arXiv:2605.07220 (v2 22 May 2026). Their abstracts agree with the summaries in the paper. I did not verify theorem-level attributions such as "Theorem 2.5" or "Theorem 4.2, Eq. (16)" against the full texts.
- I did not check Li et al. (2026, arXiv:2606.08554), Smola (2026), Dasgupta et al. (2026), Sesmat et al. (2026), Kim et al. (2026) or Miglior et al. (2026). They are peripheral to the claimed deltas.

Theoretical framework.
- The exact-field reduction is appropriate and standard. The change of variables in C.1 to the heat-flow probability-flow ODE correctly links this work to the score-based literature.
- Two-field results are proved with an energy plus volume-expansion template. This is a sensible unification.

Academic argument quality.
- Factual statements about prior work are accurate.
- The product-of-experts remark is correct: over positive priors on a common support, the clean product prior is again a strictly positive prior, so its exact field is atomic by Thm 5.1. Hence the blends are a property of score summation, not of the target.
- Eq. (17) is an exact reparametrisation of the Liu et al. (2022) equal-weight conjunction: with K equal weights s, 1 + w = Ks.

Contribution to the field.
- The dichotomy and the sign rule are a clean, new organising statement.
- Conceptually, they say that subtracting an intermediate field can turn a repelling tie into an attracting one. Mechanistically, this is a known type of phenomenon: stability of the symmetric fixed point at a tie, as in symmetry breaking. The novelty lies in the signed-combination setting and in the rigorous measure-zero and positive-measure statements, not in the mechanism.
- The overclaiming risk is limited to the framing of practical relevance (W1, W2).

### Missing Key References
- Pavasovic, Verbeek, Biroli and Mezard (2025), "Classifier-Free Guidance: From High-Dimensional Analysis to Generalized Guidance Forms", arXiv:2502.07849. I verified this on arXiv. It is a theory of CFG in the Biroli–Mézard high-dimensional regime and should be positioned against the guidance results.
- Garipov et al. (2023), "Compositional Sculpting of Iterative Generative Processes", NeurIPS 2023. This is a theory of composing iterative generative processes and is relevant to the conjunction discussion. I did not confirm its arXiv identifier.
- Hinton (2002), "Training Products of Experts by Minimizing Contrastive Divergence", Neural Computation. This is the original source of the product-of-experts term used in §2.
- [UNVERIFIED] search lead: work on geometric memorisation and spectral phases of the exact score, for example by the Ambrogioni and Lucibello groups. It could connect "blends" to spurious states beyond Pham et al. (2025).

~~~yaml suggested-references
- title: "Classifier-Free Guidance: From High-Dimensional Analysis to Generalized Guidance Forms"
  authors: ["Lehman Pavasovic, K.", "Verbeek, J.", "Biroli, G.", "Mezard, M."]
  year: "2025"
  doi: null
  arxiv_id: "2502.07849"
- title: "Compositional Sculpting of Iterative Generative Processes"
  authors: ["Garipov, T.", "De Peuter, S.", "Yang, G.", "Garg, V.", "Kaski, S.", "Jaakkola, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Training Products of Experts by Minimizing Contrastive Divergence"
  authors: ["Hinton, G. E."]
  year: "2002"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. Can you give a concrete deployed or trainable setting where the composed conditions have strictly positive priors on a common support? For example, does conditioning augmentation on text embeddings with identifying labels give this? What does the conjunction do under hard conditioning with shared class labels, that is, with different supports? Even a two-class, four-atom example would help.
2. In the composition scenario, the two conditions favour different examples and the unconditional field is intermediate. How does this relate to the intended use of conjunction, where the concepts share examples? If one training example is favoured by both conditions, is the endpoint atomic for every w?
3. In the CIFAR-10 experiment, the bandwidth is set per pair as h = |yi − yj|/2 so that B = 1. How sensitive is the existence of a blend to this choice? What range of B would a fixed global h give?
4. Does the October 2026 revision of Liu & Zuazua, whose abstract covers "convex or extrapolative combinations" of heat gradients, cover combinations of more than two laws, and which of your results does it anticipate?
5. Would you state the threshold wc as a pitchfork bifurcation of the tie in the language of Raya & Ambrogioni (2023) and Biroli et al. (2024), and say what this adds to their picture?

### S1: Honest, explicit positioning against the closest convergence theorems
The paper shows in Appendix C.1 how its fixed-strength result follows from concurrent work. It then states precisely what remains new: arbitrary mixing measures, bounded-variation schedules and three-field blends. This is exemplary practice for positioning against concurrent work.
- **Evidence Anchor**: text: App. C.1, l.1599 "can also be deduced from Jiang & Ma (2026) and Liu & Zuazua (2026)"

### S2: Correct distinction between the score-sum conjunction and the product-of-experts target
The paper correctly separates the blends of score summation from the product of the conditional laws, following Du et al. (2023). It also notes that the product of positive priors is atomic.
- **Evidence Anchor**: text: §2, l.131 "show that the summed scores are not the scores of the noised product of the conditional laws"

### S3: A new, clean dichotomy and sign rule for signed combinations of exact fields
The exact two-atom threshold, the spectral criterion and the necessity of a subtracted intermediate field give the field a usable map. It shows which recipes (guidance, negative prompts by substitution, conjunction) can move the support of the exact field.
- **Evidence Anchor**: equation: Eq. (13) and Prop. 5.5, §5.3–5.5, l.304–417

### S4: The scope limits are stated up front
The abstract and introduction say that hard conditioning is not covered and that learned networks with Lipschitz bounds have atomless endpoint laws.
- **Evidence Anchor**: text: Abstract, l.020 "the training regime of classifier-free guidance, is not covered"

### W1: The positive-prior regime is not justified as a stand-in for how CFG and composition are trained and used
Every blend and every "only reweight" result needs strictly positive priors on a common finite support, with identifying labels (Assumption 1(iii)) and Gaussian label noise h > 0. CFG and compositional samplers are trained under hard conditioning with condition dropout, usually on class or text labels shared by many examples. That gives each condition a different support, which the paper does not cover. Under hard conditioning the picture is different: by (11), a fixed two-field average already blends. The two-field versus three-field dichotomy is therefore a property of the positive-prior regime, not of composition as practised.

The paper acknowledges that this regime is not covered. Still, the headline contribution and Fig. 1 present "composition" as the boundary without any argument that h > 0 with identifying labels models a deployed sampler. Conditioning augmentation (Ho et al. 2022) acts on images or embeddings, not on per-example identifying labels.

Suggested remedy:
- Add a main-text paragraph that justifies the regime, or delimits it more sharply in the title, abstract and contribution list.
- Ideally, add at least an analysis or a computation of the conjunction of class conditionals with different supports.

The core theorems survive, but the significance claim for CFG and composition practice is materially weakened.
- **Severity**: Major
- **Evidence Anchor**: text: §1 Contributions, l.051 "Composition is where the exact field leaves its training set."
- **Confidence**: 4 — direct expertise in CFG training practice and exact-field theory

### W2: The identification with practitioners' conjunction hides a specific scenario of conflicting conditions
Eq. (17) is an exact reparametrisation of the equal-weight conjunction of Liu et al. (2022), so the algebra is correct. However, the blend arises only in a specific scenario: the two composed conditions favour different training examples near a tie, and the subtracted unconditional field has intermediate restricted log-odds. Practitioners usually compose compatible concepts.

The main text should state that the blend is a property of conjunctions of conflicting conditions. It should also relate this to the projective-composition view (Bradley et al. 2025), in which an off-support combination is the intended outcome. In addition, the CIFAR-10 illustration sets h per pair to obtain B = 1, so the reported blend masses describe a tuned configuration.
- **Severity**: Minor
- **Evidence Anchor**: equation: Eq. (17), §5.5, l.380–386
- **Confidence**: 4 — familiar with composable diffusion and its theory

### W3: The threshold is a symmetry-breaking bifurcation of the tie, but the main text does not position it as one
The mechanism is that the slope of the restricted posterior-mean combination at the tie changes sign at wc. This is a pitchfork-type loss of stability of the symmetric fixed point. Raya & Ambrogioni (2023) and Biroli et al. (2024) analyse this fixed point for the exact score, and Liu & Zuazua (2026, Remark 2.7) discuss the trajectory that stays at the midpoint. These works appear only in Appendix A.2 and C.1.

The main-text phrase "does not rely on symmetry" refers to robustness under perturbation, not to the mechanism. Readers from the memorisation-theory community will want the connection stated, together with what is new relative to it: the signed combination and the positive-measure basin.
- **Severity**: Minor
- **Evidence Anchor**: text: §5.3, l.330 "The effect does not rely on symmetry"
- **Confidence**: 4 — works on symmetry-breaking and regime analyses of the exact score

### W4: Missing CFG-theory and composition-theory references
The paper does not position its guidance results against the high-dimensional CFG theory of Pavasovic et al. (2025). That work is the Biroli–Mézard-regime analysis of guidance, closest in spirit to an exact-field study. The composition discussion also omits compositional-sculpting theory (Garipov et al. 2023) and the original product-of-experts source (Hinton 2002).
- **Severity**: Minor
- **Evidence Anchor**: absence: §2 and Appendix A.2 related work — expected high-dimensional CFG theory and the original product-of-experts and compositional-sculpting references; checked main-text §2, Appendix A.2, the reference list
- **Confidence**: 4 — arXiv record of Pavasovic et al. checked during review

### W5: Table 1 is not a complete map of interventions on the exact field
Table 1 is presented as a map of interventions, but some interventions that act on the exact field, or on its inputs, are absent:
- condition annealing and time-varying noisy conditioning at inference (CADS; Sadat et al. 2024 is cited only in A.2), which makes the prior time-dependent and so falls outside both Thm 5.1 (fixed Π) and Thm 5.2;
- state-dependent guidance weights (the superposition AND of Skreta et al. 2025; Azangulov et al. 2026), which are discussed in §2 but not listed;
- guidance against a different exact field, as in autoguidance (Karras et al. 2024), which does fall under Thm 5.2(a) and could be listed.

Adding "not covered" or "covered by" rows would make the taxonomy complete, as the title promises.
- **Severity**: Minor
- **Evidence Anchor**: table: Table 1, l.070–090
- **Confidence**: 3 — standard sampler knobs; whether each reduces to the exact-field setting is a judgement

### W6: The three-field novelty claim must be checked against the latest revision of Liu & Zuazua (2026)
The paper cites Liu & Zuazua (2026) as covering "exactly two" atomic laws. Their arXiv v2, dated 29 October 2026, a few weeks before this version, has an abstract about "convex or extrapolative combinations of logarithmic heat gradients" with finite equilibrium sets for finite atomic measures. From the abstract alone I cannot tell whether v2 covers combinations of more than two laws or basins of off-support equilibria.

The paper's "new here" claim for three-field blends, and its division of credit for Thm 5.2, should be re-checked against v2 and stated with the version number in the main text, as Appendix A.2 already does.
- **Severity**: Minor
- **Evidence Anchor**: text: §1 Contributions, l.096 "new are arbitrary mixing measures and bounded nonnegative schedules of bounded variation"
- **Confidence**: 2 — only the v2 abstract was available to me

### W7: Nonstandard or overloaded terminology
Several terms depart from field usage without being related to it:
- "Intervention" carries a causal meaning in ML.
- "Blend" names what the literature calls mode interpolation (Aithal et al. 2024) or spurious states and attractors (Pham et al. 2025).
- "Profile" is borrowed from blow-up analysis.
- "Label averaging" and "guided label averaging" are not standard names for any sampler.

A short glossary in §3 that relates each term to existing usage would help, and so would using "spurious attractor" or "mode interpolation" where they apply.
- **Severity**: Minor
- **Evidence Anchor**: text: §5, l.207 "This section asks which modifications of the exact field keep the endpoints on the training atoms."
- **Confidence**: 4 — field terminology
