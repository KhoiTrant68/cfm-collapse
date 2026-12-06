# Field Analysis Report

Configuration status: fresh configuration for paper A, built only from `manuscript.txt` (pdftotext of the built ICML 2027 PDF, 84 pages) with `paper_theory/main.tex` used only to confirm the title. No earlier panel or response material was consulted. Criteria binding: `criteria_binding_unavailable` — no venue-criteria brief was resolved, so nothing below claims formal conformance with ICML 2027 reviewing criteria.

## Paper Basic Information
- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Abstract length**: about 185 words
- **Full text length**: about 55,000 words overall (8-page main text about 6,000 words; references about 2 pages; appendices A-F about 72 pages of proofs, tables and protocols). The raw extract has about 67,000 tokens, which includes line numbers and broken-up mathematics.
- **Number of references**: 71

## Target Context (author-confirmed)
- **Venue**: ICML 2027
- **Track**: main track
- **Article type**: full research paper
- **Length constraints**: 8-page main text, unlimited appendix; reviewers are not obliged to read appendices
- **Criteria binding**: `criteria_binding_unavailable`

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Machine learning theory: the mathematical theory of generative models (flow matching / stochastic interpolants, diffusion), specifically the endpoint law of the exact (empirical-optimum) conditional velocity field on a finite training set |
| Secondary Disciplines | Nonlinear dynamical systems / ODE analysis (energy methods, invariant manifolds, blow-up at nonhyperbolic equilibria); memorisation and privacy in generative models (replication, extraction); nonparametric statistics (Nadaraya–Watson kernel regression under label noise) |
| Research Paradigm | Theoretical/conceptual analysis (mathematical theorems with proofs), backed by numerical computation of exact fields and small learned-network experiments |
| Methodology Type | Mathematical analysis of ODE flows (theorem-proof), with exact-field numerical computation (stiff integration, interval-certified sink balls) and machine-learning experiments (MLPs in d ≤ 2, a partial d = 8/32 grid, a CIFAR-10 inpainting U-Net) |
| Target Journal Tier | Author-confirmed target reproduced as given: ICML 2027, main track, full research paper. This is a top-tier ML conference; no tier inference, upgrade, downgrade or substitution is made. `criteria_binding_unavailable`. |
| Paper Maturity | Pre-submission. The structure is complete; every theorem has a full proof, a proof roadmap (Table 4) and a notation table (Table 3); the venue template is in place; there are AI-use and impact statements; limitations are stated explicitly; numbers are traceable to scripts. Remaining risks are about presentation and scope (main-text density, key statements only in the appendix), not unfinished content. |

## Recommended Target Journals (Top 3)
Not applicable. The author has confirmed the target (ICML 2027, main track, full research paper), and the field analyst does not propose substitutes or alternatives.

## Content Map (for the panel)
- **Question**: Which sampling-time interventions on the exact conditional flow-matching field (label noise, field mixtures, guidance with fixed strength or bounded-variation schedules, two-field affine combinations, and the conjunction of compositional generation) move its endpoints off a finite training set?
- **Standing regime**: Priors strictly positive on a common finite support, as under Gaussian label noise (h > 0) on labels that identify each example. Hard conditioning (h = 0, the classifier-free-guidance training regime) is treated separately and only partly (Theorems B.5, B.7, local for shared labels).
- **Main results**: Thms. 5.1/5.2: mixtures, guidance, schedules and any two-field combination end on atoms almost surely; their fixed-strength core is conceded to follow from Jiang & Ma (2026) with Liu & Zuazua (2026). Thm. 5.3: the two-atom conjunction gives the midpoint positive probability exactly when w > w_c = 1/sinh^2 B. Thm. 5.4: a spectral criterion at hyperbolic profiles in any dimension, with a sufficient matrix threshold. Prop. 5.5: a sign rule (a subtracted field with intermediate log-odds is necessary). Thms. C.11/C.12, Cor. C.13: the critical case w = w_c in any training set. Prop. D.1: regular learned fields have atomless endpoint laws. Prop. E.1: endpoint noise.
- **Evidence**: exact-field computations (Tables 7, 13-15; CIFAR-10 pairs with a post-handoff bound); learned networks that miss blends unless given an oracle input centred at the tie (Table 2, Tables 16-17); a label-noise tracking check (Tables 9-11) with an SSCD copy-detection analysis.
- **Scoping the paper states itself**: exact field only; no near-exact-field or finite-cutoff bound; B is not estimated for deployed samplers; text-conditioned samplers are untested.

## Manuscript-Embedded Directives
None found. The manuscript has no text addressed to reviewers or the panel about leniency, identities or what to ignore. The AI Use Statement is an ordinary disclosure, not a directive.

## Reviewer Configuration Cards

This paper is moderately cross-disciplinary: ML theory, dynamical systems, and privacy/memorisation. The coverage strategy: the Journal-Fit Reviewer covers venue fit and main-text self-containment; R1 covers mathematical correctness and the internal validity of the exact-field numerics; R2 covers positioning within the generative-model theory literature and the modelling choices; R3 covers external validity and the privacy/replication reading. The Devil's Advocate is the fixed fifth seat and has no card.

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior Area Chair profile for the ICML 2027 main track (full research paper, 8-page main text, unlimited appendix that reviewers are not obliged to read), whose own research is the theory of diffusion and flow-based generative models (closed-form/empirical-optimum analyses, guidance theory) and who has handled many theory-heavy submissions whose substance sits in long proof appendices. Criteria binding: `criteria_binding_unavailable`. This seat makes no claim of formal conformance to ICML 2027 reviewing criteria; it judges fit from field-general expectations for a top machine-learning conference only.
**Review Focus**:
  1. Self-containment of the 8-page main text: whether a reviewer who reads only pages 1-8 can state and assess the contributions, given that Theorems 5.1 and 5.2 (and Fact 4.1, Theorem 4.2) are stated in full only in Appendix A.3, that the hard-conditioning results (Theorems B.5, B.7) live in Appendix B, and that the main text points to Tables 3, 6, 7, 9, 13 and Figures 4, 6, 7 in the appendix.
  2. Significance and audience for ICML: whether results about the exact (closed-form) conditional field, which the paper itself says trained networks do not reach (Prop. D.1; Table 2; Section 7), carry enough interest for the ICML generative-modelling and theory readership, and whether the "What this means in practice" and Impact Statement framings are proportionate to that.
  3. Size of the novelty delta as presented: the paper concedes that the fixed-strength cores of Theorems 5.1/5.2 follow from Jiang & Ma (2026) with Liu & Zuazua (2026, v2); whether the remaining new content (arbitrary mixing measures, bounded-variation schedules, the three-field conjunction threshold w_c = 1/sinh^2 B, the spectral criterion, the sign rule) is a clear and sufficient conference contribution, and whether the abstract and contribution list state it without overreach.
**Will particularly care about**: Whether the paper's headline ("composition is the only intervention in this map that leaves the training set") is legible and correctly scoped from the main text alone, given the positive-prior (label-noise) assumption that excludes the standard classifier-free-guidance training regime.
**Possible blind spots**: Will not verify proofs line by line or audit the numerics and learned-network protocols; may under-weight the privacy/replication angle and over-weight presentation density.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Applied mathematician in nonlinear and nonautonomous ODE dynamics (Carathéodory solutions, Lyapunov functions and energy methods, invariant manifolds via Lyapunov-Perron, blow-up/fast-slow analysis, bifurcation at nonhyperbolic equilibria), with secondary expertise in validated numerics (stiff integrators, interval/a-posteriori certification). Because the paper is primarily theoretical, this seat reviews argumentation logic and mathematical method, plus the internal validity of the exact-field computations. Criteria binding: `criteria_binding_unavailable`.
**Review Focus**:
  1. Correctness and completeness of the core proofs: the shared two-step template (Lemmas C.2, C.3; Lemma C.4's integration by parts against a bounded-variation schedule), Theorem 5.3 (moving barriers, persistence via the implicit function theorem), Theorem 5.4 (blow-up coordinates, O(e^{-cβ}) off-tie bound, the Lyapunov-Perron graph whose codimension equals the number of positive eigenvalues of Γ, the face condition in (c), the matrix threshold in (d)), Proposition 5.5, and the critical case w = w_c (Theorems C.11, C.12, Corollary C.13).
  2. Whether hypotheses match conclusions as stated in the main text: "almost surely" vs "every source", Lebesgue-null vs probability-zero under π0, sufficiency vs exactness of the threshold in Theorem 5.4(d), the uncovered nonhyperbolic/fold and degenerate-face cases, and the hyperplane exceptional set (Example A.1).
  3. Internal validity of the exact-field numerics (Section 7, Appendices A.4, F.2): which checks can fail (the paper itself says the fixed-step RK4 stress test "cannot fail"), the Radau/bisection stopping rules, the certified sink balls (Props. F.3, F.4), the post-handoff comparison on CIFAR-10 pairs (Prop. F.9, Cor. F.10), and reported finite-time proxies without error bounds.
**Will particularly care about**: Whether the step from the one-dimensional scalar profile F_w to the d-dimensional, N-atom statements (handoff to a two-atom tie, off-pair remainder bounds) is rigorous rather than asymptotic heuristics, and whether every "exactly when" claim is backed by both directions of proof.
**Possible blind spots**: Will not judge the paper's positioning in the memorisation/guidance literature or its relevance to deployed samplers and privacy; may accept the exact-field framing uncritically as long as the mathematics is sound.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Senior researcher in the theory of diffusion and flow-matching models, specialising in memorisation versus generalisation of the empirical-optimum (closed-form) denoiser/velocity, classifier-free guidance theory and compositional generation, and familiar with the statistical-physics line on symmetry breaking and spurious attractors. Criteria binding: `criteria_binding_unavailable`.
**Review Focus**:
  1. Novelty against the closest prior and concurrent work, and accuracy of how it is described: Liu & Zuazua (2025; 2026 v2, two-law convergence and the midpoint example), Jiang & Ma (2026, guidance density formula), Wan et al. (2025), Azangulov et al. (2026), Cao et al. (2026), Bradley et al. (2025, projective composition), Skreta et al. (2025, AND operator), Du et al. (2023), Raya & Ambrogioni (2023), Biroli et al. (2024), Pham et al. (2025), Aithal et al. (2024); many cited works are 2026 arXiv versions, so version-specific claims (theorem numbers, "version 2") need checking.
  2. Whether the modelling choices are the right ones for the field's questions: positive priors from Gaussian label noise on identifying labels (one label per example, CIFAR-10 inpainting with the top half as label) as the regime of study, the identification of "guided label averaging" with the conjunction of Liu et al. (2022), and the scope left to local results for shared class/text labels (Theorem B.7) and hard conditioning (Theorems B.5, B.7).
  3. The learned-field bridge (Section 6, Prop. D.1, Table 2): whether "a network with integrable Lipschitz bounds has no endpoint atoms" and the O(ε^{-2}) Lipschitz requirement are new or known (cf. Benton et al. 2024), and whether the velocity-vs-data-predictor and oracle-input experiments say anything the field can use about trained compositional samplers.
**Will particularly care about**: Whether the term "blend" (spurious attractor / mode interpolation) and the claim that blends belong to the score-sum conjunction rather than the product of experts are correctly positioned, and whether the paper's statement that it is "not aware of an analysis" of where composition ends on the exact field holds up.
**Possible blind spots**: Will not check proof details or numerical certification; may evaluate the work mainly as a contribution to memorisation theory and under-weight its practical/privacy framing.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Machine-learning privacy and security researcher who works on training-data extraction, replication and membership inference in deployed diffusion/flow models, with hands-on experience evaluating copy detection (pixel-ratio and (ℓ2, δ)-extraction criteria, SSCD descriptors) and differentially private generative training, approaching the paper from the practitioner/data-holder side. Criteria binding: `criteria_binding_unavailable`.
**Review Focus**:
  1. External validity of the practical claims: whether the positive-prior regime (label noise on identifying labels) and the parameter B, which the paper says has no direct analogue for class or text conditioning and is not estimated for any deployed sampler, let the "data holder ... worst-case reference" use case and the Impact Statement's dual-use remarks be actionable; whether the negative message ("these knobs carry no guarantee against replication") follows when trained models are not shown to follow the exact field.
  2. The learned-network and CIFAR-10 evidence as evidence about real samplers: two MLP types in d ≤ 2 (plus an incomplete d = 8/32 grid, 10 of 27 runs), 3-5 seeds with population standard deviations, a CIFAR-10 inpainting U-Net trained on N = 2000 images, the Yoon et al. off-support criterion, the SSCD copy-detection check (about 0.17 of off-support samples nearer a pair average than either endpoint), and a reported analysis script that "was not kept".
  3. The leakage interpretation of a blend: an exact midpoint is not an (ℓ2, δ)-extraction of either record yet may reveal both (a_j = 2z - a_i given a_i); whether endpoint noise (Prop. E.1) and the pointer to DP training are correctly characterised, and whether stiff-vs-fixed-step integration findings (blend basins left by explicit samplers) change the practical risk picture.
**Will particularly care about**: Whether a reader from the privacy community could misread exact-field results as statements about deployed models, and whether the paper's caveats are placed where such a reader will see them (main text, not only Appendix A.1).
**Possible blind spots**: Will not verify the dynamical-systems proofs and may undervalue a purely theoretical characterisation that has no immediate deployment consequence.

## Review Strategy Recommendations
- **Main-text sufficiency is the central venue-fit issue.** Reviewers are not obliged to read the 76 appendix pages. Every seat should first judge what the 8 pages alone establish, then use the appendices only to verify. Theorems 5.1/5.2 are summarised but not stated in the main text, and much of the evidence (Tables 6, 7, 9, 13; Figures 4, 6, 7) sits only in appendices.
- **Proof burden is large.** R1 should prioritise, in order: Theorem 5.3 (headline threshold), Theorem 5.4(a)/(b) (Lyapunov–Perron step), Proposition 5.5, Corollary C.13 (critical case), then Lemma C.4 (schedules). R1 should not try a uniform check of all appendices.
- **Citation and version checks.** Many load-bearing citations are 2026 arXiv preprints cited by version and theorem number (Liu & Zuazua 2026 v2; Jiang & Ma 2026 v2; Cao et al. 2026 v2; Cai et al. 2026 v1), and the novelty claim depends on them. R2 should check these claims against their sources where accessible and flag any that cannot be verified, rather than assume they are correct.
- **Points the manuscript itself flags, for the panel to weigh rather than rediscover.** The fixed-step RK4 stress test "cannot fail"; Table 17 is an incomplete grid (10 of 27 runs); one CIFAR analysis script "was not kept" (the stored outputs are recomputed); dispersion is given as population standard deviations; the Theorem 5.4(d) threshold is only sufficient; nonhyperbolic/fold profiles are not classified.
- **Extraction artefact to check against the PDF.** In Figure 1 the minus sign is extracted as "¡" (for example "(1 + w) v1 ¡ w vunc") and similar glyphs appear in Figure 2. This may be a font-encoding problem in the figure text. The Journal-Fit Reviewer should check the rendered PDF before raising it as a formatting finding.
- **Expected tension.** R1 (is the mathematics right?) and R3 (does it matter for deployed samplers?) will likely disagree on significance. The paper's own concession that trained networks do not reach the exact field (Prop. D.1, Table 2) is the crux. R2 sits between them on novelty: if the fixed-strength results are prior work, the contribution rests on the conjunction threshold, the spectral criterion and the sign rule. The synthesiser should keep correctness findings separate from significance findings, and not let one discount the other.
- **Complementarity.** No two seats share a primary focus. The Journal-Fit Reviewer covers framing and density; R1 covers correctness; R2 covers literature and modelling choices; R3 covers external validity and leakage interpretation. The Devil's Advocate should test the headline "composition is the only intervention in this map that leaves the training set" against the scope of "this map".
