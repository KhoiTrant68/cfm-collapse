# Field Analysis Report (Phase 0)

Manuscript reviewed: `paper_theory/main_conf.tex`, read from its build `submit/pdf/A_icml_conf.pdf` (67 pages, ICML 2027 style, anonymous, with line numbers). The build is from the working tree of `main` (HEAD 18524d2 plus uncommitted edits to `paper_theory/main_conf.tex`; the PDF is dated 2026-12-21 04:47:40 UTC, after the last change to `main_conf.tex` at 04:47:22). Mode: `full`. Review language: English.

## Paper Basic Information
- **Title**: Which Interventions Leave the Training Set? Guidance and Composition in Exact Conditional Flow Matching
- **Pages**: 67.
  - Main text (Sections 1–6): pp. 1–8.
  - AI Use Statement and Impact Statement: p. 9.
  - References: pp. 9–12.
  - Appendix: pp. 13–67. It opens with "Organization of the appendix" and a contents list (p. 13). Appendix A starts at the foot of p. 13. Table 3 (notation, p. 14), the unnumbered Reproducibility statement (pp. 14–15) and Table 4 (proof roadmap, p. 15) come before A.1 (pp. 16–19).
  - App. B "Proofs for Section 4.1" (pp. 19–29); App. C "Proofs for Section 4.2" (pp. 29–63, C.1–C.9); App. D "Proof for Section 4.3" (pp. 63–66); App. E "Endpoint noise" (pp. 66–67).
  - Figure 4 (p. 20) belongs to A.1 but is placed on the first page of App. B.
- **Section map of the main text**:
  - §1 Introduction (pp. 1–2), with "Contributions" and "What the answer changes" on p. 2.
  - §2 Related work (p. 3), in three paragraphs: "Memorisation and other routes off the training set", "Convergence of the flow", "Guidance and composition".
  - §3 Setup and notation (pp. 3–4).
  - §4 Exact fields under interventions (pp. 4–8):
    - 4.1 The exact reference (p. 4);
    - 4.2 Interventions on exact fields: 4.2.1 (pp. 4–5), 4.2.2 (p. 5), 4.2.3 with Theorem 4.3 (p. 5), 4.2.4 with Theorem 4.4 (pp. 5–6), 4.2.5 with Proposition 4.5, Corollary 4.6 and Proposition 4.7 (pp. 6–8);
    - 4.3 What a learned field needs to reach a blend (p. 8).
  - §5 Experiments (p. 8; 5.1 Exact fields, 5.2 Learned fields).
  - §6 Limitations and conclusion (p. 8).
- **Numbered results**:
  - Main text: Theorems 4.1–4.4, Proposition 4.5, Corollary 4.6, Proposition 4.7. Theorems 4.1 and 4.2 are stated in full only in App. A.1 (pp. 17–18); §4.2.1–4.2.2 give their conclusions (pp. 4–5).
  - Appendix: Fact A.1, Theorem A.2, Example A.3; Lemmas B.1–B.3, Proposition B.4, Theorem B.5, Remark B.6, Theorem B.7; Lemmas C.1–C.4, Proposition C.5, Remarks C.6–C.7, Proposition C.8 (the full form of Proposition 4.7), Lemmas C.9–C.12, Theorems C.13–C.14; Proposition D.1; Proposition E.1.
  - Figures 1–4 and Tables 1–7. The build has no algorithm environment.
- **Abstract length**: 205 words (text layer).
- **Full text length**: all counts are on the text layer with the line numbers removed, and mathematical symbols count as words.
  - Main text (pp. 1–8): about 7,000 words, figure and table text included; about 5,800 without figure and table contents and captions.
  - AI Use and Impact statements: about 900 words.
  - References: about 1,600 words.
  - Appendix (pp. 13–67): about 38,900 words.
  - All 67 pages: about 48,400 words.
- **Number of references**: 57 (counted entry by entry, pp. 9–12).

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Machine learning theory: generative modelling (conditional flow matching and diffusion), specifically the exact (empirical-optimum) field under guidance and composition |
| Secondary Disciplines | Nonlinear dynamical systems and ODE asymptotics (blow-up, Lyapunov–Perron invariant manifolds, measure of basins); privacy and data replication in generative models; nonparametric statistics (Nadaraya–Watson kernel regression) |
| Research Paradigm | Theoretical/conceptual analysis (theorems with proofs), with quantitative numerical evidence that the manuscript calls "finite-time evaluations, not proofs" (§5, p. 8) |
| Methodology Type | Mathematical proof. Numerical computation of the exact flow (stiff integration with stopping rules taken from the proofs; interval-certified sink balls; exact-flow fractions on CIFAR-10 pairs, d = 3072). Small learned-model experiments: two MLP types in d ≤ 2 with three to five seeds, and one U-Net on CIFAR-10 trained with label noise (§5, p. 8). The protocols are in the supplementary extended version, which is not part of the manuscript (Coverage). |
| Target Journal Tier | ICML 2027 (International Conference on Machine Learning), track: main track, article type: none given. Carried from the author's confirmations of the 2026-12-13 and 2026-12-18 rounds; to be reconfirmed. No #683 ReviewTargetContext or Target Criteria Brief was supplied, so the criteria binding is `criteria_binding_unavailable`. |
| Paper Maturity | Pre-submission. The structure is complete. Table 4 maps the results to their proofs, and the limitations are explicit (§6, p. 8). Code and stored results are documented in the Reproducibility statement (pp. 14–15). The appendix was recently cut to the proofs, and many experimental statements now point to the supplement (Coverage). |

## Target Journal
- Venue: ICML 2027.
- Track: main track.
- Article type: none given.
- Source: carried from the author's confirmations of the 2026-12-13 and 2026-12-18 rounds; to be reconfirmed with these cards.
- Criteria binding: `criteria_binding_unavailable`. No Target Criteria Brief was supplied, so the panel judges venue fit only from the venue's general standards and makes no criterion-level claim about venue alignment.

## Coverage

| Part | Status |
|------|--------|
| Title and abstract (p. 1) | read in full |
| §1 Introduction (pp. 1–2) | read in full, in the text layer and as a rendered page (p. 2) |
| §2 Related work, §3 Setup and notation (pp. 3–4) | read in full (p. 3 also rendered) |
| §4 (pp. 4–8), §5 and §6 (p. 8) | read in full in the text layer; pp. 6–8 also rendered |
| Figure 1 (p. 2), including the raster endpoint maps of panels (a)–(c) and the three CIFAR-10 thumbnails of panel (d) | read (rendered page) |
| Figure 2 (p. 6), including the new panel (c) with twelve 32×32 CIFAR-10 images | read (rendered page) |
| Table 1 (p. 3), Table 2 (p. 7) | read (rendered pages) |
| AI Use Statement, Impact Statement (p. 9) | read in full (text layer) |
| References (pp. 9–12) | the 57 entries were counted; individual entries were not checked |
| Organization of the appendix and contents (p. 13); Table 3 (p. 14); Reproducibility statement (pp. 14–15); Table 4 (p. 15) | read in full (text layer) |
| App. A.1 (pp. 16–19) with Table 5 (p. 17), Figure 3 (p. 18), Table 6 (p. 19), Figure 4 (p. 20) | read in full. Figure 4 was read as a rendered page (including the raster heat map of panel (b)). Figure 3 was read in the text layer only (labels and caption). Tables 5 and 6 were read in the text layer. |
| App. B (pp. 19–29) | Lemma B.1 with its proof and Lemma B.2 (statement opening) read. The openings of Proposition B.4, Theorem B.5, Remark B.6 and Theorem B.7 were read, as was the worked example after Theorem B.7 (p. 27). Other proof steps were not read. |
| App. C.1 (pp. 29–30) with Table 7 (p. 31) | read in full |
| App. C.2–C.9 (pp. 31–63) | Read: the statements of Lemmas C.1 (opening), C.2, C.3 and C.4 and of Proposition C.5 (opening), the openings of Remarks C.6 and C.7, the "Scope of Theorem 4.4" paragraph (p. 50), the opening of Proposition C.8 and its Table S15 sentence (pp. 59–60), Theorems C.13 and C.14 with the proof of C.14, and Corollary 4.6 as restated with its proof and the paragraph after it (p. 63). The restatements of Theorems 4.1–4.4 and Proposition 4.5 were located (pp. 34, 39, 44, 50, 57); their statements were read in the main text and in App. A.1. Lemmas C.9–C.12 (pp. 60–61) were located, not read. Other proof steps were not read. |
| App. D (pp. 63–66) | Proposition D.1 statement read; proof not read |
| App. E (pp. 66–67) | introduction and Proposition E.1 read; proof not read |
| Algorithms | none in this build |
| Supplementary material: extended version (`submit/pdf/A_icml.pdf`, 97 pages) | not read; not supplied as part of the reviewed manuscript. It was searched only to name the target of each S-pointer (list below). |
| Supplementary code archive (`submit/supp_A.zip`) | not read (not opened); not supplied as part of the reviewed manuscript |
| `paper_theory/main_conf.tex` | not opened; every anchor was found in the PDF text |

Notes on the parts not read:
- **Appendices B–E (proof steps)** are readable. Phase 0 read their statements only, as listed. In Phase 2 every reviewer receives the full text, and Reviewer 1 is assigned the proofs.
- **Figure 3** (p. 18) is readable as a rendered page; it is left to the reviewers.
- **Supplementary extended version, not supplied.** The appendix of this build was cut to the proofs. The extended version holds the full related work (SA.2), the full experiments (SA.4) and the numerical protocols (SF, SF.1, SF.2), and the manuscript refers to it by numbers with the prefix S (p. 2, Figure 1 caption; p. 13).
  - Unless the author adds it at confirmation, the panel treats it as outside the manuscript. No card says what it contains.
  - The cards name S-items only as material to check if the extended version is supplied, and otherwise ask what the manuscript itself states.
  - **Question to the author:** should `submit/pdf/A_icml.pdf` be added to the reviewed manuscript (Confirmation, question (b))?
- **Supplementary code archive, not supplied.** The Reproducibility statement (pp. 14–15) and Apps. B.3 (p. 27) and C.6 (p. 49) name scripts in it. It has not been opened. **Question to the author:** should the panel receive it (see question (b))?

Manuscript statements that depend on the supplementary material. Each S-pointer is listed with its page, the manuscript statement it supports, and the subject or heading of the extended-version item. The extended version's numbering note says: "Every other number cited in the submitted paper names the same item here." The items:

Main text (pp. 2–9):
1. p. 2, Figure 1 caption, panel (d): a CIFAR-10 pair and its midpoint at B = 1, "(Appendix SF.2; the prefix S marks numbers of the extended version in the supplement)". Points to SF.2 "Interventions".
2. p. 2, Contributions item 3: "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)". Points to SF.2.
3. p. 2, "What the answer changes": a reduction of the copy share in a trained sampler, "measured at a threshold (Table S9)". Points to Table S9, "Replication and leakage terms".
4. p. 2, same paragraph: the fit, the finite cutoff or the discretisation, "which we separate only for our own networks (Section 5; Appendix SF.2)". Points to SF.2.
5. p. 3, §2 "Guidance and composition": "our blends come from the score-sum conjunction, not its product, whose exact field ends on an atom, at the ties the AND operator seeks (Appendix SA.2)". Points to SA.2 "Extended related work".
6. p. 6, Figure 2 caption, panel (b): "exact-flow computations (Table S18) collapse on that law". Points to Table S18, the midpoint probability of the guided label average of Theorem 4.3.
7. p. 6, Figure 2 caption, panel (c): "Four of the eight CIFAR-10 pairs of Appendix SF.2". Points to SF.2 and its Figure S11 on eight selected CIFAR-10 pairs.
8. p. 7, Table 2 caption: mean ± population s.d. over five seeds "(Tables S20, S21; s.e. ≤ 0.011)". Points to Table S20, midpoint occupancy of learned guided label averages, and Table S21, "Table 2 per seed".
9. p. 8, §4.2.5 after Proposition 4.7: "At B(ppos) = 2, B(pneg) = ¼, Is is (3.41, 6.06) at s = 0.91 (Table S15)" (the fraction is typeset as ¼). Points to Table S15, the negative scales with a sink profile for the unconditional-base recipe.
10. p. 8, §5: "where they can fail they agree with the theorems (Appendices SA.4 and SF)". Points to SA.4 "Experiments" and SF "Numerical protocols".
11. p. 8, §5: "Table S23 lists the factors we varied and their effect". Points to Table S23, "Sensitivity of the experimental conclusions".
12. p. 8, §5.1: "In every sink row of the spectral configurations (appendix Table S7) interval arithmetic certifies Γ(0) ≺ 0 and a positive basin probability". Points to Table S7, the spectral-configuration table by profile type (in SA.4).
13. p. 8, §5.1: "At 2wc the exact field also gives the midpoint a positive fraction on twenty CIFAR-10 pairs (d = 3072, B = 1; Appendix SF.2), an uncertified illustration". Points to SF.2.
14. p. 8, §5.2: velocity MLPs at B = 3 "put 0.048 of their sources at the midpoint at w = 0 ... (Table S20, Appendix SF.2)". Points to Table S20 and SF.2.
15. p. 8, §5.2: data predictors with the oracle input "end within 0.029 of the exact fraction ... but not at B = 3 (Table S21)". Points to Table S21.
16. p. 8, §5.2: CIFAR-10 samples that fail the ratio test "most still copy one image under self-supervised copy detection ... and the criterion of Carlini et al. (2023, Section 5.1) (Table S9)". Points to Table S9.
17. p. 8, §6 Limitations: "at a positive cutoff some mass lies near a tie (Appendix SF.2)". Points to SF.2 and its finite-cutoff table, Table S16.
18. p. 8, §6 Limitations: "Outside one dimension the numerics are proxies, except the interval-certified sink balls of Appendix SF.2". Points to SF.2 and Proposition SF.5, "Certified lower bound on the basin probability".
19. p. 9, Impact Statement: "midpoints along an odd cycle of pairs give every record on it to an adversary who holds none (Appendix SA.1)". Points to SA.1, the material moved from the introduction.

Appendix (pp. 13–60):

20. p. 13, Organization of the appendix: the extended version "contains all of it, with a concordance for the few numbers that differ, together with the numerical protocols, the full related work and the full experiments". Also: "The numerical protocols are Appendix SF, including the label-noise comparison with trained networks (Appendix SF.1), a certified sink test for the spectral configurations (Appendix SF.2) and a bound after the two-atom handoff on CIFAR-10 (Appendix SF.2)". Points to SF "Numerical protocols", SF.1 "Label noise in trained networks" and SF.2 "Interventions".
21. p. 14, Reproducibility statement: "All numbers are produced by code in the supplementary material (anonymised for review)". Points to the code archive.
22. p. 14: "the intervention stress tests and Figure S10". Points to Figure S10, "Intervention diagnostics".
23. p. 14: "the learned composition and Figure S8". Points to Figure S8, on learned guided label averages (in SA.4).
24. p. 14: "the CIFAR-10 pairs and Figure S11". Points to Figure S11, on eight selected CIFAR-10 pairs.
25. p. 15: "the label-noise comparisons of Tables S11 and S12 and Figure S9". Points to Table S11 (label noise on the linear-Gaussian problem), Table S12 (label noise on CIFAR-10, 48 conditions) and Figure S9 (label-noise networks against the reference tr Cov_h).
26. p. 15: "table2_per_seed.py, finite_cutoff_midpoint.py and negative_prompt_region.py give Tables S21, S16 and S15". Points to those three tables (see items 8, 17, 9).
27. p. 15: a rebuilt script "for the targets of the CIFAR-10 ratio-test failures in Table S10". Points to Table S10, on the CIFAR-10 ratio-test failures of networks trained with label noise.
28. p. 15: rebuilt scripts "for the d = 8 and d = 32 grid of the supplementary material". Points to Table S22, the learned grid in d = 8 and d = 32.
29. p. 15, Table 4 (proof roadmap): the row "Prop. SF.5 (certified sinks)", proved in "SF.2" with "Lemma SF.3". Points to Proposition SF.5, "Certified lower bound on the basin probability", and Lemma SF.3, "Lipschitz bound for Γ".
30. p. 15, Reproducibility statement: "Every theorem, proposition, lemma, corollary and example of this paper is proved in full in its appendices, including the per-source trapping test (Proposition SF.4) and the post-handoff envelope and retention rule (Proposition SF.10, Corollary SF.11, Proposition SF.12) behind the floating-point checks of Appendix SF.2". Points to Proposition SF.4 "A-posteriori trapping ball", Proposition SF.10 "Post-handoff comparison", Corollary SF.11 "Robust classification" and Proposition SF.12 "Single-atom retention".
31. p. 27, App. B.3: "paperA_hard_conjunction_check.py (supplementary material) integrates both examples from 81 sources". Points to the code archive.
32. p. 49, App. C.6, after the proof of Remark C.6: "the positive control of Appendix SF.2 (r = 1)". This is followed by a check script, two_atom_reduction_check.py. Points to SF.2 and the code archive.
33. p. 50, App. C.7, "Scope of Theorem 4.4": "a profile can be a saddle with negative trace, which (S2) alone cannot exclude (appendix Table S7)". Points to Table S7.
34. p. 60, App. C.8: "0.525, 0.591 and 0.505 for the three pairs of Table S15; this matches its first row". Points to Table S15.

Some statements have no S-pointer, but the computation behind them was not found in this build by Phase 0's text search [unverified]:
- the median one-query return probabilities "0.93 at h = 4 and 0.15 at h = 6 over our 48 conditions" (Impact Statement, p. 9);
- the fixed-step RK4 "positive control" (Impact Statement, p. 9);
- "In the linear-Gaussian experiment" (App. A.1, p. 16);
- "Section 5 compares tr Covh with the variance generated by networks trained with label noise" (p. 16);
- "Section 5 finds that the two give different atom assignments" (p. 18);
- "Section 5 checks the classification numerically" (p. 19);
- "this covers every configuration of Section 5" (Remark C.7, p. 57).

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior Area Chair for ICML 2027 (main track), a researcher in the theory of generative models who works on the mathematical analysis of diffusion and flow-based samplers and judges theory papers by whether their results change what the ICML readership can claim.
**Review Focus**:
  1. Check whether the contributions listed as new are separated clearly enough from what the manuscript says follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) [§1 Contributions items 1–3, p. 2; §2 "Convergence of the flow", p. 3; App. C.1, pp. 29–30; Table 7, p. 31]. The listed contributions are the sign rule, the threshold wc, the spectral test, and in item 3, "positive mixtures, not fields of a mixed prior, and nonnegative schedules of bounded variation with jumps or slow approach".
  2. Check whether the paper motivates its main regime: positive priors from Gaussian noise on identifying labels, as in its CIFAR-10 inpainting. The authors write "We know of no deployed pipeline that then averages, guides or composes such labels across records" and that the blends need priors "which no known pipeline uses" [§1, p. 1; §6 Conclusion, p. 8; Table 1, p. 3].
  3. Check whether the 8-page main text can be followed by an ICML reader [§4.2.1–4.2.2, pp. 4–5; App. A.1, pp. 17–18]. Theorems 4.1 and 4.2 are stated in full only in App. A.1, and the main text gives their conclusions. Also check whether internal pointers resolve in this build:
     - the result labels printed inside Figure 4(a), "Thm 5.1(d)", "Thm 5.1(e)", "Thm 5.2(a), (c)", "Prop 5.5(b)" and "Thm 5.3(b)" [Fig. 4(a), p. 20];
     - the appendix sentences that refer to Section 5 for material, against what §5 contains [App. A.1, pp. 16, 18, 19; Remark C.7, p. 57; §5, p. 8].
  4. Check whether the title, the abstract, the Contributions list and the Conclusion state the scope as the body does: exact field, deterministic flow, limit t → 1 at fixed h, positive priors versus hard conditioning [title and Abstract, p. 1; §1 Contributions, p. 2; §6, p. 8]. Check in particular:
     - whether the title's question "Which Interventions Leave the Training Set?" is answered for the class of interventions the abstract delimits;
     - whether the abstract's "prove that" covers every clause it governs.
  5. Check whether the main-text claims that are supported only by pointers into the supplementary extended version can be assessed from the manuscript itself [S-pointers on pp. 2, 3, 6, 7, 8, 9; Coverage list, items 1–19]. If the author adds the extended version, the check becomes whether the main text states enough of each such claim.
**Will particularly care about**: Whether the significance of the results for practitioners and for memorisation theory is argued rather than asserted [§1 "What the answer changes", p. 2; §5.2, p. 8; Table 2, p. 7]. The manuscript itself states that learned guided label averages "reproduce it in more than one seed only with the input asinh(tx/ε2) centred at the tie, and even then not in every seed".
**Possible blind spots**: May not verify proof details or numerical protocols; may weigh presentation density more than mathematical correctness.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Applied mathematician in nonautonomous ODEs and singular perturbation theory, specialising in blow-up analysis, invariant-manifold (Lyapunov–Perron) constructions and measure-theoretic statements about basins of attraction; reviews a theory paper by checking its proofs.
**Review Focus**:
  1. Check the two-step template: Lemma C.2 (finite kinetic energy implies convergence) and Lemma C.3 (volume expansion makes off-support basins null) [template box "Notation and template", p. 4; App. C.3, pp. 33–34; Table 5, p. 17; Table 4, p. 15]. Check how each intervention result verifies (S1) and (S2) as Table 5 states, including where (S2) fails (Theorem 4.3) or is replaced by the eigenvalue signs (Theorem 4.4).
  2. Check Theorem 4.4: the reduction to the profile equation in fast time, the Lyapunov–Perron graph, the face condition of part (c), and Remark C.7 on how restrictive its hypotheses are [§4.2.4, pp. 5–6; App. C.7, pp. 49–57; Remark C.7, p. 57].
  3. Check the critical case w = wc: Theorem C.13, Theorem C.14 and Corollary 4.6, including the cone estimate and the claim "in any finite training set and dimension" [§4.2.5, p. 7; App. C.9, pp. 60–63].
  4. Check Theorem 4.2(c) (bounded-variation schedules, through Lemma C.4) and Theorem 4.3 (the barrier arguments for (a) and (b), and the persistence statement (c)) [§4.2.2–4.2.3, p. 5; Lemma C.4, p. 38; App. C.5, pp. 38–44; App. C.6, pp. 44–49].
  5. Check whether the manuscript's completeness claims hold for this build:
     - "This appendix contains the proofs of every result stated in the main text" [Organization of the appendix, p. 13];
     - "Every theorem, proposition, lemma, corollary and example of this paper is proved in full in its appendices", which names Propositions SF.4, SF.10, SF.12 and Corollary SF.11 [Reproducibility statement, p. 15];
     - the roadmap row "Prop. SF.5 (certified sinks)" [Table 4, p. 15].

     Also check whether the numerical statements that the manuscript ties to proofs or certificates are supported by what it states [§5.1, p. 8; §6, p. 8]: "stopping rules taken from the proofs", "interval arithmetic certifies Γ(0) ≺ 0 and a positive basin probability", "the interval-certified sink balls". The proofs of Lemma SF.3 and Propositions SF.4, SF.5, SF.10–SF.12 are checked only if the author adds the extended version.
  6. Check Proposition 4.5 and Proposition 4.7 [§4.2.5, pp. 7–8; App. C.8, pp. 57–60; Table 6, p. 19]:
     - the reduction to Theorem 4.4(c) on the line through the two atoms;
     - the identity F′ = 1 − Σ c_k m_k² with the quadratic at the extreme means;
     - the three-value case (b);
     - the conjunction threshold in (c);
     - the full form, Proposition C.8, with its bounded interval of negative scales and "at most two" degenerate scales.

     Also check whether the manuscript's "Proposition 4.5 is necessary only" [§6, p. 8] is reflected where the sign rule is stated as a contribution [§1 Contributions item 1, p. 2].
**Will particularly care about**: Whether "every trajectory", "Lebesgue-null" and "positive probability" are proved under exactly the hypotheses stated, especially at non-hyperbolic profiles and degenerate faces [§6 Limitations, p. 8; Remark C.7, p. 57].
**Possible blind spots**: May not judge the relevance of the regime to practice, the positioning in the generative-model literature, or the privacy claims.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Researcher in the theory and practice of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical optimum and on classifier-free guidance and compositional generation; trains such models and designs controlled experiments on them.
**Review Focus**:
  1. Check the positioning against the closest prior results on the exact empirical field and on guidance [§2, p. 3; App. C.1, pp. 29–30; Table 7, p. 31; References, pp. 9–12]. These are Wan et al. 2025; Liu & Zuazua 2025, 2026; Jiang & Ma 2026; Azangulov et al. 2026; Cao et al. 2026; Biroli et al. 2024; Bertrand et al. 2025. Check also:
     - whether the comparative statements of the rewritten §2 represent the cited works correctly: "Each replaces the exact field; we keep it and change only how fields are combined"; Cao et al.'s supports, "which excludes finite data"; and "Under positive priors we identify the limits for probability mixtures and bounded nonnegative schedules of bounded variation";
     - whether closely related work is missing from the 57-entry reference list.
  2. Check whether Table 1 places classifier-free guidance as trained in practice correctly among the three regimes, and whether the text says which results apply to it [Table 1, p. 3; §1, pp. 1–2; §4.2.5, p. 6; App. B.3, pp. 24–27; App. C.1, p. 29; Impact Statement, p. 9]. Here practice means condition dropout on shared class or text labels.
  3. Check whether the composition and negative-prompt literature is represented correctly [§2, p. 3; §4.2.5, p. 6; Table 6 and its caption, p. 19; Impact Statement, p. 9]:
     - composition: Liu et al. 2022; Garipov et al. 2023; Du et al. 2023; Bradley et al. 2025; Skreta et al. 2025;
     - negative prompts: Ban et al. 2024; Armandpour et al. 2023; Koulischer et al. 2025;
     - the claim that the blends come from the score-sum conjunction, not its product. Check what the manuscript itself states in support of "whose exact field ends on an atom", which §2 attributes to Appendix SA.2.
  4. Check the design of the learned-field experiments as the manuscript states it [§5, p. 8; §5.2, p. 8; Table 2, p. 7; §4.3, p. 8]: architectures, the oracle input asinh(tx/ε²) centred at a known tie, the number of seeds, dimension d ≤ 2. Check whether the spreads in Table 2 support the statements of §5.2. The protocol, Tables S20–S21 and Figure S8 are checked only if the author adds the extended version.
  5. Check the CIFAR-10 pair computations in the new Figure 2(c) and the claims its caption makes [Fig. 2(c) and caption, p. 6; Fig. 1(d), p. 2; §5.1, p. 8]:
     - the selection "lowest, middle two and highest fraction at 10wc";
     - "the fraction of 512 shared sources";
     - "none below wc";
     - whether the count of pairs agrees across the text: the caption reads "Four of the eight CIFAR-10 pairs", while §5.1 reads "twenty CIFAR-10 pairs";
     - whether the status "an uncertified illustration" (§5.1) is visible where the figure is cited.

     In the same way, check the other exact-field numerical statements of §5.1: the near-threshold collapse of Figure 2(b) and "The 143 of 3841 random signed combinations" [§5.1, p. 8; Fig. 2(b), p. 6].
**Will particularly care about**: Whether the gap between the exact field and trained networks, which the paper reports itself, limits what the results say about memorisation in practice [§4.3, p. 8; §5.2, p. 8].
**Possible blind spots**: May not check the proofs line by line; may not weigh the privacy framing.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Researcher in privacy and security of machine learning, specialising in training-data extraction, membership inference and copy detection for image generative models, with a working knowledge of differential privacy.
**Review Focus**:
  1. Check the privacy readings that the manuscript draws from the exact field [Impact Statement, p. 9; Theorem A.2, p. 16; §1, p. 1]. The odd-cycle argument rests on Appendix SA.1 and is checked only if the author adds the extended version. The readings are:
     - which record the exact field returns, and with what probability, "follow from the query, the bandwidth and the training labels, so anyone who holds the labels can rank the records";
     - the one-query return probability for the adversary of Carlini et al. (2023, Section 5.3) who holds half of a CIFAR-10 image;
     - a midpoint "gives both records to an adversary who holds one of them".
  2. Check whether the replication criteria are defined and applied consistently [§1 "What the answer changes", p. 2; §4.3, p. 8; §5.2, p. 8; Impact Statement, p. 9]. The definitions in Table S9 are checked only if the author adds the extended version. The criteria are:
     - the copy share ("Here replication means the share of outputs that copy some record");
     - the ratio test of Yoon et al. (2023);
     - self-supervised copy detection (Pizzi et al., 2022);
     - the criterion of Carlini et al. (2023, Section 5.1);
     - the statement that an atomless law "can put almost all its mass within any distance δ of the atoms, which replication criteria measure".
  3. Check the CIFAR-10 results for networks trained with label noise, and whether the conclusions drawn from them stay within what the manuscript reports [§5.2, p. 8; §5, p. 8]:
     - the fractions 0.168 (h = 4) and 0.276 (h = 6) that fail the ratio test, "which all exact-field samples pass";
     - "most still copy one image";
     - second-moment matching "in d = 2, not on CIFAR-10".

     The analysis of where the failures lie (Table S10), the label-noise tables (S11–S12) and any controls are checked only if the author adds the extended version.
  4. Check who the manuscript assumes benefits from or bears the cost of its results: people whose records are in the training set, data holders whose labels are public or part of the record, model deployers, adversaries. Check also whether the Impact Statement treats each of them where it discusses exposure and dual use [Impact Statement, p. 9; §1, p. 1].
  5. Check the mitigation statements and whether each stays within what the manuscript shows [Impact Statement, p. 9; App. C.1, p. 29; Proposition E.1, App. E, pp. 66–67]:
     - randomising the conditioning (Somepalli et al., 2023a) and withholding guidance early (Jain et al., 2025);
     - the claim that under positive priors "such a reduction comes from elsewhere", including its extension to latent diffusion through a change of variables;
     - fixed-step sampling as "not a reliable mitigation" (the positive control);
     - endpoint noise "averaged away by repeated queries";
     - private training (Dockhorn et al., 2023), which the manuscript does not analyse.
**Will particularly care about**: Whether statements about the regression target are kept apart from statements about deployed samplers wherever privacy or replication is discussed [Impact Statement, p. 9; §1, pp. 1–2; §6, p. 8].
**Possible blind spots**: May not verify the dynamical-systems proofs or the literature on flow-matching convergence.

## Stakeholder Coverage

Seat: Card #4 (Peer Reviewer 3), Review Focus item 4
Check: Who the manuscript assumes benefits from or bears the cost of its results (people whose records are in the training set, data holders whose labels are public or part of the record, model deployers, adversaries), and whether the Impact Statement treats each of them where it discusses exposure and dual use [Impact Statement, p. 9; §1, p. 1].
Competence basis: Expertise in training-data extraction, membership inference and the privacy interests of the people whose data trains generative models.

## Review Strategy Recommendations
- **Proofs.** The paper is theory first, and the proofs carry the most weight: Appendices B–E (pp. 19–67) are now nearly the whole appendix. Reviewer 1 is the only seat assigned to check them. The synthesizer should not read silence from the other seats on proofs as confirmation.
- **Proved results named in no focus item.** These fall to Reviewer 1's general assignment of the proofs:
  - Theorems B.5 and B.7 (hard conjunction, App. B.3, pp. 24–27), with Remark B.6 (p. 26);
  - Fact A.1 and Theorem A.2 (proved in App. B.2 and B.4), and Proposition B.4 (p. 23);
  - Theorem 4.1 beyond its row in Table 5 (App. C.4, pp. 34–38), and Example A.3 (proved on p. 37);
  - Proposition C.5 (label bottleneck, p. 42) and Remark C.6 (p. 48);
  - Proposition D.1 (App. D, pp. 63–66), which §1 and §4.3 cite as the scope result for learned fields;
  - Proposition E.1 (App. E, pp. 66–67), which Card #4 item 5 names only for the mitigation statement, not for its proof;
  - the supporting lemmas B.1–B.3, C.1 and C.9–C.12.

  This list is a selection.
- **Disciplinary coverage.** The paper is cross-disciplinary (ML theory, dynamical systems, privacy):
  - Reviewer 1: dynamical systems [App. B–E; §4.2; the proof-completeness claims on pp. 13 and 15].
  - Reviewer 2: the generative-model literature and the experiments [§2, §4.2.5, §5, App. C.1, Table 6, Figures 1(d) and 2(c)].
  - Reviewer 3: privacy and replication [Impact Statement, §1 p. 1, §5.2].
- **Expected tension.** The Journal-Fit Reviewer and Reviewer 2 may weigh the limited practical reach against Reviewer 1's assessment of mathematical depth. The paper itself names that limited reach: an exact field, a regime with no known deployed instance, and learned networks that rarely reach the blends. The synthesizer should keep significance and correctness apart.
- **Second expected tension: dependence on the supplement.** The conference appendix now holds the proofs only. The supporting material of many experimental statements is in the extended version (Coverage, items 1–34). Unless the author adds it at confirmation, the panel judges those statements on what the manuscript itself reports and makes no claim about what the supplement contains. The seats split this between them:
  - Card #1 item 5 covers the main-text dependence;
  - Card #2 item 5 covers the proof-completeness claims (Reproducibility statement and Table 4, p. 15);
  - Cards #3 and #4 cover the experiments as stated.

  If the author adds the extended version, Phase 2 must give it to every seat. Card #2 item 5 then extends to the proofs of Lemma SF.3 and Propositions SF.4, SF.5 and SF.10–SF.12 with Corollary SF.11.
- **Earlier panel reviews.** The repository holds several earlier panel reviews of this paper (`docs/review/paperA_panel_*`, `paperA_rereview_*`). They are not given to this panel, so that its findings are not anchored on them. Phase 0 opened only the accepted 2026-12-18 Phase 0 file, to carry forward its card identities and focus areas.
- **Text addressed to reviewers, an LLM or a panel.** The manuscript contains none. Phase 0 checked:
  - the full text layer, searched for terms addressed to reviewers, language models or panels. The only hits are the AI Use Statement, which is a disclosure, not an instruction, and the word "panel" in the caption of Figure 3;
  - the margins, which hold only the line numbers and the running head;
  - word sizes: no word is under 3 pt;
  - page bounds: no word lies off the page;
  - the content streams: no invisible text (render mode 3);
  - white text: one glyph is drawn in white, the label "w" on the coloured region of Figure 4(b), and it is visible on the rendered page.

## Changes from the 2026-12-18 cards

Every bracketed anchor in the cards was searched for in this build's text, and the page of each was checked. Renumbering and re-pointing follow the content an anchor named. A substantive edit changes what the reviewer is asked to check.

| # | Card, field | Change | Type | Reason with the new location |
|---|-------------|--------|------|-------------------------------|
| 1 | #1, Focus 1 | "arbitrary mixing measures, bounded-variation schedules, the three-field sign rule, the exact threshold wc, the spectral criterion" → the contributions as items 1–3 now word them, quoting item 3 | wording | Contributions item 3 (p. 2) now reads "new are positive mixtures, not fields of a mixed prior, and nonnegative schedules of bounded variation with jumps or slow approach". |
| 2 | #1, Focus 1 | "Table 8" → "Table 7, p. 31"; App. C.1 given as pp. 29–30; anchor added: §2 "Convergence of the flow", p. 3 | renumbering; anchor addition | The prior-results table is now Table 7 (p. 31). The rewritten §2 states the comparison with Liu & Zuazua and Jiang & Ma (p. 3). |
| 3 | #1, Focus 2 | "§9" → "§6 Conclusion, p. 8"; "App. A.1, p. 16" removed; the quoted sentence and "which no known pipeline uses" added | renumbering; removal | Conclusion is now in §6 (p. 8). App. A.1 of this build no longer discusses deployment: a search of pp. 13–19 for "deploy", "pipeline" and "practice" finds nothing. The sentence on p. 1 is unchanged. |
| 4 | #1, Focus 3 | "Theorems 5.1 and 5.2" → "4.1 and 4.2"; "§4–5; App. A.3" → "§4.2.1–4.2.2, pp. 4–5; App. A.1, pp. 17–18" | renumbering | Both theorems are stated in full in App. A.1 (p. 17 and pp. 17–18). §4.2.1–4.2.2 state their conclusions (p. 4: "we state their conclusions"). |
| 5 | #1, Focus 3 | Check of internal pointers added: the result labels in Figure 4(a), and the appendix sentences that refer to §5 | addition | Figure 4(a) (p. 20) prints "Thm 5.1(d)", "Thm 5.1(e)", "Thm 5.2(a), (c)", "Prop 5.5(b)" and "Thm 5.3(b)". Appendix sentences on pp. 16, 18 and 19 and Remark C.7 (p. 57) refer to Section 5 for material. |
| 6 | #1, Focus 4 | "§9" → "§6, p. 8"; title and the abstract's "prove that" added | renumbering; addition | The title and abstract are new in this build (p. 1). §6 merges the old Limitations and Conclusion. |
| 7 | #1, Focus 5 | New item: whether main-text claims supported only by S-pointers can be assessed from the manuscript | addition | The cut appendix moved the experimental support to the extended version. The main text has 19 S-pointers (Coverage items 1–19, pp. 2–9). |
| 8 | #1, Will particularly care about | Anchors "App. A.1 'What this means in practice'" removed; "§7" → "§5.2, p. 8"; Table 2 now p. 7; quotation taken from the Table 2 caption | removal; renumbering; quotation | The paragraph "What this means in practice" is not in this build (the extended version's numbering puts the moved introduction material in its A.1). The learned-field results are in §5.2 (p. 8) and Table 2 (p. 7), whose caption gives the quoted sentence. |
| 9 | #2, Focus 1 | "§5 template" → "template box 'Notation and template', p. 4"; "Table 5" now p. 17; App. C.3 given as pp. 33–34; Table 4 (p. 15) added; "Theorem 5.3/5.4" → "Theorem 4.3/4.4" | renumbering; anchor addition | Same content. Table 4 (p. 15) lists where each step is proved. |
| 10 | #2, Focus 2 | "Theorem 5.4" → "Theorem 4.4"; "§5.4; App. C.7" → "§4.2.4, pp. 5–6; App. C.7, pp. 49–57; Remark C.7, p. 57" | renumbering | Same content. |
| 11 | #2, Focus 3 | "Corollary 5.6" → "Corollary 4.6"; "§5.5; App. C.9" → "§4.2.5, p. 7; App. C.9, pp. 60–63" | renumbering | Corollary 4.6 is on p. 7 and is restated with its proof on p. 63. Theorem C.13 is on p. 62 and Theorem C.14 on p. 63. The quoted phrase is unchanged (p. 7). |
| 12 | #2, Focus 4 | "Theorem 5.2(c)", "Theorem 5.3" → "4.2(c)", "4.3"; anchors → §4.2.2–4.2.3 (p. 5), Lemma C.4 (p. 38), App. C.5 (pp. 38–44), App. C.6 (pp. 44–49); "the barrier arguments for (a)–(c), including persistence in (c)" → "the barrier arguments for (a) and (b), and the persistence statement (c)" | renumbering; wording | The proof idea on p. 5 names barriers for (a) and (b). Phase 0 did not read the proof of (c) in this build, so the card no longer says how (c) is proved. |
| 13 | #2, Focus 5 | Proof checks of the trapping test, the handoff envelope and retention rule, the certificate, Algorithm 1, Tables 7 and 17–19, Figure 2(b) and Figure 9 → a check of the manuscript's proof-completeness claims and of the numerical statements it ties to proofs or certificates. The proofs are conditional on the author adding the extended version. | substantive | The proofs moved to the extended version as Lemma SF.3 and Propositions SF.4, SF.5, SF.10–SF.12 with Corollary SF.11. This build cites them by S-numbers while stating that every result is proved in its appendices (pp. 13, 15; Table 4, p. 15). The build has no algorithm. §5.1 and §6 (p. 8) still cite the certificate. |
| 14 | #2, Focus 6 | New item: Propositions 4.5 and 4.7 (with Proposition C.8) | addition | Contribution item 1 (p. 2) rests on Proposition 4.5. Proposition 4.7 is a main-text result in this build (pp. 7–8), proved in App. C.8 (pp. 57–60). Neither was named in a focus item, and item 5 no longer covers proof material in the manuscript. |
| 15 | #3, Focus 1 | "Cai et al. 2026" and "Pierret et al. 2026" removed; "Cao et al. 2026" added; "App. A.2" removed; Table 7 (p. 31) added; the rewritten §2's comparative statements and the 57-entry reference list added | removal; addition | Cai et al. and Pierret et al. are not cited in this build. Cao et al. (2026) is cited in §2 (p. 3) and App. C.1 (p. 30). The full related work (SA.2) is not in the manuscript. §2 was rewritten as three paragraphs (p. 3). |
| 16 | #3, Focus 2 | "§5.5" → "§4.2.5, p. 6"; "App. C.1, p. 37" → "App. C.1, p. 29"; App. B.3 given as pp. 24–27; "App. A.1, pp. 16–17" removed | renumbering; removal | The classifier-free-guidance paragraph of App. C.1 is on p. 29. App. A.1 of this build does not discuss shared labels. |
| 17 | #3, Focus 3 | "Skreta et al. 2025a, 2025b" → "Skreta et al. 2025"; Garipov et al. 2023 added; negative-prompt works (Ban et al. 2024, Armandpour et al. 2023, Koulischer et al. 2025) added; "App. A.2" removed; Table 6 (p. 19) and Impact Statement added; the SA.2-supported statement made a check of what the manuscript states | label update; addition; removal | The reference list has one Skreta et al. (2025) entry (p. 12). §2 cites Garipov et al. (p. 3). Table 6's caption (p. 19) cites the three negative-prompt works. The product-of-experts statement on p. 3 points to SA.2. |
| 18 | #3, Focus 4 | "§7; App. A.4; App. F.2, pp. 83–85; Tables 20–21; Figure 6" → "§5, §5.2, p. 8; Table 2, p. 7; §4.3, p. 8"; supplement items made conditional | re-pointing; removal | The learned-field protocol and per-seed tables are now Tables S20–S21 and Figure S8, which are not in the manuscript (Coverage items 8, 14, 15, 23). |
| 19 | #3, Focus 5 | New item: the CIFAR-10 pairs of Figure 2(c) and the other exact-field numerical statements of §5.1 | addition | Figure 2(c) is new in this build (p. 6). §5.1 (p. 8) cites the CIFAR-10 pairs and Figure 2(b). |
| 20 | #4, Focus 1 | "p_i^(h)(y) as the true-positive rate of a one-query membership test, the effective number of records n_eff" removed; anchors "App. A.1; App. F.1, per-record exposure" → "Impact Statement, p. 9; Theorem A.2, p. 16; §1, p. 1"; odd-cycle argument conditional on SA.1 | substantive | Those readings and terms do not appear in this build (search for "membership", "n_eff" and "effective number" finds none in a privacy sense). The privacy readings are now in the Impact Statement (p. 9), which cites SA.1 for the odd cycle. |
| 21 | #4, Focus 2 | Anchors "§7; App. A.1; App. A.4; App. F.1; Table 9" → "§1, p. 2; §4.3, p. 8; §5.2, p. 8; Impact Statement, p. 9"; "the extraction criterion of Carlini et al." → "the criterion of Carlini et al. (2023, Section 5.1)"; "the SSCD cosine thresholds and their calibration on held-out images" removed; Table S9 conditional | re-pointing; wording; removal | The terms table is now Table S9 and the threshold calibration is in SF.1; neither is in the manuscript. §5.2 (p. 8) uses "the criterion of Carlini et al. (2023, Section 5.1)" and "self-supervised copy detection (Pizzi et al., 2022)". |
| 22 | #4, Focus 3 | "Table 10; non-member controls; near-duplicate composition runs; App. A.4; App. A.1, p. 18; App. F.1; App. F.2" → "§5.2, p. 8; §5, p. 8"; supplement items conditional | substantive | The CIFAR-10 analysis (Table S10), the label-noise tables (S11–S12) and the protocols are not in the manuscript. §5.2 reports the fractions and the conclusions the item checks. |
| 23 | #4, Focus 4 | "Impact Statement and App. A.1" → "Impact Statement, p. 9; §1, p. 1"; "data holders" made specific as "data holders whose labels are public or part of the record" | re-pointing; wording | App. A.1 of this build has no privacy discussion. The Impact Statement (p. 9) says labels are public "when captions or class names are released, and when they are part of the record, as in inpainting". §1 (p. 1) describes the inpainting label. |
| 24 | #4, Focus 5 | New item: the mitigation statements | addition | In the 2026-12-18 cards these statements fell under Focus 1 through App. A.1. In this build they are a distinct passage of the Impact Statement (p. 9), with App. C.1 (p. 29) and Proposition E.1 (pp. 66–67). |
| 25 | #4, Will particularly care about | Anchors added: Impact Statement, p. 9; §1, pp. 1–2; §6, p. 8 | anchor addition (focus unchanged) | Required location for a statement about the manuscript. |
| 26 | Stakeholder Coverage | Check text and anchors aligned with Card #4 Focus 4 | alignment | As row 23. |

Verified without change, with each anchor's location in this build:
- **Identities and blind spots**: unchanged on all four cards.
- **Card #1, Focus 2**: the quoted sentence is on p. 1 (right column, §1), and Table 1 is on p. 3.
- **Card #2, Will particularly care about**: wording unchanged. It is supported by §6 Limitations (p. 8: "Nonhyperbolic profiles other than the conjunction at wc and degenerate faces (Remark C.7) are not classified") and Remark C.7 (p. 57).
- **Card #3, Focus 2**: Table 1 (p. 3) and §1 (pp. 1–2: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels").
- **Card #3, Will particularly care about**: wording unchanged; anchors added (§4.3, §5.2, p. 8).

Changes outside the cards:
- **Paper Basic Information** is recounted for this build. The 2026-12-18 values were 93 pages, an abstract of about 190 words, about 71,000 words in total and 85 references.
- **Coverage** is rewritten. The experiment appendix is no longer in the manuscript, so its parts are listed as not supplied, and every S-pointer is listed (items 1–34).
- **Review Strategy Recommendations**: page ranges updated, the list of unnamed results recomputed, and the dependence on the supplement split across the seats.

## Confirmation
Accepted by the author on 2026-12-21 in the reply "Duyệt, bỏ bản mở rộng" ("accept, without the extended version"). The reply confirms:
- the four cards as written above, including the 26 changes from the 2026-12-18 cards, with no edits;
- the target: ICML 2027, main track, no article type (the cards were shown with this target, and the reply raised no change);
- the reviewed manuscript is `submit/pdf/A_icml_conf.pdf` alone. The supplementary extended version is not added, as in the 2026-12-13 and 2026-12-18 panels, and the code archive is not given to the panel. The panel judges the 34 supplement-dependent statements listed under Coverage on what the manuscript itself reports.
