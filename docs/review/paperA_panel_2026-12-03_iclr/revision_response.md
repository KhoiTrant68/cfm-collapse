# Response to Reviewer Comments

## Manuscript Information
- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Manuscript ID**: paper A (anonymised ICLR 2027 build; panel `paperA-2026-12-03-iclr`)
- **Original Submission Date**: not submitted (pre-submission panel of 2026-12-03)
- **Revision Submission Date**: 2026-12-03 (revision of `paper_theory/main.tex`, `paper_theory/refs.bib`; not committed)
- **Review Round**: Round 1 revision (simulated panel; target now ICLR 2027 or ICML 2027, later cycle)

Page numbers below refer to the rebuilt `submit/pdf/A_iclr.pdf` (74 pages; main text pages 1-9) unless "TMLR" is stated. Theorem numbers are those of the ICLR build, which match the reviewed version (Thm 5.3 = conjunction, Thm 5.4 = spectral criterion, Prop 5.5 = sign rule, Prop D.1 = regular learned fields). No theorem, lemma or proposition statement or proof was changed; where an item needed one, a `% TODO(author)` comment was left in the source (listed at the end).

---

## Summary of Changes

The revision follows the reframing branch for the significance bridge (R1, R6), because no new experiments were run. The paper now presents itself throughout as a characterisation of the exact field, the regression target that a network is fitted to, and states once, in the abstract, introduction, Section 6, limitations and conclusion, what transfers to learned fields: by Prop D.1 a network with integrable Lipschitz bounds has an atomless endpoint law, the atom-versus-blend dichotomy does not survive regular approximation, and no finite-cutoff or near-exact-field bound is given. The sentence "the answer says which interventions change what the model is asked to produce" is gone; the introduction now says the answer concerns the regression target, "not what a trained sampler produces". The headline carries the positive-prior qualifier everywhere it appears (R2), and the introduction says which training regime gives positive priors (Gaussian noise on an identifying label, as in noise augmentation or the paper's CIFAR-10 inpainting) and which does not (CFG with condition dropout on shared class/text labels), with Eq. (11) as the hard-conditioning contrast (R5).

For the 9-page ICLR body (R3, R4): proof ideas of Thms 5.3 and 5.4 are in the main text; the mechanism figure (former appendix Fig. 3, now Fig. 2) is in Section 5.3; the statements of Fact 4.1, Thm 4.2, Thm 5.1 and Thm 5.2, which are known or whose fixed-strength core follows from prior work, are moved to Appendix A.3 with their original numbers and replaced in Sections 4 and 5.1-5.2 by short summaries with their proof mechanisms. The TMLR and arXiv layouts keep all statements in place.

### Major Changes
1. Abstract (both layouts), introduction, Section 6, limitations and conclusion reframed as an exact-field characterisation; explicit transfer statement (R1, R6, S17, S19).
2. Positive-prior qualifier on the headline in Contribution 1, Fig. 1 caption, Table 1 caption and conclusion; regime paragraph in Section 1 (R2, R5).
3. Main-text proof ideas after Thm 5.3 (p. 6) and Thm 5.4 (p. 7) (R3).
4. Mechanism figure in the main text (Fig. 2, p. 6); Sections 4 and 5.1-5.2 compressed by moving four known/derivable statements to Appendix A.3 (R4, S2).
5. Numerics described as what they are: only the 1-D basins use proof-derived stopping rules; uninformative simplex rows flagged; CIFAR-10 handoff labelled heuristic; Table 2 oracle columns labelled (S5, S6, S8, S23).

### Structural Changes
- ICLR: Fact 4.1, Thm 4.2, Thm 5.1, Thm 5.2 now printed in Appendix A.3 (same numbers, proof pointers kept); Fig. 3 of the reviewed version is now main-text Fig. 2.
- ICLR: the impact statement is titled "Ethics statement" (TMLR/arXiv keep "Broader impact statement").
- TMLR: Table 1 gains four rows (autoguidance, CADS, state-dependent weights, hard-conditioning conjunction).
- The d = 8/32 learned grid is demoted to an appendix anecdote.

### New Content
- References (verified on arXiv / publisher DOI on 2026-12-03): Lehman Pavasovic et al. 2025 (arXiv:2502.07849), Garipov et al. 2023 (NeurIPS; arXiv:2309.16115), Hinton 2002 (Neural Computation 14(8):1771-1800, doi 10.1162/089976602760128018), Pizzi et al. 2022 (arXiv:2202.10261).
- Liu & Zuazua (2026) v2 (29 Oct 2026) re-checked on arXiv: still exactly two laws with weights λ, 1−λ; no basins or off-support positive-probability results (Theorem 2.5 gives convergence to some equilibrium; Remark 2.7). The novelty claim stands and the main text now cites "version 2".
- Glossary rows in the notation table (Table 3): B / B(p), intervention, blend, profile, label averaging.
- No new numbers: every number added to the text already appears in the manuscript tables or results files.

---

## Response to Required Revisions

| # | Required Revision | Status | Response Summary | Location |
|---|------------------|--------|-----------------|----------|
| R1 | Significance bridge to practice, or reframe as exact-field result | Completed (reframing branch) | No new data (no experiments allowed). Abstract opens "We characterise the exact conditional flow-matching field, the regression target that a network is fitted to"; the introduction asks "a question about the regression target, not about a trained model"; "What this means in practice" is scoped to the exact field; conclusion: "These statements concern the regression target". The unsupported TMLR clause "so guidance strengths used in practice exceed it" was removed. The quantitative bridge (B estimate, trained CIFAR-10 conjunction) is not done. | Abstract p.1; §1 p.1-2; §6 p.8; §8-9 p.9; TMLR §1, §9 |
| R2 | Positive-prior qualifier on every headline statement | Completed | Contribution 1: "With positive priors, composition is the only intervention in this map that leaves the training set", plus "Under hard conditioning a two-field average already blends (Eq. 11)". Same wording in Fig. 1 caption, Table 1 caption, conclusion, TMLR contribution 2 and TMLR conclusion. | p.1-3, p.9 |
| R3 | Main-text proof ideas for Thms 5.3 and 5.4 | Completed | After Thm 5.3: slope F'_w(0), Lemma C.4 convergence, moving barrier \|x\|<κε²/t (Steps 4-6), cubic lower bound F_w ≥ κ min{ζ³,1} incl. w = w_c (Steps 7-9), two barriers for (c). After Thm 5.4: blow-up coordinate and fast time, O(e^{-cβ}) off-tie mass (Steps 1-3), Lyapunov-Perron graph of codimension = number of positive eigenvalues (Step 4), potential argument for (c) (Steps 8-10), Γ = C_av − wD for (d). Both cite the appendix steps they summarise. | p.6, p.7 |
| R4 | Mechanism figure and key §7 evidence in main text; compress §5.1-5.2 | Completed | Tie-mechanism figure now main-text Fig. 2 (p.6). Table 2 (learned evidence) stays in the main text and §7 now names Table 7, Table 13, Fig. 9 and Table 9 for the remaining evidence. §5.1-5.2 compressed to summaries (statements in App. A.3 with numbers 5.1/5.2); §4 likewise (Fact 4.1, Thm 4.2). Main text ends on p.9 (conclusion's last line is line 485 of p.9). The spectral table (Table 7) could not also be fitted and stays in the appendix. | p.4-6, App. A.3 p.19-21 |
| R5 | Justify or delimit the positive-prior regime | Partially addressed | Delimited in abstract ("Hard conditioning, the training regime of classifier-free guidance, is not covered"), §1 regime paragraph (positive priors arise from Gaussian noise on an identifying conditioning signal, e.g. noise augmentation (Ho et al. 2022) or the paper's CIFAR-10 inpainting; not from CFG with condition dropout on shared labels), Table 1 caption ("Shared class or text labels are not covered"), §5.1 ("there composition is not what moves the support"), limitations, conclusion. The preferred remedy, an analysis of the hard-conditioning conjunction or of per-class supports, needs a new statement and proof: left as TODO(author). | p.1, p.3, p.5, p.9 |
| R6 | Close or rescope the exact-field-to-model inference | Completed (rescoped) | Introduction no longer infers model behaviour; it states that "Little transfers to learned fields", cites Prop D.1 and "we give no bound for fields near the exact one". §6 adds that the dichotomy does not survive regular approximation and that no finite-cutoff or near-exact-field bound is given. Title unchanged (TODO(author) suggests an optional exact-field title). | p.1, p.8 |

---

## Response to Suggested Revisions

| # | Suggested Revision | Status | Response Summary |
|---|-------------------|--------|-----------------|
| S1 | Disambiguate B; notation box; plain abstract | Adopted | §5.5 after Eq. (12): "The two averaged priors of Theorem 5.3 have B(p±) = ±B with B = u0ℓ/h², so both uses of B agree." Notation Table 3 gains a B/B(p) row and a "Terms" block; §3 ends with a two-line "Terms" pointer. ICLR abstract rewritten as short sentences: setting and regime; what reweights; what blends and the threshold; what does not transfer. |
| S2 | Compress Thms 5.1-5.2 | Adopted in placement, not in statement | Statements are author-owned, so they were not merged; instead, in the ICLR build both are stated in App. A.3 (same numbers) and §5.1-5.2 carry one-paragraph summaries with their (S1)/(S2) mechanism. Merging into one theorem with parts would change the statements; not done. |
| S3 | Complete or drop d = 8/32 grid; unfinished runs; intervals | Partially adopted | Grid not completed (no new runs). It is dropped from the abstract, the ICLR limitations and the TMLR §7 claim, and reported as an anecdote (App. F.2 heading "(anecdote)", Table 17 caption lists 10/27 finished, none at d=128, four runs with trajectories leaving the unit ball). Intervals: no bootstrap intervals exist in `results/learned_composition_*` (checked `tables.json`, `exact/summary.json`), so none are reported; the TMLR limitations now say spread is a population SD, not an interval, and Table 2 points to the single seeds in Fig. 6. |
| S4 | Submission status; impact-statement name | Adopted | Target is a later cycle (ICLR 2027 or ICML 2027), so not a discussion-period revision and no change marking. 2026 works are treated as prior work; the manuscript had no "concurrent" wording (checked by grep). The ICLR build titles the statement "Ethics statement" (ICLR's own heading for this optional statement); TMLR/arXiv keep "Broader impact statement". |
| S5 | Certify spectral sink test; flag uninformative simplex rows | Partially adopted | §7 (p.9), Table 7 caption, App. F.2 text and Table 14 caption now say the simplex sinks at 1.1 and 2 w_c (0/2048) cannot separate a small basin from none and do not test Thm 5.4(a), and that \|ξ\|<5 at finite fast time is a proxy, not a certified trapping test. Certified test: drafted with interval arithmetic in docs/proofs/paperA_open_items_2026-12-03.md (not yet in the paper). New App. paragraph "Orientation of the simplex configurations" (E7): the rerun discrepancy is the unrecorded SVD orientation; a rotation of 48.91° reproduces all 20 triangle entries; orientation spread [0.135, 0.153] at 2w_c and [0.015, 0.027] for the simplex at 5w_c. |
| S6 | Bound CIFAR-10 handoff remainder; heuristic label | Partially adopted | App. F.2 now says both handoff rules are heuristics, that the neglected term is β × off-pair mass (O(e^{-cβ}) by Step 3 of Thm 5.4) but no bound on its integrated effect is given, and that the below-threshold rule uses a two-atom theorem. §7 and TMLR §7 say "reduced heuristically ... without an error bound". The bound itself: TODO(author). |
| S7 | Restrict "exactly when" to N = 2 | Adopted (prose/table only) | Table 6 conjunction row: "positive probability for w > w_c, zero for w < w_c (Thm 5.4(a),(c), Prop 5.5(c)); w = w_c settled, and 'exactly when' proved, only for a two-atom training set (Thm 5.3)". Contribution 1: "For two training examples ... exactly above w_c". The d>1 two-atom reduction sentence is a mathematical claim: TODO(author). |
| S8 | Say which computations use proof-derived stopping rules | Adopted | ICLR §7: "Only the one-dimensional basins use stopping rules taken from the proofs (stiff Radau and bisection) ... The other computations use finite-time proxies without error bounds"; opening now "where they can fail they agree with the theorems"; RK4 stress test "a consistency check that cannot fail". TMLR §7 names each method (Radau+proof rules; RK with \|ξ\|<5; Bogacki-Shampine + heuristic handoff; ROS2 + occupancy radius); TMLR limitations adds the same; "agree with every theorem" replaced. The intro sentence "computed with stiff integrators and stopping rules from the proofs" was removed. |
| S9 | Non-genericity caveat along w | Adopted | §5.4 (p.7): "Nonhyperbolic profiles are non-generic in the priors, but along the guidance strength w they occur at the threshold values themselves, such as w = w_c, and only Theorem 5.3 resolves that critical case." |
| S10 | Conflicting conditions; projective composition; sensitivity to h | Adopted (h sensitivity in prose only) | §5.5 (p.8): the blend is a property of conjunctions of conditions that conflict at a tie; if both favour the same example, Prop 5.5(a) gives probability zero for every w ≥ 0; contrast with projective composition (Bradley et al. 2025). TMLR practice list adds the same. h sensitivity: §7 and App. F.2 state that h is tuned per pair to give B = 1 and that with one global h, B would vary with label distance, a configuration not computed. |
| S11 | Position w_c as symmetry-breaking bifurcation | Adopted | §5.3 (p.6): pitchfork bifurcation of the profile equation at w = w_c with repelling profiles ±ζ_u appearing; relation to Raya & Ambrogioni (2023) and Biroli et al. (2024); what is new (a signed three-field combination reverses the instability; no two-field combination does). |
| S12 | Add Pavasovic 2025, Garipov 2023, Hinton 2002 | Adopted | All three verified and added: main §2 (p.3) and App. A.2 (Guidance; Composition). |
| S13 | Covered / not-covered rows in Table 1 | Adopted | TMLR Table 1: rows for autoguidance-type guidance against another exact field (Thm 5.2(a)), CADS (not covered), state-dependent weights/AND (not covered), hard-conditioning conjunction or shared labels (not covered). ICLR: the same as one caption sentence (space). |
| S14 | Re-check Liu & Zuazua v2 | Adopted | v2 (29 Oct 2026) read on arXiv: "fixed convex and extrapolative combinations of two exact heat-flow scores"; Thm 2.5 gives convergence to some equilibrium; no basins, no positive-probability off-support limits. Novelty claim unchanged; main text now cites "version 2" in Contribution 3 and §2 and adds "which does not say which equilibria are reached". |
| S15 | Glossary | Adopted | §3 "Terms" (2 lines) and a "Terms and their usual names" block in Table 3 (p.16): intervention (no causal meaning), blend (spurious attractor; mode interpolation), profile (from blow-up analysis), label averaging / guided label averaging (= conjunction). |
| S16 | Privacy remark as threat model | Adopted | §1 practice paragraph (p.2) and TMLR/App. A.1 bullet "Whether a blend leaks depends on the criterion": under the ratio (ℓ2, δ) criterion a blend copies neither record, it may reveal both to a copy-detection descriptor (Pizzi et al. 2022), and 2z − a_i needs an adversary who holds a_i and knows the pairing; scoped to exact blends of the exact field. |
| S17 | Rescope "auditors" | Adopted | "auditors who can evaluate the exact field" → "a data holder who evaluates the exact field as a worst-case reference" (ICLR §1); TMLR §1 and App. A.1 likewise, adding that an external black-box auditor cannot use the ranking. |
| S18 | Broader impact reconciles with empirical copying literature | Adopted | Statement now says these knobs reduce copying in trained models (Somepalli et al. 2023a) and that the exact-field result says only that the reduction does not come from the regression target; same in App. A.1 bullet. |
| S19 | Atomless ≠ non-replicating | Adopted | §6 (p.8): an atomless law can put almost all its mass within any δ of the atoms; replication criteria measure δ-ball mass, as Table 2 does. |
| S20 | Relabel Table 9; copy-detection check | Adopted | Table 9 caption relabelled. New App. paragraph "A copy-detection check" (SSCD, E7): 0.715 [0.668, 0.757] (h=4) and 0.752 [0.717, 0.785] (h=6) of off-support samples are feature-space copies of a training image (on-support ≈1.0); 72–85% nearest to a pair endpoint; 0.170 nearer the pixel average than either endpoint (on-support ≤0.001). Most off-support samples are perceptual copies of one image; about one in six looks like a blend. |
| S21 | Fixed-step outcome | Adopted | §1 practice (p.2), App. A.1 bullet and impact statement: fixed-step explicit schemes leave the attracting tie and, in the positive control, almost always end at training atoms (worded "almost always" because App. F.2 reports 0.049 at the midpoint in one setting: w = 1.1 w_c, 512 steps, gap 10⁻²). |
| S22 | Inversion B ≥ asinh(1/√w); B for text/class | Adopted | §1 (p.2): "w > w_c exactly when B > asinh(1/√w)"; B "has no direct analogue for class or text conditioning". No numerical example was added (the reviewer's 0.38 at w = 6.5 is not in the manuscript or results). |
| S23 | Label Table 2 oracle columns | Adopted | Columns renamed "velocity, oracle" / "data, oracle"; caption: positive controls that add the coordinate centred at the tie known in advance; Contribution 4 and §7 say "oracle input". |
| S24 | Argue non-triviality of extensions and general position | Adopted | Contribution 3 (p.2): mixing measures "are not fields of a mixed prior", BV schedules have a "time dependence the energy argument must absorb (Lemma C.4)"; §5.1 summary repeats the mixture point. §5.4 (p.7): beyond the scalar case "a profile can be a saddle with negative trace, as for the rectangle of Section 7, which (S2) alone cannot exclude". |

---

## Response to Journal-Fit Reviewer (EIC)

### Strengths Acknowledged
We thank the reviewer for crediting the positioning against 2026 work (S1), Table 1 (S2), the closed-form threshold (S3), the sign rule (S4), the negative learned results (S5) and the reproducibility mapping (S6).

### EIC-W1: Significance for ICLR readers is under-argued
> "Add one quantitative bridge in the main text ... Alternatively, reframe the contribution explicitly as a structural result about the regression target."

**Author Response**: We took the second option (no new experiments in this round). See R1/R6.
**Changes Made**: Abstract, §1 p.1-2, §6 p.8, §9 p.9 (ICLR); same in TMLR.

### EIC-W2: Headline label omits its scope
**Author Response**: Agreed; see R2. **Changes Made**: Contribution 1 heading, Fig. 1/Table 1 captions, conclusion.

### EIC-W3: Main text relies on the appendix
**Author Response**: Agreed. Fig. 3 is now main-text Fig. 2; proof ideas for Thms 5.3 and 5.4 added. The eigenvalue picture (Fig. 4), Table 6 and Table 7 stay in the appendix for space and are cited from the proof ideas and §7. **Changes Made**: p.6-7, §7 p.9.

### EIC-W4: Dense notation, overloaded B
**Author Response / Changes Made**: S1 and S15.

### EIC-W5: Space goes to the derivable half
**Author Response / Changes Made**: S2; §4 also compressed (Fact 4.1 and Thm 4.2 statements to App. A.3).

### EIC-W6: Learned evidence incomplete
**Author Response / Changes Made**: S3.

### EIC-W7: Timeline and venue conventions
**Author Response / Changes Made**: S4.

### EIC Questions
- **Q1** (one-sentence practitioner takeaway): Under the exact field, label noise, label averaging, negative guidance and bounded guidance schedules do not change what a network is fitted to (only the weights of the training records), so any reduction in copying they bring in a trained model comes from the learned field's error, not from the target; only a signed three-field combination such as the conjunction changes the target's support, and only for conditions that conflict at a tie. This is now the content of §1 "What this means in practice" and the impact statement.
- **Q2** (estimate B for a trained model): Not done; the manuscript gives the inversion w > w_c ⟺ B > asinh(1/√w) and states that B is not estimated for any deployed sampler.
- **Q3** (discussion-period revision?): No. The paper targets a later cycle (ICLR 2027 or ICML 2027); no change markup is planned.
- **Q4** (move Fig. 3 and a Thm 5.4 proof idea at the expense of Thms 5.1-5.2): Yes, done (R3, R4, S2).

### EIC Minor Issues

| # | Reviewer Comment | Action Taken | Location |
|---|-----------------|--------------|----------|
| 1 | "conjunction" used in Fig. 1(e)/Table 1 before §5.5 | Fig. 1 caption: "this is the conjunction of compositional generation (Section 5.5)" | p.2 |
| 2 | Table 2 mixes "–" and bounds | Caption: "--: not counted" (TMLR caption says which networks were counted) | p.9 |
| 3 | Mixed style "appendix Table" vs "Table 6 in the appendix" | Unified to "appendix Table 6" in §5.5 | p.8 |

---

## Response to Reviewer 1 (Methodology)

### Strengths Acknowledged
We thank Reviewer 1 for the line-by-line check of the template and of Thms 5.1-5.4 and Prop 5.5, and for independently reproducing Table 15 at B = 1.

### R1-W1: Spectral checks use an uncertified proxy; two sinks uninformative
**Author Response / Changes Made**: S5 (flagged; certification left as TODO(author)).

### R1-W2: CIFAR-10 handoff without error bound
**Author Response / Changes Made**: S6 (labelled heuristic; bound left as TODO(author)).

### R1-W3: "exactly when" beyond the proved setting
**Author Response / Changes Made**: S7.

### R1-W4: Main text overstates certification
**Author Response / Changes Made**: S8.

### R1-W5: Genericity along w
**Author Response / Changes Made**: S9.

### R1-W6: Learned evidence thin
**Author Response / Changes Made**: S3. Unfinished runs and diverging trajectories are now in the Table 17 caption; the higher-dimensional claim is dropped to an anecdote.

### R1-W7: Proof mechanisms not in main text
**Author Response / Changes Made**: R3.

### R1 Questions
- **Q1** (mixed (ξ, η) second derivatives in Step 2 of Thm 5.4): The manuscript's Step 2 states that "second derivatives in (ξ, η) are O(β² e^{-cβ})", i.e. all second derivatives in the joint variables, mixed ones included, which is what Step 4 uses. No change.
- **Q2** (cubic barrier at a two-atom tie in a larger dataset): Not settled in the manuscript; the text now says w = w_c is open there (Table 6, §5.4), and a TODO(author) records the suggested route.
- **Q3** (sources within the possible shift at handoff): Not computed; TODO(author) in App. F.2.

### R1 Minor Issues

| # | Reviewer Comment | Action Taken | Location |
|---|-----------------|--------------|----------|
| 1 | Thm 5.3 stated for d = k = 1; say any two-atom dataset reduces to it | Not added (mathematical claim); TODO(author) next to Thm 5.3. Table 6 and Contribution 1 now say "for a two-atom training set". | source, before Eq. (21) |
| 2 | Face condition: point to \|S\| = 2 and relative-interior cases | Already stated in §5.4 ("holds when \|S\| = 2 or when z lies in the relative interior ... (Remark C.6)"); kept | p.7 |

---

## Response to Reviewer 2 (Domain)

### Strengths Acknowledged
We thank Reviewer 2 for confirming the 2026 positioning, the score-sum versus product-of-experts distinction, the novelty of the dichotomy and sign rule, and the up-front scope.

### R2-W1: Positive-prior regime not justified against CFG practice
**Author Response / Changes Made**: R2, R5 (delimited; hard-conditioning analysis not done).

### R2-W2: Conjunction of conflicting conditions; tuned h
**Author Response / Changes Made**: S10.

### R2-W3: Symmetry-breaking bifurcation
**Author Response / Changes Made**: S11.

### R2-W4: Missing references
**Author Response / Changes Made**: S12. The unverified search lead (Ambrogioni/Lucibello geometric memorisation) was not cited.

### R2-W5: Table 1 not a complete map
**Author Response / Changes Made**: S13.

### R2-W6: Liu & Zuazua v2
**Author Response / Changes Made**: S14.

### R2-W7: Nonstandard terminology
**Author Response / Changes Made**: S15. Terms kept but related to standard usage ("blend" = spurious attractor; related to mode interpolation).

### R2 Questions
- **Q1** (a deployed setting with positive priors on a common support; hard-conditioning conjunction): Positive priors arise when an identifying continuous conditioning signal is noised with a Gaussian during training, as in noise augmentation of a conditioning signal or the paper's CIFAR-10 inpainting (label = top half of the image) (§1). Standard CFG on shared class/text labels does not give them. The hard-conditioning conjunction and per-class supports are not analysed (TODO(author)).
- **Q2** (one example favoured by both conditions): At that tie the subtracted unconditional field is not intermediate, so Prop 5.5(a) gives midpoint probability zero for every w ≥ 0. Added to §5.5.
- **Q3** (sensitivity to per-pair h; range of B for a global h): With h = \|y^i − y^j\|/2 per pair, B = 1 for every pair; with a global h, B varies across pairs with the label distance. That configuration was not computed; stated in App. F.2 and §7.
- **Q4** (does Liu & Zuazua v2 cover more than two laws?): No. v2 treats "fixed convex and extrapolative combinations of two exact heat-flow scores"; it proves convergence to an equilibrium but does not identify which equilibria are reached or give basins. It anticipates the fixed-strength part of Thm 5.2 (with Jiang & Ma), as the paper already says, but not mixtures, BV schedules or the three-field blends.
- **Q5** (pitchfork language): Adopted (S11).

---

## Response to Reviewer 3 (Perspective)

### Strengths Acknowledged
We thank Reviewer 3 for crediting the stated scope, the proportionate privacy remarks, the testable hypothesis w_c ≈ 4e^{-2B}, and the reporting of negative and oracle results.

### R3-W1: No learned composition at image scale
**Author Response**: Option (b) taken: the paper is presented as a characterisation of the exact field (R1). Option (a), the trained CIFAR-10 U-Net conjunction, needs new GPU runs and was not done.
**Changes Made**: as R1.

### R3-W2: Covered regime is not the CFG training regime
**Author Response / Changes Made**: R2, R5; Table 1 caption names the regimes.

### R3-W3: Threat model for 2z − a_i
**Author Response / Changes Made**: S16.

### R3-W4: Auditor holds the training set
**Author Response / Changes Made**: S17.

### R3-W5: "No guarantee against replication"
**Author Response / Changes Made**: S18.

### R3-W6: Atomless ≠ non-replicating
**Author Response / Changes Made**: S19.

### R3-W7: Table 9 does not bear on composition
**Author Response / Changes Made**: S20.

### R3-W8: Fixed-step outcome
**Author Response / Changes Made**: S21.

### R3-W9: Inversion for B
**Author Response / Changes Made**: S22.

### R3-W10: Oracle columns
**Author Response / Changes Made**: S23.

### R3 Questions
- **Q1** (trained U-Net conjunction on CIFAR-10 pairs): Not run (no new experiments in this revision); the manuscript states the question is open.
- **Q2** (class-conditional data under hard conditioning): The manuscript does not cover it: every keep-the-atoms result for two or more fields and every blend result assume priors in P_N^+ on a common support; only single-field and guided hard conditioning at an identifying label (Thm 5.2(b), Fact 4.1(b)) and the fixed hard average (Eq. 11) are covered. Stated in §1, Table 1 caption and limitations; TODO(author) for an analysis.
- **Q3** (fixed-step endpoints in the supercritical regime): In the positive control of App. F.2, with the field coded in the blow-up coordinate, fixed-step RK4 ejects the trajectories from the tie and the 1% criterion flags no off-atom endpoint, except 0.049 at the midpoint at w = 1.1 w_c, 512 steps, gap 10⁻²; in the logit coding the apparent captures are a rounding effect. The manuscript does not test other configurations.
- **Q4** (B for text conditioning): No direct analogue; stated in §1. B is half the prior log-odds of the two tied records under the condition, so a text analogue would be the log-odds a condition assigns to the two records, which the paper does not define or estimate.

### R3 Minor Issues

| # | Reviewer Comment | Action Taken | Location |
|---|-----------------|--------------|----------|
| 1 | §7 does not mention Table 9 | §7 "Learned fields" now points to appendix Table 9 | p.9 |
| 2 | Impact statement: AND operator not covered | Added | p.10 |

---

## Response to Devil's Advocate

| # | Challenge | Response | Location |
|---|-----------|----------|----------|
| M1 | Exact-field-to-model bridge unsupported | Rescoped (R6); no finite-cutoff result added | §1, §6 |
| M2 | Threshold may be a label-noise artefact; hard conjunction | Delimited (R5); the DA's slope computation is recorded in a TODO(author) and not stated in the paper, since it would need a proof | §1, §5.1, source |
| M3 | No predictive value for trained samplers | Reframed (R1); oracle columns labelled (S23) | §1, Table 2 |
| M4 | Incremental reweighting half; scalar blend | S24; also moved the derivable statements out of the ICLR body (S2) | §1, §5.1, §5.4 |
| minor | "agree with every theorem"; CIFAR partly theory-derived; privacy reading exact-only; appendix-only objects | S8; S6; S16; R4 | §7, App. F.2, §1 |

---

## Change Log

### Page-by-Page Changes (ICLR build)

| Page (Original) | Page (Revised) | Section | Change Description |
|-----------------|---------------|---------|-------------------|
| p.1 | p.1 | Abstract | Rewritten: exact-field framing, regime, short sentences |
| p.1 | p.1 | §1 | Regression-target question; transfer statement; data-holder audience; regime paragraph |
| p.1-3 | p.2 | §1 Contributions | Qualified headline; v2 citation; non-triviality; "What transfers to a learned field" |
| p.2-3 | p.2 | §1 practice | Fixed-step outcome, inversion of B, threat model, copy detection |
| p.2 | p.2-3 | Fig. 1, Table 1 | Qualifier; regime and not-covered list in caption |
| p.3 | p.3 | §2 | Pavasovic, Garipov, Hinton; v2; trimmed AND/projective sentences |
| p.3 | p.4 | §3 | Terms paragraph |
| p.4-5 | p.4 | §4 | Fact 4.1 and Thm 4.2 summarised; statements to App. A.3 |
| p.5-6 | p.5 | §5.1-5.2 | Thms 5.1-5.2 summarised; statements to App. A.3; hard-conditioning sentence |
| p.7 | p.6 | §5.3 | Proof idea; mechanism figure (Fig. 2); pitchfork positioning |
| p.7 | p.7 | §5.4 | Proof idea; saddle with negative trace; genericity caveat |
| p.8 | p.8 | §5.5 | Conflicting conditions; projective composition; B disambiguation |
| p.8 | p.8 | §6 | Transfer limits; atomless ≠ non-replicating |
| p.9 | p.9 | Table 2, §7-9 | Oracle labels; certification wording; flagged rows; scoped limitations and conclusion |
| p.9-10 | p.10 | Statements | "Ethics statement" heading; copying literature; fixed-step; AND operator |
| App. | App. A.1-A.4, F | Appendix | Table 6 row; notation glossary; Table 9, 14, 17 captions; CIFAR handoff heuristic; d=8/32 anecdote |
| p.10-14 | p.10-14 | References | 4 new references |

### Length
- ICLR main text: 9 pages before and after (conclusion ends on p.9). Total pages: A_iclr 72 → 74, A_tmlr 76 → 77, A_arxiv 76 → 77.

---

## Closing Statement

We thank the panel. Not addressed in this revision, because they need new experiments or new mathematics: the quantitative bridge to trained samplers (R1 option a; R3-W1 option a), the hard-conditioning conjunction (R5 preferred remedy), a certified sink test (S5), a bound on the CIFAR-10 handoff (S6), completing the d = 8/32 grid and bootstrap intervals (S3), a copy-detection check of Table 9 (S20), and the d > 1 reduction sentence and the w = w_c case at general ties (S7, R1-Q2). Each is marked with a `% TODO(author)` comment in `paper_theory/main.tex` where it applies.
