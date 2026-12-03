# Field Analysis Report

Phase 0, field_analyst_agent, academic-paper-reviewer. Fresh panel, dated 2026-12-03. Source: `manuscript.txt` only (pdftotext of the NeurIPS 2026 build). No earlier panel material was read.

## Paper Basic Information
- **Title**: Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images
- **Abstract length**: about 200 words
- **Full text length**: about 3,000 words of main text (9 pages, Sections 1 to 7). With references, statements, appendices A to G and the NeurIPS checklist, the build runs to about 30,000 words over 54 pages.
- **Number of references**: about 56. About 15 of them are dated 2026, and several are arXiv versions revised in October 2026.
- **Article type / track**: full research paper, NeurIPS 2026 main track. The author confirmed this target, and it is reproduced here unchanged.
- **Manuscript text addressed to reviewers or the panel**: none found. The only reviewer-directed text is the standard NeurIPS checklist guideline wording, which is template text and not an instruction.

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Machine learning: deep generative modelling (diffusion and flow-matching models), specifically memorisation versus generalisation in trained score/denoiser networks |
| Secondary Disciplines | Applied probability and dynamical systems (ODE stability, vanishing-perturbation arguments, statistical-physics "collapse time" theory); ML privacy and data auditing (memorisation detection, membership inference); statistical methodology for experimental evaluation (controls, resampling intervals) |
| Research Paradigm | Quantitative. It is an empirical intervention study with a supporting conditional theory (theorem and proofs). The paper itself states that the measurements do not test the theorem. |
| Methodology Type | Experimental and comparative. Controlled interventions on trained models swap the trained denoiser and the exact empirical-optimal denoiser at a noise level s, in both directions, with a control in which the exact field is built from seen and from unseen reference sets. The study uses ML statistical modelling and evaluation (AUC, Wilson and bootstrap intervals) and mathematical analysis (Theorem 4.1, Propositions C.1 and C.2, Theorem A.1). The empirical scope is class-conditional EDM on CIFAR-10 with N = 500, 1000, 2000 and 50000, and the appendix adds synthetic d ≤ 10 problems and CIFAR-10/MNIST inpainting U-Nets. |
| Target Journal Tier | The author confirmed the target: **NeurIPS 2026, main track, full research paper**. It is reproduced exactly and is not inferred or adjusted from paper quality. This venue is top tier for ML (CORE A*), so the main-track bar for originality, significance and soundness applies. No pointer-only Target Criteria Brief, criterion ids or digest were supplied. The Journal-Fit Reviewer is therefore configured to the venue identity and its public checklist only, and this report issues no criteria binding. |
| Paper Maturity | Pre-submission. The structure is complete, with a full NeurIPS checklist, broader-impact, AI-use and reproducibility statements, a proof roadmap and notation tables, replicate seeds, and pre-stated readings for one control. Three issues remain. (a) The main text depends heavily on a 45-page appendix: Tables 13, 14 and 17 to 19 and Figure 8 carry part of the argument. (b) The prose is dense and hedged throughout, and many sentences qualify scope. (c) Three main-text contributions point in partly different directions: a control-based empirical finding, an untested conditional theorem, and a statement that the paper offers "not a better detector". |

## Recommended Target Journals (Top 3)
1. **NeurIPS 2026, main track (author-confirmed, binding for this panel).** It matches the paper's discipline and audience: the closest prior work (Bertrand et al. 2025, Bonnaire et al. 2025, Buchanan et al. 2025, Kim et al. 2026) appeared there. The panel reviews against this target only.
2. *ICLR 2027 (field-general observation, non-binding).* It is the same community and a natural venue for analysis-style papers on diffusion generalisation (Kadkhodaie et al. 2024). Listed only as context for the maturity/tier judgement.
3. *TMLR (field-general observation, non-binding).* Its soundness-over-significance criterion and lack of page limits suit an appendix-heavy, carefully hedged empirical study (Gu et al. 2025 and Favero et al. 2026 appeared there). Listed only as context. The panel must not substitute it for the confirmed target.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: An experienced NeurIPS Area Chair for the "Probabilistic methods / Deep generative models" area of the main track. They have handled several cycles of papers on diffusion memorisation and generalisation, including closed-form/empirical-denoiser analyses and hybrid-sampler studies. They are familiar with the NeurIPS reviewing form (soundness, presentation, contribution), the checklist, and the dual-submission and concurrent-work policies.
**Review Focus**:
  1. Delta and significance at main-track level. Does the seen/unseen reference-set control, together with the finding that on the public model the early choice and the late landing are not specific to training images, add a contribution beyond prior work? The relevant prior work is the collapse time (Biroli et al. 2024), the hybrid samplers (Bertrand et al. 2025; Liu et al. 2026), the EDM model exchange (Dodson et al. 2026) and train/held-out gaps (Kaiser and Kollmann 2026). A related question is whether a largely null headline result on the public model carries a NeurIPS-level takeaway.
  2. Coherence and self-containedness within 9 pages. The reviewer checks whether the three contributions (control, "where memorisation acts", and an untested landing theorem) form one thesis, and whether a main-track reader can verify the main claims without Tables 13, 14 and 17 to 19 and Figure 8 in the appendix.
  3. Venue compliance and policy. This covers the overlap with the anonymous companion submission (Section 3 restates three results and Lemma B.3 is taken from it), checked against the NeurIPS dual-submission policy. It also covers the checklist answers (Q5 [No], Q8 [No], Q3 [Yes], Q16 [N/A] with LLM use disclosed), anonymity, and cited works dated after the likely NeurIPS 2026 submission window, which raise a concurrent-work question.
**Will particularly care about**: Whether a NeurIPS reader comes away with a transferable lesson ("swap readouts against training images alone do not show memorisation; use an unseen-reference control") rather than a narrow CIFAR-10 observation, and whether the abstract and title promise more than that lesson.
**Possible blind spots**: The reviewer will not check proofs or the statistical adequacy of individual intervals, and may underweight the theory appendix. Reviewers 1 and 2 cover these.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: An ML evaluation methodologist with a statistics background in experimental design and causal identification. They specialise in interventional analyses of trained networks (activation-patching and component-swap designs) and in resampling-based inference for generative-model evaluation metrics. They particularly focus on whether a control actually isolates the quantity it claims to isolate.
**Review Focus**:
  1. Identification by the seen/unseen control. What does the seen-minus-unseen difference isolate, and what confounds it? Candidate confounds:
     - Reference-set density and composition. For the public model, the seen set is a 1000-per-class subsample of 5000 training images and the unseen set is the CIFAR-10 test set.
     - Known near-duplicates between the CIFAR-10 test and training sets.
     - Net→exact "=L" largely reduces to the argmax of the exact posterior at the handed state (88.6% against 89.6%).
     - In exact→net, the hand-over distance was not recorded, so landing levels mix the hand-over with the late field.
  2. Design confounds and the level at which uncertainty is quantified. The subset models and the public model differ in training length (10 against 200 Mimg), augmentation and N. The 1000-image model is undertrained. There are one to two training seeds per configuration, one dataset, one deterministic 18-step sampler, 500 samples and two latent seeds. The bootstrap and Wilson intervals are over samples, not over training runs or subsets.
  3. Sensitivity and inferential status of the claims. The analysis depends on the copy criterion d1/d2 < 1/3 in pixel L2 and on the switch-placement convention (=L falls from 0.896 to 0.830). The half-landing level ranges from 0.148 to 1.132 across four criteria. The "same for seen and unseen" claims are not supported by equivalence testing or margins. Pre-stated readings are separated from post hoc ones: the stated readings did not hold as written, and the landing comparison was not pre-stated.
**Will particularly care about**: Whether "the public model behaves the same on both sets" is shown as equivalence within a stated margin or only as an absence of a detected difference, and whether the memorising/non-memorising contrast can be attributed to memorisation rather than to the training recipe.
**Possible blind spots**: The reviewer may not judge whether the theorem is correct or novel, or how the result sits in the diffusion-theory literature. They may treat every hedge as a weakness rather than as an appropriate statement of scope.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: A senior researcher in diffusion and flow-matching theory who works on the memorisation–generalisation transition. They have expertise in the empirical-optimal (closed-form) denoiser and velocity, statistical-physics analyses of speciation and collapse times, and the inductive biases of trained denoisers (geometry-adaptive bases, locality). They know the EDM parameterisation and the Heun sampler in detail.
**Review Focus**:
  1. Novelty against the closest literature. Is "chosen early, landed late" already established? The comparison set is:
     - collapse/speciation times (Biroli et al. 2024; Raya and Ambrogioni 2023; Li and Chen 2024)
     - navigation/refinement stages (Liu et al. 2026)
     - closed-form flow matching with switch times (Bertrand et al. 2025)
     - "two calm ends and the wild middle" (Dodson et al. 2026)
     - training-time memorisation scaling (Bonnaire et al. 2025; Favero et al. 2026)
     - inductive-bias accounts (Kadkhodaie et al. 2024; Kamb and Ganguli 2025; Niedoba et al. 2025)
     The reviewer also checks whether related work is missing and whether the positioning ("what we add is the combination") is accurate.
  2. Soundness and role of the theory. Theorem 4.1 is a relative-error vanishing-perturbation condition with a partial converse in (c) and sharpness in (d). The reviewer also examines:
     - Propositions C.1 and C.2 (trapping ball, Heun certificate).
     - Measurement in EDM coordinates (n = |x − a|) rather than the theorem's coordinates.
     - The parameterisation null: c_skip → 1 makes ϱ → 1 for any EDM network.
     - Whether a theorem the paper says it does not test earns main-text space at NeurIPS.
  3. Interpretation of the "generic" finding. The reviewer asks whether =L on the public model is already predicted by where the exact posterior concentrates on noised test images (Figure 8), that is, by nearest-neighbour geometry of CIFAR-10 in d = 3072 rather than by the network. They also ask whether class-conditional exact fields change the comparison with the unconditional theory.
**Will particularly care about**: Whether the empirical picture adds mechanistic understanding beyond known posterior-concentration geometry and prior hybrid-sampler results, and whether the theorem is stated and proved correctly with hypotheses that trained networks plausibly meet.
**Possible blind spots**: The reviewer may accept the experimental protocol and the sample-level statistics without probing the design confounds (Reviewer 1), and may not weigh the practical value for audits (Reviewer 3).

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: A machine-learning privacy and security researcher who specialises in training-data extraction and membership inference against diffusion models, and in empirical privacy auditing (including auditing differentially private training). They read memorisation papers from the auditor's and attacker's side: threat model, baselines, and whether a result changes audit practice.
**Review Focus**:
  1. Audit implications as stated in the broader-impact text. "Audits should compare against held-out images" is the paper's central practical message. Is it new, given that member/non-member comparison is the standard baseline in membership inference? Is the exact-field requirement realistic, given that only a training-set holder can evaluate it? Does the paper's recommended nearest-image-distance check add anything over existing extraction and replication detectors (Carlini et al. 2023; Somepalli et al. 2023; Wen et al. 2024)?
  2. Whether the measured memorisation matches what matters in practice. The copy criterion counts only pixel-space near-exact copies (d1/d2 < 1/3) and misses partial, structural or semantic replication (Kaiser and Kollmann 2026). The setting is tiny-image, class-conditional, deterministic, unguided CIFAR-10. The open question is whether the seen-minus-unseen gap would survive the move to latent text-to-image models with classifier-free guidance and stochastic samplers, where copying causes real harm.
  3. Whether the seen-minus-unseen gap is itself a membership signal. This covers its calibration and its comparison with reconstruction-based membership inference (Matsumoto et al. 2023; Duan et al. 2023; Kong et al. 2024). It also covers how adequate the dual-use statement is ("adds little to existing membership-inference attacks") and the checklist answer of [N/A] on safeguards.
**Will particularly care about**: Whether a practitioner who audits a deployed generative model for training-data copying would do anything differently after reading this paper, and whether the paper's privacy-relevant claims are scoped to the setting actually tested.
**Possible blind spots**: The reviewer may undervalue the scientific (non-audit) contribution to understanding generalisation, and will not engage with the ODE theory or proof details.

> The Devil's Advocate is the fixed fifth seat of the panel. It has no configuration card and is not dynamically configured by this report.

## Review Strategy Recommendations
- **Central claim to stress-test.** The key sentence is that the seen-minus-unseen difference "isolates what is specific to the training set". Every seat should test it from its own angle: identification (R1), geometry and literature (R2), audit practice (R3), and significance (Journal-Fit Reviewer). The headline public-model result is a null ("neither is training-specific"), so reviewers should look for evidence of equivalence rather than read similar point estimates as equivalence.
- **Gap between theory and experiments.** The theorem is explicitly untested by the experiments, and the paper also states that its error measure is "not a better detector". The panel should decide whether the theory strengthens the submission or dilutes it at the NeurIPS main-track bar, not merely whether it is correct.
- **Disclosed confounds.** The paper discloses the training-recipe confound (10 against 200 Mimg, no augmentation against non-leaking augmentation) and the undertrained 1000-image model. Reviewers should judge whether disclosure is enough for the claims as worded, especially "what is specific to the training set grows with memorisation".
- **Policy items for the Journal-Fit Reviewer.** These are the companion-submission overlap (shared Section 3 results and Lemma B.3), checklist answers marked [No] (Q5 code/weights, Q8 compute), and references dated after the likely NeurIPS 2026 submission window. They are handled as concurrent-work or compliance questions, and none of them is grounds to change the confirmed target.
- **Presentation.** The prose is dense and qualification-heavy, and key evidence sits in the appendix. Presentation concerns go on the clarity axis and should not be counted twice as soundness concerns.
- **Complementarity and tension.** R1 and R2 may disagree on whether =L is a statistical artefact (reference-set density and near-ties) or a substantive geometric fact (posterior concentration). R2 and R3 may disagree on whether "audits need held-out references" is novel (it is standard in membership inference) or novel in this specific form (exact-field swaps). The Journal-Fit Reviewer weighs significance against the careful but narrow scope. The synthesizer should keep these disagreements visible and not average them away.
- **Register.** The paper is at the pre-submission stage, so reviewers should use a standard (non-developmental) register and evaluate the recommendation strictly against the evidence.

## Quality Gates
- [x] All 6 analysis dimensions completed, none omitted
- [x] All 4 Reviewer Configuration Cards produced (the Devil's Advocate is a fixed fifth seat with no card)
- [x] The review focuses of the 4 reviewers do not overlap (venue fit and policy / identification and statistics / literature and theory / privacy-audit practice)
- [x] Reviewer 3's angle comes from a different discipline (ML privacy and security auditing), not just a broader version of R1 or R2
- [x] The target venue is reproduced exactly as confirmed by the author (NeurIPS 2026, main track). Alternatives are marked non-binding.
- [x] Identity descriptions are specific (named subfields, methods and the comparison literature)
- [x] No instruction-like manuscript text was found that is aimed at the panel
- [x] No criteria binding is emitted (no Target Criteria Brief was supplied)
