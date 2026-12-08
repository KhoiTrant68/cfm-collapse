# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` stays unavailable until a closed profile artifact and replay validator bind the exact target fields to the completed panel's `execution_topology_sha256`. All five seat reports also state `NOT_CALIBRATED`.

## Criteria Binding

- **Status**: explicitly unbound run. No criteria binding exists for ICML 2027. No #683 Review Target Context could be resolved, and the field analysis records that the criteria registry has no ICML entry.
- **Seat disclosures (verified, 5 of 5)**: each Phase 1 commitment (EIC, R1, R2, R3, DA) carries the line `criteria_binding_unavailable` and no #684 role marker. Each Phase 2 card restates that no criteria binding was resolved and that it claims no conformance with formal venue criteria.
- **Not done**: no `target_review_id`, context hash, `resolved_digest` or criterion ids exist to compare, and none was reconstructed.
- **Consequence**: this package makes no claim of alignment with ICML 2027 reviewing criteria. The Journal-Fit Reviewer was configured to the author-confirmed venue and track by general standards only. Binding status is not a score, a failure condition, a severity or a verdict.

## Manuscript Information

- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Manuscript ID**: not provided
- **Submission date**: not provided
- **Decision date**: 2026-12-08
- **Review round**: 1, the fresh panel configuration `paperA-2026-12-08-icml`, judged on its own five reports
- **Target**: ICML 2027, main track, full research paper (author-confirmed). Main text limited to 8 pages; references, the required statements and the appendices fall outside the limit.
- **Field**: machine learning theory of generative models: ODE dynamics of exact conditional flow-matching fields under guidance and composition, and training-data memorisation
- **Reviewed copy**: `pdftotext -layout` extraction of the ICML-format PDF, 86 pages. The main text is pages 1–8, the statements and references are on pages 9–12, and the appendix runs to page 86. Metadata word count: 65,707.
- **Journal-supplied revision deadline**: NOT PROVIDED. No deadline is inferred.
- **Manuscript as data**: the parts read for this synthesis contain no text aimed at reviewers or automated agents, and the field analysis reports the same for the full text. The AI Use Statement is an author disclosure, not an instruction.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: `panel_provenance.json` (`review-panel-provenance/1.0`), referenced by the carrier `provenance_carrier.json` (`review-panel-provenance-carrier/1.0`, status `valid`, review mode `reviewer_full`)
- **Artifact SHA-256**: `2d3ad8a167c3574bf05628a25621922385dd7200611dba7352ff2778dd36fcfa`
- **Panel ID**: `paperA-2026-12-08-icml`
- **Contract**: `reviewer/reviewer_full/v2`. Contract SHA-256 as recorded in the artifact: `e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`
- **Normalized manifest SHA-256**: `b23e449cb180639dc7fad4d3238ec8bd2c83c325125157c0fa6deb87d5ea007d`
- **Execution topology SHA-256**: `ba4de2cf08761c7f478a4d22252e1c234f07e2b96cfc887197ff296a1c11b059`
- **Fresh-context scope**: `within_panel_attempt_only`. This covers context separation within this panel attempt only; it does not compare retries or prior rounds.
- **Validation**: the dispatcher replay-validated the artifact and the carrier with the skill's script: `validate` PASS, `validate-carrier` PASS.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | subagent-ad44b2a6ff8f13ba8 | false | claude | anthropic | null |
| R1 | methodology | model | subagent-ac10da7272aecc504 | false | claude | anthropic | null |
| R2 | domain | model | subagent-ac9bc3c3680a05764 | false | claude | anthropic | null |
| R3 | perspective | model | subagent-a9b175b20066b127d | false | claude | anthropic | null |
| DA | da | model | subagent-aa3194b4e24b578ee | false | claude | anthropic | null |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | true |
| Model-family distinct | false |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Binary independence claim**: not computed. The artifact records `independence_claim: not_computed_from_personas`. Persona or role diversity proves only role separation, and the panel is not relabelled as independent.
- **Correlated-error disclosure** (required; reason `same_model_family`): "All model-executed review seats used one model family; role separation does not remove correlated-error risk."

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript, "Which Interventions Keep the Exact Conditional Flow on Its Training Set?", for review against your stated target, the ICML 2027 main track (full research paper). Five role-separated review seats reviewed it, one of them in the Journal-Fit Reviewer role. Their execution provenance is reported above and is not reduced to a binary independence claim.

- No criteria binding exists for ICML 2027, so this letter makes no claim of alignment with that venue's reviewing criteria.
- The cross-model decision check was not run for this panel.

**Notation.** R1, R2 and R3 followed by a finding number (for example, R2 W1) denote the Peer Reviewers. The roadmap transport references R1–R16 and S1–S21 always appear together with their item id (REV-nn).

### Decision: Major Revision

The decision is the arithmetic of the sprint contract `reviewer/reviewer_full/v2`:

- Condition F3 fired: two or more mandatory dimensions score warn or worse, under the majority quantifier (severity 70).
- F3 outranks the only other condition that fired, F5 (severity 40).
- No seat recorded a fatal block or a block on a mandatory dimension.
- The Devil's Advocate recorded no CRITICAL item.

The revised manuscript will return to the panel for another round of review.

### Reviewer Summary

| | Journal-Fit Reviewer (EIC) | R1 (Methodology) | R2 (Domain) | R3 (Perspective) | Devil's Advocate |
|---|---|---|---|---|---|
| Identity (card) | Senior area chair; theory of diffusion and flow-matching models | Applied mathematician; nonautonomous ODE dynamics and interval-arithmetic proofs | Senior researcher; memorisation of the empirical field, guidance and composition | Privacy and security researcher; training-data memorisation | Fixed adversarial seat |
| Overall recommendation | Major Revision (a preliminary signal) | Minor Revision (for the methodology seat only) | Major Revision | Not stated: the card leaves the decision to the synthesizer | N/A: findings only |
| Confidence and scope | 4. Covers venue fit, presentation, framing and readiness; no proof or precedence verdict | 4. Proofs of the main results checked and numbers recomputed; the released code was not run | 4. The 2026 preprints were judged from the manuscript's account of them | 4. Covers replication, threat-model and data-holder points; no confidence given on the theorems | Per finding, 3–4 |
| Contract scores | D5 block; D6 warn | D1 warn; D3 warn | D2 warn | D4 warn | D3 warn |
| Key strengths | Correct takeaway within the eight pages; contributions mapped to numbered results; precedence conceded precisely; clean anonymisation | No invalid step in any proof read; evidence status labelled at the point of use; genuine interval certificates; the critical case is proved | Theorem-level precedence credited; composition placed correctly against the product of experts; regime boundary stated | Results never offered as a privacy guarantee; an atomless law is denied privacy meaning; copy threshold calibrated | Candid hedges; the two-atom threshold is closed in both directions; saddles with negative trace are exhibited |
| Weaknesses (see Step 1b) | 5: W1 critical, W2 major, W3–W5 minor | 6: W1–W6, all minor | 9: W1 major, W2–W9 minor | 8: W1–W8, all minor | No CRITICAL; four MAJOR (M1–M4); eight minor items |
| Questions | 5 | 4 | 5 | 7 | 5 |
| Separate minor-issue list | 4 bullets | None (every finding is minor) | 4 bullets | 4 bullets | Its 8 minor items are findings |

### Blocking Issues (0–3, immutable source order)

The contract's acceptance condition (F0) needs every dimension at pass, so every must_fix item blocks acceptance. The three rows below group the must_fix items whose transported severity is critical or major, by the claim they bear on. The minor must_fix items are listed under Required Revisions in Part 2.

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The main text runs about ten lines onto page 9 (the end of the Conclusion), against the 8-page format. Uncorrected, this alone draws desk rejection. | EIC | text: p. 9, Conclusion, review lines 440–449: "fields with a subtracted one, intermediate at a two-atom tie." | REV-01 |
| R2, R3, R4, R5 | The eight pages carry neither the practice-regime picture nor the significance case. The shared-label result (Theorem B.7(c)) is reached through one clause. No deployed pipeline is shown in the positive-prior regime, and no B is given for one. The positive case sits in App. A.1 and the Impact Statement. The data holder is named without an action. | EIC, R2, R3; DA concurs | text: p. 2, Section 1, review lines 086–089: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels" | REV-02, REV-03, REV-04, REV-05 |
| R14, R15, R16 | The headline wording says more than the paper shows where practical conclusions are drawn. "Only reweight" loses its t ↑ 1 limit in the Conclusion and the Impact Statement. The mass near a blend at a finite cutoff is not quantified. "May shrink as the fit improves" is untested. | DA | text: §8 "mass neither uniformly in h nor for learned fields"; see also Fig. 10(b) | REV-35, REV-36, REV-37 |

### Consensus Analysis

#### Points of Agreement (Consensus)

Counts are taken over the four non-DA seats (EIC, R1, R2, R3). Silence is not agreement. The full inventory is in the Synthesis Record, Step 1b.

- **[CONSENSUS-4]**: none.
- **[CONSENSUS-3]**: SC-3. EIC, R2 and R3 agree; R1 is silent. The main text does not identify a deployed pipeline that uses label averaging, guidance or conjunction across per-record noised labels, and it does not say what B is for such a pipeline. The three seats say so in different places:
  - R2 states it directly (W1).
  - EIC notes that B has no direct analogue for class or text conditioning and asks which deployed setups use identifying labels (W2; Questions 2 and 4).
  - R3 notes that B is not estimated for deployed systems (Detailed Comments, Practical Impact).

  Resolved by REV-03.
- **Corroborated findings** (2 of 4 seats agree, no conflict; below the consensus bar):

  | Sub-claim | Seats | Finding | Item |
  |---|---|---|---|
  | SC-2 | EIC W2, R2 W1 | State Theorem B.7(c) in the main text beside Theorem 5.3 | REV-02 |
  | SC-5 | EIC W2, R3 W4 | The data holder is named without an action | REV-05 |
  | SC-19 | R2 W5, R3 W7 | One citation is credited with four mitigations | REV-19 |
  | SC-20 | R2 W5, R3 W5 | No stated threat model for leakage, blends and mitigation | REV-20 |
  | SC-23 | R2 W8, R3 W3 | "Blend-like" overstates the SSCD evidence | REV-23 |
  | SC-32 | R3 W5, R2 Minor Issues | "No mitigation" is too strong for one positive control | REV-29 |

- **Single-reviewer findings** (1 of 4): 26 sub-claims, each evaluated against its named criterion and anchored evidence. None carries a consensus label.
  - EIC: SC-1, SC-4, SC-6, SC-7, SC-8.
  - R1: SC-9 to SC-14.
  - R2: SC-16, SC-17, SC-18, SC-21, SC-22, SC-24.
  - R3: SC-25 to SC-31, SC-33, SC-34.

  Every one I checked against the review copy holds as stated: SC-1, SC-9, SC-10, SC-13, SC-16, SC-30 and the absence in EIC W5.
- **Shared positive assessments** (strengths; no action requested):
  - The scope statements are candid and accurate (EIC S1, R2 S3, R3 S1–S3, DA).
  - Precedence is credited at the level of individual theorems (EIC S3, R2 S1, DA Observation).
  - The status of each piece of evidence is labelled where it is used (EIC S7, R1 strengths 1–2).
  - R1 read every proof the main results depend on and found no invalid step.
  - R2 found that the new results survive attribution, judged from the manuscript's account of the 2026 preprints.

#### Points of Disagreement

The synthesizing editor makes these arbitrations on the evidence and on each seat's competence. The Journal-Fit Reviewer is a party to Disagreement 1, so the editor arbitrates in its place.

**Disagreement 1: does the abstract's practical vocabulary overstate the reach of the results? (SC-15)**
- **R2 view** (W1; major; confidence 4): the abstract names classifier-free guidance, negative prompts and the conjunction of compositional generation. The conclusions about them, however, hold in a regime few deployed samplers are in: "the framing overstates their reach for guidance and composition as practised".
- **EIC view** (S1; Structural Coherence; the criterion row "title, abstract and contributions match what is proved", rated MEETS): every summary surface states the exact-field scope and "I found no over-promising". The takeaway is correct; what is thin is the positive case (W2).
- **R3 view** (S3): label granularity is scoped in the main text, and "Deployment readers can therefore tell which systems the theorems speak to."
- **Other seats**: R1 is silent. The DA (outside the count) sides with R2 in M4.
- **Disagreement type**: existence disagreement, with a perspective component (fidelity to practice against the reader's takeaway).
- **Editor's Resolution**: not upheld as a defect in the abstract's wording. Upheld in substance through REV-02 and REV-03. No change to how the abstract names the interventions is required on this ground (REV-15, transport ref S4, class `consider`). R2's dissent is preserved, and the author answers it in the response letter.
- **Resolution Rationale**:
  - Evidence first: the abstract carries its own scope.
    - It states the regime: "for priors strictly positive on a common finite support, as under Gaussian label noise on labels that identify each example" (review lines 018–020).
    - It states the contrary regime: "Under hard conditioning, the training regime of classifier-free guidance, a two-field average already blends, and for labels shared by many examples only local results hold" (lines 036–040).
    - It ends on "None of this is shown for trained samplers" (line 040).
  - R2's own S3 records that the regime boundary is stated in the abstract and the introduction.
  - The factual premise of R2's claim is uncontested and lies within R2's competence: practised guidance and composition use shared labels, outside the positive-prior regime. The paper says so at lines 086–089, and EIC W2 and DA M4 agree. That premise is carried by the must-fix items REV-02 and REV-03, which EIC also supports.
  - The resolution rests on the abstract's text, not on the length or technicality of either side's wording (Step 1c).

**Disagreement 2: the overall recommendations differ.**
- **Views**:
  - EIC recommends Major Revision, as a preliminary signal.
  - R2 recommends Major Revision.
  - R1 recommends Minor Revision, for its own seat only.
  - R3 gives no recommendation.
- **Disagreement type**: severity disagreement.
- **Editor's Resolution**: the decision is the contract arithmetic, Major Revision through F3. The recommendations are reported but not counted, averaged or voted.
- **Resolution Rationale**: under a sprint contract the mechanical synthesizer governs (editorial decision standards, §0). R1's Minor Revision reflects its own two dimensions, both at warn on minor findings. F3 evaluates all four mandatory dimensions together, and all four stand at warn.

**Disagreement 3: does the stated use of the exact reference require samplers to approach it? (DA M1 against EIC and R2; SC-38, with SC-5 and SC-31)**
- **DA view**: the paper's own evidence (Table 2, §7, Proposition D.1) shows no sampler approaching the reference, so its stated use is unsupported.
- **Contrary views**:
  - EIC: "For memorisation theorists the significance holds".
  - R2: the exact field is "the right object for an idealised memorising-limit reference".
- **Corroboration for the data-holder part**: R3 W4 and EIC W2.
- **Editor's Resolution**: upheld for the data-holder use and not upheld for the theory use. The full record is in the Devil's Advocate Adjudication.

**Disagreement 4: is the one claimed transfer to trained networks supported? (DA M3 against EIC, R2 and R3; SC-41, SC-42)**
- **DA view**: the inference rests on two assumptions that the paper elsewhere disclaims, and an untested rival account fits the data.
- **Contrary views**:
  - EIC: "the one actionable inference".
  - R2: valid "for replication of some record".
  - R3: "the most useful practical inference".
- **Editor's Resolution**:
  - The attribution to the fit stands for the t ↑ 1 target but must state that scope.
  - The clause "may shrink as the fit improves" is upheld as unsupported (REV-37).
  - The full record is in the Devil's Advocate Adjudication.

**Tensions checked and not classified as disagreements:**
- **SC-10.** R2 S5 calls the Table 2 conclusion narrow, while R1 W2 shows one plain-input seed reaching the midpoint. R2 does not address that seed, so its position is recorded as silent. App. F.2 confirms R1's reading at review lines 1262 and 4309: "one seed places 0.415 and the others none".
- **SC-7 and SC-37.** R1's statement that "The main text alone therefore carries the claims" concerns the statements of the theorems. EIC W4 concerns unflagged pointers to items that exist only in the appendix, and DA item 8 concerns the critical case w = wc. These are compatible.
- **SC-5.** The transported severities differ: major through EIC W2 and minor through R3 W4, because the sub-claim comes from two parent bundles. Neither seat rates the other's finding, and the remedies are compatible. The contract rule, not either severity, fixes the obligation. No severity dispute is recorded, and both severities stay as transported.
- **SC-3.** EIC W2's repair 3 (make noise-augmented conditioning and the inpainting label the opening motivation) and R2 W1's caution (those examples do not show the interventions in the regime) are compatible. REV-03 combines them.

### Devil's Advocate Adjudication

The DA's CRITICAL table is empty. The DA adjudication list in Step 3 is therefore empty, and no CRITICAL item blocks or escalates the decision. The DA's D3 warn counts in the contract, because D3 is eligible for both the DA and R1. Its four MAJOR items and eight minor items are adjudicated below; the DA does not enter the consensus counts. The author must respond to every DA item, including those not upheld.

**M1. The stated use of the exact reference is not supported by the paper's own evidence.**
Major; confidence 4. Anchor: table: Table 2, velocity column (0.000 ± 0.000 at the two-atom midpoint and triangle centre; at most 3/2048 at the edge midpoints).
- **Argument**:
  - Where the exact field blends, standard velocity networks put essentially no mass on the blend.
  - Where the exact field only reweights, retrained CIFAR-10 networks leave 0.168–0.276 of their samples off the training images, with variance slopes of 0.32–0.43 against the reference's 1.
  - With Proposition D.1, nothing in the paper shows any sampler approaching the reference.
- **Corroboration**:
  - R3 W4: the ranking is neither an upper bound nor a predictor.
  - EIC W2: the eight pages do not say what a data holder does next.
- **Contrary**: EIC (Significance) and R2 (Theoretical Framework).
- **Editor's assessment**: upheld in part.
  - **Data-holder use: upheld.** The paper states that no result orders a trained sampler's leakage below the reference, and its own measurements show trained networks not following the reference. This leaves the record ranking without a demonstrated use. Routed to REV-05 and REV-28.
  - **Theory use: not upheld.** §1 says the classification "says which interventions change that target, as distinct from how well a network fits it". That is a statement about the regression target, and it is accurate as stated.
  - Whether a result about the target matters to memorisation theory is a D6 and domain judgement. Both seats competent to make it hold that it does, and the DA's evidence concerns trained samplers, which the paper already disclaims.
- **Required author response**: address REV-05 and REV-28, and acknowledge the theory-use argument in the response letter.

**M2. "Only reweight" is a t ↑ 1 statement and is not shown at any sampler cutoff.**
Major; confidence 4 for the gap, 3 for the scaling estimate. Anchor: text: §8 "mass neither uniformly in h nor for learned fields"; see also Fig. 10(b).
- **Argument**:
  - §8 concedes no bound, uniform in h, on the mass near a blend at a positive cutoff.
  - Fig. 10(b) shows a source still at the tie at the cutoff.
  - By the DA's hand estimate from (13), about 2Φ(Bε) − 1 of π0 stays at the midpoint at cutoff ε, which is of order one once B exceeds about 1/ε.
  - The Conclusion and the Impact Statement drop the limit.
- **Corroboration**: none. No seat contests it.
- **Editor's assessment**:
  - **The wording gap is validated.** The Conclusion (review lines 441–442) and the Impact Statement (lines 466–470) say "only reweight" without the limit that §8 (lines 420–423) and App. A.1 (line 790) state.
  - **The size claim is unresolved.** It is the DA's own unrun estimate (confidence 3), and no seat verified or contested it. It is not credited as established (Step 1c), but the author must address it.
- **Required author response**: REV-35 and REV-36.

**M3. The one claimed transfer to trained networks rests on unstated assumptions and faces an untested rival account.**
Major; confidence 4. Anchor: text: §1 "from the fit and may shrink as the fit improves"; App. A.1 "we do not test where it comes from".
- **Argument**: the inference assumes two things that §8 and §6 disclaim.
  - Copying at a sampler's cutoff is governed by the t ↑ 1 support.
  - A sampler's endpoint law approaches the target's as the fit improves.

  A rival account fits the CIFAR-10 data equally well and predicts that the reduction does not shrink: a network with a bounded Lipschitz constant smooths the switching layers of width of order ε².
- **Contrary**: EIC, R2 and R3 endorse the inference (see Disagreement 4).
- **Editor's assessment**: upheld in part.
  - **Clause 1** ("any reduction of copying ... comes from the fit") stands as a statement about the t ↑ 1 target, as R2 holds. But §8 states that at a positive cutoff the target itself can place sources near a blend, so the attribution must state its limit scope, and cutoff effects are not separated from the fit.
  - **Clause 2** ("may shrink as the fit improves") is upheld as unsupported:
    - App. A.1 (line 792) says "we do not test where it comes from".
    - §6 gives no bound near the exact field.
    - The endorsing seats restate the clause without engaging the continuity it assumes.
  - The assessment rests on §6, §8 and App. A.1, not on the DA's technical phrasing or on the brevity of the endorsements.
- **Required author response**: REV-37, and the DA's Question 2.

**M4. The interventions that motivate the paper are not shown in the regime where its organising result holds.**
Major; confidence 4. Anchor: text: §1 "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels"; §7 "not a realistic label-noise setting".
- **Argument**:
  - Every positive result needs strictly positive priors.
  - The practised interventions are trained under hard conditioning on shared labels. There, eq. (5) and Theorem B.7(c) reverse the sign rule.
  - The CIFAR-10 instance of the threshold uses a per-pair bandwidth chosen to give B = 1.
- **Corroboration**: R2 W1 (major) and EIC W2 (major). R3 S3 adds that the identifying-label regime suits the privacy question.
- **Editor's assessment**: upheld and corroborated.
- **Required author response**: REV-02 and REV-03.

**DA minor items:**

| DA item | Disposition | Roadmap item |
|---|---|---|
| 1. "Blend-like outputs" is stronger than the measurement | Concurs with R2 W8 and R3 W3 | REV-23 (S10) |
| 2. Exactness outside the two-atom case | Concurs with R1 W6 | REV-14 (R11) |
| 3. Table 2's "exact" column | DA only. Validated: the Table 17 caption (review lines 4567–4569) and review lines 4029–4032 give 0.409 and 0.294 from 32768 sources | REV-32 (S19) |
| 4. Attribution in the Impact Statement | Concurs with R2 W5 and R3 W7 | REV-19 (S6) |
| 5. Tie condition missing from the abstract | Concurs with EIC W3 | REV-06 (S1) |
| 6. Scope of the sign rule in the abstract | First part concurs with R1 W1 (REV-09, R6). Second part ("some subtracted field") is DA only, validated against Proposition 5.5(a) | REV-33 (S20) |
| 7. "No mitigation" is too strong for one positive control | Concurs with R3 W5 and R2 Minor Issues | REV-29 (S16) |
| 8. A load-bearing step sits only in the appendix | DA only; validated in part. Below wc the main text carries the claim through Theorem 5.4(b)–(c), equations (12)–(13) and the pitchfork in §5.3. The critical case w = wc rests on Theorem C.12, which is cited but not sketched | REV-34 (S21) |

**The DA's other content:**
- The strongest counter-argument (a correct taxonomy of a singular limit) is answered through REV-02 to REV-05 and REV-35 to REV-37.
- The unexamined premise (that h = 0 versus h > 0 is the right dividing line) bears on REV-36.
- The first ignored alternative explanation (the CIFAR-10 off-support samples) bears on REV-37 and the DA's Question 2.
- The second (consistency with reports that guidance raises memorisation) concurs with R2 W4 (REV-18).

### Decision Rationale

The decision follows the contract, not a count of recommendations. Every dimension is below pass (Synthesis Record, Steps 1–3):

- **F3 fires.** All four mandatory dimensions reach warn under its majority quantifier: D1, D2 and D6 through their single owner seats, and D3 through both of its eligible seats (R1 and the DA).
- **F5 also fires.** F3 carries the higher severity, so the decision is Major Revision.
- **F1 and F2 do not fire**, because no mandatory dimension has a block of any class.
- **F4 does not fire**, because D4 stands at warn.
- **F0 cannot fire.**

**Why not a stricter decision.** No seat found a fatal flaw. R1 read every proof the main results depend on and found no invalid step. R2 found that the new results survive attribution. The DA's CRITICAL table is empty.

**Why not a more lenient one.** Four mandatory dimensions stand at warn. The one block, on D5, marks a main text longer than the stated eight pages, which the Journal-Fit Reviewer treats as a ground for desk rejection. The preliminary recommendations are reported but not counted: Major Revision from the Journal-Fit Reviewer and R2, Minor Revision from R1 for its own seat, and none from R3.

**What the revision must do.** It has three tasks:

1. Bring the main text within eight pages.
2. Carry the practice-regime picture and the significance case in the eight pages:
   - Theorem B.7(c), stated beside Theorem 5.3;
   - which deployed pipelines sit in the positive-prior regime and what B is there, or that none is known;
   - the positive case that now sits in App. A.1;
   - what the data holder can do.
3. Keep the headline wording within the stated scope:
   - the t ↑ 1 limit on "only reweight";
   - the class of combinations behind "needs three or more fields";
   - the untested clause "may shrink as the fit improves".

The other must-fix items are sentence-level or reporting fixes. The one disagreement among the scoring seats, over whether the abstract's practical vocabulary overstates reach, was arbitrated on the abstract's text, and R2's dissent is preserved.

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript, with the response letter described in Part 2. The revised manuscript will undergo another round of review.

Editorial synthesis, on behalf of the five-seat review panel

---

## Part 2: Revision Roadmap

**Source order.** Items run in seat order EIC, R1, R2, R3, DA. Within a seat, they follow the position of the item's primary finding in its card; the DA's minor items 1–8 come before its MAJOR rows M1–M4 in that card. Within a finding, they follow the sub-claim ordinal. The primary finding is the earliest weakness entry, in that order, among the item's sources. Corroborating sources and Minor Issues bullets never set the order. The order is not a priority.

**Obligation rule.** Obligation classes are editorial gates derived from the contract, not work ranks.

- **`must_fix`**: the card names the source finding as the basis of either of these:
  - a non-pass verdict on a mandatory dimension (D1, D2, D3 or D6, the dimensions evaluated by F3, the condition that set the decision);
  - a block verdict (D5).
- **`should_fix`**: any of these holds:
  - the card names the finding as the basis of the warn on the high-priority D4, which only F5 evaluates;
  - the card names it as a further point on a non-pass dimension without binding it to the trigger;
  - the card ties it to no verdict and does not mark it as non-decision-bearing.
- **`consider`**: any of these holds:
  - the card marks the finding as not decision-bearing;
  - it is a DA minor item the DA does not tie to its verdict;
  - arbitration does not uphold it as a required change.
- **Items with several sources** take the strongest class among them.
- **Excluded**: severity, consensus labels and confidence never enter this rule.

**Columns.** Severity, the Evidence Anchor and Confidence are transported from the driving finding, the item's primary source. Corroborating sources are named in the Source column, and their metadata is in Step 1b. The `Sub-Claim(s)` column carries the Step 1b `sub_claim_id`(s).

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | REV-01: bring the main text, the Conclusion included, within eight pages | SC-1 | critical | text: p. 9, Conclusion, review lines 440–449: "fields with a subtracted one, intermediate at a two-atom tie." | 5 — read from the page breaks of the review copy | EIC W1 | must_fix | section — §9 Conclusion and the repeated scope disclaimers (§1; Figure 1 and Table 1 captions) | editorial_conformance_unmet → manuscript: 8-page main-text limit |
| R2 | REV-02: add a main-text regime map, with Theorem B.7(c) stated beside Theorem 5.3 | SC-2 | major | text: p. 2, Section 1, review lines 086–089: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels" | 4 — area-chair judgement of significance | EIC W2; R2 W1 (major, 4); DA M4 concurs | must_fix | section — §5.3 or §5.5, with §1 | interpretive_ambiguity_remains → section: §5.5 (shared-label regime) |
| R3 | REV-03: identify a deployed pipeline in the positive-prior regime and its B, or state that none is known | SC-3 | major | text: p. 2, Section 1, review lines 086–089: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels" | 4 — area-chair judgement of significance | EIC W2; R2 W1 (major, 4); R3 Detailed Comments; DA M4 concurs | must_fix | section — §1 regime paragraph | evidence_gap_remains → claim: §1, review lines 079–084 ("Such priors arise when ...") |
| R4 | REV-04: make the positive significance case within the eight pages | SC-4 | major | text: p. 2, Section 1, review lines 086–089: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels" | 4 — area-chair judgement of significance | EIC W2 | must_fix | section — §1 and §9 | acceptance_criterion_unmet → claim: contract D6 significance case within the eight pages |
| R5 | REV-05: state what the data holder can do with the results, or narrow the audience | SC-5 | major (EIC W2) · minor (R3 W4) | text: p. 2, Section 1, review lines 086–089 (EIC W2); text: Section 1, "a data holder who wants an idealised, memorising-limit reference" (R3 W4) | 4 (EIC W2) · 4 (R3 W4) | EIC W2; R3 W4; DA M1 concurs in part | must_fix | sentence — §1 audience sentence | claim_scope_unsupported → claim: §1 "a data holder who wants an idealised, memorising-limit reference" |
| R6 | REV-09: qualify the abstract's "needs three or more fields" with the class in which it is proved | SC-9 | minor | text: Abstract, review lines 025–026, "Leaving the training set needs a signed combination of three or more fields"; Section 8, review line 420, "change sign or depend on the state are not covered" | 4 — abstract read against Theorems 5.1, 5.2 and Lemma C.4 | R1 W1; DA item 6 concurs | must_fix | sentence — Abstract | claim_scope_unsupported → claim: Abstract, review lines 025–026 |
| R7 | REV-10: make "only with an input centred at a known tie" consistent with the single plain-input seed | SC-10 | minor | text: Section 1, review lines 138–139, "networks reach it only with an input centred at a known tie" | 4 — the standard-deviation bound plus the appendix's per-seed statement | R1 W2 | must_fix | sentence — §1; App. F.2, review line 4311 | claim_scope_unsupported → claim: §1, review lines 138–139 |
| R8 | REV-11: give per-seed counts, a tolerance, the source sharing and the exact column's uncertainty for Table 2 | SC-11 | minor | table: Table 2, two atoms B = 1 midpoint 2wc row, data and velocity-oracle columns (mean ± population s.d. over five seeds) | 4 — standard small-seed reporting; per-seed files not seen | R1 W3 | must_fix | re_analysis — per-seed counts from the archived runs; Table 2 caption | reporting_requirement_unmet → table: Table 2 |
| R9 | REV-12: name the two rebuilt analysis scripts and say whether their inputs are released | SC-12 | minor | text: Appendix F.1, review line 3806, "The analysis script of the original pass was not kept" | 3 — released artefacts not checked | R1 W4 | must_fix | sentence — Reproducibility statement (App. A) | method_reproducibility_unresolved → section: Reproducibility statement |
| R10 | REV-13: state the threshold case in Table 7's edge-midpoint row | SC-13 | minor | table: Table 7, last row (conjunction of N conditions on the regular simplex, at an edge midpoint) | 3 — whether Lemma C.10's pinning survives the other N − 2 atoms was not checked | R1 W5 | must_fix | sentence — Table 7, last row, with the argument or an "open" label | interpretive_ambiguity_remains → table: Table 7, last row |
| R11 | REV-14: enumerate the profiles at z for the source and saddle rows, or restrict the agreement claim | SC-14 | minor | text: Table 15 caption, review line 4240, "The class of the profile and tr Γ are computed from Γ(0)." | 3 — uniqueness may be established elsewhere in the appendix | R1 W6; DA item 2 concurs | must_fix | re_analysis — profile enumeration for the Table 15 source and saddle rows; the alternative is to restrict §7, the Table 8 caption and Contribution 2 | evidence_gap_remains → table: Table 15 and Table 8 source and saddle rows |
| R12 | REV-16: state that the blend results hold for the deterministic flow | SC-16 | minor | absence: §8 Limitations — expected a statement that the blend results are proved for the deterministic flow only and that stochastic samplers are not covered; checked Abstract, §1, §2, §7, §8, §9, Impact Statement, App. A.2, App. C.1 | 3 — the escape argument is a leading-order heuristic | R2 W2 | must_fix | sentence — §8; Impact Statement | claim_scope_unsupported → section: §8 Limitations |
| R13 | REV-17: give the (s, s_neg) region that blends, and qualify "some negative-prompt recipes" | SC-17 | minor | text: §5.4, "a milder negative prompt that also favours a subtracts an intermediate field too, and sends 0.316 to the midpoint"; App. F.2, "coefficients 0.91 and −4, unconditional coefficient 4.09" | 4 — the reviewer's own computation with (13) at the paper's log-odds | R2 W3 | must_fix | re_analysis — blending region of the unconditional-base recipe from (13) | claim_scope_unsupported → claim: "some negative-prompt recipes" (Abstract, Contribution 1, §9) |
| R14 | REV-35: state the t ↑ 1 limit at every use of "only reweight" | SC-39 | major | text: §8 "mass neither uniformly in h nor for learned fields"; see also Fig. 10(b) | 4 — for the gap, documented by §8 and Fig. 10(b) | DA M2 | must_fix | sentence — §9, review lines 441–442; Impact Statement, review lines 466–470 | claim_scope_unsupported → claim: "Mixtures, two-field combinations and bounded schedules only reweight" |
| R15 | REV-36: report or bound the finite-cutoff mass near the midpoint | SC-40 | major | text: §8 "mass neither uniformly in h nor for learned fields"; see also Fig. 10(b) | 3 — the DA's hand estimate, not run | DA M2 | must_fix | re_analysis — the DA's Question 1 computation with the stiff integrator | evidence_gap_remains → section: §8 Limitations |
| R16 | REV-37: restate the one transfer claim within what the paper shows | SC-41, SC-42 | major | text: §1 "from the fit and may shrink as the fit improves"; App. A.1 "we do not test where it comes from" | 4 — assumptions read from §1, §6, §8 and A.1; the rival account is the DA's untested hypothesis | DA M3 | must_fix | sentence — §1 "What transfers to trained samplers"; App. A.1; Impact Statement, review lines 474–476 | claim_scope_unsupported → claim: §1, review lines 102–106 |

### Required Item Details

**R1: Bring the main text within eight pages** (REV-01)
- **Problem**: the last ten lines of the Conclusion (review lines 440–449) fall on page 9, before the AI Use Statement. The format for this review is an 8-page main text. The review copy confirms this: page 8 ends at review line 439.
- **Source**: EIC W1 (critical; confidence 5): "Uncorrected, this defect alone would end the submission whatever its merit". The EIC's Minor Issues add caption repetition as a further place to cut.
- **Requirement**: cut at least ten lines from the eight pages. The EIC names three places to cut:
  - the Conclusion, which restates the abstract;
  - the exact-field disclaimer, repeated about six times;
  - the scope qualifiers repeated in the Figure 1 and Table 1 captions.
- **Acceptance criteria**: In the compiled PDF the main text, Conclusion included, ends on or before page 8, with no change to the template or margins.

**R2: State the shared-label picture beside Theorem 5.3** (REV-02)
- **Problem**: the only result for the regime closest to practice is Theorem B.7: hard conditioning on labels shared by many examples. Under it, a two-class conjunction charges a cross-class tie for every w ≥ 0, so neither the sign rule nor wc carries over. The main text reaches this result through one clause of §1 (review lines 089–094) and the Table 1 caption.
- **Source**:
  - EIC W2 (major; confidence 4; repair 1);
  - R2 W1 (major; confidence 4; remedy (i));
  - DA M4 concurs. Corroborated finding (2/4).
- **Requirement**: add to the main text:
  - a short regime map that sets each intervention against the positive-prior, hard identifying-label and hard shared-label regimes;
  - Theorem B.7(c), stated in three to five lines beside Theorem 5.3 as its class-label counterpart, with its locality caveat.
- **Acceptance criteria**: The eight pages state Theorem B.7(c) with its locality caveat in §5.3 or §5.5 beside Theorem 5.3, and map each intervention onto the three regimes.

**R3: Say which deployed pipelines, if any, sit in the positive-prior regime, and what B is there** (REV-03)
- **Problem**: the regime's practical motivation rests on two passing mentions: noise augmentation of a conditioning signal, and the CIFAR-10 inpainting label. The main text has four gaps here:
  - It does not show that these pipelines use label averaging, guidance or conjunction across records.
  - It does not say what B would be for them.
  - B has no stated counterpart for class or text conditioning.
  - The CIFAR-10 composition runs choose a per-pair bandwidth to give B = 1.
- **Source**:
  - R2 W1 (major; confidence 4; remedy (ii));
  - EIC W2 (major; confidence 4; repair 3; Questions 2 and 4);
  - R3 Detailed Comments (Practical Impact);
  - DA M4 concurs. [CONSENSUS-3]; R1 is silent.
- **Requirement**: in §1, do one of the following:
  - identify a deployed pipeline in which per-record labels are noised with a known bandwidth and the interventions are used, and give its B;
  - or state that no such pipeline is known.

  Make the passing examples the opening motivation only together with that statement; this combines EIC's repair with R2's caution. R2 suggests linking Gu et al. (2025), on per-example labels and memorisation, as motivation.
- **Acceptance criteria**: §1 either names at least one deployed pipeline in the regime, with the interventions it uses and its B or an estimate of it, or states that no deployed pipeline in the regime is known.

**R4: Make the positive significance case within the eight pages** (REV-04)
- **Problem**: within the eight pages, the case for the named audiences rests on one sentence naming the audiences and on the "What transfers" paragraph. The practice list ("What this means in practice") is in App. A.1, and the data-holder consequences are in the Impact Statement. Meanwhile the exact-field disclaimer recurs about six times.
- **Source**: EIC W2 (major; confidence 4; repair 2). Single-reviewer finding.
- **Requirement**: replace repeated disclaimers with the two strongest App. A.1 points, so that a reader of the eight pages learns what the exact-field answer changes for a memorisation theorist and for a guidance or composition researcher. Keep the moved statements within the scope fixed by R14–R16; App. A.1 already states the t ↑ 1 limit and that the source of the copying reduction is untested.
- **Acceptance criteria**: The eight pages state at least one consequence that memorisation theorists, and one that guidance or composition researchers, can act on, while §1 and §8 keep their exact-field scope statements.

**R5: State what the data holder can do with the results** (REV-05)
- **Problem**: §1 addresses the results to "a data holder who wants an idealised, memorising-limit reference", yet the eight pages give the data holder no action to take. The data-holder consequences sit in the Impact Statement and App. A.1.
- **Source**:
  - EIC W2 (major; confidence 4);
  - R3 W4 (minor; confidence 4);
  - DA M1 concurs for the data-holder use. Corroborated finding (2/4).
- **Requirement**: either narrow the audience sentence, or state in the main text the use the results support. One option for the second route is REV-28 (S15), R3's reading of p_i^(h)(y) as the true-positive rate, at zero false-positive rate, of a one-query membership test.
- **Acceptance criteria**: The main text either drops the data-holder audience or states one decision or measurement the data holder can base on the results, scoped to the exact field.

**R6: Carry the coefficient scope into the abstract** (REV-09)
- **Problem**: the abstract says that leaving the training set "needs" a signed combination of three or more fields. This is proved only among fixed-coefficient combinations and bounded nonnegative schedules of bounded variation. A two-field combination with a bounded schedule that changes sign is neither covered nor excluded (§8, review lines 419–420). The Conclusion keeps "with constant coefficients"; the abstract does not.
- **Source**: R1 W1 (minor; confidence 4). DA item 6 concurs.
- **Requirement**: qualify the abstract's statement. R1 suggests "among fixed-coefficient combinations and bounded nonnegative schedules".
- **Acceptance criteria**: The abstract's necessity statement names the class of combinations in which it is proved, consistent with §9.

**R7: Correct "only with an input centred at a known tie"** (REV-10)
- **Problem**: §1 (review lines 138–139) says networks reach the blend only with a tie-centred input. The plain-input data predictor reaches the B = 1, 2wc midpoint in one seed, at 0.415: Table 2 reports 0.083 ± 0.166, and App. F.2 confirms the seed (review lines 1262 and 4309). Yet App. F.2 also says "the rescaled input is necessary" (review line 4311).
- **Source**: R1 W2 (minor; confidence 4).
- **Requirement**: either say what "reach" excludes (for example, endpoints that are fixed points of the network's prediction, Proposition D.1(b)), or replace "only" with "reliably". Align App. F.2 with the change.
- **Acceptance criteria**: §1 and App. F.2 state the claim in a form consistent with the single plain-input seed at 0.415.

**R8: Report Table 2 per seed and against a stated tolerance** (REV-11)
- **Problem**: Table 2 summarises outcomes that differ sharply across five seeds by their mean ± population s.d. Several things are missing:
  - per-seed counts;
  - a tolerance for what "follow" means;
  - in Table 2's caption, whether the 2048 sources are shared across seeds (Table 17's caption says "2048 shared sources");
  - a comparable footing for the exact column, which is a probability while the learned columns are fractions of 2048 sources. Their binomial error, about 0.0075 to 0.011, is the size of some reported gaps.
- **Source**: R1 W3 (minor; confidence 4); R1 Question 2.
- **Requirement**: add per-seed counts out of 2048 in an appendix table. In the Table 2 caption, state the tolerance and whether the sources are shared. Give either the exact field's fraction on the same sources or a binomial interval on the exact probability.
- **Acceptance criteria**: An appendix table gives per-seed counts for every Table 2 cell, and the Table 2 caption states the tolerance, the source sharing and the exact column's uncertainty.

**R9: Name the two rebuilt analysis scripts** (REV-12)
- **Problem**: two scripts were not kept: the analysis script for the CIFAR-10 off-support targets (App. F.1, review line 3806), and the script that ran the d = 8 and d = 32 grid (App. F.2, review line 4614). The rebuilt training script reproduces the archived losses only to within 0.6%, under another PyTorch version.
- **Source**: R1 W4 (minor; confidence 3).
- **Requirement**: name both cases in the reproducibility statement, and say whether the stored samples and archived runs that the replacement scripts read are released with the code.
- **Acceptance criteria**: The reproducibility statement lists both rebuilt scripts and states whether their inputs are in the released archive.

**R10: Settle the threshold case in Table 7's edge-midpoint row** (REV-13)
- **Problem**: the last row of Table 7 gives positive probability above N/(2 tanh²(B/2)) − 1 and probability 0 "for smaller w" (review lines 1143–1146). It says nothing at the threshold itself, where the reduced profile is nonhyperbolic and Theorem 5.4 does not decide.
- **Source**: R1 W5 (minor; confidence 3; R1 verified the threshold); R1 Question 3.
- **Requirement**:
  - If Theorem C.12 covers the edge-midpoint reduction, state "probability 0 for w at or below the threshold".
  - Otherwise, mark the threshold case open.
- **Acceptance criteria**: Table 7's last row, and the matching appendix sentence, state the threshold case either as proved with a pointer or as open.

**R11: Enumerate the profiles at z, or restrict the agreement claim** (REV-14)
- **Problem**: §7 says the spectral classification agrees in every row that can test it, and the Table 8 caption says sources and saddles put no source at z. But Theorem 5.4(c) needs every profile at z to be hyperbolic and none to be a sink. Table 15 classifies only ξ = 0 (caption, review line 4240), and uniqueness of that profile is shown only for two atoms. The same gap bears on Contribution 2's exactness in symmetric configurations (DA item 2).
- **Source**: R1 W6 (minor; confidence 3); R1 Question 1. DA item 2 concurs.
- **Requirement**: choose one:
  - enumerate the profiles M(ξ) = z for the triangle, simplex, rectangle and box rows;
  - or restrict the agreement claim to the sink rows, and state in Contribution 2 what "exact" covers in symmetric configurations.
- **Acceptance criteria**: Either the appendix lists every profile at z, with its class, for each source and saddle row, or §7, the Table 8 caption and Contribution 2 confine the claim to what ξ = 0 establishes.

**R12: State that the blend results concern the deterministic flow** (REV-16)
- **Problem**: every theorem concerns the endpoint of the probability-flow ODE. Neither §8 nor the Impact Statement says that the atom-versus-blend dichotomy is proved only for that flow; the closest stochastic result (Azangulov et al., 2026) is cited only in §2. R2 offers a leading-order argument, which is a heuristic and not a proof, that reverse-SDE noise would leave the blend's well.
- **Source**: R2 W2 (minor; confidence 3); R2 Question 3.
- **Requirement**: add a sentence to §8, and to the Impact Statement where it discusses sampling, saying that stochastic samplers are not covered. R2 suggests, ideally, a one-dimensional exact-field computation with an Euler–Maruyama sampler at the Theorem 5.3 configuration.
- **Acceptance criteria**: §8 states that the results are proved for the deterministic flow and that stochastic samplers are not covered, and the response letter reports the computation or why it was not run.

**R13: State which negative-prompt coefficients blend** (REV-17)
- **Problem**: the abstract, Contribution 1 and §9 say that some negative-prompt recipes blend. Substitution never blends (Theorem 5.2). The one blending recipe computed (App. F.2) uses positive coefficient 0.91, negative −4 and unconditional 4.09. R2's check with (13), at the same restricted log-odds, gives two results:
  - equal positive and negative scales of 3, 5 or 7.5 do not blend;
  - a sink first appears when the negative scale is about 3.4 to 3.9 times the positive one.
- **Source**: R2 W3 (minor; confidence 4); R2 Question 4.
- **Requirement**: state in the main text which region of (s, s_neg) blends at given restricted log-odds, and qualify "some negative-prompt recipes" accordingly.
- **Acceptance criteria**: The main text gives the blending region, or the condition that defines it, for the unconditional-base negative recipe, and qualifies "some negative-prompt recipes" in the abstract, Contribution 1 and §9.

**R14: State the t ↑ 1 limit at every use of "only reweight"** (REV-35)
- **Problem**: §8 (review lines 420–423) says that "only reweight" concerns the limit t ↑ 1 and that the mass near a blend at a positive cutoff is not bounded. The Conclusion (review lines 441–442) and the Impact Statement (review lines 466–470) state "only reweight" without the limit.
- **Source**: DA M2 (major; confidence 4 for the gap). Validated on the review copy.
- **Requirement**: add the limit to every main-text use of "only reweight" that lacks it, and to the Impact Statement.
- **Acceptance criteria**: Every use of "only reweight" in the main text and the Impact Statement carries "as t → 1" or a pointer to the §8 limitation.

**R15: Quantify or bound the finite-cutoff mass near a blend** (REV-36)
- **Problem**: at h > 0, a two-field average only reweights in the limit. Fig. 10(b) shows a source still at the tie at the cutoff for h = 0.05 and 0.2, and §8 gives no bound uniform in h. The DA's hand estimate from (13), not run, puts the fraction of π0 still at the midpoint at cutoff ε at about 2Φ(Bε) − 1: about 0.31 for h = 0.05 and ε = 10⁻³.
- **Source**: DA M2 (major; confidence 3 for the scaling estimate); DA Question 1. Unresolved: no seat verified or contested the estimate.
- **Requirement**: run the computation of the DA's Question 1 with the stiff integrator in the setting of Theorem 5.3 (w = 0; u0 = ℓ = 1; h = 0.05 and 0.2; cutoffs 10⁻³, 10⁻⁴ and 10⁻⁵), or give a scaling or a bound. State the resulting finite-cutoff behaviour in §8.
- **Acceptance criteria**: §8 states the finite-cutoff behaviour as a scaling, a bound or computed fractions, and the response letter reports the computation of the DA's Question 1 or the reason it cannot be run.

**R16: Restate the one transfer claim within what the paper shows** (REV-37)
- **Problem**: §1 offers one inference as transferring to trained networks: "any reduction of copying it brings in a trained network comes from the fit and may shrink as the fit improves". It has two parts:
  - The attribution to the fit holds for the t ↑ 1 target. But §8 states that at a positive cutoff the target itself can place sources near a blend, and the attribution does not say so.
  - The clause "may shrink as the fit improves" has no support in the paper. App. A.1 (review line 792) says "we do not test where it comes from", and §6 gives no bound near the exact field.
- **Source**: DA M3 (major; confidence 4), upheld in part after adjudication. EIC, R2 and R3 endorse the first clause; see Disagreement 4.
- **Requirement**:
  - State that the attribution concerns the t ↑ 1 target, and that cutoff and discretisation effects are not separated from the fit.
  - For "may shrink as the fit improves", choose one: present it as an untested conjecture, naming the assumption it needs; drop it; or test it as in the DA's Question 2 (off-support fraction against capacity, training length or a layer-resolving input).
- **Acceptance criteria**: In §1, App. A.1 and the Impact Statement, the attribution names its t ↑ 1 scope, and the "may shrink" clause is either labelled an untested conjecture with its assumption, removed, or backed by the test reported in the response letter.

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | REV-06: make the abstract readable without the paper. Gloss B, wc, tie and blend; state the tie condition of the threshold claim; reduce the spectral sentence to its consequence | SC-6 | minor | text: Abstract, review lines 033–036: "the signs of the eigenvalues of a signed posterior covariance decide whether a hyperbolic profile attracts an open set of sources" | 4 — read as a main-track reader without the body of the paper | EIC W3; DA item 5 concurs | should_fix | sentence — Abstract | interpretive_ambiguity_remains → section: Abstract |
| S2 | REV-07: flag appendix-only items where the main text cites them (Fact 4.1, Theorem 4.2, eq. (21), v_p through Lemma B.3); give F_w in one display in §5.3; consider appendix numbers for results stated only in App. A.3 | SC-7 | minor | text: p. 5, Section 5.1, review line 238: "Strict positivity of the priors is essential. By Fact 4.1(b)(i)" | 4 — each pointer checked against the main-text numbering | EIC W4 | should_fix | sentence — §4, §5.1, §5.3 and the Figure 2 caption | reader_traceability_reduced → section: §4–§5 |
| S3 | REV-08: add a compute paragraph (hardware, time per experiment family, library versions or a lock file) and a seed table to the reproducibility statement | SC-8 | minor | absence: Reproducibility statement (App. A, p. 14) and Artifacts paragraph (App. F.2, p. 86) — expected hardware, compute budget and software versions for the exact-field integrations and the trained networks; checked main text, Reproducibility statement, App. F.1, App. F.2 with its Artifacts paragraph, and a search of all 86 pages for GPU, CPU, hours, CUDA and Python | 4 — App. A and App. F read in full, plus a text search | EIC W5 | should_fix | section — Reproducibility statement (App. A) | method_reproducibility_unresolved → section: Reproducibility statement |
| S4 | REV-15: a SPLIT, arbitrated. No change to the abstract's naming of interventions is required on this ground; tightening its practical vocabulary is optional; answer R2's point in the response letter | SC-15 | major | text: §1, lines 091–094, "with shared labels the hard conjunction of two classes gives a tie of one example from each positive probability for every w ≥ 0"; §1, lines 146–148, "which has no direct analogue for class or text conditioning" | 4 — trains and analyses class- and text-conditional models; may weigh practical fidelity heavily | R2 W1, disputed by EIC and R3 | consider | sentence — Abstract | interpretive_ambiguity_remains → section: Abstract (practical vocabulary) |
| S5 | REV-18: either prove a monotonicity statement where the endpoint law is computable (two atoms on the line), or present "stronger guidance concentrates the endpoint law on fewer records" as an observation in the computed examples | SC-18 | minor | text: Impact Statement, lines 483–484, "Under the exact field, stronger guidance concentrates the endpoint law on fewer records" | 4 — checked against Theorems 5.1 and 5.2, the appendix summary and Figure 1 | R2 W4; DA second ignored alternative explanation concurs | should_fix | sentence — Impact Statement | evidence_gap_remains → claim: Impact Statement, review lines 483–486 |
| S6 | REV-19: attribute the copy-reduction evidence per knob: Somepalli et al. (2023a) for conditioning randomisation, and the guidance papers already cited for the guidance knobs. Write "not established" where no evidence exists, and note that a delayed nonnegative guidance schedule (Jain et al., 2025) falls in Theorem 5.2's class | SC-19 | minor | text: Impact Statement, lines 473–474, "These knobs do reduce copying in trained models (Somepalli et al., 2023a)" | 4 — familiar with Somepalli et al. (2023a) and the guidance–memorisation papers | R2 W5; R3 W7 (minor, 3); DA item 4 concurs | should_fix | sentence — Impact Statement; App. A.1 | claim_scope_unsupported → claim: Impact Statement, review lines 473–476 |
| S7 | REV-20: map an atom and a blend onto three readings: copy or replication, reconstruction by an informed adversary, and membership of both records. Say which reading each mitigation statement and the "does not come from the regression target" inference refer to, and define "leakage" where it is first used | SC-20 | minor | text: Impact Statement, lines 473–474, "These knobs do reduce copying in trained models (Somepalli et al., 2023a)" | 4 — familiar with the cited copying literature | R2 W5; R3 W5 (minor, 4) and R3 Minor Issues | should_fix | section — a short §1 paragraph or two lines in the Impact Statement | interpretive_ambiguity_remains → section: §1 and Impact Statement |
| S8 | REV-21: add one sentence to §2 relating the posterior-mean map to modern Hopfield retrieval (Ramsauer et al., 2021), with its contrast. There, metastable averages come from a single retrieval at low inverse temperature; here, blends need a subtracted field as the inverse temperature grows | SC-21 | minor | text: App. A.2, "Dense associative memories provide a modern energy-based extension of this perspective (Krotov & Hopfield, 2016)" | 4 — familiar with the modern Hopfield literature | R2 W6 | consider | sentence — §2; App. A.2 | reader_traceability_reduced → section: §2 |
| S9 | REV-22: cite sources for the negative-prompt recipes analysed, for the negative-prompting literature and for guided flows (R2 names Ban et al., 2024; Armandpour et al., 2023; Koulischer et al., 2025; Zheng et al., 2023). Note that projected or state-dependent variants fall outside the constant-coefficient class | SC-22 | minor | absence: §2 and App. Table 7 — expected a source for the negative-prompt recipes analysed and citations of the negative-prompting and guided-flow literature; checked §1, §2, §5.2, §5.4, Table 1, App. A.2, App. Table 7, App. F.2, References | 4 — follows the guidance and negative-prompting literature | R2 W7 | consider | sentence — §2; Table 7 | reader_traceability_reduced → section: §2 |
| S10 | REV-23: in §1 and the appendix summary, replace "blend-like outputs" with a description of the measurement, for example "off-support samples, some of them nearer in SSCD space to a pair average than to either image"; add the term to Table 4 or drop it | SC-23 | minor | text: §1, lines 139–141, "trained label-noise networks produce blend-like outputs that the exact field excludes" | 4 — checked against Section 3, Section 7 and App. F.1 | R2 W8 and Minor Issues; R3 W3 (minor, 4); DA item 1 concurs | should_fix | sentence — §1; App. A.1 summary; Table 4 | claim_scope_unsupported → claim: §1, review lines 139–141 |
| S11 | REV-24: for w ∈ [−1, 0), replace "negative guidance" with "weak guidance" or "guidance scale below one", and add the term to Table 4 | SC-24 | minor | text: Impact Statement, lines 466–468, "label averaging, negative guidance and bounded nonnegative guidance schedules of bounded variation give no guarantee against replication" | 4 — usage checked against Table 1 and the negative-guidance literature | R2 W9 and Minor Issues | consider | sentence — Table 1; eq. (6) text; Impact Statement; Table 4 | interpretive_ambiguity_remains → section: Impact Statement and Table 1 |
| S12 | REV-25: report the off-support and SSCD statistics on the generated half alone; say whether the nearest record is the queried one; add a member-versus-non-member comparison, with the same networks conditioned on the top halves of test images | SC-25, SC-26, SC-27 | minor | text: Appendix F.1, "the label of an image is its top half (k = 1536)" and "count a sample as a feature-space copy when its cosine similarity to a training image exceeds 0.5" | 4 — replication-audit design; the size of the effect is unknown | R3 W1 | should_fix | new_data — sampling on test-image top halves; plus re-analysis of stored samples for the generated-half and nearest-record statistics (App. F.1) | evidence_gap_remains → dataset: CIFAR-10 label-noise samples (App. F.1) |
| S13 | REV-26: compute the blend share against a non-member null (test images, or one draw's samples scored against another draw's training images), and give intervals across networks or conditions instead of pooled Wilson intervals | SC-28, SC-29 | minor | text: Appendix F.1 (A copy-detection check), "against at most 0.001 for on-support ones" and "about one in six looks more like a blend of two" | 4 (SC-28) · 3 (SC-29, the interval point) | R3 W2 | should_fix | re_analysis — App. F.1 copy-detection check, on stored samples | evidence_gap_remains → claim: App. F.1 "about one in six looks more like a blend of two" and the 0.170 of §7 |
| S14 | REV-27: add one sentence to §7: most off-support samples are still perceptual copies of one image (0.715 and 0.752), and the blend share depends on the threshold (0.082 and 0.077 at the 99% null quantile) | SC-30 | minor | text: Section 7, "they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images" | 4 — direct comparison of §7 with App. F.1 and Table 10 | R3 W3 | should_fix | sentence — §7 | claim_scope_unsupported → claim: §7, review lines 410–416 |
| S15 | REV-28: either narrow the data-holder audience, or state the ranking's use in privacy terms: p_i^(h)(y) as the true-positive rate, at zero false-positive rate, of a one-query membership test by an adversary who holds a_i. Optionally, check on CIFAR-10 whether the top-ranked records are the ones the networks return | SC-31 | minor | text: Section 1, "a data holder who wants an idealised, memorising-limit reference" | 4 — membership-inference evaluation and audit practice | R3 W4; DA M1 concurs in part | should_fix | section — §1 audience sentence; App. A.1 | claim_scope_unsupported → claim: App. A.1 record ranking |
| S16 | REV-29: in §1 and the Impact Statement, replace "no mitigation" with "not a reliable mitigation", and say under which threat model the blend, or the verbatim record, is the harmful endpoint | SC-32 | minor | text: Impact Statement, "are combinations of training records" and "Fixed-step sampling is not a mitigation" | 4 — threat modelling for extraction, reconstruction and membership inference | R3 W5; R2 Minor Issues; DA item 7 concurs | should_fix | sentence — §1, review line 143; Impact Statement, review lines 490–493 | claim_scope_unsupported → claim: "Fixed-step samplers are no mitigation" |
| S17 | REV-30: where §1 says an exact midpoint is never flagged, name the ratio criterion and its constants | SC-33 | minor | text: Section 1, "An exact midpoint is by construction never flagged by the ratio criterion of (ℓ2, δ)-extraction" | 3 — recalled from Carlini et al. (2023) without re-reading it | R3 W6 | should_fix | sentence — §1, review lines 148–149 | interpretive_ambiguity_remains → claim: §1, review lines 148–152 |
| S18 | REV-31: add one or two sentences: duplicates add weight to a record's return probability, and a blend of near-duplicates is a copy of both. Note any near-duplicate pairs within each 2000-image CIFAR-10 draw | SC-34 | minor | text: Section 5, "atoms at one location can be merged by adding their weights" | 4 — deduplication and extraction-audit practice | R3 W8 | should_fix | sentence — §5 or Impact Statement; App. F.1 | interpretive_ambiguity_remains → section: §5 and Impact Statement |
| S19 | REV-32: either label Table 2's triangle edge-midpoint "exact" entries as Monte Carlo fractions of the first 4096 sources, or use the 32768-source values (0.409 and 0.294, with standard errors of at most 0.003) | SC-35 | minor (from the DA's "Minor issues" heading) | table: Table 2, triangle edge-midpoint rows, exact column | 4 — numbers compared across Table 2, Table 17 and A.4 | DA item 3 | should_fix | sentence — Table 2 caption or entries | reporting_requirement_unmet → table: Table 2, exact column |
| S20 | REV-33: in the abstract, write "some subtracted field" for "the subtracted field", because Proposition 5.5(a) allows several subtracted fields | SC-36 | minor (from the DA's "Minor issues" heading) | text: Abstract "Leaving the training set needs a signed combination of three or more fields" | 4 — abstract compared with Theorem 5.2, Proposition 5.5 and §8 | DA item 6 | consider | sentence — Abstract | claim_scope_unsupported → claim: Abstract, review lines 027–028 |
| S21 | REV-34: in §5.5, sketch in two sentences the step from Theorem 5.3 and the reduction to (13) to a null basin at and below wc in every training set and dimension, citing Theorem C.12 for w = wc | SC-37 | minor (from the DA's "Minor issues" heading) | text: §5.5 "in any training set and dimension, the midpoint has positive probability" | 3 — main text compared with C.12 and C.13 | DA item 8 | should_fix | sentence — §5.5 | reader_traceability_reduced → claim: §5.5 and Contribution 2 "in every training set" |

### Source-Traceability Checklist

The checklist preserves the immutable source order and does not suggest a work order. Author triage (`will_address`, `wont_address` or `not_on_point`) is collected later in the separate author-adjudication sidecar.

- [ ] R1 (REV-01) — obligation `must_fix`: bring the main text, Conclusion included, within eight pages
- [ ] R2 (REV-02) — obligation `must_fix`: state Theorem B.7(c), and a regime map, beside Theorem 5.3
- [ ] R3 (REV-03) — obligation `must_fix`: identify a deployed pipeline in the positive-prior regime with its B, or state that none is known
- [ ] R4 (REV-04) — obligation `must_fix`: make the positive significance case within the eight pages
- [ ] R5 (REV-05) — obligation `must_fix`: state what the data holder can do, or narrow the audience
- [ ] S1 (REV-06) — obligation `should_fix`: make the abstract readable without the paper
- [ ] S2 (REV-07) — obligation `should_fix`: flag appendix-only items cited in the main text
- [ ] S3 (REV-08) — obligation `should_fix`: add compute, software versions and a seed table to the reproducibility statement
- [ ] R6 (REV-09) — obligation `must_fix`: qualify "needs three or more fields" in the abstract
- [ ] R7 (REV-10) — obligation `must_fix`: correct "only with an input centred at a known tie"
- [ ] R8 (REV-11) — obligation `must_fix`: report Table 2 per seed, against a stated tolerance
- [ ] R9 (REV-12) — obligation `must_fix`: name the two rebuilt analysis scripts
- [ ] R10 (REV-13) — obligation `must_fix`: settle the threshold case in Table 7's edge-midpoint row
- [ ] R11 (REV-14) — obligation `must_fix`: enumerate the profiles at z, or restrict the agreement claim
- [ ] S4 (REV-15) — obligation `consider`: the arbitrated SPLIT on the abstract's practical vocabulary; answer R2's point
- [ ] R12 (REV-16) — obligation `must_fix`: state that the blend results concern the deterministic flow
- [ ] R13 (REV-17) — obligation `must_fix`: state which negative-prompt coefficients blend
- [ ] S5 (REV-18) — obligation `should_fix`: prove or reword the claim that guidance concentrates the endpoint law
- [ ] S6 (REV-19) — obligation `should_fix`: attribute the copy-reduction evidence per knob
- [ ] S7 (REV-20) — obligation `should_fix`: state the threat model behind leakage, blends and mitigation
- [ ] S8 (REV-21) — obligation `consider`: relate the work to modern Hopfield retrieval
- [ ] S9 (REV-22) — obligation `consider`: cite the negative-prompting and guided-flow literature
- [ ] S10 (REV-23) — obligation `should_fix`: replace "blend-like"
- [ ] S11 (REV-24) — obligation `consider`: rename "negative guidance"
- [ ] S12 (REV-25) — obligation `should_fix`: generated-half, nearest-record and member-versus-non-member statistics for the inpainting audit
- [ ] S13 (REV-26) — obligation `should_fix`: a non-member null for the blend share, and clustered intervals
- [ ] S14 (REV-27) — obligation `should_fix`: report in §7 that most off-support samples are copies
- [ ] S15 (REV-28) — obligation `should_fix`: narrow or reframe the use of the record ranking
- [ ] S16 (REV-29) — obligation `should_fix`: "not a reliable mitigation", with its threat model
- [ ] S17 (REV-30) — obligation `should_fix`: name the ratio criterion and its constants
- [ ] S18 (REV-31) — obligation `should_fix`: draw out duplicates and near-duplicates for data holders
- [ ] S19 (REV-32) — obligation `should_fix`: relabel or replace Table 2's triangle edge-midpoint exact entries
- [ ] S20 (REV-33) — obligation `consider`: "some subtracted field" in the abstract
- [ ] S21 (REV-34) — obligation `should_fix`: sketch the critical-case step in §5.5
- [ ] R14 (REV-35) — obligation `must_fix`: state the t ↑ 1 limit at every use of "only reweight"
- [ ] R15 (REV-36) — obligation `must_fix`: quantify or bound the finite-cutoff mass near a blend
- [ ] R16 (REV-37) — obligation `must_fix`: restate the one transfer claim within what the paper shows

### Response Letter Instructions

Use the format in `templates/revision_response_template.md` of the reviewer skill, and respond item by item.

1. **Roadmap items.** Respond to every item, R1–R16 (REV-01 to REV-37 with obligation `must_fix`) and S1–S21, in the source order above. For each, say what changed and where, or why you did not change it. A declined `must_fix` item stays visible and unresolved for the re-review.
2. **Devil's Advocate.** Respond to every DA item:
   - all four MAJOR items, including the parts not upheld (the theory-use argument of M1, and M3's first clause as an attribution);
   - the strongest counter-argument;
   - the unexamined premise;
   - both ignored alternative explanations.
3. **Questions.** Answer every question in every card: EIC Q1–Q5, R1 Q1–Q4, R2 Q1–Q5, R3 Q1–Q7 and DA Q1–Q5. Several feed items directly:
   - R1 Q1 → REV-14; R1 Q2 → REV-11; R1 Q3 → REV-13.
   - R2 Q1 → REV-03; R2 Q3 → REV-16; R2 Q4 → REV-17.
   - R3 Q1–Q3 → REV-25 and REV-26; R3 Q5 → REV-28; R3 Q7 → REV-19.
   - DA Q1 → REV-36; DA Q2 → REV-37; DA Q4 → REV-28.
   - EIC Q1 → REV-02; EIC Q2 and Q4 → REV-03; EIC Q3 → REV-04 and REV-05; EIC Q5 → REV-08.
4. **Minor Issues bullets not carried as roadmap items.** Respond to each:
   - EIC Minor Issues 1: D denotes the training set, the matrix C_u − C_av and the operator D_L.
   - EIC Minor Issues 2: artifact names (an internal "paperA" prefix, date stamps, a server shell script, and a "table9" folder that holds Table 10).
   - EIC Minor Issues 3: substituted glyphs in the Figure 1 and 2 labels (possible Type 3 fonts).
   - R2 Minor Issues 4: name the regime of each cited convergence theorem in §2.
   - R3 Minor Issues 1: the wording "The consequence for sensitive data is negative".
   - R3 Minor Issues 3: move the App. A.2 "not an attack or a defence" sentence into the main text.
   - R3 Minor Issues 4: exclude held-out images with near-duplicates in a draw from the copy-threshold null.

   These bullets are already folded into roadmap items: EIC Minor Issues 4 (REV-01), R2 Minor Issues 1–3 (REV-29, REV-23, REV-24) and R3 Minor Issues 2 (REV-20).
5. **Change markup.** Mark every change in the revised manuscript, with colour or tracked changes.
6. **Cross-reference table.** Map each response to its new page and line numbers in the revised copy, whose main text must end on page 8 (REV-01).

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- **Recommendation**: Major Revision, a preliminary signal. **Confidence**: 4 (venue fit, presentation, framing and submission readiness; no proof or precedence verdict).
- **Scores**: D5 block; D6 warn.
- **Key point**: the work fits a machine-learning main track, its contributions map onto numbered results and its takeaway is accurate. However, the main text runs ten lines onto page 9, and the positive case for the named audiences is made mostly outside the eight pages.

### Reviewer 1 (Methodology) Summary
- **Recommendation**: Minor Revision, for the methodology seat only. **Confidence**: 4 (the proofs of the main results were checked and the numbers recomputed; the released code was not run).
- **Scores**: D1 warn; D3 warn.
- **Key point**: no proof the main results depend on contains an invalid step, and the status of the evidence is labelled with care. The remaining issues are minor:
  - the abstract's scope;
  - one "only" contradicted by a seed;
  - Table 2's reporting;
  - two rebuilt scripts;
  - two unsettled cases: the Table 7 threshold and the uniqueness of the ξ = 0 profile.

  Of the arithmetic receipts AR1–AR8, five are consistent and three are not computable because the rounding rule is not stated; none mismatched.

### Reviewer 2 (Domain) Summary
- **Recommendation**: Major Revision. **Confidence**: 4 (the 2026 preprints were judged from the manuscript's account of them).
- **Scores**: D2 warn.
- **Key point**: precedence is credited correctly, and the new results survive attribution. The bridge to practice is narrow:
  - The shared-label regime has only a local result, in the appendix.
  - Stochastic samplers are not scoped.
  - The negative-prompt example uses atypical coefficients.
  - The modern Hopfield and negative-prompting literatures are missing.

### Reviewer 3 (Perspective) Summary
- **Recommendation**: not stated; the card leaves the editorial decision to the synthesizer. **Confidence**: 4 for the replication-measurement, threat-model and data-holder points; none given on the theorems.
- **Scores**: D4 warn.
- **Key point**: the privacy framing is well hedged and reads as neither a guarantee nor an attack recipe. However, the CIFAR-10 copy and blend measurements do not answer the leakage questions attached to them, and several cross-field implications lack substantiation or qualification: the threat model, the data-holder use and duplicates.

### Devil's Advocate Summary
- **Recommendation**: N/A, findings only.
- **Scores**: D3 warn.
- **Key challenge**: there is no CRITICAL challenge. The MAJOR challenge is that the paper is a correct and candid taxonomy of a singular limit, whose boundary has no demonstrated purchase on what any sampler returns (M1–M4). The wording parts of M2 and M3 are upheld, along with the data-holder part of M1 and all of M4. The theory-use part of M1 is not upheld.

---

## Synthesis Record

### Inputs and checks

- **Contract** (`contract.json`):
  - `reviewer/reviewer_full/v2`, mode `reviewer_full`, panel_size 5, baseline v3.20.0, generated 2026-12-08T02:56:03Z.
  - Six dimensions and six failure conditions. Every expression is in the §9 vocabulary: F1 is pattern 6, F2 and F4 are pattern 1, F3 is pattern 2, F5 is pattern 7 and F0 is pattern 9.
- **Files read**:
  - the five Phase 2 cards and the five Phase 1 commitments;
  - the four reviewer configuration cards;
  - `field_analysis.md` and `metadata.json`;
  - `manuscript.txt` (targeted passages);
  - `panel_provenance.json`, `provenance_carrier.json` and `provenance_input.json`.

  No other file in the panel folder, the repository or the git history was opened.
- **Dispatcher checks** (reported to me, not re-run):
  - `check_phase_conformance.py` passed both phases for all five seats.
  - `check_panel_synthesis.py --layer1-only` passed over the five reports.
  - All five reports are usable for panel_size 5, so the panel did not shrink.
  - Provenance `validate` and `validate-carrier` both passed, and the carrier status is `valid`.
- **My checks on the cards**:
  - All five Phase 1 commitments carry `criteria_binding_unavailable`.
  - All seven warn and block triggers are verbatim substrings of the seat's own Phase 1 trigger of the same kind.
  - No card has a scoring-plan dissent, and no eligible seat abstains.
  - No fatal block was declared. The only block (D5) is on a non-mandatory dimension and carries no block class.
  - Ineligible dimensions are a structural `not_assessed` in every card.
  - The DA's CRITICAL table is empty; its MAJOR table holds M1–M4.
- **My checks on the provenance**: the SHA-256 of the artifact's raw bytes equals the carrier's `artifact_sha256`. The carrier's axes, scope and two embedded digests equal the artifact's. `contract_sha256` is rendered from the artifact and was not re-derived; the skill's script computes it, and the dispatcher's `validate` PASS covers it.
- **R1's arithmetic receipts**: AR1–AR8. Five are `consistent`, and three are `not_computable` (`rounding_rule_ambiguous`). No receipt mismatched, so no weakness is linked to a receipt.
- **Manuscript points checked** (review line numbers):
  - the page break between 439 and 440 (EIC W1);
  - the abstract's scope sentences, 018–020 and 036–044;
  - "only reweight" in the Conclusion (441–442) and the Impact Statement (466–470), against §8 (420–423) and App. A.1 (790);
  - App. A.1's "we do not test where it comes from" (792);
  - Table 2's row (389), against App. F.2 (1262, 4309, 4311);
  - Table 7's last row (1143–1146);
  - Table 2's exact column, against the Table 17 caption (4565–4569) and 4029–4032;
  - §7 (410–416), against the App. F.1 copy share (3822);
  - Proposition 5.5(a) (p. 7);
  - the absence in EIC W5 (the only GPU mention is an out-of-memory note).
- **Not run**:
  - the Step 4b cross-model decision check, because `ARS_CROSS_MODEL` is unset. No handoff envelope was emitted.
  - `ARS_MODEL_TIERING` is unset.
  - `check_panel_synthesis.py` was not run by me.
- **Not emitted**:
  - The closed `revision-roadmap/1.0` JSON core. The schema requires `base_draft_sha256`, `block_manifest_sha256` and `proposed_targets` block ids; no bound block manifest exists, and no hash or block id was invented. The reviewer-owned fields are carried in Markdown instead: source order, `sub_claim_id`, transported severity, anchor, confidence, `obligation_class`, `cost_scope` and consequence.
  - The schema's `consensus_level` enum has no value for a corroborated finding with two seats, so the Markdown uses the agent file's labels.
  - No Schema 6 JSON package was emitted; this run writes one Markdown file.
- **Card completeness**: R3's card states no overall recommendation, and none is inferred.

### Step 1 — Role-scoped scoring matrix

| Dimension | Priority | Eligible roles | Assessed eligible seats (quoted trigger kind) | n | Excluded as ineligible (structural `not_assessed`) | Verdict |
|---|---|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | R1 warn (warn: "secondary experiments have incomplete statistical reporting or reproducibility details") | 1 | EIC, R2, R3, DA | warn |
| D2 domain_accuracy | mandatory | domain | R2 warn (warn: "the idealised-to-practice correspondence is asserted without saying where it breaks") | 1 | EIC, R1, R3, DA | warn |
| D3 argumentative_coherence | mandatory | da, methodology | R1 warn (warn: "scope qualifications stated in the body are dropped from the abstract, introduction or conclusion without changing the thesis"); DA warn (warn: "a central claim that is right in substance but worded more broadly or more confidently than its support") | 2 | EIC, R2, R3 | warn |
| D4 cross_disciplinary_relevance | high | perspective | R3 warn (warn: "a replication measurement uses a threshold, calibration or interval that does not answer the question the text attaches to it") | 1 | EIC, R1, R2, DA | warn |
| D5 writing_and_structure | normal | eic | EIC block (block: "the main text runs past the eight-page limit"; no block class on a non-mandatory dimension) | 1 | R1, R2, R3, DA | block |
| D6 venue_fit_and_contribution | mandatory | eic | EIC warn (warn: "the significance case survives the manuscript's qualifiers but is made mainly in the appendix or closing discussion rather than in the opening framing") | 1 | R1, R2, R3, DA | warn |

There are no eligible abstentions and no fatal declarations. Every dimension has at least one assessed eligible seat, so no dimension is unassessed.

### Step 2 — Failure conditions

| Condition | Severity | Quantifier | Expression (§9 pattern) | Evaluation | Fired | Action |
|---|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block (6) | D1, D2, D3 and D6 have no block, so none is fatal | false | reject |
| F2 | 90 | any | any mandatory dimension scores 'block' (1) | D1 warn; D2 warn; D3 warn and warn; D6 warn. No mandatory dimension is at block | false | major_revision |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse (2) | D1: n = 1, owner R1 at warn, so true. D2: n = 1, owner R2 at warn, so true. D3: n = 2, both seats needed, R1 and DA at warn, so true. D6: n = 1, owner EIC at warn, so true. Four dimensions true, and four ≥ 2 | true | major_revision |
| F4 | 60 | any | any high-priority dimension scores 'block' (1) | D4: n = 1, R3 at warn, so false | false | major_revision |
| F5 | 40 | any | any dimension scores 'warn' or worse (7) | All six dimensions have an assessed seat at warn or block | true | minor_revision |
| F0 | 10 | all | every dimension scores 'pass' (9) | No dimension passes; D1 is at warn, for example | false | accept |

### Step 3 — Precedence and decision

Two conditions fired: F3 (severity 70) and F5 (severity 40). The highest severity is F3, with no tie, so its action applies: major_revision.

```
dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=block, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

The DA's CRITICAL table holds no IDs, so the adjudication list is empty and no per-item rejection lines are written. The decision is not accept, so the accept-escalation marker does not apply. The mechanical action was not softened, and no aggregation rule beyond the quantifiers and severities was used.

### Step 1b — Sub-claim inventory and dispositions

Positions are listed for raised, corroborated and disputed only; a seat not listed for a sub-claim is silent. DA rows appear for traceability but sit outside the four-seat count.

Fallback and source notes:
- `[CONFIDENCE-SOURCE: report-level]` marks a position taken from a part of the card that is not a weakness entry and so carries no per-finding confidence.
- Severity is never re-derived. Positions outside a weakness entry carry none.
- The DA's minor items take their band from the DA's "Minor issues" heading.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | EIC W1, main body on a ninth page | EIC | raised | W1 · text: p. 9, Conclusion, review lines 440–449: "fields with a subtracted one, intermediate at a two-atom tie." | critical | 5 |
| SC-2 | EIC W2, case for main-track readers outside the eight pages | EIC | raised | W2: "Theorem B.7 ... appendix-only and local"; repair 1 · text: p. 2, Section 1, review lines 086–089: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels" | major | 4 |
| SC-2 | R2 W1, narrow regime; the practice regime has a local result only | R2 | raised | W1 remedy (i) · text: §1, lines 091–094, "with shared labels the hard conjunction of two classes gives a tie of one example from each positive probability for every w ≥ 0"; §1, lines 146–148, "which has no direct analogue for class or text conditioning" | major | 4 |
| SC-2 | DA M4 | DA | concurs (outside the count) | M4: "put the picture for h = 0 and shared labels beside the sign rule" · text: §1 "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels"; §7 "not a realistic label-noise setting" | major | 4 |
| SC-3 | EIC W2 | EIC | raised | W2 qualifier (B has "no direct analogue for class or text conditioning") and repair 3; Questions 2 and 4 · anchor as for EIC in SC-2 | major | 4 |
| SC-3 | R2 W1 | R2 | raised | W1 (ii): "the main text does not show that these pipelines use label averaging, guidance or conjunction across records, nor what B would be for them" · anchor as for R2 in SC-2 | major | 4 |
| SC-3 | R3 Detailed Comments | R3 | corroborated | Practical Impact: "The blend thresholds depend on B, which the paper does not estimate for deployed systems" | none (not a weakness entry) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-3 | DA M4 | DA | concurs (outside the count) | M4: "it never shows a practised composition or negative-prompt sampler in the positive-prior regime" | major | 4 |
| SC-4 | EIC W2 | EIC | raised | W2: practice list in App. A.1; repair 2 · anchor as for EIC in SC-2 | major | 4 |
| SC-5 | EIC W2 | EIC | raised | W2: "not why the exact-field answer should change what ... a data holder does next" · anchor as for EIC in SC-2 | major | 4 |
| SC-5 | R3 W4, data-holder audience without a decision | R3 | raised | W4, first part · text: Section 1, "a data holder who wants an idealised, memorising-limit reference" | minor | 4 |
| SC-5 | DA M1 | DA | concurs (outside the count) | M1, data-holder use · table: Table 2, velocity column (0.000 ± 0.000 at the two-atom midpoint and triangle centre; at most 3/2048 at the edge midpoints) | major | 4 |
| SC-6 | EIC W3, abstract not parseable alone | EIC | raised | W3 · text: Abstract, review lines 033–036: "the signs of the eigenvalues of a signed posterior covariance decide whether a hyperbolic profile attracts an open set of sources" | minor | 4 |
| SC-6 | DA item 5 | DA | concurs (outside the count) | item 5 · text: Abstract "for two examples it sends positive probability to their midpoint exactly above" | minor (DA heading) | 4 |
| SC-7 | EIC W4, pointers to appendix-only items | EIC | raised | W4 · text: p. 5, Section 5.1, review line 238: "Strict positivity of the priors is essential. By Fact 4.1(b)(i)" | minor | 4 |
| SC-8 | EIC W5, reproducibility statement | EIC | raised | W5 · absence: Reproducibility statement (App. A, p. 14) and Artifacts paragraph (App. F.2, p. 86) — expected hardware, compute budget and software versions for the exact-field integrations and the trained networks; checked main text, Reproducibility statement, App. F.1, App. F.2 with its Artifacts paragraph, and a search of all 86 pages for GPU, CPU, hours, CUDA and Python | minor | 4 |
| SC-9 | R1 W1, coefficient scope in the abstract | R1 | raised | W1 · text: Abstract, review lines 025–026, "Leaving the training set needs a signed combination of three or more fields"; Section 8, review line 420, "change sign or depend on the state are not covered" | minor | 4 |
| SC-9 | DA item 6, first part | DA | concurs (outside the count) | item 6 · text: Abstract "Leaving the training set needs a signed combination of three or more fields" | minor (DA heading) | 4 |
| SC-10 | R1 W2, "only with a tie-centred input" | R1 | raised | W2 · text: Section 1, review lines 138–139, "networks reach it only with an input centred at a known tie" | minor | 4 |
| SC-11 | R1 W3, Table 2 reporting | R1 | raised | W3 · table: Table 2, two atoms B = 1 midpoint 2wc row, data and velocity-oracle columns (mean ± population s.d. over five seeds) | minor | 4 |
| SC-12 | R1 W4, rebuilt scripts | R1 | raised | W4 · text: Appendix F.1, review line 3806, "The analysis script of the original pass was not kept" | minor | 3 |
| SC-13 | R1 W5, Table 7 threshold | R1 | raised | W5 · table: Table 7, last row (conjunction of N conditions on the regular simplex, at an edge midpoint) | minor | 3 |
| SC-14 | R1 W6, ξ = 0 profile only | R1 | raised | W6 · text: Table 15 caption, review line 4240, "The class of the profile and tr Γ are computed from Γ(0)." | minor | 3 |
| SC-14 | DA item 2 | DA | concurs (outside the count) | item 2 · text: §1 "Outside the two-atom and symmetric configurations its matrix threshold is sufficient, not exact" | minor (DA heading) | 3 |
| SC-15 | R2 W1 | R2 | raised | W1: "the framing overstates their reach for guidance and composition as practised" · anchor as for R2 in SC-2 | major | 4 |
| SC-15 | EIC S1; Structural Coherence | EIC | disputed (existence) | S1: "no reader leaves with an inflated claim"; Structural Coherence: "I found no over-promising"; the criterion row "title, abstract and contributions match what is proved", rated MEETS | none (strength) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-15 | R3 S3 | R3 | disputed (existence) | S3: "Deployment readers can therefore tell which systems the theorems speak to" | none (strength) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-15 | DA M4 | DA | concurs with R2 (outside the count) | M4 | major | 4 |
| SC-16 | R2 W2, stochastic samplers | R2 | raised | W2 · absence: §8 Limitations — expected a statement that the blend results are proved for the deterministic flow only and that stochastic samplers are not covered; checked Abstract, §1, §2, §7, §8, §9, Impact Statement, App. A.2, App. C.1 | minor | 3 |
| SC-17 | R2 W3, negative-prompt coefficients | R2 | raised | W3 · text: §5.4, "a milder negative prompt that also favours a subtracts an intermediate field too, and sends 0.316 to the midpoint"; App. F.2, "coefficients 0.91 and −4, unconditional coefficient 4.09" (in the review copy, the first quoted sentence is in §5.5) | minor | 4 |
| SC-18 | R2 W4, guidance concentration claim | R2 | raised | W4 · text: Impact Statement, lines 483–484, "Under the exact field, stronger guidance concentrates the endpoint law on fewer records" | minor | 4 |
| SC-18 | DA second ignored alternative explanation | DA | concurs (outside the count) | "this consistency does not select the exact-field mechanism" | none (DA prose) | none given |
| SC-19 | R2 W5, first part: mitigation attribution | R2 | raised | W5 · text: Impact Statement, lines 473–474, "These knobs do reduce copying in trained models (Somepalli et al., 2023a)" | minor | 4 |
| SC-19 | R3 W7 | R3 | raised | W7 · text: Impact Statement, "These knobs do reduce copying in trained models (Somepalli et al., 2023a)" | minor | 3 |
| SC-19 | DA item 4 | DA | concurs (outside the count) | item 4 · text: Impact Statement "These knobs do reduce copying in trained models" | minor (DA heading) | 3 |
| SC-20 | R2 W5, second part: which notion of copying | R2 | raised | W5: "say for each which notion of copying the cited work measures" · anchor as for R2 in SC-19 | minor | 4 |
| SC-20 | R3 W5, first part; Minor Issues 2 | R3 | raised | W5 · text: Impact Statement, "are combinations of training records" and "Fixed-step sampling is not a mitigation" | minor | 4 |
| SC-21 | R2 W6, modern Hopfield networks | R2 | raised | W6 · text: App. A.2, "Dense associative memories provide a modern energy-based extension of this perspective (Krotov & Hopfield, 2016)" | minor | 4 |
| SC-22 | R2 W7, negative-prompting and guided-flow literature | R2 | raised | W7 · absence: §2 and App. Table 7 — expected a source for the negative-prompt recipes analysed and citations of the negative-prompting and guided-flow literature; checked §1, §2, §5.2, §5.4, Table 1, App. A.2, App. Table 7, App. F.2, References | minor | 4 |
| SC-23 | R2 W8, "blend-like" | R2 | raised | W8, with Minor Issues 2–3 · text: §1, lines 139–141, "trained label-noise networks produce blend-like outputs that the exact field excludes" | minor | 4 |
| SC-23 | R3 W3, first part | R3 | raised | W3: "The introduction turns this into trained label-noise networks producing blend-like outputs" · text: Section 7, "they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images" | minor | 4 |
| SC-23 | DA item 1 | DA | concurs (outside the count) | item 1 · text: §1 "trained label-noise networks produce blend-like outputs" | minor (DA heading) | 4 |
| SC-24 | R2 W9, "negative guidance" | R2 | raised | W9 · text: Impact Statement, lines 466–468, "label averaging, negative guidance and bounded nonnegative guidance schedules of bounded variation give no guarantee against replication" | minor | 4 |
| SC-25 | R3 W1, inpainting copy test: whole-image scoring | R3 | raised | W1 · text: Appendix F.1, "the label of an image is its top half (k = 1536)" and "count a sample as a feature-space copy when its cosine similarity to a training image exceeds 0.5" | minor | 4 |
| SC-26 | R3 W1, three events merged; nearest record | R3 | raised | W1 · anchor as for SC-25 | minor | 4 |
| SC-27 | R3 W1, no member versus non-member comparison | R3 | raised | W1 · anchor as for SC-25 | minor | 4 |
| SC-28 | R3 W2, no non-member null for the blend share | R3 | raised | W2 · text: Appendix F.1 (A copy-detection check), "against at most 0.001 for on-support ones" and "about one in six looks more like a blend of two" | minor | 4 |
| SC-29 | R3 W2, intervals over clustered samples | R3 | raised | W2, the interval point · anchor as for SC-28 | minor | 3 (the card: "3 on the interval point") |
| SC-30 | R3 W3, second part: qualifications omitted from the main text | R3 | raised | W3 · text: Section 7, "they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images" | minor | 4 |
| SC-31 | R3 W4, second part: use of the ranking | R3 | raised | W4 · text: Section 1, "a data holder who wants an idealised, memorising-limit reference" | minor | 4 |
| SC-31 | DA M1 | DA | concurs (outside the count) | M1, data-holder use · anchor as for DA in SC-5 | major | 4 |
| SC-32 | R3 W5, second part: fixed-step sampling | R3 | raised | W5 · text: Impact Statement, "are combinations of training records" and "Fixed-step sampling is not a mitigation" | minor | 4 |
| SC-32 | R2 Minor Issues 1 | R2 | corroborated | "would read more accurately as not a reliable mitigation" | none (Minor Issues bullet) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-32 | DA item 7 | DA | concurs (outside the count) | item 7 · text: §1 "Fixed-step samplers are no mitigation" | minor (DA heading) | 3 |
| SC-33 | R3 W6, ratio criterion | R3 | raised | W6 · text: Section 1, "An exact midpoint is by construction never flagged by the ratio criterion of (ℓ2, δ)-extraction" | minor | 3 |
| SC-34 | R3 W8, duplicates | R3 | raised | W8 · text: Section 5, "atoms at one location can be merged by adding their weights" | minor | 4 |
| SC-35 | DA item 3, Table 2 exact column | DA | raised (DA finding) | item 3 · table: Table 2, triangle edge-midpoint rows, exact column | minor (DA heading) | 4 |
| SC-36 | DA item 6, second part: "some subtracted field" | DA | raised (DA finding) | item 6 · text: Abstract "Leaving the training set needs a signed combination of three or more fields" | minor (DA heading) | 4 |
| SC-37 | DA item 8, the C.12 step | DA | raised (DA finding) | item 8 · text: §5.5 "in any training set and dimension, the midpoint has positive probability" | minor (DA heading) | 3 |
| SC-38 | DA M1, theory use of the reference | DA | raised (DA finding) | M1 · table: Table 2, velocity column (0.000 ± 0.000 at the two-atom midpoint and triangle centre; at most 3/2048 at the edge midpoints) | major | 4 |
| SC-38 | EIC Significance | EIC | disputed (DA finding; outside the count) | "For memorisation theorists the significance holds" | none (Detailed Comments) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-38 | R2 Theoretical Framework | R2 | disputed (DA finding; outside the count) | "The exact field as regression target is the right object for an idealised memorising-limit reference" | none (Detailed Comments) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-39 | DA M2, wording drops the limit | DA | raised (DA finding) | M2 · text: §8 "mass neither uniformly in h nor for learned fields"; see also Fig. 10(b) | major | 4 (for the gap) |
| SC-40 | DA M2, finite-cutoff mass | DA | raised (DA finding) | M2 · anchor as for SC-39 | major | 3 (for the scaling estimate) |
| SC-41 | DA M3, scope of the attribution | DA | raised (DA finding) | M3 · text: §1 "from the fit and may shrink as the fit improves"; App. A.1 "we do not test where it comes from" | major | 4 |
| SC-41 | R2 Academic Argument Quality | R2 | disputed (DA finding; outside the count) | The inference "is valid for replication of some record" | none (Detailed Comments) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-42 | DA M3, "may shrink as the fit improves" | DA | raised (DA finding) | M3 · anchor as for SC-41 | major | 4 |
| SC-41, SC-42 | EIC Significance | EIC | disputed (DA finding; outside the count) | "the one actionable inference is in Section 1" | none (Detailed Comments) | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-41, SC-42 | R3 Practical Impact | R3 | disputed (DA finding; outside the count) | "The introduction already states the most useful practical inference" | none (Detailed Comments) | 4 [CONFIDENCE-SOURCE: report-level] |

| sub_claim_id | Agree | Conflict | Silent | Disposition | Roadmap item | Obligation |
|---|---|---|---|---|---|---|
| SC-1 | EIC | none | R1, R2, R3 | single-reviewer finding (1/4) | REV-01 | must_fix |
| SC-2 | EIC, R2 | none | R1, R3 | corroborated finding (2/4) | REV-02 | must_fix |
| SC-3 | EIC, R2, R3 | none | R1 | [CONSENSUS-3] | REV-03 | must_fix |
| SC-4 | EIC | none | R1, R2, R3 | single-reviewer finding (1/4) | REV-04 | must_fix |
| SC-5 | EIC, R3 | none | R1, R2 | corroborated finding (2/4); severities differ by parent bundle, not a dispute | REV-05 | must_fix |
| SC-6 | EIC | none | R1, R2, R3 | single-reviewer finding (1/4) | REV-06 | should_fix |
| SC-7 | EIC | none | R1, R2, R3 | single-reviewer finding (1/4) | REV-07 | should_fix |
| SC-8 | EIC | none | R1, R2, R3 | single-reviewer finding (1/4) | REV-08 | should_fix |
| SC-9 | R1 | none | EIC, R2, R3 | single-reviewer finding (1/4) | REV-09 | must_fix |
| SC-10 | R1 | none | EIC, R2, R3 | single-reviewer finding (1/4); R2 S5 noted, does not address the seat's evidence | REV-10 | must_fix |
| SC-11 | R1 | none | EIC, R2, R3 | single-reviewer finding (1/4) | REV-11 | must_fix |
| SC-12 | R1 | none | EIC, R2, R3 | single-reviewer finding (1/4) | REV-12 | must_fix |
| SC-13 | R1 | none | EIC, R2, R3 | single-reviewer finding (1/4) | REV-13 | must_fix |
| SC-14 | R1 | none | EIC, R2, R3 | single-reviewer finding (1/4) | REV-14 | must_fix |
| SC-15 | R2 | EIC, R3 | R1 | [SPLIT]: not upheld as a wording defect; substance routed to REV-02 and REV-03 | REV-15 | consider |
| SC-16 | R2 | none | EIC, R1, R3 | single-reviewer finding (1/4) | REV-16 | must_fix |
| SC-17 | R2 | none | EIC, R1, R3 | single-reviewer finding (1/4) | REV-17 | must_fix |
| SC-18 | R2 | none | EIC, R1, R3 | single-reviewer finding (1/4) | REV-18 | should_fix |
| SC-19 | R2, R3 | none | EIC, R1 | corroborated finding (2/4) | REV-19 | should_fix |
| SC-20 | R2, R3 | none | EIC, R1 | corroborated finding (2/4) | REV-20 | should_fix |
| SC-21 | R2 | none | EIC, R1, R3 | single-reviewer finding (1/4) | REV-21 | consider |
| SC-22 | R2 | none | EIC, R1, R3 | single-reviewer finding (1/4) | REV-22 | consider |
| SC-23 | R2, R3 | none | EIC, R1 | corroborated finding (2/4) | REV-23 | should_fix |
| SC-24 | R2 | none | EIC, R1, R3 | single-reviewer finding (1/4) | REV-24 | consider |
| SC-25 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-25 | should_fix |
| SC-26 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-25 | should_fix |
| SC-27 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-25 | should_fix |
| SC-28 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-26 | should_fix |
| SC-29 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-26 | should_fix |
| SC-30 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-27 | should_fix |
| SC-31 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-28 | should_fix |
| SC-32 | R3, R2 | none | EIC, R1 | corroborated finding (2/4) | REV-29 | should_fix |
| SC-33 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-30 | should_fix |
| SC-34 | R3 | none | EIC, R1, R2 | single-reviewer finding (1/4) | REV-31 | should_fix |
| SC-35 | DA | n/a | n/a | DA finding: validated (Table 17 caption; review lines 4029–4032) | REV-32 | should_fix |
| SC-36 | DA | n/a | n/a | DA finding: validated (Proposition 5.5(a)) | REV-33 | consider |
| SC-37 | DA | n/a | n/a | DA finding: validated in part (the critical case w = wc only) | REV-34 | should_fix |
| SC-38 | DA | EIC, R2 contrary | n/a | DA finding: not upheld (D6 and domain competence; the claim concerns the target) | none; the author acknowledges it | n/a |
| SC-39 | DA | n/a | n/a | DA finding: validated (§9, review lines 441–442; Impact Statement, 466–470; §8, 420–423) | REV-35 | must_fix |
| SC-40 | DA | n/a | n/a | DA finding: unresolved (the estimate was not run; no seat verified or contested it) | REV-36 | must_fix |
| SC-41 | DA | EIC, R2, R3 endorse the clause | n/a | DA finding: validated in part (the limit scope of the attribution) | REV-37 | must_fix |
| SC-42 | DA | EIC, R3 restate the clause | n/a | DA finding: validated (App. A.1, review line 792; §6) | REV-37 | must_fix |

**Step 1c (surface-form parity).** I applied the check to the three arbitrated positions (SC-15, DA M1 and DA M3) and to the two technical estimates that bear on findings (R2 W2's reverse-SDE scaling and DA M2's 2Φ(Bε) − 1).

- Rewriting each side in the opposite style leaves every assessment unchanged, because each rests on the manuscript text, not on how precise or informal the wording is. The texts relied on are the abstract (review lines 018–044), §6, §8 (lines 420–423) and App. A.1 (lines 790–792).
- Neither technical estimate is credited as corroboration:
  - SC-16 rests on the verified absence in §8;
  - SC-40 is recorded as unresolved.
- No sub-claim was unevaluable.

### Quality gates

- [x] All five reports were read in full and cited: the four card-backed scoring reports plus the fixed Devil's Advocate.
- [x] Consensus and disagreement are identified and labelled: one [CONSENSUS-3], six corroborated findings, one [SPLIT], 26 single-reviewer findings, and eight DA-only sub-claims adjudicated separately.
- [x] Every disagreement has an arbitration result and a rationale: Disagreements 1–4, plus the tensions recorded as not being disagreements.
- [x] The decision is consistent with the reviews and the contract: Major Revision, by contract arithmetic. Two seats recommended Major Revision, one Minor Revision and one gave no recommendation; no seat was counted as a vote.
- [x] Every roadmap item traces to specific reviewer comments (the Source column and Step 1b). The 42 sub-claims yield 37 items: 16 `must_fix` (R1–R16), 16 `should_fix` and 5 `consider` (S1–S21). SC-25 to SC-27, SC-28 and SC-29, and SC-41 and SC-42 each merge into one item, and SC-38 (not upheld) has none.
- [x] Severity and confidence are transported, never re-derived. Fallbacks are marked `[CONFIDENCE-SOURCE: report-level]`. No severity fallback was needed, and the band of the DA minor items comes from its "Minor issues" heading.
- [x] There are no self-fabricated issues: every sub-claim decomposes a claim a seat made.
- [x] Compatibility with revision mode is only partial: the Markdown carries every reviewer-owned roadmap field, but the closed `revision-roadmap/1.0` JSON core is not emitted because no block manifest exists (see Inputs and checks).
- [x] The tone is professional and impartial.
- [x] Sprint-contract gates:
  - binding disclosure verified (5 of 5);
  - role-scoped matrix built, with no ineligible votes and no abstentions;
  - each condition parsed in the closed vocabulary;
  - precedence by severity;
  - the four audit lines written once each;
  - the DA adjudication list exact and empty;
  - no softening of the fired action.
- [x] The provenance block is rendered from the valid carrier and artifact. The six axes are reported separately, the correlated-error disclosure is quoted verbatim, and no independence or same-family aggregate is computed.
- [x] Calibration status is `NOT_CALIBRATED`.
- [x] The cross-model check was not run, and no handoff envelope was emitted.
- [x] The manuscript was treated as data, and no embedded instructions were found in the parts read.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Ramsauer, H. (2021) "Hopfield Networks is All You Need" arXiv:2008.02217 | Found in an index |
| R2 | 2 | Zheng, Q. (2023) "Guided Flows for Generative Modeling and Decision Making" arXiv:2311.13443 | Found in an index |
| R2 | 3 | Ban, Y. (2024) "Understanding the Impact of Negative Prompts: When and How Do They Take Effect?" | Found in an index |
| R2 | 4 | Armandpour, M. (2023) "Re-imagine the Negative Prompt Algorithm: Transform 2D Diffusion into 3D, alleviate Janus problem and Beyond" arXiv:2304.04968 | Found in an index |
| R2 | 5 | Koulischer, F. (2025) "Dynamic Negative Guidance of Diffusion Models" | Found in an index |
| R2 | 6 | Gu, X. et al. (2025) "On Memorization in Diffusion Models" arXiv:2310.02664 | Found in an index |
| R3 | 1 | Balle, B. et al. (2022) "Reconstructing Training Data with Informed Adversaries" arXiv:2201.04845 | Found in an index |
| R3 | 2 | Carlini, N. et al. (2022) "Membership Inference Attacks From First Principles" arXiv:2112.03570 | Found in an index |
| R3 | 3 | Shokri, R. et al. (2017) "Membership Inference Attacks Against Machine Learning Models" arXiv:1610.05820 | Found in an index |
| R3 | 4 | Meehan, C. et al. (2020) "A Non-Parametric Test to Detect Data-Copying in Generative Models" | Found in an index |
| R3 | 5 | Bhattacharjee, R. et al. (2023) "Data-Copying in Generative Models: A Formal Framework" | Found in an index |
| R3 | 6 | Stadler, T. et al. (2022) "Synthetic Data – Anonymisation Groundhog Day" | Title not matched; no DOI or arXiv ID to check |
| R3 | 7 | Kandpal, N. et al. (2022) "Deduplicating Training Data Mitigates Privacy Risks in Language Models" | Found in an index |
| R3 | 8 | Barz, B. et al. (2020) "Do We Train on Test Data? Purging CIFAR of Near-Duplicates" | Found in an index |
| R3 | 9 | Carlini, N. et al. (2023) "Extracting Training Data from Diffusion Models" arXiv:2301.13188 | Found in an index |
| R3 | 10 | Somepalli, G. et al. (2023) "Understanding and Mitigating Copying in Diffusion Models" | Found in an index |
| R3 | 11 | Pizzi, E. et al. (2022) "A Self-Supervised Descriptor for Image Copy Detection" arXiv:2202.10261 | Found in an index |
| R3 | 12 | Yoon, T. et al. (2023) "Diffusion Probabilistic Models Generalize when They Fail to Memorize" | Title not matched; no DOI or arXiv ID to check |
| R3 | 13 | Jain, A. et al. (2025) "Classifier-Free Guidance inside the Attraction Basin May Cause Memorization" doi:10.1109/CVPR52734.2025.01201 arXiv:2411.16738 | Found in an index |
| R3 | 14 | Dockhorn, T. et al. (2023) "Differentially Private Diffusion Models" arXiv:2210.09929 | Found in an index |
| R3 | 15 | Wen, Y. et al. (2024) "Detecting, Explaining, and Mitigating Memorization in Diffusion Models" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 32 of 32 findings from 5 reviewers: it marked 1 as contradicted, and 0 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Devil's Advocate · M1: D3 argumentative\_coherence, bears mainly on D6
  > “trained networks follow the label-noise reference only on a small problem, and reproduce a blend basin reliably only when told where the tie is” (App. A.4 (Numerical evidence), opening paragraph)

The judge also marked Reviewer 2 · W6 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 104: ICML (the initials before its parentheses do not spell it)
- Body, line 521: PLa (the initials before its parentheses do not spell it)
- Body, line 788: ICLR (the initials before its parentheses do not spell it)
- Body, line 1007: CVPR (the initials before its parentheses do not spell it)
- Body, line 6012: ROS2 (the initials before its parentheses do not spell it)
- Body, line 6069: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 112 | Not defined | CIFAR | 30 |
| Body | 190 | Not defined | MLP | 5 |
| Body | 269 | Not defined | RK4 | 18 |
| Body | 282 | Not defined | AND | 3 |
| Body | 310 | Not defined | PN | 41 |
| Body | 474 | Not defined | PLz | 13 |
| Body | 475 | Not defined | PLS | 5 |
| Body | 498 | Not defined | PL | 56 |
| Body | 521 | Not defined | DLM | 2 |
| Body | 640 | Not defined | CFM | 7 |
| Body | 679 | Not defined | SSCD | 2 |
| Body | 733 | Not defined | AI | 2 |
| Body | 745 | Not defined | ETH | 1 |
| Body | 812 | Not defined | MCMC | 2 |
| Body | 876 | Not defined | USENIX | 1 |
| Body | 880 | Not defined | CVF | 3 |
| Body | 880 | Not defined | IEEE | 4 |
| Body | 894 | Not defined | NJ | 1 |
| Body | 913 | Not defined | PDE | 1 |
| Body | 1019 | Not defined | ODE | 9 |
| Body | 1053 | Not defined | CADS | 1 |
| Body | 1487 | Not defined | OR | 1 |
| Body | 2057 | Not defined | DTi | 1 |
| Body | 2547 | Not defined | LSODA | 4 |
| Body | 2727 | Not defined | HT | 3 |
| Body | 2727 | Not defined | ZT | 5 |
| Body | 2835 | Not defined | FM | 1 |
| Body | 2846 | Not defined | SDE | 1 |
| Body | 2887 | Not defined | DKL | 7 |
| Body | 3074 | Not defined | BL | 2 |
| Body | 3160 | Not defined | KL | 2 |
| Body | 3211 | Not defined | CovQ | 1 |
| Body | 3348 | Not defined | RK | 2 |
| Body | 3415 | Not defined | XR | 1 |
| Body | 4167 | Not defined | PLx | 1 |
| Body | 4167 | Not defined | tPLz | 1 |
| Body | 4292 | Not defined | DA | 16 |
| Body | 4296 | Not defined | rDA | 1 |
| Body | 4390 | Not defined | CN | 9 |
| Body | 4510 | Not defined | DQ | 3 |
| Body | 4526 | Not defined | CK | 6 |
| Body | 4548 | Not defined | DE | 1 |
| Body | 4548 | Not defined | DR | 1 |
| Body | 4577 | Not defined | PLaj | 1 |
| Body | 4587 | Not defined | PLM | 2 |
| Body | 4617 | Not defined | BR0 | 5 |
| Body | 4654 | Not defined | DLMw | 1 |
| Body | 4662 | Not defined | wIL | 1 |
| Body | 4678 | Not defined | IL | 8 |
| Body | 4869 | Not defined | DA2 | 1 |
| Body | 4873 | Not defined | CS | 8 |
| Body | 4873 | Not defined | ckCS | 1 |
| Body | 4882 | Not defined | CO | 3 |
| Body | 4895 | Not defined | DF | 4 |
| Body | 4895 | Not defined | NF | 4 |
| Body | 5152 | Not defined | LR | 1 |
| Body | 5339 | Not defined | SiLU | 1 |
| Body | 5347 | Not defined | DDPM | 1 |
| Body | 5589 | Not defined | DOP853 | 1 |
| Body | 5642 | Not defined | LIMIT | 2 |
| Body | 5665 | Not defined | PrN | 1 |
| Body | 5764 | Not defined | RS | 2 |
| Body | 5770 | Not defined | RS2 | 2 |
| Body | 5771 | Not defined | R2S | 1 |
| Body | 5931 | Not defined | LF | 1 |
| Body | 5933 | Not defined | PLF | 1 |
| Body | 6203 | Not defined | e2BRu | 1 |
| Body | 6204 | Not defined | KcRu | 1 |
| Body | 6440 | Not defined | GPU | 1 |
| Body | 6519 | Not defined | README | 1 |
