contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "modelling choices depart from practice without a sufficiently explicit scope statement"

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

**Reviewer identity.** I work on diffusion and flow-matching models, on memorisation and generalisation of score-based models (closed-form and empirical-optimal scores, speciation and collapse times, inductive biases of trained denoisers), and on classifier-free guidance and compositional generation (product-of-experts, energy-based and superposition composition). I have trained conditional diffusion and flow models at image scale. I did not check the dynamical-systems proofs (Appendix C.6–C.8) line by line. I checked the threshold algebra in Theorem 5.3 and Eq. (17), and how prior work is characterised in Sections 1–2, Appendix A.2 and Appendix C.1.

**Overall recommendation (domain view only, not an editorial decision).** Major revision.

**Confidence.** 4 out of 5. My competence covers guidance, composition and memorisation in trained models. It is lower for the hyperbolic-profile analysis.

**Calibration status.** `NOT_CALIBRATED`

**Criterion-bound judgements.** No venue criteria were bound for this run (`criteria_binding_unavailable`). The only row comes from the contract.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | sprint contract D2 | PARTLY_MEETS | W1–W8, S1–S5 below | The theory and its credit to the closest convergence results are accurate and careful. The link to practice has gaps: the positive-prior regime, the composition rules and the network parametrisations are not the ones image-scale samplers use. Contribution 4 is framed more strongly than its content supports. | I did not verify the proofs of Thms. 5.3–5.4 line by line. My recollection of SuperDiff and projective composition is from the papers, not re-read in this session. | yes: grounds the D2 warn |

**Summary assessment.** The paper asks a sharp question: which standard interventions on the exact empirical conditional flow-matching field can move endpoints off the training atoms? Its answer is clean. Positive mixtures, any fixed affine combination of two positive-prior fields, and bounded nonnegative guidance schedules of bounded variation only reweight the atoms. The score-sum conjunction of Liu et al. (2022), a signed combination of three fields, gives the midpoint of two atoms positive mass above w_c = 1/sinh²B. A sign rule (Prop. 5.5) says that a blend at a two-atom tie needs a subtracted intermediate field.

Positioning against Liu & Zuazua (2026), Jiang & Ma (2026), Azangulov et al. (2026), Cao et al. (2026) and Du et al. (2023) is unusually honest. I found no prior analysis of where composition ends on the exact empirical field, so the "not aware" claim looks correct to me. My concerns are elsewhere:
- How well the positive-prior regime matches how conditional samplers are trained (W1).
- The composition literature is characterised too thinly, in exactly the place where it bears most on the result (W2).
- The "diagnostic for learned fields" is mostly a consequence of Lipschitz regularity that rules out memorisation atoms just as much as blends (W3).
- The parametrisations tested are not those used at image scale, and the d = 8/32 evidence is incomplete (W4).

For flow-matching researchers, the theory sharpens what is believed about guidance and memorisation at the level of the exact field. It does not yet change beliefs about trained samplers.

### S1: Fair, explicit credit for the fixed-strength guidance result
Contribution 3 states that atomicity at fixed strength follows from Jiang & Ma (2026) combined with Liu & Zuazua (2026). Appendix C.1 carries out that deduction. The new parts are limited to arbitrary mixing measures and bounded-variation schedules. The paper also notes the earlier title of Liu & Zuazua (2026), "Geometric Asymptotics of Score Mixing and Guidance". This is accurate priority attribution, which is rare in this area.
**Evidence Anchor**: text: §1 Contribution 3 "with Liu & Zuazua (2026); new are arbitrary mixing measures and"

### S2: Correct reading of Du et al. (2023) and of the product-of-experts target
The paper correctly separates the score-sum conjunction from the product of the conditional laws. It observes that a product of positive priors on the atoms is again a positive prior, so its exact field ends on an atom (Thm. 5.1). The blends therefore belong to the score sum, not to the product. This is a precise and useful clarification for the composition literature.
**Evidence Anchor**: text: §2 Guidance and composition "show that the summed scores are not the scores of the noised product of the conditional laws."

### S3: A recipe-level sign rule that practitioners can read
Proposition 5.5 and Table 6 translate the analysis into statements about negative prompts and conjunctions. For example, a positive prompt for a combined with a negative prompt for b cannot blend a and b. The conjunction blends only through its subtracted unconditional field. Statements at this level are what guidance practitioners can actually use.
**Evidence Anchor**: table: Table 6 — rows "Positive prompt for a, negative prompt for b" and "Conjunction"

### S4: The composition formula and threshold are stated correctly
Eq. (17) is correct. Velocities are affine in the score at fixed (x, t), so the conjunction of Liu et al. (2022) with per-condition weights summing to 1 + w transfers directly to velocities. I checked F′_w(0) = (1+w)sech²B − w, which gives w_c = 1/sinh²B ≈ 4e^{−2B}.
**Evidence Anchor**: equation: Eq. (17) and Eq. (13) — the equal-weight conjunction and w_c = 1/sinh²B

### S5: The closed-form smoothing and locality routes are correctly put out of scope
Scarvelis et al. (2025), Chen (2026), Kamb & Ganguli (2025) and Niedoba et al. (2025) change the field itself. The paper says so, and keeps its claims to interventions on the exact field. This placement is correct.
**Evidence Anchor**: text: Table 1 caption "Score smoothing and locality, which change the field"

### W1: The positive-prior regime is motivated by a practice that conditional samplers mostly do not follow
All the main results assume strictly positive priors on a common finite support, which the paper obtains through Gaussian label noise h > 0. The introduction motivates this as standard practice. However:
- The cited Ho et al. (2022) add noise to the low-resolution conditioning image of a cascade (conditioning augmentation), not to class or text labels.
- Classifier-free guidance as introduced by Ho & Salimans (2021), and as used in class- and text-conditioned models, trains with hard conditions and condition dropout.

The paper's own Eq. (11) shows why this matters. Under hard conditioning at identifying labels, a fixed average of two fields already blends. So the headline boundary between two and three fields holds only in the h > 0 regime, and the conjunction at h = 0 is explicitly not covered (§8).

The CIFAR-10 inpainting set-up, where the label is the image's top half, does fit Ho et al. (2022). The general framing does not. For text conditioning there is a further gap: captions are close to identifying, but learned embeddings are smooth in the condition. Whether that smoothness acts like h > 0 is an assumption the paper should state and defend, not take as given.

Remedy: rewrite the motivation to say which deployed conditioning schemes correspond to h > 0 and which to h = 0, add the h = 0 conjunction (even a two-atom statement), and say whether positive priors are meant to model network smoothness in the label.

Norm grounding: Ho & Salimans (2021) and Ho et al. (2022), both cited in the manuscript, document these training procedures.
**Severity**: Major
**Evidence Anchor**: text: §1 ¶2 "Practice modifies this field: training adds label noise (Ho et al., 2022)"
**Confidence**: 4 — direct experience training classifier-free-guided conditional models; checked against the cited sources' described procedures

### W2: The composition literature is characterised too thinly where it bears on the result
Appendix A.2 sums up Bradley et al. (2025), Skreta et al. (2025) and Miglior et al. (2026) as asking whether composition samples the intended law. That misses two connections that a guidance and composition reader will look for.

First, the AND operator of Skreta et al. (2025) uses state-dependent weights chosen to keep the component log-densities equal along the trajectory. It therefore steers towards equal-density sets of the components, which on the exact empirical field are the ties this paper studies. Yet state-dependent weights are excluded in §8 without discussion.

Second, Bradley et al. (2025) study projective composition. That work is about when linear score composition produces new combinations outside every component's support, which is a desired form of the off-support behaviour the paper calls a "blend". A pixel-wise midpoint is the degenerate exact-field version of that behaviour.

Neither connection threatens the novelty claim. I could not find an exact-field analysis of where composition ends, and I accept the "not aware" statement. But the positioning should say whether the blends are the exact-field shadow of intended composition or a failure mode of it. It should also say whether SuperDiff's AND would reach ties more easily than the fixed-weight conjunction. The main text names neither work.
**Severity**: Major
**Evidence Anchor**: text: Appendix A.2 Composition "These works ask whether composition samples the intended law."
**Confidence**: 3 — familiar with both papers; I recall SuperDiff's AND construction but did not re-read it in this session

### W3: Contribution 4 is mostly a regularity statement that excludes memorisation as much as blends
Proposition D.1(a) is the standard fact that a flow with an integrable spatial Lipschitz bound is a bi-Lipschitz homeomorphism, so it pushes an absolutely continuous source to an atomless law. That excludes atoms at training examples just as much as atoms at blends. "Standard velocity networks miss the blend" is therefore not evidence about blending as such.

The appendix shows this. The standard network leaves 0.16, 0.70 and 0.79 of its sources farther than 0.1 from every atom and from the centre at 2, 5 and 10 w_c (Appendix F.2). That is, it also fails to memorise.

The informative part is Proposition D.1(b): for a bounded data predictor, endpoints are fixed points of x̂₁(·, 1), and an attracting off-atom fixed point gives an open basin. That is the associative-memory picture of trained denoisers. Pham et al. (2025) report spurious attractors that are not training points in trained models. The paper cites that work only as background in A.2 and does not connect it to D.1(b).

Remedy: present contribution 4 as (i) a regularity obstruction that applies to all atoms and (ii) a fixed-point criterion for data predictors. Relate (ii) to the spurious-state results. Drop the reading that trained networks "miss blends" as a property specific to composition.
**Severity**: Major
**Evidence Anchor**: text: §1 Contribution 4 "A diagnostic for learned fields. A network with integrable Lipschitz bounds has an atomless"
**Confidence**: 4 — standard ODE flow regularity; familiar with the spurious-state and memorisation literature

### W4: The learned-field design does not match image-scale parametrisations, and the higher-dimensional runs are incomplete
The learned experiments compare a plain velocity MLP with a data predictor, in d ≤ 2 with three to five seeds. Image-scale samplers mostly use preconditioned denoisers (Karras et al., 2022), in which the skip coefficient tends to 1 at small noise. The learned map x̂₁(·, 1) then tends to the identity, which is exactly the degenerate case g′ = 1 that Prop. D.1(b) does not classify. The DDPM U-Net used for CIFAR-10 is ε-predicting and is not used for the composition test at all. So the main-text sentence on trained networks speaks to two toy parametrisations.

The positive results need the input asinh(tx/ε²) centred at a tie known in advance. That oracle cannot be built for unknown ties, and the multi-centre variant (cfm_x_a) was abandoned as too stiff. In Table 17 the d = 8/32 data predictor is also labelled cfm_x_a, but its input in that setting is not described. Only 10 of 27 planned runs finished, and the appendix reads them only as a negative check.

Remedy: either add a preconditioned (EDM-style) denoiser and the ε-predicting U-Net to the composition test, or limit contribution 4 and §7 to the two parametrisations tested. Describe the cfm_x_a input for d = 8/32, or remove those rows.
**Severity**: Major
**Evidence Anchor**: table: Table 17 — rows "data (cfm_x_a)" for d = 8 and d = 32, input not described; 10 of 27 planned runs finished
**Confidence**: 4 — trained preconditioned and ε-prediction image models; norm grounded in Karras et al. (2022)

### W5: The CIFAR-10 label-noise tracking result is read without the training horizon that decides it
On CIFAR-10 inpainting the slopes are 0.32–0.43 against the reference value 1. This is read as "the generated variance does not follow the reference". Bonnaire et al. (2025), which the paper cites, show that the onset of memorisation scales with N. With N = 2000 images, a 35.75M-parameter U-Net and 60,000 iterations, the paper does not show whether training has passed that onset. If it has not, a slope below 1 is the expected generalisation-regime result and says little about the exact field.

The off-support fractions (0.168 at h = 4 and 0.276 at h = 6) are measured with RK4 at a cutoff of ε = 10⁻⁴. Appendix A.4 says they do not identify a limiting support. Appendix A.1 nonetheless says that a sizeable fraction ends off the training images.

Remedy: report training length relative to a memorisation-onset estimate (for example, the fraction of samples within the nearest-neighbour ratio over training time), and align the A.1 wording with the A.4 caveat.
**Severity**: Minor
**Evidence Anchor**: text: Appendix A.4 "give slopes from 0.32 to 0.43 at h = 4"
**Confidence**: 3 — the norm comes from Bonnaire et al. (2025); I did not see the training curves

### W6: The main text overstates label-noise tracking in d = 2
Section 7 says that networks trained with label noise follow the label-noise reference in d = 2. The evidence is a ratio of covariance traces, and Table 10 itself says that this does not identify the learned law. The label-average pilot in Appendix F.2 puts the network's mean nearest-atom distance at 0.057–0.111, against 0.0018–0.0048 for the exact average. The samples are not on the atoms.

Remedy: say "match the second moment of".
**Severity**: Minor
**Evidence Anchor**: text: §7 Learned fields "Networks trained with label noise follow the label-noise reference"
**Confidence**: 5 — read directly from the manuscript's own tables

### W7: The main-text related work omits the most relevant neighbours
Several of the closest works appear only in the appendix:
- Cai et al. (2026), the only exact flow-matching trajectory analysis of classifier-free guidance, is in Appendix C.1 only.
- Biroli et al. (2024) on speciation and collapse times, and Pham et al. (2025) on spurious attractors, are in A.2 only.

Venue reviewers need not read appendices, so the main text alone does not position the O(ε²) tie boundary layer against collapse-time results. A natural question goes unasked: is the tie layer the conditional analogue of the collapse regime, and does the blend survive at N large, where the conditions' preferred sets are no longer single atoms?
**Severity**: Minor
**Evidence Anchor**: absence: §2 Related Work (main text) — expected Cai et al. (2026), Biroli et al. (2024) and Pham et al. (2025) with one-line positioning; checked §1, §2, §6, §7 and Table 1
**Confidence**: 4 — field familiarity with the speciation and collapse literature

### W8: The practical threshold discussion stops short of what it could say
The paper declines to estimate B for deployed samplers. But Eq. (17) gives total weight 1 + w = Σ_k w_k. With per-condition guidance scales of several units, as is common for conjunctions in Liu et al. (2022), w far exceeds w_c unless B < ~0.3. The exact-field threshold would then almost always be exceeded. That is worth saying, with the caveat that conditions in real data favour sets of examples rather than single atoms.
**Severity**: Minor
**Evidence Anchor**: text: §1 What this means in practice "sampler exceed it depends on its B, which we do not estimate"
**Confidence**: 3 — rests on typical guidance scales reported for composable diffusion; not computed for a specific model

### Missing key references
- Karras et al. (2022), EDM: the preconditioned parametrisation used at image scale (W4).
- Ambrogioni (2024), associative-memory reading of diffusion models: relevant to Prop. D.1(b) (W3).
- Garipov et al. (2023), compositional sculpting; Wang et al. (2023), concept algebra; Okawa et al. (2023), multiplicative emergence of compositional abilities: other views of what composition is meant to produce (W2).
- [UNVERIFIED] Achilli et al., "Losing dimensions: geometric memorization in generative diffusion": search lead on geometric memorisation between training points.

~~~yaml suggested-references
- title: "Elucidating the Design Space of Diffusion-Based Generative Models"
  authors: ["Karras, T.", "Aittala, M.", "Aila, T.", "Laine, S."]
  year: "2022"
  doi: null
  arxiv_id: "2206.00364"
- title: "In Search of Dispersed Memories: Generative Diffusion Models Are Associative Memory Networks"
  authors: ["Ambrogioni, L."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Compositional Sculpting of Iterative Generative Processes"
  authors: ["Garipov, T.", "De Peuter, S.", "Yang, G.", "Garg, V.", "Kaski, S.", "Jaakkola, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Concept Algebra for (Score-Based) Text-Controlled Generative Models"
  authors: ["Wang, Z.", "Gui, L.", "Negrea, J.", "Veitch, V."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Compositional Abilities Emerge Multiplicatively: Exploring Diffusion Models on a Synthetic Task"
  authors: ["Okawa, M.", "Lubana, E. S.", "Dick, R. P.", "Tanaka, H."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Losing Dimensions: Geometric Memorization in Generative Diffusion"
  authors: ["Achilli, B.", "Ventura, E.", "Silvestri, G.", "Pham, B.", "Raya, G.", "Krotov, D.", "Lucibello, C.", "Ambrogioni, L."]
  year: "2024"
  doi: null
  arxiv_id: null
~~~

### Questions for authors
1. What does the conjunction of two hard-conditioned fields (h = 0, identifying labels) minus the unconditional field do at w ≥ 0? Is there a blend for every w, as Eq. (11) suggests?
2. Is h > 0 intended to model the smoothness of a learned condition embedding? If so, can that be stated as an assumption about text-conditioned samplers?
3. Would SuperDiff's AND operator, which uses state-dependent weights, reach the tie for every B? Is that the natural next case beyond §8's exclusion?
4. In Table 17, what input does the d = 8/32 "data (cfm_x_a)" network receive?
5. For the CIFAR-10 U-Net, how many epochs over N = 2000 does 60,000 iterations correspond to? Did the network pass the memorisation onset?
6. Does the blend survive when each condition favours a cluster of atoms rather than one atom (large N)? Does the tie then become a face of a higher-dimensional configuration, as in Theorem 5.4?

### Minor issues
- Figure 5(a) cites "Prop 5.6(b)" and "Thm 5.3(a), (c)" / "Thm 5.4(b)" for rows that the text attributes to Prop. 5.5(b) and Thm. 5.2. These look like stale labels.
- Table 1 and §7 use "follow the reference" and "miss these blends" in senses that should be pinned down (second moment, or occupancy within δ).
