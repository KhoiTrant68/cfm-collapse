contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "the idealised-to-practice correspondence is asserted without saying where it breaks"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

**Domain Review Report (Peer Reviewer 2)**

### Reviewer Identity

Senior researcher in the theory of diffusion and flow-matching models: memorisation versus generalisation of the empirical (closed-form) score and velocity field, classifier-free guidance and compositional sampling, and the 2024–2026 convergence literature on guided probability-flow ODEs; I have trained conditional diffusion and flow models. This seat covers precedence and novelty against the memorisation, symmetry-breaking, associative-memory, mode-interpolation, guidance and composition literatures; the fidelity of the idealised setting to the interventions it names; and whether conclusions about trained models stay within their experiments. Proofs and the status of numerical evidence belong to Reviewer 1, privacy threat models and replication measurement to Reviewer 3, and venue-level significance to the journal-fit seat. Known blind spot: I may weigh practical fidelity heavily against a deliberately idealised theory paper.

### Overall Recommendation

Major Revision

### Confidence Score

4

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration. My precedence judgements on the 2026 preprints (Liu & Zuazua 2026 version 2, Jiang & Ma 2026, Azangulov et al. 2026, Cao et al. 2026, Cai et al. 2026, Kim et al. 2026) rest on the manuscript's own account; I could not check those versions.

### Calibration Status

`NOT_CALIBRATED`

Seat reports always emit `NOT_CALIBRATED`: the final panel topology is not knowable until every seat has completed.

### Criterion-Bound Judgements

No venue criteria were bound for this panel (criteria_binding_unavailable); the criteria below are the contract's D2 description split into the parts committed in my Phase 1 plan. I make no claim of conformance with formal venue criteria.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2: closest prior results represented as the cited versions prove them | Contract D2 domain_accuracy; Phase 1 plan | MEETS | S1, S2; table: App. Table 9 | Fixed-strength two-field atomicity is credited to Jiang & Ma with Liu & Zuazua; the conjunction is placed against the product-of-experts target | 2026 preprints not verifiable by me; judged from the manuscript's account | yes: supports the novelty claims |
| D2: novelty claims survive the attribution | Contract D2; Phase 1 plan | MEETS | equation: Thm. 5.3 (7), Thm. 5.4(d) (10), Prop. 5.5 | Three-field blend with exact threshold, spectral criterion and sign rule are not pre-empted by the cited works or by the symmetry-breaking and associative-memory lines I know | I cannot exclude unseen 2026 preprints | yes: core contribution stands |
| D2: idealised-to-practice mapping, with the points where it breaks | Contract D2; Phase 1 plan | PARTLY_MEETS | W1, W2, W3 | Shared-label regime disclosed but covered only locally and in the appendix; stochastic samplers not scoped in the main text; negative-prompt example uses atypical coefficients | My seat may weigh practical fidelity heavily | yes: basis of the warn |
| D2: terminology as the field uses it | Contract D2; Phase 1 plan | PARTLY_MEETS | W8, W9 | blend-like for feature-space proximity; negative guidance for weak guidance | none identified | no: wording fixes |
| D2: trained-model conclusions within design, seeds, dispersion and controls | Contract D2; Phase 1 plan | MEETS | S5 | Table 2 conclusions are narrow and report seeds and dispersion; one wording exception (W8) | Small d and few seeds, disclosed; design adequacy belongs to the methodology seat | no |
| D2: coverage of relevant literature lines | Contract D2; Phase 1 plan | PARTLY_MEETS | W6, W7 | Modern Hopfield retrieval, negative prompting and guided flows missing or thin | none identified | no: additions only |

Do not total, weight, average, or mechanically map these judgements to the recommendation.

### Summary Assessment

The manuscript asks which interventions on the exact conditional flow-matching field move its endpoints off a finite training set, and answers precisely when priors are strictly positive on a common finite support, as under Gaussian noise on labels that identify each example. Within that regime the domain account is sound and well positioned. The fixed-strength two-field result is credited to Jiang & Ma with Liu & Zuazua, the conjunction is placed correctly against the product-of-experts target, and the claimed extensions (mixing measures, bounded-variation schedules, the three-field blend and its exact threshold, the spectral criterion, the sign rule) survive that attribution as reported; I cannot check the 2026 preprints myself. The learned-model section is cautious and controlled. My concerns are about the bridge to practice. Guidance and composition are trained and used with class or text labels shared by many examples; there the manuscript has one local theorem, in the appendix, under which a plain average of two class fields already puts mass on a cross-class tie, so the headline sign rule and threshold do not carry over, and the label kernel B has no counterpart. The blend results are also statements about the deterministic flow, and the main text does not say whether stochastic samplers keep them. The negative-prompt example uses atypical coefficients, one Impact Statement claim has no theorem behind it, and the modern Hopfield and negative-prompting literatures are missing. None of this overturns the theorems; it limits what the abstract's practical names can carry.

### Strengths

1. **S1. Theorem-level precedence is credited, not claimed.** The introduction states that the fixed-strength two-field atomicity follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2), and isolates what is new: arbitrary mixing measures, which are not fields of a mixed prior, and schedules of bounded variation with jumps or slow approach. App. C.1 gives the deduction and Table 9 the comparison, including the stochastic-sampler result of Azangulov et al. (2026), the disjoint-support result of Cao et al. (2026) and the set-valued localisation of Cai et al. (2026). This is the right way to position a result whose core sits next to existing convergence theorems.
   - **Evidence Anchor**: text: §1, lines 085–087, "At fixed strength this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2)"
2. **S2. Composition is positioned correctly against the product of experts.** The paper notes that the summed-score conjunction does not sample the product target (Du et al., 2023) and shows that the product target itself, over positive priors, ends on atoms; the blends therefore belong to the sampler's score sum, not to the composed law. This distinction is often blurred in the composition literature and is drawn correctly here, together with the exclusion of state-dependent operators such as the AND operator of Skreta et al. (2025).
   - **Evidence Anchor**: text: §2, "our blends belong to the score-sum conjunction, not to the product, and arise because the conjunction does not sample its product target"
3. **S3. The regime boundary toward practice is stated in the abstract and the introduction.** The paper says its positive-prior regime is not that of classifier-free guidance trained with condition dropout on shared labels, that its results do not say such guidance only reweights, and that the label kernel B has no direct analogue for class or text conditioning; Table 1 lists what is not covered (condition annealing, state-dependent weights, autoguidance as practised).
   - **Evidence Anchor**: text: §1, lines 086–088, "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels"
4. **S4. Velocity and score formulations are linked exactly.** App. C.1 maps the flow-matching field of the linear interpolant onto the probability-flow ODE of the heat flow and notes that combinations with coefficients summing to one commute with the map, so the guidance and composition results apply to guidance implemented in score or noise-prediction space, as diffusion practice does.
   - **Evidence Anchor**: text: App. C.1, "combinations of fields with weights summing to one become the same combinations of scores"
5. **S5. The learned-field evidence is controlled and its conclusion is kept narrow.** The boundary-layer argument (width of order ε², Lipschitz constant of order ε⁻²) explains why standard velocity networks miss the blend, and Table 2 tests it with standard versus oracle inputs and velocity versus data predictors, over five seeds with dispersion; the text concludes only that networks reach the blend with an input centred at a known tie, and Proposition D.1 is used to say that the atom-versus-blend dichotomy does not transfer.
   - **Evidence Anchor**: table: Table 2, fractions within 0.05 of the target for velocity and data predictors with and without the oracle input, mean and population s.d. over five seeds

### Weaknesses

Each weakness below is its own finding, banded by its own decision impact.

### W1: The regime with global results is narrow; in the practice-closest regime only a local result exists and the picture changes

The global theorems (5.1 to 5.4, Proposition 5.5, Corollary C.13) need priors strictly positive on a common finite support, which the paper obtains from Gaussian noise on labels that identify each training example. Guidance and composition as trained and deployed use class or text labels shared by many examples, with condition dropout. For that regime the manuscript has one local theorem (B.7, appendix), and its message runs against the headline: with hard shared labels a two-class conjunction puts positive mass on a cross-class tie for every w ≥ 0, including w = 0, a plain average of two class fields. Neither the rule that leaving the training set needs three fields with one subtracted nor the threshold wc = 1/sinh²B carries over, and B itself has no counterpart for class or text conditioning. The deployed examples offered for the positive-prior regime are conditioning augmentation in cascaded models (Ho et al., 2022) and the paper's own inpainting set-up, but the main text does not show that these pipelines use label averaging, guidance or conjunction across records, nor what B would be for them; the CIFAR-10 composition runs choose a per-pair bandwidth and are described by the authors as not a realistic label-noise setting. The abstract's practical names (classifier-free guidance, negative prompts, the conjunction of compositional generation) therefore describe the interventions, while the conclusions about them hold in a regime few deployed samplers are in. The paper is candid about this, which is why this is Major and not Critical: the theorems stand, but the framing overstates their reach for guidance and composition as practised.

Suggested remedy: (i) a short regime map in the main text (positive priors, hard identifying labels, hard shared labels, against each intervention), with B.7(c) stated next to Theorem 5.3; (ii) one paragraph identifying a deployed pipeline in which per-record labels are noised with a known bandwidth and what B is there, or a statement that none is known; (iii) a link to the already cited Gu et al. (2025), whose conditioning experiments report that random per-example labels raise memorisation in trained models, which is the empirical counterpart of identifying labels and would motivate the regime better than the current examples.

- **Severity**: Major
- **Evidence Anchor**: text: §1, lines 091–094, "with shared labels the hard conjunction of two classes gives a tie of one example from each positive probability for every w ≥ 0"; §1, lines 146–148, "which has no direct analogue for class or text conditioning"
- **Confidence**: 4 — I train and analyse class- and text-conditional diffusion and flow models; this seat may weigh practical fidelity more heavily than a theory-only reader would.

### W2: The blend results concern the deterministic flow; the main text does not say whether stochastic samplers keep them

Every theorem concerns the endpoint of the probability-flow ODE. Section 2 cites Azangulov et al. (2026) for the stochastic sampler and App. C.1 says the stochastic sampler is not considered, but Section 8 and the Impact Statement, which discusses fixed-step sampling as a non-mitigation, do not say that the atom-versus-blend dichotomy is proved only for the deterministic flow. This matters because the blend is a sink of the fast profile dynamics inside a boundary layer of width of order ε². My own leading-order scaling, not checked numerically: for a reverse-time SDE with the same marginals and noise variance σ² = cε near t = 1 (the time reversal of the noising process gives c = 2 to leading order), putting the composite score into the drift gives dζ ≈ (1 + c/2) F(ζ) dτ̃ + √c dW in the fast time τ̃, with ζ = tx/ε² and F as in (8). The noise stays of order one while τ̃ grows without bound, so a well of finite depth around the tie would be left almost surely in the limit; the blend would then survive only at a finite cutoff or for samplers that switch noise off near the data, as the churn window of EDM-type samplers does. If this is right, the dichotomy is a property of the sampler as much as of the intervention. A sentence in Section 8 and, ideally, a one-dimensional exact-field computation with an Euler–Maruyama sampler would settle the scope.

- **Severity**: Minor
- **Evidence Anchor**: absence: §8 Limitations — expected a statement that the blend results are proved for the deterministic flow only and that stochastic samplers are not covered; checked Abstract, §1, §2, §7, §8, §9, Impact Statement, App. A.2, App. C.1
- **Confidence**: 3 — standard ODE and SDE sampler theory; the escape argument is my leading-order heuristic, not a proof.

### W3: The negative-prompt example uses coefficients unlike common practice

The abstract, contribution 1 and the conclusion say that some negative-prompt recipes blend. The common recipe, substituting the negative prompt for the unconditional input, v_neg + s(v_pos − v_neg), is a two-field combination and never blends (Theorem 5.2; the paper says so). The one blending recipe computed (App. F.2) is the unconditional-base form with positive coefficient 0.91, negative coefficient −4 and unconditional coefficient 4.09, that is, a guidance scale below one on the positive prompt and a negative scale more than four times larger. In my own check with the profile function (13) at the same restricted log-odds (2, 0.25, 0), the unconditional-base recipe with equal positive and negative scales 3, 5 or 7.5 has a single, repelling profile, and a sink first appears when the negative scale is about 3.4 to 3.9 times the positive one (about 25 at a positive scale of 7.5). I did not map other log-odds. Please state in the main text which region of (s, s_neg) blends at given log-odds, and qualify "some negative-prompt recipes" accordingly.

- **Severity**: Minor
- **Evidence Anchor**: text: §5.4, "a milder negative prompt that also favours a subtracts an intermediate field too, and sends 0.316 to the midpoint"; App. F.2, "coefficients 0.91 and −4, unconditional coefficient 4.09"
- **Confidence**: 4 — my own root-and-slope computation with the paper's profile function, limited to the paper's log-odds.

### W4: An Impact Statement claim about guidance has no theorem behind it

The Impact Statement says that under the exact field stronger guidance concentrates the endpoint law on fewer records, and links this to reports that guidance raises memorisation. The theorems fix only the support under guidance; the appendix summary says the weights under guidance have no closed form (lines 799–800), and the only evidence is the illustration in Figure 1(b). Either prove a monotonicity statement where the endpoint law is computable (two atoms on the line) or present it as an observation in the computed examples.

- **Severity**: Minor
- **Evidence Anchor**: text: Impact Statement, lines 483–484, "Under the exact field, stronger guidance concentrates the endpoint law on fewer records"
- **Confidence**: 4 — checked against Theorems 5.1 and 5.2, the appendix summary and Figure 1.

### W5: The mitigation citation covers only some of the knobs it is attached to

The knobs in that sentence are label noise, label averaging, negative guidance and bounded guidance schedules. Somepalli et al. (2023a) test randomised and noised text conditioning, which matches label noise and, loosely, label averaging; they do not test guidance strength or guidance schedules. The paper's own related work already has the sources for the guidance knobs (Jain et al., 2025, and Kim et al., 2026, on guidance and memorisation; Chen et al., 2024, on guidance used against memorised images). Cite per knob, and say for each which notion of copying the cited work measures, since the inference that follows (the reduction does not come from the regression target) holds for replication of any record, not for reconstruction of a targeted record, whose probability a reweighting can lower.

- **Severity**: Minor
- **Evidence Anchor**: text: Impact Statement, lines 473–474, "These knobs do reduce copying in trained models (Somepalli et al., 2023a)"
- **Confidence**: 4 — familiar with Somepalli et al. (2023a) and the guidance–memorisation papers the manuscript cites.

### W6: The modern Hopfield line, the closest associative-memory analogue, is missing

At fixed t the posterior mean in (3) is a softmax retrieval over the stored atoms with inverse temperature t/ε² and log-prior biases, which is the update rule of modern continuous Hopfield networks (Ramsauer et al., 2021); their analysis separates fixed points near single patterns from metastable states that average several patterns. The blends are fixed points of a signed combination of such retrievals, so this literature is the natural comparison for the spurious-attractor language the paper uses (Pham et al., 2025). App. A.2 compares only with the mixture states of the classical model of Amit et al. (1985) and with dense associative memories (Krotov & Hopfield, 2016), and the main text has no associative-memory sentence. The novelty claim is unaffected: metastable averages there come from a single positive retrieval at low inverse temperature, whereas here they need a subtracted field as the inverse temperature grows without bound, a contrast worth one sentence in Section 2.

- **Severity**: Minor
- **Evidence Anchor**: text: App. A.2, "Dense associative memories provide a modern energy-based extension of this perspective (Krotov & Hopfield, 2016)"
- **Confidence**: 4 — familiar with the modern Hopfield and attention literature and its links to diffusion memorisation.

### W7: The negative-prompting and guided-flow literatures are not cited for the recipes analysed

Table 7 and Section 5.2 analyse negative prompting by substitution and an unconditional-base negative recipe without a source for either, and the negative-prompting literature is absent: Ban et al. (2024) on when negative prompts take effect during sampling, Armandpour et al. (2023, Perp-Neg) and Koulischer et al. (2025, dynamic negative guidance). These works bear on fidelity as well as credit: Perp-Neg and dynamic negative guidance replace constant coefficients by projected or state-dependent ones, outside the constant-coefficient class of Theorems 5.2 to 5.4, and a delayed onset of the negative prompt amounts to a time schedule. Classifier-free guidance on flow-matching velocities is usually credited to Zheng et al. (2023, Guided Flows), which is not cited although the paper's fields are velocities.

- **Severity**: Minor
- **Evidence Anchor**: absence: §2 and App. Table 7 — expected a source for the negative-prompt recipes analysed and citations of the negative-prompting and guided-flow literature; checked §1, §2, §5.2, §5.4, Table 1, App. A.2, App. Table 7, App. F.2, References
- **Confidence**: 4 — I follow the guidance and negative-prompting literature; identifiers I could not attest are left null in the block below.

### W8: Blend-like describes the trained-model evidence more strongly than it supports

Section 1 says that trained label-noise networks produce blend-like outputs that the exact field excludes, and the appendix summary repeats it. The evidence (Section 7, App. F.1) is that, among samples off the training images, 0.170 are nearer in SSCD feature space to a pair average than to either image at cosine above 0.5, roughly half that at the 99% null threshold, and App. F.1 reports that they are not near pixel midpoints. A blend is defined in Section 3 as an off-atom endpoint of positive mass of the exact field; using blend-like for feature-space proximity invites the reading that trained networks produce the paper's blends. Suggested wording: off-support samples, some of them nearer in SSCD space to a pair average than to either image.

- **Severity**: Minor
- **Evidence Anchor**: text: §1, lines 139–141, "trained label-noise networks produce blend-like outputs that the exact field excludes"
- **Confidence**: 4 — checked against the definition in Section 3, Section 7 and App. F.1.

### W9: Negative guidance is used for weak guidance, against common usage

The paper uses negative guidance for strengths w in [−1, 0) in (6), that is, a guidance scale 1 + w between 0 and 1, a positive mixture of the conditional and unconditional fields covered by Theorem 5.1. In the guidance literature the term usually means steering away from a negative condition (for example the dynamic negative guidance of Koulischer et al., 2025), which this paper calls negative prompting. The Impact Statement lists negative guidance among interventions that only reweight, a few lines before saying that some negative-prompt recipes blend; a reader using the common meaning gets a contradictory message. Use weak guidance, or guidance scale below one, and add the term to the terminology table (Table 4).

- **Severity**: Minor
- **Evidence Anchor**: text: Impact Statement, lines 466–468, "label averaging, negative guidance and bounded nonnegative guidance schedules of bounded variation give no guarantee against replication"
- **Confidence**: 4 — usage checked against Table 1, the appendix figure caption (negative guidance w = −1/2) and the negative-guidance literature named in W7.

### Detailed Comments

#### Literature Review

- **Coverage**: Strong on memorisation of the empirical minimiser, closed-form routes off the training set (score smoothing, locality with equivariance), guidance not sampling its target, composition and the 2025–2026 convergence theorems; mode interpolation (Aithal et al., 2024) is placed correctly as a property of learned smoothness. Missing or thin: modern Hopfield retrieval (W6), negative prompting and guided flows (W7), and the link to unique-label memorisation in Gu et al. (2025) (W1).
- **Integration quality**: Critical synthesis rather than enumeration; Table 9 compares theorem by theorem and says which hypotheses differ (finite data, disjoint convex supports, stochastic versus deterministic).
- **Research gap argument**: Persuasive for theory (which interventions change the regression target). The gap toward practice is narrower than the abstract's vocabulary suggests (W1).

#### Theoretical Framework

- **Appropriateness**: The exact field as regression target is the right object for an idealised memorising-limit reference, and the change of variables to the heat-flow probability-flow ODE (App. C.1) connects it to the score literature without loss.
- **Application depth**: Deep; one two-step template (convergence, null off-support basins) carries all results, and the place where composition breaks the second step is identified.
- **Alternative frameworks**: The stochastic sampler (W2), state-dependent composition (the AND operator of Skreta et al., 2025; Perp-Neg) and the shared-label regime (W1) are the natural alternatives; the first is the one most worth a sentence, because the closest stochastic result (Azangulov et al., 2026) points toward the support for guidance.

#### Academic Argument Quality

- **Factual accuracy**: I found no misstatement of the cited results as the manuscript reports them, one attribution that covers fewer knobs than claimed (W5) and one claim without a theorem (W4).
- **Argument logic**: The inference that a reweighting intervention leaves the regression target on the training set, so any reduction of copying comes from the fit, is valid for replication of some record; for reconstruction of a specific record the reweighting itself changes which record is returned (W5).
- **Terminology precision**: Blend, intervention and reweighting are defined and mapped to standard usage in Table 4; blend-like (W8) and negative guidance (W9) are the exceptions.

#### Contribution to the Field

- **Incremental contribution**: Extends fixed-strength two-field atomicity to arbitrary mixtures and to bounded-variation schedules; new are the three-field blend with an exact threshold valid in every training set, the spectral criterion at hyperbolic profiles and the sign rule at two-atom ties, plus a clean negative statement that reweighting interventions do not move the target off the training set.
- **Positioning**: Honest and specific (S1, S2, S3).
- **Overclaiming**: Limited to the reach of the practical names in the abstract and contribution list (W1, W3) and two Impact Statement sentences (W4, W5).

#### Missing Key References

- Ramsauer et al. (2021), modern Hopfield networks: the softmax retrieval that equals the posterior-mean map, with metastable averaged states (W6).
- Zheng et al. (2023), guided flows: classifier-free guidance for flow-matching velocities (W7).
- Ban et al. (2024), Armandpour et al. (2023) and Koulischer et al. (2025): negative prompting as practised and its non-constant variants (W7, W9).
- Gu et al. (2025), already cited: connect its finding on per-example labels and memorisation to the identifying-label regime (W1).

~~~yaml suggested-references
- title: "Hopfield Networks is All You Need"
  authors: ["Ramsauer, H."]
  year: "2021"
  doi: null
  arxiv_id: "2008.02217"
- title: "Guided Flows for Generative Modeling and Decision Making"
  authors: ["Zheng, Q."]
  year: "2023"
  doi: null
  arxiv_id: "2311.13443"
- title: "Understanding the Impact of Negative Prompts: When and How Do They Take Effect?"
  authors: ["Ban, Y."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Re-imagine the Negative Prompt Algorithm: Transform 2D Diffusion into 3D, alleviate Janus problem and Beyond"
  authors: ["Armandpour, M."]
  year: "2023"
  doi: null
  arxiv_id: "2304.04968"
- title: "Dynamic Negative Guidance of Diffusion Models"
  authors: ["Koulischer, F."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "On Memorization in Diffusion Models"
  authors: ["Gu, X.", "Du, C.", "Pang, T.", "Li, C.", "Lin, M.", "Wang, Y."]
  year: "2025"
  doi: null
  arxiv_id: "2310.02664"
~~~

Identifiers for Ban et al. and Koulischer et al. are left null because I could not attest them in this session; all titles are given as I would cite them and could not be checked against an index here.

### Questions for Authors

1. Is there a deployed pipeline in which labels identify records and are noised with a known bandwidth, so that B and wc can be computed? What is B for your CIFAR-10 inpainting label at the bandwidths you train with?
2. App. C.1 says Liu & Zuazua (2026) treat general pairs of supports. Does their result settle single-class guidance with shared class labels (a class support inside the full support), and if not, what is missing? This decides whether the sentence that your results do not say such guidance only reweights is a gap in the literature or only in this paper.
3. Do the blends survive a reverse-SDE sampler with exact scores and noise of order ε near the endpoint (W2)? A one-dimensional computation at the Theorem 5.3 configuration would answer this.
4. For the unconditional-base negative recipe, which (s, s_neg) region blends at given restricted log-odds, and do equal scales ever blend (W3)?
5. Condition-annealed sampling (Sadat et al., 2024) redraws label noise along the trajectory, which in the small-step limit averages the field over labels with a time-dependent measure. Does Theorem 5.1, or the schedule argument of Theorem 5.2(c), extend to a time-dependent averaging measure?

### Minor Issues

- Impact Statement: "Fixed-step sampling is not a mitigation" would read more accurately as not a reliable mitigation, since the positive control lands on or leaves the blend depending on how the field is coded.
- Add negative guidance (W9) and blend-like (W8) to the terminology table (Table 4), or drop them.
- The appendix summary repeats the blend-like sentence of Section 1; align both with whatever wording replaces it.
- Section 2 could name the regime of each cited convergence theorem (finite atomic, compact, disjoint convex supports) in the main text, as Table 9 does in the appendix, since main-text readers may not open App. C.1.
