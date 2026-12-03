# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the exact target fields to the actual completed-panel `execution_topology_sha256`. No such topology digest exists for this panel (see Review Panel Provenance).

## Manuscript Information

- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Manuscript ID**: paper A (anonymised ICLR 2027 build; panel `paperA-2026-12-03-iclr`)
- **Target venue**: ICLR 2027, main conference track, full research paper (author-confirmed)
- **Criteria binding**: `criteria_binding_unavailable`. No criteria manifest was resolved, and all five seat Phase 1 cards disclose this. Nothing in this letter claims conformance with formal ICLR 2027 review criteria. Seats judged against the venue's general standards (soundness, presentation, significance, originality, reproducibility) and the 9-page main-text limit.
- **Submission Date**: not supplied
- **Decision Date**: 2026-12-03
- **Review Round**: Round 1 (simulated pre-submission panel, `reviewer_full` mode, sprint contract `reviewer/reviewer_full/v2`)

## Review Panel Provenance (#540/#740)

**Carrier state: invalid — `absent`.** No replay-valid `review-panel-provenance/1.0` artifact exists for this panel. The dispatcher wrote `provenance_input.json`, but the builder and replay validator `scripts/review_panel_provenance.py` could not be used: it pins `CONTRACT_SHA256 = e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`, which matches no shipped file. The contract actually used (`contract.json`, byte-identical to the plugin's `shared/contracts/reviewer/full.json`) has SHA-256 `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2`, and that is the hash recorded in the input. No hash was altered to make the builder accept the input. The artifact SHA-256, normalized-manifest SHA-256 and execution-topology SHA-256 therefore do not exist and are not shown.

- **Typed artifact**: none (carrier `invalid`, reason `absent`)
- **Input manifest (not replay-validated)**: `provenance_input.json`, `panel_id: paperA-2026-12-03-iclr`, `contract_sha256: d3bb7ff9…3f987e2`
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

Carrier axes, as the protocol requires when the artifact is missing:

| Provenance axis | Validated carrier status |
|---|---|
| Role-separated | `unknown` |
| Within-panel invocation-context separation | `unknown` |
| Blind to peer outputs | `unknown` |
| Model-family distinct | `unknown` |
| Provider distinct | `unknown` |
| Human-reviewer distinct | `unknown` |

Dispatcher-recorded seat observations, copied from `provenance_input.json` without inference. They are **not replay-validated**.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-a9d107e5c17d3ff5b | false | claude | anthropic | null |
| R1 | methodology | model | subagent-ad090c6af909298bc | false | claude | anthropic | null |
| R2 | domain | model | subagent-a3ada75f2f9011e0b | false | claude | anthropic | null |
| R3 | perspective | model | subagent-a6862158b986867b7 | false | claude | anthropic | null |
| DA | da | model | subagent-aa33077f05cbc8feb | false | claude | anthropic | null |

Axis values that the protocol's closed rules would give for these recorded observations. They are shown for transparency; they are **not validated** and do not replace the `unknown` carrier values above.

| Provenance axis | Value under the protocol rules (unvalidated) | Basis in the recorded input |
|---|---|---|
| Role-separated | `true` | Five distinct recorded role IDs |
| Within-panel invocation-context separation | `true` | Five distinct recorded context IDs, scope `within_panel_attempt_only` |
| Blind to peer outputs | `true` | Every seat records `peer_outputs_visible: false` |
| Model-family distinct | `false` | All five seats are model-executed with family `claude` |
| Provider distinct | `false` | All five seats record provider `anthropic` |
| Human-reviewer distinct | `false` | All seats are `model`, no human reviewer ID |

- **Binary independence claim**: Not computed. Role separation shows only that the roles were separated. The panel is not described as independent.
- **Correlated-error disclosure** (`same_model_family`, required by the recorded model-family observation): "All model-executed review seats used one model family; role separation does not remove correlated-error risk." Because the carrier is invalid, the family-unknown disclosure also applies: "Model-family provenance is incomplete; cross-family separation is unknown, so correlated-error risk cannot be ruled out." In practice, agreement among the five seats is agreement among five role-prompted Claude contexts, not among independent reviewers. Shared blind spots are possible, and no human reviewer took part.
- **Disclosed rerun (domain seat, R2).** The first domain-seat attempt passed Phase 1, but its Phase 2 failed the conformance lint (FINDING-GRAMMAR: H4 sections after the last `W` finding). That attempt was archived under `failed_attempts/`. It was not read for this synthesis and is excluded from it. The R2 card used here is a second attempt, Phase 1 and Phase 2, in context `subagent-a3ada75f2f9011e0b`. Two limits follow:
  1. `fresh_context` is scoped `within_panel_attempt_only`, so nothing here shows that the second context was new relative to the failed attempt, or that it did not see the first attempt's output. `provenance_input.json` does not record this.
  2. `sprint_contract_protocol.md` §5 allows a Phase 2 retry only in the multi-dissent case, and §5/§6 otherwise mark the seat unusable, which leads to `[PANEL-SHRUNK]`. A full Phase 1 + Phase 2 rerun of a seat whose first Phase 2 failed lint is outside that allowance. The synthesizer has no authority over panel usability. This synthesis was run on the dispatcher's instruction, and the deviation is disclosed here for the orchestrator and the author.
- **Cross-model decision check**: not run. `ARS_CROSS_MODEL` is unset, so no blind cross-model comparison took place.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript "Which Interventions Keep a Conditional Flow on Its Training Set?" for simulated review against ICLR 2027 (main track). The manuscript was reviewed by five role-separated review seats: a Journal-Fit Reviewer, three peer-review roles (methodology, domain, perspective) and a Devil's Advocate. Their execution provenance is reported above and is not reduced to a binary independence claim. All five seats were the same model family.

### Decision: Major Revision

The sprint contract's mechanical engine decides; no qualitative matrix is applied on top of it.

**Step 1 — role-scoped scoring matrix** (only assessed eligible scores count):

| Dimension | Priority | Eligible roles | Assessed scores | Verdict (worst) |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | methodology = warn | warn |
| D2 domain_accuracy | mandatory | domain | domain = warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | da = warn; methodology = warn | warn |
| D4 cross_disciplinary_relevance | high | perspective | perspective = warn | warn |
| D5 writing_and_structure | normal | eic | eic = warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | eic = warn | warn |

No seat declared `block` or `block_class: fatal`, no eligible seat abstained, and every dimension has at least one assessed eligible seat.

**Step 2 — failure conditions:**

| Condition | Severity | Quantifier | Expression | Fired | Reason |
|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block | false | no fatal block on D1, D2, D3 or D6 |
| F2 | 90 | any | any mandatory dimension scores 'block' | false | no block anywhere |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse | **true** | D1 (n=1, owner warn), D2 (n=1, owner warn), D3 (n=2, both warn), D6 (n=1, owner warn): four mandatory dimensions meet the majority test, and four is at least two |
| F4 | 60 | any | any high-priority dimension scores 'block' | false | D4 is warn |
| F5 | 40 | any | any dimension scores 'warn' or worse | **true** | every dimension is warn |
| F0 | 10 | all | every dimension scores 'pass' | false | no dimension passes |

**Step 3 — precedence:** of the fired conditions F3 (70) and F5 (40), F3 has the higher severity, so its action applies. The DA's `#### CRITICAL` table has no rows (checked directly in `da.phase2.md`), so the adjudication list is empty and no DA-versus-accept marker is required.

```text
dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

### Consensus Analysis

Consensus is counted per sub-claim (Step 1b inventory, Part 3) over the four non-DA scoring seats: Journal-Fit Reviewer (EIC), R1 methodology, R2 domain and R3 perspective. A seat that did not speak to a sub-claim is counted as silent, never as agreeing.

#### Points of Agreement (Consensus)

- **[CONSENSUS-4]**: none.
- **[CONSENSUS-3]**: none. SC-2 (the headline needs a scope qualifier) is raised by three seats, but the EIC rates it at a materially different severity from R2 and R3, so it is a SPLIT (Disagreement 1).
- **Corroborated findings (two seats, no conflict)**:
  - SC-1: the practical significance of the exact-field results is not established for ICLR readers (EIC W1, R3 W1; both Major).
  - SC-14: the positive-prior, Gaussian-label-noise regime is not justified as a stand-in for hard-conditioned CFG and composition training (R2 W1, R3 W2; both Major).
  - SC-7: the learned-network evidence is incomplete and thinly reported (EIC W6, R1 W6; both Minor).
- **Single-reviewer findings**: all other sub-claims (Part 3 inventory). They are retained and judged against their anchored evidence. None carries a consensus label.
- **Shared assessment of strengths** (not a weakness sub-claim, so no label applies). All four scoring seats credit:
  - candid positioning against the closest 2026 work (EIC S1, R2 S1);
  - scope stated in the main text (R2 S4, R3 S1);
  - honest reporting of the negative learned-network results (EIC S5, R3 S4);
  - the sharp closed-form threshold wc = 1/sinh²B (EIC S3, R1 S2, R2 S3, R3 S3).

  R1 checked the proofs of Thms 5.1–5.4 and Prop 5.5 line by line and found no gap between statement and proof (R1 Summary). R1 also independently reproduced Table 15 at B = 1 (R1 S4).

#### Points of Disagreement

**Disagreement 1: How serious the unqualified headline claim is (SC-2)**
- **EIC view**: the bold Contribution 1 label "Composition is where the exact field leaves its training set" omits the positive-prior qualifier. This is a sentence-level fix, rated Minor (EIC W2).
- **R2 / R3 view**: the same sentence is the visible symptom of a regime mismatch. CFG and composition are trained under hard conditioning, where by Eq. (11) a two-field average already blends. R2 rates this Major (R2 W1) and so does R3 (R3 W2).
- **Disagreement type**: severity disagreement. All three agree that the problem exists and agree on the minimum remedy.
- **Editor's Resolution**: the item is a must_fix (roadmap R2) with transported severity major, and R2 W1 is the driving finding.
- **Resolution Rationale**: whether the modelling regime matches practice is the domain seat's competence (expertise first), and R3 corroborates it independently from practice. The EIC's Minor rating concerns the label alone. The EIC does not dispute the regime point; its own W2 quotes Eq. (11). The headline fix and the regime justification (SC-14, roadmap R5) are kept as separate items, because a qualifier sentence alone does not settle SC-14.

**Disagreement 2: How serious the missing proof mechanisms in the main text are (SC-3)**
- **EIC view**: the main text has no proof idea for Thm 5.4 and relies on the appendix for intuition. Because ICLR reviewers need not read appendices, this is Major (EIC W3).
- **R1 view**: the barrier argument (Thm 5.3) and the Lyapunov–Perron graph (Thm 5.4) are not sketched in the main text, so the main text alone cannot carry a soundness check. R1 rates this Minor (R1 W7).
- **Disagreement type**: severity disagreement. The remedies are compatible: add three to six sentences of proof idea after Thms 5.3 and 5.4.
- **Editor's Resolution**: must_fix (roadmap R3), transported severity major, with EIC W3 as the driving finding.
- **Resolution Rationale**: main-text sufficiency within the 9-page format is a presentation and venue-fit question, which falls in the EIC-owned dimensions D5 and D6 (expertise first). R1's Minor rating follows from R1 having verified soundness from the appendix, which is a different question from what the 9 pages carry. The DA independently records the same dependence on the appendix as a minor issue.

**Disagreement 3: Whether what remains after the authors' own credit to prior work is enough (originality)**
- **EIC view**: the remaining contribution (conjunction blend with exact threshold, spectral criterion, sign rule, extension to mixing measures and bounded-variation schedules) is enough for a main-conference theory paper. The composition results carry it (EIC, D6 originality MEETS; Detailed Comments, Originality).
- **R2 view**: the dichotomy and the sign rule are new statements, but the mechanism is a known pitchfork-type loss of stability at a tie (R2, Contribution to the field; W3).
- **DA view**: the reweighting half largely follows from prior convergence results, and the new blend result reduces to a scalar tanh profile (DA M4, Major). The DA is outside the consensus count.
- **Disagreement type**: perspective difference on significance. No seat disputes that the theorems are correct.
- **Editor's Resolution**: originality is not treated as a blocking issue. The DA's remedy, an explicit argument for why mixtures, bounded-variation schedules and the general-position case are non-trivial, is compatible with EIC W5 and R2 W3 and is adopted as should_fix S24.
- **Resolution Rationale**: the evidence on the cards supports novelty of the signed-combination statements: EIC S3, R2 S3, and R1 S2–S3 on the rigour of the threshold and the spectral classification. The DA's challenge concerns how much the contribution weighs, not whether it exists, and the venue-fit owner (EIC) assessed that weight as sufficient. The disagreement is recorded rather than resolved by confidence labels. D6 is warn on significance, not on originality.

**Disagreement 4: Overall seat recommendations**
- EIC Major (confidence 4), R1 Minor (4), R2 Major (4), R3 Major (3). The DA gives findings only.
- **Disagreement type**: perspective difference. R1 judged the mathematics and computational verification and, by its configuration card, does not judge relevance to practice. Every R1 weakness concerns wording or the reach of the numerics, and R1 states that "none of this affects a proved statement".
- **Editor's Resolution**: under the sprint contract the seat recommendations are signals only. The decision comes from F3, and R1's own D1 and D3 warns are among the inputs that fire it. No confidence number was used to weight, include or exclude any seat.

### Decision Rationale

The decision is Major Revision because failure condition F3 fired: four mandatory dimensions (D1, D2, D3, D6) score warn under the majority quantifier, and F3 outranks F5. No seat found a block or a fatal flaw. R1 checked the proof chain and found it sound (R1 Summary, S1–S3). R1 also reproduced the one-dimensional basin probabilities, and the DA confirmed both the threshold slope and Prop 5.5(b) numerically. The theorems as stated are not in question.

What drives the revision is the bridge between these exact-field theorems and the claims the paper makes for ICLR readers. Three seats, approaching from venue fit, domain fidelity and privacy practice, reach the same gap:
- The EIC (W1) and R3 (W1) find the practical significance unearned.
- R2 (W1) and R3 (W2) find the positive-prior regime unjustified against how CFG and composition are trained.
- The DA (M1–M3) argues that, given Prop D.1 and Table 2, the dichotomy has no demonstrated predictive content for any trained sampler.

The EIC (W3) and R1 (W7) add that the 9-page main text cannot carry the soundness of Thms 5.3–5.4 without the appendix.

These are repairable. Each comes with a choice between new evidence and a sharper scope (R1, R5, R6), or is a presentation change (R2–R4), so Reject is not warranted. Minor Revision is not available either: the contract's F3 action is major revision, and the required changes reach the framing of the contribution, the regime justification and the allocation of main-text space, all of which need re-review. Disagreements 1–2 were resolved by expertise ownership; Disagreement 3 is recorded as a perspective difference about significance. The DA raised no CRITICAL finding. Because all five seats were Claude contexts, the convergence on the bridge gap is agreement among same-family reviewers, not independent confirmation.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | Practical significance for ICLR readers is not established: no bridge from the exact field to trained or deployed samplers | EIC (W1), R3 (W1); DA M1, M3 | `text: §1 l.110 "do not estimate B for any deployed sampler"` | R1, R6 |
| R2 | Headline and taxonomy depend on the positive-prior regime, which is not justified against hard-conditioned CFG and composition | R2 (W1), R3 (W2), EIC (W2); DA M2 | `text: §1 Contributions, l.051 "Composition is where the exact field leaves its training set."` | R2, R5 |
| R3 | The 9-page main text cannot carry the soundness and evidence of Thms 5.3–5.4 without the appendix | EIC (W3), R1 (W7) | `text: Appendix A l.794 "This appendix holds discussion, figures and tables that the conference version moves out of the main"` | R3, R4 |

---

## Part 2: Revision Roadmap

> Rows follow immutable source order: seat order EIC, R1, R2, R3, DA, then finding order within each seat. `R<n>` and `S<n>` are transport references, not ranks or a work order. Severity, evidence anchor and confidence are transported from the driving finding. Confidence is a self-reported scope disclosure only. No block manifest was bound to this panel, so proposed targets are given as manuscript locators. The closed `revision-roadmap/1.0` machine core, with exact block ids, and the author-triage sidecar are left to `scripts/revision_roadmap.py` downstream.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|--------------|--------------|----------|-----------------|------------|--------|------------------|------------|---------------------|
| R1 | Establish the significance bridge from the exact field to practice: either a quantitative link (B estimate vs. wc for a trained conditional model, or a learned conjunction at image scale with a replication metric) or an explicit reframing as a structural result about the regression target | SC-1 | major | `text: §1 l.110 "do not estimate B for any deployed sampler"` | 4 — EIC core expertise (ICLR significance); R3: 4 | EIC (W1); R3 (W1); DA M3 corroborates | must_fix | other (`surface_id: new_data_or_section`): new_data in §7/App. F (CIFAR-10 U-Net conjunction or B estimate), or section §1 "What this means in practice" + §9 | evidence_gap_remains → claim: §1 practical-significance paragraph |
| R2 | Attach the positive-prior scope qualifier to the Contribution 1 headline (and keep identical wording in the conclusion, Fig. 1/Table 1 captions) | SC-2 | major (driving R2 W1; EIC W2 rated minor; SPLIT arbitrated, Disagreement 1) | `text: §1 Contributions, l.051 "Composition is where the exact field leaves its training set."` | 4 — R2 direct expertise in CFG training practice; EIC: 4; R3: 4 | R2 (W1); R3 (W2); EIC (W2) | must_fix | sentence: §1 Contribution 1 heading; §9 conclusion | claim_scope_unsupported → claim: §1 Contribution 1 |
| R3 | Add main-text proof ideas for Thm 5.3 (moving barrier, cubic barrier at w = wc) and Thm 5.4 (blow-up coordinates, profile ODE, Lyapunov–Perron graph) | SC-3 | major (driving EIC W3; R1 W7 rated minor; SPLIT arbitrated, Disagreement 2) | `text: Appendix A l.794 "This appendix holds discussion, figures and tables that the conference version moves out of the main"` | 4 — EIC (ICLR presentation norms); R1: 4 | EIC (W3); R1 (W7) | must_fix | section: §5.3–§5.4 | reader_traceability_reduced → section: §5.3–§5.4 |
| R4 | Bring the mechanism figure (Fig. 3 or compact version) and the main empirical evidence for §7 into the main text; make room by compressing §5.1–5.2 | SC-4 | major | `text: Appendix A l.794 "This appendix holds discussion, figures and tables that the conference version moves out of the main"` | 4 — EIC (ICLR presentation norms) | EIC (W3) | must_fix | section: §5.1–5.2 (compress), §5.5, §7 | reader_traceability_reduced → section: §7 |
| R5 | Justify the positive-prior (Gaussian label-noise, identifying-label) regime as a stand-in for hard-conditioned CFG/composition, or delimit it in title/abstract/contributions; ideally analyse the conjunction under hard conditioning with per-class supports | SC-14 | major | `text: §1 l.045 "under hard conditioning (h = 0), the regime in which classifier-free"` | 4 — R2 direct expertise; R3: 4 | R2 (W1); R3 (W2); DA M2 corroborates | must_fix | section: §1 + Table 1 caption (minimum); re_analysis: hard-conditioning conjunction (preferred) | claim_scope_unsupported → claim: Table 1 intervention map |
| R6 | Close or rescope the logical bridge "the exact field is the object a trained network is fitted to, so the answer says which interventions change what the model is asked to produce": supply a finite-cutoff / near-exact-field statement, or restate the question as one about the exact field only | — (DA M1) | major | `text: Section 1, line 036 "The exact field is the object a trained network is fitted to"` | 4 — DA read main text and §6, checked scope of Prop D.1 | DA (M1) | must_fix | section: §1 introduction and title question; §6 | claim_scope_unsupported → claim: §1 motivating inference |

#### Required Item Details

**R1: Significance bridge to practice**
- **Problem**: every positive result concerns an object that the paper's own trained networks do not reach (Table 2; Prop D.1). B is not estimated for any deployed sampler, and the practical paragraph is mostly a list of what does not follow.
- **Source**: EIC W1 ("Significance for ICLR readers is under-argued"); R3 W1 ("no learned composition at image scale"); DA M3 corroborates.
- **Requirement**: choose one. (a) Give a quantitative bridge: estimate B for a trained conditional model and place common guidance strengths relative to wc, or run the Thm 5.3 conjunction with the already-trained CIFAR-10 U-Net and report the fractions near the pair midpoint, near either record and elsewhere. (b) Reframe the contribution in §1 and §9 as a structural result about the regression target, and argue why that target matters.
- **Acceptance criteria**: The main text either reports one practice-facing measurement or estimate relating trained-model behaviour to wc, or states the contribution explicitly as an exact-field characterisation with no unqualified practice claim remaining in §1 or §9.

**R2: Headline scope qualifier**
- **Problem**: the Contribution 1 heading states "Composition is where the exact field leaves its training set" without the positive-prior qualifier. Under hard conditioning a two-field average already blends (Eq. 11).
- **Source**: R2 W1, R3 W2, EIC W2 (arbitrated in Disagreement 1).
- **Requirement**: attach the qualifier to the heading, for example "With positive priors, composition is the only intervention in this map that leaves the training set" (EIC W2 suggestion). Use the same wording in the conclusion and in the Fig. 1 and Table 1 captions.
- **Acceptance criteria**: Every main-text statement of the headline claim carries the positive-prior (label-noise) scope qualifier.

**R3: Main-text proof ideas for Thms 5.3 and 5.4**
- **Problem**: the main text has no sketch of the barrier argument (Thm 5.3) or of the blow-up and Lyapunov–Perron construction (Thm 5.4), and these are where the proofs depart from the shared template.
- **Source**: EIC W3; R1 W7 (absence anchor: main-text §§4–5).
- **Requirement**: after Thms 5.3 and 5.4, add three to six sentences summarising the moving and cubic barriers, and the blow-up coordinates, profile ODE and Lyapunov–Perron graph that give an open basin at a sink.
- **Acceptance criteria**: A reader of the 9-page main text can identify the proof mechanism of Thm 5.3 and of Thm 5.4 without opening the appendix.

**R4: Intuition and evidence in the main text**
- **Problem**: the mechanism figure (Fig. 3), the hero figure (Fig. 2), the eigenvalue picture (Fig. 4), the sign-rule table (Table 6) and the spectral and stress-test tables are all appendix-only. §7 is a set of pointers.
- **Source**: EIC W3; the DA's minor issue on appendix-only objects corroborates.
- **Requirement**: move Fig. 3 (or a compact version) and the key evidence for §7 into the main text. Free space by compressing §§5.1–5.2, as EIC W5 suggests (S2).
- **Acceptance criteria**: The main text contains the mechanism figure and at least one evidence figure or table that §7 relies on, within the 9-page limit.

**R5: Justify or delimit the positive-prior regime**
- **Problem**: every blend result and every keep-the-atoms result needs strictly positive priors on a common support. CFG and composition are trained under hard conditioning with condition dropout and shared labels, which give different supports, and the paper offers no argument that its regime is a meaningful stand-in.
- **Source**: R2 W1; R3 W2; DA M2 corroborates.
- **Requirement**: add a main-text paragraph that justifies the regime (for example by mapping it to conditioning augmentation or noised conditioning) or delimits it in the title, abstract and contribution list. State in the Table 1 caption which regime the map covers. Preferably also analyse or compute the conjunction for class conditionals with different supports under hard conditioning (R2 Q1, R3 Q2, DA M2).
- **Acceptance criteria**: The main text states which training regime the positive-prior assumption corresponds to and what is known about the hard-conditioning conjunction, or explicitly limits the headline to label-noise conditioning.

**R6: The exact-field-to-model inference**
- **Problem**: the introduction infers from "the exact field is the object a trained network is fitted to" that the answer says which interventions change what the model is asked to produce. That inference needs some continuity of the endpoint law in the field. Prop D.1 shows that endpoint atoms are destroyed by every regular approximation, and no finite-cutoff bound is given.
- **Source**: DA M1. It relates to EIC W1 and R3 W6 but is a distinct logic-chain sub-claim.
- **Requirement**: either prove a quantitative near-tie mass statement for approximate fields at a positive cutoff, or rescope the introduction (and, if needed, the title question) so that it is explicitly about the exact field.
- **Acceptance criteria**: The introduction no longer infers model-level conclusions from exact-field atoms without a stated continuity or finite-cutoff result, or the inference is explicitly marked as limited to the exact field.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|--------------|--------------|----------|-----------------|------------|--------|------------------|------------|---------------------|
| S1 | Disambiguate the overloaded symbol B; add a notation box; split the abstract into plain sentences | SC-5 | minor | `equation: Eq. (18) compared with the Thm 5.3 setting B = u0 ℓ/h²` | 3 — EIC general presentation | EIC (W4) | should_fix | section: §3, abstract | interpretive_ambiguity_remains → section: §3 |
| S2 | Compress Thms 5.1–5.2 into one theorem with parts; reallocate space to the new composition results | SC-6 | minor | `text: §5.2 heading "GUIDANCE AND ANY TWO FIELDS KEEP THE ATOMS"` | 3 — EIC editorial judgement | EIC (W5) | consider | section: §5.1–5.2 | reader_traceability_reduced → section: §5.1–5.2 |
| S3 | Complete or drop the d = 8/32 learned grid; report unfinished/diverged runs in the caption; replace population SD with an interval | SC-7 | minor | `text: §8 l.471 "of 27 runs in d = 8 and 32 finished"` | 3 — EIC fit perspective; R1: 3 | EIC (W6); R1 (W6) | should_fix | new_data: App. F learned-composition grid (or section: §8 drop claim) | evidence_gap_remains → table: Table 2 |
| S4 | Confirm submission status/timeline; mark changes if a discussion-period revision; rename the impact statement to the venue convention | SC-8 | minor | `text: Appendix F l.3868 "cifar_offatom_midpoints_20261125/"` | 2 — EIC lacks exact ICLR 2027 rules | EIC (W7) | consider | other (`surface_id: submission_metadata`): statements after §9 | editorial_conformance_unmet → manuscript: statements section |
| S5 | Certify the spectral-configuration sink test (trapping ball from Step 4 constants) or enlarge samples; state that simplex rows at 1.1 and 2 wc do not test the theorem | SC-9 | minor | `table: Table 14 (Appendix F.2), simplex rows at w = 1.1 wc and 2 wc` | 4 — R1 core expertise | R1 (W1) | should_fix | re_analysis: App. F.2 spectral checks | evidence_gap_remains → table: Table 14 |
| S6 | Bound the off-pair remainder after the CIFAR-10 two-atom handoff, or report sources within that shift of the basin boundary; label the single-atom retention rule as heuristic | SC-10 | minor | `text: Appendix F.2, "Guided label averaging on CIFAR-10", "we approximate the remaining field by the two-atom field"` | 4 — R1 core expertise | R1 (W2); DA minor issue corroborates | should_fix | re_analysis: App. F.2 CIFAR-10 basins | method_reproducibility_unresolved → table: CIFAR-10 basin fractions (App. F.2) |
| S7 | Restrict "exactly when w > wc" to N = 2 (state the dimension reduction); elsewhere write "w > wc positive, w < wc zero, w = wc open" | SC-11 | minor | `text: Appendix A.3, Table 6, Conjunction row "yes, exactly when w > wc (13)"` | 5 — R1 core expertise | R1 (W3) | should_fix | sentence: Table 6 row; §5.3 | claim_scope_unsupported → table: Table 6 |
| S8 | Say which computations use proof-derived stopping rules and which use finite-time proxies; drop or qualify "agree with every theorem" | SC-12 | minor | `text: Section 1, "What this means in practice", "its blend basins were computed with stiff integrators and"` | 5 — R1 direct comparison with App. F.2 | R1 (W4); DA minor issue corroborates | should_fix | sentence: §1 practice paragraph; §7 opening | claim_scope_unsupported → section: §7 |
| S9 | Add the caveat that along the guidance parameter w nonhyperbolic profiles occur at the threshold values themselves | SC-13 | minor | `text: Section 5.4 "Nonhyperbolic profiles are non-generic in the priors"` | 4 — R1 core expertise | R1 (W5) | should_fix | sentence: §5.4 | interpretive_ambiguity_remains → claim: §5.4 genericity statement |
| S10 | State that the blend is a property of conjunctions of conflicting conditions; relate to projective composition; report sensitivity to the per-pair h | SC-15 | minor | `equation: Eq. (17), §5.5, l.380–386` | 4 — R2 | R2 (W2) | should_fix | section: §5.5; App. F.2 | interpretive_ambiguity_remains → claim: §5.5 conjunction identification |
| S11 | Position wc as a symmetry-breaking (pitchfork) bifurcation of the tie in the main text and state what is new relative to Raya & Ambrogioni (2023), Biroli et al. (2024) | SC-16 | minor | `text: §5.3, l.330 "The effect does not rely on symmetry"` | 4 — R2 | R2 (W3) | should_fix | sentence: §5.3 | reader_traceability_reduced → section: §5.3 |
| S12 | Add and position against Pavasovic et al. (2025), Garipov et al. (2023), Hinton (2002) | SC-17 | minor | `absence: §2 and Appendix A.2 related work — expected high-dimensional CFG theory and the original product-of-experts and compositional-sculpting references; checked main-text §2, Appendix A.2, the reference list` | 4 — R2 | R2 (W4) | should_fix | section: §2, App. A.2 | reader_traceability_reduced → section: §2 |
| S13 | Add "covered by / not covered" rows to Table 1 for condition annealing (CADS), state-dependent weights, autoguidance | SC-18 | minor | `table: Table 1, l.070–090` | 3 — R2 | R2 (W5) | consider | section: Table 1 | claim_scope_unsupported → table: Table 1 |
| S14 | Re-check the three-field novelty claim and the division of credit for Thm 5.2 against Liu & Zuazua (2026) v2 (29 Oct 2026); cite the version in the main text | SC-19 | minor | `text: §1 Contributions, l.096 "new are arbitrary mixing measures and bounded nonnegative schedules of bounded variation"` | 2 — R2 saw only the v2 abstract | R2 (W6) | should_fix | sentence: §1 Contribution 3 | claim_scope_unsupported → claim: §1 novelty statement |
| S15 | Relate "intervention", "blend", "profile", "label averaging" to standard field usage (glossary in §3) | SC-20 | minor | `text: §5, l.207 "This section asks which modifications of the exact field keep the endpoints on the training atoms."` | 4 — R2 | R2 (W7) | consider | section: §3 | interpretive_ambiguity_remains → section: §3 |
| S16 | Restate the 2z − aᵢ / "call a blend new" remark as an explicit threat model (criterion-dependent; perceptual/descriptor tests; adversary knowledge), scoped to the exact field | SC-21 | minor | `text: §1 line 111 "call a blend new, yet an exact midpoint z of"` | 5 — R3 core expertise | R3 (W3); DA minor issue corroborates | should_fix | sentence: §1 practice paragraph | claim_scope_unsupported → claim: §1 privacy remark |
| S17 | Drop the "auditors" audience or specify it as an internal data holder using the exact field as worst-case reference | SC-22 | minor | `text: §1 line 038 "theorists of memorisation and to auditors who can evaluate the exact field"` | 4 — R3 | R3 (W4) | should_fix | sentence: §1 | claim_scope_unsupported → claim: §1 audience statement |
| S18 | In the Broader Impact statement, note that these knobs reduce copying empirically in trained models and that the exact-field result locates the source of that reduction | SC-23 | minor | `text: Appendix A.1 line 806 "Under the exact field, these knobs carry no guarantee against replication."` | 4 — R3 | R3 (W5) | consider | sentence: Broader Impact statement | interpretive_ambiguity_remains → section: Broader Impact statement |
| S19 | State in §1 or §6 that atomless endpoint laws are compatible with arbitrarily close replication; δ-ball occupancy is the relevant measure | SC-24 | minor | `text: §1 line 040 "atoms at all, neither at training examples nor at blends"` | 4 — R3 | R3 (W6) | should_fix | sentence: §1 or §6 | interpretive_ambiguity_remains → claim: Prop D.1 reading in §1 |
| S20 | Label Table 9 as label-noise sampling only; report hull-proximity samples with a copy-detection descriptor or a nearest-neighbour panel | SC-25 | minor | `table: Table 9, Appendix F.1` | 4 — R3 | R3 (W7) | consider | re_analysis: App. F.1 Table 9 | evidence_gap_remains → table: Table 9 |
| S21 | State that with fixed-step explicit samplers the exact composite ends at training atoms in the tested configurations | SC-26 | minor | `text: §1 line 106 "fixed-step explicit schemes leave the attracting tie and do not reach"` | 3 — R3, relying on the authors' appendix | R3 (W8) | should_fix | sentence: §1, Broader Impact | interpretive_ambiguity_remains → claim: §1 fixed-step sentence |
| S22 | Add the inversion B ≥ asinh(1/√w) and say what plays the role of B for text/class conditioning | SC-27 | minor | `text: §1 line 110 "do not estimate B for any deployed sampler"` | 4 — R3 | R3 (W9) | consider | sentence: §1 practice paragraph | reader_traceability_reduced → claim: §1 statement on B |
| S23 | Label the tie-centred input columns of Table 2 as oracle / positive-control columns | SC-28 | minor | `table: Table 2` | 4 — R3 | R3 (W10); DA M3 corroborates | should_fix | sentence: Table 2 header and caption | interpretive_ambiguity_remains → table: Table 2 |
| S24 | Argue why arbitrary mixing measures and bounded-variation schedules are non-trivial extensions of the fixed-strength convergence results, and what the general-position case adds beyond the scalar two-atom profile | — (DA M4) | major | `text: Section 1, line 096 "this follows from Jiang & Ma (2026) with Liu & Zuazua (2026)"` | 3 — DA judgement of significance | DA (M4) | should_fix | section: §1 Contribution 3; §5.2 | claim_scope_unsupported → claim: §1 Contribution 3 |

DA MAJOR M2 and M3 have no rows of their own. Their substance is carried by R5 (M2) and by R1 and S23 (M3), and they are cited as corroboration there.

### Source-Traceability Checklist

> Immutable source order, not a work order. You record `will_address`, `wont_address` or `not_on_point` later at the separate author-adjudication checkpoint. A decline stays visible and unresolved.

- [ ] R1 — obligation `must_fix`: build the significance bridge (quantitative link to trained samplers) or reframe as an exact-field structural result
- [ ] R2 — obligation `must_fix`: put the positive-prior qualifier on every statement of the headline
- [ ] R3 — obligation `must_fix`: add main-text proof ideas for Thms 5.3 and 5.4
- [ ] R4 — obligation `must_fix`: move the mechanism figure and the key §7 evidence into the main text
- [ ] R5 — obligation `must_fix`: justify or delimit the positive-prior regime against hard-conditioned CFG/composition
- [ ] R6 — obligation `must_fix`: close or rescope the inference from exact field to what a model is asked to produce
- [ ] S1 — obligation `should_fix`: disambiguate B; add a notation box; simplify the abstract
- [ ] S2 — obligation `consider`: compress Thms 5.1–5.2
- [ ] S3 — obligation `should_fix`: complete or drop the d = 8/32 grid; use intervals
- [ ] S4 — obligation `consider`: confirm the submission timeline and the statement naming
- [ ] S5 — obligation `should_fix`: certify the spectral sink test; flag the uninformative simplex rows
- [ ] S6 — obligation `should_fix`: bound the CIFAR-10 handoff remainder
- [ ] S7 — obligation `should_fix`: restrict "exactly when" to the proved setting
- [ ] S8 — obligation `should_fix`: say which computations use proof-derived stopping rules; qualify "every theorem"
- [ ] S9 — obligation `should_fix`: add the caveat on non-genericity along w
- [ ] S10 — obligation `should_fix`: frame the conjunction as a conflicting-conditions phenomenon; report sensitivity to h
- [ ] S11 — obligation `should_fix`: position wc as a symmetry-breaking bifurcation
- [ ] S12 — obligation `should_fix`: add the missing CFG-theory and composition references
- [ ] S13 — obligation `consider`: complete the Table 1 map
- [ ] S14 — obligation `should_fix`: re-check novelty against Liu & Zuazua v2
- [ ] S15 — obligation `consider`: add a terminology glossary
- [ ] S16 — obligation `should_fix`: state the privacy remark as an explicit threat model
- [ ] S17 — obligation `should_fix`: rescope the auditor audience
- [ ] S18 — obligation `consider`: reconcile the Broader Impact statement with the empirical copying literature
- [ ] S19 — obligation `should_fix`: atomless is not the same as non-replicating
- [ ] S20 — obligation `consider`: relabel Table 9 and add a copy-detection check
- [ ] S21 — obligation `should_fix`: state the fixed-step outcome (atoms)
- [ ] S22 — obligation `consider`: add the B ≥ asinh(1/√w) inversion
- [ ] S23 — obligation `should_fix`: label the Table 2 oracle columns
- [ ] S24 — obligation `should_fix`: argue the non-triviality of the extensions and of the general-position case

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`

### Response Letter Instructions

Please respond item by item using `templates/revision_response_template.md`. Include:
1. a response and revision description for each of R1–R6;
2. a response for each of S1–S24, either adopted or with the reason for not adopting;
3. change markup in the revised manuscript;
4. a table cross-referencing new pages and line numbers.

The revised manuscript will undergo another round of review.

### Closing

We encourage you to consider the reviewers' comments carefully and submit a substantially revised manuscript. The panel found the mathematics sound and the scoping unusually honest. The revision is about making the 9-page paper carry its own case and making sure every practice-facing sentence is earned by the evidence or explicitly scoped to the exact field.

Sincerely,
Editorial Synthesizer (simulated panel; not an ICLR decision)

---

## Part 3: Synthesis Record (Appendix)

### Step 1a — Reviewer Summary Matrix

| Dimension | Journal-Fit Reviewer (EIC) | R1 (Methodology) | R2 (Domain) | R3 (Perspective) |
|---|---|---|---|---|
| Overall recommendation (signal) | Major Revision | Minor Revision | Major Revision | Major Revision |
| Confidence / scope disclosure | 4; proof details and numerics not checked | 4; proofs checked line by line, CIFAR-10 and trained pipelines not rerun | 4; recent 2026 preprints checked at abstract level only | 3; proofs and dynamical-systems novelty outside scope |
| Contract scores | D5 warn, D6 warn | D1 warn, D3 warn | D2 warn | D4 warn |
| Key strengths | S1–S6 (positioning, Table 1 map, threshold, sign rule, honest negatives, reproducibility) | S1–S5 (template correct, sharp threshold incl. w = wc, uniform Lyapunov–Perron, careful 1-D numerics reproduced, formal vs. rigorous kept apart) | S1–S4 (positioning, score-sum vs PoE, new dichotomy/sign rule, scope stated) | S1–S4 (scope stated, DP remarks proportionate, testable hypothesis, negatives reported) |
| Key weaknesses | W1–W7 (→ Step 1b) | W1–W7 (→ Step 1b) | W1–W7 (→ Step 1b) | W1–W10 (→ Step 1b) |
| # of Questions | 4 | 3 | 5 | 4 |
| # of Minor Issues | 3 | 2 | 0 (none listed separately) | 2 |

Devil's Advocate: D3 warn; CRITICAL table empty; MAJOR M1–M4; four minor issues.

### Step 1b — Weakness Sub-Claim Inventory

Severity and confidence are transported from each seat's finding. `not-mentioned` means silence.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | significance / practice bridge | EIC | raised | W1, `text: §1 l.110 "do not estimate B for any deployed sampler"` | major | 4 |
| SC-1 | significance / practice bridge | R3 | corroborated | W1, `text: §1 line 034 "Since deployed models replicate training data (Carlini et al., 2023; Somepalli et al., 2023b)"` | major | 4 |
| SC-2 | headline lacks positive-prior qualifier | EIC | disputed (severity: minor) | W2, `text: §1 l.51 "Composition is where the exact field leaves its training set"` | minor | 4 |
| SC-2 | headline lacks positive-prior qualifier | R2 | raised | W1, `text: §1 Contributions, l.051 "Composition is where the exact field leaves its training set."` | major | 4 |
| SC-2 | headline lacks positive-prior qualifier | R3 | corroborated | W2, `text: §1 line 045 "under hard conditioning (h = 0), the regime in which classifier-free"` | major | 4 |
| SC-3 | main-text proof mechanisms of Thms 5.3/5.4 | EIC | raised | W3, `text: Appendix A l.794 "This appendix holds discussion…"` | major | 4 |
| SC-3 | main-text proof mechanisms of Thms 5.3/5.4 | R1 | disputed (severity: minor) | W7, `absence: main text Sections 4-5 — …` | minor | 4 |
| SC-4 | intuition and evidence only in appendix | EIC | raised | W3, same anchor | major | 4 |
| SC-5 | overloaded B / dense notation / abstract | EIC | raised | W4, `equation: Eq. (18) …` | minor | 3 |
| SC-6 | space allocated to the derivable half | EIC | raised | W5, `text: §5.2 heading …` | minor | 3 |
| SC-7 | learned evidence incomplete / reporting | EIC | raised | W6, `text: §8 l.471 "of 27 runs in d = 8 and 32 finished"` | minor | 3 |
| SC-7 | learned evidence incomplete / reporting | R1 | corroborated | W6, `text: Appendix F.2 "Of the 27 planned runs, 10 finished"` | minor | 3 |
| SC-8 | submission timeline / venue conventions | EIC | raised | W7, `text: Appendix F l.3868 …` | minor | 2 |
| SC-9 | spectral checks: uncertified proxy, uninformative rows | R1 | raised | W1, `table: Table 14 …` | minor | 4 |
| SC-10 | CIFAR-10 handoff unbounded | R1 | raised | W2, `text: Appendix F.2 … "we approximate the remaining field by the two-atom field"` | minor | 4 |
| SC-11 | "exactly when" beyond proved setting | R1 | raised | W3, `text: Appendix A.3, Table 6 …` | minor | 5 |
| SC-12 | main text overstates certification of numerics | R1 | raised | W4, `text: Section 1 … "its blend basins were computed with stiff integrators and"` | minor | 5 |
| SC-13 | genericity caveat along w | R1 | raised | W5, `text: Section 5.4 "Nonhyperbolic profiles are non-generic in the priors"` | minor | 4 |
| SC-14 | positive-prior regime not justified vs hard conditioning | R2 | raised | W1, same anchor as SC-2 (R2) | major | 4 |
| SC-14 | positive-prior regime not justified vs hard conditioning | R3 | corroborated | W2, same anchor as SC-2 (R3) | major | 4 |
| SC-15 | conjunction blend = conflicting conditions; tuned h | R2 | raised | W2, `equation: Eq. (17) …` | minor | 4 |
| SC-16 | bifurcation positioning absent from main text | R2 | raised | W3, `text: §5.3, l.330 …` | minor | 4 |
| SC-17 | missing CFG/composition references | R2 | raised | W4, `absence: §2 and Appendix A.2 …` | minor | 4 |
| SC-18 | Table 1 not a complete map | R2 | raised | W5, `table: Table 1, l.070–090` | minor | 3 |
| SC-19 | novelty vs Liu & Zuazua v2 unchecked | R2 | raised | W6, `text: §1 Contributions, l.096 …` | minor | 2 |
| SC-20 | nonstandard terminology | R2 | raised | W7, `text: §5, l.207 …` | minor | 4 |
| SC-21 | 2z − aᵢ remark lacks threat model | R3 | raised | W3, `text: §1 line 111 …` | minor | 5 |
| SC-22 | auditor audience holds the training set | R3 | raised | W4, `text: §1 line 038 …` | minor | 4 |
| SC-23 | "no guarantee against replication" misreadable | R3 | raised | W5, `text: Appendix A.1 line 806 …` | minor | 4 |
| SC-24 | atomless ≠ non-replicating | R3 | raised | W6, `text: §1 line 040 …` | minor | 4 |
| SC-25 | Table 9 does not bear on composition | R3 | raised | W7, `table: Table 9, Appendix F.1` | minor | 4 |
| SC-26 | fixed-step outcome is replication | R3 | raised | W8, `text: §1 line 106 …` | minor | 3 |
| SC-27 | wc vs realistic guidance scales | R3 | raised | W9, `text: §1 line 110 …` | minor | 4 |
| SC-28 | tie-centred input is an oracle | R3 | raised | W10, `table: Table 2` | minor | 4 |

All rows not listed are `not-mentioned`. Notes on decomposition:
- R3 W1 cites the unfinished d = 8/32 runs only as context for SC-1, so R3 is recorded as silent on SC-7's specific remedy.
- EIC W2 quotes Eq. (11) but asks only for the qualifier, so the EIC is recorded as silent on SC-14.
- R1 is silent on SC-1, SC-2 and SC-14, which its configuration card places out of scope.

### Step 1c — Surface-form parity

Each sub-claim was assessed on its anchored substance. SC-19 (R2 confidence 2) and SC-8 (EIC confidence 2) are tentative in wording but evaluable and are retained. No sub-claim was down-weighted or treated as more credible because of its phrasing, and none was judged unevaluable.

### Devil's Advocate handling

- **CRITICAL**: the `#### CRITICAL` table in `da.phase2.md` has a header row and no data rows. There are no DA CRITICAL IDs, so there is nothing to adjudicate, the adjudication list is `[]`, and the decision is not Accept, so no DA-versus-accept escalation arises.
- **MAJOR** (outside the consensus count, carried visibly):
  - M1 → must_fix R6.
  - M2 → corroborates R5.
  - M3 → corroborates R1 and S23.
  - M4 → should_fix S24, recorded in Disagreement 3.
- **DA minor issues** corroborate S8, S6, S16 and R4.

### Reviewer Report Summaries

**Journal-Fit Reviewer (EIC)** — Recommendation: Major Revision | Confidence: 4. Key point: the mathematics is a real, clearly scoped contribution, but the significance for ICLR readers is under-argued and the 9-page body leans on the appendix for intuition and evidence.

**Reviewer 1 (Methodology)** — Recommendation: Minor Revision | Confidence: 4. Key point: no gap between any theorem and its proof, and Table 15 was reproduced independently. Outside one dimension the numerics rely on uncertified proxies, and the main text overstates how certified they are.

**Reviewer 2 (Domain)** — Recommendation: Major Revision | Confidence: 4. Key point: positioning is accurate and the deltas are honest, but the positive-prior regime is not justified against hard-conditioned CFG and composition practice, and the bifurcation and CFG-theory context is missing from the main text.

**Reviewer 3 (Perspective)** — Recommendation: Major Revision | Confidence: 3. Key point: the scoping is candid, but the replication and audit framing is not earned: there is no image-scale learned composition, and the privacy remarks lack a threat model.

**Devil's Advocate** — Recommendation: N/A (findings only). Key challenge: no CRITICAL challenge. Its strongest MAJOR (M1) is that the atom-versus-blend dichotomy does not survive regular approximation (Prop D.1), so the exact-field answer has no demonstrated content for trained samplers unless it is rescoped or given a finite-cutoff result.

### Appendix: Full Reviewer Reports

The five complete seat reports are in the panel directory: `eic.phase2.md`, `methodology.phase2.md`, `domain.phase2.md`, `perspective.phase2.md`, `da.phase2.md`, with the matching `.phase1.md` pre-commitments.


## Dispatcher note: seat rerun

The domain seat (R2) was run twice. Attempt 1 passed Phase 1 but its Phase 2 failed the conformance lint (FINDING-GRAMMAR: H4 sections placed after the last W finding). It is archived unchanged in failed_attempts/ and excluded from synthesis. Attempt 2 ran in a new subagent context that wrote and linted a fresh Phase 1 before opening the manuscript; it was told the format constraint only, and was instructed not to open failed_attempts/ (instruction-level, not runtime-enforced). The protocol (sections 5/6) allows a Phase 2 retry only for multi-dissent; a full-seat rerun is outside that allowance, so this panel should be read as a dispatcher deviation, disclosed here, rather than a protocol-conformant round.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Lehman Pavasovic, K. et al. (2025) "Classifier-Free Guidance: From High-Dimensional Analysis to Generalized Guidance Forms" arXiv:2502.07849 | Found in an index |
| R2 | 2 | Garipov, T. et al. (2023) "Compositional Sculpting of Iterative Generative Processes" | Found in an index |
| R2 | 3 | Hinton, G. E. (2002) "Training Products of Experts by Minimizing Contrastive Divergence" | Found in an index |
| R3 | 1 | Webster, R. (2023) "A Reproducible Extraction of Training Images from Diffusion Models" arXiv:2305.08694 | Found in an index |
| R3 | 2 | Pizzi, E. et al. (2022) "A Self-Supervised Descriptor for Image Copy Detection" arXiv:2202.10261 | Found in an index |
| R3 | 3 | Somepalli, G. et al. (2023) "Understanding and Mitigating Copying in Diffusion Models" arXiv:2305.20086 | Found in an index |
| R3 | 4 | Ghalebikesabi, S. et al. (2023) "Differentially Private Diffusion Models Generate Useful Synthetic Images" arXiv:2302.13861 | Found in an index |
| R3 | 5 | Song, Y. et al. (2023) "Consistency Models" arXiv:2303.01469 | Found in an index |
| R3 | 6 | Carlini, N. et al. (2023) "Extracting Training Data from Diffusion Models" arXiv:2301.13188 | Found in an index |
| R3 | 7 | Liu, N. et al. (2022) "Composable Diffusion Models" arXiv:2206.01714 | DOI or arXiv ID not found, and no title match |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.


## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 35 of 35 findings from 5 reviewers: it marked 0 as contradicted, and 4 cannot be checked from the manuscript alone.

The judge also marked Reviewer 3 · W2, Reviewer 3 · W6, Reviewer 3 · W1 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

Dispatcher note: the judge ran as a separate subagent of the session model, instructed to read only checks/claims/prompt.md and write only checks/claims/reply.md; its tool access was restricted by instruction, not by the runtime.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 1080: ICML (the initials before its parentheses do not spell it)
- Body, line 5834: ROS2 (the initials before its parentheses do not spell it)
- Body, line 5918: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Defined after first use | ICLR | 81 |
| Body | 8 | Not defined | FLOW | 1 |
| Body | 8 | Not defined | KEEP | 3 |
| Body | 8 | Not defined | WHICH | 1 |
| Body | 9 | Not defined | ITS | 1 |
| Body | 9 | Not defined | ON | 2 |
| Body | 9 | Not defined | SET | 1 |
| Body | 154 | Not defined | MLP | 5 |
| Body | 181 | Not defined | WORK | 2 |
| Body | 206 | Not defined | AND | 6 |
| Body | 214 | Not defined | SETUP | 1 |
| Body | 257 | Not defined | EXACT | 3 |
| Body | 257 | Not defined | THE | 10 |
| Body | 275 | Not defined | ODE | 9 |
| Body | 332 | Not defined | FIELDS | 2 |
| Body | 340 | Not defined | PN | 31 |
| Body | 384 | Not defined | ATOMS | 3 |
| Body | 384 | Not defined | FIELD | 2 |
| Body | 436 | Not defined | ANY | 2 |
| Body | 436 | Not defined | TWO | 4 |
| Body | 493 | Not defined | CAN | 1 |
| Body | 493 | Not defined | LEAVE | 1 |
| Body | 552 | Not defined | IN | 2 |
| Body | 568 | Not defined | DL | 2 |
| Body | 568 | Not defined | PL | 64 |
| Body | 692 | Not defined | BLEND | 1 |
| Body | 692 | Not defined | NEEDS | 1 |
| Body | 692 | Not defined | REACH | 1 |
| Body | 692 | Not defined | TO | 2 |
| Body | 692 | Not defined | WHAT | 1 |
| Body | 712 | Not defined | CFM | 7 |
| Body | 734 | Not defined | RK4 | 15 |
| Body | 737 | Not defined | CIFAR | 23 |
| Body | 777 | Not defined | IMPACT | 1 |
| Body | 812 | Not defined | AI | 2 |
| Body | 812 | Not defined | USE | 1 |
| Body | 873 | Not defined | ETH | 1 |
| Body | 929 | Not defined | USENIX | 1 |
| Body | 933 | Not defined | CVF | 3 |
| Body | 933 | Not defined | IEEE | 4 |
| Body | 947 | Defined again | ICLR | 81 |
| Body | 965 | Not defined | MCMC | 2 |
| Body | 984 | Not defined | NJ | 1 |
| Body | 1001 | Defined again | CVPR | 3 |
| Body | 1011 | Defined again | ICLR | 81 |
| Body | 1044 | Defined again | ICLR | 81 |
| Body | 1048 | Not defined | PDE | 1 |
| Body | 1063 | Defined again | ICLR | 81 |
| Body | 1108 | Not defined | CADS | 1 |
| Body | 1109 | Defined again | ICLR | 81 |
| Body | 1122 | Defined again | ICLR | 81 |
| Body | 1135 | Defined again | CVPR | 3 |
| Body | 1141 | Defined again | ICLR | 81 |
| Body | 1153 | Defined again | ICLR | 81 |
| Body | 1178 | Not defined | OF | 1 |
| Body | 1233 | Not defined | FROM | 1 |
| Body | 1233 | Not defined | MAIN | 1 |
| Body | 1233 | Not defined | MOVED | 1 |
| Body | 1233 | Not defined | TEXT | 1 |
| Body | 1444 | Not defined | OR | 1 |
| Body | 1553 | Not defined | RThe | 1 |
| Body | 1994 | Not defined | FOR | 3 |
| Body | 1994 | Not defined | PROOFS | 2 |
| Body | 2005 | Not defined | LEMMAS | 1 |
| Body | 2005 | Not defined | THREE | 1 |
| Body | 2023 | Not defined | DTi | 2 |
| Body | 2196 | Not defined | HARD | 1 |
| Body | 2241 | Not defined | EhU | 1 |
| Body | 2345 | Not defined | LABEL | 2 |
| Body | 2345 | Not defined | NOISE | 3 |
| Body | 2560 | Not defined | HT | 3 |
| Body | 2560 | Not defined | ZT | 5 |
| Body | 2664 | Not defined | BASIC | 1 |
| Body | 2664 | Not defined | FACTS | 1 |
| Body | 2691 | Not defined | FM | 1 |
| Body | 2708 | Not defined | SDE | 1 |
| Body | 2746 | Not defined | DKL | 7 |
| Body | 2893 | Not defined | STEPS | 1 |
| Body | 2967 | Not defined | BL | 1 |
| Body | 3081 | Not defined | KL | 2 |
| Body | 3122 | Not defined | ofRC | 1 |
| Body | 3143 | Not defined | CovQ | 1 |
| Body | 3313 | Not defined | RK | 2 |
| Body | 3381 | Not defined | XR | 1 |
| Body | 3644 | Not defined | XZ | 1 |
| Body | 4193 | Not defined | tPL | 1 |
| Body | 4345 | Not defined | DA | 5 |
| Body | 4349 | Not defined | rDA | 1 |
| Body | 4521 | Not defined | DQ | 2 |
| Body | 4599 | Not defined | BR0 | 5 |
| Body | 4656 | Not defined | wIL | 1 |
| Body | 4682 | Not defined | IL | 8 |
| Body | 4754 | Not defined | PK | 1 |
| Body | 4793 | Not defined | ATOM | 1 |
| Body | 4793 | Not defined | TIES | 1 |
| Body | 4907 | Not defined | PROOF | 1 |
| Body | 4989 | Not defined | LR | 1 |
| Body | 5239 | Not defined | SiLU | 1 |
| Body | 5250 | Not defined | DDPM | 1 |
| Body | 5528 | Not defined | DOP853 | 1 |
| Body | 5628 | Not defined | LIMIT | 2 |
| Body | 5645 | Not defined | PrN | 1 |
| Body | 5753 | Not defined | LF | 1 |
| Body | 5754 | Not defined | PLF | 1 |
| Body | 6117 | Not defined | GPU | 1 |
