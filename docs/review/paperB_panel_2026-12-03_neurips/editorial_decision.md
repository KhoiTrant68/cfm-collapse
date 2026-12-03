# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the exact target fields to the completed panel's `execution_topology_sha256`. No such artifact exists for this panel (see Review Panel Provenance).

## Manuscript Information

- **Title**: Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images
- **Manuscript ID**: paperB (panel `paperB-2026-12-03-neurips`)
- **Field**: Empirical science of diffusion models (memorisation versus novelty in trained samplers)
- **Target venue**: NeurIPS 2026, main track, full research paper (author-confirmed)
- **Venue criteria binding**: `criteria_binding_unavailable`. No criteria manifest was supplied, and all five Phase 1 cards carry the literal `criteria_binding_unavailable` line. This letter makes no claim of conformance with formal NeurIPS reviewing criteria; every judgement below is against the sprint-contract dimensions D1–D6 only.
- **Decision Date**: 2026-12-03
- **Review Round**: Round 1
- **Contract**: `reviewer/reviewer_full/v2`, mode `reviewer_full`, panel_size 5; `contract.json` SHA-256 `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2`

Seat naming in this letter: to avoid a clash with the roadmap transport references `R1..R13`, the scoring seats are called **EIC** (Journal-Fit Reviewer), **Methodology** (contract seat R1), **Domain** (contract seat R2) and **Perspective** (contract seat R3), plus the **DA** (Devil's Advocate). `R<n>` and `S<n>` below are always roadmap transport references, never seats.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: none. The `review-panel-provenance/1.0` artifact was not built and was **not replay-validated**.
- **Why**: the builder and replay validator `scripts/review_panel_provenance.py` pins `CONTRACT_SHA256 = e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`, which matches no shipped contract file. The contract actually used (`contract.json`, identical to the plugin's `shared/contracts/reviewer/full.json`) hashes to `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2`. The builder therefore rejects the true contract binding, and the pinned hash was not substituted to make it pass.
- **Carrier state (protocol-mandated)**: `invalid`, reason `absent`. Per the provenance protocol, the validated status of every axis is therefore `unknown`.
- **Artifact SHA-256 / Normalized manifest SHA-256 / Execution topology SHA-256**: not available (no artifact).
- **Panel ID**: `paperB-2026-12-03-neurips` (from `provenance_input.json`, unvalidated)
- **Fresh-context scope**: `within_panel_attempt_only`. This does not compare retries or prior rounds.

Dispatcher observations, rendered verbatim from `provenance_input.json` (unvalidated input, not a replayed artifact):

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-ab99f55ce71d364c2 | false | claude | anthropic | null |
| R1 | methodology | model | subagent-a93c708ba2f29f48a | false | claude | anthropic | null |
| R2 | domain | model | subagent-a25826ce3eb3a966e | false | claude | anthropic | null |
| R3 | perspective | model | subagent-a42f801d7cc208f95 | false | claude | anthropic | null |
| DA | da | model | subagent-a07fc6b79658984b3 | false | claude | anthropic | null |

| Provenance axis | Validated carrier status | Value the protocol's axis rules give for the unvalidated observations |
|---|---|---|
| Role-separated | unknown | true (five unique recorded role IDs) |
| Within-panel invocation-context separation | unknown | true (five unique recorded context IDs, this attempt only) |
| Blind to peer outputs | unknown | true (every seat records `peer_outputs_visible: false`) |
| Model-family distinct | unknown | false (all five seats `claude`) |
| Provider distinct | unknown | false (all five seats `anthropic`) |
| Human-reviewer distinct | unknown | false (all five seats are model actors; no human reviewer) |

- **Disclosed rerun**: the Methodology seat's context (`subagent-a93c708ba2f29f48a`) is its second attempt. The first attempt's Phase 2 failed the conformance lint (`ANCHOR-INVALID`: unbalanced locator delimiters) and was archived. The failed attempt is excluded from this synthesis and was not read. Because the fresh-context scope is `within_panel_attempt_only`, nothing here establishes that the second context was new relative to the first attempt.
- **Binary independence claim**: Not computed. Persona or role diversity proves only role separation; this panel is not described as independent.
- **Correlated-error disclosure (carrier state, family unknown)**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.
- **Correlated-error disclosure (dispatcher observation, same family)**: All model-executed review seats used one model family; role separation does not remove correlated-error risk.
- **Cross-model decision check**: not run (`ARS_CROSS_MODEL` unset).

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images" for review against the NeurIPS 2026 main track. Five role-separated review seats assessed the manuscript: a Journal-Fit Reviewer, three peer-review seats (methodology, domain, and a privacy/audit perspective) and a Devil's Advocate. All five were the same model family (see the provenance block above), so their agreement is not evidence from independent error processes.

## Decision

### Major Revision

### Mechanical audit (sprint contract v2, three-step protocol)

Step 1, role-scoped scoring matrix (assessed eligible seats only; ineligible `not_assessed` entries excluded from numerator and denominator):

| Dimension | Priority | Eligible roles | Assessed scores | Verdict (worst) |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | methodology=warn | warn |
| D2 domain_accuracy | mandatory | domain | domain=warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | da=warn, methodology=warn | warn |
| D4 cross_disciplinary_relevance | high | perspective | perspective=warn | warn |
| D5 writing_and_structure | normal | eic | eic=warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | eic=warn | warn |

No seat abstained on an eligible dimension, no dimension is unassessed, no seat scored `block`, and no seat declared a fatal block. No seat filed a Scoring Plan Dissent.

Step 2, failure conditions:

| Condition | Expression | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1 (95) | any mandatory dimension has a fatal block | any | no fatal block anywhere | false |
| F2 (90) | any mandatory dimension scores 'block' | any | no block anywhere | false |
| F3 (70) | two or more mandatory dimensions score 'warn' or worse | majority | D1 (n=1, owner warn) true; D2 (n=1, owner warn) true; D3 (n=2, both warn) true; D6 (n=1, owner warn) true; 4 ≥ 2 | true |
| F4 (60) | any high-priority dimension scores 'block' | any | D4 = warn | false |
| F5 (40) | any dimension scores 'warn' or worse | any | all six dimensions warn | true |
| F0 (10) | every dimension scores 'pass' | all | no dimension passes | false |

Step 3, precedence: fired conditions are F3 (severity 70, action major_revision) and F5 (severity 40, action minor_revision). The highest-severity fired condition is F3.

```
dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

### Devil's Advocate CRITICAL adjudication

The DA's `#### CRITICAL` table in `da.phase2.md` is present and empty (header row only, no `C<n>` IDs). There is therefore nothing to adjudicate: the adjudication list above is `[]`, no rejection rationale is required, and no DA-CRITICAL-vs-accept marker applies (the decision is not accept). The DA's five MAJOR findings (M1–M5) do not enter the consensus count; they are recorded against the roadmap items they corroborate in the Consensus Analysis and the roadmap tables.

---

## Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The citation dates (arXiv versions from June to November 2026, a version revised 8 October 2026) are inconsistent with a NeurIPS 2026 main-track submission, so the configured venue and cycle, and with them the prior-work versus concurrent-work boundary, are unresolved | EIC | text: References line 379 "13419v3. Version 3, revised 8 October 2026." | R1 |
| R2 | The delta over collapse-time and hybrid-sampler work is narrow: on the public model the control returns "no difference", which is largely what posterior geometry and non-memorisation predict | EIC; Domain | text: §2 line 87 "already describe an early decision and a late one, using training images only" | R2 |
| R7 | The central claim that the public model "behaves the same" on seen and unseen images rests on point estimates, with no paired interval or equivalence margin in the main text | Methodology; EIC; Domain | text: Abstract, lines 9-10, "The public model behaves the same on both sets" | R7 |

---

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence (self-reported scope only) |
|---|---|---|---|
| Journal-Fit Reviewer (EIC) | NeurIPS Area Chair, Probabilistic methods / Deep generative models | Major Revision ("borderline, leaning reject" in NeurIPS terms) | 4 |
| Peer Reviewer 1 (Methodology) | ML evaluation methodologist, interventional designs and resampling inference | Major Revision | 4 |
| Peer Reviewer 2 (Domain) | Diffusion and flow-matching theory, memorisation–generalisation transition | Major Revision | 4 |
| Peer Reviewer 3 (Perspective) | ML privacy and security, extraction and membership inference | Major Revision (perspective remit only) | 4 |
| Devil's Advocate | Fixed adversarial seat | N/A — findings only | N/A — per-finding only |

Confidence values are reviewers' self-reported uncertainty and scope disclosures. They were not totalled, averaged or used to weight or resolve any finding.

---

## Consensus Analysis

### Step 1b — Weakness sub-claim inventory

Only non-silent positions are listed; every seat not listed for a sub-claim is `not-mentioned` (silence, not opposition). Severity and confidence are transported from the seat's own finding. `disputed` marks a materially different severity or remedy for the same sub-claim.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | Timeline vs NeurIPS 2026 | EIC | raised | EIC W1 — text: References line 379 "13419v3. Version 3, revised 8 October 2026." | major | 4 |
| SC-2 | Narrow delta; public-model result expected | EIC | raised | EIC W2 — text: §2 line 87 "already describe an early decision and a late one, using training images only" | major | 4 |
| SC-2 | Generic result predicted by geometry | Domain | corroborated | Domain W2 — text: §2 l. 90 "What we add is the combination" | major | 4 |
| SC-3 | Lesson's bite on prior work not shown | EIC | raised | EIC W3 — text: Appendix A.2 line 590 "so this is not a like-for-like comparison" | major | 3 |
| SC-4 | Title/abstract over-promise | EIC | raised | EIC W4 — text: Abstract line 13 "and late landing are those of a denoiser started near any image." | minor | 4 |
| SC-4 | Title labels the generic behaviour | Domain | disputed (severity) | Domain W1 — text: title and Abstract l. 8 | major | 4 |
| SC-5 | Theorem 4.1 disconnected from experiments | EIC | raised | EIC W5 — text: §6 line 286 "are compatible with the theorem but are not evidence for it." | major | 4 |
| SC-5 | Theorem dichotomy not realised by trained nets | Domain | corroborated | Domain W3 — text: §4 l. 169 and §6 l. 287 | major | 4 |
| SC-6 | Main text not self-contained | EIC | raised | EIC W6 — text: §6 line 274 | minor | 4 |
| SC-7 | Training-recipe confound | EIC | raised | EIC W7 — text: §6 line 283 "between them is therefore not a contrast in training-set size alone" | major | 3 |
| SC-7 | Abstract omits recipe confound | Methodology | disputed (severity and remedy) | Methodology W6 — text: Abstract, lines 8-9 | minor | 4 |
| SC-8 | Sameness without interval/margin | EIC | raised | EIC W8 — text: Checklist Q7 line 1556 "Tables 1 and 3 report point shares" | minor | 3 |
| SC-8 | Sameness without paired interval or equivalence margin | Methodology | disputed (severity) | Methodology W1 — text: Abstract, lines 9-10 | major | 5 |
| SC-8 | Resolution of the 500-sample comparison | Domain | corroborated | Domain W8 — text: §5.2 l. 212 | minor | 3 |
| SC-9 | Choice readout ≈ state's nearest image | EIC | raised | EIC W9 — text: §5.2 line 219 "The swap adds little to the state itself" | minor | 3 |
| SC-9 | Choice readout ≈ state argmax | Methodology | corroborated | Methodology W9 — text: Section 5.2, line 219 | minor | 4 |
| SC-9 | =L is essentially the posterior argmax (state it in main text) | Domain | disputed (severity) | Domain W2 — text: §2 l. 90 | major | 4 |
| SC-10 | Seen = unseen shown under one criterion/convention | EIC | raised | EIC W10 — text: §5.2 line 250 | minor | 3 |
| SC-10 | Contrast sensitivity not reported | Methodology | corroborated | Methodology W7 — table: Table 14 | minor | 5 |
| SC-11 | Pre-stated readings did not hold | EIC | raised | EIC W11 — text: Appendix F line 1311 "Neither stated reading holds as written." | minor | 4 |
| SC-11 | Exploratory contrasts drive the main text; failure not disclosed there | Methodology | disputed (severity; whether main text discloses) | Methodology W4 — text: Appendix F, line 1311 and Section 6, line 296 | major | 5 |
| SC-12 | Companion overlap | EIC | raised | EIC W12 — text: §3 lines 133-134 | minor | 3 |
| SC-13 | Checklist Q8/Q16/Q3 | EIC | raised | EIC W13 — text: Checklist Q8 line 1588 | minor | 4 |
| SC-14 | Public seen arm is one subsample; density effect | Methodology | raised | Methodology W2 — text: Section 5.2, lines 211-212 | major | 4 |
| SC-15 | Test-train near-duplicates in unseen reference | Methodology | raised | Methodology W3 — absence: Section 5.2 control and Appendix F | minor | 4 |
| SC-15 | Test-train near-duplicates in unseen reference | Perspective | corroborated | Perspective W5 — text: §5.2, l.211 | minor | 3 |
| SC-16 | Uncertainty over samples, claims about models | Methodology | raised | Methodology W5 — text: Appendix E, lines 1132-1133 | major | 4 |
| SC-17 | Exact→net landing confounds hand-over and late field | Methodology | raised | Methodology W8 — text: Section 5.2, lines 252-253 | minor | 4 |
| SC-18 | Contribution bullet overstates 2000-image model | Methodology | raised | Methodology W10 — text: Contributions, lines 53-55 | minor | 5 |
| SC-19 | Subset weights not released | Methodology | raised | Methodology W11 — text: Reproducibility statement, lines 490-491 | minor | 5 |
| SC-20 | Disjoint-training-set / reproducibility evidence not discussed | Domain | raised | Domain W2 — text: §2 l. 90 "What we add is the combination" | major | 4 |
| SC-21 | "Choice" terminology for near-tied endpoints | Domain | raised | Domain W4 — text: §5.2 l. 223 | minor | 4 |
| SC-22 | Parameterisation-null interpretation | Domain | raised | Domain W5 — text: App. A.6 l. 754 | minor | 4 |
| SC-23 | Section 3 setting not the experimental regime | Domain | raised | Domain W6 — text: §5.1 l. 182 | minor | 4 |
| SC-24 | Theorem coordinates vs measured coordinates | Domain | raised | Domain W7 — text: §6 l. 272 | minor | 4 |
| SC-25 | "Does not depend on the training set" vs membership-inference evidence | Domain | raised | Domain W8 — text: §5.2 l. 212 | minor | 3 |
| SC-26 | Missing phase-transition / Gaussian-score work | Domain | raised | Domain W9 — absence: §2 and Appendix A.2 | minor | 4 |
| SC-27 | Audit recommendation is the standard MI baseline | Perspective | raised | Perspective W1 — text: Broader impact statement, l.474 "audits should compare" | major | 4 |
| SC-28 | Pixel-space copy criterion limits the privacy reading | Perspective | raised | Perspective W2 — text: Appendix E, l.1287 | major | 3 |
| SC-29 | Broader impact omits setting limits | Perspective | raised | Perspective W3 — text: §5.2, l.253 | minor | 4 |
| SC-30 | Gap is a membership signal; dual-use claim unmeasured | Perspective | raised | Perspective W4 — text: Broader impact statement, l.478 | minor | 4 |
| SC-31 | Exact-field audit feasible only for training-set holder | Perspective | raised | Perspective W6 — text: §1, l.65 | minor | 4 |
| SC-32 | Checklist item 10 misdescribes broader impact | Perspective | raised | Perspective W7 — text: NeurIPS checklist item 10, l.1617 | minor | 5 |

Surface-form parity: every sub-claim above was evaluable as written; none was down-rated or credited on phrasing. Anchors were spot-checked against `manuscript.txt` (the anchors for SC-1, SC-2, SC-5, SC-8, SC-11, SC-14, SC-27 and SC-28, among others, occur at the stated lines).

### Points of Agreement (Consensus)

**[CONSENSUS-4]**: none. No sub-claim was raised or corroborated by all four non-DA seats.

**[CONSENSUS-3]**: none. The closest is SC-8 (EIC, Methodology and Domain all raise it; Perspective silent), but it carries a severity conflict and is therefore a SPLIT, arbitrated below.

**Corroborated findings (2/4, no conflict)**:
1. SC-2 (EIC W2, Domain W2; Methodology and Perspective silent): the public-model "no difference" result is largely expected from posterior geometry and non-memorisation, so the delta over the collapse-time and hybrid-sampler literature is narrow. DA M5 makes the same argument from outside the count.
2. SC-5 (EIC W5, Domain W3; Methodology and Perspective silent): Theorem 4.1 is disconnected from the experiments. The paper says the measurements do not test it, and no trained trajectory realises its exact-landing dichotomy. DA M4 corroborates.
3. SC-10 (EIC W10, Methodology W7): the seen = unseen equality is shown under one on-atom criterion and one switch convention only.
4. SC-15 (Methodology W3, Perspective W5): known CIFAR-10 test-train near-duplicates are not removed from the unseen reference.

**Single-reviewer findings** are listed in the inventory (SC-1, SC-3, SC-6, SC-12–SC-14, SC-16–SC-32). Each was evaluated against its named dimension and anchored evidence, not against a confidence weight; their obligation classes are set in the roadmap.

**Devil's Advocate MAJOR findings (outside the consensus count)**: M1 (hand-over confound in exact→net landing) corroborates SC-17; M2 ("chosen early" is the exact-posterior argmax) corroborates SC-9 and SC-4; M3 (selective reporting of the control) corroborates SC-11; M4 (theory decoupled from experiments) corroborates SC-5; M5 (added value over MIA-style tests not shown) corroborates SC-3 and SC-27. The DA's CRITICAL table is empty.

### Points of Disagreement

**Disagreement 1 (SC-4): How serious is the title/abstract over-promise?**
- **EIC view (W4, Minor)**: the title frames a general "when" answer and headlines a pattern the body shows to be non-specific; retitle around the control.
- **Domain view (W1, Major)**: "chosen early, landed late" describes exactly the behaviour the control shows to be unrelated to memorisation, while the copying models land early. Readers will take it as a mechanistic claim about memorisation that the paper refutes.
- **Disagreement type**: Severity disagreement (remedies compatible: both ask for a retitle and reframe).
- **Editor's Resolution**: must_fix (R4). Both severities are transported unchanged.
- **Resolution Rationale**: Evidence first. The abstract itself states the public model's pattern is "those of a denoiser started near any image" (line 13), while the title attributes the pattern to copying, so the mismatch bears on what the paper claims, not on style. Expertise first: what the slogan means for memorisation dynamics is a domain question. DA M2 independently reaches the same reading.

**Disagreement 2 (SC-7): The training-recipe confound — new experiment or disclosure?**
- **EIC view (W7, Major)**: the public-model null cannot be attributed to N, training length or augmentation; train one 50000-image model with the subset recipe (or the reverse).
- **Methodology view (W6, Minor)**: Sections 5.2 and 6 already state the confound. The defect is that the abstract juxtaposes memorising and public models without it; add one clause and do not use the undertrained 1000-image model as evidence.
- **Disagreement type**: Severity and direction (remedy) disagreement.
- **Editor's Resolution**: must_fix (R6) on disclosure and claim scoping: the abstract must name the recipe difference, and every memorising-versus-public contrast must be scoped to "differs between the models we trained". The recipe-matched training run is recommended, not required, for this round.
- **Resolution Rationale**: Expertise first. Design confounds belong to the Methodology seat, and EIC W7 itself defers the design judgement to it (confidence note). Evidence: §6 line 283 already states the confound, so the unaddressed part is the abstract-level attribution, which Methodology W6 targets. EIC's significance concern stays visible: if the authors keep a significance claim that depends on attributing the public-model null to N, the new run becomes necessary.

**Disagreement 3 (SC-8): Inferential status of "the public model behaves the same"**
- **Methodology view (W1, Major)**: this is the central empirical claim. Without a paired interval and a pre-justified equivalence margin, absence of a detected difference is not evidence of sameness. The data are compatible with seen-specific effects of a few points.
- **EIC view (W8, Minor)** and **Domain view (W8, Minor)**: Table 3 needs intervals; a few-point difference cannot be excluded with 500 samples. Both explicitly leave statistical adequacy to the Methodology seat.
- **Disagreement type**: Severity disagreement.
- **Editor's Resolution**: must_fix (R7) and listed as a blocking issue.
- **Resolution Rationale**: Expertise first. The question is one of statistical inference, which belongs to the Methodology seat, and both other seats defer to it on that point. Evidence first: the abstract states sameness (lines 9-10) and the checklist concedes point-only reporting (line 1556).

**Disagreement 4 (SC-9): The "early choice" readout reduces to the state's nearest image**
- **EIC (W9, Minor)** and **Methodology (W9, Minor)**: the paper already says the swap adds little to the state itself; report the state-argmax readout alongside =L and say so up front.
- **Domain view (W2, Major parent)**: this fact is part of why the public-model result is a confirmation rather than a discovery; state it in the main text.
- **Disagreement type**: Severity disagreement (compatible remedies).
- **Editor's Resolution**: should_fix (S2) for the reporting change. The Major-level consequence Domain draws from it is carried by R2 (SC-2) and R4 (SC-4), both must_fix.
- **Resolution Rationale**: Evidence: §5.2 line 219 already concedes the point in the main text, so the residual defect is placement and framing. The decision-bearing part (what the title and contribution claim about "choice") is resolved under R4 and R2, so it is not counted twice.

**Disagreement 5 (SC-11): Failed pre-stated readings**
- **EIC view (W11, Minor)**: the failure is disclosed; keep the disclosure and frame the landing comparison as exploratory.
- **Methodology view (W4, Major)**: the main text says the pre-stated readings "concerned =L only" but not that they failed; the s = 5 and landing contrasts that drive the narrative were not pre-stated, and Table 3 does not mark exploratory columns.
- **Disagreement type**: Severity disagreement, with a factual element (does the main text disclose the failure?).
- **Editor's Resolution**: must_fix (R8).
- **Resolution Rationale**: Evidence first. Section 6 lines 296-297 state that the readings "concerned =L only" and that landing "was not stated in advance", but the statement that neither reading held appears only in Appendix F line 1311. Methodology's reading of the main text is the accurate one. DA M3 independently raises the same point.

---

## Decision Rationale

The decision is mechanical under the v2 sprint contract and was not chosen by the editor. All four mandatory dimensions (D1 methodology rigour, D2 domain accuracy, D3 argumentative coherence, D6 venue fit and contribution) were scored `warn` by every assessed eligible seat, so F3 ("two or more mandatory dimensions score 'warn' or worse", majority) fires and sets Major Revision. F5 also fires, but at lower severity. No seat scored `block`, no fatal block was declared, and the DA's CRITICAL table is empty, so neither Reject (F1) nor the block route (F2) is available. The decision is not softened.

The qualitative picture agrees with the mechanics. All four scoring seats independently recommend Major Revision. The panel credits a genuine and transferable contribution: the seen/unseen exact-field control, the 2000-image model's training-specific landing without full memorisation (EIC S3, Domain S3, Perspective S3), unusual candour about scope, and arithmetic that the Methodology seat found consistent in every receipt (AR1–AR6). The weaknesses that keep the paper from Minor Revision are about what the numbers license, not about errors in them:
- the public-model sameness claim lacks an interval or margin (R7);
- the control's seen arm and replication level do not carry the variance the claims need (R9, R10);
- exploratory contrasts drive the main text (R8);
- the title, the theorem and the audit message promise more than the evidence supports (R4, R5, R12, R13);
- the delta over prior work is narrow and its consequence for prior work is not shown (R2, R3, R11).

Most repairs are re-analyses of stored outputs or textual rescoping, so nothing found here is fatal. Reject was not available on the panel's scores. Minor Revision would leave the central inferential claim and the venue-cycle question (R1) unresolved, so the revised manuscript must be re-reviewed. Because the venue criteria were not bound, this decision makes no claim about formal NeurIPS acceptance criteria.

---

## Part 2: Revision Roadmap

Machine-artifact note: no bound block manifest was supplied for this run, so exact `proposed_targets[]` block IDs cannot be emitted. Targets below are manuscript locators only, and the closed `revision-roadmap/1.0` JSON core is not emitted in this file. The author-triage sidecar is built later by `scripts/revision_roadmap.py`. Rows are in immutable source order (first source reference in seat order EIC, Methodology, Domain, Perspective, then by finding number). Obligation class is an editorial gate, not a work rank.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Resolve the venue/cycle timeline and re-audit prior versus concurrent work | SC-1 | major | text: References line 379 "13419v3. Version 3, revised 8 October 2026." | 4 — venue-process knowledge | EIC W1 | must_fix | section: §2 and Appendix A.2 related work; style footer | editorial_conformance_unmet → manuscript |
| R2 | Make the control the primary contribution; present the public-model equality as the expected outcome under non-memorisation; move the emphasis to the subset and 2000-image models | SC-2 | major | text: §2 line 87 "already describe an early decision and a late one, using training images only" | 4 (EIC); 4 (Domain) | EIC W2; Domain W2 (DA M5) | must_fix | section: §1 contributions, §2, §5.2 | claim_scope_unsupported → claim: contribution list |
| R3 | Show the control's bite on prior work (re-run one prior protocol with an unseen reference), or remove claims that prior readings are corrected | SC-3 | major | text: Appendix A.2 line 590 "so this is not a like-for-like comparison" | 3 — may be unaware of follow-ups | EIC W3 (DA M5) | must_fix | new_data: one prior swap/model-exchange protocol with unseen reference | evidence_gap_remains → claim: transferable lesson in §7 |
| R4 | Retitle and reframe the abstract around the control and its result; state dataset and model scope | SC-4 | major (Domain W1) / minor (EIC W4) | text: Abstract line 13 "and late landing are those of a denoiser started near any image." | 4 (Domain); 4 (EIC) | Domain W1; EIC W4 (DA M2) | must_fix | sentence: title and Abstract lines 1-15 | claim_scope_unsupported → claim: title |
| R5 | Connect Theorem 4.1 to the data (finite-horizon bound on endpoint distance tied to the d1/d2 criterion, or a falsifiable prediction), or move it to the appendix; rephrase §4 l.169-170 as a statement about the theorem | SC-5 | major | text: §6 line 286 "are compatible with the theorem but are not evidence for it." | 4 (EIC); 4 (Domain) | EIC W5; Domain W3 (DA M4) | must_fix | section: §4 and §6 | claim_scope_unsupported → section: §4 |
| R6 | Name the training-recipe difference in the abstract and scope every memorising-versus-public contrast to the models trained; do not use the undertrained 1000-image model as evidence for non-memorising models (recipe-matched run recommended) | SC-7 | major (EIC W7) / minor (Methodology W6) | text: §6 line 283 "between them is therefore not a contrast in training-set size alone" | 3 (EIC); 4 (Methodology) | EIC W7; Methodology W6 | must_fix | sentence: Abstract lines 8-9; §5.2 line 245 | claim_scope_unsupported → claim: abstract contrast |
| R7 | Report paired seen-minus-unseen differences for =L at every s and for the half-landing level, with paired bootstrap intervals over latents and a pre-justified equivalence margin; put them in Table 3 | SC-8 | major (Methodology W1) / minor (EIC W8, Domain W8) | text: Abstract, lines 9-10, "The public model behaves the same on both sets" | 5 (Methodology); 3 (EIC); 3 (Domain) | Methodology W1; EIC W8; Domain W8 | must_fix | re_analysis: stored per-sample outputs, Table 3 | evidence_gap_remains → table: Table 3 |
| R8 | State in the main text, next to Table 3, that the pre-stated readings at s = 1 and 0.5 did not hold; mark the s = 5 and landing contrasts as exploratory | SC-11 | major (Methodology W4) / minor (EIC W11) | text: Appendix F line 1311 "Neither stated reading holds as written." | 5 (Methodology); 4 (EIC) | Methodology W4; EIC W11 (DA M3) | must_fix | sentence: §5.2 Table 3 caption and §6 lines 296-297 | reporting_requirement_unmet → table: Table 3 |
| R9 | Quantify reference-subsample variance for the public model's seen arm (five disjoint 1000-per-class folds) and label every public-model number with its reference density | SC-14 | major | text: Section 5.2, lines 211-212, "and for the public model the 10000 test images, against 1000 of its training images" | 4 — design of matched controls | Methodology W2 | must_fix | re_analysis: public-model swaps on five disjoint seen folds | evidence_gap_remains → claim: public-model sameness |
| R10 | Report per-run values and between-run spread, separate subset seeds from training seeds, and phrase the scaling claim as an observation on these runs | SC-16 | major | text: Appendix E, lines 1132-1133, "50 images per class with subset and training seed 0 (the first 500-image model) and seed 1 (the second)" | 4 — levels of replication | Methodology W5 | must_fix | re_analysis: per-run tables; optional new_data: one more 2000-image run | claim_scope_unsupported → claim: §5.2 "grows with memorisation" |
| R11 | Discuss disjoint-training-set and reproducibility evidence (Kadkhodaie et al. 2024 disjoint subsets; Zhang et al. 2024) in connection with the control | SC-20 | major | text: §2 l. 90 "What we add is the combination" | 4 — memorisation–generalisation literature | Domain W2 | must_fix | section: §2 and Appendix A.2 | evidence_gap_remains → section: §2 |
| R12 | Say that held-out comparison is standard in membership inference; state what the exact-field swap adds (the noise level where training-set specificity appears); present the nearest-image recommendation as a hypothesis or compare it with one standard detector | SC-27 | major | text: Broader impact statement, l.474 "audits should compare" | 4 — membership inference and extraction auditing | Perspective W1 (DA M5) | must_fix | section: Broader impact statement and §1 | claim_scope_unsupported → claim: audit recommendation |
| R13 | Restrict privacy-facing sentences to near-exact pixel copies; optionally rerun =L and landing under one feature-space similarity for the public and 2000-image models | SC-28 | major | text: Appendix E, l.1287 "Top-2 and non-pixel versions of =L cannot be computed from the stored" | 3 — adjacent expertise, analysis not rerun | Perspective W2 | must_fix | sentence: Broader impact statement; §5.2 reading | claim_scope_unsupported → claim: public-model "behaves the same" |

### Required Item Details

**R1: Venue and cycle timeline**
- **Problem**: The reference list cites arXiv versions from June to November 2026 and a version revised 8 October 2026 under a NeurIPS 2026 submission footer, which a NeurIPS 2026 main-track submission could not contain.
- **Source**: EIC W1 ("The venue and cycle as configured are not attainable").
- **Requirement**: Confirm the actual target venue and cycle, update the style footer, and re-audit which 2026 works (Dodson et al., Kaiser and Kollmann, Liu et al. 2026, Sesmat et al.) are prior work that must be fully engaged.
- **Acceptance criteria**: The response letter names the venue and cycle, the footer matches it, and each 2026 reference is explicitly classed as prior or concurrent work with the related-work text adjusted accordingly.

**R2: Narrow delta; public-model result as expected outcome**
- **Problem**: The paper concedes that the temporal picture is known; its addition is the control, which returns "no difference" on the public model, an outcome predicted by posterior geometry and non-memorisation.
- **Source**: EIC W2; Domain W2; DA M5 (outside count).
- **Requirement**: Make the control the stated primary contribution, present the public-model equality as the expected outcome under non-memorisation, and lead with the subset and 2000-image results where the control is informative.
- **Acceptance criteria**: The contribution list and §5.2 present the public-model equality as an expected confirmation and identify the subset/2000-image contrasts as the informative results.

**R3: Bite on prior work**
- **Problem**: The transferable lesson implies that published swap-based readings conflate generic behaviour with memorisation, but no prior protocol is re-run with the control; the only comparison is an axis alignment the paper calls not like-for-like.
- **Source**: EIC W3; DA M5 (outside count).
- **Requirement**: Re-run at least one prior protocol (for example Bertrand et al.'s τ sweep or Dodson et al.'s model exchange) with an unseen-reference control and report what changes, or remove any claim that the control corrects a published conclusion.
- **Acceptance criteria**: Either a reported re-run with seen and unseen references on a prior protocol, or text in §2 and §7 that claims no correction of prior results.

**R4: Title and abstract framing**
- **Problem**: The title's "chosen early, landed late" labels behaviour that the paper's own control shows is generic on the public model, while the copying models land early.
- **Source**: Domain W1 (Major); EIC W4 (Minor); DA M2 (outside count). Arbitrated in Disagreement 1.
- **Requirement**: Retitle and reframe around the control and its result, and state the dataset/model scope (class-conditional EDM, CIFAR-10) in the abstract.
- **Acceptance criteria**: The title no longer presents early choice and late landing as the mechanism of copying, and the abstract names the dataset and model scope.

**R5: Role of Theorem 4.1**
- **Problem**: The theorem takes a main-text section and is one of three contributions, but the paper says the measurements do not test it, its exact-landing dichotomy is not realised by trained trajectories, and §4 draws an empirical-sounding conclusion from it.
- **Source**: EIC W5; Domain W3; DA M4 (outside count).
- **Requirement**: Either derive a finite-horizon bound or a falsifiable prediction connected to the d1/d2 criterion and test it, or move the theorem to the appendix. In either case, rephrase §4 l.169-170 as a statement about the theorem, not about trained models.
- **Acceptance criteria**: The main text either contains a tested prediction derived from the theory or no longer lists the theorem as a main-text contribution, and l.169-170 no longer asserts an empirical conclusion.

**R6: Training-recipe confound**
- **Problem**: Memorising subset models (10 Mimg, no augmentation) and the public model (200 Mimg, augmentation) differ in recipe, but the abstract presents the contrast without this, inviting attribution to memorisation or N.
- **Source**: EIC W7 (Major); Methodology W6 (Minor). Arbitrated in Disagreement 2.
- **Requirement**: Add the recipe difference to the abstract, scope the contrast claims (including §5.2 line 245) to the models trained, and stop using the undertrained 1000-image model as evidence about non-memorising models. A recipe-matched training run is recommended. It becomes necessary if any claim continues to attribute the public-model null to training-set size.
- **Acceptance criteria**: The abstract names the recipe difference, and no sentence attributes the memorising-versus-public contrast to N or memorisation alone without a recipe-matched comparison.

**R7: Inferential status of the sameness claim**
- **Problem**: "The public model behaves the same on both sets" rests on point estimates; Table 3 has no intervals and no paired differences, and a few-point seen-specific effect cannot be excluded.
- **Source**: Methodology W1 (Major); EIC W8 (Minor); Domain W8 (Minor). Arbitrated in Disagreement 3.
- **Requirement**: Report paired seen-minus-unseen differences for =L at every s and for the half-landing level with paired bootstrap intervals over latents, plus an equivalence statement at a margin justified independently of the result, in Table 3.
- **Acceptance criteria**: Table 3 shows paired differences with intervals, and the sameness wording in the abstract and §5.2 is either supported by an interval inside a stated margin or replaced by "no difference detected at resolution X".

**R8: Pre-stated readings and exploratory contrasts**
- **Problem**: The pre-stated readings (=L at s = 1 and 0.5) did not hold; the main text leads with non-pre-stated contrasts (s = 5, landing) and does not say the stated readings failed.
- **Source**: Methodology W4 (Major); EIC W11 (Minor); DA M3 (outside count). Arbitrated in Disagreement 5.
- **Requirement**: State next to Table 3 that the pre-stated readings did not hold as written, mark exploratory columns, and present the s = 1 and 0.5 results first.
- **Acceptance criteria**: The main text explicitly says the pre-stated readings did not hold, and Table 3 marks which contrasts are exploratory.

**R9: Seen-arm subsample and reference density**
- **Problem**: The public model's seen arm is one 1000-per-class subsample of 5000; changing reference density shifts =L by about 8 points, more than the seen/unseen difference being interpreted, and the main text mixes numbers from both densities.
- **Source**: Methodology W2.
- **Requirement**: Repeat the seen arm on the five disjoint 1000-per-class folds and report the spread; label every public-model number with its reference density and compare seen and unseen only at matched density.
- **Acceptance criteria**: A fold-spread for the seen arm is reported, and every public-model figure in the main text identifies its reference density (for example 0.51 vs 0.56 half-landing explained where both appear).

**R10: Level of replication**
- **Problem**: All intervals are over 500 latents of one network and reference set; between-run variation (3.8 points between the two 500-image runs) is of the order of the effects and margins discussed, and the scaling claim rests on few runs.
- **Source**: Methodology W5.
- **Requirement**: Report per-run values side by side with between-run spread where two runs exist, separate subset seeds from training seeds, and phrase the scaling claim as an observation on these runs. Adding a second 2000-image run is recommended.
- **Acceptance criteria**: Per-run values and a between-run spread are reported, and the §5.2 scaling sentence is scoped to the runs performed.

**R11: Disjoint-training-set evidence**
- **Problem**: Prior evidence that generalising diffusion models are insensitive to which training images they saw (Kadkhodaie et al. 2024 disjoint subsets; Zhang et al. 2024) is not discussed in connection with the control.
- **Source**: Domain W2.
- **Requirement**: Discuss these results where the control's public-model outcome is interpreted and in related work.
- **Acceptance criteria**: §2 or §5.2 cites and discusses the disjoint-subset and reproducibility results in relation to the public-model equality.

**R12: Audit recommendation**
- **Problem**: "Audits should compare against held-out images" is the standard member/non-member baseline, and the nearest-image recommendation is untested against established detectors yet stated prescriptively.
- **Source**: Perspective W1; DA M5 (outside count).
- **Requirement**: Acknowledge that held-out comparison is standard, state what the exact-field swap adds, and present the nearest-image recommendation as a hypothesis or compare it with at least one standard detector.
- **Acceptance criteria**: The broader-impact text names membership-inference practice as the existing baseline, states the swap's added information, and no longer prescribes an untested detector.

**R13: Scope of the privacy reading**
- **Problem**: The copy criterion is a pixel-space near-exact ratio and non-pixel variants cannot be computed from the stored outputs, so "behaves the same" does not cover partial or structural replication.
- **Source**: Perspective W2.
- **Requirement**: Restrict privacy-facing sentences to near-exact pixel copies. A rerun with one feature-space similarity on the public and 2000-image models is recommended.
- **Acceptance criteria**: Every privacy-facing sentence about the public model is scoped to near-exact pixel copies, or a feature-space rerun is reported.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Limit §6 to what the main text reports or summarise the appendix experiments; move one compact panel of Figure 8 into the main text | SC-6 | minor | text: §6 line 274 "The learned experiments (Appendix A.4) use five seeds, the synthetic" | 4 | EIC W6 | should_fix | section: §6; Figure 8 | reader_traceability_reduced → section: §6 |
| S2 | Report the state-argmax readout alongside =L in Table 3 and say in the introduction that the choice readout is largely the state's nearest image | SC-9 | minor (EIC W9, Methodology W9) / major (Domain W2) | text: §5.2 line 219 "The swap adds little to the state itself" | 3 (EIC); 4 (Methodology); 4 (Domain) | EIC W9; Methodology W9; Domain W2 (DA M2) | should_fix | re_analysis: stored outputs, Table 3 | interpretive_ambiguity_remains → table: Table 3 |
| S3 | Report seen and unseen half-landing and =L, and their paired differences, under all four on-atom criteria and both conventions | SC-10 | minor | text: §5.2 line 250 "from s = 0.148 to 1.132 across four on-atom criteria" | 3 (EIC); 5 (Methodology) | EIC W10; Methodology W7 | should_fix | re_analysis: Tables 13-14 unseen columns | evidence_gap_remains → table: Table 14 |
| S4 | Upload the anonymised companion submission for the AC and state what is and is not shared | SC-12 | minor | text: §3 lines 133-134 "we restate them because Section A.4 and Appendix B use them" | 3 | EIC W12 | should_fix | other: supplementary material | editorial_conformance_unmet → manuscript |
| S5 | Add the missing compute and answer Q8 [Yes]; make the Q16 proof cross-check wording explicit | SC-13 | minor | text: Checklist Q8 line 1588 "it does not give training wall-clock times or the compute of the synthetic and" | 4 | EIC W13 | should_fix | sentence: Checklist Q8, Q16 | editorial_conformance_unmet → section: checklist |
| S6 | Remove known test-train near-duplicates (for example ciFAIR-10) from the unseen reference and rerun the public-model control | SC-15 | minor | absence: Section 5.2 control and Appendix F unseen reference set — expected deduplication of CIFAR-10 test images against the training set, or a sensitivity check excluding near-duplicates; checked Section 5.2, Section 6, Appendix E, Appendix F, Table 3 and Table 18 captions | 4 (Methodology); 3 (Perspective) | Methodology W3; Perspective W5 | should_fix | re_analysis: public-model control | evidence_gap_remains → dataset: CIFAR-10 test reference |
| S7 | Record hand-over distance and report landing conditional on it, or run the fixed-handed-state control | SC-17 | minor | text: Section 5.2, lines 252-253, "its landing level reflects that hand-over as well as the late field; we did not record the hand-over distance" | 4 | Methodology W8 (DA M1) | should_fix | re_analysis: exact→net reruns | interpretive_ambiguity_remains → claim: "landed late" |
| S8 | Restrict the 2000-image clause of the contribution list to landing | SC-18 | minor | text: Contributions, lines 53-55, "Models that memorise settle on and land on training images from σ = 5" | 5 | Methodology W10 | should_fix | sentence: Contributions lines 53-55 | claim_scope_unsupported → claim: contribution bullet |
| S9 | Release the subset EDM checkpoints | SC-19 | minor | text: Reproducibility statement, lines 490-491, "the weights of the subset EDM models are not released with the submission" | 5 | Methodology W11 | should_fix | other: released checkpoints | method_reproducibility_unresolved → dataset: subset model weights |
| S10 | Use "nearest-reference agreement" for non-memorising models; reserve "choice" for on-atom endpoints | SC-21 | minor | text: §5.2 l. 223 "almost equidistant from its two nearest training images" | 4 | Domain W4 | should_fix | sentence: Figure 1(b) caption, §5.2 | interpretive_ambiguity_remains → figure: Figure 1(b) |
| S11 | Rephrase the parameterisation-null attribution (consistency of any denoiser at bounded distance, not c_skip alone) | SC-22 | minor | text: App. A.6 l. 754 "therefore set by the parameterisation and says nothing about the sample" | 4 | Domain W5 | should_fix | sentence: Appendix A.6 | interpretive_ambiguity_remains → section: Appendix A.6 |
| S12 | State that class conditioning reduces to the per-class unconditional field; consider moving Props 3.1-3.2 and Thm 3.3 to the appendix | SC-23 | minor | text: §5.1 l. 182 "The class label is not identifying, so Theorem A.1(a) does not apply" | 4 | Domain W6 | consider | section: §3 | reader_traceability_reduced → section: §3 |
| S13 | State the main-text theorem in EDM coordinates or give the coordinate change once in §4 | SC-24 | minor | text: §6 l. 272 "On EDM models we measure the quantities of Proposition C.1 in EDM" | 4 | Domain W7 | should_fix | sentence: §4 | reader_traceability_reduced → section: §4 |
| S14 | Scope "does not depend on the training set" to these readouts, state the comparison's resolution, and reconcile with membership-inference results | SC-25 | minor | text: §5.2 l. 212 "A readout that is the same for both sets does not depend on the training set." | 3 | Domain W8 | should_fix | sentence: §5.2 line 212 | claim_scope_unsupported → claim: §5.2 line 212 |
| S15 | Add phase-transition and Gaussian-score accounts (Sclocchi et al. 2025; Wang and Vastola 2024) to §2 and Appendix A.2 | SC-26 | minor | absence: §2 and Appendix A.2 — expected discussion of phase-transition and Gaussian-score accounts of when sample features are fixed; checked §1, §2, Appendix A.2, Appendix E, reference list | 4 | Domain W9 | should_fix | section: §2, Appendix A.2 | evidence_gap_remains → section: Appendix A.2 |
| S16 | Scope the broader-impact audit implications to this setting; name guidance, duplication and latent models as untested | SC-29 | minor | text: §5.2, l.253 "All swaps use one dataset, one deterministic sampler and the 18-step schedule" | 4 | Perspective W3 | should_fix | sentence: Broader impact statement | claim_scope_unsupported → claim: audit implications |
| S17 | State the threat model and either soften the dual-use claim or add a per-sample TPR-at-low-FPR evaluation on the 2000-image model | SC-30 | minor | text: Broader impact statement, l.478 "it adds little to existing membership-inference attacks, which need no exact field" | 4 | Perspective W4 | should_fix | sentence: Broader impact statement; optional re_analysis | claim_scope_unsupported → claim: dual-use statement |
| S18 | Say who can run the exact-field audit and whether a k-nearest-neighbour approximation preserves the control | SC-31 | minor | text: §1, l.65 "which only a party holding the training set can evaluate" | 4 | Perspective W6 | consider | sentence: §1 or Broader impact | interpretive_ambiguity_remains → claim: audit feasibility |
| S19 | Align checklist item 10's justification with the broader-impact statement | SC-32 | minor | text: NeurIPS checklist item 10, l.1617 "that the relative error suits audits rather than deployment" | 5 | Perspective W7 | should_fix | sentence: Checklist item 10 | editorial_conformance_unmet → section: checklist |

### Source-Traceability Checklist

Kept in immutable source order. No work order is implied. The author records `will_address`, `wont_address` or `not_on_point` later in the separate author-adjudication checkpoint.

- [ ] R1 — obligation `must_fix`: confirm venue/cycle, fix footer, re-class 2026 references as prior or concurrent
- [ ] R2 — obligation `must_fix`: make the control the primary contribution; public-model equality as expected outcome
- [ ] R3 — obligation `must_fix`: re-run one prior protocol with an unseen reference, or drop claims of correcting prior work
- [ ] R4 — obligation `must_fix`: retitle and reframe the abstract; state dataset/model scope
- [ ] R5 — obligation `must_fix`: connect Theorem 4.1 to the data or move it to the appendix; rephrase §4 l.169-170
- [ ] S1 — obligation `should_fix`: make §6 self-contained; move one Figure 8 panel into the main text
- [ ] R6 — obligation `must_fix`: name the recipe confound in the abstract and scope contrasts
- [ ] R7 — obligation `must_fix`: paired differences, intervals and an equivalence margin in Table 3
- [ ] S2 — obligation `should_fix`: report the state-argmax readout next to =L
- [ ] S3 — obligation `should_fix`: seen/unseen contrast under all criteria and conventions
- [ ] R8 — obligation `must_fix`: disclose failed pre-stated readings in the main text; mark exploratory contrasts
- [ ] S4 — obligation `should_fix`: supply the anonymised companion to the AC
- [ ] S5 — obligation `should_fix`: fix checklist Q8/Q16 answers
- [ ] R9 — obligation `must_fix`: seen-arm fold spread and density labels
- [ ] S6 — obligation `should_fix`: deduplicate the unseen reference and rerun
- [ ] R10 — obligation `must_fix`: per-run values, between-run spread, scoped scaling claim
- [ ] S7 — obligation `should_fix`: hand-over distance analysis or fixed-handed-state control
- [ ] S8 — obligation `should_fix`: restrict the 2000-image contribution clause to landing
- [ ] S9 — obligation `should_fix`: release subset checkpoints
- [ ] R11 — obligation `must_fix`: discuss disjoint-training-set and reproducibility evidence
- [ ] S10 — obligation `should_fix`: "choice" terminology
- [ ] S11 — obligation `should_fix`: parameterisation-null wording
- [ ] S12 — obligation `consider`: Section 3 setting and placement
- [ ] S13 — obligation `should_fix`: theorem coordinates
- [ ] S14 — obligation `should_fix`: scope "does not depend on the training set"
- [ ] S15 — obligation `should_fix`: add phase-transition and Gaussian-score related work
- [ ] R12 — obligation `must_fix`: rescope the audit recommendation against standard MI practice
- [ ] R13 — obligation `must_fix`: scope privacy claims to near-exact pixel copies
- [ ] S16 — obligation `should_fix`: broader-impact setting limits
- [ ] S17 — obligation `should_fix`: threat model and dual-use claim
- [ ] S18 — obligation `consider`: audit feasibility
- [ ] S19 — obligation `should_fix`: checklist item 10

## Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED
- No deadline, duration or work estimate is inferred.

## Response Letter Instructions

Please respond item by item using the format in `templates/revision_response_template.md`. The response must include:
1. A response and revision description for each Required Revision (R1–R13).
2. A response for each Suggested Revision (S1–S19), stating whether it was adopted or why not.
3. Change markup in the revised manuscript (colour or tracked changes).
4. A cross-reference table of new page, line or paragraph locations.

Seat questions to answer in the response (from the seat reports, unchanged): EIC Q1–Q4, Methodology Q1–Q4, Domain Q1–Q4, Perspective Q1–Q4.

## Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review. The panel sees a real and transferable contribution in the seen/unseen control and the 2000-image result. Most of the required work is re-analysis of stored outputs and rescoping of claims, together with the venue-cycle question in R1.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: The control yields a clear, portable lesson, but at main-track level the delta is narrow (null on the public model). The theory is disconnected, the title over-promises, and the citation timeline is inconsistent with NeurIPS 2026.

### Reviewer 1 (Methodology) Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: The control targets the right counterfactual and all six arithmetic receipts are consistent. However, sameness is asserted without a paired interval or margin, the seen arm's density and subsample variance and the level of replication are unaddressed, and the failed pre-stated readings are not disclosed in the main text.

### Reviewer 2 (Domain) Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: Prior work is represented faithfully and the proofs checked are correct. The title labels generic behaviour, the public-model result is largely predicted by geometry and by undiscussed disjoint-training-set evidence, and Theorem 4.1's dichotomy is not realised by trained networks.

### Reviewer 3 (Perspective) Summary
- Recommendation: Major Revision (perspective remit) | Confidence: 4
- Key Point: The control and the 2000-image result matter for auditors. The audit recommendation, however, restates the standard membership-inference baseline, and the privacy reading is limited to near-exact pixel copies in a setting far from deployed models.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key Challenge: No CRITICAL challenge (the CRITICAL table is empty). The strongest MAJOR challenge is that both public-model clocks are fixed by the exact field and the on-atom threshold rather than by the network, so "no difference" was predictable (M1, M2). Selective reporting (M3), the decoupled theory (M4) and the unshown added value over MIA (M5) are mapped to R8, R5, R3 and R12.

### Full reviewer reports

The complete Phase 1 and Phase 2 reports are in the panel directory and are not reproduced here: `eic.phase2.md`, `methodology.phase2.md`, `domain.phase2.md`, `perspective.phase2.md`, `da.phase2.md` (with the matching `.phase1.md` files). The archived first Methodology attempt is excluded from synthesis.


## Dispatcher note: seat rerun

The methodology seat (R1) was run twice. Attempt 1 passed Phase 1 but its Phase 2 failed the conformance lint (ANCHOR-INVALID: unbalanced locator delimiters from a quoted half-open interval). It is archived unchanged in failed_attempts/ and excluded from synthesis. Attempt 2 ran in a new subagent context that wrote and linted a fresh Phase 1 before opening the manuscript; it was told the format constraint only, and was instructed not to open failed_attempts/ (instruction-level, not runtime-enforced). The protocol (sections 5/6) allows a Phase 2 retry only for multi-dissent; a full-seat rerun is outside that allowance, so this panel should be read as a dispatcher deviation, disclosed here, rather than a protocol-conformant round.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Zhang, H. et al. (2024) "The Emergence of Reproducibility and Consistency in Diffusion Models" arXiv:2310.05264 | Found in an index |
| R2 | 2 | Sclocchi, A. et al. (2025) "A phase transition in diffusion models reveals the hierarchical nature of data" doi:10.1073/pnas.2408799121 arXiv:2402.16991 | Found in an index |
| R2 | 3 | Wang, B. et al. (2024) "The Unreasonable Effectiveness of Gaussian Score Approximation for Diffusion Models and its Applications" arXiv:2412.09726 | Found in an index |
| R2 | 4 | Kadkhodaie, Z. et al. (2024) "Generalization in diffusion models arises from geometry-adaptive harmonic representations" | Found in an index |
| R2 | 5 | Carlini, N. et al. (2023) "Extracting training data from diffusion models" arXiv:2301.13188 | Found in an index |
| R2 | 6 | Duan, J. et al. (2023) "Are diffusion models vulnerable to membership inference attacks?" | Found in an index |
| R2 | 7 | Biroli, G. et al. (2024) "Dynamical regimes of diffusion models" doi:10.1038/s41467-024-54281-3 arXiv:2402.18491 | Found in an index |
| R2 | 8 | Khalil, H. K. (2002) "Nonlinear Systems" | Found in an index |
| R3 | 1 | Carlini, N. et al. (2022) "Membership Inference Attacks From First Principles" arXiv:2112.03570 | Found in an index |
| R3 | 2 | Jagielski, M. et al. (2020) "Auditing Differentially Private Machine Learning: How Private is Private SGD?" arXiv:2006.07709 | Found in an index |
| R3 | 3 | Barz, B. et al. (2020) "Do We Train on Test Data? Purging CIFAR of Near-Duplicates" doi:10.3390/jimaging6060041 arXiv:1902.00423 | Found in an index |
| R3 | 4 | Somepalli, G. et al. (2023) "Understanding and Mitigating Copying in Diffusion Models" | Found in an index |
| R3 | 5 | Carlini, N. et al. (2023) "Extracting Training Data from Diffusion Models" arXiv:2301.13188 | Found in an index |
| R3 | 6 | Somepalli, G. et al. (2023) "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models" arXiv:2212.03860 | Found in an index |
| R3 | 7 | Webster, R. (2023) "A Reproducible Extraction of Training Images from Diffusion Models" | Found in an index |
| R3 | 8 | Das, D. et al. (2024) "Blind Baselines Beat Membership Inference Attacks for Foundation Models" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.


## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 45 of 45 findings from 5 reviewers: it marked 1 as contradicted, and 1 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Journal-Fit Reviewer · W6: The main text is not self-contained
  > “How far the endpoint can end from its example (Theorem A.1) is in Appendix A.3” (Section 4, line 142)

The judge also marked Reviewer 3 · W1 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

Dispatcher note: the judge ran as a separate subagent of the session model, instructed to read only checks/claims/prompt.md and write only checks/claims/reply.md; its tool access was restricted by instruction, not by the runtime.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 723: ICML (the initials before its parentheses do not spell it)
- Body, line 1709: ZT (the initials before its parentheses do not spell it)
- Body, line 1710: YT (the initials before its parentheses do not spell it)
- Body, line 1756: LawU (the initials before its parentheses do not spell it)
- Body, line 1760: LawYT (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 17 | Not defined | CIFAR | 36 |
| Body | 17 | Not defined | EDM | 44 |
| Body | 127 | Not defined | AUC | 28 |
| Body | 529 | Not defined | EXP | 21 |
| Body | 597 | Not defined | RL | 1 |
| Body | 628 | Not defined | USENIX | 1 |
| Body | 631 | Not defined | ODE | 3 |
| Body | 657 | Not defined | CVF | 3 |
| Body | 657 | Not defined | IEEE | 5 |
| Body | 663 | Defined again | ICLR | 6 |
| Body | 678 | Defined again | ICLR | 6 |
| Body | 701 | Defined again | ICLR | 6 |
| Body | 706 | Defined again | CVPR | 3 |
| Body | 707 | Not defined | PDE | 1 |
| Body | 715 | Defined again | ICLR | 6 |
| Body | 744 | Defined again | CVPR | 3 |
| Body | 757 | Defined again | ICLR | 6 |
| Body | 774 | Not defined | MNIST | 7 |
| Body | 776 | Not defined | AI | 3 |
| Body | 1004 | Not defined | DDPM | 4 |
| Body | 1060 | Not defined | FFHQ | 1 |
| Body | 1067 | Not defined | FID | 2 |
| Body | 1079 | Not defined | SDE | 1 |
| Body | 1207 | Not defined | MLP | 4 |
| Body | 1207 | Not defined | RK4 | 4 |
| Body | 1704 | Not defined | BT | 7 |
| Body | 1719 | Not defined | RT | 3 |
| Body | 1736 | Not defined | kZT | 1 |
| Body | 1756 | Not defined | EV | 1 |
| Body | 1760 | Not defined | EYT | 1 |
| Body | 1871 | Not defined | LR | 1 |
| Body | 1981 | Not defined | BR | 3 |
| Body | 2007 | Not defined | DK | 1 |
| Body | 2142 | Not defined | VP | 1 |
| Body | 2144 | Not defined | EMA | 1 |
| Body | 2162 | Not defined | GPU | 4 |
| Body | 2162 | Not defined | NVIDIA | 2 |
| Body | 2166 | Not defined | CPU | 2 |
| Body | 2706 | Not defined | SiLU | 1 |
| Body | 2779 | Not defined | SGD | 3 |
| Body | 3146 | Not defined | OK | 1 |
| Body | 3218 | Not defined | ML | 1 |
| Body | 3243 | Not defined | BY | 2 |
| Body | 3243 | Not defined | CC | 2 |
| Body | 3243 | Not defined | NC | 1 |
| Body | 3243 | Not defined | SA | 1 |
| Body | 3270 | Not defined | README | 1 |
| Body | 3298 | Defined again | IRB | 4 |
| Body | 3314 | Not defined | LLM | 5 |
