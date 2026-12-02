# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

The package is not upgraded from any candidate or prose-named profile. No closed profile artifact or replay validator binds this panel's execution topology, and the provenance artifact itself could not be replay-validated (see Review Panel Provenance).

## Manuscript Information

- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Field**: Theory of generative models (conditional flow matching, memorisation of the exact empirical field)
- **Target venue**: ICLR 2027, main track, full research paper (author-confirmed)
- **Manuscript ID**: not available
- **Decision Date**: 2026-12-02
- **Review Round**: Round 1
- **Contract**: `reviewer/reviewer_full/v2` (sprint contract, panel_size 5), mechanical v2 decision engine
- **Criteria binding**: `criteria_binding_unavailable`. All five Phase 1 cards disclose it. No criteria manifest was resolved, so this letter makes no claim of conformance with formal ICLR review criteria. Seats applied the venue's general standards (soundness, presentation, significance, originality, reproducibility; the 9-page main-text limit; reviewers need not read appendices).

## Review Panel Provenance (#540/#740)

### Validated carrier state

- **Typed artifact**: none. Carrier state is `invalid`, reason `absent`.
- **Why**: the replay validator `scripts/review_panel_provenance.py` could not build or validate an artifact. It pins `CONTRACT_SHA256 = e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`, and no shipped contract file has that hash. The contract this panel actually used is `contract.json`, which is byte-identical to the plugin's `shared/contracts/reviewer/full.json` (SHA-256 `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2` for both). The panel did not substitute the pinned hash to get past the check. This is a plugin pin mismatch, not a panel-contract drift, but the effect is the same: **this provenance record was not replay-validated**.
- **Artifact SHA-256 / Panel ID / Normalized manifest SHA-256 / Execution topology SHA-256**: not available (no validated artifact).
- **Fresh-context scope**: `within_panel_attempt_only`.

| Provenance axis (validated carrier) | Status |
|---|---|
| Role-separated | unknown |
| Within-panel invocation-context separation | unknown |
| Blind to peer outputs | unknown |
| Model-family distinct | unknown |
| Provider distinct | unknown |
| Human-reviewer distinct | unknown |

- **Correlated-error disclosure (carrier state)**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.

### Dispatcher-recorded observations (from `provenance_input.json`; NOT replay-validated)

Input binding: `panel_id: paperA-2026-12-02-iclr`, `mode: reviewer_full`, `contract_id: reviewer/reviewer_full/v2`, `contract_sha256: d3bb7ff9…987e2` (the hash of the contract actually used).

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-a0350f4c561306207 | false | claude | anthropic | null |
| R1 | methodology | model | subagent-a1722bca6dc6ea521 | false | claude | anthropic | null |
| R2 | domain | model | subagent-a58d19550cd32b82b | false | claude | anthropic | null |
| R3 | perspective | model | subagent-a9ee17e6fd3f65b25 | false | claude | anthropic | null |
| DA | da | model | subagent-a3f0936daa59bff2d | false | claude | anthropic | null |

The six axes below apply the protocol's closed definitions to these recorded observations. They are a hand reading of the input, not validator output.

| Provenance axis (recorded observations, unvalidated) | Status |
|---|---|
| Role-separated | true (five recorded, unique role IDs) |
| Within-panel invocation-context separation | true (five recorded, unique context IDs; scope `within_panel_attempt_only`) |
| Blind to peer outputs | true (every seat records `peer_outputs_visible: false`) |
| Model-family distinct | false (all five seats are model-executed, family `claude`) |
| Provider distinct | false (all five seats use provider `anthropic`) |
| Human-reviewer distinct | false (all seats are `model` actors; no human reviewer ID) |

- **Binary independence claim**: not computed. Role separation proves only `role_separated`; the panel is not described as independent.
- **Correlated-error disclosure (same model family)**: All model-executed review seats used one model family; role separation does not remove correlated-error risk.
- **DA seat attempt history**: the DA seat's first attempt failed the Phase 2 card lint (`check_phase_conformance.py` exit 3: a table carrying typed anchors outside the CRITICAL/MAJOR bands). It was archived unchanged in `failed_attempts/`. The DA seat was then re-run in a fresh context that was told only the format constraint. The context ID above is the re-run's. The `fresh_context` axis is scoped to this panel attempt only. It does not show that the re-run context was new relative to the failed attempt. The archived attempt was not used as review input for this synthesis.
- **Human review**: none. No seat was executed or checked by a human reviewer.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Which Interventions Keep a Conditional Flow on Its Training Set?" for consideration at ICLR 2027 (main track). Five role-separated review seats assessed the manuscript: a Journal-Fit Reviewer (area-chair role, EIC), a methodology reviewer (R1), a domain reviewer (R2), a cross-disciplinary privacy reviewer (R3), and a Devil's Advocate (DA). All five are AI model seats from a single model family; their execution provenance is reported above and is not reduced to an independence claim. This is a simulated pre-submission review, not a decision by the venue.

### Decision: Major Revision

### Mechanical decision audit (sprint contract v2)

Role-scoped scoring matrix (assessed eligible seats only; ineligible `not_assessed` values excluded):

| Dimension | Priority | Eligible seats (assessed) | Scores | Verdict (worst) |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | warn | warn |
| D2 domain_accuracy | mandatory | domain | warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | warn, warn | warn |
| D4 cross_disciplinary_relevance | high | perspective | warn | warn |
| D5 writing_and_structure | normal | eic | warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | warn | warn |

No seat scored `block`, and no seat declared a fatal block.

Failure-condition evaluation:

| Condition | Severity | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1 any mandatory dimension has a fatal block | 95 | any | no fatal block on D1, D2, D3, D6 | false |
| F2 any mandatory dimension scores 'block' | 90 | any | no block | false |
| F3 two or more mandatory dimensions score 'warn' or worse | 70 | majority | D1 (1/1 seat), D2 (1/1), D3 (2/2), D6 (1/1) each meet the per-dimension majority; 4 ≥ 2 | true |
| F4 any high-priority dimension scores 'block' | 60 | any | D4 is warn | false |
| F5 any dimension scores 'warn' or worse | 40 | any | all six dimensions warn | true |
| F0 every dimension scores 'pass' | 10 | all | no dimension passes | false |

Precedence: F3 (severity 70) outranks F5 (40). Action: major revision. The action is not softened.

```
dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

### DA CRITICAL adjudication

The DA's `#### CRITICAL` table is empty: the DA raised no CRITICAL challenge, so there is nothing to adjudicate and the adjudication list is empty. The DA's three MAJOR challenges (M1–M3) are carried into the consensus analysis and the roadmap below. The DA states that it found no internal contradiction among the main-text statements of Theorems 5.1–5.4 and Proposition 5.5, and that it aims its challenge at what the theorems are taken to mean, not at whether they are true.

### Reviewer Summary

| Reviewer | Role | Recommendation (as stated in card) | Confidence (self-reported scope, not a weight) |
|---|---|---|---|
| Journal-Fit Reviewer (EIC) | ICLR area chair, generative models / learning theory | No explicit recommendation; both owned dimensions (D5, D6) are warn, and the card calls all reservations "warn-level, fixable by rewriting and reframing without new results" | per-finding 4–5; did not check proofs |
| R1 (methodology) | Applied mathematician: nonautonomous ODEs, invariant manifolds, validated/stiff integration | Accept with minor revisions (methodological grounds only) | 4 |
| R2 (domain) | Diffusion / flow-matching memorisation, guidance and composition | Major revision (domain view) | 4 |
| R3 (perspective) | ML privacy and security, memorisation auditing | Minor revision (D4 axis only) | 4 |
| Devil's Advocate | Fixed adversarial seat | N/A, findings only | N/A, per-finding only |

Seat recommendations are recorded for transparency. Under the sprint contract they do not set the decision; the mechanical engine above does.

### Weakness Sub-Claim Inventory (Step 1b)

Severity and confidence are transported from each card's per-finding fields. Rows whose position comes from a card's summary prose (no per-finding tag) carry `[SEVERITY-SOURCE: letter-fallback]` and `[CONFIDENCE-SOURCE: report-level]`. Seat labels: EIC, R1 (methodology), R2 (domain), R3 (perspective), DA. Only the four non-DA seats count towards consensus. Seats not listed for a sub-claim are `not-mentioned`.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | Significance rests on the exact field, which trained models do not implement | EIC | raised | EIC W1 — text: §7, Learned fields — "Standard velocity networks miss the blend at every guidance strength (Table 2)" | major | 4 |
| SC-1 | (same) | R2 | corroborated | R2 Summary assessment: "It does not yet change beliefs about trained samplers." | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-1 | (same) | R3 | corroborated | R3 Summary assessment: an auditor or attacker "gains little from the paper ... The text should say so plainly" | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-2 | New composition contribution is not the headline; positive half partly derivable from prior work | EIC | raised | EIC W2 — text: §2, Convergence of the flow — "New here are arbitrary mixtures, schedules of" | major | 4 |
| SC-3 | Abstract states the "exactly above" threshold more generally than proved | EIC | raised | EIC W3 — text: Abstract — "to the midpoint of two training examples exactly above an explicit threshold" | minor | 4 |
| SC-3 | (same) | R1 | corroborated | R1 W1 — same abstract anchor; Appendix F.2 "does not establish the outcome at equality in the full CIFAR field." | minor | 5 |
| SC-4 | Title says "a conditional flow" without "exact" | EIC | raised | EIC W3 (second part of bundle) | minor | 4 |
| SC-5 | Stale theorem numbers in Figure 5(a) | EIC | raised | EIC W4 — figure: Figure 5(a), right column labels | minor | 5 |
| SC-5 | (same) | R1 | corroborated | R1 W7 — figure: Figure 5(a), right-column theorem citations | minor | 5 |
| SC-5 | (same) | R2 | corroborated | R2 Minor issues, first bullet ("stale labels") | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-5 | (same) | R3 | corroborated | R3 W8 — figure: Figure 5(a), right column of theorem references | minor | 5 |
| SC-6 | Abstract/limitations say learned composition runs use d ≤ 2; appendix reports d = 8, 32 | EIC | raised | EIC W5 — text: §8 and Appendix A.4 | minor | 5 |
| SC-7 | Contribution 4 rests on Prop. D.1, stated only in the appendix | EIC | raised | EIC W6 — text: §1 contribution 4 — "A network with integrable Lipschitz bounds has an atomless" | minor | 4 |
| SC-8 | Main-text references to relocated figures/tables do not say "Appendix" | EIC | raised | EIC W7 — text: §5.3 — "exponentially small (Figure 9)" | minor | 5 |
| SC-9 | Appendix captions point to main-text Section 7 for material no longer there | EIC | raised | EIC W8 — text: Figure 2 caption | minor | 4 |
| SC-10 | Lyapunov–Perron step of Theorem 5.4 is compressed | R1 | raised | R1 W2 — text: Appendix C.7, Step 4, "after shrinking δ it is a contraction" | minor | 4 |
| SC-11 | Fixed-step stress test cannot detect blends but is cited as agreement | R1 | raised | R1 W3 — text: Section 7, line 413; Appendix F.2 | minor | 5 |
| SC-12 | Spectral-criterion check summarised selectively; finite-time proxy | R1 | raised | R1 W4 — table: Table 14, simplex rows at 1.1 w_c and 2 w_c | minor | 4 |
| SC-13 | CIFAR-10 two-atom handoff uncontrolled; computation shows magnitude, not existence | R1 | raised | R1 W5 — text: Appendix F.2, "we approximate the remaining field by the two-atom field" | minor | 4 |
| SC-14 | "Only reweight" holds as t → 1, with no finite-cutoff bound | R1 | raised | R1 W6 — text: Section 8, "we give no bound on that mass uniform in h" | minor | 4 |
| SC-15 | Theorem 5.4(d) threshold is only sufficient but is called "the threshold" | R1 | raised | R1 W8 — text: Table 3 (Notation), "threshold of the configuration at hand" | minor | 4 |
| SC-16 | Main text carries no argument for Theorem 5.4 | R1 | raised | R1 W9 — absence: main-text Sections 5.3–5.5 | minor | 3 |
| SC-16 | (same) | EIC | disputed | EIC Area-chair summary: "All theorem statements are in the main text, and I could read the main argument there." | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-17 | Positive-prior regime does not match how conditional samplers are trained (hard conditioning) | R2 | raised | R2 W1 — text: §1 ¶2 "Practice modifies this field: training adds label noise (Ho et al., 2022)" | major | 4 |
| SC-18 | Composition literature characterised too thinly (SuperDiff AND, projective composition) | R2 | raised | R2 W2 — text: Appendix A.2 Composition "These works ask whether composition samples the intended law." | major | 3 |
| SC-19 | Contribution 4 is mostly a regularity statement that excludes memorisation as much as blends | R2 | raised | R2 W3 — text: §1 Contribution 4 | major | 4 |
| SC-20 | Learned-field parametrisations do not match image-scale samplers | R2 | raised | R2 W4 (first part) | major | 4 |
| SC-21 | d = 8/32 runs: data-predictor input undescribed, 10 of 27 planned runs finished | R2 | raised | R2 W4 (second part) — table: Table 17, rows "data (cfm_x_a)" | major | 4 |
| SC-22 | CIFAR-10 tracking read without the training horizon relative to memorisation onset | R2 | raised | R2 W5 — text: Appendix A.4 "give slopes from 0.32 to 0.43 at h = 4" | minor | 3 |
| SC-23 | Main text overstates label-noise tracking in d = 2 | R2 | raised | R2 W6 — text: §7 "Networks trained with label noise follow the label-noise reference" | minor | 5 |
| SC-24 | Main-text related work omits closest neighbours | R2 | raised | R2 W7 — absence: §2 Related Work (main text) | minor | 4 |
| SC-25 | Practical reading of the label-confidence parameter B | R2 | raised | R2 W8 — text: §1 What this means in practice "sampler exceed it depends on its B, which we do not estimate" | minor | 3 |
| SC-25 | (same) | R3 | disputed | R3 W7 — text: §5.5, line 365 "the more confidently each condition identifies its own example" | minor | 3 |
| SC-26 | Broader Impact composition dual-use sentence has no trained-model caveat | R3 | raised | R3 W1 — text: Broader Impact, line 467 "so it may amplify extraction" | minor | 4 |
| SC-27 | "Computable from the labels" conflates the returned index with the record | R3 | raised | R3 W2 — text: Broader Impact, line 462 | minor | 4 |
| SC-28 | ρ/√M recovery rate stated without proof or conditions | R3 | raised | R3 W3 — text: App. A.1, line 754 "a smoothed bootstrap whose source record" | minor | 4 |
| SC-29 | Off-support CIFAR samples not assessed for leakage | R3 | raised | R3 W4 — text: App. A.4, line 1135 | minor | 3 |
| SC-30 | a_j = 2z − a_i leakage argument lacks threat model and conditions | R3 | raised | R3 W5 — text: §1, line 098 "to anyone who holds ai" | minor | 4 |
| SC-31 | Negative-prompt sign rule maps loosely onto deployed negative prompts | R3 | raised | R3 W6 — text: §1, line 047 | minor | 4 |

DA findings outside the consensus count (MAJOR band; CRITICAL band empty):

| DA ID | Linked sub-claim | DA position | Evidence anchor (transported) | Severity | Confidence |
|---|---|---|---|---|---|
| M1 | SC-17 | corroborates the positive-prior scope gap | text: §8 (l. 426) "The results need strictly positive priors on a common support" | major | 4 |
| M2 | SC-32 (DA-only) | blend not reproduced by fixed-step explicit integration; main-text practical reading omits this | text: App. A.4 (l. 1143) "Fixed-step RK4 does not detect attracting ties, so no reported basin uses it" | major | 4 |
| M3 | SC-1, SC-19 | Prop. D.1 makes the atom/blend dichotomy probability-zero on both sides for regular trained flows; finite-cutoff mass unbounded | text: App. D (l. 3016–3017) "A velocity MLP with Lipschitz activations and a smooth time embedding on [0, 1] satisfies (a)" | major | 4 |

Surface-form parity check: the corroborations of SC-1 by R2 and R3 come from informal summary prose, not from tagged weaknesses. They were counted on substance, because each states the same gap EIC W1 states. No sub-claim was discounted for wording or credited for technical phrasing.

### Consensus Analysis

#### Points of Agreement (Consensus)

- **[CONSENSUS-4] SC-5: Figure 5(a) cites stale theorem numbers.** EIC W4, R1 W7, R2 (minor issues) and R3 W8 independently find that the right-hand labels cite "Thm 5.3(a), (c)", "Thm 5.3(a)", a nonexistent "Prop 5.6(b)" and "Thm 5.4(b)" where the current numbering gives Thm 5.2(a)/(c), Thm 5.2(a), Prop 5.5(b) and Thm 5.3(b). All four seats rate it minor. Because every seat agrees and the error sits in the paper's main practitioner-facing figure, it is a required fix.
- **[CONSENSUS-3] SC-1: The practical significance rests on an exact field that trained models do not implement.** EIC W1 (major) raised it. R2's summary ("does not yet change beliefs about trained samplers") and R3's summary (an auditor or attacker "gains little ... The text should say so plainly") corroborate it. R1 is silent: its card explicitly leaves out whether the exact field is the right object for ML practice. DA M3 presses the same point further: by Prop. D.1, regular trained flows have atomless endpoint laws.

#### Corroborated finding (two seats, no conflict)

- **SC-3: The abstract's "exactly above an explicit threshold" is broader than what is proved.** Raised by EIC W3, corroborated by R1 W1, both minor. The if-and-only-if statement, including the equality case w = w_c, is proved for two atoms (Theorem 5.3, Prop. 5.5(c)). For N > 2 atoms, Theorem 5.4(d) gives a sufficient threshold under a common-equilibrium hypothesis. The DA's overgeneralisation check makes the same reading. Silent: R2, R3.

#### Single-reviewer findings

These are held against their named criteria and anchors and are not consensus. The decision-bearing majors among them are SC-2 (EIC, D6 owner), SC-17, SC-18, SC-19, SC-20 and SC-21 (R2, D2 owner). SC-17 is corroborated outside the count by DA M1, and SC-19 by DA M3. The remaining single-seat items are minor and listed in the roadmap.

#### Points of Disagreement

**Disagreement 1: SC-16, whether the main text carries the argument for Theorem 5.4**
- **R1 view (W9, minor, confidence 3)**: every proof is in the appendix; nothing in the main text indicates why Theorem 5.4 holds (blow-up coordinates, fast–slow Lyapunov–Perron graph, profile boundedness), so the hardest result cannot be assessed by a reviewer who reads only the nine pages. R1 notes that venue presentation norms belong to another seat.
- **EIC view (area-chair summary)**: "All theorem statements are in the main text, and I could read the main argument there." The EIC also states that it did not check proofs.
- **Disagreement type**: Existence disagreement (partial).
- **Editor's Resolution**: Retained as a should-fix item at R1's transported severity (minor). Add a short proof idea for Theorem 5.4 to Section 5.4.
- **Resolution Rationale**: Evidence first. The two positions are about different objects. EIC's statement covers theorem statements and the main line of the paper, which R1 does not contest ("The main text carries the statements"). R1's claim covers the proof mechanism of Theorem 5.4, and its absence anchor holds on the record: the four-sentence proof sketch sits in Appendix C.7, after the references. On the narrower claim R1's evidence stands and the EIC offers no counter-evidence. The severity stays minor because neither seat argues the omission changes a decision.

**Disagreement 2: SC-25, what the practical reading of B should say**
- **R2 view (W8, minor, confidence 3)**: from Eq. (17), with per-condition guidance scales of several units, w far exceeds w_c unless B < ~0.3, so the exact-field threshold "would then almost always be exceeded". The paper should say so, with the caveat that real conditions favour sets of examples.
- **R3 view (W7, minor, confidence 3)**: most deployed captions do not identify a single record (B ≈ 0, so w_c is very large); the exception is duplicated or uniquely captioned records. The paper should say that any transferred blends would concentrate on the records already most at risk.
- **Disagreement type**: Direction disagreement. Both seats ask for a practical statement about B but suggest opposite typical readings.
- **Editor's Resolution**: Unresolved dissent on the empirical question; author must address it. Add a practical statement on B that is conditional, not typical: state the dependence w_c ≈ 4e^(−2B), say that typical conjunction scales exceed w_c only when B is not small, and say which data regimes (duplicated or uniquely captioned records) would give large B. Do not assert either reading as the typical case without an estimate.
- **Resolution Rationale**: Neither seat estimated B for any deployed sampler; R2 marks its reading "not computed for a specific model" and R3 calls its mapping "my interpretation". The paper itself does not estimate B. Evidence cannot settle which reading is typical, and expertise is balanced: R2 owns guidance practice, R3 owns the privacy reading. Under the unresolved-dissent principle, the panel records that it did not resolve which regime is typical.

### Decision Rationale

The decision is set mechanically by the sprint contract. All six dimensions score warn, and no seat scored block or declared a fatal block. Four mandatory dimensions (D1, D2, D3, D6) are at warn or worse under the majority quantifier, which fires F3 (severity 70, major revision). F5 (minor revision) also fires but has lower precedence. The seats' narrative recommendations range from accept with minor revisions (R1) to major revision (R2); they do not override the contract.

The content agrees with the mechanical outcome. No seat found a proof gap. R1 re-derived the central proofs and found none a short local fix could not close, including the nonhyperbolic threshold case of Theorem 5.3(b). The DA found no internal contradiction among the main-text theorem statements. The reason the paper is not ready lies elsewhere:
- **Bridge to practice.** The link from the exact-field theorems to practice is not supported as written (SC-1 at CONSENSUS-3; DA M2 and M3).
- **Scope of the headline rule.** The two-versus-three-fields rule holds only under strictly positive priors, while the motivation invokes hard-conditioned classifier-free guidance (R2 W1, DA M1).
- **Positioning and framing.** The composition literature is characterised too thinly (R2 W2). Contribution 4 is framed as specific to blends when it is a generic regularity property (R2 W3, DA M3). The headline does not foreground the genuinely new composition results (EIC W2).
- **Statement calibration.** The abstract and notation overstate the generality of the threshold (SC-3, SC-15), and Figure 5(a) carries stale numbering (SC-5, unanimous).

A stricter decision is not available: no fatal or blocking score exists, and every seat that discusses repair calls these issues fixable, mostly by reframing, qualifying and repositioning. Some items (SC-20, SC-21) ask for either added experiments or a narrowed claim. A lighter decision is not available either, because F3 fired. The seats differ on how much reframing is needed: the EIC and R2 read the significance gap as major, R3 rates its privacy-specific items minor. That spread is recorded, not averaged. The revision will need a second review round.

### Blocking Issues (0–3, immutable source order)

Seat labels in the Source column are seat IDs (EIC, R1 = methodology seat, R2 = domain seat, R3 = perspective seat, DA). Transport refs R1..R10 in the roadmap are a separate numbering.

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The practical significance rests on the exact field, which trained samplers do not implement; the bridge to practice is unsupported as written | EIC (corroborated by R2, R3; DA M3) | text: §7, Learned fields — "Standard velocity networks miss the blend at every guidance strength (Table 2)" | REV-R1 |
| R2 | The headline does not foreground the new composition results; the positive half is partly derivable from prior work | EIC | text: §2, Convergence of the flow — "New here are arbitrary mixtures, schedules of" | REV-R2 |
| R5 | The two-versus-three-fields rule depends on strictly positive priors, while the motivation cites hard-conditioned practice | R2 (DA M1) | text: §1 ¶2 "Practice modifies this field: training adds label noise (Ho et al., 2022)" | REV-R5 |

---

## Part 2: Revision Roadmap

No block manifest is bound to this manuscript, so `proposed_targets[]` cannot name block IDs. Targets are given as manuscript locators only, and a proposal is not write authority. The machine `revision-roadmap/1.0` core is not emitted in this file. It should be built by `scripts/revision_roadmap.py` once a block manifest exists. Row order is immutable source order: by sub-claim ID, which follows seat order EIC → R1 → R2 → R3 → DA, then finding order within each seat. Obligation class, severity and cost do not set the order.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | State in the main text which audience the exact-field results serve and why a support characterisation matters when trained networks deviate from it; state plainly that, by Prop. D.1, regular trained flows have atomless endpoint laws; narrow memorisation and privacy significance claims to the exact field as a reference object | SC-1 | major | text: §7, Learned fields — "Standard velocity networks miss the blend at every guidance strength (Table 2)" | 4 — EIC core expertise | EIC (R2, R3 corroborate; DA M3) | must_fix | section: §1 practice paragraph, §7, Broader Impact | claim_scope_unsupported: claim (practical significance) |
| R2 | Reframe title, abstract and Section 5 order around the composition results (Thm. 5.3, 5.4, Prop. 5.5), with the positive results as contrast and generalisation; state how far Thm. 5.4(d) reaches beyond symmetric configurations or name that as open | SC-2 | major | text: §2, Convergence of the flow — "New here are arbitrary mixtures, schedules of" | 4 — EIC core expertise | EIC (DA minor check) | must_fix | section: title, abstract, §1 contributions, §5 order, Table 1 | editorial_conformance_unmet: manuscript (headline contribution) |
| R3 | Qualify the abstract's threshold claim: iff only for two atoms (Thm. 5.3); for general priors a sufficient spectral threshold under a common-equilibrium condition | SC-3 | minor | text: Abstract — "to the midpoint of two training examples exactly above an explicit threshold" | 4 (EIC) / 5 (R1) | EIC, R1 | must_fix | sentence: Abstract | claim_scope_unsupported: claim (threshold law) |
| R4 | Correct the theorem labels in Figure 5(a) to the current numbering and recheck every relocated caption | SC-5 | minor | figure: Figure 5(a), right column labels "Thm 5.3(a), (c)", "Prop 5.6(b)", "Thm 5.4(b)" (Appendix A.3) | 5 | EIC, R1, R2, R3 | must_fix | other: Figure 5(a) labels | reader_traceability_reduced: figure (Figure 5(a)) |
| R5 | Say in the motivation which deployed conditioning schemes correspond to h > 0 and which to h = 0; name the different-support / hard-conditioning case as the open case; state whether positive priors are meant to model label-embedding smoothness | SC-17 | major | text: §1 ¶2 "Practice modifies this field: training adds label noise (Ho et al., 2022)" | 4 — R2 training experience | R2 (DA M1) | must_fix | section: §1 motivation, §8 Limitations | claim_scope_unsupported: claim (two-vs-three-field boundary) |
| R6 | Position the result against Skreta et al. (2025) AND operator (state-dependent weights, equal-density sets) and Bradley et al. (2025) projective composition in the main text; say whether blends are the exact-field shadow of intended composition or a failure mode of it | SC-18 | major | text: Appendix A.2 Composition "These works ask whether composition samples the intended law." | 3 — R2 did not re-read SuperDiff in session | R2 | must_fix | section: §2 Related Work, Appendix A.2 | evidence_gap_remains: section (§2 positioning) |
| R7 | Recast Contribution 4 as (i) a regularity obstruction that excludes all atoms and (ii) a fixed-point criterion for data predictors (Prop. D.1(b)), related to spurious-attractor results; drop the composition-specific reading of "networks miss blends" | SC-19 | major | text: §1 Contribution 4 "A diagnostic for learned fields. A network with integrable Lipschitz bounds has an atomless" | 4 | R2 (DA M3) | must_fix | section: §1 contribution 4, §6 | claim_scope_unsupported: claim (Contribution 4) |
| R8 | Either add a preconditioned (EDM-style) denoiser and the ε-predicting U-Net to the composition test, or limit Contribution 4 and §7 to the two parametrisations tested | SC-20 | major | text: §7 Learned fields; R2 W4 (Karras et al., 2022 norm) | 4 | R2 | must_fix | re_analysis: §7 learned-field experiments (or section: §7 scope if narrowed) | claim_scope_unsupported: claim (learned-field diagnostic) |
| R9 | Describe the input of the d = 8/32 "data (cfm_x_a)" network or remove those rows; report the 10 of 27 completed runs explicitly as incomplete | SC-21 | major | table: Table 17 — rows "data (cfm_x_a)" for d = 8 and d = 32, input not described; 10 of 27 planned runs finished | 4 | R2 | must_fix | section: Appendix A.4, Table 17 | method_reproducibility_unresolved: table (Table 17) |
| R10 | Qualify the main-text practical reading (practice paragraph, §7, Broader Impact) to say that fixed-step explicit integration does not reach the blend even for the exact field, or show the blend survives standard sampler discretisations | SC-32 | major | text: App. A.4 (l. 1143) "Fixed-step RK4 does not detect attracting ties, so no reported basin uses it" | 4 | DA (R1 W3 confirms the integrator fact) | must_fix | section: §1 practice paragraph, §7, Broader Impact | claim_scope_unsupported: claim (practical reading of blends) |

### Required Item Details

**R1: Bridge from the exact field to practice**
- **Problem**: Every result concerns the exact field. Standard velocity networks miss the blends, the tie-centred input requires knowing the tie in advance, and trained CIFAR-10 networks do not follow the label-noise reference. Readers get no tool they can apply to a trained model.
- **Source**: EIC W1 (major); corroborated by R2 and R3 summaries; DA M3 (Prop. D.1 makes the atom-versus-blend dichotomy probability-zero for regular trained flows).
- **Requirement**: Name the audience and the reference role of the exact field in §1. State the Prop. D.1 consequence plainly in the main text. Narrow memorisation and privacy significance claims to the exact field, or bound finite-cutoff mass.
- **Acceptance criteria**: The main text states the audience and reference-object role of the exact field, states that regular trained flows have atomless endpoint laws by Prop. D.1, and no practice or privacy sentence claims more than the exact-field results support.

**R2: Headline contribution**
- **Problem**: The paper concedes fixed-strength atomicity follows from Jiang & Ma (2026) with Liu & Zuazua (2026). The genuinely new content (Thm. 5.3, 5.4, Prop. 5.5) is not the headline of the title, Section 5 order or Table 1.
- **Source**: EIC W2 (major, D6 owner); DA overgeneralisation check (incremental share of the "only reweight" half).
- **Requirement**: Lead with the composition results in title and abstract. Present positive results as contrast and generalisation. State the reach of Thm. 5.4(d) beyond symmetric configurations, or name it as an open problem.
- **Acceptance criteria**: Title and abstract name the composition result as the main contribution, and the main text states the scope of Thm. 5.4(d)'s common-equilibrium hypothesis.

**R3: Abstract threshold claim**
- **Problem**: The abstract presents "exactly above an explicit threshold" in the general positive-prior setting; the iff (including w = w_c) is proved only for two atoms.
- **Source**: EIC W3 (minor); R1 W1 (minor).
- **Requirement**: Qualify the abstract as both seats suggest (two-example conjunction exactly above w_c = 1/sinh²B; in general, above a spectral threshold under a common-equilibrium condition). Optionally extend the cubic barrier to N > 2 (R1).
- **Acceptance criteria**: Every abstract statement of the threshold matches the hypotheses of Thm. 5.3 or Thm. 5.4(d) as stated in the main text.

**R4: Figure 5(a) labels**
- **Problem**: The figure cites results by superseded numbers, including a nonexistent Prop. 5.6.
- **Source**: EIC W4, R1 W7, R2 minor issues, R3 W8 (CONSENSUS-4, minor).
- **Requirement**: Relabel to Thm. 5.2(a),(c); Thm. 5.2(a); Prop. 5.5(b); Thm. 5.3(b), and recheck all relocated captions.
- **Acceptance criteria**: Every theorem or proposition cited in Figure 5(a) and in relocated captions exists and matches the main-text statement that Table 6 cites for the same row.

**R5: Positive-prior scope versus deployed conditioning**
- **Problem**: The introduction cites label noise (Ho et al., 2022) as standard practice, but that work adds noise to a low-resolution conditioning image. Classifier-free guidance trains with hard conditions and condition dropout. Under hard conditioning, Eq. (11) shows that a two-field average already blends.
- **Source**: R2 W1 (major, D2 owner); DA M1 (major).
- **Requirement**: Rewrite the motivation to map deployed schemes to h > 0 or h = 0, and name the different-support case as open. R2 also asks for the h = 0 conjunction (even a two-atom statement) and a statement on whether positive priors model embedding smoothness.
- **Acceptance criteria**: The main-text motivation identifies which conditioning regimes the theorems cover, and it names the hard-conditioning, different-support case as excluded or open.

**R6: Composition literature positioning**
- **Problem**: Appendix A.2 sums up the composition works as asking whether composition samples the intended law. It misses the AND operator's equal-density steering towards ties (Skreta et al., 2025) and projective composition (Bradley et al., 2025). The main text names neither.
- **Source**: R2 W2 (major). R2 accepts the novelty claim; the issue is positioning.
- **Requirement**: Position the blends against both works in the main text, and say whether the state-dependent AND would reach ties more easily than the fixed-weight conjunction.
- **Acceptance criteria**: The main-text related work names both works and states how the exact-field blend relates to each.

**R7: Contribution 4 framing**
- **Problem**: Prop. D.1(a) is a generic regularity fact that excludes atoms at training examples as much as blends. The standard network also fails to memorise. The informative part, Prop. D.1(b), is not connected to the spurious-attractor literature.
- **Source**: R2 W3 (major); DA M3 and the DA's overgeneralisation check ("close to circular").
- **Requirement**: Recast Contribution 4 as R2 proposes, and drop the composition-specific reading.
- **Acceptance criteria**: Contribution 4 and §6 describe Prop. D.1(a) as excluding all atoms, and no main-text sentence presents "networks miss the blend" as evidence specific to composition.

**R8: Learned-field parametrisations**
- **Problem**: The learned experiments compare a plain velocity MLP and a data predictor in d ≤ 2. Image-scale samplers use preconditioned denoisers, whose small-noise limit is the g′ = 1 case that Prop. D.1(b) does not classify.
- **Source**: R2 W4 (major).
- **Requirement**: Add EDM-style and ε-predicting parametrisations to the composition test, or limit the claims to the two parametrisations tested.
- **Acceptance criteria**: Either the composition test includes a preconditioned denoiser and the ε-predicting U-Net, or Contribution 4 and §7 restrict their claims to the plain velocity MLP and data predictor.

**R9: Incomplete d = 8/32 runs**
- **Problem**: Table 17 labels the d = 8/32 data predictor cfm_x_a without describing its input, and only 10 of 27 planned runs finished.
- **Source**: R2 W4 (major).
- **Requirement**: Describe the input, or remove the rows.
- **Acceptance criteria**: Table 17 either documents the cfm_x_a input for d = 8 and d = 32 and states which planned runs completed, or no longer contains those rows.

**R10: Integrator caveat for the practical reading**
- **Problem**: The attracting tie is stiff. Fixed-step RK4 ejects the trajectories, and the one apparent agreement in the positive control was a rounding effect. Every reported basin uses stiff integration with stopping rules taken from the proofs. The main-text practical reading and the Broader Impact omit this.
- **Source**: DA M2 (major). R1 W3 independently confirms the integrator fact (the fixed-step stress test cannot detect attracting ties).
- **Requirement**: Move the integrator caveat into the main-text practical reading and the Broader Impact, or show the blend survives standard sampler discretisations.
- **Acceptance criteria**: The main text states that the reported blend basins were obtained with stiff integration and that fixed-step explicit schemes did not reach the blend, or it reports evidence that the blend survives a standard discretisation.

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Use "exact conditional flow" in the title | SC-4 | minor | text: Abstract — "to the midpoint of two training examples exactly above an explicit threshold" (EIC W3 bundle) | 4 | EIC (DA M3) | should_fix | sentence: title | interpretive_ambiguity_remains: claim (title scope) |
| S2 | Reconcile "d ≤ 2" in abstract and §8 with the d = 8/32 runs in Appendix A.4 | SC-6 | minor | text: §8 and Appendix A.4 — "our learned composition runs use three to" ... "d = 8 and d = 32 the networks also miss the blend" | 5 | EIC | should_fix | sentence: Abstract, §8 | reporting_requirement_unmet: section (§8) |
| S3 | State Prop. D.1 compactly in §6 or demote it from the contribution list | SC-7 | minor | text: §1 contribution 4 — "A network with integrable Lipschitz bounds has an atomless" | 4 | EIC | should_fix | section: §6 | editorial_conformance_unmet: section (§6) |
| S4 | Mark main-text references to relocated figures and tables as "in Appendix …" | SC-8 | minor | text: §5.3 — "exponentially small (Figure 9)" | 5 | EIC | should_fix | sentence: §5.3, §6, §7 references | reader_traceability_reduced: manuscript |
| S5 | Redirect appendix captions that point to Section 7 to Appendix A.4 or F.2 | SC-9 | minor | text: Figure 2 caption — "13% to the centre and 41% to edge midpoints (Section 7)" | 4 | EIC | should_fix | sentence: Figure 2 caption, Appendix A.3 | reader_traceability_reduced: figure (Figure 2) |
| S6 | Expand the Lyapunov–Perron step of Thm. 5.4 with explicit constants, the δ → ϱ → T order and a self-mapping lemma, or cite a nonautonomous invariant-manifold theorem | SC-10 | minor | text: Appendix C.7, Step 4, "after shrinking δ it is a contraction" | 4 | R1 | should_fix | section: Appendix C.7 Step 4 | method_reproducibility_unresolved: section (Appendix C.7) |
| S7 | Rerun the stress test with the stiff integrator and stopping rules, or call Table 13 a consistency check that cannot detect attracting ties | SC-11 | minor | text: Section 7, line 413, "Wherever the theorems exclude a blend, the computed endpoints lie at the atoms up"; Appendix F.2 | 5 | R1 | should_fix | re_analysis: Table 13 (or sentence: §7) | evidence_gap_remains: table (Table 13) |
| S8 | Show all spectral-check rows or state the simplex exception in the Table 7 caption; report the detectable basin size; call the bounded-profile criterion a proxy | SC-12 | minor | table: Table 14, simplex rows at 1.1 w_c and 2 w_c (sink, fraction 0.0000) | 4 | R1 (DA minor check) | should_fix | section: Table 7 caption, Appendix A.4 | evidence_gap_remains: table (Table 7) |
| S9 | Bound the off-pair field after the CIFAR handoff, or label CIFAR fractions as approximate magnitudes; state that existence follows from Thm. 5.4(d) | SC-13 | minor | text: Appendix F.2, "we approximate the remaining field by the two-atom field" | 4 | R1 | should_fix | re_analysis: Appendix F.2 CIFAR handoff (or sentence: §7) | method_reproducibility_unresolved: dataset (CIFAR-10 pairs) |
| S10 | Add "in the limit t ↑ 1" to the "only reweight" statements; if possible, give a finite-cutoff mass bound for the two-atom field | SC-14 | minor | text: Section 8, "at a positive cutoff, sources near a tie"; "we give no bound on that mass uniform in h" | 4 | R1 (DA M3) | should_fix | sentence: Abstract, Broader Impact | claim_scope_unsupported: claim (only reweight) |
| S11 | Call the Thm. 5.4(d) threshold sufficient in the statement, notation table and captions, or prove the converse for the regular simplex | SC-15 | minor | text: Table 3 (Notation), "threshold of the configuration at hand" | 4 | R1 | should_fix | sentence: Table 3, triangle/simplex captions | claim_scope_unsupported: claim (threshold of configuration) |
| S12 | Add a short proof idea for Thm. 5.4 to §5.4, freeing space from Table 1 or related work (arbitrated SPLIT, see Disagreement 1) | SC-16 | minor | absence: main-text Sections 5.3–5.5 — expected a short proof idea for Theorem 5.4 (blow-up coordinates, rate β → ∞ against a slow normal decay, the potential Ψ for boundedness of profiles); checked main-text pages 4–8, the paragraph after Theorem 5.4, Section 5.5 and the Limitations | 3 | R1 (EIC disputed) | should_fix | section: §5.4 | reader_traceability_reduced: section (§5.4) |
| S13 | Report CIFAR-10 training length relative to a memorisation-onset estimate; align the Appendix A.1 wording with the A.4 caveat | SC-22 | minor | text: Appendix A.4 "give slopes from 0.32 to 0.43 at h = 4" | 3 | R2 | should_fix | re_analysis: CIFAR-10 training curves (existing runs) | interpretive_ambiguity_remains: dataset (CIFAR-10) |
| S14 | Replace "follow the label-noise reference" in d = 2 with "match the second moment of" | SC-23 | minor | text: §7 Learned fields "Networks trained with label noise follow the label-noise reference" | 5 | R2 | should_fix | sentence: §7 | claim_scope_unsupported: claim (label-noise tracking) |
| S15 | Bring Cai et al. (2026), Biroli et al. (2024) and Pham et al. (2025) into main-text related work, with one-line positioning | SC-24 | minor | absence: §2 Related Work (main text) — expected Cai et al. (2026), Biroli et al. (2024) and Pham et al. (2025) with one-line positioning; checked §1, §2, §6, §7 and Table 1 | 4 | R2 | should_fix | section: §2 | evidence_gap_remains: section (§2) |
| S16 | Add a conditional statement on B to the practice paragraph without asserting a typical regime (arbitrated SPLIT, unresolved dissent, see Disagreement 2) | SC-25 | minor | text: §1 What this means in practice "sampler exceed it depends on its B, which we do not estimate" | 3 | R2 (R3 disputed) | should_fix | sentence: §1 practice paragraph | interpretive_ambiguity_remains: claim (practical threshold) |
| S17 | Attach the exact-field / trained-model caveat to the composition dual-use sentence in the Broader Impact | SC-26 | minor | text: Broader Impact, line 467 "so it may amplify extraction" | 4 | R3 (DA M2) | should_fix | sentence: Broader Impact | claim_scope_unsupported: claim (composition dual use) |
| S18 | Reword "computable from the labels" to the returned index and probability; state what an auditor must hold | SC-27 | minor | text: Broader Impact, line 462 "is computable from the query, the bandwidth and the training labels" | 4 | R3 | should_fix | sentence: Broader Impact | interpretive_ambiguity_remains: claim (label computability) |
| S19 | Prove the ρ/√M recovery rate with its conditions, or soften the sentence | SC-28 | minor | text: App. A.1, line 754 "a smoothed bootstrap whose source record" | 4 | R3 | should_fix | sentence: Appendix A.1 | claim_scope_unsupported: claim (recovery rate) |
| S20 | Assess the near-hull CIFAR samples for single-image recoverability with existing samples, or state in §7 that the ratio criterion counts blends as novel | SC-29 | minor | text: App. A.4, line 1135 "so whether these samples leak a training record is not" | 3 | R3 | should_fix | re_analysis: existing CIFAR samples (or sentence: §7) | evidence_gap_remains: dataset (CIFAR-10 off-support samples) |
| S21 | Qualify a_j = 2z − a_i to exact two-record midpoints and name the informed-adversary setting | SC-30 | minor | text: §1, line 098 "to anyone who holds ai" | 4 | R3 | should_fix | sentence: §1, §5.5 | claim_scope_unsupported: claim (blend leakage) |
| S22 | State in §5.5 or the Table 6 caption that generic negative prompts have B ≈ 0 and change nothing at the tie; give the coefficient ranges of the blending recipe | SC-31 | minor | text: §1, line 047 "which a negative prompt against the other atom lacks" | 4 | R3 | should_fix | sentence: §5.5 or Table 6 caption | interpretive_ambiguity_remains: claim (negative-prompt sign rule) |

### Source-Traceability Checklist

Source order only; this is not a work order. Author triage (`will_address`, `wont_address`, `not_on_point`) is collected later in a separate sidecar.

- [ ] R1 — obligation `must_fix`: bridge from exact field to practice; Prop. D.1 consequence in main text (SC-1)
- [ ] R2 — obligation `must_fix`: reframe headline around composition results (SC-2)
- [ ] R3 — obligation `must_fix`: qualify the abstract threshold claim (SC-3)
- [ ] S1 — obligation `should_fix`: "exact" in the title (SC-4)
- [ ] R4 — obligation `must_fix`: fix Figure 5(a) theorem labels (SC-5)
- [ ] S2 — obligation `should_fix`: reconcile d ≤ 2 with the d = 8/32 runs (SC-6)
- [ ] S3 — obligation `should_fix`: state Prop. D.1 in §6 or demote it (SC-7)
- [ ] S4 — obligation `should_fix`: mark appendix locations of relocated figures and tables (SC-8)
- [ ] S5 — obligation `should_fix`: redirect captions pointing to Section 7 (SC-9)
- [ ] S6 — obligation `should_fix`: expand the Lyapunov–Perron step (SC-10)
- [ ] S7 — obligation `should_fix`: stress-test power or relabel Table 13 (SC-11)
- [ ] S8 — obligation `should_fix`: full spectral-check reporting (SC-12)
- [ ] S9 — obligation `should_fix`: CIFAR handoff bound or relabel (SC-13)
- [ ] S10 — obligation `should_fix`: "in the limit t ↑ 1" qualifier (SC-14)
- [ ] S11 — obligation `should_fix`: "sufficient threshold" wording (SC-15)
- [ ] S12 — obligation `should_fix`: proof idea for Thm. 5.4 in §5.4 (SC-16)
- [ ] R5 — obligation `must_fix`: positive-prior scope versus deployed conditioning (SC-17)
- [ ] R6 — obligation `must_fix`: composition literature positioning (SC-18)
- [ ] R7 — obligation `must_fix`: recast Contribution 4 (SC-19)
- [ ] R8 — obligation `must_fix`: parametrisations tested or narrowed claims (SC-20)
- [ ] R9 — obligation `must_fix`: document or remove the d = 8/32 rows (SC-21)
- [ ] S13 — obligation `should_fix`: CIFAR training horizon (SC-22)
- [ ] S14 — obligation `should_fix`: "match the second moment" wording (SC-23)
- [ ] S15 — obligation `should_fix`: closest neighbours in main-text related work (SC-24)
- [ ] S16 — obligation `should_fix`: conditional statement on B (SC-25)
- [ ] S17 — obligation `should_fix`: caveat on the composition dual-use sentence (SC-26)
- [ ] S18 — obligation `should_fix`: "computable from the labels" wording (SC-27)
- [ ] S19 — obligation `should_fix`: ρ/√M rate (SC-28)
- [ ] S20 — obligation `should_fix`: near-hull CIFAR samples (SC-29)
- [ ] S21 — obligation `should_fix`: a_j = 2z − a_i conditions (SC-30)
- [ ] S22 — obligation `should_fix`: negative-prompt mapping (SC-31)
- [ ] R10 — obligation `must_fix`: integrator caveat in the practical reading (SC-32, DA M2)

Seat questions and minor issues not listed above (R1 Questions 1–4 and Minor Issues; R2 Questions 1–6, Missing key references and Minor issues; R3 Questions 1–4 and reading recommendations) remain in the seat reports. Answer them in the response letter; they add no roadmap obligation beyond the items above. Suggested references marked [UNVERIFIED] in the seat reports have not been verified by this synthesis.

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED

### Response Letter Instructions

Respond to every item using `templates/revision_response_template.md`. Include:
1. A response and revision description for each Required Revision (R1–R10).
2. A response for each Suggested Revision (S1–S22), adopted or with reasons for not adopting.
3. Change markup in the revised manuscript.
4. A cross-reference table of new page and line numbers.

For the two arbitrated disagreements (S12, S16), state explicitly how the revision handles each side's position.

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. Every seat that assessed the proofs and the internal logic found them sound. The revision is about framing, scope and the link to practice, not about correctness. The revised manuscript will undergo another round of review.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary (EIC)
- Recommendation: not stated explicitly; D5 warn, D6 warn ("warn-level, fixable by rewriting and reframing without new results") | Confidence: per-finding 4–5
- Key Point: The topic fits ICLR and the main text stays within nine pages, but the practical significance rests on the exact field and the new composition results are not the headline.

### Reviewer 1 (Methodology) Summary
- Recommendation: Accept with minor revisions (methodological grounds) | Confidence: 4
- Key Point: R1 re-derived the central proofs and found no gap beyond local fixes. The concerns are scope and evidential overstatement: the abstract threshold, the powerless fixed-step test, the selective spectral summary and the uncontrolled CIFAR handoff. D1 and D3 are warn.

### Reviewer 2 (Domain) Summary
- Recommendation: Major revision | Confidence: 4
- Key Point: The theory and its credit to prior work are accurate. The link to practice is weak: the positive-prior regime, the thin composition positioning, Contribution 4's framing and the untested image-scale parametrisations. D2 is warn.

### Reviewer 3 (Perspective) Summary
- Recommendation: Minor revision (D4 axis) | Confidence: 4
- Key Point: The privacy reading is mostly well hedged. Several practitioner-facing sentences lack their conditions, and threat-model terms are undefined. D4 is warn.

### Devil's Advocate Summary
- Recommendation: N/A, findings only
- Key Challenge: No CRITICAL challenge. The strongest counter-argument (MAJOR M1–M3): the paper rigorously classifies a limit object whose distinguishing property cannot be observed in trained models, is not reached by fixed-step integrators, and depends on a conditioning regime the motivating applications do not use. D3 is warn.


## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Karras, T. et al. (2022) "Elucidating the Design Space of Diffusion-Based Generative Models" arXiv:2206.00364 | Found in an index |
| R2 | 2 | Ambrogioni, L. (2024) "In Search of Dispersed Memories: Generative Diffusion Models Are Associative Memory Networks" | Found in an index |
| R2 | 3 | Garipov, T. et al. (2023) "Compositional Sculpting of Iterative Generative Processes" | Found in an index |
| R2 | 4 | Wang, Z. et al. (2023) "Concept Algebra for (Score-Based) Text-Controlled Generative Models" | Found in an index |
| R2 | 5 | Okawa, M. et al. (2023) "Compositional Abilities Emerge Multiplicatively: Exploring Diffusion Models on a Synthetic Task" | Found in an index |
| R2 | 6 | Achilli, B. et al. (2024) "Losing Dimensions: Geometric Memorization in Generative Diffusion" | Found in an index |
| R3 | 1 | Balle, B. et al. (2022) "Reconstructing Training Data with Informed Adversaries" arXiv:2201.04845 | Found in an index |
| R3 | 2 | Jagielski, M. et al. (2020) "Auditing Differentially Private Machine Learning: How Private is Private SGD?" arXiv:2006.07709 | Found in an index |
| R3 | 3 | Steinke, T. et al. (2023) "Privacy Auditing with One (1) Training Run" arXiv:2305.08846 | Found in an index |
| R3 | 4 | Pizzi, E. et al. (2022) "A Self-Supervised Descriptor for Image Copy Detection" arXiv:2202.10261 | Found in an index |
| R3 | 5 | Ghalebikesabi, S. (2023) "Differentially Private Diffusion Models Generate Useful Synthetic Images" | Found in an index |
| R3 | 6 | Webster, R. (2023) "A Reproducible Extraction of Training Images from Diffusion Models" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.


## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 36 of 36 findings from 5 reviewers: it marked 0 as contradicted, and 5 cannot be checked from the manuscript alone.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

Dispatcher note: the judge ran as a separate subagent of the session model, instructed to read only checks/claims/prompt.md and write only checks/claims/reply.md; its tool access was restricted by instruction, not by the runtime.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 1011: ECCV (the initials before its parentheses do not spell it)
- Body, line 1038: ICML (the initials before its parentheses do not spell it)
- Body, line 5795: ROS2 (the initials before its parentheses do not spell it)
- Body, line 5879: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Defined after first use | ICLR | 80 |
| Body | 8 | Not defined | FLOW | 1 |
| Body | 8 | Not defined | KEEP | 3 |
| Body | 8 | Not defined | WHICH | 1 |
| Body | 9 | Not defined | ITS | 1 |
| Body | 9 | Not defined | ON | 2 |
| Body | 9 | Not defined | SET | 1 |
| Body | 156 | Not defined | WORK | 2 |
| Body | 193 | Not defined | AND | 5 |
| Body | 193 | Not defined | SETUP | 1 |
| Body | 230 | Not defined | EXACT | 3 |
| Body | 230 | Not defined | THE | 10 |
| Body | 247 | Not defined | ODE | 9 |
| Body | 310 | Not defined | FIELDS | 2 |
| Body | 317 | Not defined | PN | 31 |
| Body | 357 | Not defined | ATOMS | 3 |
| Body | 357 | Not defined | FIELD | 2 |
| Body | 413 | Not defined | ANY | 2 |
| Body | 413 | Not defined | TWO | 4 |
| Body | 470 | Not defined | CAN | 1 |
| Body | 470 | Not defined | LEAVE | 1 |
| Body | 526 | Not defined | IN | 2 |
| Body | 547 | Not defined | DL | 2 |
| Body | 547 | Not defined | PL | 64 |
| Body | 659 | Not defined | BLEND | 1 |
| Body | 659 | Not defined | NEEDS | 1 |
| Body | 659 | Not defined | REACH | 1 |
| Body | 659 | Not defined | TO | 2 |
| Body | 659 | Not defined | WHAT | 1 |
| Body | 684 | Not defined | CIFAR | 23 |
| Body | 713 | Not defined | CFM | 7 |
| Body | 739 | Not defined | IMPACT | 1 |
| Body | 764 | Not defined | AI | 2 |
| Body | 764 | Not defined | USE | 1 |
| Body | 826 | Not defined | ETH | 1 |
| Body | 890 | Not defined | USENIX | 1 |
| Body | 893 | Not defined | CVF | 3 |
| Body | 893 | Not defined | IEEE | 4 |
| Body | 897 | Defined again | ICLR | 80 |
| Body | 916 | Not defined | MCMC | 2 |
| Body | 945 | Not defined | NJ | 1 |
| Body | 959 | Defined again | CVPR | 3 |
| Body | 970 | Defined again | ICLR | 80 |
| Body | 994 | Defined again | ICLR | 80 |
| Body | 998 | Not defined | PDE | 1 |
| Body | 1024 | Defined again | ICLR | 80 |
| Body | 1057 | Not defined | CADS | 1 |
| Body | 1058 | Defined again | ICLR | 80 |
| Body | 1072 | Defined again | ICLR | 80 |
| Body | 1084 | Defined again | CVPR | 3 |
| Body | 1097 | Defined again | ICLR | 80 |
| Body | 1111 | Defined again | ICLR | 80 |
| Body | 1125 | Not defined | OF | 1 |
| Body | 1140 | Not defined | FROM | 1 |
| Body | 1140 | Not defined | MAIN | 1 |
| Body | 1140 | Not defined | MOVED | 1 |
| Body | 1140 | Not defined | TEXT | 1 |
| Body | 1395 | Not defined | OR | 1 |
| Body | 1496 | Not defined | RThe | 1 |
| Body | 1785 | Not defined | RK4 | 13 |
| Body | 1937 | Not defined | FOR | 3 |
| Body | 1937 | Not defined | PROOFS | 2 |
| Body | 1950 | Not defined | LEMMAS | 1 |
| Body | 1950 | Not defined | THREE | 1 |
| Body | 1969 | Not defined | DTi | 2 |
| Body | 2135 | Not defined | HARD | 1 |
| Body | 2180 | Not defined | EhU | 1 |
| Body | 2282 | Not defined | LABEL | 2 |
| Body | 2282 | Not defined | NOISE | 3 |
| Body | 2509 | Not defined | HT | 3 |
| Body | 2509 | Not defined | ZT | 5 |
| Body | 2630 | Not defined | FM | 1 |
| Body | 2646 | Not defined | SDE | 1 |
| Body | 2659 | Not defined | BASIC | 1 |
| Body | 2659 | Not defined | FACTS | 1 |
| Body | 2702 | Not defined | DKL | 7 |
| Body | 2838 | Not defined | STEPS | 1 |
| Body | 2904 | Not defined | BL | 1 |
| Body | 3021 | Not defined | KL | 2 |
| Body | 3067 | Not defined | ofRC | 1 |
| Body | 3091 | Not defined | CovQ | 1 |
| Body | 3272 | Not defined | RK | 2 |
| Body | 3342 | Not defined | XR | 1 |
| Body | 3605 | Not defined | XZ | 1 |
| Body | 4154 | Not defined | tPL | 1 |
| Body | 4306 | Not defined | DA | 5 |
| Body | 4310 | Not defined | rDA | 1 |
| Body | 4482 | Not defined | DQ | 2 |
| Body | 4560 | Not defined | BR0 | 5 |
| Body | 4617 | Not defined | wIL | 1 |
| Body | 4643 | Not defined | IL | 8 |
| Body | 4715 | Not defined | PK | 1 |
| Body | 4754 | Not defined | ATOM | 1 |
| Body | 4754 | Not defined | TIES | 1 |
| Body | 4868 | Not defined | PROOF | 1 |
| Body | 4881 | Not defined | MLP | 3 |
| Body | 4950 | Not defined | LR | 1 |
| Body | 5200 | Not defined | SiLU | 1 |
| Body | 5211 | Not defined | DDPM | 1 |
| Body | 5489 | Not defined | DOP853 | 1 |
| Body | 5589 | Not defined | LIMIT | 2 |
| Body | 5606 | Not defined | PrN | 1 |
| Body | 5714 | Not defined | LF | 1 |
| Body | 5715 | Not defined | PLF | 1 |
| Body | 6078 | Not defined | GPU | 1 |
