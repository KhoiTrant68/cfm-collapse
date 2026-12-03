# Field Analysis Report

Phase 0, field_analyst_agent. This is a fresh panel; no earlier panel material was read. Input: `manuscript.txt` (pdftotext of the ICLR 2027 build, 72 pages: main text pp. 1–9, statements p. 10, references pp. 10–14, appendices A–F pp. 15–72).

**Instruction-data boundary check:** none of the manuscript text is addressed to reviewers, the panel or an AI system (no directives about leniency, reviewer identity, the decision, or what to ignore). The AI Use Statement (p. 10) is ordinary author disclosure and is reported here as data. Nothing needs to be escalated.

**Target context:** the user fixed the venue as **ICLR 2027, main conference track, conference paper**. The manuscript header ("Under review as a conference paper at ICLR 2027", "Anonymous authors / Paper under double-blind review") matches. No pointer-only Target Criteria Brief, criterion ids or digest were supplied, so the panel is configured for this exact venue and track, but **no binding receipt is issued here** and no venue criteria are taken from model memory as binding. Page-limit and formatting compliance must be checked against the 2027 call for papers, which was not supplied.

---

## Paper Basic Information
- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Abstract length**: about 170 words
- **Full text length**: about 40,000 words of prose and mathematics in total (the pdftotext dump has about 51.7k tokens including line numbers and split formula fragments). The main text (Sections 1–9, pp. 1–9) is about 5,000 words. The appendix (pp. 15–72) holds all proofs, extended related work, numerical protocols and 17 tables or figures.
- **Number of references**: 67. Many are 2025–2026 arXiv preprints or proceedings, and several are revised as late as October 2026 (e.g., Liu & Zuazua 2026 v2, revised 29 Oct 2026; Jiang & Ma 2026 v2; Cai et al. 2026 v1, Sept 2026).

### One-paragraph content summary (for panel orientation)
The paper studies the **exact (empirical) minimiser** of the conditional flow-matching objective on a finite training set, whose flow is known to return training examples almost surely. It asks which inference-time and training-time interventions move the endpoint law off the training atoms. The interventions are Gaussian label noise, label averaging, positive field mixtures, classifier-free guidance (fixed, or as a bounded nonnegative schedule of bounded variation), arbitrary affine two-field combinations, and compositional "conjunction" (guidance applied to an average of conditional fields).
- **Main dichotomy:** with priors that are strictly positive on a common finite support, mixtures and any combination of two fields only reweight the atoms (Thms 5.1, 5.2). A signed three-field combination (the conjunction) can send positive probability to a circumcentre or midpoint of training atoms. For two atoms this happens exactly above w_c = 1/sinh²B (Thm 5.3). In any dimension a spectral sink/saddle test on a "profile" Γ(ξ*) decides it at hyperbolic profiles (Thm 5.4), with a sufficient matrix threshold under a common equilibrium.
- **Sign rule:** at a two-atom tie, a blend needs a subtracted field with intermediate prior log-odds (Prop 5.5).
- **Proof technique:** one shared template. Finite kinetic energy gives convergence (Lemma C.2), and Liouville volume expansion makes off-support basins Lebesgue-null (Lemma C.3). The spectral result uses a Lyapunov–Perron fast–slow graph argument.
- **Learned fields:** Prop D.1 shows that networks with integrable Lipschitz bounds have atomless endpoint laws.
- **Experiments:** exact-field computations with stiff integration and stopping rules derived from the proofs, on toy configurations, d ≤ 8 spectral configurations, and 20 CIFAR-10 pairs. Small learned MLPs (d ≤ 2) reach the blend only with an input asinh(tx/ε²) centred at a known tie. A label-noise variance comparison holds in d = 2 and fails on CIFAR-10 with a 35.75M U-Net.

The paper explicitly states that none of the results describe trained or deployed samplers.

---

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Machine learning theory: mathematical theory of deep generative models, specifically conditional flow matching and diffusion (memorisation and generalisation of the exact empirical minimiser; guidance and compositional sampling). |
| Secondary Disciplines | (1) Nonlinear dynamical systems and ODE analysis (non-autonomous and Carathéodory flows, singular perturbation and blow-up coordinates, invariant manifolds, Liouville volume arguments); (2) Bayesian / nonparametric statistics (Nadaraya–Watson posterior over atoms, tilted exponential families, log-sum-exp potentials); (3) Privacy and security of generative models (training-data replication and extraction, membership, record-reconstruction from blends). |
| Research Paradigm | Theoretical / conceptual analysis (mathematical theorem–proof). It is supplemented by computational verification and small-scale empirical probes; the core contribution is not empirical. |
| Methodology Type | Mathematical analysis of ODE flows: existence and convergence proofs, measure-zero and positive-measure basin characterisation, a spectral classification. Secondary: numerical exact-field integration (stiff Radau/ROS2, adaptive RK, proof-derived stopping rules, bisection) and small controlled ML experiments (MLPs on synthetic data; a U-Net on CIFAR-10 inpainting; five seeds, population SD). Under this spec's taxonomy, the closest labels are "Statistical Modeling / Machine Learning" (theoretical) plus "Comparative Study" of interventions. |
| Target Journal Tier | **Fixed by user: ICLR 2027, main conference track, conference paper (reproduced verbatim, not inferred).** ICLR is not quartile-ranked. It is a top-tier (CORE A*–equivalent) ML venue, and the panel should apply the standards a top-tier venue expects. Field-general observation, not a venue-fit verdict: the paper's mathematical depth (a 58-page proof appendix) is at the level of a strong theory journal, so the panel must judge whether the 9-page main text carries a self-contained ICLR-level contribution. Formal criteria binding was not supplied (`criteria_binding_unavailable` for criterion ids; the venue itself is confirmed). |
| Paper Maturity | **Pre-submission / submission-ready build.** Evidence: complete structure; every main-text theorem is restated with hypotheses and proved in the appendix (proof roadmap in Table 4, notation in Table 3); explicit Limitations, Broader Impact, AI Use and Reproducibility statements; script-level artifact mapping; careful scoping and hedging. Points for review rather than signs of an immature draft: (i) very dense, compressed main-text prose with heavy forward references to the appendix; (ii) some empirical runs are incomplete (10 of 27 runs in d = 8/32 finished; the d = 128 runs went out of memory); (iii) the build's dates (artifacts dated 2026-11-21/25, a cited preprint revised 29 Oct 2026) should be checked against the ICLR 2027 submission timeline, since this may be a revision-period or post-deadline build. Language polish is high; citation formatting is consistent. |

**Extraction caveat for all reviewers:** the input is a pdftotext dump. Subscripts, superscripts, fractions, hats and stars are scrambled or misplaced (e.g., "wc = 1/ sinh2 B", stray line numbers inside equations). Reviewers must not report extraction artifacts as author typos. Notation problems should be raised only when the intended reading is itself ambiguous.

---

## Recommended Target Journals (Top 3)
The target is fixed by the user. Items 2–3 are **informational contingency venues only**. They do not replace, upgrade or downgrade the configured target, and the panel is not configured for them.

1. **ICLR 2027, main conference (fixed target)**: the paper is formatted for it, and the topic (flow matching, guidance, composition, memorisation of the exact minimiser) is core ICLR generative-modelling theory, with direct precedents in the paper's own citations (Lipman et al. 2023; Albergo & Vanden-Eijnden 2023; Kadkhodaie et al. 2024; Chen 2026; Vastola 2025; Skreta et al. 2025).
2. *Journal of Machine Learning Research* or *Transactions on Machine Learning Research* (contingency): a journal format suits a 72-page, proof-dominated paper and removes the page-compression pressure that the main text visibly shows. TMLR's acceptance criterion (correct, well-supported claims of interest to the community) fits a narrowly scoped, heavily hedged theory contribution.
3. *SIAM Journal on Mathematics of Data Science* (contingency): suited to readers of the ODE and dynamical-systems machinery (Carathéodory flows, Lyapunov–Perron graphs, blow-up profiles) if the ML-practice relevance is judged too thin for ICLR.

---

## Reviewer Configuration Cards

> Panel composition: five execution seats. Four are card-backed roles configured below. The fifth seat is the **fixed Devil's Advocate**, which is not dynamically configured and has no card.
>
> This paper is moderately cross-disciplinary (ML theory + dynamical systems + privacy). Coverage strategy: the Journal-Fit Reviewer takes ICLR fit, significance and presentation. R1 takes mathematical rigour and the soundness of the exact-field computations. R2 takes generative-modelling literature, positioning and model fidelity. R3 takes the privacy/memorisation reading and the evidence from learned networks.

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior Area Chair for ICLR (generative models and learning theory track). Has handled many diffusion and flow-matching theory submissions in recent ICLR/NeurIPS cycles and has published on score-based generative modelling. Calibrated to how ICLR reviewers weigh a theory-heavy paper whose results concern an idealised object (the exact empirical minimiser) rather than trained models.
**Review Focus**:
  1. Significance for ICLR readers. The paper's own experiments show that trained velocity networks miss the blends, and Prop D.1 shows that regular networks have atomless endpoint laws. Is "which interventions change what the model is asked to produce" a contribution of lasting interest to the ICLR community, or a niche fact about an object no deployed sampler reaches?
  2. Size of the novelty claim against the closest 2026 work, as stated by the authors themselves. Contribution 3 at fixed strength follows from Jiang & Ma (2026) with Liu & Zuazua (2026). Azangulov et al. (2026) and Cao et al. (2026) cover neighbouring cases. Is what remains (arbitrary mixing measures, bounded-variation schedules, the three-field conjunction and the spectral criterion) enough for a main-conference paper?
  3. Main-text sufficiency within the conference format. With 9 pages of main text against a 58-page appendix, can an ICLR reviewer verify the central claims (Thms 5.3, 5.4, Prop 5.5) from the main text? Are Figure 1, Table 1 and the "What this means in practice" paragraph enough to carry the story? Also check the format and timeline items noted in the Field Analysis.
**Will particularly care about**: whether the headline "composition is where the exact field leaves its training set" is framed proportionately, given that every result holds only for exact fields with strictly positive priors on a common support and hard conditioning (the CFG training regime) is excluded.
**Possible blind spots**: will not check proof details (Lemma C.3, the Lyapunov–Perron step) or the numerical-integration subtleties, and may underweight the mathematical contribution if the practical story looks thin.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Applied mathematician in nonlinear dynamical systems and ODE theory, specialising in non-autonomous and singularly perturbed flows (blow-up / fast–slow coordinates, Lyapunov–Perron constructions of stable and invariant manifolds, Carathéodory solution theory). Has secondary expertise in numerical integration of stiff ODEs. Has published on the convergence of gradient-like flows and the measure of basins of attraction. *(Theory-paper adjustment per spec: methodology means argument logic and mathematical rigour, plus soundness of the computational verification.)*
**Review Focus**:
  1. The shared template.
     - Lemma C.2: is finite kinetic energy, together with candidate limits in aff nn(z), enough for convergence to a point? Check the hypothesis on limit points of m̄.
     - Lemma C.3: is the Liouville/Fatou volume argument valid with Carathéodory, time-measurable coefficients? Check that ∫divx f → +∞ is really established along *every* off-support trajectory, including the "on average over unit intervals" variant used in Thm 5.1 Step 6 and Thm 5.2 Step 4.
     - Lemma C.4: check the bounded-variation integration-by-parts argument behind Thm 5.2(c).
  2. Theorem 5.4.
     - The fast-time reduction and the Lyapunov–Perron graph claim (Step 4) with growing β(τ) and the non-uniform C¹ smallness of R and E. Is the contraction constant really uniform? Do decaying solutions coincide with fixed points?
     - The bounded-profile argument in part (c) (potential Ψ, the face condition) and the genericity claim of Remark C.6, which rests on parametric transversality.
     - Whether Thm 5.3's barrier proof, the formal asymptotic P0 law that the paper labels non-rigorous, and the treatment of the nonhyperbolic case w = w_c are stated at the right level of rigour.
  3. The exact-field numerics as evidence.
     - Fixed-step RK4 provably cannot detect attracting ties, and the authors show that its agreement in the positive control is a rounding artefact. Are the reported basins (Radau with proof-derived stopping rules, ROS2, bisection) trustworthy?
     - Is the CIFAR-10 two-atom handoff (reducing a 2000-atom field to a pair once the posterior mass exceeds 1 − 10⁻¹²) justified? Floating-point results are explicitly not interval-verified.
**Will particularly care about**: any gap between what a theorem states (every trajectory, almost every initial point, open basin, "exactly when") and what its proof establishes, especially the "exactly above w_c" and "exactly when" biconditionals.
**Possible blind spots**: will not judge whether the exact-field question matters for ML practice, whether the modelling choices (Gaussian label noise, the velocity-form conjunction) match real samplers, or whether the related-work positioning is complete.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Senior researcher in the theory of diffusion and flow-matching models. Works on memorisation versus generalisation of the empirical-score/empirical-velocity minimiser (Biroli–Mézard-style regimes, closed-form flow matching, score smoothing), and also on the theory of classifier-free guidance and compositional generation (product-of-experts and score-sum composition, projective composition, superposition / AND operators).
**Review Focus**:
  1. Literature completeness and positioning.
     - Check the claimed deltas over Jiang & Ma (2026), Liu & Zuazua (2025; 2026), Azangulov et al. (2026), Cao et al. (2026), Cai et al. (2026), Wan et al. (2025), Baptista et al. (2025) and Bertrand et al. (2025).
     - Check whether anything relevant on guidance and memorisation, mode interpolation or hallucination, and composition of exact fields is missing.
     - Several key citations are recent arXiv versions. Flag any that cannot be confirmed to exist or to say what is attributed to them, without asserting non-existence from memory.
  2. Model fidelity of the setup.
     - Is "Gaussian label noise h > 0" a reasonable stand-in for the strictly-positive-prior regime, given that CFG is trained under hard conditioning, which the paper explicitly leaves uncovered?
     - Is the velocity-form equal-weight conjunction (17) the composition that practitioners actually use (Liu et al. 2022)?
     - Is "guided label averaging" (Thm 5.3) a natural object, or an artefact chosen to make three fields appear?
     - Is the distinction between the score-sum conjunction and the product-of-experts target (Du et al. 2023) drawn correctly?
  3. The genuine contribution to the theory of memorisation. Do the dichotomy (mixtures and two-field combinations only reweight; three signed fields can blend) and the sign rule (Prop 5.5) offer a new conceptual insight, or do they restate known fixed-point behaviour of empirical posterior means at ties (e.g., Liu & Zuazua 2026 Remark 2.7; Raya & Ambrogioni 2023 on symmetry breaking)? Is the terminology ("blend", "atom", "profile", "intervention") consistent with the field?
**Will particularly care about**: whether the paper's taxonomy (Table 1, Table 6) is correct and complete as a map of interventions on the exact field, and whether its "new here" claims survive a careful reading of the closest concurrent work.
**Possible blind spots**: will not verify the measure-theoretic and invariant-manifold details of the proofs, and may share the field's in-group assumption that exact-field analysis is intrinsically worthwhile. That assumption is left for R3 and the DA to challenge.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Machine-learning privacy and security researcher who specialises in training-data extraction, replication and membership inference attacks on diffusion and flow models (Carlini-style (ℓ2, δ)-extraction, Somepalli-style replication audits, differentially private generative training). Also has hands-on experience training and sampling conditional image generators with CFG and composed prompts at scale.
**Review Focus**:
  1. The privacy and audit claims. Check these statements:
     - an auditor "who can evaluate the exact field" can rank which record is returned;
     - an exact midpoint gives a_j = 2z − a_i to an adversary who holds a_i;
     - single-record extraction criteria "call a blend new";
     - label averaging, negative guidance and bounded schedules "give no guarantee against replication".
     Are they meaningful threat-model statements? Are they correctly scoped to the exact field? Is the dual-use discussion in the Broader Impact statement proportionate?
  2. Evidence from learned networks and its bearing on practice.
     - Are 2-D MLP toy problems, the d = 8/32 runs (10 of 27 finished, some trajectories diverging), a single CIFAR-10 inpainting U-Net with 2000 images, five seeds and population SD enough to support "trained networks reach a blend only when told where the tie is"?
     - Is the tie-centred asinh(tx/ε²) input a fair probe, or an oracle that makes the positive result uninformative about real samplers?
     - Is the off-support CIFAR analysis (Table 9; Yoon et al. criterion) adequate to say these samples "are not near equal-weight midpoints"?
  3. Overlooked practical assumptions.
     - Is B (the per-condition confidence) estimable for any real text-to-image sampler, and are the w_c values reachable at realistic guidance scales? The paper says it does not estimate this.
     - What do the claims imply for samplers that are stochastic, use few fixed steps, or are distilled? The authors show that fixed-step explicit schemes leave attracting ties.
     - Would state-dependent composition operators (Skreta et al. 2025 AND) or negative-prompt practice change the conclusions?
**Will particularly care about**: whether the paper's practical framing (memorisation, replication, auditing) is earned by the evidence, or whether the theory would be better presented as a purely mathematical characterisation with the privacy reading kept as speculation.
**Possible blind spots**: will not assess proof correctness or the dynamical-systems novelty, and may undervalue an exact-field result that is idealised by design.

---

## Review Strategy Recommendations
- **Main tension:** the mathematics is ambitious and carefully hedged, but the paper itself concedes that its object (the exact field) is not reached by trained networks. The panel's key judgment is whether an ICLR-level contribution survives that concession. The EIC and R3 should press on relevance and R1 on correctness; R2 arbitrates whether the insight is conceptually new for the field. The DA should stress-test the headline framing ("composition is where the exact field leaves its training set") against the many qualifiers: strictly positive common-support priors only, hard conditioning excluded, constant weights only, nonhyperbolic and degenerate-face cases open, Prop 5.5 necessary only.
- **Novelty delta needs a careful audit.** The authors concede that the fixed-strength part of Thm 5.2 follows from prior 2026 preprints (Appendix C.1 gives the deduction). Reviewers should evaluate the *remaining* new content (Thm 5.1 for arbitrary mixing measures, Thm 5.2(c) bounded-variation schedules, Thms 5.3–5.4, Prop 5.5, Prop D.1) on its own merits and not double-count.
- **Proof load:** about 58 appendix pages. R1 should prioritise the load-bearing chain: Lemmas C.2/C.3/C.4, then Thm 5.3(a,b), then Thm 5.4(a)–(c) Steps 4–10. R1 should not spend effort on routine lemmas (B.1–B.3, Fact 4.1). Theorem 5.4's printed main-text proof is a sketch; the full proof is in C.7.
- **Numerical evidence is self-described as consistency checks, not proofs.** Reviewers should hold the authors to that framing. If any main-text sentence over-reads the numerics, flag it. If the hedging is already adequate, do not demand interval-arithmetic verification.
- **Presentation:** the main text is extremely compressed and leans heavily on appendix references (Table 6, Figures 3–5 and 9 are all in the appendix). The EIC should judge readability for a general ICLR reviewer pool. R2 should check whether the notation (atoms, profiles, C ⊆ C′, B(p), Γ) is introduced clearly enough in Sections 3–5.
- **Citations and timeline:** many load-bearing citations are 2026 arXiv versions with specific version and revision dates. They should be confirmed for existence and for accurate attribution if tools allow, without asserting non-existence from memory. The relation between the build date and the ICLR 2027 cycle should also be checked (see Paper Maturity).
- **Complementarity:** R1 (is it true?) + R2 (is it new and correctly situated?) + R3 (does it matter, and is the evidence on learned models adequate?) + EIC (does it fit ICLR as written?) cover distinct, non-overlapping questions. Expected friction: R1 may score highly on rigour while R3 scores low on relevance. The synthesiser should not average these but report the split explicitly.
- **Register:** this is a pre-submission-quality paper, so a standard top-venue critical register applies. No developmental-feedback adjustment is needed.

---

## Quality Gates
- [x] All 6 analysis dimensions completed, none omitted
- [x] All 4 Reviewer Configuration Cards produced (EIC / Journal-Fit, R1, R2, R3); fixed Devil's Advocate noted as the fifth seat with no card
- [x] Review focus areas of the 4 reviewers do not overlap (fit/significance/format; proofs and numerical soundness; literature/novelty/model fidelity; privacy reading and learned-network evidence)
- [x] Reviewer 3's angle is a specific different discipline (ML privacy/security and generative-model practice), not just "broader"
- [x] Recommended target matches discipline and quality; the fixed target is reproduced verbatim, and contingency venues are labelled informational only
- [x] Identity descriptions are specific (subfield + method + focus)
- [x] Instruction-data boundary checked: no embedded directives in the manuscript
- [x] Target context: venue/track/type confirmed by user; no Target Criteria Brief or criterion ids supplied, so no binding receipt is issued
