# Field Analysis Report (Phase 0)

Manuscript reviewed: `paper_theory/main_conf.tex`, read from its build `submit/pdf/A_icml_conf.pdf` (87 pages, ICML 2027 style, anonymous). Mode: `full`. Review language: English.

## Paper Basic Information
- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Abstract length**: about 280 words
- **Full text length**: about 6,600 words of main text (Sections 1–9, pp. 1–8) plus the Impact, AI use and Reproducibility statements; about 69,000 words with appendices A–F (pp. 14–87)
- **Number of references**: 79

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Machine learning theory: generative modelling (conditional flow matching and diffusion) |
| Secondary Disciplines | Nonlinear dynamical systems and ODE asymptotics (blow-up, invariant manifolds); privacy and data replication in generative models; nonparametric statistics (Nadaraya–Watson kernel regression) |
| Research Paradigm | Theoretical/conceptual analysis (mathematical theorems with proofs), supported by quantitative numerical evidence |
| Methodology Type | Mathematical proof; numerical computation, partly interval-certified; small learned-model experiments (MLPs in d ≤ 2, one U-Net on CIFAR-10) |
| Target Journal Tier | ICML 2027 (International Conference on Machine Learning), track: main track, article type: none given. Author-confirmed on 2026-12-13. No #683 ReviewTargetContext or Target Criteria Brief was supplied, so the criteria binding is `criteria_binding_unavailable` |
| Paper Maturity | Pre-submission. The structure is complete, every main-text result points to an appendix proof, the limitations are explicit, and the repository holds several earlier review rounds of this paper |

## Target Journal
Venue: ICML 2027. Track: main track. Article type: none given. (Author-confirmed in the reply accepting the cards.) Criteria binding: `criteria_binding_unavailable` (no Target Criteria Brief supplied; the panel judges venue fit from the venue's general standards only and makes no criterion-level venue-alignment claim).

## Coverage

| Part | Status |
|------|--------|
| Abstract, Sections 1–9 (main text, pp. 1–8) | read (extracted text; pp. 2 and 6 also checked as rendered pages) |
| Impact Statement, AI Use Statement, Reproducibility statement | read |
| Table 1 (regimes), Table 2 (learned blends) | read (text layer) |
| Figure 1 (incl. CIFAR-10 thumbnails), Figure 2, Figure 5 | read (rendered pages) |
| Figures 3, 4, 6, 7, 8 | read (text layer: labels and captions only; graphics not inspected) |
| Figure 9 (CIFAR-10 pairs, raster images) | not read (caption only) |
| Appendix A (A.1–A.4: discussion, known results, Tables 3–7) | read |
| Appendices B–E (proofs, pp. 26–~73) | not read line by line: statements of every theorem, proposition, lemma and corollary read; proof steps not read |
| Appendix F.1 (label noise in trained networks; Tables 9–11, Figure 7) | read |
| Appendix F.2 (interventions; Tables 12–19, Algorithms 1–2, Prop. F.3) | read in part: the protocol text up to the guided-label-averaging paragraph; the rest captions only |
| Supplementary material (`submit/supp_A.zip`: code, extended version with Props F.4, F.10–F.12 that the floating-point checks of App. F.2 rely on) | not read: not part of the supplied manuscript |

Notes on the parts not read:
- **Appendices B–E and F.2** are readable. Phase 0 read only their statements. In Phase 2 every reviewer receives the full text, and Reviewer 1 is assigned the proofs.
- **Figure 9** is readable as a page image. It is left to the reviewers.
- **Supplementary material**: the Reproducibility statement says that the trapping test and the post-handoff envelope behind the floating-point checks of App. F.2 are proved only in the extended version, which is in the supplementary material [Reproducibility statement, p. 15]. If you want those parts reviewed, supply or name the extended-version PDF (for example `submit/pdf/A_icml.pdf`). Otherwise the panel treats them as outside the manuscript.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior Area Chair for ICML 2027 (main track), a researcher in the theory of generative models who works on the mathematical analysis of diffusion and flow-based samplers and judges theory papers by whether their results change what the ICML readership can claim.
**Review Focus**:
  1. Check whether the contributions listed as new (arbitrary mixing measures, bounded-variation schedules, the three-field sign rule, the exact threshold wc, the spectral criterion) are separated clearly enough from what follows from Jiang & Ma (2026) and Liu & Zuazua (2026) [§1 Contributions item 3; App. C.1; Table 8].
  2. Check whether the paper motivates its main regime, positive priors from label noise on identifying labels, given that the authors say they know of no deployed pipeline that averages, guides or composes such labels [§1, p. 2; Table 1].
  3. Check whether the 8-page main text can be followed by an ICML reader, given that Theorems 5.1 and 5.2 are stated in full only in the appendix and many claims point to appendix results [§4–5; App. A.3].
  4. Check whether the abstract, the Contributions list and the Conclusion state the scope (exact field, limit t → 1, deterministic flow) as the body does [Abstract; §1; §9].
**Will particularly care about**: Whether the significance of the results for practitioners and for memorisation theory is argued rather than asserted, given that learned networks do not reproduce the blends without an oracle input [§7; Table 2].
**Possible blind spots**: May not verify proof details or numerical protocols; may weigh presentation density more than mathematical correctness.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Applied mathematician in nonautonomous ODEs and singular perturbation theory, specialising in blow-up analysis, invariant-manifold (Lyapunov–Perron) constructions and measure-theoretic statements about basins of attraction; reviews a theory paper by checking its proofs.
**Review Focus**:
  1. Check the two-step template, Lemma C.2 (finite kinetic energy implies convergence) and Lemma C.3 (volume expansion makes off-support basins null), and that each intervention result verifies their hypotheses as Table 5 claims [§5 template; App. C.3; Table 5].
  2. Check Theorem 5.4: the reduction to the profile equation in fast time, the Lyapunov–Perron graph, the face condition and Remark C.7 on how restrictive it is [§5.4; App. C.7].
  3. Check the critical case w = wc: Theorem C.13, Theorem C.14 and Corollary C.15, including the cone estimate and the claim "in every training set and dimension" [§5.5; App. C.9].
  4. Check Theorem 5.2(c) (bounded-variation schedules, Lemma C.4) and Theorem 5.3 (barrier arguments for (a) and (b), persistence (c)) [§5.2–5.3; App. C.5–C.6].
  5. Check whether the interval-arithmetic certificate of Proposition F.3 and the stopping rules of Algorithm 1 support the numbers they are cited for [App. F.2; Table 7; Table 17].
**Will particularly care about**: Whether "every trajectory", "Lebesgue-null" and "positive probability" are proved under exactly the hypotheses stated, especially at non-hyperbolic profiles and degenerate faces.
**Possible blind spots**: May not judge the relevance of the regime to practice, the positioning in the generative-model literature, or the privacy claims.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Researcher in the theory and practice of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical optimum and on classifier-free guidance and compositional generation; trains such models and designs controlled experiments on them.
**Review Focus**:
  1. Check the positioning against the closest prior results on the exact empirical field and on guidance (Wan et al. 2025; Liu & Zuazua 2025, 2026; Jiang & Ma 2026; Azangulov et al. 2026; Biroli et al. 2024; Bertrand et al. 2025), and whether any closely related work is missing [§2; App. A.2; App. C.1].
  2. Check whether Table 1 places classifier-free guidance as trained in practice (condition dropout, shared class or text labels) correctly among the three regimes, and whether the text says which results apply to it [Table 1; §1; §5.5; App. B.3].
  3. Check whether the composition literature (Liu et al. 2022; Du et al. 2023; Bradley et al. 2025; Skreta et al. 2025) is represented correctly, including the claim that the blends belong to the score-sum conjunction and not to the product of experts [§2; §5.5; App. A.2].
  4. Check the design of the learned-field experiments: architectures, the oracle input asinh(tx/ε²) centred at a known tie, the number of seeds, dimension d ≤ 2, and whether the reported spreads support the statements in §7 [§7; Table 2; App. A.4; App. F.2; Tables 18–19].
**Will particularly care about**: Whether the gap between the exact field and trained networks, which the paper reports itself, limits what the results say about memorisation in practice.
**Possible blind spots**: May not check the proofs line by line; may not weigh the privacy framing.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Researcher in privacy and security of machine learning, specialising in training-data extraction, membership inference and copy detection for image generative models, with a working knowledge of differential privacy.
**Review Focus**:
  1. Check the privacy readings drawn from the exact field: p_i^(h)(y) as the true-positive rate of a one-query membership test, the effective number of records n_eff, and reconstruction of a record from a midpoint [App. A.1; Impact Statement].
  2. Check whether the replication criteria are applied consistently: the copy share, the ratio criterion of Carlini et al. (2023), the memorisation test of Yoon et al. (2023), and the SSCD cosine thresholds and their calibration on held-out images [§7; App. A.1; App. F.1].
  3. Check the CIFAR-10 off-support analysis, the non-member controls and the near-duplicate composition runs, and whether the conclusions drawn from them stay within what they measure [§7; App. F.1; Table 9; App. F.2].
  4. Check who the manuscript assumes benefits from or bears the cost of its results (people whose records are in the training set, data holders, model deployers, adversaries), and whether the Impact Statement treats each of them where it discusses exposure and dual use [Impact Statement; App. A.1].
**Will particularly care about**: Whether statements about the regression target are kept apart from statements about deployed samplers wherever privacy or replication is discussed.
**Possible blind spots**: May not verify the dynamical-systems proofs or the literature on flow-matching convergence.

## Stakeholder Coverage

Seat: Card #4 (Peer Reviewer 3), Review Focus item 4
Check: Who the manuscript assumes benefits from or bears the cost of its results (people whose records are in the training set, data holders, model deployers, adversaries), and whether the Impact Statement and App. A.1 treat each of them where they discuss exposure and dual use [Impact Statement; App. A.1].
Competence basis: Expertise in training-data extraction, membership inference and the privacy interests of the people whose data trains generative models.

## Review Strategy Recommendations
- The paper is theory first: correctness of the appendix proofs (about 45 pages) carries the most weight, and Reviewer 1 is the only seat assigned to check them. The synthesizer should not read silence from the other seats on proofs as confirmation.
- The paper is cross-disciplinary (ML theory, dynamical systems, privacy). Disciplinary coverage: Reviewer 1 covers dynamical systems [App. B–C], Reviewer 2 the generative-model literature and experiments [§2, §7, App. A.2, F.2], and Reviewer 3 privacy and replication [Impact Statement, App. A.1, F.1].
- Expected tension: the Journal-Fit Reviewer and Reviewer 2 may weigh the limited practical reach (an exact field, a regime with no deployed instance, learned networks that miss the blends) against Reviewer 1's assessment of mathematical depth. The synthesizer should keep significance and correctness apart.
- The repository holds several earlier panel reviews of this paper (`docs/review/paperA_panel_*`). They are not given to this panel, so that its findings are not anchored on them.
- The manuscript contains no text addressed to reviewers or to the panel.

## Confirmation
Accepted by the author on 2026-12-13 in the reply "accept, target ICML 2027 main track". Card #1 was updated to the confirmed target in that same reply; no other card changed. Supplementary material not added.
