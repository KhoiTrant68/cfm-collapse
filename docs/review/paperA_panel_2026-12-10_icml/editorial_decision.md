# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` remains unavailable until a closed profile artifact and replay validator bind the exact target fields to the completed panel's `execution_topology_sha256` (`ba4de2cf08761c7f478a4d22252e1c234f07e2b96cfc887197ff296a1c11b059`). Four seat reports state `NOT_CALIBRATED` explicitly (methodology, domain, perspective, Devil's Advocate). The Journal-Fit Reviewer's report has no calibration line. Under the protocol every seat stays `NOT_CALIBRATED` at emission.

## Manuscript Information

- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Manuscript ID**: not provided. Panel ID `paperA-2026-12-10-icml`.
- **Configured venue**: ICML 2027, main track. Theory paper.
- **Decision date**: 2026-12-10
- **Review mode**: `reviewer_full`, contract `reviewer/reviewer_full/v2`, `panel_size` 5.
- **Criteria binding**: `criteria_binding_unavailable`. No criteria binding was resolved, and all five Phase 1 cards (EIC, methodology, domain, perspective, DA) disclose this. This package makes no claim that the manuscript aligns with the venue's formal criteria. Where transported seat text mentions "the venue", it records that seat's own general-standard judgement.
- **Seat labels used below**: `EIC` = Journal-Fit Reviewer (schema seat EIC); `Meth` = methodology reviewer (schema seat R1); `Dom` = domain reviewer (schema seat R2); `Persp` = perspective reviewer (schema seat R3); `DA` = Devil's Advocate. Transport references `R1`–`R13` (required) and `S1`–`S29` (suggested) are roadmap identifiers, not seats.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: `panel_provenance.json`. Schema 6 carrier: `provenance_carrier.json`, status `valid`.
- **Artifact SHA-256**: `100bea10076061322776eefecff8875016a51ec008a881d7b732d0028a9798d5`. Recomputed from the raw bytes at synthesis time; it matches the carrier.
- **Panel ID**: `paperA-2026-12-10-icml`
- **Normalized manifest SHA-256**: `d065295d07396926d976a57e0177ca2f8633994a215669d05b28887b2ae4e69b`
- **Execution topology SHA-256**: `ba4de2cf08761c7f478a4d22252e1c234f07e2b96cfc887197ff296a1c11b059`
- **Contract binding**: `reviewer/reviewer_full/v2`, `contract_sha256` `e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`.
- **Replay checks run at synthesis time**: `review_panel_provenance.py validate panel_provenance.json` printed PASS. `review_panel_provenance.py validate-carrier provenance_carrier.json --artifact-root .` printed PASS.
- **Fresh-context scope**: `within_panel_attempt_only`. This scope does not compare retries or earlier rounds.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-a994bd0b05938bacb | false | claude | anthropic | unknown (null) |
| R1 | methodology | model | subagent-a502939db1d31e0ca | false | claude | anthropic | unknown (null) |
| R2 | domain | model | subagent-abe323f9bd4b14d4d | false | claude | anthropic | unknown (null) |
| R3 | perspective | model | subagent-a7467ad8754e002e4 | false | claude | anthropic | unknown (null) |
| DA | da | model | subagent-a7d0906619caa354a | false | claude | anthropic | unknown (null) |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | false |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Binary independence claim**: Not computed (`independence_claim: not_computed_from_personas`). Persona or role diversity establishes only `role_separated`. The panel is not described here as independent.
- **Correlated-error disclosure** (required: true, reason `same_model_family`): All model-executed review seats used one model family; role separation does not remove correlated-error risk.
- **Provider and human axes**: `provider_distinct` is also `false`, because all five seats ran with one provider. `human_distinct` is `false`, because no seat records an accountable human reviewer. Where seats agree below, including the corroborated findings, the agreement may reflect shared model priors. It is not independent confirmation.
- **Seat-disclosed process note**: the domain report states that, before it read the seat brief's exclusion list, one shell command opened `SEAT_BRIEF.md` together with its own card, `field_analysis.md` and `cards_checkpoint.md`. It reports that it opened no other seat's card or output and that it wrote its Phase 1 from the contract and metadata alone. This agrees with the artifact's `peer_outputs_visible: false` for R2. The note is recorded here as the seat disclosed it. It does not change any axis.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Which Interventions Keep the Exact Conditional Flow on Its Training Set?" to the ICML 2027 main track. Five role-separated review seats reviewed the manuscript: a Journal-Fit Reviewer, a methodology reviewer, a domain reviewer, a perspective reviewer (privacy and security), and a Devil's Advocate. The execution provenance above is reported axis by axis rather than as a binary independence claim. All five seats ran on one model family and one provider.

### Decision: Major Revision

A revised manuscript will be reviewed again.

### Mechanical Decision Audit (Sprint Contract Synthesizer Protocol, v3.6.2)

**Step 1: role-scoped scoring matrix.** The matrix uses only values from seats listed in each dimension's `eligible_roles`. A cell holds the seat's copied contract value (`judgement_scale: sprint_contract`). A dash marks a seat that is not eligible for that dimension; each such seat's report scores the dimension `not_assessed`. No seat scored `block`, declared a `block_class`, or abstained.

| Dimension | Priority | Eligible roles | EIC | Meth | Dom | Persp | DA | Assessed eligible n | Audit verdict |
|---|---|---|---|---|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | – | warn | – | – | – | 1 | warn |
| D2 domain_accuracy | mandatory | domain | – | – | warn | – | – | 1 | warn |
| D3 argumentative_coherence | mandatory | da, methodology | – | warn | – | – | warn | 2 | warn |
| D4 cross_disciplinary_relevance | high | perspective | – | – | – | warn | – | 1 | warn |
| D5 writing_and_structure | normal | eic | warn | – | – | – | – | 1 | warn |
| D6 venue_fit_and_contribution | mandatory | eic | warn | – | – | – | – | 1 | warn |

Transported triggers:
- D1, Meth: "a numerical check whose epistemic status is mislabelled or not separated from tautological checks".
- D2, Dom: "Prior work is represented correctly in substance but with imprecise theorem-level comparisons, missing relevant references, or under-qualified statements about how the idealisation maps to practice".
- D3, Meth: "a quantifier or scope stated more loosely in prose than in the theorem, terminology used in two senses".
- D3, DA: "The core logical chain holds, but there are overgeneralised phrasings, unflagged scope shifts between informal and formal statements, under-discussed alternative explanations, or empirical choices that look selective".
- D4, Persp: "Cross-disciplinary framing that is broadly supportable but imprecise".
- D5, EIC: "an appendix sketch leaves a main-text claim uncheckable without the supplementary extended version".
- D6, EIC: "some named audiences are not served by the results".

**Step 2: failure conditions.** Every expression falls within the recognised vocabulary (§9).

| Condition | Severity | Quantifier | Expression (§9 pattern) | Per-dimension evaluation | Fired |
|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block (6) | D1, D2, D3, D6: no assessed seat scored block, so there is no fatal block | false |
| F2 | 90 | any | any mandatory dimension scores 'block' (1) | D1, D2, D3, D6 are all warn | false |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse (2) | D1: n=1, threshold 1, 1 at warn or worse, true. D2: n=1, true. D3: n=2, threshold 2, 2 at warn, true. D6: n=1, true. 4 mandatory dimensions true, and 4 is at least 2 | true |
| F4 | 60 | any | any high-priority dimension scores 'block' (1) | D4 is warn | false |
| F5 | 40 | any | any dimension scores 'warn' or worse (7) | all six dimensions are warn | true |
| F0 | 10 | all | every dimension scores 'pass' (9) | no dimension is pass | false |

**Step 3: precedence and emission.** F3 (severity 70) and F5 (severity 40) fired. F3 has the higher severity, so its action, editorial_decision=major_revision, applies. The DA's CRITICAL table is empty, so the adjudication list is empty and no rejection rationale is needed. The decision is not accept, so no DA-CRITICAL-VS-ACCEPT marker is emitted.

```
dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

Cross-model blind decision check (Step 4b): not run, because `ARS_CROSS_MODEL` is unset.

### Consensus Analysis

The four weakness-bearing non-DA reports were split into 39 atomic sub-claims, SC-1 to SC-39. The inventory is in Part 3. Consensus is counted over the four non-DA seats (EIC, Meth, Dom, Persp). A seat that did not mention a sub-claim counts as silent, not as agreeing. DA positions are recorded but not counted. Four DA findings that no non-DA seat raised are carried as DA-M1, DA-M4, DA-MN3 and DA-MN4. Before arbitration, each sub-claim was judged on the manuscript evidence, not on its wording (the Step 1c surface-form parity check). No sub-claim was found unevaluable. Findings stated with confidence 3 (Dom W4, Dom W5, Persp W1, Persp W6) keep their full place in the accounting.

#### Points of Agreement (Consensus)

- **[CONSENSUS-4]**: none. No sub-claim was raised by all four non-DA seats.
- **[CONSENSUS-3]**: none. No sub-claim was raised by three non-DA seats.
- **Corroborated findings (2 of 4, no conflict)**. These carry no consensus label.
  - **SC-3**: B is called both "log-odds" and "half log-odds", and the headline threshold is one of the places affected. Raised by EIC (W2) and Meth (W1); silent: Dom, Persp. DA MN1 makes the same point.
  - **SC-4**: The reproducibility statement says that "all results are proved in the appendices", but Theorem B.7 and Example A.1 are sketched there and several F.2 results appear only in the supplement. Raised by EIC (W3) and Meth (W8); silent: Dom, Persp.
  - **SC-6**: The supplementary extended version numbers shared results differently from the submission. Raised by EIC (W4) and Meth (W8, Minor Issue 2); silent: Dom, Persp.
  - **SC-7**: Corollary C.15, including the w = wc case that rests on Theorem C.14, is not stated in the main text. Raised by EIC (W5) and Meth (W2); silent: Dom, Persp.
- **Single-reviewer findings**: the other 34 sub-claims. Each was assessed against its named criterion and its anchored evidence. Five of them were also raised by the DA, outside the count: SC-2 (DA M2), SC-18 (DA MN2), SC-22 (DA MN6), SC-26 (DA MN5) and SC-34 (DA MN7).

**Shared positive assessments.** These are recorded for the authors. They are not consensus labels, because consensus labels apply only to weakness sub-claims.
- **The mathematics.** Meth checked every headline proof line by line and found "no gap that affects a stated result" (Proof Verification Log). The DA spot-checked two proof steps and found no gap. EIC found that every headline result has a full, locatable proof in the submitted appendix (S4, D5 rationale). Dom and Persp did not assess the proofs.
- **Scope disclosure.** EIC (S1), Dom (S3) and Persp (S2) all credit the explicit regime map and limitations, as does the DA ("What the paper does well"). Meth was silent on this point. Its S7 credits the labelling of each numerical claim's status.
- **Originality.** EIC took the precedence statements at face value and made its D6 warn, as opposed to block, conditional on the domain reviewer finding no 2026 preprint that already characterises which ties attract positive mass. Dom checked the cited versions: the full text of Liu & Zuazua v2, and the abstracts and descriptions of Jiang & Ma v2, Cai et al. v1 and Cao et al. v2. Dom found the tie-mass question open in Liu & Zuazua v2 §7 (Dom S1, S2). EIC's condition is therefore met. Dom W2 narrows one novelty sentence in the appendix and does not pre-empt the core.

#### Points of Disagreement

**Disagreement 1: severity of the audience and significance framing (SC-1) [SPLIT]**
- **EIC view (W1, Severity Major, confidence 4)**: Of the two audiences the paper names, only memorisation theorists are served once the paper's own qualifiers apply. The qualifiers are: no deployed positive-prior regime, only local results in the regime where classifier-free guidance is trained, no transfer to trained networks, and a limit-only statement. EIC calls this "the most likely reason for a low significance score", and its remedy is to rebuild the significance argument.
- **Dom view (W3, Severity Minor, confidence 4)**: The audience framing claims more reach into practice than the regime supports. Under hard conditioning the conclusion inverts (Theorems B.5, B.7). Dom's remedy is to change the audience sentence, or the guidance-and-composition item, so that the operative hard-regime results are named.
- **Disagreement type**: Severity disagreement. Both seats agree the problem exists, and their remedies are compatible.
- **Editor's Resolution**: The sub-claim is carried with Major severity as a required revision (R1). Dom's remedy, naming Theorems B.5 and B.7 as the operative hard-regime results, becomes part of the requirement. Both severities are transported on the roadmap row.
- **Resolution Rationale**: Expertise first. The consequence that separates Major from Minor is venue significance, which is D6 and owned by the Journal-Fit Reviewer. Dom's own criterion table assigns that weighing elsewhere ("Venue weighing is the Journal-Fit Reviewer's"), and its "Why it matters" concerns a designer being misled, which is a domain-accuracy consequence. On the evidence, both seats cite the same manuscript facts (§1, pp. 1–2; Table 1; App. A.1, B.3), so evidence does not separate them. The protocol makes the Journal-Fit Reviewer the arbiter of a SPLIT, but here that seat is also a party. It was blind to Dom's report, so its binding position is the one in its own report. The arbitration above applies the protocol's evidence and expertise principles to the two written positions. Outside the count, DA M3 independently reaches MAJOR.

**Compatible positions that are not SPLITs**
- EIC S1 praises Table 1 for marking uncovered cells. Dom W1 and DA MN6 say that three cells in the hard shared-label column understate what is already known. Praising the explicit marking and correcting the content of particular cells are compatible.
- Persp's assumption audit calls the Section 8 finite-cutoff disclosure honest. EIC W1 and DA M2 concern where that disclosure sits and how the limit dichotomy is used. Neither disputes the other.
- Meth S8 confirms that the printed Table 2 values recompute from Table 19. Dom S6 calls the learned-model claims "mostly" scoped. DA M4 concerns which configurations the main text selects. No non-DA seat contests the per-seed facts M4 cites, and Dom W4 itself asks for more learned-composite information in the main text.

**Recommendation-level divergence (not a sub-claim SPLIT)**: EIC describes the paper as "borderline for the main track" and leans towards Major Revision. Meth, Dom and Persp each recommend Minor Revision. Under the sprint contract this divergence is settled mechanically (see the audit above), not by the recommendation matrix.

### Devil's Advocate Findings

The DA's CRITICAL table is empty. The DA reports checking every abstract claim against its formal statement, and no headline claim lacked support. The adjudication list is therefore empty, and no DA finding blocks acceptance on its own. The four MAJOR findings are shown here so they remain visible, and each is treated as a roadmap item.

| DA ID | DA argument (summary) | Non-DA corroboration | Editor's assessment | Required author response |
|---|---|---|---|---|
| M1 (MAJOR, conf. 4) | The Impact Statement and App. A.1 apply Theorem 5.2 to copying reductions in trained text-to-image samplers. Yet §1 says the results do not speak to guidance on shared class or text labels, and Theorem 5.2(c) requires strictly positive priors. | None as stated. Persp W1 targets the same Impact Statement sentence on other grounds (the metric). | Anchors located in the manuscript: Impact Statement ll. 466–471, App. A.1 ll. 856–860, §1 l. 085. The finding stands on internal evidence. | Required revision R12 |
| M2 (MAJOR, conf. 4) | The atom versus blend dichotomy is a t → 1 statement that is non-uniform in h, yet it is used to rank interventions by replication relevance. | EIC W1, the "A limit statement only" point (SC-2). | Anchored in §8 and Tables 15 and 17. Corroborated. | Required revision R2 |
| M3 (MAJOR, conf. 4) | The stated designer audience is not served by any result. | EIC W1 (Major) and Dom W3 (Minor) (SC-1). | Merged with SC-1, arbitrated as Major. | Required revision R1 |
| M4 (MAJOR, conf. 4) | Main-text Table 2 and §7 show the configurations where learned networks fit best ("every seed shown", "reliably"). Tables 18 and 19 show total misses at B = 3 and spurious mass at w = 0. | None. See the compatible positions above. | Anchors located: §7 l. 438; Contribution 4 ("reliably only with"); the Table 19 caption states that "seed 0 leaves it empty up to 5wc". The finding stands. | Required revision R13 |

DA minor items MN1, MN2, MN5, MN6 and MN7 corroborate SC-3, SC-18, SC-26, SC-22 and SC-34. MN3 and MN4 are carried as S28 and S29.

### Decision Rationale

Under the sprint contract the decision is mechanical. Each dimension was assessed by its eligible seats, and every assessment is warn. No seat scored block, so F1, F2 and F4 do not fire. F3 fires because four mandatory dimensions (D1, D2, D3, D6) are each at warn under the majority quantifier. F5 fires because at least one dimension is at warn. F3 has the higher severity (70 against 40), so the decision is Major Revision. The no-contract recommendation matrix cannot soften this result, and this letter does not soften it.

The mechanical result is stricter than three of the seat recommendations: methodology, domain and perspective each recommend Minor Revision. It matches the Journal-Fit Reviewer's preliminary lean towards Major Revision. The substance of the reports supports a full second round. No seat found a defect in the mathematics. The methodology reviewer checked every headline proof, the Devil's Advocate raised no CRITICAL issue, and the domain reviewer found the core result new against the cited 2026 preprints. What needs revision is the interpretive layer. Three seats raised Major-severity findings about how the limit theorems are turned into claims about audiences, replication and trained samplers:

- the significance case (EIC W1, arbitrated as Major over the domain reviewer's Minor);
- the copying attribution (perspective W1; DA M1);
- the limit-only status of the dichotomy (EIC W1; DA M2);
- the selection of learned results shown in the main text (DA M4).

These findings touch Section 1, Section 7, Table 2, the Impact Statement and Appendix A.1. The rewritten framing has to be checked against the theorems again, which is why the revision is re-reviewed.

A stricter decision is not warranted. No seat declared a fatal block, and no seat argues that the core is pre-empted or false.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The significance case rests on one of the two named audiences, and the atom versus blend dichotomy is presented without its limit-only status where it is used to interpret replication | EIC (W1), Dom (W3), DA (M2, M3) | text: §1, p. 1 right column beside l. 036 and p. 2 l. 078–079 "The results are addressed to theorists of" and "deployed pipeline that then averages, guides or composes" | R1, R2 |
| R10 | The copy-reduction attribution in §1 and the Impact Statement names neither the copying metric nor the conditioning regime under which it holds | Persp (W1), DA (M1) | text: Impact Statement, p. 9, lines 469–471, "our result says only that such a reduction" and "does not come from the limiting regression target" | R10, R12 |
| R13 | The main-text learned-field evidence shows the favourable configurations and calls the basin "reliably" found | DA (M4) | text: §7, p. 8, line 438 "same sources in every seed shown and within 0.036 in four"; §1 contribution 4, p. 2 "networks find its basin reliably only with" | R13 |

---

## Part 2: Revision Roadmap

**How the roadmap is built.**
- **Order.** Rows follow immutable source order: first the seats in the order EIC, Meth, Dom, Persp, DA, then each seat's own finding numbering. Neither severity, obligation nor cost changes that order. `R<n>` and `S<n>` are transport references, not ranks.
- **Obligation class.** This is an editorial gate and is independent of the decision arithmetic. `must_fix` covers every Major-severity finding that survived arbitration or an evidence check, and every Minor finding raised by two or more seats, DA included. `should_fix` covers the other anchored findings. `consider` covers items the source seat itself called optional or new analysis, and Minor Issues entries.
- **Transported fields.** Severity and confidence are copied from the source finding. The `[SEVERITY-SOURCE: letter-fallback]` and `[CONFIDENCE-SOURCE: report-level]` tags mark Minor Issues entries, which have no per-finding tags.
- **Block targets.** No bound block manifest was supplied to this synthesis, so the `proposed_targets[]` block IDs cannot be filled and the closed `revision-roadmap/1.0` core is not emitted in this file. The tables carry every other core field. Author triage belongs in the separate sidecar.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Rebuild the audience and significance case around the readers the results serve, and name the operative hard-regime results | SC-1 | major (EIC W1); minor (Dom W3); major (DA M3) | text: §1, p. 1 right column beside l. 036 and p. 2 l. 078–079 "The results are addressed to theorists of" | 4 (EIC); 4 (Dom); 4 (DA) | EIC; Dom; DA | must_fix | section: §1 audience sentence, "What the answer changes", Contributions | claim_scope_unsupported; claim: §1 audience statement |
| R2 | State the atom versus blend dichotomy as a t → 1 statement wherever it is used to interpret replication | SC-2 | major (EIC W1); major (DA M2) | text: §8 Limitations, p. 8, lines 414-419 "of the sources lie within 0.05 of the midpoint at"; "we bound it neither uniformly in h nor for learned" | 4 (EIC); 4 (DA) | EIC; DA | must_fix | section: §1 "only reweight" sentence, abstract, Figure 1 caption, Impact Statement | claim_scope_unsupported; claim: replication ranking from the limit classification |
| R3 | Use one normalisation of B (half log-odds) everywhere, including Contribution 2 | SC-3 | minor (EIC W2); minor (Meth W1); minor (DA MN1) | text: §1, Contributions item 2, p. 2, l. 105–106, versus §5.5, p. 6 right column beside l. 318–319 | 5 (EIC); 5 (Meth); 5 (DA) | EIC; Meth; DA | must_fix | sentence: Contribution 2, eq. (12), abstract, §5.5 | interpretive_ambiguity_remains; claim: headline threshold wc = 1/sinh²B |
| R4 | Make the reproducibility statement's proof-completeness sentence true of the submitted package | SC-4 | minor (EIC W3); minor (Meth W8) | text: Reproducibility statement, p. 16, l. 844, versus proof sketch of Theorem B.7, p. 30, l. 1631 | 5 (EIC); 5 (Meth) | EIC; Meth | must_fix | section: reproducibility statement; App. B.3, C.4 | reporting_requirement_unmet; section: reproducibility statement |
| R5 | Align numbering between the submission and the supplementary extended version, or add a concordance | SC-6 | minor (EIC W4); minor (Meth W8) | text: §5.5, p. 7 right column beside l. 363 "exactly when w > wc (Corollary C.15)" | 5 (EIC); 5 (Meth) | EIC; Meth | must_fix | other: supplementary extended version labels | reader_traceability_reduced; manuscript: supplementary extended version |
| R6 | State Corollary C.15 in the main text with the w = wc case, or qualify Contribution 2 | SC-7 | minor (EIC W5); minor (Meth W2) | text: p. 7, Sec. 5.3, review line 365 "a null basin, and at wc Theorem C.14 applies." | 4 (EIC); 5 (Meth) | EIC; Meth | must_fix | section: §5.3; Contribution 2 | evidence_gap_remains; claim: "exactly above wc ... in every training set" |
| R7 | Rewrite "the support of the regression target is fixed by the number and signs" as a necessary condition on the endpoint law | SC-18 | minor (Meth W7); minor (DA MN2) | text: p. 2, Sec. 1, review line 100 "t → 1 the support of the regression target is fixed by the" | 5 (Meth); 5 (DA) | Meth; DA | must_fix | sentence: §1 l. 100 | claim_scope_unsupported; claim: §1 "What the answer changes" |
| R8 | Fill the hard shared-label column of Table 1 with what prior work and Theorem B.7(c) already establish, and say what "not covered" means | SC-22 | minor (Dom W1); minor (DA MN6) | text: Table 1 caption, p. 3 "at class labels shared by several" and "–: not covered." | 4 (Dom); 4 (DA) | Dom; DA | must_fix | section: Table 1, §2, App. C.1 | interpretive_ambiguity_remains; table: Table 1 |
| R9 | Scope every main-text non-transfer sentence to the tested networks (MLPs, d ≤ 2) | SC-26 | minor (Dom W4); minor (DA MN5) | text: §1, p. 3, lines 136-139 "blend dichotomy does not transfer" | 3 (Dom); 4 (DA) | Dom; DA | must_fix | sentence: §1 l. 136–139, Contributions, §7 | claim_scope_unsupported; claim: non-transfer to trained samplers |
| R10 | Name the copying metric behind "only reweight" and report a per-record exposure summary | SC-30 | major (Persp W1) | text: Impact Statement, p. 9, lines 469–471, "our result says only that such a reduction" and "does not come from the limiting regression target" | 3 (Persp) | Persp | must_fix | section: §1 "What the answer changes", Impact Statement, App. A.1 | claim_scope_unsupported; claim: copy-reduction attribution |
| R11 | Separate learned-field error from truncation in the CIFAR-10 contrast | SC-34 | minor (Persp W4); minor (DA MN7) | text: §7, p. 8, lines 403-405 "images, where the exact field ends on an image" | 4 (Persp); 3 (DA) | Persp; DA | must_fix | re_analysis: exact field through the same RK4 integrator, ε = 10⁻⁴ cutoff and criterion (App. F.1); §7 | evidence_gap_remains; section: §7 CIFAR-10 contrast |
| R12 | State the conditioning regime under which the copying-reduction inference holds, and verify it for the cited systems or withdraw the inference | — | major (DA M1) | text: Impact Statement, p. 9, lines 466-471 "which with a fixed onset is a schedule in the class"; §1, p. 2, line 085 "shared class or text labels, and our results do not say that" | 4 (DA) | DA | must_fix | section: Impact Statement, App. A.1 ll. 856–860, §1 | claim_scope_unsupported; claim: inference for text-to-image samplers |
| R13 | Report the learned-field results without selecting the favourable configurations | — | major (DA M4) | text: §7, p. 8, line 438 "same sources in every seed shown and within 0.036 in four"; §1 contribution 4, p. 2 "networks find its basin reliably only with" | 4 (DA) | DA | must_fix | section: Table 2, §7, Contribution 4 | claim_scope_unsupported; table: Table 2 |

### Required Item Details

**R1: Rebuild the audience and significance case**
- **Problem**: The introduction addresses the results "to theorists of memorisation and to designers of guidance and composition rules". Once the paper's own qualifiers apply, designers receive no actionable consequence: the threshold sits in a regime with no known deployed pipeline, only local results hold where classifier-free guidance is trained, trained networks miss the blend without an oracle input, and the dichotomy is a limit statement.
- **Source**: EIC W1 (Major); Dom W3 (Minor: "A designer who reads the sign rule as a design principle for hard-conditioned guidance or composition would be misled"); DA M3 (MAJOR). SPLIT arbitrated in Disagreement 1.
- **Requirement**:
  - Rebuild the audience sentence and the "What the answer changes" paragraph around memorisation and generalisation theory: the exact-limit characterisation, signed composition as the minimal mechanism, and the spectral criterion as a reusable tool (EIC).
  - Then do one of the following (EIC; DA M3): present the designer-facing content as one explicitly conditional corollary; drop designers as a named audience; or add a consequence a designer could act on without the oracle input.
  - Whichever option is taken, state that for hard-conditioned composition the operative results are Theorems B.5 and B.7, and that the sign rule and wc concern the positive-prior regime (Dom).
- **Acceptance criteria**: The §1 audience sentence and "What the answer changes" claim for designers only what a stated result supports, and they name Theorems B.5/B.7 as the operative results under hard conditioning.

**R2: State the dichotomy's limit-only status where it is used to interpret replication**
- **Problem**: The "only reweight" versus "leaves the training set" dichotomy holds as t → 1 at fixed h. At ε = 10⁻³, h = 0.05 and w = 0, 0.32 of sources already lie within 0.05 of the midpoint, and this mass is bounded neither uniformly in h nor for learned fields (EIC W1). The title, abstract, Figure 1 caption and Impact Statement still use the dichotomy to rank interventions by replication relevance (DA M2).
- **Source**: EIC W1 ("Move the finite-cutoff caveat from Section 8 next to the 'only reweight' statement in Section 1"); DA M2.
- **Requirement**: Move the finite-cutoff caveat next to the §1 "only reweight" statement (EIC). Then either add a finite-cutoff statement that is uniform in h (or B), or reframe the interpretive claims as limit-only and remove the ranking of interventions by replication risk (DA M2).
- **Acceptance criteria**: The §1 "only reweight" sentence carries the finite-cutoff caveat in place, and no sentence in the abstract, Figure 1 caption or Impact Statement ranks interventions by replication relevance from the limit classification unless it states the t → 1 scope or cites an added uniform finite-cutoff result.

**R3: One normalisation of B**
- **Problem**: Eq. (12) defines B(p) = ½ log(p(a)/p(b)) but calls it the "log-odds restricted to the tie". The abstract, §5.5 and Theorem 5.3(c) use log-odds ±2B, while Contribution 2 says "log-odds B, 0, −B". A reader who follows Contribution 2 gets a wrong headline threshold. EIC puts the error at a factor of about e² in wc ≈ 4e^{−2B}; Meth notes that wc is 0.724 at B = 1 and 0.076 at B = 2.
- **Source**: EIC W2; Meth W1; DA MN1.
- **Requirement**: Call B(p) the "half log-odds" everywhere, including at (12) and in Contribution 2, or write the log-odds as 2B, 0, −2B wherever they are named (EIC, Meth).
- **Acceptance criteria**: The abstract, Contribution 2, eq. (12), Theorem 5.3(c), §5.5 and Table 3 use a single normalisation of B consistent with wc = 1/sinh²B.

**R4: Proof-completeness sentence**
- **Problem**: The reproducibility statement (p. 16, l. 844) says "all results are proved in the appendices". In fact Theorem B.7 and Example A.1 are only sketched in the submitted appendix ("The supplementary material gives the full proof"), and the per-source trapping test and the handoff envelope and retention rule of F.2 appear only in the supplement.
- **Source**: EIC W3; Meth W8.
- **Requirement**: Include the full proofs of Theorem B.7 and Example A.1 in the submitted appendix (EIC's first option). Otherwise, change the sentence to name which results are proved only in the supplementary extended version, and cite each by its supplement number (EIC; Meth).
- **Acceptance criteria**: The reproducibility statement is literally true of the submitted appendix, and each result proved only in the supplement is identified there with its supplement location.

**R5: Numbering concordance**
- **Problem**: The supplement renumbers shared results: Corollary C.15 becomes C.13, Theorem C.14 becomes C.12, Theorem C.13 becomes C.11, Proposition C.8 becomes F.1, and Figure 5 becomes Figure 7. A reviewer who follows the submission's citation of Corollary C.15 into the supplement finds no such corollary.
- **Source**: EIC W4; Meth W8 and Meth Minor Issue 2.
- **Requirement**: Build the supplement with the submission's labels for every shared result, or put a concordance table at its start (EIC; Meth).
- **Acceptance criteria**: Every result number cited in the submission resolves to the same statement in the supplement, directly or through a concordance table at the supplement's start.

**R6: Corollary C.15 in the main text**
- **Problem**: Contribution 2 claims positive probability "exactly above wc ... in every training set". At w = wc the profile is nonhyperbolic, so in a general training set the "at or below" half rests on Theorem C.14, which the main text neither states nor sketches (Meth W2). EIC W5 asks for Corollary C.15 to become a numbered main-text statement.
- **Source**: Meth W2 ("Under the venue's rule that the main text must carry its claims" is Meth's wording); EIC W5.
- **Requirement**: State Corollary C.15 in §5.3 with a two-line sketch of the critical case: below wc the profile repels; at wc, F_w(ζ) = κζ³ + O(ζ⁵) with κ > 0 pins the profile, and a cone estimate keeps the trajectory from approaching the tie (Meth). Alternatively, qualify Contribution 2 to "positive above wc, null below; the critical case is App. C.9" (Meth).
- **Acceptance criteria**: The main text either states Corollary C.15 with a sketch of the w = wc case or no longer claims exactness in every training set without pointing to App. C.9 for the critical case.

**R7: "Fixed by the number and signs"**
- **Problem**: Proposition 5.5 makes the number and signs of the combined fields necessary, not sufficient. With three fields, whether the support leaves the training set also depends on the intermediate log-odds and on magnitudes. The sentence also says "regression target" where "endpoint law" is meant.
- **Source**: Meth W7; DA MN2.
- **Requirement**: Rewrite the sentence as Meth suggests ("whether the endpoint law can leave the training set is constrained by the number and signs of the combined fields") or as the DA suggests (the number and signs fix when the support stays on the atoms).
- **Acceptance criteria**: The §1 sentence presents the number and signs of the combined fields as a necessary condition and refers to the endpoint law, not the regression target.

**R8: Table 1, hard shared-label column**
- **Problem**: Three rows of the hard shared-label column are marked "–: not covered": guidance with w ≥ 0, positive field mixtures, and fixed affine combinations of two fields. But the cited Liu & Zuazua (2026, v2) Theorem 2.5 and Corollary 3.7 already confine class-label guidance endpoints to class atoms or class ties (Dom W1). In addition, the conjunction row's "every w ≥ 0" includes w = 0, where an equal two-field positive mixture charges a two-class tie (Theorem B.7(c); DA MN6). The caption does not say whether "not covered" means not covered by this paper or by any result (Dom Minor Issue 3).
- **Source**: Dom W1; DA MN6; Dom Minor Issue 3.
- **Requirement**:
  - Fill the guidance and two-field cells with the Liu & Zuazua v2 conclusions, via App. C.1, mark mass at ties as open, and add one sentence each to §2 and App. C.1 (Dom).
  - Record in Table 1 that a positive two-field mixture charges a tie under hard shared labels (DA MN6).
  - Define "not covered" in the caption (Dom).
- **Acceptance criteria**: The hard shared-label cells for guidance, positive mixtures and two-field combinations state what Liu & Zuazua v2 and Theorem B.7(c) establish, with the remaining open part marked, and the caption defines "not covered".

**R9: Scope of the non-transfer claims**
- **Problem**: The introduction says that "standard velocity networks miss it" without the "MLPs, d ≤ 2" scope that Contribution 4 and Section 8 give (Dom W4). "Does not transfer" rests on two MLP types, d ≤ 2 and three to five seeds, while the paper's own data-predictor parametrisation reproduces the blend with the tie-centred input and reaches it in one seed without that input (DA MN5).
- **Source**: Dom W4; DA MN5.
- **Requirement**: Scope the introduction's sentence to the MLPs in d ≤ 2 that were tested (Dom). Restrict "does not transfer" to the tested networks, and note the data-predictor exception (DA MN5).
- **Acceptance criteria**: Every main-text sentence that says the blend does not transfer, or that networks miss it, states the tested scope (two MLP types, d ≤ 2) and is consistent with the data-predictor results.

**R10: Name the copying metric**
- **Problem**: "A reduction of copying ... comes from the fit, the finite cutoff or the discretisation" (§1), and "does not come from the limiting regression target" (Impact Statement). Both are correct for the aggregate share of outputs that copy some record. They are not correct for per-record exposure: by Theorem 4.2 and the paper's own exact-match membership test (App. A.1: p_i^(h)(y) "is the true-positive rate, at zero false-positive rate, of a one-query" test), label noise lowers a record's exposure and spreads it to its neighbours. The dual-use paragraph uses the per-record reading when guidance concentrates mass, but not when it spreads.
- **Source**: Persp W1 (Major, confidence 3; Persp relies on Theorem 4.2 as stated).
- **Requirement**:
  - Name the metric in "What the answer changes", the Impact Statement and App. A.1: the target fixes the support, so the limiting aggregate copy rate is 1 for every intervention in the class, while per-record exposure is set by the endpoint weights.
  - Report a per-record exposure summary from ingredients already in the paper, such as max over i of p_i^(h)(y) or the n_eff of Tables 10–11.
  - Reword the dual-use sentence so that concentration and spreading are treated symmetrically. No new theorem is required (Persp).
- **Acceptance criteria**: §1 "What the answer changes", the Impact Statement and App. A.1 each name the copying metric their attribution refers to, a per-record exposure summary is reported, and the dual-use paragraph treats concentration and spreading symmetrically.

**R11: Learned-field error versus truncation in the CIFAR-10 contrast**
- **Problem**: §7 compares trained label-noise networks at ε = 10⁻⁴ (RK4) with the exact field's limit. The exact field is not run through the same integrator and cutoff, so the contrast mixes learned-field error with truncation. App. A.4 concedes this; the main text does not (DA MN7). Persp W4 asks for that run as the instrument's false-novelty-rate control.
- **Source**: Persp W4; DA MN7.
- **Requirement**: Run the exact field through the same integrator, cutoff and off-support criterion and report its rate in §7 and App. F.1 (Persp). If the authors decline the run, they must state the confound in §7 and give their reason in the response letter (DA MN7 minimum).
- **Acceptance criteria**: §7 either reports the exact field's off-support rate under the same RK4 integrator, cutoff and criterion as the trained networks, or states in the main text that the contrast confounds learned-field error with truncation, with the reason for not running the control given in the response.

**R12: Conditioning regime of the copying-reduction inference**
- **Problem**: The Impact Statement (ll. 466–471) and App. A.1 (ll. 856–860) cite copying reductions reported for trained text-to-image models: randomised conditioning (Somepalli et al., 2023a) and early guidance withholding (Jain et al., 2025), which the paper calls "a schedule in the class of Theorem 5.2". From this they conclude that such reductions do not come from the limiting target. But §1 (l. 085) says the results do not speak to guidance on shared class or text labels, and Theorem 5.2(c) requires strictly positive priors. The same move appears in §1 "What the answer changes".
- **Source**: DA M1.
- **Requirement**: State the condition under which the inference holds: positive priors, or identifying labels under hard conditioning. Then either show that the cited settings meet it or withdraw the inference for them (DA M1).
- **Acceptance criteria**: The Impact Statement, App. A.1 and §1 "What the answer changes" either state the conditioning condition and show that the cited systems satisfy it, or no longer draw the not-from-the-target inference for those systems.

**R13: Learned-field results without selection**
- **Problem**: Main-text Table 2 shows B = 1 (2wc, 5wc) and the triangle centre at 2wc. §7 says the data predictors end within 0.012 "in every seed shown", and Contribution 4 says networks find the basin "reliably" with the oracle input. Tables 18 and 19 show more:
  - At B = 3, seed 0 leaves the midpoint empty up to 5wc, and seeds 1 and 4 leave it empty just above wc.
  - One triangle seed at 5wc is 112 sources (0.055) above the exact count.
  - A velocity-oracle seed returns 0.
  - Velocity networks put 0.048 ± 0.083 of their sources at the midpoint at w = 0 for B = 3, where the exact field puts none.
- **Source**: DA M4.
- **Requirement**: Add the B = 2 and B = 3 rows and the triangle rows at 5wc and 10wc to Table 2, drop "reliably", and report the spurious w = 0 midpoint mass in the main text (DA M4).
- **Acceptance criteria**: Main-text Table 2 includes the B = 2, B = 3 and triangle 5wc/10wc rows, Contribution 4 no longer says "reliably", and §7 reports the B = 3 seed failures and the w = 0 spurious midpoint mass.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Mark B.3 and C.4 as sketches in the Table 4 proof roadmap | SC-5 | minor (EIC W3) | text: Reproducibility statement, p. 16, l. 844, versus proof sketch of Theorem B.7, p. 30, l. 1631 | 5 (EIC) | EIC | should_fix | sentence: Table 4 rows | reader_traceability_reduced; table: Table 4 |
| S2 | Promote Proposition C.8 (negative prompts) to a numbered main-text statement | SC-8 | minor (EIC W5) | text: Abstract, p. 1, l. 038, and §7, p. 8 right column beside l. 400 | 4 (EIC) | EIC | should_fix | section: §5.5 | reader_traceability_reduced; claim: Contribution 1 negative-prompt clause |
| S3 | Reduce main-text density: cut the abstract to four claims with one qualifier each, open each contribution with a one-line takeaway, and move the §7 CIFAR-10 paragraph to App. A.4 | SC-9 | minor (EIC W5) | text: Abstract, p. 1, l. 038, and §7, p. 8 right column beside l. 400 | 4 (EIC) | EIC | should_fix | section: abstract, Contributions, §3, §7 | interpretive_ambiguity_remains; section: abstract and §1 |
| S4 | Lead the contributions with the sign rule, the exact threshold and the spectral criterion; recast items 3 and 4 as scope and non-transfer | SC-10 | minor (EIC W6) | text: §1, Contributions item 4, p. 2 right column beside l. 091 "has no endpoint atom, a standard property of Lipschitz" | 4 (EIC) | EIC | should_fix | section: Contributions list | interpretive_ambiguity_remains; section: §1 Contributions |
| S5 | Remove the double-blind cues ("paperA_" identifiers; "of earlier passes") | SC-11 | minor (EIC W7) | text: Reproducibility statement, p. 15, l. 817 "Two analysis scripts of earlier passes were not kept and were rebuilt" | 5 (EIC) | EIC | should_fix | other: script and folder names in appendix and archive | editorial_conformance_unmet; manuscript: appendix and supplementary archive |
| S6 | Fix the appendix editorial slips (duplicate A.4 opening, wrong §1 paragraph name in A.1, Table 4 row order, F.2 cited for two items) | SC-12 | minor (EIC W8) | text: Appendix A.4, p. 21, l. 1141 "This is the full version of Section 7. The learned runs ask what Proposition D.1 leaves open" | 5 (EIC) | EIC | should_fix | sentence: A.1, A.4, Table 4, organisation paragraph | editorial_conformance_unmet; section: appendix |
| S7 | Use a separate symbol for the triangle and simplex prior parameter, and distinguish the two meanings of wc in Table 2 | SC-13 | minor (Meth W1; Meth Minor Issue 1) | text: p. 2, Contribution 2, review lines 105-106 "their midpoint, with log-odds B, 0, −B, the conjunction" | 5 (Meth) | Meth | should_fix | sentence: Table 2, Table 16, App. C.7 configuration | interpretive_ambiguity_remains; table: Table 2 |
| S8 | Add the mean-square step and the c < 0 reduction to the main-text sketch of Theorem 5.2; move the appendix sketch under the right heading | SC-14 | minor (Meth W3) | text: p. 5, Sec. 5.2, review line 268 "the last term is nonnegative for w ≥ 0." | 5 (Meth) | Meth | should_fix | sentence: §5.2 sketch; App. C.5 heading | evidence_gap_remains; claim: Theorem 5.2 (S2) step |
| S9 | Rename Table 2's "exact" column and give the status of its entries (floating-point bisection; finite-time proxy) | SC-15 | minor (Meth W4) | text: p. 8, Table 2 caption, review line 386 "exact: probability under π0 , for the triangle the fraction of 4096 sources" | 5 (Meth) | Meth | should_fix | sentence: Table 2 header and caption | interpretive_ambiguity_remains; table: Table 2 |
| S10 | Split §7's and Figure 9's numerical statements into outcomes fixed by construction, code-consistency checks, and checks that could fail | SC-16 | minor (Meth W5) | text: p. 79, Figure 9 caption, review line 4327 "exact guided label averaging sends no source to the midpoint" | 4 (Meth) | Meth | should_fix | section: §7, Figure 9 caption | evidence_gap_remains; section: §7 numerical evidence |
| S11 | State the ε⁻² Lipschitz requirement as a lemma with norm, tolerance and neighbourhood (and ε⁻³ for the velocity field); reword §1 to say that matching, not blending, needs it | SC-17 | minor (Meth W6) | text: p. 8, Sec. 6, review line 400 "Matching the exact field at a tie requires a spatial Lipschitz" | 4 (Meth) | Meth | should_fix | section: §6, App. D, §1 | claim_scope_unsupported; claim: ε⁻² requirement |
| S12 | Add "summing to one" (affine) to Contribution 1, and replace "every endpoint is determined there" | SC-19, SC-20 | minor (Meth W7) | text: p. 2, Sec. 1, review line 100 "t → 1 the support of the regression target is fixed by the" | 5 (Meth) | Meth | should_fix | sentence: Contribution 1; §1 l. 082 | claim_scope_unsupported; claim: Contribution 1 |
| S13 | Correct two understatements: the (log(1/ε))^{1/2} factor in App. A, and "at any s > 0" in §5.3 | SC-21 | minor (Meth W9) | text: p. 20, App. A, review line 1095 "Our bound exceeds the rate ε of the unguided" | 5 (Meth) | Meth | should_fix | sentence: App. A; §5.3 l. 374–375 | interpretive_ambiguity_remains; claim: two quantitative statements |
| S14 | New analysis: decide whether class ties carry positive mass under class-label guidance (Dom Q1 gives two cases) | SC-23 | minor (Dom W1, stronger option) | text: Table 1 caption, p. 3 "at class labels shared by several" and "–: not covered." | 4 (Dom) | Dom | consider | other: new theorem, App. B.3 / Table 1 | evidence_gap_remains; table: Table 1 hard shared-label column |
| S15 | Qualify the App. A.2 composition novelty sentence relative to Liu & Zuazua v2 | SC-24 | minor (Dom W2) | text: App. A.2, Composition, p. 18 "We ask where it ends on the exact empirical field, and we" and "are not aware of an analysis of that question." | 4 (Dom) | Dom | should_fix | sentence: App. A.2 | claim_scope_unsupported; claim: composition novelty |
| S16 | Say in §7 where learned composites do end; add an off-atom column with non-composite comparison arms to Table 2 | SC-25 | minor (Dom W4) | text: App. F.2, Learned guided label averaging, p. 76 "Nor do their other endpoints all lie at training atoms" | 3 (Dom) | Dom | should_fix | section: §7, Table 2 | evidence_gap_remains; table: Table 2 |
| S17 | Cite Wan et al. (2025, Thm 5.3) for the almost-sure return of the flow | SC-27 | minor (Dom W5) | text: §1, p. 1 "set, the exact field is explicit and its flow returns training" | 3 (Dom) | Dom | should_fix | sentence: §1 first paragraph | reader_traceability_reduced; claim: almost-sure return attribution |
| S18 | Rename "negative guidance" for w ∈ [−1, 0) (e.g., "weak guidance") | SC-28 | minor (Dom W6) | text: App. A.3, Theorem 5.1(e), p. 20 "(Negative guidance.) Let h > 0 and −1 ≤ w < 0, and merge coincident atoms." | 4 (Dom) | Dom | should_fix | sentence: Thm 5.1(e), Figure 5, Table 3 | interpretive_ambiguity_remains; claim: terminology |
| S19 | Dom Minor Issues and optional items: abstract clause on the substitution form of negative prompting; Cai et al. in §2; optional EDM preconditioned parametrisation for the learned tests | SC-29 | minor [SEVERITY-SOURCE: letter-fallback] | text: Dom Minor Issues 1–2 and Missing Key References (abstract; §2) | 4 [CONFIDENCE-SOURCE: report-level] | Dom | consider | sentence: abstract, §2 | reader_traceability_reduced; section: abstract and §2 |
| S20 | Separate computing the closed-form ranking from testing for exposure; state multi-query amplification; qualify "who alone has them" and the black-box auditor sentence | SC-31 | minor (Persp W2) | text: Impact Statement, p. 9, lines 474–476, "a data holder needs all three to rank the records, and so" and "would an adversary" | 4 (Persp) | Persp | should_fix | sentence: Impact Statement; App. A.1 l. 871 | claim_scope_unsupported; claim: adversary knowledge barrier |
| S21 | Add an idealised adversary model, the harm criterion for blends, and the partial-record reconstruction reading to the Impact Statement | SC-32 | minor (Persp W3) | absence: Impact Statement and Sections 1, 7, 8 — expected a stated adversary model (access, knowledge, goal) and a stated harm criterion for blends; checked Impact Statement, Sections 1–9, Appendix A.1, Appendix A.2, Table 3 | 4 (Persp) | Persp | should_fix | section: Impact Statement | interpretive_ambiguity_remains; section: Impact Statement |
| S22 | Rename "off the training images" to the test it reports, give the joint off-support-and-not-copy share with an interval, and add the held-out non-member control | SC-33 | minor (Persp W4) | text: Section 1, p. 3, lines 139–140, "trained label-noise networks leave the" and "CIFAR-10 training images where the exact field does not" | 4 (Persp) | Persp | should_fix | re_analysis: App. F.1 ratio test on CIFAR-10 test images; §1, §7 wording | claim_scope_unsupported; claim: "off the training images" |
| S23 | Give the pair-average statistic a non-member baseline; put its definition, cosine floor, the 0.082 and 0.077 values and intervals in the submission's App. F.1 | SC-35 | minor (Persp W5; Persp Minor Issue 1) | text: Section 7, p. 8, lines 404–406, "0.170 are nearer in feature space to a pair average" and "than to either image, falling to 0.082 and 0.077 at the 99%" | 4 (Persp) | Persp | should_fix | re_analysis: held-out test images against training pairs; App. F.1 | evidence_gap_remains; section: App. F.1 |
| S24 | Add a paragraph on how record multiplicity and deduplication shift the restricted log-odds, and what Proposition 5.5 then says | SC-36 | minor (Persp W6) | text: Appendix A.1, p. 17, lines 890–891, "records add their weights to one atom, and a blend of two near-duplicates is a copy of both" | 3 (Persp) | Persp | should_fix | section: §5.5 or App. A.1 | interpretive_ambiguity_remains; section: App. A.1 |
| S25 | If feasible, run one composition example at a near-duplicate pair | SC-37 | minor (Persp W6, optional) | text: Appendix A.1, p. 17, lines 890–891 | 3 (Persp) | Persp | consider | new_data: composition run at a near-duplicate pair | evidence_gap_remains; dataset: CIFAR-10 pair selection |
| S26 | Add rows for leak, copy, off-support, replication, memorisation and membership to Table 3; extend the App. A.2 privacy paragraph | SC-38 | minor (Persp W7) | absence: Table 3 and Appendix A.2 — expected a mapping of leak, copy, off-support, replication, memorisation and membership to the instruments the paper uses, with their sources | 4 (Persp) | Persp | should_fix | section: Table 3, App. A.2 | reader_traceability_reduced; table: Table 3 |
| S27 | Persp Minor Issues: zero-false-positive assumption and query in App. A.1; wording of "negative" in the Impact Statement; one standard-deviation convention | SC-39 | minor [SEVERITY-SOURCE: letter-fallback] | text: Persp Minor Issues 2–4 (App. A.1; Impact Statement; §7 and App. F.1) | 3 [CONFIDENCE-SOURCE: report-level] | Persp | consider | sentence: App. A.1, Impact Statement, App. F.1 | interpretive_ambiguity_remains; section: App. A.1 |
| S28 | Fix "elsewhere it is sufficient": distinguish exactness for the profile from exactness for the blend | — | minor (DA MN3) | text: §5.4, p. 6, lines 289-292 "is suﬀicient, not exact"; §1 contribution 2 "elsewhere it is suﬀicient" | 4 (DA) | DA | should_fix | sentence: §5.4, Contribution 2 | interpretive_ambiguity_remains; claim: Contribution 2 sufficiency clause |
| S29 | In §5.5, give both the equal-scale configuration that never blends and the ones that do ((2, 1) and (3, 2)) | — | minor (DA MN4) | text: §5.5, p. 7, lines 372-376 "bility 0.316, and equal scales" | 4 (DA) | DA | should_fix | sentence: §5.5 negative-prompt paragraph | claim_scope_unsupported; claim: equal-scale negative prompts |

### Source-Traceability Checklist

The checklist keeps immutable source order and does not suggest a work order. Author triage (`will_address`, `wont_address`, `not_on_point`) is collected later in the separate sidecar.

- [ ] R1 — obligation `must_fix`: Rebuild the audience and significance case; name Theorems B.5/B.7 for hard conditioning.
- [ ] R2 — obligation `must_fix`: Put the finite-cutoff caveat beside "only reweight"; state the dichotomy as limit-only, or add a uniform finite-cutoff result.
- [ ] R3 — obligation `must_fix`: Use one normalisation of B throughout.
- [ ] R4 — obligation `must_fix`: Make the proof-completeness sentence true.
- [ ] R5 — obligation `must_fix`: Align the supplement's numbering, or add a concordance.
- [ ] R6 — obligation `must_fix`: Put Corollary C.15 and the w = wc case in the main text, or qualify Contribution 2.
- [ ] R7 — obligation `must_fix`: State "number and signs" as a necessary condition on the endpoint law.
- [ ] R8 — obligation `must_fix`: Fill the Table 1 hard shared-label cells and define "not covered".
- [ ] R9 — obligation `must_fix`: Scope the non-transfer sentences to the tested MLPs in d ≤ 2.
- [ ] R10 — obligation `must_fix`: Name the copying metric and report per-record exposure.
- [ ] R11 — obligation `must_fix`: Run the exact-field control through the same pipeline, or state the confound in §7.
- [ ] R12 — obligation `must_fix`: State and verify the conditioning regime of the copying-reduction inference, or withdraw it.
- [ ] R13 — obligation `must_fix`: Add the omitted learned-field rows, drop "reliably", report the spurious w = 0 mass.
- [ ] S1 — obligation `should_fix`: Mark sketches in Table 4.
- [ ] S2 — obligation `should_fix`: Number Proposition C.8 in the main text.
- [ ] S3 — obligation `should_fix`: Reduce main-text density.
- [ ] S4 — obligation `should_fix`: Reorder the contributions.
- [ ] S5 — obligation `should_fix`: Remove the double-blind cues.
- [ ] S6 — obligation `should_fix`: Fix the appendix slips.
- [ ] S7 — obligation `should_fix`: Use a separate symbol for the simplex prior; disambiguate wc.
- [ ] S8 — obligation `should_fix`: Complete the Theorem 5.2 sketch; move the appendix sketch.
- [ ] S9 — obligation `should_fix`: Relabel Table 2's "exact" column.
- [ ] S10 — obligation `should_fix`: Separate by-construction outcomes from falsifiable checks.
- [ ] S11 — obligation `should_fix`: State the ε⁻² requirement as a lemma.
- [ ] S12 — obligation `should_fix`: Add the affine normalisation; replace "every endpoint is determined".
- [ ] S13 — obligation `should_fix`: Correct the two understatements.
- [ ] S14 — obligation `consider`: Analyse mass at class ties under class-label guidance.
- [ ] S15 — obligation `should_fix`: Qualify the composition novelty sentence.
- [ ] S16 — obligation `should_fix`: Report where learned composites end.
- [ ] S17 — obligation `should_fix`: Fix the almost-sure return attribution.
- [ ] S18 — obligation `should_fix`: Rename "negative guidance".
- [ ] S19 — obligation `consider`: Dom Minor Issues and optional items.
- [ ] S20 — obligation `should_fix`: Correct the knowledge-barrier sentences.
- [ ] S21 — obligation `should_fix`: Add a threat model and a harm criterion.
- [ ] S22 — obligation `should_fix`: Rename "off the training images"; joint share; non-member control.
- [ ] S23 — obligation `should_fix`: Calibrate and document the pair-average statistic.
- [ ] S24 — obligation `should_fix`: Add a paragraph on duplication and deduplication.
- [ ] S25 — obligation `consider`: Run one near-duplicate composition example.
- [ ] S26 — obligation `should_fix`: Map the privacy terms in Table 3; extend A.2.
- [ ] S27 — obligation `consider`: Persp Minor Issues.
- [ ] S28 — obligation `should_fix`: Fix the "elsewhere it is sufficient" clause.
- [ ] S29 — obligation `should_fix`: Give the blending equal-scale configurations.

### Questions for Authors (answer each in the response)

| Question | Linked roadmap item |
|---|---|
| Meth Q1: uniformity of the o(1) in (26), and how the mean-square bound depends on the upper bound of w | S8 |
| Meth Q2: certified versus proxy counts in the triangle column of Table 2 | S9 |
| Meth Q3: which normalisation of B is meant in Contribution 2 and in the triangle rows | R3, S7 |
| Meth Q4: the ε⁻² claim as a lemma | S11 |
| Dom Q1: positive mass at class ties under class-label guidance | S14 |
| Dom Q2: whether the positive-prior conclusion covers cascaded-model noise augmentation (the seat marks its recollection of that practice [UNVERIFIED]) | no roadmap item; answer in the response |
| Dom Q3: off-atom fractions of the non-composite arms on the triangle | S16 |
| Dom Q4: whether the attracting tie survives the reverse SDE with exact scores | no roadmap item; answer in the response |
| Persp Q1: which copying metric is meant | R10 |
| Persp Q2: which adversary model is assumed | S20, S21 |
| Persp Q3: joint share with intervals; ratio test on exact-field samples and held-out images | S22, R11 |
| Persp Q4: non-member baseline for the pair-average statistic | S23 |

The references that Persp marks [UNVERIFIED] are the seat's search leads, not confirmed citations. The authors should verify their metadata before citing any of them.

### Response Letter Template

Please respond to every roadmap item (R1–R13, S1–S29) and every question above, using the format in `templates/revision_response_template.md`. The response must include:
1. a response and a description of the change for each Required Revision;
2. a response for each Suggested Revision, saying whether it was adopted and, if not, why;
3. change markup in the revised manuscript;
4. a cross-reference table of new page and line numbers, covering both the submission and the supplementary extended version.

A decision not to address a required item must be stated explicitly. It stays visible as unresolved at re-review.

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`. No deadline, duration or work estimate is inferred.

---

## Part 3: Reviewer Report Summary (Appendix)

### Step 1a: Reviewer Summary Matrix

| Item | Journal-Fit Reviewer (EIC) | Meth | Dom | Persp | DA |
|---|---|---|---|---|---|
| Overall recommendation | Borderline for the main track; leans Major Revision ("preliminary overall signal ... not a decision") | Minor Revision | Minor Revision | Minor Revision (privacy and measurement perspective only) | N/A, findings only |
| Confidence / scope disclosure | No report-level score; per-finding 4–5. Does not judge proof correctness, precedence or privacy semantics | 4; lower on learned experiments and literature placement | 4; proofs not verified (Meth's remit) | 3; takes the theorems as stated | Per-finding 3–5; spot-checked Thm 5.1 and Thm 5.4(d) |
| Key strengths | S1 honest regime map; S2 sharp threshold; S3 auditable precedence; S4 navigable appendix; S5 specific reproducibility statement; S6 conceptual takeaway | S1 one template, checked per intervention; S2 null-set transfer; S3 Lyapunov–Perron construction; S4 critical case settled; S5 counterexamples; S6 interval certificates; S7 status labels; S8 Table 2 recomputes | S1 accurate version-specific precedence; S2 answers an open question of Liu & Zuazua v2; S3 idealisation limits stated; S4 links to composition, Hopfield and interpolation work; S5 schedules match practice; S6 learned claims mostly scoped | S1 neither guarantee nor attack; S2 deployment gaps stated; S3 atomless not treated as private; S4 calibrated copy descriptor; S5 endpoint-noise argument | Explicit scope; closed-form threshold; certified sink balls; full appendix disclosure |
| Key weaknesses | W1–W8 (1 Major, 7 Minor), see Step 1b | W1–W9 (all Minor), see Step 1b | W1–W6 (all Minor), see Step 1b | W1–W7 (1 Major, 6 Minor), see Step 1b | CRITICAL 0; MAJOR M1–M4; minor MN1–MN7 |
| Questions | 0 | 4 | 4 | 4 | 0 |
| Minor Issues list | 0 | 2 | 3 | 4 | 7 (MN1–MN7) |

### Step 1b: Weakness Sub-Claim Inventory

Every (sub-claim, non-DA seat) pair not listed below is `not-mentioned`. DA rows are recorded but are not counted in the consensus.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | EIC W1 (significance case, designer audience) | EIC | raised | text: §1, p. 1 right column beside l. 036 and p. 2 l. 078–079 | major | 4 |
| SC-1 | Dom W3 (audience framing) | Dom | disputed (severity) | text: §1, p. 1–2 "The results are addressed to theorists of" and "but we know of no" | minor | 4 |
| SC-1 | DA M3 | DA | corroborated (not counted) | text: §1, p. 1, lines 041-043; §1, p. 2, line 081 | major | 4 |
| SC-2 | EIC W1 (limit statement only; caveat placement) | EIC | raised | text: §1, p. 1 right column beside l. 036 and p. 2 l. 078–079 | major | 4 |
| SC-2 | DA M2 | DA | corroborated (not counted) | text: §8 Limitations, p. 8, lines 414-419 | major | 4 |
| SC-3 | EIC W2 (B parameterisation) | EIC | raised | text: §1, Contributions item 2, p. 2, l. 105–106, versus §5.5, p. 6 beside l. 318–319 | minor | 5 |
| SC-3 | Meth W1 (two normalisations of B) | Meth | corroborated | text: p. 2, Contribution 2, review lines 105-106 | minor | 5 |
| SC-3 | DA MN1 | DA | corroborated (not counted) | text: §1 contribution 2, p. 2, lines 105-107; abstract, p. 1, line 031 | minor | 5 |
| SC-4 | EIC W3 (completeness statement) | EIC | raised | text: Reproducibility statement, p. 16, l. 844, versus p. 30, l. 1631 | minor | 5 |
| SC-4 | Meth W8 (completeness statement) | Meth | corroborated | text: p. 16, reproducibility statement, review line 844 | minor | 5 |
| SC-5 | EIC W3 (Table 4 does not flag sketches) | EIC | raised | text: Reproducibility statement, p. 16, l. 844 | minor | 5 |
| SC-6 | EIC W4 (supplement numbering) | EIC | raised | text: §5.5, p. 7 beside l. 363 | minor | 5 |
| SC-6 | Meth W8 and Meth Minor Issue 2 | Meth | corroborated | text: p. 16, reproducibility statement, review line 844 | minor | 5 |
| SC-7 | EIC W5 (promote Corollary C.15) | EIC | raised | text: Abstract, p. 1, l. 038, and §7, p. 8 beside l. 400 | minor | 4 |
| SC-7 | Meth W2 (w = wc half not in main text) | Meth | corroborated | text: p. 7, Sec. 5.3, review line 365 | minor | 5 |
| SC-8 | EIC W5 (Proposition C.8 only in prose) | EIC | raised | text: Abstract, p. 1, l. 038 | minor | 4 |
| SC-9 | EIC W5 (density) | EIC | raised | text: Abstract, p. 1, l. 038, and §7, p. 8 beside l. 400 | minor | 4 |
| SC-10 | EIC W6 (contributions list) | EIC | raised | text: §1, Contributions item 4, p. 2 beside l. 091 | minor | 4 |
| SC-11 | EIC W7 (double-blind cues) | EIC | raised | text: Reproducibility statement, p. 15, l. 817 | minor | 5 |
| SC-12 | EIC W8 (appendix slips) | EIC | raised | text: Appendix A.4, p. 21, l. 1141 | minor | 5 |
| SC-13 | Meth W1 (simplex convention) and Meth Minor Issue 1 (wc) | Meth | raised | text: p. 2, Contribution 2, review lines 105-106 | minor | 5 |
| SC-14 | Meth W3 (Theorem 5.2 sketch) | Meth | raised | text: p. 5, Sec. 5.2, review line 268 | minor | 5 |
| SC-15 | Meth W4 (Table 2 "exact") | Meth | raised | text: p. 8, Table 2 caption, review line 386 | minor | 5 |
| SC-16 | Meth W5 (by-construction statements) | Meth | raised | text: p. 79, Figure 9 caption, review line 4327 | minor | 4 |
| SC-17 | Meth W6 (ε⁻² requirement) | Meth | raised | text: p. 8, Sec. 6, review line 400 | minor | 4 |
| SC-18 | Meth W7 ("fixed by the number and signs") | Meth | raised | text: p. 2, Sec. 1, review line 100 | minor | 5 |
| SC-18 | DA MN2 | DA | corroborated (not counted) | text: §1 "What the answer changes", p. 2, lines 099-101 | minor | 5 |
| SC-19 | Meth W7 (Contribution 1 omits Σc_k = 1) | Meth | raised | text: p. 2, Sec. 1, review line 100 | minor | 5 |
| SC-20 | Meth W7 ("every endpoint is determined there") | Meth | raised | text: p. 2, Sec. 1, review line 100 | minor | 5 |
| SC-21 | Meth W9 (two understatements) | Meth | raised | text: p. 20, App. A, review line 1095 | minor | 5 |
| SC-22 | Dom W1 (Table 1 shared-label column) and Dom Minor Issue 3 | Dom | raised | text: Table 1 caption, p. 3 | minor | 4 |
| SC-22 | DA MN6 | DA | corroborated (not counted) | table: Table 1, p. 3, row "Positive field mixtures", column "Hard, shared labels" | minor | 4 |
| SC-23 | Dom W1 (stronger option, new analysis) | Dom | raised | text: Table 1 caption, p. 3 | minor | 4 |
| SC-24 | Dom W2 (composition novelty) | Dom | raised | text: App. A.2, Composition, p. 18 | minor | 4 |
| SC-25 | Dom W4 (where learned composites end) | Dom | raised | text: App. F.2, Learned guided label averaging, p. 76 | minor | 3 |
| SC-26 | Dom W4 (scope of "miss") | Dom | raised | text: App. F.2, p. 76 | minor | 3 |
| SC-26 | DA MN5 | DA | corroborated (not counted) | text: §1, p. 3, lines 136-139 | minor | 4 |
| SC-27 | Dom W5 (attribution) | Dom | raised | text: §1, p. 1 | minor | 3 |
| SC-28 | Dom W6 ("negative guidance") | Dom | raised | text: App. A.3, Theorem 5.1(e), p. 20 | minor | 4 |
| SC-29 | Dom Minor Issues 1–2; optional EDM reference | Dom | raised | untyped in source (abstract; §2) | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-30 | Persp W1 (aggregate versus per-record) | Persp | raised | text: Impact Statement, p. 9, lines 469–471 | major | 3 |
| SC-31 | Persp W2 (knowledge barrier) | Persp | raised | text: Impact Statement, p. 9, lines 474–476 | minor | 4 |
| SC-32 | Persp W3 (threat model) | Persp | raised | absence: Impact Statement and Sections 1, 7, 8 | minor | 4 |
| SC-33 | Persp W4 (wording, joint share, non-member control) | Persp | raised | text: Section 1, p. 3, lines 139–140 | minor | 4 |
| SC-34 | Persp W4 (exact field through the same pipeline) | Persp | raised | text: Section 1, p. 3, lines 139–140 | minor | 4 |
| SC-34 | DA MN7 | DA | corroborated (not counted) | text: §7, p. 8, lines 403-405 | minor | 3 |
| SC-35 | Persp W5 (pair-average statistic) and Persp Minor Issue 1 | Persp | raised | text: Section 7, p. 8, lines 404–406 | minor | 4 |
| SC-36 | Persp W6 (deduplication paragraph) | Persp | raised | text: Appendix A.1, p. 17, lines 890–891 | minor | 3 |
| SC-37 | Persp W6 (optional near-duplicate run) | Persp | raised | text: Appendix A.1, p. 17, lines 890–891 | minor | 3 |
| SC-38 | Persp W7 (privacy terms, security bridge) | Persp | raised | absence: Table 3 and Appendix A.2 | minor | 4 |
| SC-39 | Persp Minor Issues 2–4 | Persp | raised | untyped in source (App. A.1; Impact Statement; App. F.1) | minor [SEVERITY-SOURCE: letter-fallback] | 3 [CONFIDENCE-SOURCE: report-level] |
| — (DA-M1) | DA M1 (regime re-admitted) | DA | raised (DA only) | text: Impact Statement, p. 9, lines 466-471; §1, p. 2, line 085 | major | 4 |
| — (DA-M4) | DA M4 (favourable subset) | DA | raised (DA only) | text: §7, p. 8, line 438; §1 contribution 4, p. 2 | major | 4 |
| — (DA-MN3) | DA MN3 ("elsewhere it is sufficient") | DA | raised (DA only) | text: §5.4, p. 6, lines 289-292 | minor | 4 |
| — (DA-MN4) | DA MN4 (equal-scale example) | DA | raised (DA only) | text: §5.5, p. 7, lines 372-376 | minor | 4 |

### Journal-Fit Review Report Summary
- Recommendation: borderline for the main track; leans Major Revision. Confidence: per-finding 4–5 [CONFIDENCE-SOURCE: per-finding; no report-level score].
- Key Point: The theory is substantial, clearly scoped and in scope. Of the two named audiences, only memorisation theorists are served once the paper's own qualifiers apply (W1). The remaining issues concern presentation and the submission package.

### Reviewer 1 (Methodology) Summary
- Recommendation: Minor Revision. Confidence: 4.
- Key Point: Every headline proof checks, including the Lyapunov–Perron construction and the critical case w = wc. The defects are in notation (B), main-text sketches, numerical-status labels and prose quantifiers, and none needs new mathematics.

### Reviewer 2 (Domain) Summary
- Recommendation: Minor Revision. Confidence: 4.
- Key Point: Precedence is accurate against the cited 2026 versions, and the tie-mass result answers a question left open by Liu & Zuazua v2. The main domain gap is the Table 1 hard shared-label column, which omits what Liu & Zuazua v2 Corollary 3.7 already establishes.

### Reviewer 3 (Perspective) Summary
- Recommendation: Minor Revision (privacy and measurement perspective only). Confidence: 3.
- Key Point: The privacy framing is careful, but "only reweight" is read against an aggregate copy rate rather than per-record exposure (W1, Major). The replication wording outruns its instruments.

### Devil's Advocate Summary
- Recommendation: N/A, findings only.
- Key Challenge: No unresolved Critical challenge. The strongest challenge (M1–M3 and the Strongest Counter-Argument) is that the t → 1 endpoint support is a discontinuous functional that no fitted model inherits and no replication criterion measures, so the paper's value has to be argued as mathematics of the regression target.

### Full Reviewer Reports

The five complete Phase 2 reports, and their Phase 1 cards, are in this panel directory:
- `eic.phase2.md` and `eic.phase1.md`
- `methodology.phase2.md` and `methodology.phase1.md`
- `domain.phase2.md` and `domain.phase1.md`
- `perspective.phase2.md` and `perspective.phase1.md`
- `da.phase2.md` and `da.phase1.md`

---

## Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review. The reviewers agree that the mathematical core is sound and new. The revision should make the paper's claims about audiences, replication and trained samplers match what the theorems and experiments establish.

Sincerely,
Editorial Synthesizer, on behalf of the review panel

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Liu, K. et al. (2026) "Convergence of Singular Dynamics Driven by Mixed Logarithmic Heat Gradients" arXiv:2605.12231 | Found in an index |
| R2 | 2 | Karras, T. et al. (2022) "Elucidating the Design Space of Diffusion-Based Generative Models" arXiv:2206.00364 | Found in an index |
| R3 | 1 | Carlini, N. et al. (2023) "Extracting training data from diffusion models" arXiv:2301.13188 | Found in an index |
| R3 | 2 | Somepalli, G. et al. (2023) "Diffusion art or digital forgery? Investigating data replication in diffusion models" arXiv:2212.03860 | Found in an index |
| R3 | 3 | Somepalli, G. et al. (2023) "Understanding and mitigating copying in diffusion models" | Found in an index |
| R3 | 4 | Pizzi, E. et al. (2022) "A self-supervised descriptor for image copy detection" arXiv:2202.10261 | Found in an index |
| R3 | 5 | Yoon, T. et al. (2023) "Diffusion probabilistic models generalize when they fail to memorize" | Title not matched; no DOI or arXiv ID to check |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 34 of 34 findings from 5 reviewers: it marked 0 as contradicted, and 5 cannot be checked from the manuscript alone.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 59: ICML (the initials before its parentheses do not spell it)
- Body, line 696: ICLR (the initials before its parentheses do not spell it)
- Body, line 880: ECCV (the initials before its parentheses do not spell it)
- Body, line 922: CVPR (the initials before its parentheses do not spell it)
- Body, line 5653: ROS2 (the initials before its parentheses do not spell it)
- Body, line 5710: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 58 | Not defined | CIFAR | 32 |
| Body | 108 | Not defined | MLP | 4 |
| Body | 183 | Not defined | AND | 3 |
| Body | 223 | Not defined | PN | 37 |
| Body | 420 | Not defined | PL | 75 |
| Body | 441 | Not defined | DL | 2 |
| Body | 587 | Not defined | CFM | 7 |
| Body | 611 | Not defined | SSCD | 2 |
| Body | 628 | Not defined | ODE | 10 |
| Body | 675 | Not defined | AI | 2 |
| Body | 714 | Not defined | ETH | 1 |
| Body | 745 | Not defined | RK4 | 10 |
| Body | 756 | Not defined | USENIX | 1 |
| Body | 760 | Not defined | CVF | 3 |
| Body | 760 | Not defined | IEEE | 4 |
| Body | 799 | Not defined | MCMC | 2 |
| Body | 838 | Not defined | NJ | 1 |
| Body | 863 | Not defined | PDE | 1 |
| Body | 945 | Not defined | CADS | 1 |
| Body | 1146 | Not defined | GPU | 2 |
| Body | 1146 | Not defined | NVIDIA | 1 |
| Body | 1147 | Not defined | CUDA | 3 |
| Body | 1176 | Not defined | CPU | 2 |
| Body | 1307 | Not defined | OR | 1 |
| Body | 1803 | Not defined | DTi | 2 |
| Body | 1994 | Not defined | EhU | 1 |
| Body | 2465 | Not defined | HT | 3 |
| Body | 2465 | Not defined | ZT | 5 |
| Body | 2556 | Not defined | FM | 1 |
| Body | 2567 | Not defined | SDE | 1 |
| Body | 2614 | Not defined | DKL | 7 |
| Body | 2759 | Not defined | RLet | 1 |
| Body | 2815 | Not defined | BL | 1 |
| Body | 2918 | Not defined | KL | 2 |
| Body | 2969 | Not defined | CovQ | 1 |
| Body | 3069 | Not defined | RK | 2 |
| Body | 3125 | Not defined | XR | 1 |
| Body | 3837 | Not defined | LSODA | 2 |
| Body | 3859 | Not defined | tPL | 1 |
| Body | 3991 | Not defined | DA | 10 |
| Body | 3995 | Not defined | rDA | 1 |
| Body | 4100 | Not defined | CN | 9 |
| Body | 4214 | Not defined | DQ | 1 |
| Body | 4224 | Not defined | kDQ | 2 |
| Body | 4228 | Not defined | CK | 6 |
| Body | 4247 | Not defined | kDEk | 1 |
| Body | 4247 | Not defined | kDRk | 1 |
| Body | 4314 | Not defined | BR0 | 5 |
| Body | 4367 | Not defined | wIL | 1 |
| Body | 4384 | Not defined | IL | 8 |
| Body | 4444 | Not defined | PK | 1 |
| Body | 4704 | Not defined | CS | 7 |
| Body | 4708 | Not defined | PCS | 1 |
| Body | 4713 | Not defined | CO | 2 |
| Body | 4717 | Not defined | kCO | 1 |
| Body | 4717 | Not defined | kCS | 1 |
| Body | 4725 | Not defined | DF | 7 |
| Body | 4725 | Not defined | NF | 8 |
| Body | 4730 | Not defined | DF2 | 1 |
| Body | 4941 | Not defined | LR | 1 |
| Body | 5140 | Not defined | SiLU | 1 |
| Body | 5148 | Not defined | DDPM | 1 |
| Body | 5298 | Not defined | DOP853 | 1 |
| Body | 5402 | Not defined | LIMIT | 2 |
| Body | 5416 | Not defined | PrN | 1 |
| Body | 5523 | Not defined | RS | 2 |
| Body | 5530 | Not defined | RS2 | 1 |
| Body | 5583 | Not defined | LF | 1 |
| Body | 5587 | Not defined | PLF | 1 |
| Body | 5955 | Not defined | README | 1 |
