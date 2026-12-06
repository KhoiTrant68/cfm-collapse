# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` remains unavailable until a closed profile artifact and replay validator bind the exact target fields to the completed panel's `execution_topology_sha256`. Every seat also reports `NOT_CALIBRATED`.

## Criteria Binding

All five seats disclose `criteria_binding_unavailable` (EIC, R1, R2, R3 and DA Phase 1 scoring plans; the R2 and R3 Phase 2 reports repeat it). This is an explicitly unbound run. **No claim of conformance with ICML 2027 reviewing criteria is made anywhere in this package.** The venue is used only as the author-confirmed target. Fit is judged from field-general expectations for a top machine-learning conference.

## Manuscript Information

- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Manuscript ID**: not provided
- **Target**: ICML 2027, main track, full research paper (8-page main text, unlimited appendix that reviewers need not read). This target is author-confirmed; see Criteria Binding.
- **Submission Date**: not provided
- **Decision Date**: 2026-12-05
- **Review Round**: 1 (fresh panel configuration `paperA-2026-12-05-icml`, built from `manuscript.txt` only)

## Review Panel Provenance (#540/#740)

The carrier was rendered from the replay-validated carrier `provenance_carrier.json` (status `valid`) and its artifact. No value below is inferred.

- **Typed artifact**: `panel_provenance.json` (carrier `provenance_carrier.json`, `review-panel-provenance-carrier/1.0`, status `valid`)
- **Artifact SHA-256**: `b6a1935162c044c00a76b5a48727364d1471200f33560d14ce5081453baf8e70`
- **Panel ID**: `paperA-2026-12-05-icml`
- **Normalized manifest SHA-256**: `a3bfefb8cd78955b64af985becf2c02e5b3ede54303e3e8da31f4bf3f55e3aa6`
- **Execution topology SHA-256**: `ba4de2cf08761c7f478a4d22252e1c234f07e2b96cfc887197ff296a1c11b059`
- **Contract**: `reviewer/reviewer_full/v2`, contract SHA-256 `e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`
- **Fresh-context scope**: `within_panel_attempt_only`. This does not compare retries or prior rounds.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-a3eba98b3a51cf129 | false | claude | anthropic | null |
| R1 | methodology | model | subagent-a563b2ba96d328125 | false | claude | anthropic | null |
| R2 | domain | model | subagent-a46f49dabfd631109 | false | claude | anthropic | null |
| R3 | perspective | model | subagent-aec00eada90256558 | false | claude | anthropic | null |
| DA | da | model | subagent-a0f70d255f1c1fea3 | false | claude | anthropic | null |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | false |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Binary independence claim**: Not computed (`independence_claim: not_computed_from_personas`). Persona and role diversity prove only `role_separated`. The panel is not called independent.
- **Correlated-error disclosure** (required, reason `same_model_family`): All model-executed review seats used one model family; role separation does not remove correlated-error risk.
- **Cross-model verification**: not active for this run. Step 4b (blind cross-model decision check) was not executed, and no `[CROSS-MODEL-CHECKPOINT]` is recorded. The decision below is single-family. No human reviewer took part.

---

# Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Which Interventions Keep the Exact Conditional Flow on Its Training Set?", targeted at the ICML 2027 main track. Five role-separated review seats reviewed the manuscript: a Journal-Fit Reviewer, a methodology reviewer (R1), a domain reviewer (R2), a perspective reviewer (R3) and a Devil's Advocate (DA). The execution provenance of the panel is reported above and is not reduced to an independence claim. All five seats ran on one model family, so their errors may be correlated.

## Decision

### Major Revision

The sprint contract decides this mechanically. Condition F2 fired (severity 90, "any mandatory dimension scores 'block'"), and its action is major revision. The block is the Devil's Advocate's D3 (argumentative coherence) score, which the DA classed `repairable`, not fatal. No fatal block exists, so F1 (reject) did not fire. F3 and F5 also fired, at lower severity. The audit lines are in the Synthesis Record.

Every seat reports that the mathematics is sound wherever it was checked (R1 re-derived the critical case, the template lemmas and the N-atom reduction). The revision asked for is about **how the claims are scoped and framed**, not about new results. Re-review is required because the headline claim must be restated and the restatement checked against the theorems.

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|----------|------|---------------|------------|
| Journal-Fit Reviewer (EIC) | Senior Area Chair profile, ICML main track; theory of diffusion/flow models | Major Revision | 4 (seat) |
| Reviewer 1 (methodology) | Nonlinear/nonautonomous ODE dynamics; validated numerics | Not stated as a recommendation; scores D1 warn, D3 warn ("reservations are about local completeness ... not about correctness") | per finding 3–5; no seat score stated |
| Reviewer 2 (domain) | Theory of diffusion/flow matching; memorisation; guidance and composition | Minor Revision (domain seat only) | 4 |
| Reviewer 3 (perspective) | ML privacy and security; extraction and replication | Minor Revision (perspective seat only) | 4 |
| Devil's Advocate | Fixed adversarial seat | N/A, findings only (D3 block, repairable; 0 CRITICAL, 4 MAJOR) | N/A, per finding only |

Confidence values are the seats' own disclosures of scope and uncertainty. They are not used as weights anywhere in this package.

## Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R4 | Headline "composition is the only intervention in this map that leaves the training set" conflicts with Table 1's endpoint-noise row | EIC W3, R1 W3, DA M1 | `text: Section 9, p. 8 "composition is the only intervention in this map that"`; `table: Table 1, row "Endpoint noise ρ > 0"` | REV-04 (R4), resolved together with REV-27 (R6) |
| R5 | The exact field is offered as a "worst-case reference" for a data holder, but no ordering argument supports this and the paper's own learned-network evidence points the other way | R3 W1, DA M3 (EIC disputing; arbitrated) | `text: App. A.1 "field returns for any label as a worst-case reference"`; `text: App. F.2 line 4208 "one seed places 0.92 of its sources at the midpoint"` | REV-19 (R5) |
| R6 | The headline puts the mechanism in "composition", but the theorems support a sign rule on three or more fields, and a non-compositional negative-prompt recipe blends with probability 0.316 | DA M1 | `text: Sec. 9 line 438 "composition is the only intervention in this map that" vs App. F.2 line 3933 "gives 0.316"` | REV-27 (R6) |

These three are the content of the DA's D3 block ("A headline claim relied on for the contribution is stronger than what the proofs or checks establish"), which is what fired F2. The other must-fix items (R1, R2, R3, R7) bear on the decision through F3 (several mandatory dimensions at warn) and through the Major findings of the EIC, R2 and DA.

## Consensus Analysis

Consensus is counted per sub-claim over the four non-DA seats (EIC, R1, R2, R3). Silence is not counted as agreement. The full inventory is in the Synthesis Record (Step 1b).

### Points of Agreement (Consensus)

**[CONSENSUS-4]**: none. No sub-claim was raised or corroborated by all four non-DA seats.

**[CONSENSUS-3]**: none. No sub-claim reached three of four non-DA seats.

**Corroborated findings (2/4 non-DA seats, no conflict)**. These fall below the consensus bar but are action-bearing on their anchored evidence:
1. **SC-1**: the "only intervention in this map" headline contradicts Table 1's endpoint-noise row. Raised by EIC W3 and R1 W3; R2 and R3 silent. The DA (M1) also raises it. → R4
2. **SC-6a**: the global blend results hold only for positive priors on identifying labels. Standard composition of shared class or text labels has only local results (Thm B.7), and the main text should say what is known there. Raised by EIC W1 and R2 W1, both Major; R1 and R3 silent on this sub-claim. → R1
3. **SC-9b**: outside the two-atom and symmetric cases, the exact threshold is only sufficient, and the abstract and contributions do not say so. Raised by EIC W6 and R1 W2; R2 and R3 silent. → S3
4. **SC-13a**: the fixed-step RK4 stress test is presented as evidence even though it "cannot fail". Raised by R1 W5 and by EIC (minor issue 3); R2 and R3 silent. The DA (minor point ii) also raises it. → S4

**Points of strength that several seats name** (not consensus labels, recorded for balance):
- The new content (Thm 5.3 threshold w_c = 1/sinh² B, Thm 5.4, Prop 5.5) is real and clean (EIC S2, R2 S3, R1 S2, S5, DA core thesis).
- The paper credits prior work honestly for the fixed-strength cores of Thms 5.1/5.2 (EIC S3, R2 S1/S2, DA minor iv).
- The proofs are rigorous where checked, including the critical case w = w_c and the quantitative N-atom reduction (R1 S1–S3, S5).
- The numerical layer is candid about proxies and artefacts (R1 S4; DA core-thesis paragraph).
- The scope caveats are mostly where a privacy reader will see them (R3 S1, S2; EIC S4).

### Points of Disagreement

**Disagreement 1: "Worst-case reference" framing (SC-4)**
- **R3 view** (W1, Major): "worst-case" implies an ordering under which a trained sampler leaks no more than the exact field. Section 6 gives no such bound. In App. F.1, trained label-noise U-Nets produce off-support samples, 0.170 of which are nearer a pair average than either endpoint, which is a blend-type output the exact field excludes under label noise. Drop "worst-case" or argue for it. The DA (M3) makes the same point using App. F.2, where a learned single-label-guidance network puts 0.92 of its sources at the midpoint in one seed and the exact field provably ends on atoms.
- **EIC view** (S4; W1 suggestion): the practical framing is "proportionate". W1 suggests the authors argue for the regime "for example, as a worst-case reference for a data holder".
- **Disagreement type**: Direction disagreement (drop or justify the phrase, versus use it as the significance argument).
- **Editor's Resolution**: R3's position is adopted. The authors must either replace "worst-case" with a term that implies no ordering ("idealised" or "memorising-limit" reference), or supply an argument that bounds trained-sampler leakage by the exact field. EIC's underlying request stands: the paper must make an explicit case for why the exact-field, positive-prior object matters (R1/R2). It must make that case on a basis other than an unproven worst-case ordering.
- **Resolution Rationale**: Evidence comes first. The manuscript (App. A.1 l. 1069; App. F.2 l. 4208–4210, "These are errors of the learned field, whose exact endpoints are atoms almost surely") confirms the counter-evidence R3 and the DA cite. EIC used "worst-case" only as an example inside a suggestion, and disclosed that it did not audit the numerics or learned-network protocols. Threat-model wording falls within R3's remit (D4). → R5

**Disagreement 2: Severity of main-text self-containment (SC-7)**
- **EIC view** (W2, Major): Thms 5.1/5.2, Fact 4.1 and Thm 4.2 are stated in full only in App. A.3. The (S1)/(S2) template is only in the appendix, and Section 7 is largely pointers. ICML reviewers need not read appendices.
- **R1 view** (W8, Minor): the same gap (no formal Thm 5.2 statement; Cor. C.13 not stated in the main text). R1 rates it Minor and notes "the D5 owner may weigh this differently".
- **Disagreement type**: Severity disagreement. The remedies are compatible.
- **Editor's Resolution**: The item is a must-fix editorial obligation. Each seat's severity is kept as transported (EIC major, R1 minor).
- **Resolution Rationale**: Expertise comes first. Venue self-containment is a D5 matter, D5 belongs to EIC, and R1 explicitly defers to that owner. Both seats agree on what to do: add compact formal statements of Thm 5.2(a)/(c) and Cor. C.13, and a template and notation box. → R3

**Disagreement 3: Whether fixed-step samplers reduce blend risk (SC-20)**
- **R3 view** (W2, Minor): the reassurance in the Impact Statement and Section 1 ("needed stiff integration that fixed-step samplers do not provide") depends on the numerical coding. In App. F.2, logit-coded fixed-step RK4 lands at the midpoint with fractions that match the exact basin probabilities, and the paper calls this "a rounding effect".
- **EIC view** (S4): the Impact Statement's framing, including that blend basins need stiff integration, is proportionate.
- **Disagreement type**: Existence disagreement (on whether the reassurance is supported).
- **Editor's Resolution**: R3's position is adopted at R3's severity (minor). The authors should state that whether fixed-step samplers reach the blend depends on the parameterisation and the floating-point representation, cite both outcomes in App. F.2, and drop any suggestion that fixed-step sampling mitigates the risk.
- **Resolution Rationale**: Evidence comes first. The manuscript confirms the passage R3 cites (App. F.2 l. 3836, "This agreement is a rounding effect."). EIC's praise concerns the overall tone and was given without auditing the numerics (a declared blind spot). R1 S4 praises the same positive control as honest reporting and does not dispute R3's reading. → S16

No other conflicts were found. Every remaining sub-claim is a single-seat or corroborated finding with no disputing seat.

## Devil's Advocate Adjudication

The DA reported **no CRITICAL findings**: its CRITICAL table is empty. The terminal gate is therefore empty (`da_critical_adjudications: []`), and no `C<n>` adjudication or rejection rationale applies. The DA scored D3 `block` with `block_class: repairable`, backed by four MAJOR findings. Under the contract that block is decision-bearing: it is the input that fires F2. It is not softened here (the forbidden-operations list applies). Each Major is adjudicated visibly below against the manuscript.

| DA finding | DA argument | Corroboration by other seats | Editor's assessment | Required author response |
|---|---|---|---|---|
| M1 (conf. 5) | The headline names the wrong class. The theorems give a sign rule on three or more fields. A non-compositional recipe (a positive prompt for a plus a milder negative prompt favouring a, unconditional base) blends with probability 0.316. Table 1's endpoint-noise row also falsifies "only ... in this map". | Table-1 part: EIC W3, R1 W3. Negative-prompt part: no other seat. | **Upheld.** The manuscript contains the recipe and its 0.316 result (App. F.2 l. 3931–3933). The Section 5.5 main-text gloss is scoped to conjunctions (l. 348–351). Thm 5.2 and Prop 5.5 are stated on combinations of fields, not on composition. No proof changes. | Scoped restatement of the headline across abstract, Contribution 1, Fig. 3, Section 9 and Impact Statement (R4, R6). |
| M2 (conf. 4) | App. A.1's statement that blends arise "for conditions that conflict at a tie, favouring different examples" is false in general, because both prompts favour the same atom in the 0.316 recipe. | None. | **Upheld.** The manuscript states it generally (App. A.1 l. 802–803), while Section 5.5 (l. 348–349) keeps it to conjunctions. The sentence contradicts the paper's own computation. | Restrict or rewrite the A.1 gloss to the sign condition of Prop. 5.5 (R7). |
| M3 (conf. 4) | "Worst-case reference" is asserted, not argued. Learned single-label guidance blends (0.92 in one seed) where the exact field provably ends on atoms. | R3 W1 (Major). EIC disputes (S4, W1). | **Upheld** after arbitration (Disagreement 1). | Replace the term or supply an ordering argument (R5). |
| M4 (conf. 3) | Rival account: blends are an artefact of an ε⁻²-stiff boundary layer. Prop. D.1 removes them from every regular field and Table 2 shows networks never reach them, so the dichotomy has little established bearing on samplers. The DA calls this a cap on significance, not a coherence failure. | EIC W1 (Major; "the exact field is not reached by trained networks"). R2 W1 on regime (different sub-claim). | **Upheld as a framing requirement**, not as a defect in the argument (the DA's own position). The paper partly concedes it (Sec. 6 l. 363). | State explicitly what a reader should and should not conclude for trained samplers given Prop. D.1 and Table 2 (R2). |

DA minor points (i)–(v) are not tabled findings. They are carried where a seat corroborates them: (i) → S9, (ii) → S4, (iii) → S22, (iv) noted as a strength, (v) → R3.

## Decision Rationale

The contract governs the decision. The role-scoped matrix gives D3 = block (DA, repairable; R1 warn) and every other dimension = warn. F2 fires and has the highest severity among the fired conditions, so the action is major revision. F3 (four mandatory dimensions at warn or worse under the majority quantifier) carries the same action and fires independently. No seat declared a fatal block, so reject is not available under the contract. No seat found a mathematical error either: R1 checked the template lemmas, Theorem 5.3's barrier and cubic bounds, the N-atom reduction and the critical case w = w_c and found them "consistent".

The seats' narrative recommendations differ: EIC Major Revision; R2 and R3 Minor Revision on their own dimensions; R1 no stated recommendation, with both of its dimensions at warn. The contract outcome does not rest on these. Still, the disagreement is mostly about severity and dimension, not substance. All seats locate the problems in how the claims are scoped and framed.

Three issues need re-review rather than a handling-editor check:
- **The headline quantifier** (R4, R6). It contradicts Table 1 and the paper's own 0.316 negative-prompt computation. The correct statement is a sign rule on three or more fields.
- **The "worst-case reference" framing** (R5). Arbitration found it unsupported on the paper's own evidence.
- **The significance case** (R1, R2). The regime excludes shared-label classifier-free guidance, and trained networks do not reach the exact field. Two seats rated this Major.

Each of the three can be repaired without new theorems. Each changes the contribution statement, and the next round must check that change against Thms 5.2–5.5.

A Minor Revision would be inconsistent with the fired condition. The forbidden-operations list rules out softening it, and on substance the headline restatement is not a copy-edit. A Reject would require a fatal block or an unrepairable failure, and no seat reported one.

The Required Revisions follow in immutable source order. The Suggested Revisions carry the remaining single-seat and corroborated findings.

---

# Part 2: Revision Roadmap

Items are keyed to sub-claim IDs and listed in **immutable source order**. The primary source position orders the items: fixed seat order EIC, R1, R2, R3, DA, then finding ordinal, then sub-claim ordinal. Ordinals are W<n> → n for the four non-DA seats and M<n> → n for the DA. Seat minor issues and DA untabled minor points continue the ordinals after the last finding. EIC minor issue k is ordinal 6 + k; DA minor point (i)–(v) is ordinal 5–9. Severity, obligation class, cost and author choice never enter the order.

`R<n>` numbers the `must_fix` items in that order. `S<n>` numbers the `should_fix` and `consider` items in that order. Neither is a rank.

Severity is transported as `major`/`minor` from each finding's **Severity** tag. DA Majors carry the MAJOR section band. Confidence is transported from each finding's **Confidence** field and is not used as a weight. No block manifest is bound to this run, so proposed targets are section-level locators, not block IDs (see Synthesis Record).

## Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Make the significance case for the positive-prior regime explicit, and summarise in the main text what is known for shared-label/hard conditioning (Thm B.7) | SC-6a | major (EIC W1); major (R2 W1) | `text: Section 1, p. 2 "They do not arise for classifier-free guidance"`; `text: Table 1 caption, l. 110 "For shared class or text labels only local results hold (Theorem B.7)."` | 4 (EIC W1, guidance and empirical-optimum theory); 4 (R2 W1, compositional generation and CFG theory) | EIC, R2 | must_fix | section: Section 1 (introduction paragraph), Section 2/5.5 (B.7 summary) | claim_scope_unsupported → claim: Contribution 1 / headline significance |
| R2 | State explicitly what a reader should and should not conclude for trained samplers, given Prop. D.1 and Table 2 | SC-6c | major (EIC W1); major (DA M4) | `text: Section 1, p. 2 "They do not arise for classifier-free guidance"`; `text: Sec. 6 line 363 "atom-versus-blend dichotomy of Section 5 thus does not"` | 4 (EIC W1); 3 (DA M4, significance judgement) | EIC, DA | must_fix | section: Section 1 "What this means in practice", Section 6, Section 9 | interpretive_ambiguity_remains → section: Sections 1, 6, 9 |
| R3 | Make the 8-page main text self-contained for the load-bearing claims | SC-7 | major (EIC W2); minor (R1 W8) | `text: Section 5, p. 4 "stated in Appendix A.3 and proved once in Appendix C.3."`; `text: Section 5.1 "are stated in full in Ap-"` | 4 (EIC W2, reading against 8-page standard); 3 (R1 W8, general venue standards) | EIC, R1 | must_fix | section: Sections 5.1, 5.2, 7 | reader_traceability_reduced → section: Sections 5 and 7 |
| R4 | Scope the "only intervention in this map" headline so it does not contradict Table 1's endpoint-noise row | SC-1 | minor (EIC W3); minor (R1 W3); major (DA M1) | `text: Section 9, p. 8 "composition is the only intervention in this map that"`; `table: Table 1, row "Endpoint noise ρ > 0"` | 4 (EIC W3); 4 (R1 W3); 5 (DA M1) | EIC, R1, DA | must_fix | sentence: Contribution 1, Figure 3 caption, Section 9, Table 1 | claim_scope_unsupported → claim: headline "only intervention" |
| R5 | Remove or justify the "worst-case reference" framing of the exact field | SC-4 | major (R3 W1); major (DA M3) | `text: App. A.1 "field returns for any label as a worst-case reference"`; `text: Intro line 030 "to a data holder who evaluates the exact field as a worst-case"`; `text: App. F.2 line 4208 "one seed places 0.92 of its sources at the midpoint"` | 4 (R3 W1, replication evaluation and threat-model framing); 4 (DA M3) | R3, DA (EIC disputing; arbitrated) | must_fix | sentence: Section 1, App. A.1 | claim_scope_unsupported → claim: "worst-case reference" |
| R6 | Restate the headline mechanism as the sign rule on three or more fields (a subtracted intermediate field), naming the conjunction and negative-prompt recipes as instances | SC-2 | major (DA M1) | `text: Sec. 9 line 438 "composition is the only intervention in this map that" vs App. F.2 line 3933 "gives 0.316"` | 5 (DA M1, direct reading of theorem statements and reported numbers) | DA | must_fix | sentence: Abstract, Contribution 1, Figure 3 caption, Section 9, Impact Statement | claim_scope_unsupported → claim: headline mechanism "composition" |
| R7 | Correct App. A.1's general claim that blends arise only for conditions favouring different examples | SC-3 | major (DA M2) | `text: App. A.1 line 802 "The blend arises for conditions that conflict at a tie"` | 4 (DA M2, follows from Prop 5.5 and reported recipe) | DA | must_fix | sentence: App. A.1 l. 802–803 | interpretive_ambiguity_remains → section: App. A.1 |

### Required Item Details

**R1: Significance case for the positive-prior regime and main-text status of shared-label composition**
- **Problem**: The threshold phenomenon is proved globally only for priors that are strictly positive on a common support, that is, Gaussian label noise on labels that identify single examples. The paper says this excludes classifier-free guidance trained with condition dropout on shared class or text labels, which is how ICML readers understand guidance and composition. That regime has only local results (Thm B.7). Under hard conditioning at identifying labels, a plain two-field average already blends (Eq. 5, Thm B.5).
- **Source**: EIC W1 (Major): "the threshold phenomenon that is the paper's main novelty is shown only in a conditioning regime that is unusual in practice". R2 W1 (Major): "The headline ... is true only in a regime chosen for tractability". Related questions: EIC Q3, R2 Q1.
- **Requirement**: Add an introduction paragraph arguing why the exact-field, positive-prior regime is the right model object. The argument must not rest on a worst-case ordering (see R5). Say plainly what the results imply, and do not imply, for standard classifier-free guidance with shared labels. Summarise Thm B.7 in the main text in one or two sentences, including that two-class conjunctions at ties get positive probability for every w ≥ 0 under hard conditioning (R2 W1). Present the positive-prior threshold as the soft-label counterpart, not as "the only intervention".
- **Acceptance criteria**: The main text (pages 1–8) contains (a) an explicit statement of why the positive-prior exact field is studied, without a worst-case ordering claim, (b) a sentence on what follows for shared-label CFG, and (c) a main-text summary of Thm B.7's conclusion, each checkable without opening the appendix.

**R2: What the exact-field results mean for trained samplers**
- **Problem**: Prop. D.1 shows regular learned fields have atomless endpoint laws. Table 2 shows standard velocity networks never reach the blends except with an oracle input centred at the tie. The paper's caveats are spread across Sections 1, 6, 8 and the Impact Statement, and the consequence for trained samplers is never stated in one place.
- **Source**: EIC W1 (Major): "the exact field is not reached by trained networks ... the paper must make the case for it explicitly rather than through caveats spread across Sections 1, 6, 8 and the Impact Statement". DA M4 (Major): "Stating explicitly which conclusion a reader should draw for trained samplers, given Prop D.1, would help."
- **Requirement**: Add one consolidated statement, in Section 1 or Section 6, of what a reader may and may not conclude about trained or deployed samplers from the atom-versus-blend dichotomy. Address the stiff-boundary-layer reading the DA raises (an ε⁻² Lipschitz scale at the tie, which Prop. D.1 removes).
- **Acceptance criteria**: A single main-text passage states the inferences that transfer to trained samplers and those that do not, cites Prop. D.1 and Table 2, and the "What this means in practice" paragraph and Section 9 are consistent with it.

**R3: Main-text self-containment**
- **Problem**: The full statements of Thms 5.1/5.2, Fact 4.1 and Thm 4.2 are only in App. A.3. The (S1)/(S2) template and the notation table are only in the appendix. Cor. C.13, which extends "exactly above w_c" to any dataset, is cited but not stated. Section 7 is mostly pointers to appendix tables and figures. The Section 5.1/5.2 sketches use β, Θ and C′ before defining them.
- **Source**: EIC W2 (Major): "a reader who stays in pages 1-8 must take most of the numerical evidence on trust". R1 W8 (Minor): "the main text currently relies on trust for half of Table 1". Arbitrated in Disagreement 2.
- **Requirement**: Shorten the Section 5.1/5.2 proof sketches. Use the space for a compact formal statement of Thm 5.2(a) and (c), a two-line statement each of (S1) and (S2), a one-sentence statement of Cor. C.13, and a notation box defining β, Θ and C′. In Section 7, bring the single most decisive appendix table (for example a two-row extract of Table 7) into the main text and reduce the remaining pointers to one sentence.
- **Acceptance criteria**: Thm 5.2(a)/(c), the (S1)/(S2) template and Cor. C.13 are stated in pages 1–8, every symbol used in the Section 5 sketches is defined in the main text, and Section 7 contains at least one in-text numerical table, all within the 8-page limit.

**R4: Scope of the "only intervention in this map" headline relative to Table 1**
- **Problem**: Contribution 1, the Figure 3 caption and the Conclusion say that, with positive priors, composition is the only intervention "in this map" that leaves the training set. The main text never says which map is meant. Table 1, the natural candidate, lists endpoint noise ρ > 0, which also leaves the atoms.
- **Source**: EIC W3 (Minor): "A reviewer who reads it against Table 1 will see a contradiction". R1 W3 (Minor): "A reader of the main text alone sees two contradictory statements about the same table." DA M1 (Major), Table-1 part.
- **Requirement**: Define the class once (for example "interventions that combine exact fields of the unmodified data, with no added noise") and use that phrase in the Contributions, Figure 3 and Section 9. Alternatively, move endpoint noise out of Table 1 into a separate "changes to the data" block. This must be done together with R6.
- **Acceptance criteria**: Every main-text occurrence of the headline names a class that Table 1 does not contradict, and endpoint noise is either marked as outside that class or listed separately.

**R5: "Worst-case reference" framing**
- **Problem**: Section 1 and App. A.1 offer the exact field to a data holder as a "worst-case reference". No result orders trained-sampler leakage below the exact field. Section 6 gives no near-exact-field bound. App. F.1 reports blend-like off-support outputs from trained label-noise U-Nets (0.170 of off-support samples nearer a pair average in SSCD space). App. F.2 reports a learned single-label-guidance network placing 0.92 of its sources at the midpoint in one seed, where the exact field ends on atoms almost surely.
- **Source**: R3 W1 (Major); DA M3 (Major). EIC disputed (S4; W1 suggestion), and the dispute was arbitrated in Disagreement 1.
- **Requirement**: Replace "worst-case" with a term that implies no ordering ("idealised" or "memorising-limit" reference) in Section 1 and App. A.1. Alternatively, supply an explicit argument establishing the ordering, and reconcile it with the F.1 and F.2 results above.
- **Acceptance criteria**: The manuscript no longer calls the exact field a worst-case reference without a stated ordering result, and any remaining risk-bounding language is consistent with the App. F.1 and F.2 learned-network results.

**R6: Headline mechanism (sign rule versus composition)**
- **Problem**: Thm 5.2 and Prop. 5.5 establish that two fields never blend, and that three or more can blend only if a field with intermediate log-odds is subtracted. The conjunction is one instance. The paper's own computation (App. F.2; Figure 7a; Table 6 "can blend") shows that a positive prompt for a plus a milder negative prompt that also favours a, over an unconditional base, sends probability 0.316 to the midpoint. That is ordinary negative prompting, not composition of conditions. The headline therefore both overstates its claim and puts the mechanism in the wrong place.
- **Source**: DA M1 (Major), upheld in the DA Adjudication above. No other seat raised the negative-prompt part.
- **Requirement**: Restate the headline as the sign rule (for example: "among combinations of exact fields with constant coefficients, leaving the atoms requires three or more fields with a subtracted intermediate one; the conjunction and some negative-prompt recipes qualify"). Propagate it to the Abstract, Contribution 1, Figure 3, Section 9 and the Impact Statement. No proof needs to change.
- **Acceptance criteria**: Abstract, Contribution 1, Figure 3 caption, Section 9 and Impact Statement state the blend condition as a property of signed combinations of three or more fields with a subtracted intermediate field, and none of them is contradicted by the App. F.2 negative-prompt result.

**R7: App. A.1 explanatory gloss on when blends arise**
- **Problem**: App. A.1 states generally that "The blend arises for conditions that conflict at a tie: the composed conditions favour different examples". In the 0.316 recipe both prompts favour the same atom. Section 5.5's version of the sentence is correctly restricted to conjunctions.
- **Source**: DA M2 (Major), upheld in the DA Adjudication above.
- **Requirement**: Restrict the A.1 sentence to the conjunction, as in Section 5.5, or replace it with the necessary sign condition of Prop. 5.5.
- **Acceptance criteria**: App. A.1 no longer claims in general that blends require conditions favouring different examples, and its wording matches Section 5.5 and Prop. 5.5.

## Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Rewrite the abstract for the general reader: lead with the question and the two-atom threshold, describe the spectral criterion and sign rule in plain words, and drop appendix theorem numbers | SC-8 | minor (EIC W4) | `text: Abstract, p. 1 "(Theorems B.5 and B.7)"` | 4 (venue-level presentation) | EIC | should_fix | section: Abstract | editorial_conformance_unmet → section: Abstract |
| S2 | Name in Contribution 3 the schedule classes prior work already covers (absolutely continuous, deviation square-integrable in log time); the new part is jumps and slow approach | SC-10 | minor (EIC W5) | `text: Appendix C.1, p. 34 "when the deviation of the weight from its limit is square integrable in logarithmic time."` | 3 (paper's own account; preprints not checked) | EIC | should_fix | sentence: Contribution 3 | claim_scope_unsupported → claim: Contribution 3 (schedules) |
| S3 | State in the contributions and abstract that the exact threshold is known for the two-atom case and symmetric configurations, and elsewhere is sufficient or a test at a given profile; optionally prove the fold case (R1 W2) | SC-9b | minor (EIC W6); minor (R1 W2) | `text: Section 5.4, p. 6 "The common equilibrium of (d) holds in symmetric"`; `text: Appendix C.9 "other nonhyperbolic profiles, such as folds"` | 3 (EIC W6); 5 (R1 W2, bifurcation at nonhyperbolic equilibria) | EIC, R1 | should_fix | sentence: Abstract, Contribution 1, Section 5.4 | claim_scope_unsupported → claim: "in any dimension" threshold |
| S4 | Label the fixed-step RK4 stress test (Table 13) a sanity check that cannot fail, or drop it from the main-text evidence | SC-13a | minor [SEVERITY-SOURCE: letter-fallback] (EIC minor issue 3); minor (R1 W5) | `text: Section 7 "proofs; where they can fail they agree with the theorems"` (R1 W5) | 4 [CONFIDENCE-SOURCE: report-level] (EIC); 4 (R1 W5, validated numerics) | EIC, R1 (DA minor ii) | should_fix | sentence: Section 7 "Exact fields" | interpretive_ambiguity_remains → section: Section 7 |
| S5 | Make the Lyapunov–Perron step of Thm 5.4 explicit: name the constants, fix δ once, show the D_η f bound from Step 2, or cite a theorem whose hypotheses are verified | SC-11 | minor (R1 W1) | `text: Appendix C.7 Step 4 "Two inputs at sup-distance"` | 4 (invariant manifolds, Lyapunov–Perron) | R1 | should_fix | section: App. C.7 Step 4 | evidence_gap_remains → claim: Thm 5.4(a),(b) |
| S6 | Mark the near-threshold law as formal in the Figure 2 caption and Section 7, or prove continuity at w_c | SC-12 | minor (R1 W4) | `text: Figure 2 caption "Exact-flow computations (Table 15) collapse on the law"` | 5 (formal versus rigorous asymptotics) | R1 | should_fix | sentence: Figure 2 caption, Section 7 | interpretive_ambiguity_remains → figure: Figure 2(b) |
| S7 | In Section 7, list which checks could fail and what each tests; describe the CIFAR fractions as uncertified magnitudes of a probability positive by Cor. C.13, and the certified bounds as certifying Γ(0) ≺ 0 | SC-13b | minor (R1 W5) | `text: Section 7 "proofs; where they can fail they agree with the theorems"` | 4 (validated numerics) | R1 | should_fix | section: Section 7 | interpretive_ambiguity_remains → section: Section 7 |
| S8 | Close reproducibility gaps: fix the triangle/simplex orientation by construction and rerun Table 14; ship the rebuilt d = 8/32 summary script as canonical; finish or drop the "partial" critical-tie check and say so in the text; map results/ paths to the supplementary archive | SC-14a | minor (R1 W6; R1 W2 for the partial check) | `text: Appendix F.2 "it depends on the linear-algebra build, and it was not recorded for Table 14"` | 4 (R1 W6, reproducibility practice) | R1 | should_fix | re_analysis: Table 14; App. F.2 archive mapping | method_reproducibility_unresolved → table: Table 14 |
| S9 | Qualify the abstract's "a spectral test decides at hyperbolic profiles" with the every-profile-hyperbolic and face conditions of Thm 5.4(c) | SC-9a | minor (R1 W7) | `text: Abstract "tral test decides at hyperbolic profiles"` | 4 (direct comparison of abstract and theorem) | R1 (DA minor i) | should_fix | sentence: Abstract, Contribution 1 | claim_scope_unsupported → claim: abstract "decides" |
| S10 | Label Prop. D.1(a) as standard (cite DiPerna–Lions or an ODE/transport text) and recentre Contribution 4 on D.1(b) and the velocity-versus-data-predictor contrast | SC-15 | minor (R2 W2) | `text: App. D, l. 3490 "A velocity MLP with Lipschitz activations and a smooth time embedding on [0, 1] satisfies (a)"` | 4 (flow ODE theory) | R2 | should_fix | sentence: Contribution 4, Abstract, App. D | claim_scope_unsupported → claim: Contribution 4 |
| S11 | Write "analogous to" a spurious attractor (Pham et al., 2025) and state what differs (exact versus learned field; signed combination needed) | SC-16 | minor (R2 W3) | `text: Table 3, l. 698 "attractor (Pham et al., 2025), related to mode interpolation (Aithal et al., 2024)"` | 3 (associative-memory line; Pham et al. not re-read) | R2 | should_fix | sentence: Table 3 | interpretive_ambiguity_remains → table: Table 3 |
| S12 | Add a pointer to Hopfield mixture states and diffusion-as-associative-memory work, and say whether the sign rule has a mixture-state analogue | SC-17 | minor (R2 W4) | `absence: Section 2 and App. A.2 — expected a pointer to Hopfield mixture states and diffusion-as-associative-memory work; checked Sections 1–2, App. A.2, reference list` | 3 (adjacent: statistical physics of associative memory) | R2 | consider | sentence: Section 2 or App. A.2 | reader_traceability_reduced → section: Section 2 |
| S13 | Correct the attribution to Benton et al. (2024, Thm 1): a sufficient condition under a Lipschitz bound, not necessity (or give a counterexample) | SC-18 | minor (R2 W5) | `text: Section 6, l. 351–352 "Small regression loss controls the endpoint only with a"` | 4 (flow-matching error bounds) | R2 | should_fix | sentence: Section 6 | claim_scope_unsupported → claim: Section 6 Benton attribution |
| S14 | Add a clause that the Bayes-composed conjunction target is also a positive prior and ends on an atom, so the blend comes from the conjunction failing to sample its target | SC-19 | minor (R2 W6) | `text: Section 2, l. 144 "the score-sum conjunction, not to the product."` | 4 (compositional generation) | R2 | consider | sentence: Section 2 | interpretive_ambiguity_remains → claim: product-of-experts contrast |
| S15 | State in Section 7 or 8 the trained-network off-support fraction and the SSCD blend-like share (0.170), noting that trained label-noise samplers produce blend-like outputs the exact field excludes | SC-5 | major (R3 W1, parent) | `text: App. A.1 "field returns for any label as a worst-case reference"` | 4 (R3 W1) | R3 | should_fix | sentence: Section 7 or Section 8 | reader_traceability_reduced → section: Section 7 |
| S16 | Revise the Impact Statement and Section 1 so that fixed-step sampling is not presented as mitigation; cite both App. F.2 outcomes (logit coding lands at the midpoint; blow-up coding ejects) | SC-20 | minor (R3 W2) | `text: App. F.2 "This agreement is a rounding effect."` | 4 (direct reading of positive control) | R3 (EIC disputing; arbitrated) | should_fix | sentence: Impact Statement, Section 1 | claim_scope_unsupported → claim: fixed-step reassurance |
| S17 | Name deployed settings that fit the positive-prior regime (per-record noised conditioning) and ones that do not (class/text CFG); if possible give B for the CIFAR-10 bandwidths | SC-6b | minor (R3 W3) | `text: App. A.1 "which has no direct analogue for class or text conditioning"` | 3 (deployed conditioning pipelines) | R3 (related questions EIC Q2, R2 Q3) | should_fix | sentence: Section 1 or Section 8 | interpretive_ambiguity_remains → claim: practical reach of positive-prior regime |
| S18 | State in Section 1 or 8 that ratio-based extraction criteria cannot flag exact midpoints by construction, while perceptual descriptors flag them as copies of an endpoint | SC-21 | minor (R3 W4) | `text: App. A.1 "a blend is not a copy of either record"` | 4 (extraction criteria) | R3 | should_fix | sentence: Section 1 or Section 8 | interpretive_ambiguity_remains → claim: leakage reading of a blend |
| S19 | State the endpoint-noise recovery rate in Euclidean norm (ρ√(d/M)) and note the clustering step under label noise | SC-22 | minor (R3 W5) | `text: App. A.1 "a smoothed bootstrap whose source record M repeated queries recover to"` | 3 (standard Gaussian averaging; Prop. E.1 not checked) | R3 | consider | sentence: App. A.1 | interpretive_ambiguity_remains → claim: endpoint-noise recovery rate |
| S20 | Report SSCD copy shares over a range of thresholds or calibrate the threshold on held-out CIFAR-10 images | SC-23 | minor (R3 W6) | `text: App. F.1 "count a sample as a feature-space copy when its cosine similarity to a"` | 3 (SSCD use, not at CIFAR resolution) | R3 | consider | re_analysis: App. F.1 SSCD analysis | evidence_gap_remains → table: App. F.1 SSCD shares |
| S21 | Regenerate Table 9 with the kept script and state whether the values match the original pass | SC-14b | minor (R3 W7) | `text: App. F.1 "The analysis script of this pass was not kept"` | 4 (direct reading) | R3 | should_fix | re_analysis: Table 9 | method_reproducibility_unresolved → table: Table 9 |
| S22 | Say that the CIFAR-10 blends (Figure 1d, Section 7) use a per-pair bandwidth with B = 1 and pairs chosen to meet the face condition, so they illustrate the two-atom theorem in d = 3072 and do not show that a realistic label-noise setting blends | SC-24 | — (DA untabled minor point iii; editorial channel, no severity or confidence transported) | DA minor point (iii): "with one global bandwidth the configuration is 'not computed'" | — | DA | consider | sentence: Figure 1(d) caption, Section 7 | interpretive_ambiguity_remains → figure: Figure 1(d) |

**Seat minor issues not raised to roadmap items** (pass-through; address in the response letter):
- EIC: Figure 1 caption "at twice wc = 1.160" (write w = 2w_c = 2.32); Figure 2(b) caption should name the plotted quantity; define β, Θ and C′ before Sections 5.1/5.2 (covered by R3); check where ICML 2027 wants the AI-use disclosure.
- R2: say explicitly that Table 1's "guidance against another exact field, as in autoguidance" does not cover autoguidance as practised; verify the bibliography note on the v1 title of Liu & Zuazua (2026).
- R3: say in Section 7 that the SSCD numbers and Table 9 concern label-noise sampling, not composed sampling.

## Revision Roadmap

### Source-traceability checklist

This checklist follows immutable source order, interleaving `R` and `S` references by primary source position. It is not a work order. The author records `will_address`, `wont_address` or `not_on_point` later, in the separate author-adjudication sidecar.

- [ ] R1 — obligation `must_fix`: Significance case for the positive-prior regime; main-text summary of Thm B.7 for shared labels (EIC W1.1; R2 W1)
- [ ] R2 — obligation `must_fix`: One consolidated statement of what transfers to trained samplers given Prop. D.1 and Table 2 (EIC W1.2; DA M4)
- [ ] R3 — obligation `must_fix`: Main-text self-containment: Thm 5.2(a)/(c), (S1)/(S2), Cor. C.13, notation box, one in-text table (EIC W2; R1 W8)
- [ ] R4 — obligation `must_fix`: Scope the "only intervention in this map" headline against Table 1's endpoint-noise row (EIC W3; R1 W3; DA M1)
- [ ] S1 — obligation `should_fix`: Rewrite the abstract for general readers; drop appendix theorem numbers (EIC W4)
- [ ] S2 — obligation `should_fix`: Delimit the schedule novelty in Contribution 3 (EIC W5)
- [ ] S3 — obligation `should_fix`: State that the exact threshold is limited to the two-atom and symmetric cases (EIC W6; R1 W2)
- [ ] S4 — obligation `should_fix`: Relabel the RK4 stress test as a sanity check (EIC minor 3; R1 W5; DA ii)
- [ ] S5 — obligation `should_fix`: Explicit constants in the Lyapunov–Perron step of Thm 5.4 (R1 W1)
- [ ] S6 — obligation `should_fix`: Mark the near-threshold law as formal, or prove continuity (R1 W4)
- [ ] S7 — obligation `should_fix`: Say which Section 7 checks could fail and what each tests (R1 W5)
- [ ] S8 — obligation `should_fix`: Reproducibility: orientation, d = 8/32 script, partial check, archive paths (R1 W6; R1 W2)
- [ ] S9 — obligation `should_fix`: Qualify "decides" in the abstract with the Thm 5.4(c) hypotheses (R1 W7; DA i)
- [ ] S10 — obligation `should_fix`: Label Prop. D.1(a) as standard; recentre Contribution 4 (R2 W2)
- [ ] S11 — obligation `should_fix`: "Analogous to" a spurious attractor, with the differences stated (R2 W3)
- [ ] S12 — obligation `consider`: Hopfield mixture-state and associative-memory references (R2 W4)
- [ ] S13 — obligation `should_fix`: Correct the Benton et al. necessity attribution (R2 W5)
- [ ] S14 — obligation `consider`: Bayes-composed target clause in the product-of-experts contrast (R2 W6)
- [ ] R5 — obligation `must_fix`: Remove or justify "worst-case reference" (R3 W1.1; DA M3)
- [ ] S15 — obligation `should_fix`: Bring the off-support and SSCD blend-like result into the main text (R3 W1.2)
- [ ] S16 — obligation `should_fix`: Drop fixed-step sampling as mitigation; cite both F.2 outcomes (R3 W2)
- [ ] S17 — obligation `should_fix`: Name deployed settings inside and outside the regime; give B for CIFAR-10 if possible (R3 W3)
- [ ] S18 — obligation `should_fix`: Main-text sentence on extraction criteria and midpoints (R3 W4)
- [ ] S19 — obligation `consider`: Euclidean recovery rate and clustering step for endpoint noise (R3 W5)
- [ ] S20 — obligation `consider`: SSCD threshold sweep or calibration (R3 W6)
- [ ] S21 — obligation `should_fix`: Regenerate Table 9 with the kept script (R3 W7)
- [ ] R6 — obligation `must_fix`: Restate the headline mechanism as the sign rule on three or more fields (DA M1)
- [ ] R7 — obligation `must_fix`: Correct the App. A.1 gloss on conditions that conflict at a tie (DA M2)
- [ ] S22 — obligation `consider`: Scope the reading of the CIFAR-10 blends in Figure 1(d) (DA minor iii)

Counts: must_fix 7, should_fix 17, consider 5, total 29.

Item IDs follow the same order: the checklist position n is `REV-<nn>` (REV-01 = R1 ... REV-04 = R4, REV-05 = S1 ... REV-18 = S14, REV-19 = R5, REV-20 = S15 ... REV-26 = S21, REV-27 = R6, REV-28 = R7, REV-29 = S22).

## Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`
- No deadline, duration or work estimate is inferred.

## Response Letter Instructions

Please respond to every reviewer comment item by item, in the format of `templates/revision_response_template.md`. The response must include:
1. A response and revision description for each Required Revision R1–R7.
2. A response for each Suggested Revision S1–S22 (adopted, or the reason for not adopting it).
3. Change markup in the revised manuscript.
4. A cross-reference table of new page, section and line locations, separating main-text (pages 1–8) changes from appendix changes.

## Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review, focused on whether the restated headline, the significance case and the main-text statements match Theorems 5.2–5.5 and the reported computations.

Sincerely,
Editorial Synthesizer (academic-paper-reviewer, Phase 2), on behalf of the review panel

---

# Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: The work is in scope and has a clean new result (Thm 5.3). The risks are significance, because the positive-prior regime excludes shared-label CFG and trained networks do not reach the exact field, and the density and appendix dependence of the 8-page main text. D5 warn, D6 warn.

### Reviewer 1 (Methodology) Summary
- Recommendation: not stated | Confidence: per finding 3–5
- Key Point: The proofs are sound and unusually careful, including the critical case w = w_c and a quantitative N-atom reduction. The reservations concern local completeness (Lyapunov–Perron constants, fold cases), main-text quantifiers, how much the numerics can falsify, and reproducibility. D1 warn, D3 warn.

### Reviewer 2 (Domain) Summary
- Recommendation: Minor Revision (domain only) | Confidence: 4
- Key Point: The closest prior work is described accurately (Liu & Zuazua 2026 v2 was checked on arXiv). The main concern is that global blend results live in a regime other than shared-label composition. Smaller attribution and terminology issues remain. D2 warn.

### Reviewer 3 (Perspective) Summary
- Recommendation: Minor Revision (perspective only) | Confidence: 4
- Key Point: The scope caveats are well placed for privacy readers. The "worst-case reference" framing and the fixed-step reassurance go beyond the evidence, and the most privacy-relevant result (SSCD blend-like share) is only in the appendix. D4 warn.

### Devil's Advocate Summary
- Recommendation: N/A, findings only
- Key Challenge: No CRITICAL challenge. D3 block (repairable): the headline names composition, but the theorems support a sign rule on three or more fields, and a negative-prompt recipe blends (0.316). "Worst-case reference" is unargued. The stiff-boundary-layer account caps significance.

---

# Synthesis Record

## Inputs and checks

- Contract: `contract.json` (`reviewer/reviewer_full/v2`, mode `reviewer_full`, panel_size 5). Reports: `eic.phase2.md`, `methodology.phase2.md`, `domain.phase2.md`, `perspective.phase2.md`, `da.phase2.md`, with their Phase 1 files. Also used: `card_*.md`, `field_analysis.md`, `metadata.json`.
- Panel cardinality: 5 usable Phase 2 reports, matching panel_size 5. No `[PANEL-SHRUNK]`.
- Layer-1 checker (`--layer1-only`) passed before synthesis (reported by the dispatcher).
- Binding mode: explicitly unbound. All five Phase 1 scoring plans disclose `criteria_binding_unavailable`, so no venue-alignment claim is made.
- Manuscript-embedded directives: none (field analysis). The anchors quoted for R4–R7 and for Disagreements 1 and 3 were checked against `manuscript.txt` (l. 51, 632, 802–803, 348–351, 1069, 3836, 3931–3933, 4208–4210).
- Cross-model check (Step 4b): not run, because cross-model verification is not active. No handoff envelope was emitted.
- Machine roadmap: the closed `revision-roadmap/1.0` JSON core is **not** emitted in this run. Its required `base_draft_sha256`, `block_manifest_sha256` and block-level `proposed_targets` need a bound block manifest, which this run does not have. The Markdown roadmap above carries the reviewer-owned fields (source order, sub-claims, severity, anchor, confidence, obligation, cost scope, consequence) for `scripts/revision_roadmap.py` to bind later. No author triage, display order or authorization fields are emitted.

## Step 1 — Role-scoped scoring matrix

| Dim | Priority | Eligible roles | Assessed eligible scores | Verdict |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | methodology = warn | warn |
| D2 domain_accuracy | mandatory | domain | domain = warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | da = block (repairable), methodology = warn | block |
| D4 cross_disciplinary_relevance | high | perspective | perspective = warn | warn |
| D5 writing_and_structure | normal | eic | eic = warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | eic = warn | warn |

Ineligible seats reported `not_assessed` and are excluded from numerator and denominator. No dimension is unassessed. No fatal block was declared.

## Step 2 — Failure-condition evaluation

| ID | Severity | Quantifier | Expression (pattern) | Per-dimension evaluation | Fired |
|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block (6) | D1, D2, D3, D6: no fatal (D3 block_class repairable) | false |
| F2 | 90 | any | any mandatory dimension scores 'block' (1) | D3: da = block, so ≥1 seat → true | **true** |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse (2) | D1 (n=1, owner warn) true; D2 (n=1) true; D3 (n=2, both seats ≥ warn) true; D6 (n=1) true; 4 ≥ 2 | **true** |
| F4 | 60 | any | any high-priority dimension scores 'block' (1) | D4: warn → false | false |
| F5 | 40 | any | any dimension scores 'warn' or worse (7) | D1–D6 all ≥ warn | **true** |
| F0 | 10 | all | every dimension scores 'pass' (9) | no dimension is pass | false |

## Step 3 — Precedence and decision

Fired: F2 (90), F3 (70), F5 (40). The highest severity is F2, whose action is major revision. There are no DA CRITICAL IDs, so the adjudication list is empty and no rejection rationale applies. The decision is not accept, so no DA-CRITICAL-VS-ACCEPT marker is emitted.

```
dimension_verdicts: [D1=warn, D2=warn, D3=block, D4=warn, D5=warn, D6=warn]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

## Step 1b — Weakness sub-claim inventory

Position is one of raised, corroborated or disputed. Silent seats are omitted from a row group and count as not-mentioned. Severity and confidence are transported from the cards.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-6a | EIC W1 regime narrow | EIC | raised | text: Section 1, p. 2 "They do not arise for classifier-free guidance" | major | 4 |
| SC-6a | R2 W1 regime ≠ composition regime | R2 | corroborated | text: Table 1 caption, l. 110 | major | 4 |
| SC-6c | EIC W1 exact field not reached by trained nets | EIC | raised | text: Section 1, p. 2 | major | 4 |
| SC-6c | DA M4 rival stiff-boundary account | DA | corroborated (DA, outside count) | text: Sec. 6 line 363 | major | 3 |
| SC-7 | EIC W2 self-containment | EIC | raised | text: Section 5, p. 4 | major | 4 |
| SC-7 | R1 W8 appendix-only load-bearing claims | R1 | disputed (severity) | text: Section 5.1 "are stated in full in Ap-" | minor | 3 |
| SC-1 | EIC W3 headline vs Table 1 | EIC | raised | text: Section 9, p. 8 | minor | 4 |
| SC-1 | R1 W3 headline vs Table 1 | R1 | corroborated | table: Table 1, row "Endpoint noise ρ > 0" | minor | 4 |
| SC-1 | DA M1 (Table-1 part) | DA | corroborated (DA, outside count) | text: Sec. 9 line 438 | major | 5 |
| SC-8 | EIC W4 abstract density | EIC | raised | text: Abstract, p. 1 | minor | 4 |
| SC-10 | EIC W5 schedule novelty | EIC | raised | text: Appendix C.1, p. 34 | minor | 3 |
| SC-9b | EIC W6 threshold limited to symmetric | EIC | raised | text: Section 5.4, p. 6 | minor | 3 |
| SC-9b | R1 W2 folds/degenerate faces | R1 | corroborated | text: Appendix C.9 | minor | 5 |
| SC-13a | EIC minor issue 3, RK4 cannot fail | EIC | raised | Section 7 "Exact fields" sentence | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-13a | R1 W5 (RK4 part) | R1 | corroborated | text: Section 7 | minor | 4 |
| SC-11 | R1 W1 Lyapunov–Perron constants | R1 | raised | text: Appendix C.7 Step 4 | minor | 4 |
| SC-12 | R1 W4 formal law | R1 | raised | text: Figure 2 caption | minor | 5 |
| SC-13b | R1 W5 falsifiability of checks | R1 | raised | text: Section 7 | minor | 4 |
| SC-14a | R1 W6 reproducibility (+ W2 partial file) | R1 | raised | text: Appendix F.2 | minor | 4 |
| SC-9a | R1 W7 abstract "decides" | R1 | raised | text: Abstract | minor | 4 |
| SC-15 | R2 W2 Prop. D.1(a) standard | R2 | raised | text: App. D, l. 3490 | minor | 4 |
| SC-16 | R2 W3 spurious attractor | R2 | raised | text: Table 3, l. 698 | minor | 3 |
| SC-17 | R2 W4 Hopfield analogue | R2 | raised | absence: Section 2 and App. A.2 | minor | 3 |
| SC-18 | R2 W5 Benton attribution | R2 | raised | text: Section 6, l. 351–352 | minor | 4 |
| SC-19 | R2 W6 product-of-experts contrast | R2 | raised | text: Section 2, l. 144 | minor | 4 |
| SC-4 | R3 W1 worst-case reference | R3 | raised | text: App. A.1 | major | 4 |
| SC-4 | EIC S4 / W1 suggestion | EIC | disputed (direction) | text: Section 1, p. 1; EIC W1 Suggestion | — (strength/suggestion) | 4 |
| SC-4 | DA M3 worst-case | DA | corroborated (DA, outside count) | text: Intro line 030; App. F.2 line 4208 | major | 4 |
| SC-5 | R3 W1 SSCD result appendix-only | R3 | raised | text: App. A.1 (W1 anchor) | major | 4 |
| SC-20 | R3 W2 fixed-step reassurance | R3 | raised | text: App. F.2 "This agreement is a rounding effect." | minor | 4 |
| SC-20 | EIC S4 Impact Statement proportionate | EIC | disputed (existence) | text: Section 1, p. 1 | — (strength) | 4 |
| SC-6b | R3 W3 no deployed setting named | R3 | raised | text: App. A.1 | minor | 3 |
| SC-21 | R3 W4 leakage reading | R3 | raised | text: App. A.1 | minor | 4 |
| SC-22 | R3 W5 recovery rate | R3 | raised | text: App. A.1 | minor | 3 |
| SC-23 | R3 W6 SSCD threshold | R3 | raised | text: App. F.1 | minor | 3 |
| SC-14b | R3 W7 Table 9 script | R3 | raised | text: App. F.1 | minor | 4 |
| SC-2 | DA M1 mechanism mislocated | DA | raised (DA only) | text: Sec. 9 line 438 vs App. F.2 line 3933 | major | 5 |
| SC-3 | DA M2 A.1 gloss | DA | raised (DA only) | text: App. A.1 line 802 | major | 4 |
| SC-24 | DA minor (iii) CIFAR per-pair B | DA | raised (DA only, untabled) | DA review body, minor point (iii) | — | — |

Dispositions over the four non-DA seats:
- **SPLIT**: SC-4, SC-7, SC-20.
- **Corroborated (2/4)**: SC-1, SC-6a, SC-9b, SC-13a.
- **Single-seat (1/4)**: SC-5, SC-6b, SC-6c, SC-8, SC-9a, SC-10, SC-11, SC-12, SC-13b, SC-14a, SC-14b, SC-15, SC-16, SC-17, SC-18, SC-19, SC-21, SC-22, SC-23.
- **DA-only (outside the count)**: SC-2, SC-3, SC-24.
- No CONSENSUS-3 or CONSENSUS-4 sub-claims.

The surface-form parity check was applied to the three SPLITs. Each resolution rests on manuscript lines, not on how formally a seat phrased its point.

## Quality gates

- All five reports read and cited. Consensus and disagreement labelled, and all three disagreements arbitrated with rationale.
- The decision matches the contract arithmetic, with no fired action softened.
- Every roadmap item traces to a seat finding, question or minor issue. No item was authored by the synthesizer.
- Severity and confidence are transported per row, and the fallback tags are visible.
- The DA terminal gate is empty and the DA Majors are adjudicated visibly.
- Provenance is rendered from the valid carrier, with the same-family disclosure.
- Not added here (the dispatcher appends them after the checker passes): the acronym check (#849), the suggested-reference check (#1001) and the reviewer claim check (#1002).

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Amit, D. J. et al. (1985) "Spin-glass models of neural networks" | Found in an index |
| R2 | 2 | Ambrogioni, L. (2024) "In search of dispersed memories: Generative diffusion models are associative memory networks" | Found in an index |
| R2 | 3 | DiPerna, R. J. et al. (1989) "Ordinary differential equations, transport theory and Sobolev spaces" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 31 of 31 findings from 5 reviewers: it marked 0 as contradicted, and 2 cannot be checked from the manuscript alone.

The judge also marked Reviewer 1 · W2, Journal-Fit Reviewer · W6, Reviewer 1 · W8, Journal-Fit Reviewer · W2 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.


## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 672: ICLR (the initials before its parentheses do not spell it)
- Body, line 675: ICML (the initials before its parentheses do not spell it)
- Body, line 804: ECCV (the initials before its parentheses do not spell it)
- Body, line 838: CVPR (the initials before its parentheses do not spell it)
- Body, line 5615: ROS2 (the initials before its parentheses do not spell it)
- Body, line 5672: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 65 | Not defined | CIFAR | 28 |
| Body | 141 | Not defined | MLP | 5 |
| Body | 196 | Not defined | AND | 3 |
| Body | 236 | Not defined | PN | 40 |
| Body | 448 | Not defined | DL | 2 |
| Body | 448 | Not defined | PL | 81 |
| Body | 561 | Not defined | RK4 | 15 |
| Body | 578 | Not defined | CFM | 7 |
| Body | 600 | Not defined | AI | 2 |
| Body | 684 | Not defined | ETH | 1 |
| Body | 698 | Not defined | USENIX | 1 |
| Body | 700 | Not defined | CVF | 3 |
| Body | 700 | Not defined | IEEE | 4 |
| Body | 710 | Not defined | NJ | 1 |
| Body | 733 | Not defined | MCMC | 2 |
| Body | 789 | Not defined | PDE | 1 |
| Body | 798 | Not defined | CADS | 1 |
| Body | 849 | Not defined | ODE | 9 |
| Body | 1148 | Not defined | OR | 1 |
| Body | 1791 | Not defined | DTi | 2 |
| Body | 1972 | Not defined | EhU | 1 |
| Body | 2297 | Not defined | LSODA | 3 |
| Body | 2502 | Not defined | HT | 3 |
| Body | 2502 | Not defined | ZT | 5 |
| Body | 2587 | Not defined | FM | 1 |
| Body | 2600 | Not defined | SDE | 1 |
| Body | 2642 | Not defined | DKL | 7 |
| Body | 2767 | Not defined | RLet | 2 |
| Body | 2819 | Not defined | BL | 1 |
| Body | 2931 | Not defined | KL | 2 |
| Body | 2987 | Not defined | CovQ | 1 |
| Body | 3124 | Not defined | RK | 2 |
| Body | 3185 | Not defined | XR | 1 |
| Body | 3413 | Not defined | XZ | 1 |
| Body | 3951 | Not defined | tPL | 1 |
| Body | 4077 | Not defined | DA | 17 |
| Body | 4081 | Not defined | rDA | 1 |
| Body | 4243 | Not defined | DQ | 2 |
| Body | 4303 | Not defined | BR0 | 5 |
| Body | 4358 | Not defined | wIL | 1 |
| Body | 4373 | Not defined | IL | 7 |
| Body | 4436 | Not defined | PK | 1 |
| Body | 4581 | Not defined | CS | 7 |
| Body | 4584 | Not defined | PCS | 1 |
| Body | 4589 | Not defined | CO | 2 |
| Body | 4593 | Not defined | kCO | 1 |
| Body | 4593 | Not defined | kCS | 1 |
| Body | 4604 | Not defined | DF | 7 |
| Body | 4604 | Not defined | NF | 8 |
| Body | 4609 | Not defined | DF2 | 1 |
| Body | 4666 | Not defined | CK | 3 |
| Body | 4801 | Not defined | LR | 2 |
| Body | 5011 | Not defined | SiLU | 1 |
| Body | 5022 | Not defined | DDPM | 1 |
| Body | 5044 | Not defined | SSCD | 1 |
| Body | 5261 | Not defined | DOP853 | 1 |
| Body | 5279 | Not defined | LIMIT | 2 |
| Body | 5292 | Not defined | PrN | 1 |
| Body | 5394 | Not defined | RS | 2 |
| Body | 5403 | Not defined | RS2 | 3 |
| Body | 5543 | Not defined | LF | 1 |
| Body | 5547 | Not defined | PLF | 1 |
| Body | 6022 | Not defined | GPU | 1 |
