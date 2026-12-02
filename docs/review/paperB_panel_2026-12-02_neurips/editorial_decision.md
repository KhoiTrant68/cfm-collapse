# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the exact target fields to the completed panel's `execution_topology_sha256`. Every seat card also reports `NOT_CALIBRATED`.

## Manuscript Information

- **Title**: Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images
- **Manuscript ID**: paper B (panel `paperB-2026-12-02-neurips`)
- **Target venue**: NeurIPS 2026, main track, full research paper (author-confirmed)
- **Submission Date**: NOT PROVIDED
- **Decision Date**: 2026-12-02
- **Review Round**: Round 1 (simulated pre-submission review)
- **Criteria binding**: `criteria_binding_unavailable`. No criteria manifest or Target Criteria Brief was resolved. The panel reviewed against the venue's general standards (soundness, presentation, significance, originality, reproducibility, 9-page main text), and this letter makes **no claim of conformance with formal NeurIPS criteria**. All five seat cards disclose the same unbound state.

## Review Panel Provenance (#540/#740)

**Provenance artifact failure (flagged).** No replay-valid `review-panel-provenance/1.0` artifact exists for this panel. The builder and replay validator `scripts/review_panel_provenance.py` could not be used: it pins `CONTRACT_SHA256 = e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`, which matches no shipped file, while the contract actually used (`contract.json`, byte-identical to the plugin's `shared/contracts/reviewer/full.json`) has SHA-256 `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2`. The hash was not altered to force a build. Consequently:

- **Typed artifact**: absent (not built)
- **Artifact SHA-256**: none
- **Panel ID**: `paperB-2026-12-02-neurips` (from the dispatcher's input file, not from a validated artifact)
- **Normalized manifest SHA-256**: none
- **Execution topology SHA-256**: none
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

**Validated carrier state (closed invalid branch, reason `absent`).** Because no artifact passed replay, the carrier-level value of every axis is `unknown`:

| Provenance axis | Validated carrier status |
|---|---|
| Role-separated | unknown |
| Within-panel invocation-context separation | unknown |
| Blind to peer outputs | unknown |
| Model-family distinct | unknown |
| Provider distinct | unknown |
| Human-reviewer distinct | unknown |

**Dispatcher-recorded observations (from `provenance_input.json`; NOT replay-validated).** The dispatcher recorded the following per-seat observations. The axis values below are read from that input using the protocol's axis definitions; they have not been checked by the validator and carry no verified status.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-afe82e77af2123ed8 | false | claude | anthropic | null |
| R1 | methodology | model | subagent-a04b6e9f3e04ccd05 | false | claude | anthropic | null |
| R2 | domain | model | subagent-aaa039fd9e6b655e8 | false | claude | anthropic | null |
| R3 | perspective | model | subagent-af1232978086d8eec | false | claude | anthropic | null |
| DA | da | model | subagent-a59266e6ef591c24c | false | claude | anthropic | null |

| Provenance axis | Status read from the unvalidated input |
|---|---|
| Role-separated | true (five recorded, unique role IDs) |
| Within-panel invocation-context separation | true (five recorded, unique context IDs; each seat ran Phase 1 and Phase 2 in its own single context) |
| Blind to peer outputs | true (every seat records `peer_outputs_visible: false`) |
| Model-family distinct | false (all five seats recorded as `claude`) |
| Provider distinct | false (all five seats recorded as `anthropic`) |
| Human-reviewer distinct | false (all seats `actor_type: model`, no human reviewer ID) |

- **Binary independence claim**: Not computed. Role separation proves only `role_separated`; the panel is not described as independent.
- **Correlated-error disclosure (same model family, from the recorded observations)**: All model-executed review seats used one model family; role separation does not remove correlated-error risk.
- **Correlated-error disclosure (validated carrier state)**: Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out.
- No human reviewer sat on this panel. Agreement between seats below (for example the CONSENSUS-3 findings) is agreement among five same-family model executions and should not be read as independent confirmation.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images" for NeurIPS 2026 (main track). The manuscript was reviewed through five role-separated review seats: a Journal-Fit Reviewer (Area Chair role), a methodology reviewer (R1), a domain reviewer (R2), a cross-disciplinary dynamical-systems reviewer (R3) and a Devil's Advocate (DA). Their execution provenance is reported above and is not reduced to a binary independence claim.

### Decision: Major Revision

At this venue a Major Revision corresponds to a paper that is not ready for acceptance in its current form; the Journal-Fit Reviewer describes the current version as borderline-to-weak-reject at NeurIPS. Revisions must be substantial and the revised manuscript would need another full review.

### Mechanical decision record (sprint contract `reviewer/reviewer_full/v2`)

Role-scoped scoring matrix (assessed eligible seats only; ineligible `not_assessed` values excluded):

| Dimension | Priority | Eligible seats and scores | Verdict (worst assessed) |
|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology = block (repairable) | block |
| D2 domain_accuracy | mandatory | domain = warn | warn |
| D3 argumentative_coherence | mandatory | da = block (repairable); methodology = warn | block |
| D4 cross_disciplinary_relevance | high | perspective = warn | warn |
| D5 writing_and_structure | normal | eic = warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic = block (repairable) | block |

Failure conditions:

| Condition | Severity | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1 any mandatory dimension has a fatal block | 95 | any | all blocks are `repairable` | no |
| F2 any mandatory dimension scores 'block' | 90 | any | D1, D3, D6 each have at least one block | yes |
| F3 two or more mandatory dimensions score 'warn' or worse | 70 | majority | D1 (n=1, owner block), D2 (n=1, owner warn), D3 (n=2, both warn or worse), D6 (n=1, owner block) | yes |
| F4 any high-priority dimension scores 'block' | 60 | any | D4 is warn | no |
| F5 any dimension scores 'warn' or worse | 40 | any | all six dimensions | yes |
| F0 every dimension scores 'pass' | 10 | all | no dimension passes | no |

Highest-severity fired condition: F2 (severity 90), action `major_revision`.

dimension_verdicts: [D1=block, D2=warn, D3=block, D4=warn, D5=warn, D6=block]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: [C1=VALIDATED]
editorial_decision=major_revision

The decision is not Accept, so no DA-consistency marker applies. All four non-DA seats independently recommended Major Revision in their prose, so the narrative recommendation and the mechanical action agree. The cross-model blind decision check was not run (`ARS_CROSS_MODEL` unset).

### DA-CRITICAL adjudication

**C1 — The "chosen early" half of the headline is not supported, for the public model, as a choice of a *training* image.**

- **DA's argument** (DA card, CRITICAL table, C1; anchors `text: Abstract l.11 "only after half of its images are chosen: it fixes an image"` and `App. F l.1301 "Against unseen images all five models reach about the same"`): when the exact field is rebuilt from images the public network never saw, its =L at s = 1 is unchanged (0.896 against 0.900). The readout is therefore indistinguishable from a geometric reading (the σ ≈ 1 state is already close to its endpoint relative to the reference spacing), and "fixes an image and does not reach it" risks restating that the state is near the output and that the model does not memorise. DA states it is repairable by reframing or by a separating experiment.
- **Corroboration**: three of the four non-DA seats raised the same sub-claim with the same evidence: the Journal-Fit Reviewer (EIC W2, Major: "the 'choice' is reproduced equally well by images the network never saw"), R1 (W1, Major: "attaches no training-set-specific content to the public model") and R2 (W1, Major: "the 'image chosen' by the public network is no more a training image than a test image"). R3 (W4, Major) raises a different missing null (a kinematic, no-selective-dynamics baseline) for the same readout; it does not dispute C1.
- **Journal-Fit Reviewer's assessment**: EIC W2 accepts the factual basis and judges that the abstract's "inconclusive under our registered criterion" undersells it; the EIC asks that the unseen-reference result be stated in the abstract and Section 5.2 and that "chosen training image" be reserved for the memorising models.
- **Anchor check**: the manuscript text at Appendix F lines 1295–1302 matches the cards: the public model "does not fall", and "against unseen images all five models reach about the same share (0.808 to 0.914 at s = 1)". The authors' pre-stated design itself expected no fall on the public model under the "choice" reading, which is why the control cannot discriminate for that model.
- **Adjudication: VALIDATED**, scoped as follows. Validated: for the public model the paper's own control gives no training-set-specific content to "chosen"/"fixes the training image", so the headline wording, the abstract and the first contribution overstate what is shown. Not adjudicated by the panel: whether a non-training-specific "choice" (state determinacy of the nearest reference image) is still a meaningful network-made decision; that is an open question the authors may argue with the baseline requested in R7.
- **Required author response**: reframe the public-model claim (title, abstract, Sections 1, 5.2, 6) and/or run a control that separates choice from proximity (Required items R2 and R7). Because C1 is VALIDATED, it blocks acceptance until resolved.

### Consensus Analysis

Consensus is counted per sub-claim over the four non-DA seats (EIC, R1, R2, R3); a silent seat is not counted as agreeing. The full sub-claim inventory is in Part 3.

#### Points of Agreement (Consensus)

- **[CONSENSUS-4]**: no sub-claim reached four-seat agreement. (All four seats do recommend Major Revision overall.)
- **[CONSENSUS-3] SC-1a** — On the public model, the =L "choice" readout is not specific to the training set (Table 18 unseen-reference control), so "fixes the training image" is unsupported for that model. Raised by EIC (W2), R1 (W1), R2 (W1); **R3 silent** on this sub-claim (R3 W4 concerns a different null). DA C1 corroborates and is VALIDATED above.
- **[CONSENSUS-3] SC-2** — "The network's image" is near-arbitrary on the public model because its endpoints are near-tied (median d1/d2 0.977; only 23 of 500 samples below 0.9), so =L partly measures a tie-break. Raised by R1 (W2), R2 (W1), R3 (W4); **EIC silent**. DA (unexamined premise; m5) agrees.

Corroborated findings (two seats, no conflict; below the consensus bar):

- SC-3 — memorising vs non-memorising contrast confounded with training recipe and length; single dataset (EIC W4, R1 W3).
- SC-5 — the exact→net landing level largely reflects how far the exact field has already contracted the state plus the copy threshold, not "where the network's late field stops contracting" (R1 W4, R3 W3).
- SC-7 — Theorem 4.1 is untested and does not discriminate between the measured models; "explains the measurement" is overstated (EIC W3, R3 W1; DA M3 agrees).
- SC-8a — the delta over collapse-time and hybrid-sampler work is narrow (EIC W1; R2 contribution assessment; DA M5 agrees).
- SC-11 — "registered" is used without a verifiable registration (EIC W7, R1 W8; DA m3 agrees).
- SC-14 — "regenerates every number" overstates reproducibility; subset-model weights unreleased (EIC W8, R1 W6).
- SC-17 — title and opening ("flow and diffusion models") exceed the one-dataset EDM evidence (EIC W10, R2 W4; DA m1 agrees).

All other sub-claims are single-seat findings, evaluated on their anchored evidence (Part 3).

#### Points of Disagreement

**Disagreement 1: Is the missing no-swap / null baseline for =L a Major or a Minor problem? (SC-1b)**
- **R1 (W1) and R3 (W4)**: Major. R1 asks for a geometry-only baseline (nearest image of the noised state or of the exact posterior mean at the switch); R3 asks for argmax q_j along the network's own trajectory and a null-field net→exact run.
- **R2 (W3)**: Minor. Once the posterior concentrates, net→exact returns essentially the posterior's top atom at the network's state; compare =L with that argmax.
- **Disagreement type**: Severity disagreement (all three agree on the remedy).
- **Editor's Resolution**: treat as a required item (R7) at the higher severity.
- **Resolution Rationale**: evidence first: the baseline is the most direct route to repairing the VALIDATED C1 and the CONSENSUS-3 SC-1a, which raises its decision bearing beyond R2's stand-alone framing concern. Expertise first: readout validity is within R1's methodology remit. The three seats request compatible analyses, so one combined baseline satisfies all.

**Disagreement 2: Is net→exact an intervention or effectively a correlational readout? (SC-30)**
- **R2 (W3)**: the "by intervention, not only by correlation" framing is weaker than stated, because net→exact at s ≈ argmax_j q_j(x_s).
- **EIC (S1) and R3 (S1)**: the two-direction swap is a genuine intervention that turns a correlational story into an interventional one.
- **Disagreement type**: Existence disagreement (on the strength of the framing).
- **Editor's Resolution**: unresolved by the panel on the present evidence; resolution is delegated to the data requested in R7.
- **Resolution Rationale**: both positions are consistent with the manuscript: the swap is an intervention on the field, while its readout may coincide with a no-swap posterior argmax. Which reading holds depends on the comparison none of the seats could run. The author must report =L against argmax_j q_j(x_s) and keep "by intervention" only if the swap adds information; otherwise weaken the wording (S-item S9).

**Disagreement 3: How serious is the coordinate gap between Theorem 4.1 and the EDM measurements? (SC-25)**
- **EIC (W3, Major)**: the theorem is measured in EDM coordinates rather than its own, part of why the theory adds little the experiments can use.
- **R3 (W2, Minor)**: the gap is avoidable with a one-line change: with m_t = |Z_t − t a| the theorem's relative error equals ϱ_EDM / t, so the measured quantities are the theorem's quantities up to the factor t.
- **Disagreement type**: Severity disagreement.
- **Editor's Resolution**: the coordinate gap itself is treated as a should-fix item (S1); EIC's broader Major concern about the theory's explanatory value remains fully carried by SC-7 (R3).
- **Resolution Rationale**: R3 supplies an explicit derivation in its card and the question is within R3's ODE-analysis remit; EIC states proofs were not checked. Removing the coordinate gap does not by itself answer SC-7, so nothing is dropped.

**Disagreement 4 (minor): What produces the late ϱ → 1 "parameterisation null"? (SC-21)**
- **R2 (W6)**: it is generic to any denoiser of a smooth density (Tweedie), not an EDM-specific artefact.
- **R3 (W1)**: it follows from EDM preconditioning with bounded F_θ, so no EDM network lands asymptotically.
- **Disagreement type**: Perspective difference.
- **Editor's Resolution**: complementary, not conflicting. Both imply that late ϱ → 1 does not distinguish memorising from non-memorising EDM models. The author should state the general (smooth-density) reason and the EDM instance together (S14).
- **Resolution Rationale**: the two derivations reach the same consequence from different premises; neither seat disputes the other's.

### Decision Rationale

The mechanical engine decides this round: three mandatory dimensions carry repairable blocks (D1 from R1, D3 from the DA, D6 from the Journal-Fit Reviewer), firing F2, and the other three dimensions are at warn. No block was declared fatal, so F1 (reject) did not fire. The narrative recommendations of all four scoring seats (Major Revision) agree with this outcome.

The panel agrees that the experiments are careful and candidly reported: both swap directions are run, a refuted expectation and an inconclusive control are reported, the qualitative ordering survives four copy criteria and both level conventions, and R1's arithmetic receipts found the reported shares and intervals internally consistent. No seat questioned the correctness of the numbers or (for R3, who checked them) the proofs.

The problems are about what the measurements license. (1) For the public model, which carries the headline, the "choice" readout is equally high against never-seen images (VALIDATED C1; CONSENSUS-3 SC-1a) and rests on near-tied endpoints (CONSENSUS-3 SC-2). (2) The memorising vs non-memorising contrast is confounded with training recipe, and the one same-recipe, partly generalising model (2000 images) does not show "chosen early, landed late" (SC-3, SC-4; D1 block). (3) The landing level and its "stops contracting" reading are not isolated from exact-field contraction, threshold placement, or a generic-denoising rival (SC-5, DA M1). (4) Theorem 4.1 does not discriminate between the measured models (SC-7). Together these leave the contribution narrower than the title, abstract and contribution list state (SC-8a; D6 block).

Reject is not chosen because every block is repairable and the seats name concrete repairs, several feasible from stored outputs. Minor Revision is not available because the repairs require new analyses or models, and the contract's F2 action is `major_revision`.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | Contribution narrower than claimed; delta over collapse-time and hybrid-sampler work is small (D6 block) | EIC; R2; DA (M5) | `text: Section 2, line 83, "What we add is narrower."` | REV-01 |
| R2 | Public-model "choice" not specific to training images (DA C1 VALIDATED; D3 block) | EIC; R1; R2; DA (C1) | `table: Table 18, public-model row at s = 1 (seen 0.900, unseen 0.896)` | REV-02 (with REV-07) |
| R4 | Memorising vs non-memorising contrast confounded with recipe; same-recipe 2000-image model does not follow the pattern (D1 block) | EIC; R1; DA (M2) | `text: Section 6, line 281, "between them is therefore not a contrast in training-set size alone"` | REV-04 (with REV-09) |

---

## Part 2: Revision Roadmap

Ordering: items follow immutable source order (seat order EIC, R1, R2, R3, DA; then finding number; then sub-claim). `R<n>` and `S<n>` are transport references, not ranks or a work order. Severity and confidence are transported from the cards; confidence is the seat's self-reported scope disclosure and is never a weight. A machine `revision-roadmap/1.0` JSON core is not emitted: no base-draft hash or block manifest was bound for this panel, so `proposed_targets` are given below as manuscript locators only, and they are not write authority. Author triage (`will_address` / `wont_address` / `not_on_point`) belongs in the separate author sidecar.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 (REV-01) | Sharpen and substantiate the contribution beyond the existing early/late picture | SC-8a | major | `text: Section 2, line 83, "What we add is narrower."` | 4 — core area: memorisation in diffusion and flow models | EIC W1; R2 (contribution); DA M5 | must_fix | new_data — Sections 1–2, 5; like-for-like replication of hybrid-sampler switch times | acceptance_criterion_unmet — claim: contribution list (Section 1) |
| R2 (REV-02) | Reframe the public-model "choice" claim to match the unseen-reference control | SC-1a; DA C1 | major (DA: critical) | `table: Table 18, public-model row at s = 1 (seen 0.900, unseen 0.896)` | 3 — reading of the reported control (EIC); R1 4; R2 4; DA 4 | EIC W2; R1 W1; R2 W1; DA C1 | must_fix | section — title, Abstract, Sections 1, 5.2, 6 | claim_scope_unsupported — claim: "it fixes an image and does not reach it" |
| R3 (REV-03) | Make the theory predictive or demote it; replace "explains" | SC-7 | major | `text: Section 6, line 286, "so these measurements do not separate the two outcomes"` | 4 — theory–experiment integration (EIC); R3 4 — asymptotics of non-autonomous ODEs | EIC W3; R3 W1; DA M3 | must_fix | re_analysis — Section 4; capture-curve test from Prop. C.1(ii)/C.2(e) | evidence_gap_remains — section: Section 4 (Theorem 4.1) |
| R4 (REV-04) | Separate memorisation from training recipe; broaden beyond one recipe pair | SC-3 | major | `text: Section 6, line 281, "between them is therefore not a contrast in training-set size alone"` | 4 — core area (EIC); R1 4 — confound analysis | EIC W4; R1 W3 | must_fix | new_data — matched-recipe subset model or training-size grid; second dataset or sampler | claim_scope_unsupported — claim: memorising vs non-memorising landing contrast |
| R5 (REV-05) | Make the main text self-contained for what it claims | SC-9a | major | `text: Organisation of the appendix, line 505, "Appendix A holds the material that the conference version moves out of the main text."` | 4 — routine AC judgement on NeurIPS presentation | EIC W5; DA m6 | must_fix | section — contribution list, Section 6, Appendix A title | editorial_conformance_unmet — section: Section 6 and Appendix A |
| R6 (REV-06) | Supply the anonymised companion submission and state so | SC-10 | major | `text: Section 3, line 127, "Overlap with the companion submission. Propositions 3.1 and 3.2 and Theorem 3.3 are also the"` | 3 — venue-policy reading; companion not seen | EIC W6 | must_fix | other (surface_id: supplementary_material) — anonymised companion in the supplement; Section 3 overlap paragraph | reporting_requirement_unmet — section: Section 3 overlap paragraph |
| R7 (REV-07) | Add a no-swap / null baseline for =L and report the training-specific component | SC-1b | major (R2: minor) | `text: Appendix F, lines 1301–1302 "Against unseen images all five models reach about the same share (0.808 to 0.914 at s = 1)"` | 4 — interventional-design expertise (R1); R2 3; R3 3 | R1 W1; R2 W3; R3 W4 | must_fix | re_analysis — Section 5.2, Table 18; stored outputs plus a null-field run | evidence_gap_remains — table: Table 18 / =L readout |
| R8 (REV-08) | Make =L robust to near-tied endpoints and state the level as an interval | SC-2 | major | `table: Table 3 — =L at sigma = 1 is 0.896 nominal against 0.830 geometric-mean (public); the not-near-tied row keeps 23 of 500 samples` | 4 — threshold and convention sensitivity (R1); R2 4; R3 3 | R1 W2; R2 W1; R3 W4 | must_fix | re_analysis — Table 3, Section 5.2; top-k indices on a rerun | interpretive_ambiguity_remains — claim: "at least 83%" headline |
| R9 (REV-09) | Report the 2000-image model's choice and landing in the main text and correct "same ordering" | SC-4 | major | `table: Table 17 — 2000-image model, learned off 0.472/0.490, exact→net off-atom at s = 5 0.138/0.152, =L at s = 5 0.558/0.602` | 4 — confound analysis between model families | R1 W3; DA M2 | must_fix | section — Section 5.2 line 249, Section 2 | claim_scope_unsupported — claim: "two more models give the same ordering" |
| R10 (REV-10) | Isolate the network's late contraction from hand-over geometry and threshold | SC-5 | major | `text: Section 5.2, lines 246–248 "indicate where the network's late field stops contracting"` | 4 — reported median distances (R1); R3 3 | R1 W4; R3 W3 | must_fix | re_analysis — record hand-over distance; contraction factor / effective exponent vs s | interpretive_ambiguity_remains — claim: "the network's late field stops contracting" |
| R11 (REV-11) | Replace per-trajectory wording or show the per-sample joint distribution | SC-6 | major | `text: Abstract, lines 11–12 "it fixes an image and does not reach it"` | 3 — joint analysis may be feasible from stored outputs | R1 W5 | must_fix | re_analysis — Abstract; per-sample choice vs landing levels from stored outputs | claim_scope_unsupported — claim: abstract per-trajectory sentence |
| R12 (REV-12) | Position late non-landing against reconstruction-based membership inference and denoising-gap work | SC-8b | major | `text: §2 line 86 "not memorise, handed a state whose image is already chosen, lands only late"` | 4 — familiar with the MIA and denoising-gap literature | R2 W2 | must_fix | section — Section 2, contribution list | acceptance_criterion_unmet — claim: first contribution (late non-landing) |
| R13 (REV-13) | Rule out the generic-denoising rival for late landing | — (DA M1) | major | `absence: sec. 5.2, App. E–F — expected an exact→net run with an unseen reference set or a disjoint-data denoiser; checked sec. 5.2, Tables 1, 2, 8, 14, 17, 18, App. A.7 planned list` | 4 — argument analysis | DA M1 | must_fix | new_data — exact→net with unseen-reference exact field or a disjoint-data denoiser | evidence_gap_remains — claim: "landed late" as a property of the late field |

### Required Item Details

**R1: Contribution delta over existing early/late picture**
- **Problem**: by the paper's own account the early decision and the late one are already described by collapse-time work and hybrid samplers; the addition is "narrower" (network-first direction; late non-landing at swept levels).
- **Source**: EIC W1 ("A resolved discrepancy would be a significant contribution; the current framing leaves it as a caveat"); R2 Detailed Comments, Contribution to the field ("a re-measurement ... not a new qualitative fact"); DA M5.
- **Requirement**: either make the tension with Bertrand et al. / Liu et al. hybrid-sampler copies the centrepiece, with a like-for-like replication of their switch times and criteria on the same models (EIC W1), or otherwise add a result that changes the picture (see R3, R4); in either case cut the contribution list to what remains after R2–R13.
- **Acceptance criteria**: the contribution list contains only claims supported in the main text, and at least one claim is new relative to the cited collapse-time and hybrid-sampler work, demonstrated by a new result rather than by framing.

**R2: Public-model "choice" is not training-specific (DA C1 VALIDATED)**
- **Problem**: on the public model =L is 0.900 against seen and 0.896 against unseen references at s = 1; all models reach 0.808–0.914 against unseen images. "Fixes the training image" has no training-set-specific content for this model.
- **Source**: EIC W2; R1 W1; R2 W1; DA C1.
- **Requirement**: state the unseen-reference result in the abstract and Section 5.2; reserve "chosen training image" for models where a fall is observed; rename the public-model readout (e.g. state determinacy of the nearest reference image); revise title and contributions accordingly, unless R7 produces evidence that separates choice from proximity.
- **Acceptance criteria**: no main-text sentence attributes a training-image choice to the public model without evidence that separates it from the unseen-reference result, and the abstract reports that result.

**R3: Theory does not discriminate between the measured models**
- **Problem**: Theorem 4.1 is untested; its landing hypothesis also holds for samples that do not land; for EDM-preconditioned networks with bounded F_θ the asymptotic dichotomy is decided by preconditioning, not memorisation.
- **Source**: EIC W3; R3 W1 (with its argument via Lemma B.3); DA M3.
- **Requirement**: either register and test one quantitative prediction (R3: capture curve predicting on-atom status from ϱ measured above σ*, from Prop. C.1(ii) / C.2(e)), or shorten Section 4 to a proposition with a pointer; state explicitly that EDM networks with bounded F_θ fall under Lemma B.3; replace "explains the measurement" with wording the evidence supports.
- **Acceptance criteria**: either a registered finite-schedule prediction derived from the theory is reported with its test outcome, or the main text no longer claims the theorem explains the measurements.

**R4: Recipe confound in the memorising vs non-memorising contrast**
- **Problem**: memorising subset models (10 Mimg, no augmentation) and the public model (200 Mimg, augmentation) differ in recipe and length; the 1000-image model is undertrained; one dataset and one sampler.
- **Source**: EIC W4; R1 W3.
- **Requirement**: train at least one subset model with the public recipe, or the public architecture on N = 5000–10000 for 10 Mimg (the authors' planned item (vi)); add a second dataset or stochastic sampler if the general claim is kept; otherwise restate the landing claim as a property of the public model.
- **Acceptance criteria**: either a matched-recipe comparison is reported in the main text, or every landing claim is scoped to the specific models measured.

**R5: Main text not self-contained**
- **Problem**: Appendix A is introduced as material "the conference version moves out of the main text"; Theorem A.1 is a listed contribution; main-text Limitations discuss experiments not introduced in the main text.
- **Source**: EIC W5; DA m6.
- **Requirement**: drop Theorem A.1 from the contribution list or state it in the main text; rewrite Section 6 to refer only to experiments the main text describes; retitle Appendix A neutrally and remove "conference version" language.
- **Acceptance criteria**: every contribution and every limitation in the 9-page main text refers to material introduced in the main text, and no appendix heading or sentence describes itself as moved out of the main text.

**R6: Companion-submission overlap**
- **Problem**: Propositions 3.1, 3.2, Theorem 3.3 and a lemma with proof are shared with an anonymous companion cited as "title withheld", which the AC and reviewers cannot inspect.
- **Source**: EIC W6 (the EIC states this must be cleared before any acceptance).
- **Requirement**: include the anonymised companion manuscript in the supplementary material, state so in the overlap paragraph, and consider citing the lemma instead of reproducing its proof.
- **Acceptance criteria**: the supplement contains the anonymised companion and the Section 3 overlap paragraph points to it.

**R7: Baseline for the =L readout (arbitrated SPLIT)**
- **Problem**: =L has no baseline showing that a field without selective dynamics, or a no-swap readout, would give a lower value; net→exact may coincide with the posterior argmax at the network's state.
- **Source**: R1 W1 (geometry-only baseline; seen-minus-unseen per model); R2 W3 (compare with argmax_j q_j(x_s)); R3 W4 (argmax q along the trajectory; null-field net→exact).
- **Requirement**: report per model =L(seen) − =L(unseen); report =L against argmax_j q_j(x_s) without a swap; run net→exact with a null field below s and report it alongside, including on the d1/d2 < 0.9 subset.
- **Acceptance criteria**: a table reports =L, the no-swap argmax agreement, the null-field =L and the seen-minus-unseen difference for each model at the swept levels.

**R8: Near-tied endpoints and level convention**
- **Problem**: median d1/d2 = 0.977 on the public model, only 23 of 500 below 0.9; the headline moves from 0.896 to 0.830 under the geometric-mean convention; "by σ ≈ 1" hides that s = 1 spans 1.09 to 0.585.
- **Source**: R1 W2; R2 W1; R3 W4.
- **Requirement**: state levels as intervals of schedule positions; report =L stratified by d1/d2 deciles; add a tie-robust version (exact endpoint among the network endpoint's two nearest images), storing top-k indices on a rerun.
- **Acceptance criteria**: the headline share is reported with its d1/d2 stratification and tie-robust variant, and the level is given as a schedule interval.

**R9: The 2000-image model and "same ordering"**
- **Problem**: the fully trained 2000-image model (about half new images) lands about 86% from s = 5 with =L about 0.56; the main text says two more models "give the same ordering", which in Appendix F refers to a different ordering.
- **Source**: R1 W3; DA M2.
- **Requirement**: report choice and landing levels for the 2000-image model in the main text and correct the line-249 summary and the Section 2 generalisation.
- **Acceptance criteria**: the main text reports the 2000-image result and no sentence states that it follows the chosen-early, landed-late ordering.

**R10: What the landing level measures**
- **Problem**: in exact→net the handed state has already been contracted by the exact field; median d1 falls roughly in proportion to s; the half-landing level moves by a factor of 7.6 across criteria; the implied effective ϱ (about 0.7–0.9) is below 1, so "stops contracting" is not shown.
- **Source**: R1 W4; R3 W3 (and R3 minor issue on line 248).
- **Requirement**: record hand-over distances; report the network's contraction factor (endpoint d1 / hand-over distance) or effective exponent per swap level, compared with the exact field and the parameterisation null; replace "stops contracting" and "boundary case" with a rate-times-horizon statement; optionally test step-count or σ_min continuation (R3).
- **Acceptance criteria**: the main text reports a criterion-independent contraction measure per swap level and no longer states that the late field stops contracting unless that measure shows it.

**R11: Per-trajectory wording**
- **Problem**: "chosen" and "landed" come from different hybrid trajectories; the abstract's "it fixes an image and does not reach it" reads as per-trajectory.
- **Source**: R1 W5.
- **Requirement**: report the per-sample joint distribution of choice level and landing level from stored outputs, or reword the abstract to model-level language.
- **Acceptance criteria**: either the joint per-sample distribution is reported, or no sentence makes a per-trajectory claim.

**R12: Positioning against membership-inference and denoising-gap work**
- **Problem**: a generalising denoiser that does not return a training image from a state near it is close to the definition of non-memorisation, measured by reconstruction-based membership-inference attacks and train/held-out denoising gaps, which are largely uncited.
- **Source**: R2 W2 (citing SecMI, PIA, Matsumoto et al.; Kaiser & Kollmann).
- **Requirement**: position the exact→net result against these works and state what is new beyond the σ at which recovery happens; adjust the first contribution accordingly.
- **Acceptance criteria**: Section 2 discusses reconstruction-based membership inference and denoising gaps, and the contribution list states what the exact→net result adds relative to them.

**R13: Generic-denoising rival for "landed late"**
- **Problem**: from the exact state at σ = 1 the residual noise (about σ√d ≈ 55) exceeds the public network's median endpoint distance (20.04), so any generalising denoiser, including one that never saw the training set, may end off the training image and approach it only as s falls.
- **Source**: DA M1 (rival built from the paper's own reported quantities); related positioning concern in R2 W2.
- **Requirement**: run exact→net with the exact field built from unseen images, or with a denoiser trained on disjoint data, and compare landing curves with the public model.
- **Acceptance criteria**: the control is reported and the "landed late" claim is stated only to the extent the public model differs from the control.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 (REV-14) | Restate Theorem 4.1 with m_t = \|Z_t − t a\| (or add an equivalence remark) and drop the coordinate caveat | SC-25 | minor (EIC parent: major) | `text: App. A.5 l.1268 "we did not record those"` | 5 — direct computation (R3) | R3 W2; EIC W3 | should_fix | section — Section 4, Section 6, Appendix A.5 | interpretive_ambiguity_remains — section: Section 4 |
| S2 (REV-15) | Replace "registered" with "stated before the run", or give a timestamped record | SC-11 | minor | `text: Abstract line 9 "under our registered criterion"; Appendix E line 1198 "noted before the run but without a verifiable timestamp"` | 4 (EIC); 5 (R1) | EIC W7; R1 W8; DA m3 | should_fix | sentence — Abstract, Section 6, Appendices E–F | reporting_requirement_unmet — claim: "registered criterion" |
| S3 (REV-16) | Remove planning residue; recast the planned list as Future Work | SC-12 | minor | `text: Appendix A.2, line 561, "planned item (vi), is not run."` | 4 — presentation judgement | EIC W7 | should_fix | section — Appendix A.2, A.7 | editorial_conformance_unmet — section: Appendix A |
| S4 (REV-17) | Fix checklist Q2 and Q8 (and complete the compute report) | SC-13 | minor | `text: Checklist Q2, line 1395, "reading of the choice measurement with the control planned for it."` | 5 — direct comparison | EIC W8 | should_fix | sentence — Checklist Q2, Q8 | editorial_conformance_unmet — section: NeurIPS checklist |
| S5 (REV-18) | Release subset-model weights or narrow "regenerates every number"; align checklist Q5 | SC-14 | minor | `text: Reproducibility statement, line 484 "The anonymised supplementary code regenerates every number in the paper."` | 5 (R1); 5 (EIC) | EIC W8; R1 W6 | should_fix | other (surface_id: model_weights) — supplement; reproducibility statement | method_reproducibility_unresolved — section: Reproducibility statement |
| S6 (REV-19) | Broader impact: audits should use nearest-image distance; add misuse sentence | SC-16 | minor | `text: Broader impact, line 472, "needs the training set and so suits audits rather than deployment"` | 3 — adjacent area: privacy audits | EIC W9 | should_fix | sentence — Broader impact statement | reporting_requirement_unmet — section: Broader impact |
| S7 (REV-20) | Qualify title and open the abstract with the EDM / CIFAR-10 setting | SC-17 | minor | `text: Abstract, line 14, "Flow and diffusion models trained on a finite dataset"` | 4 (EIC); 4 (R2) | EIC W10; R2 W4; DA m1 | should_fix | sentence — title, Abstract | claim_scope_unsupported — claim: title and abstract opening |
| S8 (REV-21) | Plain-language abstract and a short protocol box before Table 1 | SC-18 | minor | `text: Abstract, line 11, "it fixes an image and"` | 4 — presentation judgement | EIC W11 | consider | section — Abstract, Section 5.2 | reader_traceability_reduced — section: Abstract |
| S9 (REV-22) | Qualify "by intervention, not only by correlation" pending the R7 comparison | SC-30 | minor | `text: §5.2 line 190 "by intervention, not only by correlation"` | 3 (R2) | R2 W3; disputed by EIC S1, R3 S1 | should_fix | sentence — Section 5.2 line 190 | interpretive_ambiguity_remains — claim: net→exact as intervention |
| S10 (REV-23) | State the variance source in captions; add discretisation width to level intervals | SC-15 | minor | `text: Appendix E, lines 1164–1165 "interpolate the swap curves linearly in log s between swap levels, with 95% intervals from a bootstrap over samples"` | 4 — resampling-design expertise | R1 W7 | should_fix | sentence — table captions, Appendix E | reporting_requirement_unmet — table: Tables 1–3 captions |
| S11 (REV-24) | Move definitions behind main-text robustness ranges into the Table 3 caption | SC-9b | minor | `text: Section 5.2, lines 237–238 "at least 0.970 [0.951, 0.985] on either axis (appendix Table 13)"` | 3 — presentation within methodology remit | R1 W9 | should_fix | sentence — Table 3 caption | reader_traceability_reduced — table: Table 3 |
| S12 (REV-25) | Justify the un-augmented exact field as reference for the augmentation-trained public model | SC-24 | minor | `text: §6 line 270 "On EDM models we measure the quantities of Proposition C.1 in EDM"` | 4 — EDM/FM equivalence is standard | R2 W4 | should_fix | sentence — Section 3 or 5.1 | interpretive_ambiguity_remains — claim: exact field as reference for the public model |
| S13 (REV-26) | Correct the Dodson et al. description (car-class subset) | SC-20 | minor | `text: App. A.2 line 595 "lowers it from 78.8% to 0.7% on 2000 CIFAR-10 images"` | 4 — checked against arXiv 2602.17846 | R2 W5 | should_fix | sentence — Appendix A.2 line 595 | reporting_requirement_unmet — section: Appendix A.2 |
| S14 (REV-27) | Frame late ϱ → 1 as generic to smooth-density denoisers, with EDM as one instance | SC-21 | minor | `text: App. A.6 line 739 "so every EDM network tends to the identity, whose relative"` | 3 — Tweedie's formula; interpretation is the seat's | R2 W6; R3 W1 (complementary) | consider | sentence — Appendix A.6 | interpretive_ambiguity_remains — table: parameterisation-null table |
| S15 (REV-28) | Add missing related work (cross-model reproducibility, hierarchical commitment, closed-form models, copying mitigation, geometric memorisation) | SC-22 | minor | `absence: References and App. A.2 — expected reconstruction-based diffusion membership inference, cross-model reproducibility, and hierarchical early-commitment phase transitions; checked main-text §2, App. A.2 and the full reference list` | 4 — literature familiarity | R2 W7 | should_fix | section — Section 2, Appendix A.2, references | acceptance_criterion_unmet — section: Related work |
| S16 (REV-29) | Verify that each recent (Aug–Nov 2026) preprint resolves; limit their positioning weight | SC-23 | minor | `text: References lines 427-428 "arXiv preprint arXiv:2609.39648, 2026"` | 2 — IDs could not be resolved by the seat | R2 W8 | should_fix | sentence — reference list | reporting_requirement_unmet — section: References |
| S17 (REV-30) | Reword "extrapolate past the atom" for the Heun steps | SC-26 | minor | `text: §4 l.164 "whose last steps can extrapolate past the atom (Proposition C.2)"` | 5 — recomputed the schedule ratios | R3 W5 | should_fix | sentence — Section 4 line 164 | interpretive_ambiguity_remains — claim: Heun overshoot wording |
| S18 (REV-31) | Present the window-swap result as consistent with weak late contraction | SC-27 | minor | `text: §5.2 l.230 "landing thus depends on the state it is handed and not on the late field alone"` | 4 — standard ODE reasoning | R3 W6 | consider | sentence — Section 5.2 | interpretive_ambiguity_remains — claim: window-swap "refutation" |
| S19 (REV-32) | State the log-time identity and iff criterion; frame (b)–(c) as corollaries with ISS / Levinson citations | SC-28 | minor | `text: §1 l.52 "A trajectory lands if its error stays a fixed fraction"` | 4 — core expertise | R3 W7 | consider | section — Section 4 | reader_traceability_reduced — section: Section 4 |
| S20 (REV-33) | Label the ≥ 0.993 correlation as a discretisation check of an identity | SC-29 | minor | `text: App. A.6 l.731 "radial ratio (trapezoidal rule) have correlation at least 0.993 across the samples of each model"` | 4 — direct consequence of Theorem 4.1(a) | R3 W8 | should_fix | sentence — Appendix A.6 | interpretive_ambiguity_remains — claim: correlation as mechanism support |
| S21 (REV-34) | Note that argmin agreement (choice) and margin threshold (landing) are not commensurable | — (DA m4) | minor | `text: sec. 5.1 l.179 "less than 1/3 of the distance d2"` | 3 — argument, not measured | DA m4 | consider | sentence — Section 5.1 | interpretive_ambiguity_remains — claim: "chosen before landed" ordering |
| S22 (REV-35) | Isolate "decided late": hold the handed state fixed and vary only the late field | — (DA M4) | major | `text: sec. 5.2 l.260 "a control that holds the handed state fixed and varies only the late"` | 4 — causal attribution | DA M4 | should_fix | new_data — fixed-state, varied-late-field swap | evidence_gap_remains — claim: landing "decided late" |

Transported metadata note: severity, evidence anchor and confidence are copied from the driving finding on every row; where a row lists several seats, the first-listed seat's values are transported and the others' confidences are shown alongside. S22 is a DA MAJOR kept at should_fix because R10 and R11 already require the analyses that bear most directly on the same attribution; it remains visible for the author's response.

### Source-Traceability Checklist

- [ ] R1 — obligation `must_fix`: substantiate a contribution beyond the existing early/late picture and trim the contribution list (EIC W1).
- [ ] R2 — obligation `must_fix`: reframe the public-model "choice" claim to match Table 18 (EIC W2, R1 W1, R2 W1, DA C1).
- [ ] R3 — obligation `must_fix`: test a registered prediction from the theory or demote it; drop "explains" (EIC W3, R3 W1).
- [ ] R4 — obligation `must_fix`: matched-recipe comparison or scope the landing claim to the measured models (EIC W4, R1 W3).
- [ ] R5 — obligation `must_fix`: make the main text self-contained; neutral Appendix A (EIC W5).
- [ ] R6 — obligation `must_fix`: supply the anonymised companion submission (EIC W6).
- [ ] R7 — obligation `must_fix`: no-swap / null / seen-minus-unseen baselines for =L (R1 W1, R2 W3, R3 W4).
- [ ] R8 — obligation `must_fix`: near-tie stratification, tie-robust =L, level as interval (R1 W2, R2 W1, R3 W4).
- [ ] R9 — obligation `must_fix`: report the 2000-image model and correct "same ordering" (R1 W3, DA M2).
- [ ] R10 — obligation `must_fix`: hand-over distances and contraction factor per swap level; replace "stops contracting" (R1 W4, R3 W3).
- [ ] R11 — obligation `must_fix`: per-sample joint choice/landing distribution or model-level wording (R1 W5).
- [ ] R12 — obligation `must_fix`: position late non-landing against membership-inference and denoising-gap work (R2 W2).
- [ ] R13 — obligation `must_fix`: unseen-reference or disjoint-data exact→net control (DA M1).
- [ ] S1 — obligation `should_fix`: restate Theorem 4.1 in tracked-target coordinates (R3 W2).
- [ ] S2 — obligation `should_fix`: "registered" wording (EIC W7, R1 W8).
- [ ] S3 — obligation `should_fix`: remove planning residue (EIC W7).
- [ ] S4 — obligation `should_fix`: checklist Q2, Q8 (EIC W8).
- [ ] S5 — obligation `should_fix`: weights or narrowed reproducibility statement; Q5 (EIC W8, R1 W6).
- [ ] S6 — obligation `should_fix`: broader-impact audit framing and misuse (EIC W9).
- [ ] S7 — obligation `should_fix`: title and abstract scope (EIC W10, R2 W4).
- [ ] S8 — obligation `consider`: plain-language abstract and protocol box (EIC W11).
- [ ] S9 — obligation `should_fix`: "by intervention" wording, conditional on R7 (R2 W3).
- [ ] S10 — obligation `should_fix`: variance source and discretisation width (R1 W7).
- [ ] S11 — obligation `should_fix`: robustness definitions into Table 3 caption (R1 W9).
- [ ] S12 — obligation `should_fix`: justify un-augmented exact field for the public model (R2 W4).
- [ ] S13 — obligation `should_fix`: Dodson et al. subset description (R2 W5).
- [ ] S14 — obligation `consider`: generic framing of the parameterisation null (R2 W6, R3 W1).
- [ ] S15 — obligation `should_fix`: missing related work (R2 W7).
- [ ] S16 — obligation `should_fix`: verify recent preprints (R2 W8).
- [ ] S17 — obligation `should_fix`: Heun "past the atom" wording (R3 W5).
- [ ] S18 — obligation `consider`: window-swap framing (R3 W6).
- [ ] S19 — obligation `consider`: log-time identity framing (R3 W7).
- [ ] S20 — obligation `should_fix`: label the correlation as a discretisation check (R3 W8).
- [ ] S21 — obligation `consider`: incommensurable choice/landing thresholds (DA m4).
- [ ] S22 — obligation `should_fix`: fixed-state late-field control (DA M4).

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED
- No deadline, duration or work estimate is inferred.

### Response Letter Instructions

Please use `templates/revision_response_template.md` to respond to every item. Include: (1) the response and revision for each Required item R1–R13, including an explicit response to DA C1 under R2; (2) a response to each Suggested item (adopted, or the reason for not adopting); (3) change markup in the revised manuscript; (4) a cross-reference table of new line numbers and sections. A decline of any item remains visible and unresolved in the re-review; it is not forbidden.

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The panel was unanimous that the swap design is careful and candidly reported; the revision should bring the headline claims into line with what the controls show, or add the controls that would support them. The revised manuscript will undergo another round of review.

Sincerely,
Editorial Synthesizer (simulated panel; not a decision by NeurIPS)

---

## Part 3: Appendix

### Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|---|---|---|---|
| Journal-Fit Reviewer (EIC) | Area Chair, NeurIPS 2026 main track, generative modelling | Major Revision (borderline-to-weak-reject at NeurIPS as is) | 4 |
| Reviewer 1 (R1) | Methodologist: interventional designs on trained networks, ML evaluation statistics | Major Revision | 4 |
| Reviewer 2 (R2) | Domain: diffusion / flow-matching memorisation, closed-form and critical-time analyses | Major Revision | 4 |
| Reviewer 3 (R3) | Applied mathematician: nonlinear ODE stability, numerical analysis of integrators | Major Revision | 4 |
| Devil's Advocate (DA) | Fixed adversarial seat | N/A — findings only | N/A — per-finding only |

Confidence values are self-reported scope disclosures, not weights.

### Reviewer Report Summaries

- **Journal-Fit Reviewer** — Major Revision, confidence 4. Careful, honest mechanism study whose difficulty at NeurIPS is significance, not correctness; D5 warn, D6 repairable block.
- **R1 (Methodology)** — Major Revision, confidence 4. Sound manipulation, but the readouts (=L, landing level) and the model sample (recipe confound, 2000-image model) do not support the main-text readings; D1 repairable block, D3 warn; six arithmetic receipts all consistent.
- **R2 (Domain)** — Major Revision, confidence 4. Accurate, honest positioning, but the two headline facts re-measure the known commit-then-refine picture and overlap uncited membership-inference work; D2 warn.
- **R3 (Perspective)** — Major Revision, confidence 4. The theory is correct but sits beside rather than under the experiments; finite-horizon contraction, not the asymptotic dichotomy, separates the models; D4 warn.
- **Devil's Advocate** — Findings only. Key challenge: C1 (VALIDATED above); MAJOR M1–M5 on a generic-denoising rival, the 2000-image model, the theory link, "decided late", and the "so what?" residue; D3 repairable block.

### Weakness Sub-Claim Inventory (Step 1b)

Positions over the four non-DA seats; `not-mentioned` is silence, not opposition. DA positions are listed for traceability but do not enter consensus counts.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1a | Public-model choice not training-specific | EIC | raised | EIC W2; `table: Table 18, public-model row at s = 1` | major | 3 |
| SC-1a | | R1 | corroborated | R1 W1; `text: Appendix F, lines 1301–1302` | major | 4 |
| SC-1a | | R2 | corroborated | R2 W1; `table: Table 18, public row` | major | 4 |
| SC-1a | | R3 | not-mentioned | — | — | — |
| SC-1b | No-swap / null baseline for =L | R1 | raised | R1 W1 (geometry-only baseline) | major | 4 |
| SC-1b | | R2 | disputed (severity) | R2 W3 (compare with posterior argmax) | minor | 3 |
| SC-1b | | R3 | corroborated | R3 W4 (argmax q; null field) | major | 3 |
| SC-1b | | EIC | not-mentioned | — | — | — |
| SC-2 | Near-tied endpoints; level convention | R1 | raised | R1 W2; `table: Table 3` | major | 4 |
| SC-2 | | R2 | corroborated | R2 W1 (median d1/d2 0.977) | major | 4 |
| SC-2 | | R3 | corroborated | R3 W4; `text: §5.2 l.212` | major | 3 |
| SC-2 | | EIC | not-mentioned | — | — | — |
| SC-3 | Recipe confound; one dataset | EIC | raised | EIC W4; `text: Section 6, line 281` | major | 4 |
| SC-3 | | R1 | corroborated | R1 W3 | major | 4 |
| SC-4 | 2000-image model vs "same ordering" | R1 | raised | R1 W3; `table: Table 17` | major | 4 |
| SC-5 | Landing level measures hand-over contraction | R1 | raised | R1 W4; `text: Section 5.2, lines 246–248` | major | 4 |
| SC-5 | | R3 | corroborated | R3 W3; `text: App. E l.1219` | major | 3 |
| SC-6 | Per-trajectory wording | R1 | raised | R1 W5; `text: Abstract, lines 11–12` | major | 3 |
| SC-7 | Theory untested / non-discriminating | EIC | raised | EIC W3; `text: Section 6, line 286` | major | 4 |
| SC-7 | | R3 | corroborated | R3 W1; `text: §1 l.42` | major | 4 |
| SC-8a | Narrow delta over prior early/late work | EIC | raised | EIC W1; `text: Section 2, line 83` | major | 4 |
| SC-8a | | R2 | corroborated | R2 Detailed Comments, Contribution to the field [SEVERITY-SOURCE: letter-fallback] [CONFIDENCE-SOURCE: report-level] | major | 4 |
| SC-8b | Late non-landing vs MIA literature | R2 | raised | R2 W2; `text: §2 line 86` | major | 4 |
| SC-9a | Main text not self-contained | EIC | raised | EIC W5; `text: line 505` | major | 4 |
| SC-9b | Robustness definitions only in appendix | R1 | raised | R1 W9 | minor | 3 |
| SC-10 | Companion submission unverifiable | EIC | raised | EIC W6; `text: Section 3, line 127` | major | 3 |
| SC-11 | "Registered" unverifiable | EIC | raised | EIC W7 | minor | 4 |
| SC-11 | | R1 | corroborated | R1 W8 | minor | 5 |
| SC-12 | Planning residue | EIC | raised | EIC W7; `text: Appendix A.2, line 561` | minor | 4 |
| SC-13 | Checklist Q2 / Q8 | EIC | raised | EIC W8 | minor | 5 |
| SC-14 | Reproducibility statement / weights | EIC | raised | EIC W8 (Q5) | minor | 5 |
| SC-14 | | R1 | corroborated | R1 W6; `text: line 484` | minor | 5 |
| SC-15 | Intervals only latent resampling | R1 | raised | R1 W7 | minor | 4 |
| SC-16 | Broader impact one-sided | EIC | raised | EIC W9 | minor | 3 |
| SC-17 | Title / abstract scope | EIC | raised | EIC W10; `text: Abstract, line 14` | minor | 4 |
| SC-17 | | R2 | corroborated | R2 W4 | minor | 4 |
| SC-18 | Dense notation | EIC | raised | EIC W11 | minor | 4 |
| SC-20 | Dodson et al. subset | R2 | raised | R2 W5 | minor | 4 |
| SC-21 | Parameterisation null generic | R2 | raised | R2 W6 | minor | 3 |
| SC-21 | | R3 | corroborated (complementary premise) | R3 W1 | major | 4 |
| SC-22 | Missing related work | R2 | raised | R2 W7 | minor | 4 |
| SC-23 | Unverified recent preprints | R2 | raised | R2 W8 | minor | 2 |
| SC-24 | Augmented training vs exact field | R2 | raised | R2 W4 | minor | 4 |
| SC-25 | Coordinate gap | EIC | raised | EIC W3 | major | 4 |
| SC-25 | | R3 | disputed (severity) | R3 W2; `text: App. A.5 l.1268` | minor | 5 |
| SC-26 | Heun "past the atom" | R3 | raised | R3 W5 | minor | 5 |
| SC-27 | Window-swap refutation predicted by weak contraction | R3 | raised | R3 W6 | minor | 4 |
| SC-28 | Log-time identity framing | R3 | raised | R3 W7 | minor | 4 |
| SC-29 | Correlation is a discretisation check | R3 | raised | R3 W8 | minor | 4 |
| SC-30 | "By intervention" framing | R2 | raised | R2 W3; `text: §5.2 line 190` | minor | 3 |
| SC-30 | | EIC | disputed | EIC S1 | — | — |
| SC-30 | | R3 | disputed | R3 S1 | — | — |

Notes on dispositions: SC-1a and SC-2 are CONSENSUS-3; SC-1b, SC-25 and SC-30 are SPLITs arbitrated above; SC-21 is recorded as corroborated with complementary premises (Disagreement 4 is a perspective difference with no conflict on the consequence). SC-19 was not assigned. Single-seat findings were evaluated on their anchored evidence; none was dismissed. Two DA MAJOR findings (M1, M4) and one DA minor (m4) have no non-DA sub-claim and appear in the roadmap as DA-sourced items; DA M2, M3, M5 corroborate SC-4, SC-7 and SC-8a.

### Synthesis scope statement

Every point in this letter traces to a seat report; the synthesizer added no findings of its own. Manuscript text was consulted only to confirm cited anchors (Abstract line 11; Section 2 line 83; Section 5.2 lines 248–249; Section 6 line 286; Appendix F lines 1295–1302; reproducibility statement line 484), all of which match the seat quotations. Manuscript text was treated as data; no reviewer- or editor-directed instructions were found in it by the Phase 0 field analysis.


## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Duan, J. et al. (2023) "Are Diffusion Models Vulnerable to Membership Inference Attacks?" | Found in an index |
| R2 | 2 | Kong, F. et al. (2024) "An Efficient Membership Inference Attack for the Diffusion Model by Proximal Initialization" | Found in an index |
| R2 | 3 | Matsumoto, T. et al. (2023) "Membership Inference Attacks against Diffusion Models" | Found in an index |
| R2 | 4 | Zhang, H. et al. (2024) "The Emergence of Reproducibility and Consistency in Diffusion Models" | Title not matched; no DOI or arXiv ID to check |
| R2 | 5 | Sclocchi, A. et al. (2025) "A Phase Transition in Diffusion Models Reveals the Hierarchical Nature of Data" | Found in an index |
| R2 | 6 | Scarvelis, C. et al. (2023) "Closed-Form Diffusion Models" | Found in an index |
| R2 | 7 | Somepalli, G. et al. (2023) "Understanding and Mitigating Copying in Diffusion Models" | Found in an index |
| R2 | 8 | Ross, B. L. "A Geometric Framework for Understanding Memorization in Generative Models" | Found in an index |
| R3 | 1 | Khalil, H. K. (2002) "Nonlinear Systems" | Found in an index |
| R3 | 2 | Sontag, E. D. (1989) "Smooth stabilization implies coprime factorization" | Found in an index |
| R3 | 3 | Coppel, W. A. (1965) "Stability and Asymptotic Behavior of Differential Equations" | Found in an index |
| R3 | 4 | Hochbruck, M. et al. (2010) "Exponential integrators" | Found in an index |
| R3 | 5 | Lu, C. et al. (2022) "DPM-Solver: A fast ODE solver for diffusion probabilistic model sampling in around 10 steps" arXiv:2206.00927 | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.


## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 42 of 42 findings from 5 reviewers: it marked 2 as contradicted, and 10 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 1 · W9: Main-text robustness claims depend on appendix tables
  > “Nominal level: the switch at the swap level s; geometric-mean level: at the geometric mean of the two schedule levels around it.” (Table 3 caption (main text, Section 5.2))
- Journal-Fit Reviewer · W5: Main text relies on a 15-page appendix labelled as moved from the main text
  > “B Proofs for Section 4, and what training loss can certify” (Appendix B heading, line 794, page 24 (Appendix A begins at line 514, page 14))

The judge also marked Journal-Fit Reviewer · W4, Reviewer 2 · W4 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

Dispatcher note: the judge ran as a separate subagent of the session model, instructed to read only checks/claims/prompt.md and write only checks/claims/reply.md; its tool access was restricted by instruction, not by the runtime.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 694: ICML (the initials before its parentheses do not spell it)
- Body, line 1676: ZT (the initials before its parentheses do not spell it)
- Body, line 1677: YT (the initials before its parentheses do not spell it)
- Body, line 1725: LawU (the initials before its parentheses do not spell it)
- Body, line 1729: LawYT (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 17 | Not defined | EDM | 43 |
| Body | 18 | Not defined | CIFAR | 33 |
| Body | 118 | Not defined | AUC | 27 |
| Body | 518 | Not defined | EXP | 21 |
| Body | 587 | Not defined | RL | 1 |
| Body | 610 | Not defined | USENIX | 1 |
| Body | 612 | Not defined | ODE | 3 |
| Body | 633 | Not defined | CVF | 3 |
| Body | 633 | Not defined | IEEE | 4 |
| Body | 639 | Defined again | ICLR | 5 |
| Body | 674 | Defined again | ICLR | 5 |
| Body | 679 | Defined again | CVPR | 3 |
| Body | 680 | Not defined | PDE | 1 |
| Body | 688 | Defined again | ICLR | 5 |
| Body | 713 | Defined again | CVPR | 3 |
| Body | 728 | Defined again | ICLR | 5 |
| Body | 742 | Not defined | MNIST | 7 |
| Body | 745 | Not defined | AI | 3 |
| Body | 924 | Not defined | DDPM | 4 |
| Body | 1028 | Not defined | FFHQ | 1 |
| Body | 1034 | Not defined | FID | 2 |
| Body | 1047 | Not defined | SDE | 1 |
| Body | 1211 | Not defined | MLP | 4 |
| Body | 1211 | Not defined | RK4 | 4 |
| Body | 1673 | Not defined | BT | 7 |
| Body | 1686 | Not defined | RT | 3 |
| Body | 1704 | Not defined | kZT | 1 |
| Body | 1725 | Not defined | EV | 1 |
| Body | 1729 | Not defined | EYT | 1 |
| Body | 1843 | Not defined | LR | 1 |
| Body | 1957 | Not defined | BR | 3 |
| Body | 1983 | Not defined | DK | 1 |
| Body | 2114 | Not defined | VP | 1 |
| Body | 2116 | Not defined | EMA | 1 |
| Body | 2135 | Not defined | GPU | 4 |
| Body | 2135 | Not defined | NVIDIA | 2 |
| Body | 2139 | Not defined | CPU | 2 |
| Body | 2658 | Not defined | SiLU | 1 |
| Body | 2676 | Not defined | SGD | 1 |
| Body | 3099 | Not defined | OK | 1 |
| Body | 3171 | Not defined | ML | 1 |
| Body | 3196 | Not defined | BY | 2 |
| Body | 3196 | Not defined | CC | 2 |
| Body | 3196 | Not defined | NC | 1 |
| Body | 3196 | Not defined | SA | 1 |
| Body | 3223 | Not defined | README | 1 |
| Body | 3251 | Defined again | IRB | 4 |
| Body | 3267 | Not defined | LLM | 5 |
