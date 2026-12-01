# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

No closed profile artifact or replay validator exists in the current runtime, so the package stays uncalibrated. No candidate profile or profile named in prose upgrades it. Every seat is also `NOT_CALIBRATED`.

## Manuscript Information

- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Field**: Theory of generative models (conditional flow matching, memorisation of the exact empirical field)
- **Manuscript ID**: not available
- **Decision Date**: 2026-11-30
- **Review Round**: 2. The previous panel met on 2026-11-24. The author response is dated 2026-11-25, with further changes up to 2026-11-30.
- **Venue criteria**: `criteria_binding_unavailable`. No venue target was confirmed by the author, so all five cards disclose an unbound run, and this package makes no claim about fit to any venue.

## Review Panel Provenance (#540/#740)

**Provenance artifact failure.** The typed `review-panel-provenance/1.0` artifact could not be built. The plugin's own builder rejected the installed contract template because its raw-byte digest had drifted from the pinned value. This is an infrastructure fault, not a seat failure. As the protocol requires, the typed block below records the invalid/unknown state and sets every axis to `unknown`. It does not fabricate a clean block.

- **Typed artifact**: not built (builder rejected the contract template: raw-byte digest differs from the pinned value)
- **Artifact SHA-256**: unknown
- **Panel ID**: unknown (the dispatcher's input names `paperA-2026-11-30`; that name is not replay-validated)
- **Normalized manifest SHA-256**: unknown
- **Execution topology SHA-256**: unknown
- **Fresh-context scope**: `within_panel_attempt_only`. This scope does not compare retries or prior rounds.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| R1 | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| R2 | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| R3 | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| DA | unknown | unknown | unknown | unknown | unknown | unknown | unknown |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | unknown |
| Within-panel invocation-context separation | unknown |
| Blind to peer outputs | unknown |
| Model-family distinct | unknown |
| Provider distinct | unknown |
| Human-reviewer distinct | unknown |

- **Binary independence claim**: Not computed. Persona or role diversity proves only `role_separated`, so the panel is not described as independent.
- **Correlated-error disclosure (typed state)**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.

**Execution facts reported by the dispatching session.** These are untyped and not replay-validated, so they do not change the typed axes above.

- All five seats ran on one model family (`claude`, provider `anthropic`). Each ran in its own subagent context (EIC `subagent-a7d8782a0456fa44e`, R1 `subagent-a0ade917bd53d8c77`, R2 `subagent-aba3528eff4d04167`, R3 `subagent-ac8b9bec4639041bb`, DA `subagent-ae928a54a0d87dcf6`) and could not see any peer output.
- Each seat ran Phase 1 and Phase 2 in a single agent context. Its Phase 1 was written and linted before it opened the manuscript.
- One earlier domain-seat dispatch failed the Phase 2 finding grammar because it used H4 headings. It was discarded, and a fresh domain seat with a new context replaced it. This synthesis did not read or use the discarded attempt.
- **Same-family correlated-error disclosure**: All model-executed review seats used one model family; role separation does not remove correlated-error risk. Agreement between seats in this letter (for example a CONSENSUS-3) is therefore weaker evidence than agreement between independent human referees.

---

## Mechanical Synthesis (sprint contract `reviewer/reviewer_full/v2`)

Role-scoped scoring matrix. Only assessed scores from eligible seats are included.

| Dimension | Priority | Eligible seats | Assessed scores | Worst |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | methodology=warn | warn |
| D2 domain_accuracy | mandatory | domain | domain=warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | da=warn, methodology=warn | warn |
| D4 cross_disciplinary_relevance | high | perspective | perspective=warn | warn |
| D5 writing_and_structure | normal | eic | eic=warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | eic=warn | warn |

Failure conditions:

- F1 (any mandatory dimension has a fatal block; quantifier any): not fired. No seat declared a block.
- F2 (any mandatory dimension scores 'block'; quantifier any): not fired. No dimension is at block.
- F3 (two or more mandatory dimensions score 'warn' or worse; quantifier majority): **fired**. D1 (n=1, owner at warn), D2 (n=1, owner at warn), D3 (n=2, both seats at warn, which meets the majority of 2) and D6 (n=1, owner at warn) each meet the per-dimension quantifier. That makes four mandatory dimensions, so "two or more" holds.
- F4 (any high-priority dimension scores 'block'; quantifier any): not fired. D4 is at warn.
- F5 (any dimension scores 'warn' or worse; quantifier any): **fired**.
- F0 (every dimension scores 'pass'; quantifier all): not fired.

Precedence: of the fired conditions, F3 has the highest severity (70). Its action is major revision.

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

The Devil's Advocate CRITICAL table is empty, so no DA-CRITICAL adjudication is required. The DA filed four MAJOR findings (M1 to M4). They are handled below with the other findings.

Cross-model blind decision check: `ARS_CROSS_MODEL` was not set for this run, so the check did not run.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for the revised manuscript "Which Interventions Keep a Conditional Flow on Its Training Set?". Five role-separated review seats assessed it:

- a Journal-Fit Reviewer (EIC), acting as an action editor for generative-model theory;
- R1, the methodology seat: an applied mathematician working on non-autonomous ODEs and Lyapunov–Perron methods;
- R2, the domain seat: diffusion and flow-matching theory;
- R3, the perspective seat: privacy, extraction and replication audits;
- a Devil's Advocate (DA).

Their execution provenance is reported above and is not reduced to an independence claim. All five are model personas of one model family. No venue target was confirmed, so this letter makes no venue-fit claim.

### Decision: Major Revision

The decision is mechanical (condition F3): four mandatory dimensions (D1 methodology rigour, D2 domain accuracy, D3 argumentative coherence, D6 contribution) are each at warn. No seat scored any dimension at block, and no seat found an error that changes the statement of a theorem.

### Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|----------|------|---------------|------------|
| Journal-Fit Reviewer (EIC) | Action editor, generative-model theory | Not issued: sprint v2 cards carry dimension scores only (D5=warn, D6=warn) | Per finding only (3 to 5) |
| Reviewer 1 | Methodology: ODEs, invariant manifolds, stiff numerics | Not issued (D1=warn, D3=warn) | Per finding only (3 to 5) |
| Reviewer 2 | Domain: diffusion and flow-matching theory | Not issued (D2=warn) | Per finding only (3 to 4) |
| Reviewer 3 | Perspective: privacy and replication audits | Not issued (D4=warn) | Per finding only (3 to 5) |
| Devil's Advocate | Fixed adversarial seat | N/A — findings only (D3=warn) | N/A — per-finding only |

### Weakness Sub-Claim Inventory (Step 1b)

Each row records one reviewer's position on one sub-claim. Severity and confidence are carried over from the cards unchanged. DA positions are listed for traceability but are not counted toward consensus. "Recurs" marks a sub-claim that maps to an item from the 2026-11-24 round.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | Causal claim about trained networks in the first practice bullet (recurs: round-1 R2, S7) | EIC | raised | EIC W1, text: §1 practice, first bullet | major | 4 |
| SC-1 | same | R2 | corroborated | R2 W5 | major | 4 |
| SC-1 | same | R3 | corroborated | R3 W2 | major | 4 |
| SC-1 | same | DA | corroborated (outside count) | DA M1 | major | 4 |
| SC-2 | Spectral criterion and "explicit threshold" stated without hypotheses (recurs: round-1 S4) | EIC | raised | EIC W2 | minor | 4 |
| SC-2 | same | DA | corroborated (outside count) | DA minor issue (b) | [SEVERITY-SOURCE: letter-fallback] minor | [CONFIDENCE-SOURCE: report-level] n/a |
| SC-3 | Contribution 4 frames Prop. 6.1(a) as specific to blends (recurs: round-1 R7) | EIC | raised | EIC W3 | minor | 4 |
| SC-3 | same | R2 | corroborated | R2 W9 | minor | 4 |
| SC-4 | Figure 6(a) cites nonexistent result numbers | EIC | raised | EIC W4 | minor | 5 |
| SC-4 | same | R1 | corroborated | R1 W8 | minor | 5 |
| SC-4 | same | R3 | corroborated | R3 W7 | minor | 5 |
| SC-4 | same | DA | corroborated (outside count) | DA minor issue (a) | [SEVERITY-SOURCE: letter-fallback] minor | [CONFIDENCE-SOURCE: report-level] n/a |
| SC-5 | Practical claims rest on appendix-only Props. B.5 and D.1 | EIC | raised | EIC W5 | minor | 4 |
| SC-6 | "Guidance strengths used in practice exceed" w_c (recurs: round-1 R2) | EIC | raised | EIC W6 | minor | 3 |
| SC-6 | same | R3 | corroborated | R3 W3 | minor | 4 |
| SC-6 | same | DA | corroborated (outside count) | DA minor issue (c) | [SEVERITY-SOURCE: letter-fallback] minor | [CONFIDENCE-SOURCE: report-level] n/a |
| SC-7 | Order of constant choices in Step 4 of the proof of Thm. 5.5 | R1 | raised | R1 W1 | minor | 4 |
| SC-8 | Step 4 claim stated for the ϱ-ball, proved for the ϱ/2-ball | R1 | raised | R1 W2 | minor | 5 |
| SC-9 | Constant c of the off-tie bound left implicit | R1 | raised | R1 W3 | minor | 4 |
| SC-10 | Summary sentences state a universal three-field necessity result | R1 | raised | R1 W4 | minor | 4 |
| SC-10 | same | DA | corroborated (outside count; higher severity) | DA M2 | major | 4 |
| SC-11 | Thm. 5.3(c) hypothesis stated on [0,1) although "reversed early" schedules are cited as covered | R1 | raised | R1 W4 | minor | 4 |
| SC-12 | Null counts at predicted sinks reported as agreement (Tables 5 and 14) | R1 | raised | R1 W5 | minor | 4 |
| SC-13 | Bounded-profile readout \|ξ\| < 5 not certified | R1 | raised | R1 W5 | minor | 4 |
| SC-14 | Fixed-step stress test counted as corroboration (recurs: round-1 R3) | R1 | raised | R1 W6 | minor | 4 |
| SC-15 | ROS2 settings under-specified | R1 | raised | R1 W7 | minor | 4 |
| SC-16 | Learned occupancy compared with exact limit probabilities; off-tie network not converged | R1 | raised | R1 W7 | minor | 4 |
| SC-17 | No quantitative bound for the CIFAR-10 two-atom handoff | R1 | raised | R1 W9 | minor | 3 |
| SC-18 | Delta over Liu & Zuazua (2026) rests on a "two laws" restriction (recurs: round-1 S10) | R2 | raised | R2 W1 | major | 3 |
| SC-18 | same | EIC | disputed (existence: calls the §2 positioning honest) | EIC S4 | — (strength) | — |
| SC-19 | Contribution 1 and the abstract do not say the two-field results are partly known | R2 | raised | R2 W2 | minor | 4 |
| SC-20 | Table 17 has no tie-centred arm, so the d = 8/32 runs cannot test the mechanism | R2 | raised | R2 W3 | major | 4 |
| SC-21 | Learned-network claims (abstract, Contribution 4) not scoped to d ≤ 2 with a supplied tie | R2 | raised | R2 W3 | major | 4 |
| SC-21 | same | EIC | disputed (severity: same remedy, rated Minor) | EIC W3 | minor | 4 |
| SC-22 | "Reliably" in the abstract overstates the d ≤ 2 evidence | R2 | raised | R2 W4 | minor | 4 |
| SC-23 | CIFAR-10 departure left unexplained; Bonnaire et al. timescale not used (recurs: round-1 S6) | R2 | raised | R2 W6 | minor | 3 |
| SC-24 | Cao et al. (2026) discussed only in the appendix | R2 | raised | R2 W7 | minor | 3 |
| SC-25 | State-dependent AND operators not marked as outside the theory | R2 | raised | R2 W8 | minor | 4 |
| SC-26 | Empirical compositional-generalisation literature missing | R2 | raised | R2 W10 | minor | 3 |
| SC-27 | "Not two-image blends" (Table 9) tests midpoints only and conflicts with the leakage argument (recurs: round-1 R5) | R3 | raised | R3 W1 | major | 4 |
| SC-28 | Dual-use claim that guidance concentrates the endpoint law is not proved (recurs: round-1 S9) | R3 | raised | R3 W4 | minor | 4 |
| SC-29 | Knowledge and access model implicit and scattered (recurs: round-1 R6) | R3 | raised | R3 W5 | minor | 5 |
| SC-30 | The ρ/√M endpoint-noise recovery rate is not established (recurs: round-1 S8) | R3 | raised | R3 W6 | minor | 3 |
| SC-30 | same | EIC | disputed (existence: cites the rate as content of Prop. D.1) | EIC W5 | minor | 4 |
| SC-31 | Blend-leakage algebra stated only for the exact two-atom midpoint | R3 | raised | R3 W8 | minor | 4 |
| SC-32 | Field count presented as the organising variable; the abstract files positive mixtures under "Two fields" | DA | raised (DA-only) | DA M3 | major | 4 |
| SC-32 | same | EIC | disputed (severity: "a slightly loose summary", not a defect in a theorem) | EIC body, "Central claims within the stated scope" | — (prose) | — |
| SC-33 | "Only reweight" holds only in the cutoff limit and is not uniform in h | DA | raised (DA-only) | DA M4 | major | 3 |

### Consensus Analysis

#### Points of Agreement (Consensus)

**[CONSENSUS-4]**: none.

**[CONSENSUS-3]**:
1. **SC-1: the first practice bullet makes an unproved causal claim about trained networks.** EIC W1, R2 W5 and R3 W2 all rate this Major; R1 does not mention it. DA M1 makes the same point independently. The bullet says the reduction of copying that Somepalli et al. (2023a) report "comes from the error of the learned field, not from the knob". The theorems concern only the exact field. The paper's own CIFAR-10 networks do not follow the exact reference. The cited study uses text captions, which lie outside the positive-prior setting. EIC notes that this is a regression: the 2026-11-25 response reported the hedge as restored (round-1 S7), and a later rewrite removed it.
2. **SC-4: Figure 6(a) cites result numbers that do not exist** ("Thm 4.4", "Cor 5.5", "Prop 5.13(b)", "Thm 5.8(b)"). EIC W4, R1 W8 and R3 W7 raise it; R2 does not mention it. DA minor issue (a) also flags it. This is new in this round.

**Corroborated findings (two non-DA seats, no conflict):**
- SC-3 (EIC W3, R2 W9). Proposition 6.1(a) excludes atoms of every kind, not only blends, so Contribution 4 suggests an asymmetry that the proposition does not contain. EIC notes this reverts the round-1 R7 retitling to "a diagnostic".
- SC-6 (EIC W6, R3 W3, with DA minor issue (c) in support). "Guidance strengths used in practice exceed it" compares an exact-field, label-prior threshold with deployed text-conditioned samplers whose B is undefined.

**Agreed strengths (recorded so they survive revision).**
- The three-field threshold w_c = 1/sinh²B, the spectral criterion and the intermediate-field sign rule are new. EIC S3, R2 S1 and the DA's "what the paper genuinely does well" say so.
- R1 checked the proofs of Theorems 5.1–5.5 and Propositions 5.6 and 6.1 line by line and found no error that changes a statement (R1 summary, S1, S5, S6).
- The four GRIM-style receipts R1 recomputed from Table 14 and Appendix E.2 are all consistent (AR1–AR4).
- The prior-work accounting in Appendix B.1 and Table 8 is candid (EIC S4, R2 S2).
- The practice paragraph now opens with its exact-field scope (EIC S5, R3 S1).
- The Limitations section is specific (EIC S1).

**Single-reviewer findings (one non-DA seat, no conflict).** These are judged on their own criterion and evidence: SC-5, SC-7, SC-8, SC-9, SC-10 (with DA M2 in support), SC-11 to SC-17, SC-19, SC-20, SC-22 to SC-29 and SC-31. **DA-only findings**: SC-32 (in dispute, see below) and SC-33.

#### Points of Disagreement

**Disagreement 1: the delta over Liu & Zuazua (2026) (SC-18)**
- **R2 view (W1, Major, confidence 3)**: Section 2 describes Liu & Zuazua (2026, Theorem 2.5, v2) as covering "a mixture or guidance of the scores of two finite atomic laws". The public arXiv abstract mentions "convex or extrapolative combinations" with no two-component restriction. If any finite combination is allowed, then convergence for finite mixtures (Thm. 5.1) and for the three-field composite is already covered. The delta then narrows to the positive-probability classification, arbitrary mixing measures and schedules.
- **EIC view (S4)**: Section 2 positions the paper honestly against the closest convergence theorems. The DA's Observations call the comparison "careful about what is and is not new".
- **Disagreement type**: existence disagreement.
- **Editor's resolution**: unresolved dissent. The author must address it.
- **Resolution rationale**: Domain accuracy is R2's role, but R2 checked only the arXiv abstract, and neither EIC nor the DA states that they read the full theorem. No seat has the evidence to settle what Theorem 2.5 assumes. The panel does not resolve the point. The author must quote the exact hypotheses of Theorem 2.5 (v2) on the number and signs of components and restate the delta if more than two are allowed (roadmap R4). Both sides agree that the classification results stay new either way (R2 W1: "That delta is still real").

**Disagreement 2: the scope and severity of the learned-network claims (SC-21)**
- **R2 view (W3, Major)**: no d = 8/32 arm in Table 17 has the tie-centred input, only 10 of 27 runs finished, and the networks fail away from the tie as well. The abstract and Contribution 4 should therefore be restricted to d ≤ 2.
- **EIC view (W3, Minor)**: the learned-network evidence is d ≤ 2 with the tie supplied in advance, so Contribution 4 should be retitled as a diagnostic that keeps those qualifiers.
- **DA view (minor issue (d), outside count)**: the abstract's scoping to low dimension is appropriate, but the conclusion should keep that scope.
- **Disagreement type**: severity disagreement, with the same direction of remedy.
- **Editor's resolution**: the narrowing that both seats request is required (roadmap R5). Severity is carried over from each seat unchanged.
- **Resolution rationale**: Expertise comes first, and placing learned-field evidence against the exact field is a domain question. R2's concrete evidence from Table 17 (no tie-centred arm; off-atom, off-midpoint fractions up to 0.99) is not contradicted by any seat. EIC and the DA agree on the remedy.

**Disagreement 3: whether the endpoint-noise rate ρ/√M is established (SC-30, related to SC-5)**
- **EIC view (W5)**: the ρ/√M recovery rate is part of Proposition D.1. It should be stated informally in the main text, with its hypotheses.
- **R3 view (W6)**: the rate is not derived anywhere. Repeated queries return different records, so recovery needs a clustering step.
- **Disagreement type**: existence disagreement.
- **Editor's resolution**: R3's reading stands. EIC's request still applies.
- **Resolution rationale**: Evidence comes first. As both seats cite it, Proposition D.1 gives the endpoint law as a mixture of N(a_i, ρ²I) components, Eq. (32). The text before it says only that the nearest atom recovers the source "with high probability" for small noise. No rate appears. The author should either derive the rate under an explicit clustering condition or state it qualitatively (S21), and give a main-text statement of Prop. D.1 (S3).

**Disagreement 4: field count as the organising variable (SC-32)**
- **DA view (M3, Major)**: positive mixtures of any number of fields stay on the atoms (Thm. 5.1), and two fields blend under hard conditioning (Eq. 12). What decides the outcome is the sign pattern under strict positivity (Prop. 5.6). The abstract files "positive mixtures of fields" under "Two fields", which is internally inconsistent. The DA's remedy is to reframe the title, abstract and contributions around signed combinations.
- **EIC view (review body)**: "The two-versus-three counting is a slightly loose summary." Section 5.5, Prop. 5.6 and the Figure 6 legend state the precise rule, and "none of these is a defect in a theorem".
- **Disagreement type**: severity and remedy disagreement. Both seats agree on the facts.
- **Editor's resolution**: in part. Fixing the internal inconsistency in the abstract and contribution list is required (R7). A full retitle around signed combinations is left to the author, who must explain the choice in the response.
- **Resolution rationale**: Both seats accept that a positive mixture of many fields stays on the atoms, which is exactly what makes filing it under "Two fields" inconsistent. Whether the count should remain the organising frame is a presentation choice that the evidence does not settle, so the author decides it.

**Severity note, not a dispute among the four scoring seats (SC-10).** R1 W4 (Minor) and DA M2 (Major) ask for the same restriction of the Section 5.5 and practice-bullet necessity sentences to the classes actually proved. Both seats call the two-versus-three dichotomy the central thesis. The item is made must-fix (R3) at R1's carried-over severity, with DA M2 recorded alongside.

### Decision Rationale

Under the sprint contract the decision is mechanical. F3 fires because four mandatory dimensions sit at warn, and its action is major revision. No block or fatal block was declared, and the DA's CRITICAL table is empty.

The reports explain why the revision is substantial although the mathematics holds. R1 verified the core proofs line by line and found nothing that changes a statement. R1's D1 concerns (W1–W3: the order of constants in the Lyapunov–Perron step, a ϱ versus ϱ/2 mismatch, an implicit constant c) are presentation repairs in the proof of Theorem 5.5. The decision-bearing problems lie in three places.

1. **The inferential layer between theorems and practice (D3, D4).** Three seats and the DA reject the causal attribution about trained networks in the first practice bullet (R1). R1 and the DA find the universal three-field necessity sentence broader than what is proved (R3). The DA shows that the field-count headline sits inconsistently with Theorem 5.1 (R7), and that the "only reweight" conclusion is a cutoff limit that is not uniform in h (R8). Several of these are regressions: wording that the 2026-11-25 response reported as fixed (round-1 S4, S7, R7) is missing again in this version (EIC review body).
2. **Positioning and the learned-network evidence (D2, D6).** The delta over Liu & Zuazua (2026) needs to be checked against the actual theorem (R4). The learned-network claims should be scoped to the d ≤ 2, supplied-tie evidence (R5).
3. **The privacy measurement (D4).** The "not two-image blends" result tests only midpoints. That does not match the paper's own blend-leakage argument (R6).

Accept or Minor Revision is not available, because F3 fired. Reject would need a fatal block, and none was declared. Every item can be repaired by rewording, rescoping or small analyses on existing runs. No new theorem is required. Because R4, R5 and R6 change contribution claims and evidence readings, the revision should be reviewed again.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | The first practice bullet attributes reduced copying in trained networks to learned-field error. This is a causal claim that no theorem or experiment in the paper tests. | EIC, R2, R3, DA | text: §1 What this means in practice, first bullet "examples, so a reduction of copying in trained networks (Somepalli et al., 2023a) comes from the error" | R1 (REV-1) |
| R3 | The two-versus-three necessity sentence claims more than Theorems 5.1 and 5.3 cover. | R1, DA | text: Section 5.5, final paragraph "an exact sampler leaves the training atoms with positive probability only when it" | R3 (REV-10) |
| R4 | The delta over Liu & Zuazua (2026) depends on a "two laws" restriction that the panel could not verify. | R2 (EIC disputes) | text: §2 Convergence of the flow "or guidance of the scores of two ﬁnite atomic laws with a constant weight" | R4 (REV-16) |

---

## Part 2: Revision Roadmap

`schema_version: revision-roadmap/1.0`. The rows below are the reviewer-owned core, kept in immutable source order: EIC, then R1, R2, R3 and DA, and by finding number within each seat. REV-n is that source-order index. R-n and S-n are transport references filtered by obligation class. None of these numbers is a rank or a work order. This run did not generate the machine JSON core or a block manifest, so `proposed_targets` are given as section locators, and this table is the roadmap of record. Author triage belongs in the separate sidecar.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|--------------|--------------|----------|-----------------|------------|----------------|------------------|------------|---------------------|
| R1 | REV-1. Remove the causal attribution in the first practice bullet. State that under the exact field the knobs only reweight, so an observed reduction in trained models is not explained by the exact field. Optionally test it against training length on existing checkpoints. | SC-1 | major | text: §1 What this means in practice, first bullet "examples, so a reduction of copying in trained networks (Somepalli et al., 2023a) comes from the error" | 4 — reading against the paper's own scope statement (EIC); cited generalisation literature (R2); memorisation-mitigation expertise (R3) | EIC, R2, R3, DA | must_fix | sentence: §1 practice paragraph, first bullet | blocks_acceptance: D3 |
| R2 | REV-4. Regenerate Figure 6(a) with the current result numbers, and check every figure label against the numbered statements. | SC-4 | minor | figure: Figure 6(a), right column — theorem labels "Thm 4.4", "Cor 5.5", "Prop 5.13(b)", "Thm 5.8(b)" | 5 — direct comparison with the numbered results | EIC, R1, R3 | must_fix | other: Figure 6 source file | blocks_acceptance: D5 |
| R3 | REV-10. Restrict the §5.5 closing sentence and the matching practice bullet to the classes proved: fixed coefficients, nonnegative bounded schedules of bounded variation, and fixed-Π positive mixtures. | SC-10 | minor (DA M2: major) | text: Section 5.5, final paragraph "an exact sampler leaves the training atoms with positive probability only when it" | 4 — direct comparison of statements with proofs | R1, DA | must_fix | sentence: §5.5 final paragraph; §1 practice bullet | blocks_acceptance: D3 |
| R4 | REV-16. Quote the exact hypotheses of Liu & Zuazua (2026, v2) Theorem 2.5 on the number and signs of components. If more than two are allowed, restate the delta (positive-probability classification, mixing measures, schedules) in §2 and Table 8. | SC-18 | major | text: §2 Convergence of the flow "or guidance of the scores of two ﬁnite atomic laws with a constant weight" | 3 — checked against the arXiv abstract only | R2 | must_fix | section: §2 Convergence paragraph; Table 8; Appendix B.1 | blocks_acceptance: D2 |
| R5 | REV-18. Scope the learned-network claims in the abstract, Contribution 4 and the conclusion to d ≤ 2 with the tie supplied in advance. Either add a tie-centred-input arm at d = 8/32, or present Table 17 as a negative sanity check. Disambiguate the cfm_x_a label. | SC-20, SC-21 | major (EIC W3: minor) | table: Table 17 — only "velocity" and "data (cfm_x_a)" rows, no tie-centred-input arm; off-atom, off-midpoint fraction up to 0.99 (velocity, d = 32, 10wc) | 4 — direct reading of Table 17, §7 and Appendix E.2 | R2, EIC | must_fix | section: Abstract; §1 Contribution 4; §7; Table 17; Conclusion | blocks_acceptance: D2 |
| R6 | REV-24. Rename the Table 9 result to what was measured ("not near pair midpoints"). Add a two-image test with a free weight (projection onto pair segments, with residual and fitted c). State that the leakage status of off-support trained-model samples is not assessed. | SC-27 | major | table: Table 9 (Appendix E.1), caption and the "pair midpoint" and "hull" columns | 4 — replication-audit criteria and similarity metrics for image models | R3 | must_fix | re_analysis: Table 9 off-support CIFAR-10 samples; §7; §1 practice paragraph | blocks_acceptance: D4 |
| R7 | REV-29. Remove the inconsistency in the headline framing: do not file positive mixtures of many fields under "Two fields" in the abstract and contributions, and present the count rule as a corollary of the sign rule under strict positivity. A full retitle is the author's choice and must be explained in the response. | SC-32 | major | text: Abstract "Two ﬁelds only reweight the training examples: positive mixtures" | 4 — comparison of the abstract with Thm. 5.1 and Eq. 12 | DA | must_fix | section: Abstract; §1 Contributions | blocks_acceptance: D3 |
| R8 | REV-30. Either bound the near-midpoint mass at a positive cutoff as a function of h and B, or state explicitly that "only reweight" and the practice claims that depend on it hold only in the cutoff limit, which is not uniform in h. | SC-33 | major | figure: Figure 9(b) — at h = 0.05 and 0.2 the field-average source is still at the tie at the cutoff | 3 — heuristic scaling argument from the stated profile equation | DA | must_fix | section: §1 practice paragraph; §5.1; §8 Limitations | blocks_acceptance: D3 |

### Required Item Details

**R1: Causal claim about trained networks in the first practice bullet**
- **Problem**: The bullet states as fact that the reduction of copying in trained networks "comes from the error of the learned field, not from the knob". The paper proves only exact-field reweighting. Its own trained networks do not follow the exact reference. The sentence also contradicts the paragraph's opening scope statement.
- **Source**: EIC W1; R2 W5; R3 W2; DA M1. This recurs from round-1 S7 and R2, where the hedge was reported added and later removed.
- **Requirement**: Rephrase along the lines the four seats suggest: "under the exact field these knobs only reweight records, so any reduction in trained networks is not explained by the exact field". Alternatively, test the hypothesis on existing checkpoints.
- **Acceptance criteria**: No sentence in the abstract, introduction, conclusion or Broader impact attributes a cause in trained networks to learned-field error without a hedge or a test.

**R2: Stale result numbers in Figure 6(a)**
- **Problem**: The right column cites "Thm 4.4", "Cor 5.5", "Prop 5.4, Thm 5.6", "Cor 5.7", "Prop 5.13(b)" and "Thm 5.8(b)", none of which exists in this version. The caption says "the cited theorem forces zero".
- **Source**: EIC W4; R1 W8; R3 W7; DA minor issue (a).
- **Requirement**: Regenerate the figure with the current numbering, or use symbolic labels that the build updates.
- **Acceptance criteria**: Every result label in Figure 6, and in every other figure, names a result that exists in the manuscript and supports the stated row.

**R3: Necessity sentence broader than the theorems**
- **Problem**: Section 5.5 and the practice bullet state that an exact sampler with positive priors leaves the atoms only when it combines three or more fields. Time-varying two-field combinations whose coefficient changes sign, or whose mixture weight varies in time, are not covered. Section 8 itself lists sign-changing schedules as not covered.
- **Source**: R1 W4 (Minor); DA M2 (Major).
- **Requirement**: Add "for fixed coefficients, or nonnegative bounded schedules of bounded variation" (and fixed-Π positive mixtures) to both sentences.
- **Acceptance criteria**: Each necessity statement in §1 and §5.5 names exactly the intervention classes that Theorems 5.1 and 5.3 prove.

**R4: Delta over Liu & Zuazua (2026)**
- **Problem**: The related-work paragraph limits Liu & Zuazua (2026, Theorem 2.5, v2) to two finite atomic laws. The arXiv abstract, which is all R2 checked, states no such restriction. EIC regards the positioning as honest. The panel could not resolve the point.
- **Source**: R2 W1, disputed by EIC S4 (Disagreement 1).
- **Requirement**: Quote the exact hypotheses of their Theorem 2.5 on the number and signs of components. If more than two are allowed, restate the delta and revise Table 8.
- **Acceptance criteria**: §2 and Table 8 quote the hypotheses of Liu & Zuazua (2026, v2) Theorem 2.5, and the stated delta is consistent with them.

**R5: Scope of the learned-network evidence**
- **Problem**: Table 17 has no tie-centred-input arm. Only 10 of 27 runs finished, and the networks fail away from the tie as well. Yet the abstract and Contribution 4 present the learned-field mechanism without the d ≤ 2 and supplied-tie qualifiers.
- **Source**: R2 W3 (Major); EIC W3 (Minor, on the scope of Contribution 4); DA minor issue (d). This recurs from round-1 R7.
- **Requirement**: Restrict the abstract sentence, Contribution 4 and the conclusion to d ≤ 2 with a supplied tie, or add a tie-centred arm at d = 8/32. Disambiguate cfm_x_a.
- **Acceptance criteria**: Every learned-network claim in the front matter and conclusion names the dimension and the supplied-tie condition, and Table 17 is described as what it can test.

**R6: Off-support CIFAR-10 samples and blend leakage**
- **Problem**: "Not two-image blends" checks only closeness to pair midpoints and the label average. A weighted pair combination c a_i + (1 − c) a_j leaks by the same algebra the paper uses. The off-support label also relies on a single-record ratio criterion of the kind the practice section says misses blends.
- **Source**: R3 W1. This recurs from round-1 R5: the midpoint count was added, but it tests midpoints only.
- **Requirement**: Rename the result, add the free-weight pair-segment test, and say in the practice section that the leakage status of these samples is not assessed, unless the new test assesses it.
- **Acceptance criteria**: Table 9 reports the fraction of off-support samples within threshold of some pair segment with a free weight, and its caption claims no more than the tests measure.

**R7: Field-count framing in the abstract and contributions**
- **Problem**: The abstract files "positive mixtures of fields" under "Two fields", yet Theorem 5.1 covers positive mixtures of any number of fields. The operative condition is the sign pattern under strict positivity (Prop. 5.6).
- **Source**: DA M3; EIC review body, which judges it "a slightly loose summary" (Disagreement 4). This continues the counting-rule concern of the round-1 DA.
- **Requirement**: Make the abstract and the contribution list consistent with Theorem 5.1 and Proposition 5.6. Whether to retitle around signed combinations is the author's decision, and the response must explain it.
- **Acceptance criteria**: The abstract and contribution list state no count-based rule that Theorem 5.1 or Eq. (12) contradicts, and they name the sign condition as the operative one.

**R8: The cutoff limit and non-uniformity in h**
- **Problem**: The "only reweight" conclusion holds as ε → 0 at fixed h. At h = 0 the same average blends, and Figure 9(b) shows field averages still at the tie at the cutoff for h = 0.05 and 0.2. The practice claims rest on an order of limits that a sampler with a positive cutoff does not take.
- **Source**: DA M4. The DA marks its own scaling argument as heuristic and unverified.
- **Requirement**: Either bound the near-midpoint mass at a positive cutoff in terms of h and B, or state explicitly in the practice paragraph and Limitations that these conclusions are limit statements, not uniform in h.
- **Acceptance criteria**: Every practice-facing "only reweight" or "no guarantee" statement either carries a finite-cutoff bound or is explicitly labelled as a cutoff-limit statement with the small-h caveat.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|--------------|--------------|----------|-----------------|------------|----------------|------------------|------------|---------------------|
| S1 | REV-2. Add "at hyperbolic profiles (generic in the priors)" and the face condition to the spectral claim in the abstract and Contribution 2, and write "an explicit threshold in symmetric configurations". This recurs from round-1 S4, where the fix was reported but has since been lost. | SC-2 | minor | text: §1 Contributions, item 2 "a spectral test decides this in any dimension" | 4 — wording compared with Thm. 5.5 | EIC, DA | should_fix | sentence: Abstract; §1 Contribution 2 | improves_dimension: D6 |
| S2 | REV-3. State Prop. 6.1(a) as "no atom of any kind", and retitle Contribution 4 "A diagnostic for learned fields". This recurs from round-1 R7. | SC-3 | minor | text: §1 Contributions, item 4 "A network with integrable Lipschitz bounds puts no mass on a blend" | 4 — reading of Prop. 6.1 | EIC, R2 | should_fix | sentence: §1 Contribution 4 | improves_dimension: D6 |
| S3 | REV-5. Give one-sentence informal statements of Prop. B.5 and Prop. D.1, with their hypotheses, at first use in the main text. | SC-5 | minor | text: §1 What this means in practice "Moving the support needs a mechanism such as endpoint noise" | 4 — main-text citations checked against where each result is stated | EIC | should_fix | sentence: §1 practice paragraph; §5.3 | improves_dimension: D5 |
| S4 | REV-6. Restrict "guidance strengths used in practice exceed it" to exact fields with well-separated conditions, and say that whether trained samplers realise the blend is open. This recurs from round-1 R2. | SC-6 | minor | text: §1 What this means in practice, third bullet "so guidance strengths used in practice exceed it" | 3–4 — inference strength (EIC 3); deployment practice (R3 4) | EIC, R3, DA | should_fix | sentence: §1 practice paragraph, third bullet | improves_dimension: D4 |
| S5 | REV-7. Fix the cut-off χ first, name C₁, and state the order of δ, ϱ and T together with their coupling to Step 2. | SC-7 | minor | text: Appendix B.7, proof of Theorem 5.5, Step 4 "after shrinking δ it is a contraction" | 4 — Lyapunov–Perron expertise | R1 | should_fix | section: Appendix B.7 Steps 4–5 | improves_dimension: D1 |
| S6 | REV-8. State the Step 4 claim for the ϱ/2-ball, or make the cut-off the identity on the ϱ-ball, and align Step 7. | SC-8 | minor | text: Appendix B.7, proof of Theorem 5.5, Step 4 "This proves the claim with ϱ/2 in place of ϱ" | 5 — direct reading | R1 | should_fix | sentence: Appendix B.7 Steps 4 and 7 | improves_dimension: D1 |
| S7 | REV-9. Make the constant c explicit: any c < δ_min/2 after a time τ_c that depends on the trajectory, fixed c = δ_min/4 in Step 10, and K-dependence stated in Step 2. | SC-9 | minor | text: Appendix B.7, proof of Theorem 5.5, Step 3 "No bound on ξ is needed" | 4 — exponential-dichotomy expertise | R1 | should_fix | section: Appendix B.7 Steps 2, 3, 10 | improves_dimension: D1 |
| S8 | REV-11. Weaken the hypothesis of Thm. 5.3(c) to values in [0, w̄] and bounded variation on [t₀, 1), which covers early reversal as the proof already allows. | SC-11 | minor | text: Section 5.5, final paragraph "an exact sampler leaves the training atoms with positive probability only when it" | 4 — statements compared with proofs | R1 | should_fix | sentence: Theorem 5.3(c) | improves_dimension: D1 |
| S9 | REV-12. Report the sink rows at 1/2048 as "not resolved" (or add a certified trapping test and targeted sampling), certify the \|ξ\| < 5 readout, and drop "in all four configurations". | SC-12, SC-13 | minor | table: Table 14, simplex rows at 1.1 wc and 2 wc — sink profile with τ̃ = 10⁴ fraction 0.0000 | 4 — basin-classification expertise | R1 | should_fix | re_analysis: Table 5 / Table 14 sink rows; §7 | improves_dimension: D1 |
| S10 | REV-13. Remove the fixed-step stress test from "agree with every theorem", or rerun a subset with the stiff integrator and stopping rules from sources near the candidates. This recurs from round-1 R3: the disclosure was added (R1 S3), but the test is still counted as agreement. | SC-14 | minor | text: Appendix E.2, stress test "a scheme biased towards the atoms would pass the test as well" | 4 — reading of the positive control | R1 | should_fix | sentence: §7 summary | improves_dimension: D1 |
| S11 | REV-14. Report the ROS2 absolute tolerance, Jacobian source, switch time and rejected steps. Report occupancy at two or more ε, and mark the off-tie network as solver-unresolved. | SC-15, SC-16 | minor | text: Appendix E.2, learned guided label averaging "by a per-source adaptive Rosenbrock method (ROS2) at relative tolerances" | 4 — stiff-integrator expertise | R1 | should_fix | section: Appendix E.2; Table 16; Figure 7 | improves_dimension: D1 |
| S12 | REV-15. Verify a margin condition at the CIFAR-10 two-atom handoff using the explicit off-tie bound, and report the sources for which it fails. | SC-17 | minor | text: Appendix E.2, guided label averaging on CIFAR-10 "Other atoms still have positive mass at a" | 3 — archived states not inspected | R1 | consider | re_analysis: CIFAR-10 pair runs | improves_dimension: D1 |
| S13 | REV-17. In Contribution 1 and the abstract, say that fixed-strength guidance follows from Jiang & Ma and Liu & Zuazua, and that arbitrary mixtures and schedules are new. | SC-19 | minor | text: Contributions, item 1 "guidance schedules and ﬁxed combinations of two ﬁelds end on an atom a.s." | 4 — the overlap is stated in Appendix B.1 | R2 | should_fix | sentence: Abstract; §1 Contribution 1 | improves_dimension: D6 |
| S14 | REV-19. Replace "reliably" in the abstract with the parametrisation (data prediction), the B range and the dimension. | SC-22 | minor | text: Abstract "a network reproduces one reliably only when given an input centred at the tie" | 4 — from Table 4, Table 16 and Appendix E.2 | R2 | should_fix | sentence: Abstract | improves_dimension: D2 |
| S15 | REV-20. Discuss the CIFAR-10 departure in light of the memorisation-onset timescale of Bonnaire et al. (2025), or report variance against training iterations. This recurs from round-1 S6. | SC-23 | minor | absence: Section 7 and Appendix E.1 discussion of the CIFAR-10 departure — expected engagement with the memorisation-onset timescale of Bonnaire et al. (2025) given N = 2000 and 60000 iterations; checked §2, §7, §8, Appendix E.1 | 3 — inference, not tested | R2 | consider | section: §7; §8 | improves_dimension: D2 |
| S16 | REV-21. Move a one-sentence description of Cao et al. (2026), with its exact hypotheses, into §2. | SC-24 | minor | text: Appendix B.1 "ﬁnite data are excluded" | 3 — arXiv abstract only | R2 | should_fix | sentence: §2 | improves_dimension: D2 |
| S17 | REV-22. State that the results cover constant-coefficient compositions, and that state-dependent weights (SuperDiff AND, possibly CompFlow) are open. | SC-25 | minor | text: §2 Composition "deﬁne AND and OR operators for diﬀusion and ﬂow ﬁelds" | 4 — known construction of the AND operator | R2 | should_fix | sentence: §2 Composition | improves_dimension: D2 |
| S18 | REV-23. Add a pointer to empirical work on compositional generalisation in trained diffusion models. | SC-26 | minor | absence: §2 Composition and §9 Open questions — expected citations to empirical studies of compositional generalisation in trained diffusion models; checked §1, §2, §8, §9, reference list | 3 — field knowledge | R2 | consider | sentence: §2 or §9 | improves_dimension: D2 |
| S19 | REV-25. Present the claim that guidance concentrates the endpoint law as an observation in the configurations of Figure 2(b), or prove monotonicity in w. This recurs from round-1 S9: the text was added, but it is unproved. | SC-28 | minor | text: Broader impact statement "concentrates the endpoint law on fewer records" | 4 — reading of claim support | R3 | should_fix | sentence: Broader impact | improves_dimension: D4 |
| S20 | REV-26. Add a short knowledge and access model (party × what it knows and can access), map each practice bullet to it, and note that the inpainting labels are partial records. This recurs from round-1 R6, where it was partly addressed. | SC-29 | minor | absence: Sections 1, 3, 8 and Broader impact statement — expected an explicit knowledge and access model for auditor and adversary; checked Introduction practice bullets, Setup and notation, Limitations, Broader impact statement, Appendix E.1 | 5 — threat-modelling expertise | R3 | should_fix | section: §1 or §3; Broader impact | improves_dimension: D4 |
| S21 | REV-27. Derive the ρ/√M rate with an explicit clustering condition, or state it qualitatively as a heuristic (Disagreement 3). This recurs from round-1 S8. | SC-30 | minor | text: Section 1, first practice bullet "whose source record M repeated queries recover to error of order" | 3 — derivation not checked in detail | R3 | should_fix | sentence: §1 practice paragraph; Appendix D | improves_dimension: D4 |
| S22 | REV-28. Give the K-record form of blend inversion and its knowledge requirement, and say that approximate blends give approximate reconstructions with amplified error. | SC-31 | minor | text: Section 1, third practice bullet "call a blend new, yet the midpoint z of" | 4 — reconstruction-attack expertise | R3 | should_fix | sentence: §1 practice paragraph, third bullet | improves_dimension: D4 |

Non-finding minor issues from the cards. These go to the author as optional and are not roadmap items:
- EIC: the "All proofs are in the appendices" sentence, glyph extraction in Figures 4 and 6, and the Table 1 layout.
- R3 assumption audit: say that prompts are modelled as labels with positive priors where Table 3 is introduced.
- R2: the theorem numbers of Azangulov et al. (2026) and Jiang & Ma (2026) could not be checked against the full texts.

### Source-Traceability Checklist

> Kept in immutable source order. This is not a suggested work order. Later, in the separate author-adjudication checkpoint, you mark each item `will_address`, `wont_address` or `not_on_point`.

- [ ] R1 — obligation `must_fix`: remove the unproved causal claim about trained networks in the first practice bullet.
- [ ] S1 — obligation `should_fix`: restore the hyperbolicity, face-condition and "symmetric" qualifiers on the spectral claim.
- [ ] S2 — obligation `should_fix`: Contribution 4 as a diagnostic; "no atom of any kind".
- [ ] R2 — obligation `must_fix`: regenerate Figure 6(a) with current result numbers.
- [ ] S3 — obligation `should_fix`: main-text statements of Props. B.5 and D.1.
- [ ] S4 — obligation `should_fix`: scope "guidance strengths used in practice exceed it".
- [ ] S5 — obligation `should_fix`: order of constants in the Lyapunov–Perron step.
- [ ] S6 — obligation `should_fix`: ϱ versus ϱ/2 in Step 4.
- [ ] S7 — obligation `should_fix`: explicit constant c of the off-tie bound.
- [ ] R3 — obligation `must_fix`: restrict the necessity sentences to the classes proved.
- [ ] S8 — obligation `should_fix`: Theorem 5.3(c) hypothesis on [t₀, 1).
- [ ] S9 — obligation `should_fix`: sink rows "not resolved", certified readout.
- [ ] S10 — obligation `should_fix`: stress test out of "agree with every theorem".
- [ ] S11 — obligation `should_fix`: ROS2 settings; occupancy at several ε.
- [ ] S12 — obligation `consider`: margin bound at the CIFAR-10 handoff.
- [ ] R4 — obligation `must_fix`: quote the hypotheses of Liu & Zuazua (2026) Theorem 2.5 and restate the delta.
- [ ] S13 — obligation `should_fix`: say in Contribution 1 that the two-field results are partly known.
- [ ] R5 — obligation `must_fix`: scope the learned-network claims to d ≤ 2 with a supplied tie; Table 17.
- [ ] S14 — obligation `should_fix`: replace "reliably" in the abstract.
- [ ] S15 — obligation `consider`: CIFAR-10 departure and Bonnaire et al.
- [ ] S16 — obligation `should_fix`: Cao et al. (2026) in §2.
- [ ] S17 — obligation `should_fix`: state-dependent AND operators are outside the theory.
- [ ] S18 — obligation `consider`: compositional-generalisation literature.
- [ ] R6 — obligation `must_fix`: Table 9 renamed; free-weight pair-segment test.
- [ ] S19 — obligation `should_fix`: concentration under guidance as an observation.
- [ ] S20 — obligation `should_fix`: knowledge and access model.
- [ ] S21 — obligation `should_fix`: ρ/√M rate derived or stated qualitatively.
- [ ] S22 — obligation `should_fix`: K-record blend inversion.
- [ ] R7 — obligation `must_fix`: make the field-count headline consistent with Theorem 5.1.
- [ ] R8 — obligation `must_fix`: label the cutoff-limit statements, or bound the mass at a positive cutoff.

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`

### Response Letter Template

Respond to every item, R1 to R8 and S1 to S22, in the format of `templates/revision_response_template.md`: reviewer comment, author response, and change made with its location. Several items repeat requests from the 2026-11-24 round that the 2026-11-25 response reported as done (S1, S2, and R1 for round-1 S7). For each of these, say why the wording changed after that response and confirm what the final text is (EIC question 3).

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The panel's view is that the mathematical core holds and that the composition results are new. The revision concerns how those results are scoped, positioned and carried into practical and privacy claims. The revised manuscript will go through another round of review.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: not issued (D5=warn, D6=warn) | Confidence: per finding, 3 to 5
- Key point: the composition results are a new and mature theory contribution, and the changes since round 1 mostly point the right way. Three qualifiers the 2026-11-25 response reported as added are now missing (W1–W3). Figure 6 carries stale result numbers (W4).

### Reviewer 1 (Methodology) Summary
- Recommendation: not issued (D1=warn, D3=warn) | Confidence: per finding, 3 to 5
- Key point: the proofs of Theorems 5.1–5.5 and Propositions 5.6 and 6.1 were checked line by line, and no error changes a statement. There are repairable looseness issues in the Lyapunov–Perron step (W1–W3). Some numerical "agreement" claims have no power or no certification (W5–W7, W9). Arithmetic receipts AR1–AR4 are consistent.

### Reviewer 2 (Domain) Summary
- Recommendation: not issued (D2=warn) | Confidence: per finding, 3 to 4
- Key point: the three-field blend and the sign rule are a genuine addition. The delta over Liu & Zuazua (2026) needs verification (W1). The learned-network claims go beyond the d ≤ 2 evidence (W3, W4). The practice bullet leans too far towards the exact-field side (W5).

### Reviewer 3 (Perspective) Summary
- Recommendation: not issued (D4=warn) | Confidence: per finding, 3 to 5
- Key point: the exact-field scoping and the blend-leakage remark are useful to privacy readers. The "not two-image blends" result does not fit the paper's own leakage argument (W1). The causal practice claim, the dual-use concentration claim and the ρ/√M rate are not established (W2, W4, W6). The knowledge model is implicit (W5).

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key challenge: no CRITICAL challenge. The strongest counter-argument is that field count is not the operative variable. Under strict positivity a blend needs a signed combination that subtracts an intermediate field. The "only reweight" conclusion is a cutoff limit that is not uniform in h, which a practical sampler does not take (M3, M4).

## Panel Notes

- Five usable Phase 2 cards were synthesised (eic, methodology, domain, perspective, da), and panel cardinality equals `panel_size` = 5. The discarded domain dispatch (H4 finding headings) was replaced by a fresh domain seat, and its output was not read.
- Items that recur from the 2026-11-24 round are labelled "recurs" in the inventory and the roadmap. Of the round-1 must-fix items, R4 (the LLM-use statement) was resolved by the 2026-11-25 author update and does not recur.
- No seat reported text in the manuscript aimed at reviewers.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (partial).
Not read:
- R2: the report has no suggested-references block.
- R3: the report has no suggested-references block.
No suggested reference could be read.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 37 of 37 findings from 5 reviewers: it marked 3 as contradicted, and 3 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 3 · W3: "Guidance strengths used in practice exceed" the conjunction threshold is unsupported
  > “In d = 8 and d = 32 the networks also miss the blend: at most 0.002 of the sources reach the midpoint at 2, 5 and 10 wc” (Section 7, Learned guided label averaging paragraph)
- Reviewer 3 · W5: The knowledge and access model is implicit and scattered
  The claim quotes words that the manuscript does not contain: “auditor or adversary who holds them”
- Reviewer 1 · W6: The fixed-step stress test has no power against the outcome it is counted as excluding
  > “Fixed-step RK4 does not detect attracting ties, so no reported basin uses it” (Section 7, Exact fields paragraph)

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 7008: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Not defined | TMLR | 75 |
| Body | 152 | Not defined | CIFAR | 14 |
| Body | 327 | Not defined | ODE | 9 |
| Body | 355 | Not defined | MCMC | 2 |
| Body | 357 | Not defined | AND | 1 |
| Body | 357 | Not defined | OR | 1 |
| Body | 567 | Not defined | PN | 30 |
| Body | 1089 | Not defined | PL | 58 |
| Body | 1369 | Not defined | MLP | 1 |
| Body | 1516 | Not defined | RK4 | 9 |
| Body | 1519 | Not defined | ROS2 | 1 |
| Body | 1612 | Not defined | CFM | 6 |
| Body | 1906 | Not defined | ETH | 1 |
| Body | 1940 | Not defined | USENIX | 1 |
| Body | 1942 | Not defined | CVF | 3 |
| Body | 1942 | Not defined | IEEE | 4 |
| Body | 1944 | Defined again | ICLR | 8 |
| Body | 1955 | Defined again | ICML | 10 |
| Body | 1957 | Defined again | ICML | 10 |
| Body | 1967 | Not defined | NJ | 1 |
| Body | 1982 | Defined again | CVPR | 3 |
| Body | 1989 | Defined again | ICLR | 8 |
| Body | 1991 | Defined again | ICML | 10 |
| Body | 2003 | Defined again | ICLR | 8 |
| Body | 2004 | Not defined | PDE | 1 |
| Body | 2018 | Defined again | ICLR | 8 |
| Body | 2026 | Defined again | ICML | 10 |
| Body | 2037 | Not defined | CADS | 1 |
| Body | 2038 | Defined again | ICLR | 8 |
| Body | 2042 | Defined again | ICML | 10 |
| Body | 2045 | Defined again | ICLR | 8 |
| Body | 2057 | Defined again | CVPR | 3 |
| Body | 2068 | Defined again | ICML | 10 |
| Body | 2073 | Defined again | ICLR | 8 |
| Body | 2076 | Defined again | ICML | 10 |
| Body | 2127 | Not defined | DTi | 2 |
| Body | 2564 | Not defined | EhU | 1 |
| Body | 2938 | Not defined | HT | 3 |
| Body | 2938 | Not defined | ZT | 5 |
| Body | 3044 | Not defined | FM | 1 |
| Body | 3080 | Not defined | SDE | 1 |
| Body | 3176 | Not defined | DKL | 7 |
| Body | 3461 | Not defined | BL | 1 |
| Body | 3594 | Not defined | KL | 2 |
| Body | 3661 | Not defined | CovQ | 1 |
| Body | 3922 | Not defined | XR | 1 |
| Body | 4246 | Not defined | XZ | 1 |
| Body | 4900 | Not defined | tPL | 1 |
| Body | 5074 | Not defined | DA | 5 |
| Body | 5084 | Not defined | rDA | 1 |
| Body | 5372 | Not defined | DQ | 2 |
| Body | 5458 | Not defined | BR0 | 5 |
| Body | 5518 | Not defined | DL | 2 |
| Body | 5567 | Not defined | IL | 5 |
| Body | 5649 | Not defined | PK | 1 |
| Body | 5653 | Not defined | RK | 1 |
| Body | 5773 | Not defined | BP | 1 |
| Body | 5853 | Not defined | LR | 1 |
| Body | 5882 | Not defined | LR0 | 1 |
| Body | 6128 | Not defined | SiLU | 1 |
| Body | 6136 | Not defined | DDPM | 1 |
| Body | 6624 | Not defined | PrN | 1 |
| Body | 6695 | Not defined | LF | 1 |
| Body | 6697 | Not defined | PLF | 1 |
