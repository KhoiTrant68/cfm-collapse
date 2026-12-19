# Field Analysis Report (Phase 0)

Manuscript reviewed: `paper_theory/main_conf.tex`, read from its build `submit/pdf/A_icml_conf.pdf` (93 pages, ICML 2027 style, anonymous; built from branch `main` at commit 9a75c86). Mode: `full`. Review language: English.

Phase 0 check (2026-12-18): seven read-only agents re-verified every anchor and location claim in this file against this build. The corrections they confirmed are applied below and listed as rows 11–24 of the Changes table; corrections to the location notes are marked "(Phase 0 check)".

## Paper Basic Information
- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Pages**: 93. Main text (Sections 1–9) pp. 1–8; AI Use Statement and Impact Statement p. 9; references pp. 9–13; appendices A–F pp. 14–93. The appendix opens with its organisation, Table 3 (p. 14) and Table 4 (p. 15); Appendix A starts at the foot of p. 14, and its unnumbered Reproducibility statement (pp. 15–16) comes before A.1 (Phase 0 check).
- **Abstract length**: about 190 words
- **Full text length**: about 6,600 words of main text (Sections 1–9, pp. 1–8, counted on the PDF text layer with figure and table text; about 5,700 without figure and table contents), plus about 900 words of AI Use and Impact statements; about 71,000 words for all 93 pages (cropped text layer; Phase 0 check), of which about 60,000 are in appendices A–F and 2,400 in the references. Mathematical symbols count as words in these counts.
- **Number of references**: 85

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Machine learning theory: generative modelling (conditional flow matching and diffusion) |
| Secondary Disciplines | Nonlinear dynamical systems and ODE asymptotics (blow-up, invariant manifolds); privacy and data replication in generative models; nonparametric statistics (Nadaraya–Watson kernel regression) |
| Research Paradigm | Theoretical/conceptual analysis (mathematical theorems with proofs), supported by quantitative numerical evidence |
| Methodology Type | Mathematical proof; numerical computation of the exact flow (stiff integration with stopping rules taken from the proofs, interval-certified sink bounds, a-posteriori floating-point bounds after a two-atom handoff on CIFAR-10 pairs); small learned-model experiments (two MLP types in d ≤ 2 with three to five seeds; one U-Net on CIFAR-10 trained with label noise) |
| Target Journal Tier | ICML 2027 (International Conference on Machine Learning), track: main track, article type: none given. Supplied in the dispatch and author-confirmed for the 2026-12-13 round. No #683 ReviewTargetContext or Target Criteria Brief was supplied, so the criteria binding is `criteria_binding_unavailable` |
| Paper Maturity | Pre-submission. The structure is complete, Table 4 maps the main-text results to their appendix proofs, the limitations are explicit (§8), code and stored results are documented (Reproducibility statement, pp. 15–16; Artifacts, p. 93), and the repository holds several earlier review rounds of this paper |

## Target Journal
Venue: ICML 2027. Track: main track. Article type: none given. (Carried from the dispatch and from the author's confirmation of the 2026-12-13 round; to be reconfirmed with these cards.) Criteria binding: `criteria_binding_unavailable` (no Target Criteria Brief supplied; the panel judges venue fit from the venue's general standards only and makes no criterion-level venue-alignment claim).

## Coverage

| Part | Status |
|------|--------|
| Abstract, Sections 1–9 (main text, pp. 1–8) | read in full, as rendered pages and in the text layer |
| AI Use Statement, Impact Statement (p. 9) | read in full (rendered page) |
| Table 1, Table 2; Figure 1 (incl. the CIFAR-10 thumbnails of panel (d)), Figure 2 | read (rendered pages) |
| References (pp. 9–13) | entries counted (85); individual entries not checked |
| Organisation of the appendix with Table 3 (notation, p. 14) and Table 4 (proof roadmap, p. 15); the opening of Appendix A with its Reproducibility statement (pp. 14–16) | read |
| App. A.1–A.4 (pp. 16–26; Phase 0 check) with Tables 5–7 and Figures 3–6 | read in full; Figures 5, 6 and Table 7 as rendered pages (pp. 25–26); Figures 3 and 4 in the text layer only (labels and captions) |
| App. B (pp. 27–35) | statements read: Lemmas B.1–B.3, Prop. B.4, Thm. B.5 with the remark after it, Remark B.6, Thm. B.7; proof steps not read beyond the first steps of Thm. B.5. App. B also restates Fact A.1 (B.2) and Theorem A.2 (B.4) before their proofs (located in the Phase 0 check; their statements were read in App. A.3) |
| App. C.1 with Table 8 (pp. 35–37) | read in full |
| App. C.2–C.9 (pp. 38–69; Phase 0 check) | statements read: Lemmas C.1–C.4 and C.9–C.12, Prop. C.5, Thms. 5.1–5.4 as restated, Remarks C.6–C.7, Props. 5.5 and C.8, Thms. C.13–C.14, Cor. 5.6; proof steps not read |
| App. D (pp. 70–72), App. E (pp. 72–73) | Prop. D.1 with the discussion after it, and Prop. E.1, read; proofs not read |
| App. F.1 (pp. 73–76) with Tables 9–10 | read in full; Tables 11–12 and Figure 7: captions only |
| App. F.2 (pp. 76–93) | read in part: Algorithm 1, the spectral configurations, signed combinations, negative prompts (Table 15), finite-cutoff mass (Table 16), the certified sink test (Lemma F.1 and the statements of Props. F.3–F.4, "What is certified"), the CIFAR-10 pair and near-duplicate paragraphs, the statements of Lemmas F.5–F.7, Prop. F.8, Cor. F.9 and Prop. F.10, and the Artifacts paragraph; Figure 9 as a rendered page (p. 90). Lemma F.2 (p. 81, its header split in the text layer) and Algorithm 2 (p. 83) were located in the Phase 0 check, not read. The stress test, the learned-composite protocol and ablations, and Tables 13–14 and 17–21 skimmed or captions only; proofs in F.2 not read |
| Supplementary material: extended version (`submit/pdf/A_icml.pdf`, 96 pages) | not reviewed; searched only to locate the items the manuscript defers to it (list below) |
| Supplementary code archive (`submit/supp_A.zip`) | not opened |
| `paper_theory/main_conf.tex` | not opened; every anchor was found in the PDF text |

Notes on the parts not read:
- **Appendices B–E and the proofs in App. F.2** are readable. Phase 0 read only their statements. In Phase 2 every reviewer receives the full text, and Reviewer 1 is assigned the proofs.
- **Figures 3, 4, 7 and 8 and the contents of Tables 11–14 and 17–21** are readable as rendered pages. They are left to the reviewers.
- **Supplementary material.** Unless the author adds the extended version at confirmation, the panel treats it as outside the manuscript (in the 2026-12-13 round it was not added). The manuscript no longer depends on it for any proof: the Reproducibility statement says that every result is proved in the appendices, including the per-source trapping test (Prop. F.3) and the post-handoff envelope and retention rule (Prop. F.8, Cor. F.9, Prop. F.10) [Reproducibility statement, p. 16]. In the 2026-12-13 build these were proved only in the extended version.

Manuscript statements that depend on the supplementary material:
1. App. A.4 (p. 24): the incomplete learned grid in d = 8 and d = 32 is "reported in the supplementary material as an anecdote, not as evidence". The extended version reports it as its Table 22 (10 of 27 planned runs finished).
2. App. F.1 (p. 75): "The supplementary material gives the threshold sweep" of the SSCD copy threshold. The extended version adds a paragraph on the held-out null ("The copy threshold"); the outputs are cited as `results/paperA_sscd_threshold_20261206/` in the archive.
3. App. F.2 (p. 77): "The supplementary material gives this comparison in full", for the fixed-step RK4 positive control in two field codings. The extended version gives the logit-coded fractions against the basin probabilities and the rounding explanation.
4. App. F.2 (p. 83): the orientation check of the simplex configurations (240 orientations of the triangle, 32 rotations of the simplex). The extended version gives the ranges.
5. Code and stored results: the scripts and `results/` paths of the Reproducibility statement (pp. 15–16), App. B.3 (`paperA_hard_conjunction_check.py`, p. 33), Apps. F.1–F.2 and the Artifacts paragraph (p. 93) refer to the supplementary archive.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior Area Chair for ICML 2027 (main track), a researcher in the theory of generative models who works on the mathematical analysis of diffusion and flow-based samplers and judges theory papers by whether their results change what the ICML readership can claim.
**Review Focus**:
  1. Check whether the contributions listed as new (arbitrary mixing measures, bounded-variation schedules, the three-field sign rule, the exact threshold wc, the spectral criterion) are separated clearly enough from what follows from Jiang & Ma (2026) and Liu & Zuazua (2026) [§1 Contributions items 1–3 (p. 2); App. C.1; Table 8].
  2. Check whether the paper motivates its main regime, positive priors from label noise on identifying labels, given that the authors say they know of no deployed pipeline that averages, guides or composes such labels [§1, p. 1; §9; App. A.1, p. 16; Table 1].
  3. Check whether the 8-page main text can be followed by an ICML reader, given that Theorems 5.1 and 5.2 are stated in full only in the appendix and many claims point to appendix results [§4–5; App. A.3].
  4. Check whether the abstract, the Contributions list and the Conclusion state the scope (exact field, limit t → 1, deterministic flow) as the body does [Abstract; §1 Contributions (p. 2); §9].
**Will particularly care about**: Whether the significance of the results for practitioners and for memorisation theory is argued rather than asserted, given that learned networks reproduce a blend in more than one seed only with an oracle input centred at a known tie, and even then not in every seed [§1 "What the answer changes" (p. 2); App. A.1 "What this means in practice"; §7; Table 2].
**Possible blind spots**: May not verify proof details or numerical protocols; may weigh presentation density more than mathematical correctness.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1
**Identity Description**: Applied mathematician in nonautonomous ODEs and singular perturbation theory, specialising in blow-up analysis, invariant-manifold (Lyapunov–Perron) constructions and measure-theoretic statements about basins of attraction; reviews a theory paper by checking its proofs.
**Review Focus**:
  1. Check the two-step template, Lemma C.2 (finite kinetic energy implies convergence) and Lemma C.3 (volume expansion makes off-support basins null), and how each intervention result verifies (S1) and (S2) as Table 5 states, including where (S2) fails (Theorem 5.3) or is replaced by the eigenvalue signs (Theorem 5.4) [§5 template; App. C.3; Table 5].
  2. Check Theorem 5.4: the reduction to the profile equation in fast time, the Lyapunov–Perron graph, the face condition and Remark C.7 on how restrictive it is [§5.4; App. C.7].
  3. Check the critical case w = wc: Theorem C.13, Theorem C.14 and Corollary 5.6, including the cone estimate and the claim "in any finite training set and dimension" [§5.5; App. C.9].
  4. Check Theorem 5.2(c) (bounded-variation schedules, Lemma C.4) and Theorem 5.3 (the barrier arguments for (a)–(c), including persistence in (c)) [§5.2–5.3; App. C.5–C.6].
  5. Check the proofs of the per-source trapping test (Proposition F.3), of the post-handoff envelope and retention rule (Proposition F.8, Corollary F.9, Proposition F.10, with Lemmas F.5–F.7) and of the interval-arithmetic certificate (Proposition F.4, with Lemmas F.1–F.2), and whether these and the stopping rules of Algorithm 1 support the numbers they are cited for [App. F.2, pp. 79–90; Table 7; Tables 17–19; Figure 2(b); Figure 9].
**Will particularly care about**: Whether "every trajectory", "Lebesgue-null" and "positive probability" are proved under exactly the hypotheses stated, especially at non-hyperbolic profiles and degenerate faces.
**Possible blind spots**: May not judge the relevance of the regime to practice, the positioning in the generative-model literature, or the privacy claims.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Researcher in the theory and practice of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical optimum and on classifier-free guidance and compositional generation; trains such models and designs controlled experiments on them.
**Review Focus**:
  1. Check the positioning against the closest prior results on the exact empirical field and on guidance (Wan et al. 2025; Liu & Zuazua 2025, 2026; Jiang & Ma 2026; Azangulov et al. 2026; Biroli et al. 2024; Bertrand et al. 2025; Cai et al. 2026; Pierret et al. 2026), and whether any closely related work is missing [§2; App. A.2; App. C.1].
  2. Check whether Table 1 places classifier-free guidance as trained in practice (condition dropout, shared class or text labels) correctly among the three regimes, and whether the text says which results apply to it [Table 1; §1; §5.5; App. B.3; App. C.1, p. 37; App. A.1, pp. 16–17; Impact Statement].
  3. Check whether the composition literature (Liu et al. 2022; Du et al. 2023; Bradley et al. 2025; Skreta et al. 2025a, 2025b) is represented correctly, including the claim that the blends belong to the score-sum conjunction and not to the product of experts [§2; §5.5; App. A.2].
  4. Check the design of the learned-field experiments: architectures, the oracle input asinh(tx/ε²) centred at a known tie, the number of seeds, dimension d ≤ 2, and whether the reported spreads support the statements in §7 [§7; Table 2; App. A.4; App. F.2, pp. 83–85; Tables 20–21; Figure 6].
**Will particularly care about**: Whether the gap between the exact field and trained networks, which the paper reports itself, limits what the results say about memorisation in practice.
**Possible blind spots**: May not check the proofs line by line; may not weigh the privacy framing.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3
**Identity Description**: Researcher in privacy and security of machine learning, specialising in training-data extraction, membership inference and copy detection for image generative models, with a working knowledge of differential privacy.
**Review Focus**:
  1. Check the privacy readings drawn from the exact field: p_i^(h)(y) as the true-positive rate of a one-query membership test, the effective number of records n_eff, and reconstruction of a record from a midpoint [App. A.1; App. F.1, per-record exposure; Impact Statement].
  2. Check whether the replication criteria are applied consistently: the copy share, the extraction criterion of Carlini et al. (2023), the ratio test (the memorisation test of Yoon et al. 2023), and the SSCD cosine thresholds and their calibration on held-out images [§7; App. A.1; App. A.4; App. F.1; Table 9].
  3. Check the analysis of where the CIFAR-10 ratio-test failures lie, the non-member controls and the near-duplicate composition runs, and whether the conclusions drawn from them stay within what they measure [§7; App. A.4; App. A.1, p. 18; App. F.1; Table 10; App. F.2].
  4. Check who the manuscript assumes benefits from or bears the cost of its results (people whose records are in the training set, data holders, model deployers, adversaries), and whether the Impact Statement and App. A.1 treat each of them where they discuss exposure and dual use [Impact Statement; App. A.1].
**Will particularly care about**: Whether statements about the regression target are kept apart from statements about deployed samplers wherever privacy or replication is discussed.
**Possible blind spots**: May not verify the dynamical-systems proofs or the literature on flow-matching convergence.

## Stakeholder Coverage

Seat: Card #4 (Peer Reviewer 3), Review Focus item 4
Check: Who the manuscript assumes benefits from or bears the cost of its results (people whose records are in the training set, data holders, model deployers, adversaries), and whether the Impact Statement and App. A.1 treat each of them where they discuss exposure and dual use [Impact Statement; App. A.1].
Competence basis: Expertise in training-data extraction, membership inference and the privacy interests of the people whose data trains generative models.

## Review Strategy Recommendations
- The paper is theory first. The proofs carry the most weight: Appendices B–E (pp. 27–73) and the a-posteriori bounds of App. F.2 (pp. 81–89). Reviewer 1 is the only seat assigned to check them. The synthesizer should not read silence from the other seats on proofs as confirmation.
- Several proved results are named in no focus item and fall to Reviewer 1's general assignment of the proofs. They include Theorems B.5 and B.7 (hard conjunction, App. B.3), Proposition C.5 (App. C.5), Propositions 5.5 and 5.7 (App. C.8, which proves Proposition 5.7 through the more detailed Proposition C.8), Proposition D.1 (App. D) and Proposition E.1 (App. E). Also: Fact A.1 and Theorem A.2 (App. B.2, B.4), Proposition B.4, Example A.3 (proved in App. C.4), Remark C.6, and the supporting lemmas (B.1–B.3, C.1, C.9–C.12, F.1–F.2, F.5–F.7). This list is a selection (Phase 0 check).
- The paper is cross-disciplinary (ML theory, dynamical systems, privacy). Disciplinary coverage:
  - Reviewer 1: dynamical systems [App. B–E; proofs of App. F.2].
  - Reviewer 2: the generative-model literature and the experiments [§2, §6–7, App. A.2, A.4, F.2].
  - Reviewer 3: privacy and replication [Impact Statement, App. A.1, F.1].
- Expected tension: the Journal-Fit Reviewer and Reviewer 2 may weigh the limited practical reach against Reviewer 1's assessment of mathematical depth. The paper itself names that limited reach: an exact field, a regime with no deployed instance, and learned networks that miss the blends. The synthesizer should keep significance and correctness apart.
- Statements in the Reproducibility statement and in Appendices A.4, B.3, F.1 and F.2 defer to the supplementary material (Coverage, list above). Unless the author adds it at confirmation, the panel judges those statements on what the manuscript itself reports.
- The repository holds several earlier panel reviews of this paper (`docs/review/paperA_panel_*`). They are not given to this panel, so that its findings are not anchored on them. Phase 0 opened only the accepted 2026-12-13 Phase 0 file, to carry forward its card identities and focus areas.
- The manuscript contains no text addressed to reviewers, an LLM or a panel. This was checked on the full PDF text layer, margins included, and for tiny or off-page text. The AI Use Statement is a disclosure, not an instruction.

## Changes from the 2026-12-13 cards

Every bracketed anchor was searched for in the current text. Rows 1–10 are the analyst's changes; rows 11–24 are the corrections confirmed by the Phase 0 check. Renumbering and re-pointing follow the content an anchor named. A substantive edit changes what the reviewer is asked to check.

| # | Card, field | Change | Type | Reason |
|---|-------------|--------|------|--------|
| 1 | #1, Focus 2 | "§1, p. 2" → "§1, p. 1" | renumbering | The sentence "we know of no deployed pipeline that then averages, guides or composes such labels across records" is now on p. 1 (right column). |
| 2 | #2, Focus 3 | "Corollary C.15" → "Corollary 5.6" | renumbering | The threshold corollary is now stated in §5.5 as Corollary 5.6, "The exact threshold in every training set" (p. 7). It is restated with its proof in App. C.9 (p. 69). Theorems C.13 and C.14 keep their numbers, and the proof idea of Cor. 5.6 cites the cone estimate (Thm. C.14). |
| 3 | #2, Focus 5 | "Proposition F.3" (interval-arithmetic certificate) → "Proposition F.4" | renumbering | The certificate is now Proposition F.4, "Certified lower bound on the basin probability" (p. 82). Proposition F.3 is now the a-posteriori trapping ball (p. 81). |
| 4 | #2, Focus 5 | Extended to the proofs of Proposition F.3 (per-source trapping test) and Proposition F.8, Corollary F.9 and Proposition F.10 (post-handoff envelope and retention rule) | substantive | New material that falls outside every card. In the 2026-12-13 build these results were proved only in the extended version, outside the manuscript (that round's Coverage notes excluded them). This build proves them in App. F.2 (pp. 81–89, with Lemmas F.5–F.7; Reproducibility statement, p. 16). The extended version's numbering note (its p. 15) identifies them with its Prop. F.4, Prop. F.10, Cor. F.11 and Prop. F.12. Prop. F.8, Cor. F.9 and Prop. F.10 underpin the floating-point classification of the CIFAR-10 pairs and of the near-duplicate runs (pp. 86–90); Prop. F.3 underpins the per-source check of the Table 17 sink rows (p. 83). |
| 5 | #2, Focus 5 | "Table 7; Table 17" → "Table 7; Tables 17–19; Figure 9" | re-pointing | Table 17 (p. 84) is the spectral check whose sink rows the certificate bounds. Tables 18–19 (pp. 84–85) print the Algorithm 1 outputs the item already asked about. Figure 9 (p. 90) shows the CIFAR-10 pair fractions that rest on the handoff bound (change 4). |
| 6 | #3, Focus 3 | "Skreta et al. 2025" → "Skreta et al. 2025a, 2025b" | label update | The reference list now has two Skreta et al. (2025) entries, both cited on composition. 2025a is the Feynman–Kac correction towards the product of experts (App. A.2). 2025b is the AND operator (§2, Table 1, App. A.2, Impact Statement). |
| 7 | #3, Focus 4 | "Tables 18–19" → "Tables 20–21; Figure 6" | re-pointing | Tables 18–19 now hold the exact-field midpoint probabilities for Theorem 5.3. The learned-field results the item concerns are Table 20 (mean ± s.d. over seeds, p. 91), Table 21 (Table 2 per seed, p. 92) and Figure 6 (p. 26). |
| 8 | #4, Focus 1 | Anchor added: "App. F.1, per-record exposure" | anchor addition (focus unchanged) | The App. A.1 exposure figures the item checks are computed in a new App. F.1 paragraph (p. 76; results dated 2026-12-14). The paragraph computes the self-weights at the 48 conditions that App. A.1 and the Impact Statement quote and over all 2000 labels, and runs the convex-hull vertex search behind the chosen-query adversary. |
| 9 | #4, Focus 2 | Anchor added: "Table 9" | anchor addition (focus unchanged) | Table 9 (p. 74) is a new table giving the one definition of each replication and leakage term: copy share, leak, exposure, ratio test, extraction, SSCD copy and the pair-average statistic. It also lists where each term is used. The item checks whether these criteria are applied consistently. |
| 10 | #4, Focus 3 | "Table 9" → "Table 10" | renumbering | The CIFAR-10 off-support analysis (where the ratio-test failures lie) is now Table 10 (p. 76). Its artifact folder keeps the old name `results/paperA_table9_20261206/` (p. 93). Table 9 is now the terms table (change 9). |
| 11 | #1, Focus 1 | "§1 Contributions item 3" → "§1 Contributions items 1–3 (p. 2)" | re-pointing | Item 3 holds the separation from Jiang & Ma and Liu & Zuazua, but the sign rule is item 1 and the threshold and spectral test are item 2. |
| 12 | #1, Focus 2 | Anchors added: §9, App. A.1 (p. 16) | anchor addition (focus unchanged) | The regime and its deployment status are also stated in §9 (p. 8) and App. A.1 (p. 16). |
| 13 | #1, Focus 4 | "§1" → "§1 Contributions (p. 2)" | re-pointing | The item names the Contributions list, which is one paragraph of §1 (pp. 1–3). |
| 14 | #1, Will particularly care about | "learned networks do not reproduce the blends without an oracle input" → "reproduce a blend in more than one seed only with an oracle input centred at a known tie, and even then not in every seed"; anchors added: §1 "What the answer changes" (p. 2), App. A.1 "What this means in practice" | wording and anchors | Without the oracle input one data-predictor seed blends (Table 2, B = 1, 2wc). §7 and Table 2 hold only the learned-field evidence; the significance argument is on p. 2 and in App. A.1. |
| 15 | #2, Focus 1 | "verifies their hypotheses as Table 5 claims" → "verifies (S1) and (S2) as Table 5 states, including where (S2) fails (Theorem 5.3) or is replaced by the eigenvalue signs (Theorem 5.4)" | wording | Table 5 (p. 21) does not claim that every result verifies (S2). |
| 16 | #2, Focus 3 | "in every training set and dimension" → "in any finite training set and dimension" | quotation | The statement of Corollary 5.6 (p. 7, again p. 69) reads "in any finite training set and dimension". |
| 17 | #2, Focus 4 | "barrier arguments for (a) and (b), persistence (c)" → "the barrier arguments for (a)–(c), including persistence in (c)" | wording | The proof of (c) also uses barriers (p. 53, Step 2). |
| 18 | #2, Focus 5 | Lemmas F.1–F.2 and F.5–F.7 named; certificate proof included; anchors "App. F.2, pp. 79–90" and "Figure 2(b)" added | scope made explicit | The proofs the item assigns rest on these lemmas (pp. 81, 87–88). Figure 2(b) (p. 6) plots the Algorithm 1 outputs of Tables 18–19. |
| 19 | #3, Focus 1 | Cai et al. 2026 and Pierret et al. 2026 added to the list | addition | The manuscript treats both as close prior work on the exact field (App. C.1, p. 37; App. A.2). |
| 20 | #3, Focus 2 | Anchors added: App. C.1 (p. 37), App. A.1 (pp. 16–17), Impact Statement | anchor addition (focus unchanged) | These are the passages that say which results apply to guidance with shared labels; App. B.3 covers only class-label averaging and the conjunction. |
| 21 | #3, Focus 4 | "App. F.2" → "App. F.2, pp. 83–85" | re-pointing | The learned-composite protocol is on pp. 83–85 of the 18-page App. F.2. |
| 22 | #4, Focus 2 | Terms updated to this build: "the ratio criterion of Carlini et al." → "the extraction criterion of Carlini et al."; "the memorisation test of Yoon et al." → "the ratio test (the memorisation test of Yoon et al.)"; anchor App. A.4 added | terminology and anchor | Table 9 (p. 74) names Yoon et al.'s test the ratio test and Carlini et al.'s criterion the extraction criterion. App. A.4 (p. 23), "the full version of Section 7", applies these criteria. |
| 23 | #4, Focus 3 | "the CIFAR-10 off-support analysis" → "the analysis of where the CIFAR-10 ratio-test failures lie"; anchors App. A.4 and App. A.1 (p. 18) added | terminology and anchors | This build no longer calls these samples off-support (Table 9, p. 74). App. A.4 draws the conclusions from Table 10; App. A.1 (p. 18) reads the near-duplicate result. |
| 24 | #4, Focus 4 | "whether the Impact Statement treats" → "whether the Impact Statement and App. A.1 treat" | alignment | Matches the Stakeholder Coverage entry and the item's own anchors. |

Verified without change, with each anchor's location in this build:
- **Identities and blind spots**: unchanged on all four cards.
- **Card #1**:
  - Focus 1: Contributions item 3 (p. 2), App. C.1 (pp. 35–37), Table 8 (p. 37).
  - Focus 3: §4–5 (pp. 4–7), App. A.3 (text pp. 20–22; its Figure 4 on p. 23, Table 6 and Figure 5 on pp. 24–25). Theorems 5.1 and 5.2 are stated in full only in the appendix: in App. A.3 (pp. 21–22) and again before their proofs in App. C.4 (p. 41) and App. C.5 (p. 46); the main text gives their conclusions (Phase 0 check).
  - Focus 4: Abstract, §1 (pp. 1–3), §9 (p. 8).
  - Will particularly care about: §7 and Table 2 (p. 8).
- **Card #2**:
  - Focus 1: template box (p. 4), App. C.3 (pp. 40–41), Lemmas C.2–C.3 (p. 40), Table 5 (p. 21).
  - Focus 2: §5.4 (pp. 5–6), App. C.7 (pp. 55–64), Remark C.7 (p. 63).
  - Focus 4: §5.2–5.3 (p. 5), App. C.5–C.6 (pp. 44–55), Lemma C.4 (p. 44).
  - Focus 5: Algorithm 1 (p. 79), Table 7 (p. 26).
  - Will particularly care about: supported by §8 (p. 8) and Remark C.7.
- **Card #3**:
  - Focus 1: §2 (p. 3), App. A.2 (pp. 18–20), App. C.1. All seven cited works are still in the reference list.
  - Focus 2: Table 1 (p. 3), §1 (pp. 1–2), §5.5 (pp. 6–7), App. B.3 (pp. 30–33).
  - Focus 4: §7 (p. 8), Table 2 (p. 8), App. A.4 (pp. 23–26) (Phase 0 check).
  - Will particularly care about: unchanged.
- **Card #4**:
  - Focus 1 and Focus 4: App. A.1 (pp. 16–18), Impact Statement (p. 9).
  - Focus 2: §7 (p. 8), App. F.1 (pp. 73–76).
  - Focus 3: non-member controls (p. 75), near-duplicate runs (pp. 86–87).
  - Will particularly care about: unchanged.
- **Stakeholder Coverage**: unchanged.

Changes outside the cards:
- **Paper Basic Information** is recounted for this build. The 2026-12-13 values were 87 pages, an abstract of about 280 words, about 69,000 words in total and 79 references.
- **Coverage** is rewritten for this build. The proofs that were supplementary-only are now in the manuscript, and the remaining supplementary dependencies are listed.
- **Review Strategy Recommendations**: page ranges updated, and the proved results named in no focus item are listed.

## Confirmation
Accepted by the author on 2026-12-18 in the reply "Duyệt, bỏ bản mở rộng" ("accept, without the extended version"). The reply confirms:
- the four cards as written above, including the 24 changes, with no edits;
- the target: ICML 2027, main track, no article type;
- the reviewed manuscript is `submit/pdf/A_icml_conf.pdf` alone. The supplementary extended version is not added, as in the 2026-12-13 panel.
