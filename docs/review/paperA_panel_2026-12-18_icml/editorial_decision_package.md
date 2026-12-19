# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

[Current runtime boundary: do not upgrade this package from a candidate or prose-named profile. `PROFILE_MEASURED` remains unavailable until a closed profile artifact and replay validator bind the exact target fields to the actual completed-panel `execution_topology_sha256`.]

All five seat reports also state `NOT_CALIBRATED` (EIC, R1, R2, R3, DA). No calibration profile is applied anywhere in this package.

- **Cross-model decision check**: not run. `ARS_CROSS_MODEL` is unset, so there is no behavioural change and no handoff envelope.
- **Criteria binding**: explicitly unbound run. All five cards say that no formal venue criteria were bound. Two cards use the literal token `criteria_binding_unavailable` (EIC, "No formal venue criteria were bound for this panel (criteria_binding_unavailable)"; R3, the same token in backticks). The other three say it in prose: R1 ("No criteria binding was available"; "Criteria binding was unavailable"), R2 ("No formal venue criteria were bound for this panel") and DA ("No venue criteria were bound for this panel"). Every card judges against the sprint contract or general standards and claims no conformance with venue criteria. This package therefore makes no criterion-level venue-alignment claim. Binding conformance is not a score, a failure condition, a severity or a verdict.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript, "Which Interventions Keep the Exact Conditional Flow on Its Training Set?", to the ICML 2027 main track. It was reviewed by five role-separated review seats: a Journal-Fit Reviewer, three peer reviewers and a Devil's Advocate. How those seats were executed is reported below. That report is not reduced to a binary claim that the reviewers were independent.

### Manuscript Information

- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Manuscript ID**: none (anonymous submission)
- **Submission Date**: not provided
- **Decision Date**: 2026-12-18
- **Review Round**: Round 1
- **Venue / article type**: ICML 2027 main track; no article type given
- **Criteria binding**: explicitly unbound run (see Calibration Resolution). No criterion-level venue-alignment claim is made.
- **Material reviewed**: the 93-page submission PDF `submit/pdf/A_icml_conf.pdf` (main text, references and appendix). No seat was given supplementary material or an extended version.

### Review Panel Provenance (#540/#740)

- **Typed artifact**: `docs/review/paperA_panel_2026-12-18_icml/work/panel-provenance.json`. The dispatching session reports it as replay-validated. The synthesizer recomputed the SHA-256 of its raw bytes, which matches the value below, and did not rerun the replay.
- **Artifact SHA-256**: `1086729faa0f7bb2b9824b5c36daf4ce1c185e47a3ae12831e9e07cc8164fa30`
- **Schema version**: `review-panel-provenance/1.0`
- **Panel ID**: `paperA-icml2027-panel-2026-12-18-round1`
- **Bound contract**: `reviewer/reviewer_full/v2` (mode `reviewer_full`). The artifact gives the contract SHA-256 as `e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`.
- **Normalized manifest SHA-256**: `242268adaf8d21ccb084d4c4513aae4b3481206fa9942369c892df71212c83c8`
- **Execution topology SHA-256**: `6c3c0df8ef3efbd7af53978c0fb14279e89e15c3ce682e97c9b9cbc778179a0b`
- **Fresh-context scope**: `within_panel_attempt_only`. The artifact does not compare retries or earlier rounds.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | `eic` | `model` | `wf_7b2aa6a5-f12/agent-ac7f700b0561a029b+wf_7b2aa6a5-f12/agent-ac5b79435ec3b6c4b` | `unknown` (artifact: `null`) | `claude` | `anthropic` | `null` |
| R1 | `methodology` | `model` | `wf_7b2aa6a5-f12/agent-a51985f2cb051efe8+wf_7b2aa6a5-f12/agent-af7c21b574af6b60c+wf_1c14da78-9dc/agent-a714343bdb722acd8` | `unknown` (artifact: `null`) | `claude` | `anthropic` | `null` |
| R2 | `domain` | `model` | `wf_7b2aa6a5-f12/agent-a54acd8965d2f9c14+wf_1c14da78-9dc/agent-a65ac659fb2b9a002` | `unknown` (artifact: `null`) | `claude` | `anthropic` | `null` |
| R3 | `perspective` | `model` | `wf_7b2aa6a5-f12/agent-a40eed3c482d43aed+wf_1c14da78-9dc/agent-a589b41f1eeaa16bf` | `unknown` (artifact: `null`) | `claude` | `anthropic` | `null` |
| DA | `da` | `model` | `wf_7b2aa6a5-f12/agent-a30ee137514b84455+wf_7b2aa6a5-f12/agent-a9af16d1c73f50a67` | `unknown` (artifact: `null`) | `claude` | `anthropic` | `null` |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | `true` |
| Within-panel invocation-context separation | `true` |
| Blind to peer outputs | `unknown` |
| Model-family distinct | `false` |
| Provider distinct | `false` |
| Human-reviewer distinct | `false` |

- **Binary independence claim**: not computed (artifact: `independence_claim: not_computed_from_personas`). Persona or role diversity proves only `role_separated`. The panel is not relabelled as independent.
- **Correlated-error disclosure** (required; reason `same_model_family`): "All model-executed review seats used one model family; role separation does not remove correlated-error risk."

**Dispatch notes.** These are disclosures from the dispatching session (`WORK/dispatch_notes.md`), rendered as given. They are not evidence and do not enter the scoring matrix or the roadmap.
- Each seat ran a paper-blind Phase 1 call and then a paper-visible Phase 2 call, each in its own subagent context. Every call used one model (claude-opus-5-5, provider Anthropic).
- An account usage limit stopped the first run (workflow `wf_7b2aa6a5-f12`). By then these calls had finished: all five Phase 1 calls, the Phase 2 calls of the Journal-Fit Reviewer and the Devil's Advocate, and Reviewer 1's numeric-extraction call. The Phase 2 calls of Reviewers 1–3 had been dispatched but had made no tool call and written nothing. After the limit reset, a continuation run (`wf_1c14da78-9dc`) ran only the unfinished calls, with the same prompts. Finished results were reused unchanged, and no seat's Phase 1 or finished Phase 2 was run again.
- Before the continuation, an automatic resume began re-running finished calls. Among them was Reviewer 1's extraction call, which made 11 read-only tool calls. The resume was stopped after about a minute. It wrote no file, and none of its output was used.
- Reviewer 1 also ran a paper-visible numeric-extraction call. `recompute_receipts.py` computed the 44 receipts in Reviewer 1's card from that extraction (40 consistent, 4 not_computable, 0 mismatch), and they were injected into the card. The dispatching session re-ran the computation and got byte-identical receipts.
- Reviewer 1's Phase 2 call received proof-audit notes from 10 non-seat helper agents (scopes H1–H10, Appendices B–F). A refute-verifier checked each helper's result. The helpers raised 57 issues, all minor. The verifiers confirmed 36, partly confirmed 20 and refuted 1.
- Six more non-seat helpers compared the manuscript's citations with the cited works, each checked by a refute-verifier. Their notes P1–P5 went to Reviewer 2's Phase 2 call, and note P6 (privacy, replication and copy detection) went to Reviewer 3's. They raised 49 issues (all minor) and 33 missing-work suggestions. The verifiers confirmed 31, partly confirmed 43, refuted 7 and could not decide 1.
- One refute-verifier cut off by the usage limit had already written its note for scope H4. That file was set aside before the continuation, which wrote a new note.
- The helpers saw no seat output, and no seat received another seat's notes or output.
- Seats could reach the shared work folder through file tools and were told not to open other seats' files. A transcript audit covered all 86 agent contexts, including the cut-off and stopped ones. It found that no seat or helper opened another seat's file. Three Phase 2 calls listed the folder, which showed file names. `peer_outputs_visible` is therefore recorded as unknown.
- Seats and helpers fetched cited works from arXiv by identifier and searched arXiv with generic keywords. The Journal-Fit Reviewer opened the ICML 2027 call for papers and author instructions. No web request used the manuscript's title or text.
- The review covers the 93-page submission PDF: main text, references and appendix. No seat was given supplementary material or an extended version.

---

### Decision

### Major Revision

The decision comes from the three-step mechanical protocol of sprint contract `reviewer/reviewer_full/v2`. The arithmetic is in Part 4, §4.5.

1. **Role-scoped matrix.** Every eligible seat assessed its dimensions, with no abstentions. Each dimension's worst assessed eligible score is `warn`, and no eligible seat declared a fatal block.
2. **Failure conditions.** F3 fires (severity 70; quantifier `majority`): D1, D2, D3 and D6, all mandatory, each score `warn` under the majority rule, and only two are needed. F5 fires (severity 40; quantifier `any`). F1, F2, F4 and F0 do not fire.
3. **Precedence.** F3 has the highest severity of the fired conditions. Its action is a major revision.

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

**Devil's Advocate CRITICAL adjudication.** The Devil's Advocate's CRITICAL table has no rows. The card says: "There is no Critical finding. The one Major finding is a so-what challenge to the significance claims." No C-ID exists, so none is adjudicated, none is rejected, and no rejection rationale is required. The Devil's Advocate's Major finding M1 is not CRITICAL. It is carried as a corroborating position on SC-1, SC-2 and SC-4. Since the decision is not Accept, no `DA-CRITICAL-VS-ACCEPT` marker applies.

**Recommendation spread.** The Journal-Fit Reviewer recommends Major Revision; R1, R2 and R3 recommend Minor Revision. Under the sprint contract the contract arithmetic decides, and the no-contract recommendation matrix cannot override it (editorial_decision_standards.md §0). The major revision is the action of F3: four mandatory dimensions sit at `warn` at once. It does not come from the Journal-Fit Reviewer's recommendation alone, and it is not softened toward the majority of recommendations.

---

### Blocking Issues (0–3, immutable source order)

All 15 Required Revisions must be addressed. The three rows below are the issues most directly behind the mandatory-dimension warns, listed in roadmap source order.

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | The headline blend results hold only for strictly positive priors composed across records, a regime the paper says no deployed pipeline is known to use; the practical significance is therefore unargued (D6) | EIC (W1, major); DA (M1, major) corroborates | text: §1, p. 1 — "we know of no deployed pipeline that then averages, guides or composes such labels across records" | REV-1 |
| R4 | The practical consequences assume that trained samplers follow the exact field near ties, but the only evidence for that holds under oracle conditions (D6) | EIC (W2, major); DA (M1, major) corroborates | table: Table 2, p. 8 — columns "velocity", "data" and "data, oracle" against "exact" | REV-4 |
| R10 | Corollary 5.6(a) is stated for every w ≤ wc, but its proof covers only 0 ≤ w ≤ wc (D1; headline result) | R1 (W5, minor) | text: Corollary 5.6(a) (p. 69) "If w ≤ wc, the initial points with xt → z form a Lebesgue-null set" with Theorem C.14 (p. 69) "Assume the conjunction with 0 ≤ w ≤ wc" | REV-19 |

---

### Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|---|---|---|---|
| Journal-Fit Reviewer (EIC) | Senior Area Chair, ICML 2027 main track; theory of generative models, mathematical analysis of diffusion and flow-based samplers | Major Revision | 4 |
| Reviewer 1 (R1, methodology) | Applied mathematician; nonautonomous ODEs, singular perturbation, blow-up and Lyapunov–Perron constructions, measure-theoretic basin statements | Minor Revision | 4 |
| Reviewer 2 (R2, domain) | Theory and practice of diffusion and flow-matching models; memorisation versus generalisation, classifier-free guidance, compositional generation | Minor Revision | 4 |
| Reviewer 3 (R3, perspective) | Privacy and security of ML; training-data extraction, membership inference, copy detection; working knowledge of differential privacy | Minor Revision | 4 |
| Devil's Advocate (DA) | Fixed adversarial seat | N/A — findings only | N/A — per-finding only |

Confidence is each seat's own disclosure of uncertainty and scope. It weights nothing in this package.

---

### Consensus Analysis

Consensus is counted per sub-claim (SC) over the four non-DA seats (EIC, R1, R2, R3). Silence is not agreement. The full register is in Part 4, §4.2–4.3.

#### Points of Agreement (Consensus)

**[CONSENSUS-4]**: none. No sub-claim was raised or corroborated by all four non-DA seats.

**[CONSENSUS-3]**: none.

**Corroborated findings (2 of 4, no conflict)**. These are not consensus labels.
1. **SC-9: The overlap with Liu & Zuazua (2026) for Theorem 5.2(b) is credited only in the appendix.** EIC W6 ("only App. C.1 on p. 37 says so") and R2 W1 ("The main-text Theorem 5.2(b), the Table 1 cell … carry no credit") agree on the problem and on the remedy: a clause after Theorem 5.2 and a credit in the Table 1 cell. R2 adds that §1 and §2 should qualify "leave open which limits are reached". R1 and R3 are silent.
2. **SC-6: Proposition 5.7 is restated as Proposition C.8 in the appendix.** EIC W4 and R1 (first Minor Issues bullet) both note that this breaks the rule on p. 14. R2 and R3 are silent.

**Single-reviewer findings (1 of 4, no conflict).** These are retained and judged on their own evidence anchors.
- EIC: the motivation of the positive-prior regime (SC-1, major); no global result for shared labels (SC-2, major); narrow transfer evidence for the practical claims (SC-4, major); appendix-pointer density (SC-5); undefined notation (SC-7, SC-8); the Impact Statement carrying technical argument the body lacks (SC-10); four Minor Issues (SC-11 to SC-14). The Devil's Advocate's M1 corroborates SC-1, SC-2 and SC-4. It is recorded but not counted.
- R1: thirteen findings on the agreement of statements, proofs, figures and tables (SC-15 to SC-27, SC-29) and seven Minor Issues (SC-30 to SC-36). R1's W14 and W15 are SPLITs (see below).
- R2: credit, positioning and terminology findings (SC-37 to SC-51) and Minor Issues (SC-52 to SC-61). The Devil's Advocate's Minor C corroborates SC-57.
- R3: privacy and replication framing findings (SC-62 to SC-71) and Minor Issues (SC-72 to SC-77).

**Devil's Advocate findings (outside the consensus count).** M1 (major) corroborates SC-1, SC-2 and SC-4. Minor A, B and D are Devil's Advocate-only findings (SC-78, SC-79, SC-80). Minor C corroborates SC-57. Ignored Alternatives 1–3, Missing Stakeholder Perspectives and the Unexamined Premise are carried as SC-81 to SC-85.

#### Points of Disagreement

**Disagreement 1: does the shared-label regime have any result for three or more fields? (SC-3, SPLIT)**
- **EIC view**: In the deployed regime "the paper has only a local result in the appendix (Theorem B.7) and nothing for three or more fields". The stronger remedy is to "extend it to a global or three-field statement" (W1; Question 3). The Devil's Advocate's M1 repeats the premise ("none for three or more fields"). It is recorded but not counted.
- **R1 view**: "Theorem B.7 is stated for the generalised conjunction (22): K conditions with pairwise disjoint supports plus the unconditional field. That is K + 1 fields for any K, so a local result for three or more fields exists." The sentences in §9 and §1 understate the theorem (W15).
- **Disagreement type**: existence disagreement on a factual premise.
- **Editor's Resolution**: R1's reading is upheld. The sentence "none for three or more fields" (§9, p. 8; §1, p. 2) must be corrected to say there are local results (Theorem B.7) and no global one, or the authors must say how they count fields. EIC's substantive concern survives unchanged as SC-2: there is no global result in the deployed regime.
- **Resolution Rationale**: Evidence first. The manuscript defines (22) as (1 + w) Σ_k λ_k v_{p_k} − w v_{p_u}, a combination of K conditional fields and the unconditional field. Theorem B.7's setting is "(22) with pairwise disjoint supports S_k (as for class labels)", with no restriction on K. Expertise points the same way: this is a question of what a theorem covers, which is R1's remit. EIC disclosed that it did not check proofs, and it relied on the paper's own sentence. Upholding R1 does not reduce SC-2, because R1 agrees there is "no global one".

**Disagreement 2: does one two-step template organise every result of Section 5? (SC-28, SPLIT)**
- **R1 view**: Section 5, the Table 4 caption and App. C.3 present the template as universal, but several results take other routes. Remark B.6 says (S1) "is specific to positive priors". The hard-conditioning Theorems B.5 and B.7 use a convex-potential argument. The h = 0 parts of Theorem 5.2 use a Gibbs inequality. The positive-probability parts construct open basins (W14, minor).
- **EIC view (implicit, strength S4)**: "One two-step template (S1, convergence; S2, null off-support basins) organises every result of Section 5."
- **Disagreement type**: existence disagreement. A strength in one card asserts what a weakness in another denies.
- **Editor's Resolution**: R1's finding is upheld. The sentence should say that the null-set results with positive priors follow one template, and Table 4 should mark which lemma each result uses. EIC's strength survives in narrowed form: the template organises those results and keeps the appendix checkable, which R1 also credits (R1 S1).
- **Resolution Rationale**: Evidence first. The manuscript's Remark B.6 reads: "The template (S1) of Section 5, whose limits lie in C′, is specific to positive priors". Section 5 (p. 4) says "All results of this section follow one two-step template". Expertise also favours R1, since proof structure is the methodology seat's remit and EIC disclosed that it did not check proofs. Neither side disputes that the results themselves hold.

**Disagreement 3: does the abstract carry the limit qualifier "as t → 1 at fixed h"? (SC-80; a Devil's Advocate finding against an EIC strength, outside the consensus count)**
- **DA view (Minor D)**: The abstract says that positive mixtures, schedules and fixed two-field combinations "only reweight the training examples" without "as t → 1 at fixed h". The word "endpoints" implies the limit, but the non-uniformity in h cannot be recovered from the abstract (Table 16: 0.3235 of sources within 0.05 of the midpoint at h = 0.05, ε = 10⁻³).
- **EIC view (S1; Title & Abstract)**: "The abstract, the contribution list, the Limitations and the Conclusion all carry the qualifiers deterministic flow, t → 1 at fixed h and positive priors"; "The abstract … keeps every qualifier."
- **Disagreement type**: existence disagreement on a textual fact.
- **Editor's Resolution**: The Devil's Advocate's reading is upheld on the text. The sentence in the abstract should gain "as t → 1 at fixed h" (should_fix, minor, as the DA rated it). EIC's broader strength, that the claims are scoped as the body proves them, is otherwise unaffected.
- **Resolution Rationale**: Evidence. The manuscript's abstract has "endpoints of the deterministic flow" in its first sentence and does not contain "t → 1" or "fixed h". The Conclusion (p. 8) does: "only reweight the training examples as t → 1 at fixed h". Because the Devil's Advocate is not one of the four counted seats, this is recorded as an arbitration record, not as a SPLIT.

**Recommendation-level spread (no sub-claim conflict).** EIC (Major Revision) and R1–R3 (Minor Revision) differ in overall weight, a perspective and severity difference. No non-DA seat disputes EIC's sub-claims SC-1, SC-2 or SC-4. R2's "Overclaiming: Low for trained models" and R3's S1 judge whether the claims are accurate, which EIC also grants (EIC S1, "None of them claims more than the body proves"). EIC's concern is that significance is thin, not that the paper overclaims. No arbitration is needed: the sub-claims stand as single-reviewer findings with Devil's Advocate corroboration, and the decision follows the contract.

**Noted, compatible readings.** These were checked and found not to conflict.
- SC-16. The Devil's Advocate reads the labelling of the spectral test ("exact only for the central profile of symmetric configurations") as properly cautious. R1 W2 shows that the remark understates what Step 2 proves. Both seats agree that nothing is overstated. R1's correction stands on the proof text (methodology remit).
- SC-71. The Devil's Advocate lists the attribution on p. 2 as a non-defect "for a deterministic sampler". R3 W8 asks that this scope be written into the sentence. The two are compatible, and the qualifier R3 requests is the one the Devil's Advocate assumes.

**Surface-form parity.** Each arbitration above was settled on manuscript text: the definition of (22), Remark B.6 and the abstract. It was not settled on how technical or polished a seat's wording was. Reversing the style of either side would not change these outcomes. No sub-claim was marked unevaluable.

---

### Decision Rationale

The contract arithmetic decides, and it gives Major Revision. Every scored dimension sits at `warn`. No seat found a block-level or fatal defect. Four mandatory dimensions are at `warn` at once, so F3 fires and outranks F5's minor revision.

Each warn has its own anchored basis. D1 (R1): the proofs R1 checked hold, and the certified bounds and one-dimensional tables reproduce to the printed digits (R1 S5, S6; 40 of 44 receipts consistent, none mismatched). Several proofs still leave gaps for the reader to close: Corollary 5.6(a) for w < 0, the local use of Lemma C.3, the boundedness hypothesis in (S1) and the vacuous (S2) condition. D3 (R1 and DA): figures, tables and remarks state correct theorems too broadly or too narrowly (Figure 4, Figure 5(a), the Table 3 glossary row, Table 6, the scope remark on Theorem 5.4(d)). The Devil's Advocate confirms that the central chain holds. D2 (R2): twelve minor credit and precision points, among them the Liu & Zuazua overlap that EIC also flags. D6 (EIC, with DA M1): the delta over the closest work is credible and stated, but significance is thin. The blend results need a regime with no documented use, and transfer to trained samplers rests on oracle-conditioned evidence. D4 and D5 add minor framing and readability issues.

The decision is not stricter than this. No seat scored `block`, and no Devil's Advocate CRITICAL exists. All three peer seats and the Devil's Advocate judge the mathematics sound. Nor is it more lenient. Three seats recommend Minor Revision, but the contract counts dimensions, not recommendations, and the significance gap (SC-1, SC-4) calls for reframing that touches the abstract, §1 and §6. That goes beyond sentence edits.

Two disputes were resolved on the manuscript text in R1's favour (SC-3, SC-28), and one in the Devil's Advocate's favour (SC-80). None of the three changes the arithmetic.

---

### Required Revisions (Must Fix)

> **Ordinal contract (#576/#670):** `R<n>` follows immutable roadmap source order filtered to `obligation_class == must_fix`. It is a transport reference, not a rank. Blocks are exactly R1–R15.
>
> **Obligation rule used in this package.** `must_fix` covers (i) every Major finding, (ii) every finding showing that a formal statement, its proof, or a figure, table or remark summarising it is wrong or incomplete, and (iii) a corroborated credit omission in the main text. Other anchored findings are `should_fix`. Items from a card's Minor Issues list, items a card calls optional, and Devil's Advocate challenges outside its issue list are `consider`. The class is an editorial gate. It is not a work rank, and it does not change transported severity.

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Motivate the positive-prior regime with documented evidence, or reframe the blend results as properties of the regression target (abstract and §1) | SC-1 | major | text: §1, p. 1 — "we know of no deployed pipeline that then averages, guides or composes such labels across records" | 4 — editorial judgement of significance (EIC) | EIC (W1); DA M1 corroborates | must_fix | section: §1 "What the answer changes", Abstract | `warn_basis:D6` → §1 pp. 1–2, Abstract |
| R2 | State the shared-label (deployed-regime) result and its local scope in the main text, and make clear that it has no global result | SC-2 | major | text: §1, p. 1 (as R1), with §9, p. 8 "for shared labels we have only local results" | 4 (EIC) | EIC (W1, stronger option; Q3); DA M1 corroborates | must_fix | section: §5.5 (informal statement of Thm B.7), §1, §9 | `warn_basis:D6` → §5.5, §9 |
| R3 | Correct "none for three or more fields": Theorem B.7 covers (22) for any K | SC-3 | minor (R1 W15) / major (EIC W1); SPLIT, arbitrated | text: Section 9 (p. 8) "for shared labels we have only local results, none for three or more fields" | 4 (R1); 4 (EIC) | R1 (W15) vs EIC (W1), arbitrated | must_fix | sentence: §9 p. 8; §1 p. 2 | `statement_proof_alignment` → §9, §1 |
| R4 | Limit the practical consequences to what a learned field at a finite cutoff is shown or predicted to do, and carry the finite-cutoff qualification into §1 | SC-4 | major | table: Table 2, p. 8 — columns "velocity", "data" and "data, oracle" against "exact" | 4 (EIC); DA 3 | EIC (W2); DA M1 corroborates | must_fix | section: §1 "What the answer changes", §6 | `warn_basis:D6` → §1 p. 2, §6 |
| R5 | Credit Liu & Zuazua (2026, Thm 2.5, Cor 3.7) in the main text for the fixed-w > 0 part of Theorem 5.2(b) | SC-9 | minor | text: Appendix C.1, p. 37 — "the convergence of every trajectory to the labelled atom in Theorem 5.2(b) also follows from their Theorem 2.5 and Corollary 3.7" (EIC); text: §5.2, Theorem 5.2(b), p. 5 (R2) | 4 (EIC); 5 (R2) | EIC (W6), R2 (W1) | must_fix | sentence: §5.2 after Thm 5.2, Table 1 cell, §1, §2, App. A.2 | `attribution_correction` → §5.2, Table 1 |
| R6 | Relabel Figure 4(b, c) and the first caption sentence: a saddle or source makes only that profile's basin null | SC-15 | minor | figure: Figure 4 (p. 23), panels (b) and (c) labelled "null basin: Pr(X1 = z) = 0" | 5 (R1) | R1 (W1) | must_fix | other: Figure 4 labels and caption, p. 23 | `warn_basis:D3` → Figure 4 |
| R7 | Correct the "Scope of Theorem 5.4" remark and Contribution 2: wc is exact for ξ⋆ in every configuration (d) covers, and sufficient for Pr(X1 = z) > 0 | SC-16 | minor | text: Appendix C, Scope of Theorem 5.4 (p. 57) against Step 2 (p. 62) "So Γw (ξ⋆) ≺ 0 on L exactly when w > wc" | 5 (R1) | R1 (W2) | must_fix | sentence: App. C p. 57; Contribution 2, p. 2 | `statement_proof_alignment` → p. 57, p. 2 |
| R8 | Qualify the Table 3 glossary row on negative guidance ("with positive priors"), and record that at h = 0 the flow blends for −1 < w ≤ −1/2 | SC-17 | minor | text: Table 3 (p. 14) "covered by Theorem 5.1" with Appendix B.3 (p. 32) "the priors are not positive; we do not analyse it" | 4 (R1) | R1 (W3) | must_fix | section: Table 3 row; App. B.3; Table 1 hard columns | `warn_basis:D3` → Table 3, App. B.3 |
| R9 | State template step (S1) for bounded m̄ and list its hypotheses in the main text | SC-18 | minor | text: Section 5 template (p. 4) "(S1) Convergence. Under the continuity" with Lemma C.2 (p. 40) "continuous in x and bounded by" | 5 (R1) | R1 (W4) | must_fix | sentence: §5 template, p. 4 | `warn_basis:D1` → §5 p. 4 |
| R10 | Extend the proof of Corollary 5.6(a) to w < 0, or restrict (a) to 0 ≤ w ≤ wc | SC-19 | minor | text: Corollary 5.6(a) (p. 69) "If w ≤ wc, the initial points with xt → z form a Lebesgue-null set" with Theorem C.14 (p. 69) "Assume the conjunction with 0 ≤ w ≤ wc" | 4 (R1) | R1 (W5) | must_fix | section: proof of Cor. 5.6(a), App. C.9 p. 69 | `warn_basis:D1` → App. C.9 |
| R11 | State and prove Lemma C.3 for an arbitrary measurable set of initial points, and cite that form for single profiles | SC-20 | minor | text: Appendix C, remark after Theorem 5.4 (p. 56) "a profile with tr Γ > 0 already has a null basin." with Lemma C.3 (p. 40) "along which every trajectory converges" | 4 (R1) | R1 (W6) | must_fix | section: Lemma C.3 (p. 40); remark p. 56 | `warn_basis:D1` → App. C.3, p. 56 |
| R12 | Remove the self-contradiction at the endpoints of Is in Proposition C.8(b) | SC-21 | minor | text: Proposition C.8(b) (p. 65) "it has one profile, with F′ > 0, and Pr(X1 = z) = 0" followed by "At the two endpoints of Is a profile is degenerate" | 5 (R1) | R1 (W7) | must_fix | sentence: Prop. C.8(b), p. 65 | `statement_proof_alignment` → p. 65 |
| R13 | Correct the stated reason in the Table 6 row for the positive/negative-prompt recipe on an unconditional base | SC-22 | minor | table: Table 6 (p. 24), row "Positive prompt for a, negative prompt for b, unconditional base", entry "subtracted field is the extreme one" | 5 (R1) | R1 (W8) | must_fix | sentence: Table 6 cell, p. 24 | `warn_basis:D3` → Table 6 |
| R14 | Restrict the Figure 5(a) guidance row to bounded nonnegative schedules of bounded variation | SC-23 | minor | figure: Figure 5(a) (p. 25), guidance row "fixed or scheduled" with entry "0 (Thm 5.2(a), (c))" | 5 (R1) | R1 (W9) | must_fix | sentence: Figure 5(a) row label, p. 25 | `warn_basis:D3` → Figure 5(a) |
| R15 | Correct the sufficient condition for (S2): Θ ≥ c > 0 on a subset of measure ≥ δ > 0 of each late unit interval | SC-27 | minor | text: Appendix A.3 (p. 21) "or if Θ ≥ 0 and Θ is bounded below on a subset of each late unit interval of τ whose" | 5 (R1) | R1 (W13) | must_fix | sentence: App. A.3, p. 21 | `warn_basis:D1` → App. A.3 |

The `Sub-Claim(s)` column gives the Step 1b `sub_claim_id` that each item traces to.

### Required Item Details

> **Ordinal contract (#576/#670):** `R<n>` is a transport reference, never a work rank. Numbering follows the immutable Revision Roadmap's source-traceability order filtered to `obligation_class == must_fix`. It never reads author-selected display order or author triage.

**R1: Motivate or reframe the positive-prior regime behind the blend results**
- **Problem**: The new headline results (Proposition 5.5, Theorem 5.3 with Corollary 5.6, Theorem 5.4) hold only when every combined field has a strictly positive prior on a common finite support, in practice Gaussian label noise on identifying labels followed by averaging, guidance or composition across records. The paper says no deployed pipeline does this, so the practical consequences in "What the answer changes" remain hypothetical.
- **Source**: EIC W1 (Major, confidence 4): "An ICML reader therefore gets a precise answer about a configuration that no one is known to run." DA M1 (Major, confidence 3) corroborates: "the complete answer needs priors strictly positive on a common support and combined across records, a combination that the introduction says no deployed pipeline is known to perform."
- **Requirement**: Bring the strongest evidence that priors with h > 0 occur into §1: the Gaussian text-embedding-noise arm of Somepalli et al. (2023a) and the latent-diffusion change of variables, now in App. A.1 and the Impact Statement. Say which results that evidence supports (reweighting) and which it does not (blends). Then either describe a concrete setting in which noised per-record conditioning would be composed, or reframe the blend results as a property of the regression target rather than a prediction about deployed samplers, and say so in the abstract (EIC W1, minimum fix).
- **Acceptance criteria**: §1 and the abstract state which results the documented h > 0 evidence supports, and the blend results are either tied to a concrete described setting or explicitly framed as properties of the regression target rather than predictions about deployed samplers.

**R2: State the shared-label result and its local scope in the main text**
- **Problem**: In the regime where guidance and composition are deployed (hard conditioning on shared class or text labels), the paper has only a local result, Theorem B.7, which appears only in the appendix. It has no global result.
- **Source**: EIC W1 (Major, confidence 4), stronger option: "move the shared-label hard-conditioning analysis into the main text and extend it to a global or three-field statement"; EIC Question 3. DA M1 (Major) corroborates: "in the deployed regime … the paper has only local results".
- **Requirement**: State Theorem B.7 (at least part (c)) informally in the main text with its local scope, and say plainly in §1 and §9 that the deployed regime is covered only locally. A global result for w > 0 is the stronger option the seats name. It is not required.
- **Acceptance criteria**: The main text contains an informal statement of the shared-label result with its local scope, and no sentence in the abstract, §1 or §9 implies more coverage of the deployed regime than that result gives.

**R3: Correct the statement that no shared-label result covers three or more fields (arbitrated SPLIT)**
- **Problem**: §9 (p. 8) says "for shared labels we have only local results, none for three or more fields", and §1 (p. 2) says the same. Theorem B.7 is stated for the generalised conjunction (22), K conditions plus the unconditional field for any K, so a local result for three or more fields exists.
- **Source**: R1 W15 (Minor, confidence 4). EIC W1 (Major) and DA M1 relied on the paper's sentence. Arbitrated in R1's favour on the definition of (22) and the setting of Theorem B.7 (Disagreement 1).
- **Requirement**: Rewrite both sentences as "for shared labels we have only local results (Theorem B.7) and no global one", or, if fields are counted differently, define the count where the sentence appears.
- **Acceptance criteria**: The sentences in §1 and §9 on shared labels agree with the setting of Theorem B.7 as stated in Appendix B.

**R4: Limit the practical consequences to what the learned-field evidence supports**
- **Problem**: The practical consequences (composition thresholds, where copy-share reductions come from) assume that the exact field says something about trained samplers near ties. In Table 2, standard velocity networks miss the blend at every strength. Data predictors reach it in more than one seed only with the oracle input asinh(tx/ε²) centred at a known tie. The runs use d ≤ 2 and three to five seeds. Proposition D.1 makes the endpoint law of a regular learned field atomless. DA M1 adds that the atom-versus-blend distinction is a t → 1, fixed-h property that separates at a cutoff ε only where εB is small.
- **Source**: EIC W2 (Major, confidence 4): "The only evidence for that holds under oracle conditions." DA M1 (Major, confidence 3): "carry the finite-cutoff qualification (Sec. 8, Table 16) into that paragraph".
- **Requirement**: Say in §1 and §6 what the exact-field results predict for a regular learned field at a finite cutoff, for example the mass within δ of a blend that Table 2 measures, and limit the practical claims to that. Carry the finite-cutoff qualification of §8 and Table 16 into "What the answer changes". Two stronger options are named by the seats and are not required: a compositional experiment on a memorising image or text model below and above wc (EIC), and a finite-cutoff version of Corollary 5.6 or a near-blend mass bound for fields with Lipschitz constant of order ε⁻² (EIC, DA).
- **Acceptance criteria**: Every practical consequence in §1 "What the answer changes" and in §6 is either stated as a finite-cutoff or learned-field prediction backed by the reported evidence, or explicitly marked as a property of the exact limit t → 1 at fixed h.

**R5: Credit Liu & Zuazua in the main text for the fixed-strength part of Theorem 5.2(b)**
- **Problem**: For fixed w > 0, the convergence in Theorem 5.2(b) also follows from Liu & Zuazua (2026, Theorem 2.5 and Corollary 3.7). Only App. C.1 (p. 37) says so. The main-text theorem, the Table 1 cell "the identified atom (Thm. 5.2(b, b′))" and A.2 carry no credit, and §1 and §2 say Liu & Zuazua "leave open which limits are reached".
- **Source**: EIC W6 (Minor, confidence 4); R2 W1 (Minor, confidence 5). Corroborated finding.
- **Requirement**: After Theorem 5.2, add that for fixed w > 0, (b) also follows from Liu & Zuazua (2026, Theorem 2.5 and Corollary 3.7), and that what is new is the explicit bound and (b′). Add a "cf. Liu & Zuazua (2026)" to the Table 1 cell and to A.2, and qualify "leave open which limits are reached" in §1 and §2 for the nested-support case. A three-row version of Table 8 in §2 is optional (EIC).
- **Acceptance criteria**: §5.2 and the Table 1 cell credit Liu & Zuazua (2026) for the fixed-w > 0 part of Theorem 5.2(b), and §1 and §2 no longer state without qualification that they leave open which limits are reached.

**R6: Relabel Figure 4 so that it matches Theorem 5.4(b)**
- **Problem**: Panels (b) and (c) carry "null basin: Pr(X1 = z) = 0", and the caption says the eigenvalue signs "decide whether a blend has positive probability". Theorem 5.4(b) proves only that the basin of that profile is null. A tie with another, sink profile has positive probability whatever its saddles do.
- **Source**: R1 W1 (Minor, confidence 5).
- **Requirement**: Relabel (b) and (c) "basin of this profile is null". Rewrite the first caption sentence along the lines R1 gives: the signs decide whether this profile's basin has positive measure, and when every profile at z is hyperbolic and (c) applies, Pr(X1 = z) > 0 exactly when some profile is a sink.
- **Acceptance criteria**: No label or caption sentence of Figure 4 states Pr(X1 = z) = 0 for a saddle or source profile without the hypothesis that it is the only profile at z.

**R7: Correct the scope remark on Theorem 5.4(d) and Contribution 2**
- **Problem**: The paragraph "Scope of Theorem 5.4" (p. 57) and Contribution 2 say wc is exact only in symmetric configurations and "elsewhere … sufficient … not exact". Step 2 of the proof (p. 62) shows, for every configuration that (d) covers, that Γw(ξ⋆) ≺ 0 on L exactly when w > wc.
- **Source**: R1 W2 (Minor, confidence 5).
- **Requirement**: State that the threshold is exact for ξ⋆ in every configuration covered by (d), and that as a threshold for Pr(X1 = z) > 0 it is sufficient, and exact when no other profile at z is a sink. Adjust Contribution 2 to match.
- **Acceptance criteria**: The remark on p. 57 and Contribution 2 agree with Step 2 of the proof of Theorem 5.4(d).

**R8: Qualify the glossary row on negative guidance and record the hard-conditioning case**
- **Problem**: The Table 3 row on guidance scales below one says the case is "covered by Theorem 5.1", which needs strictly positive priors. At h = 0, App. B.3 leaves the case unanalysed. R1's two-atom computation shows that it blends: for −1 < w < −1/2 the off-atom point 1 + 2w attracts every source below a separatrix, and at w = −1/2 those sources end at the tie 0. Integrated fractions are 0.251, 0.358 and 0.447 at w = −0.6, −0.75 and −0.9.
- **Source**: R1 W3 (Minor, confidence 4).
- **Requirement**: Qualify the row ("with positive priors, for example h > 0"). Add the two-atom computation, or a statement of its result, to App. B.3 and to the hard columns of Table 1.
- **Acceptance criteria**: The glossary row no longer attributes negative guidance under hard conditioning to Theorem 5.1, and App. B.3 states what happens at h = 0 for −1 < w ≤ −1/2 or explicitly marks the case as open.

**R9: State template step (S1) with its boundedness hypothesis**
- **Problem**: (S1) on p. 4 leaves its hypotheses to Lemma C.2 and omits the bound on m̄. Without it (S1) is false: a trajectory can drift to infinity with finite kinetic energy, as x(τ) = log τ shows. No theorem is affected.
- **Source**: R1 W4 (Minor, confidence 5).
- **Requirement**: State (S1) for bounded m̄, and list its hypotheses in one line in the main text: measurable in τ, continuous in x, bounded, and the limit-point condition.
- **Acceptance criteria**: The main-text statement of (S1) includes boundedness of m̄ and the other hypotheses of Lemma C.2.

**R10: Prove Corollary 5.6(a) over its whole stated range**
- **Problem**: Part (a) covers every w ≤ wc. Its proof is "This is Theorem C.14", and Theorem C.14 assumes 0 ≤ w ≤ wc. The paper never shows that ζ = 0 is the only profile for w < 0.
- **Source**: R1 W5 (Minor, confidence 4). R1 supplies a closing argument: with g(ζ) = ½[tanh(ζ + B) + tanh(ζ − B)] ≤ tanh ζ for ζ ≥ 0, F_w = g + |w|(tanh ζ − g) > 0 on (0, ∞) and F_w′(0) > 0, so ζ = 0 is the only profile and it repels.
- **Requirement**: Add the argument for w < 0 as a step of the proof of (a), checking the face condition of Theorem 5.4(c) that R1 did not re-derive. Alternatively, restrict (a) to 0 ≤ w ≤ wc and treat w < 0 in a remark.
- **Acceptance criteria**: The proof of Corollary 5.6(a) covers every w in the range the statement asserts.

**R11: Localise Lemma C.3**
- **Problem**: Lemma C.3 is global: every trajectory must converge. The remark after the restated Theorem 5.4 applies it to the sources that approach z through one profile, while another profile at the same tie can violate the global hypothesis. The localised statement is true but is neither stated nor proved.
- **Source**: R1 W6 (Minor, confidence 4).
- **Requirement**: State Lemma C.3 for an arbitrary measurable set E of initial points (if the divergence integral diverges along every trajectory from E and those trajectories converge, E is null), prove that form, and cite it wherever a single profile is treated.
- **Acceptance criteria**: Every single-profile use of Lemma C.3 cites a stated and proved localised form.

**R12: Remove the endpoint contradiction in Proposition C.8(b)**
- **Problem**: Is is open, so its endpoints fall under "sneg ∉ Is", for which the proposition asserts one profile with F′ > 0. The next sentence says that a profile is degenerate at the endpoints. The main-text Proposition 5.7 and the Table 15 caption state the result correctly.
- **Source**: R1 W7 (Minor, confidence 5).
- **Requirement**: Write "For sneg outside the closure of Is …".
- **Acceptance criteria**: The statement of Proposition C.8(b) is consistent at the two endpoints of Is and agrees with Proposition 5.7.

**R13: Correct the reason given in Table 6**
- **Problem**: In vunc + s(vpos − vunc) − sneg(vneg − vunc), vunc is also subtracted when s > 1 + sneg, so "subtracted field is the extreme one" is false in that regime. The (3, −1, −1) recipe of App. F.2 (p. 79) is such a case. The verdict "no" still holds by Proposition 5.5(b).
- **Source**: R1 W8 (Minor, confidence 5).
- **Requirement**: Replace the cell with R1's wording: "no subtracted field between two added ones: vneg is subtracted, and vunc is added if s < 1 + sneg and subtracted otherwise".
- **Acceptance criteria**: The reason in the Table 6 row is correct for every s and sneg the row covers.

**R14: Restrict Figure 5(a) to the schedules Theorem 5.2(c) covers**
- **Problem**: The guidance row reads "fixed or scheduled" with entry "0 (Thm 5.2(a), (c))", and the caption says a forced zero "holds for the entire class". Theorem 5.2(c) covers only bounded nonnegative schedules of bounded variation.
- **Source**: R1 W9 (Minor, confidence 5).
- **Requirement**: Relabel the row "fixed, or a bounded nonnegative schedule of bounded variation".
- **Acceptance criteria**: The schedule class in Figure 5(a) is the class of Theorem 5.2(c).

**R15: Correct the sufficient condition for template step (S2)**
- **Problem**: App. A.3 (p. 21) requires "Θ ≥ 0 and Θ is bounded below on a subset of each late unit interval". Every nonnegative function is bounded below, and for Θ ≡ 0 the divergence integral of βΘ − d does not diverge. The proof in App. C.4 uses a positive lower bound on good times of measure at least 1/2 per unit interval.
- **Source**: R1 W13 (Minor, confidence 5).
- **Requirement**: Write "Θ ≥ 0, and Θ ≥ c > 0 on a subset of each late unit interval whose measure is at least δ > 0".
- **Acceptance criteria**: The sufficient condition stated in App. A.3 implies divergence of the integral and matches the hypothesis used in App. C.4.

---

### Suggested Revisions (Should Fix / Consider)

Severity and confidence are transported from the cards. Rows from a card's Minor Issues list carry that list's band, `minor [SEVERITY-SOURCE: section-band]`, and the seat's report-level confidence `[CONFIDENCE-SOURCE: report-level]`. Devil's Advocate challenges outside its issue list carry `[SEVERITY-SOURCE: letter-fallback]`. The Devil's Advocate states no report-level confidence.

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Reduce appendix-pointer density: state Thms B.5 and B.7(c) informally in §5.5, keep the key numbers in §7, at most one non-essential pointer per paragraph, fold "What the answer changes" into Table 1 or a short list | SC-5 | minor | text: §1, p. 2 and §5.1, p. 4 — "under hard conditioning the operative results are Theorems B.5 and B.7" | 4 | EIC (W3) | should_fix | section: §1, §5.5, §7 | `warn_basis:D5` → pp. 1–8 |
| S2 | Restate Proposition C.8 as Proposition 5.7 in App. C.8 and update Tables 4, 6, 15 and App. F.2 | SC-6 | minor | text: Appendix C.8, p. 65, against the overview on p. 14 | 5 (EIC); report-level 4 [CONFIDENCE-SOURCE: report-level] (R1) | EIC (W4), R1 (Minor Issues) | should_fix | sentence: App. C.8 heading; Tables 4, 6, 15; App. F.2 | `warn_basis:D5` → App. C.8 |
| S3 | Define v̄ in the Figure 1 caption, and say that wc is the threshold of the panel (c) field | SC-7 | minor | figure: Figure 1, panel (c) and caption, p. 2 — "w = 2.32 = 2wc for the guided average v̄ (Theorem 5.4(d))" | 5 | EIC (W5) | should_fix | sentence: Figure 1 caption | `warn_basis:D5` → Figure 1 |
| S4 | Rephrase Contribution 2 and the end of §1 without ξ, "nondegenerate profile" and "face condition", or define them at first use | SC-8 | minor | figure: Figure 1 … p. 2 (W5 anchor); Contribution 2, p. 2; §1 last paragraph, p. 3 | 5 | EIC (W5) | should_fix | sentence: Contribution 2; §1 p. 3 | `warn_basis:D5` → pp. 2–3 |
| S5 | Move the bridge to deployed pipelines (latent change of variables, Somepalli text-embedding arm, exposure figures) from the Impact Statement into §1 or §6 | SC-10 | minor | text: Impact Statement, p. 9 — "For latent diffusion this holds through a change of variables, for the latent codes of the training images and for deterministic samplers" | 4 | EIC (W7) | should_fix | section: Impact Statement → §1/§6 | `warn_basis:D6` → p. 9 |
| S6 | Remove notation overloads in the main text (D, F, C) | SC-11 | minor [SEVERITY-SOURCE: section-band] | text: §3; Theorem 5.4(c, d); (4), (8), (13) | 4 [CONFIDENCE-SOURCE: report-level] | EIC (Minor Issues) | consider | sentence: §3–§5 | `presentation_clarity` → §3–§5 |
| S7 | Make reference formatting consistent (venue tags, volumes, arXiv number versus URL) | SC-12 | minor [SEVERITY-SOURCE: section-band] | text: reference list, pp. 10–13 | 4 [CONFIDENCE-SOURCE: report-level] | EIC (Minor Issues) | consider | other: reference list | `presentation_clarity` → references |
| S8 | Use neutral names for the internal scripts and result folders named in the appendix | SC-13 | minor [SEVERITY-SOURCE: section-band] | text: appendix, files prefixed "paperA_" and dated result directories | 4 [CONFIDENCE-SOURCE: report-level] | EIC (Minor Issues) | consider | sentence: appendix | `presentation_clarity` → appendix |
| S9 | Say which computations in §7 can fail, and how ("where they can fail they agree with the theorems") | SC-14 | minor [SEVERITY-SOURCE: section-band] | text: §7, opening sentence, p. 8 | 4 [CONFIDENCE-SOURCE: report-level] | EIC (Minor Issues) | consider | sentence: §7 | `presentation_clarity` → §7 |
| S10 | Cite Table 19 (or Tables 18 and 19) in the Figure 2(b) caption | SC-24 | minor | figure: Figure 2(b) caption (p. 6) "exact-flow computations (Table 18) collapse on that law" | 5 | R1 (W10) | should_fix | sentence: Figure 2(b) caption | `warn_basis:D3` → Figure 2(b) |
| S11 | Add a per-run table for the handoff audit (run, pairs, strengths, sources, handoffs, midpoint, atom, unresolved, decisions compared) | SC-25 | minor | text: Appendix F.2 (p. 89) "passes the post-handoff test with the class of the replay (19,129 midpoint, 40,261 atom)" | 3 | R1 (W11) | should_fix | other: new table, App. F.2 pp. 86–89 | `warn_basis:D1` → App. F.2 |
| S12 | Make Assumption 1(iii) a named hypothesis of §§4–5.4, and say where it is replaced by the class-label setting (§5.5, before Lemma B.3) | SC-26 | minor | text: Table 1 caption (p. 3) "Hard: h = 0, at identifying labels or at class labels shared by several" against Assumption 1 (p. 4) "Labels identify" | 5 | R1 (W12) | should_fix | sentence: Assumption 1; §5.5; App. B | `warn_basis:D3` → p. 4, §5.5 |
| S13 | Narrow the template claim to "the null-set results with positive priors", and mark in Table 4 which lemma each result uses (arbitrated SPLIT) | SC-28 | minor | text: Section 5 (p. 4) "All results of this section follow one two-step template" with the Table 4 caption (p. 15) | 4 | R1 (W14) vs EIC (S4), arbitrated | should_fix | sentence: §5 p. 4; Table 4 caption; App. C.3 | `warn_basis:D3` → p. 4, Table 4 |
| S14 | Report the per-pair midpoint fractions of the twelve random CIFAR-10 pairs, or reword the §7 claim as a pooled fraction | SC-29 | minor | text: Section 7 (p. 8) "positive fraction on twenty CIFAR-10 pairs" with Appendix F.2 (p. 78) "309 of 6144 (0.050) over the twelve random ones" | 4 | R1 (W16) | should_fix | re_analysis: per-pair fractions from the stored runs, or sentence: §7 | `warn_basis:D1` → §7, App. F.2 |
| S15 | Figure 5(a), label-noise row: "0 (Thm 4.2)" cites a theorem that does not exist | SC-30 | minor [SEVERITY-SOURCE: section-band] | figure: Figure 5(a), label-noise row | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: Figure 5(a) | `presentation_clarity` → Figure 5(a) |
| S16 | Step 4 of the proof of Theorem 5.4(d): "m ≠ 0" should read κ ≠ 0 | SC-31 | minor [SEVERITY-SOURCE: section-band] | text: proof of Thm 5.4(d), Step 4, p. 63 | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: p. 63 | `presentation_clarity` → p. 63 |
| S17 | App. F.2: "here with B/2 for B" should read κ/2 | SC-32 | minor [SEVERITY-SOURCE: section-band] | text: Appendix F.2, p. 79 | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: p. 79 | `presentation_clarity` → p. 79 |
| S18 | App. B.3: the stated slope −w sech² Bu is the slope at ζ = 0, not at the profile ζ = −Bu | SC-33 | minor [SEVERITY-SOURCE: section-band] | text: Appendix B.3, p. 32 | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: p. 32 | `presentation_clarity` → p. 32 |
| S19 | App. B.3: "at each w ∈ {0, 0.5, 2}" also covers the second example, whose virtual atom equals 0.8 only at w = 1/2 | SC-34 | minor [SEVERITY-SOURCE: section-band] | text: Appendix B.3, p. 33 | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: p. 33 | `presentation_clarity` → p. 33 |
| S20 | Introduction: add the hypotheses of Proposition D.1(b) (bounded predictor, finitely many fixed points; nothing for g′ = 1) | SC-35 | minor [SEVERITY-SOURCE: section-band] | text: §1, p. 1 "a data predictor ends at the attracting fixed points of its prediction (Proposition D.1)" | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: §1 p. 1 | `claim_scope_narrowing` → p. 1 |
| S21 | Table 9: write "a learned field as in Proposition D.1(a)" instead of "regular" | SC-36 | minor [SEVERITY-SOURCE: section-band] | table: Table 9, p. 74 | 4 [CONFIDENCE-SOURCE: report-level] | R1 (Minor Issues) | consider | sentence: Table 9 | `presentation_clarity` → Table 9 |
| S22 | Complete the shared-label cells of Table 1 with Theorem B.7(b, c) at w = 0: weighted centres in their cells carry mass | SC-37 | minor | table: Table 1, p. 3, column Hard, shared labels (rows Positive field mixtures; Any fixed affine combination of two fields) | 5 | R2 (W2) | should_fix | other: Table 1 cells | `warn_basis:D2` → Table 1 |
| S23 | Split the identifying-label "three or more fields" cell of Table 1: identifying fields only give that combination of atoms; with a non-identifying field it stays "–" | SC-38 | minor | table: Table 1, p. 3, column Hard, identifying labels, row Three or more fields | 5 | R2 (W2) | should_fix | other: Table 1 cell | `warn_basis:D2` → Table 1 |
| S24 | State identity (5) for real weights summing to one, as the two-field cell already uses | SC-39 | minor | table: Table 1, p. 3 (W2 anchor); equation (5) | 5 | R2 (W2) | should_fix | sentence: statement of (5) | `statement_proof_alignment` → (5) |
| S25 | Name the novelty margin of Theorem 5.2(c) precisely (slow approach, jumps accumulating at the endpoint), and say that schedules constant near the endpoint follow from the fixed-strength case | SC-40 | minor | text: Contribution 3, p. 2 "not fields of a mixed prior, and nonnegative schedules of bounded variation with jumps or slow approach" | 4 | R2 (W3) | should_fix | sentence: Contribution 3; A.1 or Impact Statement | `warn_basis:D2` → p. 2 |
| S26 | Qualify the composition novelty against Bradley et al. (2025, Def. 5.2, Thm 5.3) in A.2 and on p. 7 | SC-41 | minor | text: App. A.2, Composition paragraph, p. 19 "exact empirical field, and we are not aware of an analysis of that question." | 4 | R2 (W4) | should_fix | sentence: A.2 p. 19; §5.5 p. 7 | `warn_basis:D2` → A.2, p. 7 |
| S27 | Credit the prior evidence that guidance concentrates the endpoint law (Jiang & Ma 2026 §6.1, Table 1; Chidambaram et al. 2024 Thms 1–2; Wu et al. 2024) | SC-42 | minor | text: Impact Statement, p. 9 "In our computed examples stronger guidance concentrates" | 5 | R2 (W5) | should_fix | sentence: Impact Statement; A.1; A.2 | `warn_basis:D2` → p. 9 |
| S28 | Move Garipov et al. (2023) from the score-sum conjunction to the state-dependent operators in §2 | SC-43 | minor | text: §2, Guidance and composition, p. 3 "2022; Garipov et al., 2023); our blends belong to this" | 4 | R2 (W6) | should_fix | sentence: §2 p. 3 | `warn_basis:D2` → §2 |
| S29 | Add "with strictly positive priors" to the product-of-experts clause in §2, and say that under hard conditioning the product vanishes | SC-44 | minor | text: §2, p. 3 "sample (Du et al., 2023), whose exact field ends on an atom" | 4 | R2 (W6) | should_fix | sentence: §2 p. 3 | `warn_basis:D2` → §2 |
| S30 | In the Impact Statement write "a negative prompt on an unconditional base"; note that common samplers use the substitution form (Ban et al., 2024, Eq. (5)), which Theorem 5.2 covers | SC-45 | minor | text: Impact Statement, p. 9 "such as the conjunction of conditions or a negative prompt within an interval of scales" | 4 | R2 (W7) | should_fix | sentence: Impact Statement; §5.5 or Table 6 caption | `warn_basis:D2` → p. 9 |
| S31 | Cite LogDiff (Alesiani et al., 2026) in A.2 Composition, with a sentence on whether (11) meets its condition at a tie | SC-46 | minor | absence: §2 (p. 3) and App. A.2 (pp. 18–19) — expected citation of LogDiff (Alesiani et al., 2026) | 3 | R2 (W8) | should_fix | sentence: A.2; references | `warn_basis:D2` → A.2 |
| S32 | Cite Signed Rectified Flow (Liao et al., 2026) in A.2 Guidance as an intervention on laws, not fields | SC-47 | minor | absence: §2 (p. 3) and App. A.2 (pp. 18–19) — expected citation of Signed Rectified Flow (Liao et al., 2026) | 3 | R2 (W8) | should_fix | sentence: A.2; references | `warn_basis:D2` → A.2 |
| S33 | Credit Baptista et al. (2025, Thm 4.3) in A.2 and Table 8 as the single-field precursor of the candidate sets | SC-48 | minor | absence: App. A.2 (p. 18) and Table 8 (p. 37) — expected credit to Baptista et al. (2025, Theorem 4.3) | 5 | R2 (W9) | should_fix | other: A.2 list; new Table 8 row | `warn_basis:D2` → A.2, Table 8 |
| S34 | Say "label-conditional" in the abstract and §3, contrast it with the per-sample conditional field of CFM, and add the term to Table 3 | SC-49 | minor | text: Abstract, p. 1 "the exact conditional flow-matching field, the regression target that a network is fitted to" | 3 | R2 (W10) | should_fix | sentence: Abstract; §3; Table 3 | `warn_basis:D2` → Abstract |
| S35 | State that the latent bridge assumes deterministic encoding and no augmentation; otherwise the target is smoothed as in Proposition E.1 | SC-50 | minor | text: App. A.1, p. 16 "the atoms are then latent codes of training images, not the images" | 3 | R2 (W11) | should_fix | sentence: A.1; C.1; Impact Statement | `warn_basis:D2` → A.1 |
| S36 | Say "time-independent" priors in the abstract and next to Theorem 5.1; in A.2 say that the Scarvelis et al. field has time-dependent priors | SC-51 | minor | text: App. A.2, Label noise and kernel readings, p. 18 "They change a single field; our blends come from a signed combination of exact fields." | 4 | R2 (W12) | should_fix | sentence: Abstract; Thm 5.1; A.2 | `warn_basis:D2` → Abstract, A.2 |
| S37 | Pierret et al. (2026): cite Theorem 8 for the Laguerre comparison, and write "need not be Laguerre cells" | SC-52 | minor [SEVERITY-SOURCE: section-band] | text: A.2, p. 18 (Pierret et al.) | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | sentence: A.2 p. 18 | `attribution_correction` → A.2 |
| S38 | p. 1: add Wan et al. (2025, Thm 5.3) to the credit for the almost-sure return to training examples | SC-53 | minor [SEVERITY-SOURCE: section-band] | text: §1, p. 1 | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | sentence: p. 1 | `attribution_correction` → p. 1 |
| S39 | A.2 Guidance: describe Kim et al. (2026, Thm 3) accurately (amplification of the deviation from the data mean) | SC-54 | minor [SEVERITY-SOURCE: section-band] | text: A.2, Guidance paragraph | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | sentence: A.2 | `attribution_correction` → A.2 |
| S40 | A.2 Convergence: attribute the uniform bound to the App. C.1 argument, not to Jiang & Ma's formula | SC-55 | minor [SEVERITY-SOURCE: section-band] | text: A.2, Convergence of the flow paragraph | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | sentence: A.2 | `attribution_correction` → A.2 |
| S41 | Add a version note for Jiang & Ma (v3, retitled) like the one given for Liu & Zuazua | SC-56 | minor [SEVERITY-SOURCE: section-band] | text: reference list, Jiang & Ma (2026) | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | other: reference entry | `attribution_correction` → references |
| S42 | Restrict the Appendix A preamble's "fixed-strength core follows from prior work" to Theorem 5.2 (0 < w₊ < 1 is Theorem 5.1's own) | SC-57 | minor [SEVERITY-SOURCE: section-band] (R2); minor (DA Minor C) | text: p. 14, App. A, "Theorems 5.1 and 5.2, whose fixed-strength core follows from prior work" | 4 [CONFIDENCE-SOURCE: report-level] (R2); 3 (DA) | R2 (Minor Issues); DA (Minor C) corroborates | should_fix | sentence: App. A preamble, p. 14 | `attribution_correction` → p. 14 |
| S43 | Qualify "formal guarantees come from private training": sampling-time guarantees exist for modified samplers (Cheng, Kim & Park, 2026), not for the exact flow | SC-58 | minor [SEVERITY-SOURCE: section-band] | text: Impact Statement and A.1 | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | sentence: Impact Statement; A.1 | `claim_scope_narrowing` → p. 9 |
| S44 | A.1: state that Somepalli et al.'s "guidance 7.5" is w = 6.5 in the paper's convention | SC-59 | minor [SEVERITY-SOURCE: section-band] | text: A.1, "guidance 7.5" | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues) | consider | sentence: A.1 | `presentation_clarity` → A.1 |
| S45 | Optional: note in the positive-prior cells of Table 1 that atomicity for c ≥ 1 or c ≤ 0 follows from the App. C.1 deduction | SC-60 | minor [SEVERITY-SOURCE: section-band] | table: Table 1, positive-prior cells | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Minor Issues, "Optional") | consider | other: Table 1 cells | `attribution_correction` → Table 1 |
| S46 | Consider the optional and concurrent references R2 lists (Lyu et al. 2025; Li, Chen & Li 2024; Gabriel et al. 2025; Biccari et al. 2026; Gerhartz et al. 2026; Cheng, Kim & Park 2026; Pfrommer et al. 2026) | SC-61 | minor [SEVERITY-SOURCE: letter-fallback] | text: R2 card, Missing Key References — "Optional" and "Concurrent … citing them is a courtesy, not a requirement" | 4 [CONFIDENCE-SOURCE: report-level] | R2 (Missing Key References) | consider | other: reference list; A.2 | `optional_extension` → A.2 |
| S47 | Give in §7 the ratio-test polarity, thresholds and held-out false-positive rates, and say that the SSCD statement fails at the 0.1% threshold | SC-62 | minor | text: §7, p. 8 "exact-field samples pass; most still copy one image under" | 5 | R3 (W1) | should_fix | sentence: §7 parenthesis; optionally §3 Terms | `warn_basis:D4` → §7 |
| S48 | Name the access model (labels, h, pairing, composed queries above wc, exact outputs) in the Leak row of Table 9 and in the odd-cycle sentence of the Impact Statement | SC-63 | minor | text: Impact Statement, p. 9 "records to an adversary who holds one of them, and midpoints along an odd cycle of pairs give every record on it" | 4 | R3 (W2) | should_fix | sentence: Table 9 Leak row; Impact Statement | `warn_basis:D4` → p. 9, Table 9 |
| S49 | Control the whole-image copy and extraction tests for the supplied top half (bottom-half recomputation, spliced null, or nearest-record share), or qualify "most still copy one image" | SC-64 | minor | text: App. F.1, pp. 73–74 "the label of an image is its top half (k = 1536)" | 4 | R3 (W3) | should_fix | re_analysis: stored samples (App. F.1); or sentence: §7, A.1, A.4 | `warn_basis:D4` → §7, App. F.1 |
| S50 | Measure the self-return rate against p_i(y^i) across the 48 conditions, or reword "neither ranking transfers" as untested and say what the auditor lacks | SC-65 | minor | text: App. A.1, p. 17 "and neither ranking transfers to our trained image networks; an external auditor with black-box access cannot use it." | 4 | R3 (W4) | should_fix | re_analysis: stored samples; or sentence: A.1 p. 17 | `warn_basis:D4` → A.1 |
| S51 | Qualify "label noise lowers exposure" as per fixed query; add the chosen-query worst case (δ = 1 optional) | SC-66 | minor | text: Impact Statement, p. 9 "this raises the exposure of the favoured records, as label noise lowers it by spreading the weights (Theorem A.2)" | 5 | R3 (W5) | should_fix | sentence: Impact Statement; A.1 | `warn_basis:D4` → p. 9 |
| S52 | Cite reconstruction from image mixtures and informed-adversary reconstruction (InstaHide; Carlini et al. 2021; Huang, Song, Tao et al. 2020; Balle et al. 2022), and optionally Carlini et al. 2022 and Kairouz et al. 2015 | SC-67 | minor | absence: App. A.1 bullet on whether a blend leaks, Impact Statement and App. A.2 — expected a citation of attacks that recover private images from released pixelwise mixtures | 4 | R3 (W6) | should_fix | sentence: A.1; A.2; references | `warn_basis:D4` → A.1, A.2 |
| S53 | Use "extraction criterion" throughout; drop the alias "ratio criterion" for the Carlini Sec. 5.1 test | SC-68 | minor | text: App. A.1, p. 17 "so the ratio criterion of Carlini et al. (2023, Section 5.1)" | 5 | R3 (W7) | should_fix | sentence: A.1 | `warn_basis:D4` → A.1 |
| S54 | Disambiguate δ (distance, extraction multiplier, DP failure probability) and ε (time cutoff, DP loss) | SC-69 | minor | text: App. A.1, p. 17 (W7 anchor); §6; Table 9; F.1 | 5 | R3 (W7) | should_fix | sentence: §6; Table 9; F.1; A.1 | `warn_basis:D4` → symbols |
| S55 | Write "SSCD copy" wherever the thresholded sense of "copy" is meant | SC-70 | minor | text: App. A.1, p. 17 (W7 anchor); §1; §7; Table 9 | 5 | R3 (W7) | should_fix | sentence: §7 and elsewhere | `warn_basis:D4` → §7 |
| S56 | Scope the §1 attribution of copy-share reductions to "a deterministic sampler of the same field" | SC-71 | minor | text: §1, p. 2 "A reduction of that share in a trained sampler, measured at a threshold (Table 9), comes from the fit, the finite" | 3 | R3 (W8); DA Observation 2 compatible | should_fix | sentence: §1 p. 2 | `warn_basis:D4` → p. 2 |
| S57 | F.1: Carlini et al.'s 16 CIFAR-10 models were trained on random halves, not on all 50000 images | SC-72 | minor [SEVERITY-SOURCE: section-band] | text: App. F.1, p. 75 | 4 [CONFIDENCE-SOURCE: report-level] | R3 (Minor Issues) | consider | sentence: p. 75 | `attribution_correction` → p. 75 |
| S58 | A.1: the "50 steps at guidance 7.5" defaults belong to the SD 1.4 examples of Somepalli et al. (2023a) | SC-73 | minor [SEVERITY-SOURCE: section-band] | text: App. A.1, p. 16 | 4 [CONFIDENCE-SOURCE: report-level] | R3 (Minor Issues) | consider | sentence: p. 16 | `attribution_correction` → p. 16 |
| S59 | A.1: "instantiates its threat model" instead of "instantiates it" | SC-74 | minor [SEVERITY-SOURCE: section-band] | text: App. A.1, p. 17 | 4 [CONFIDENCE-SOURCE: report-level] | R3 (Minor Issues) | consider | sentence: p. 17 | `claim_scope_narrowing` → p. 17 |
| S60 | F.1: name the SSCD checkpoint (and whether it is a mixup/CutMix variant) | SC-75 | minor [SEVERITY-SOURCE: section-band] | text: App. F.1 | 4 [CONFIDENCE-SOURCE: report-level] | R3 (Minor Issues) | consider | sentence: F.1 | `presentation_clarity` → F.1 |
| S61 | A.4, p. 23: state the ratio (1/3) for "at most 0.005 … near the midpoint" | SC-76 | minor [SEVERITY-SOURCE: section-band] | text: App. A.4, p. 23 | 4 [CONFIDENCE-SOURCE: report-level] | R3 (Minor Issues) | consider | sentence: p. 23 | `claim_scope_narrowing` → p. 23 |
| S62 | Cite Pizzi et al. (2022) as CVPR 2022 | SC-77 | minor [SEVERITY-SOURCE: section-band] | text: reference list, Pizzi et al. (2022) | 4 [CONFIDENCE-SOURCE: report-level] | R3 (Minor Issues) | consider | other: reference entry | `attribution_correction` → references |
| S63 | Say "affine" or "summing to one" where the abstract, Contribution 1 and the Conclusion state the sign rule for constant coefficients | SC-78 | minor | text: p. 1, Abstract, "Among combinations with constant coefficients, leaving the training set needs three or more fields, some subtracted"; p. 7, Prop. 5.5 | 5 | DA (Minor A) | should_fix | sentence: Abstract; Contribution 1; §9 | `warn_basis:D3` → Abstract |
| S64 | Replace the Conclusion's "no known deployed pipeline produces [strictly positive priors]" with the narrower statement of §1 | SC-79 | minor | text: p. 8, Sec. 9, "These blend results need strictly positive priors, which no known deployed pipeline produces."; p. 1, Sec. 1; p. 9, Impact Statement | 4 | DA (Minor B) | should_fix | sentence: §9 p. 8 | `warn_basis:D3` → §9 |
| S65 | Add "as t → 1 at fixed h" to the reweighting sentence of the abstract (arbitrated against EIC S1) | SC-80 | minor | text: p. 1, Abstract, "and fixed affine combinations of two fields only reweight the training examples"; p. 8, Sec. 9 | 4 | DA (Minor D) vs EIC (S1), arbitrated | should_fix | sentence: Abstract | `warn_basis:D3` → Abstract |
| S66 | Consider whether blends survive stochastic (SDE) samplers driven by the same score; at least discuss it beyond the §8 disclosure | SC-81 | minor [SEVERITY-SOURCE: letter-fallback] | text: §8 (scope: deterministic flow only), per DA Ignored Alternative 1 | not stated | DA (Ignored Alternatives 1) | consider | other: §8 discussion | `optional_extension` → §8 |
| S67 | Consider reporting finite-cutoff fractions just below and above wc for large B (Table 16 covers only w = 0) | SC-82 | minor [SEVERITY-SOURCE: letter-fallback] | table: Table 16 (w = 0 only), per DA Ignored Alternative 2 | not stated | DA (Ignored Alternatives 2) | consider | re_analysis: exact-flow runs at finite ε | `optional_extension` → Table 16 |
| S68 | Consider the CIFAR-10 midpoint runs with one global bandwidth rather than a per-pair B = 1 | SC-83 | minor [SEVERITY-SOURCE: letter-fallback] | text: App. F.2 (per-pair h tuned to B = 1), per DA Ignored Alternative 3 | not stated | DA (Ignored Alternatives 3) | consider | re_analysis: CIFAR-10 exact-field runs | `optional_extension` → App. F.2 |
| S69 | Consider saying what a shared-text-label practitioner and a privacy auditor should take from the results | SC-84 | minor [SEVERITY-SOURCE: letter-fallback] | text: Table 1 (shared-label column) and Impact Statement, per DA Missing Stakeholder Perspectives | not stated | DA (Missing Stakeholder Perspectives) | consider | section: §1 or §8 | `optional_extension` → §1/§8 |
| S70 | Where the paper claims relevance to generalisation theory, say that its off-support endpoints are affine recombinations of records, not generalisation | SC-85 | minor [SEVERITY-SOURCE: letter-fallback] | text: §1, p. 2 "What the answer changes" (memorisation and generalisation theory), per DA Unexamined Premise | not stated | DA (Unexamined Premise) | consider | sentence: §1 p. 2 | `claim_scope_narrowing` → p. 2 |

**Closed consequence vocabulary used in this package.** `warn_basis:<Dn>` means the finding is cited in the scoring seat's basis for its warn on Dn. `statement_proof_alignment` makes a statement, remark or figure agree with its proof. `attribution_correction` corrects or adds credit. `claim_scope_narrowing` brings a claim's wording into line with its support. `presentation_clarity` is a readability or notation fix. `optional_extension` is an addition a seat offers as optional. Each code names a target locator. None of these codes predicts acceptance.

---

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`
- No deadline, duration or work estimate is inferred.

---

### Response Letter Instructions

Please respond to every item, reviewer comment by reviewer comment, using the format in `templates/revision_response_template.md`.

**Must include**:
1. A response and a description of the revision for each Required Revision (R1–R15).
2. A response for each Suggested Revision (S1–S70): adopted, or the reason for not adopting it.
3. Change markup: mark every change in the revised manuscript with colour or tracked changes.
4. A cross-reference table of new page numbers and paragraphs.

For the arbitrated items (R3, S13, S65), respond to the arbitrated recommendation. If you disagree with it, say why with reference to the manuscript text. A decline remains visible and unresolved; it is neither forbidden nor silently accepted.

---

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review. The reviewers found the mathematics careful and, where checked, correct, and the scope statements unusually explicit. The revision should mainly make the case for significance within the 8-page body and bring figures, tables and remarks into exact agreement with the theorems they summarise.

Sincerely,
The Editor (synthesis on behalf of the review panel)

---

## Part 2: Revision Roadmap

No `revision-roadmap/1.0` JSON is emitted. No block manifest is bound to this LaTeX/PDF submission, so no exact `proposed_targets[]` block IDs exist. Targets are given as manuscript locators.

> The roadmap core is reviewer-owned. It follows immutable source order: cards in the order EIC, R1, R2, R3, DA, and within each card the order of its Weaknesses, then its Minor Issues and any later lists. Each item takes the position of the earliest finding that raised its sub-claim. `REV-n` traces to `SC-n`. `R<n>` and `S<n>` are transport references into Part 1, not ranks. The roadmap contains no author triage, display order or work order. Severity is transported from the cards. Obligation class, cost scope and consequence are independent fields. Evidence anchors and confidence for each row are in the Part 1 tables under the same transport reference.

| REV | Sub-Claim | Transport ref | Source finding(s) | Severity (transported) | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|
| REV-1 | SC-1 | R1 | EIC W1; DA M1 (corr.) | major | must_fix | section: §1, Abstract | `warn_basis:D6` → §1, Abstract |
| REV-2 | SC-2 | R2 | EIC W1, Q3; DA M1 (corr.) | major | must_fix | section: §5.5, §1, §9 | `warn_basis:D6` → §5.5 |
| REV-3 | SC-3 | R3 | R1 W15 vs EIC W1 (SPLIT, arbitrated) | minor (R1) / major (EIC) | must_fix | sentence: §9, §1 p. 2 | `statement_proof_alignment` → §9 |
| REV-4 | SC-4 | R4 | EIC W2; DA M1 (corr.) | major | must_fix | section: §1, §6 | `warn_basis:D6` → §1, §6 |
| REV-5 | SC-5 | S1 | EIC W3 | minor | should_fix | section: §1, §5.5, §7 | `warn_basis:D5` → pp. 1–8 |
| REV-6 | SC-6 | S2 | EIC W4; R1 Minor Issues (corr.) | minor | should_fix | sentence: App. C.8, Tables 4/6/15 | `warn_basis:D5` → App. C.8 |
| REV-7 | SC-7 | S3 | EIC W5 | minor | should_fix | sentence: Figure 1 caption | `warn_basis:D5` → Figure 1 |
| REV-8 | SC-8 | S4 | EIC W5 | minor | should_fix | sentence: Contribution 2, §1 p. 3 | `warn_basis:D5` → pp. 2–3 |
| REV-9 | SC-9 | R5 | EIC W6; R2 W1 (corr.) | minor | must_fix | sentence: §5.2, Table 1, §1, §2, A.2 | `attribution_correction` → §5.2 |
| REV-10 | SC-10 | S5 | EIC W7 | minor | should_fix | section: Impact Statement → §1/§6 | `warn_basis:D6` → p. 9 |
| REV-11 | SC-11 | S6 | EIC Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence: §3–§5 | `presentation_clarity` |
| REV-12 | SC-12 | S7 | EIC Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | other: references | `presentation_clarity` |
| REV-13 | SC-13 | S8 | EIC Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence: appendix | `presentation_clarity` |
| REV-14 | SC-14 | S9 | EIC Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence: §7 | `presentation_clarity` |
| REV-15 | SC-15 | R6 | R1 W1 | minor | must_fix | other: Figure 4 | `warn_basis:D3` → Figure 4 |
| REV-16 | SC-16 | R7 | R1 W2 | minor | must_fix | sentence: p. 57, p. 2 | `statement_proof_alignment` → p. 57 |
| REV-17 | SC-17 | R8 | R1 W3 | minor | must_fix | section: Table 3, App. B.3, Table 1 | `warn_basis:D3` → Table 3 |
| REV-18 | SC-18 | R9 | R1 W4 | minor | must_fix | sentence: §5 p. 4 | `warn_basis:D1` → p. 4 |
| REV-19 | SC-19 | R10 | R1 W5 | minor | must_fix | section: App. C.9 | `warn_basis:D1` → App. C.9 |
| REV-20 | SC-20 | R11 | R1 W6 | minor | must_fix | section: Lemma C.3, p. 56 | `warn_basis:D1` → App. C.3 |
| REV-21 | SC-21 | R12 | R1 W7 | minor | must_fix | sentence: p. 65 | `statement_proof_alignment` → p. 65 |
| REV-22 | SC-22 | R13 | R1 W8 | minor | must_fix | sentence: Table 6 | `warn_basis:D3` → Table 6 |
| REV-23 | SC-23 | R14 | R1 W9 | minor | must_fix | sentence: Figure 5(a) | `warn_basis:D3` → Figure 5(a) |
| REV-24 | SC-24 | S10 | R1 W10 | minor | should_fix | sentence: Figure 2(b) caption | `warn_basis:D3` → Figure 2(b) |
| REV-25 | SC-25 | S11 | R1 W11 | minor | should_fix | other: App. F.2 table | `warn_basis:D1` → App. F.2 |
| REV-26 | SC-26 | S12 | R1 W12 | minor | should_fix | sentence: Assumption 1, §5.5 | `warn_basis:D3` → p. 4 |
| REV-27 | SC-27 | R15 | R1 W13 | minor | must_fix | sentence: App. A.3 | `warn_basis:D1` → App. A.3 |
| REV-28 | SC-28 | S13 | R1 W14 vs EIC S4 (SPLIT, arbitrated) | minor | should_fix | sentence: §5, Table 4, App. C.3 | `warn_basis:D3` → p. 4 |
| REV-29 | SC-29 | S14 | R1 W16 | minor | should_fix | re_analysis: App. F.2 per-pair fractions | `warn_basis:D1` → §7 |
| REV-30 | SC-30 | S15 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-31 | SC-31 | S16 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-32 | SC-32 | S17 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-33 | SC-33 | S18 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-34 | SC-34 | S19 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-35 | SC-35 | S20 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `claim_scope_narrowing` |
| REV-36 | SC-36 | S21 | R1 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-37 | SC-37 | S22 | R2 W2 | minor | should_fix | other: Table 1 | `warn_basis:D2` → Table 1 |
| REV-38 | SC-38 | S23 | R2 W2 | minor | should_fix | other: Table 1 | `warn_basis:D2` → Table 1 |
| REV-39 | SC-39 | S24 | R2 W2 | minor | should_fix | sentence: (5) | `statement_proof_alignment` → (5) |
| REV-40 | SC-40 | S25 | R2 W3 | minor | should_fix | sentence: Contribution 3 | `warn_basis:D2` → p. 2 |
| REV-41 | SC-41 | S26 | R2 W4 | minor | should_fix | sentence: A.2, p. 7 | `warn_basis:D2` → A.2 |
| REV-42 | SC-42 | S27 | R2 W5 | minor | should_fix | sentence: Impact, A.1, A.2 | `warn_basis:D2` → p. 9 |
| REV-43 | SC-43 | S28 | R2 W6 | minor | should_fix | sentence: §2 | `warn_basis:D2` → §2 |
| REV-44 | SC-44 | S29 | R2 W6 | minor | should_fix | sentence: §2 | `warn_basis:D2` → §2 |
| REV-45 | SC-45 | S30 | R2 W7 | minor | should_fix | sentence: Impact, §5.5/Table 6 | `warn_basis:D2` → p. 9 |
| REV-46 | SC-46 | S31 | R2 W8 | minor | should_fix | sentence: A.2 | `warn_basis:D2` → A.2 |
| REV-47 | SC-47 | S32 | R2 W8 | minor | should_fix | sentence: A.2 | `warn_basis:D2` → A.2 |
| REV-48 | SC-48 | S33 | R2 W9 | minor | should_fix | other: A.2, Table 8 | `warn_basis:D2` → Table 8 |
| REV-49 | SC-49 | S34 | R2 W10 | minor | should_fix | sentence: Abstract, §3, Table 3 | `warn_basis:D2` → Abstract |
| REV-50 | SC-50 | S35 | R2 W11 | minor | should_fix | sentence: A.1, C.1, Impact | `warn_basis:D2` → A.1 |
| REV-51 | SC-51 | S36 | R2 W12 | minor | should_fix | sentence: Abstract, Thm 5.1, A.2 | `warn_basis:D2` → Abstract |
| REV-52 | SC-52 | S37 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `attribution_correction` |
| REV-53 | SC-53 | S38 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `attribution_correction` |
| REV-54 | SC-54 | S39 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `attribution_correction` |
| REV-55 | SC-55 | S40 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `attribution_correction` |
| REV-56 | SC-56 | S41 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | other: reference entry | `attribution_correction` |
| REV-57 | SC-57 | S42 | R2 Minor Issues; DA Minor C (corr.) | minor [SEVERITY-SOURCE: section-band] | should_fix | sentence: p. 14 | `attribution_correction` → p. 14 |
| REV-58 | SC-58 | S43 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `claim_scope_narrowing` |
| REV-59 | SC-59 | S44 | R2 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-60 | SC-60 | S45 | R2 Minor Issues (optional) | minor [SEVERITY-SOURCE: section-band] | consider | other: Table 1 | `attribution_correction` |
| REV-61 | SC-61 | S46 | R2 Missing Key References (optional/concurrent) | minor [SEVERITY-SOURCE: letter-fallback] | consider | other: references | `optional_extension` |
| REV-62 | SC-62 | S47 | R3 W1 | minor | should_fix | sentence: §7 | `warn_basis:D4` → §7 |
| REV-63 | SC-63 | S48 | R3 W2 | minor | should_fix | sentence: Table 9, Impact | `warn_basis:D4` → p. 9 |
| REV-64 | SC-64 | S49 | R3 W3 | minor | should_fix | re_analysis: stored samples; or sentence | `warn_basis:D4` → App. F.1 |
| REV-65 | SC-65 | S50 | R3 W4 | minor | should_fix | re_analysis: stored samples; or sentence | `warn_basis:D4` → A.1 |
| REV-66 | SC-66 | S51 | R3 W5 | minor | should_fix | sentence: Impact, A.1 | `warn_basis:D4` → p. 9 |
| REV-67 | SC-67 | S52 | R3 W6 | minor | should_fix | sentence: A.1, A.2 | `warn_basis:D4` → A.1 |
| REV-68 | SC-68 | S53 | R3 W7 | minor | should_fix | sentence: A.1 | `warn_basis:D4` → A.1 |
| REV-69 | SC-69 | S54 | R3 W7 | minor | should_fix | sentence: §6, Table 9, F.1, A.1 | `warn_basis:D4` → symbols |
| REV-70 | SC-70 | S55 | R3 W7 | minor | should_fix | sentence: §7 | `warn_basis:D4` → §7 |
| REV-71 | SC-71 | S56 | R3 W8 | minor | should_fix | sentence: §1 p. 2 | `warn_basis:D4` → p. 2 |
| REV-72 | SC-72 | S57 | R3 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `attribution_correction` |
| REV-73 | SC-73 | S58 | R3 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `attribution_correction` |
| REV-74 | SC-74 | S59 | R3 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `claim_scope_narrowing` |
| REV-75 | SC-75 | S60 | R3 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `presentation_clarity` |
| REV-76 | SC-76 | S61 | R3 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | sentence | `claim_scope_narrowing` |
| REV-77 | SC-77 | S62 | R3 Minor Issues | minor [SEVERITY-SOURCE: section-band] | consider | other: reference entry | `attribution_correction` |
| REV-78 | SC-78 | S63 | DA Minor A | minor | should_fix | sentence: Abstract, Contribution 1, §9 | `warn_basis:D3` → Abstract |
| REV-79 | SC-79 | S64 | DA Minor B | minor | should_fix | sentence: §9 | `warn_basis:D3` → §9 |
| REV-80 | SC-80 | S65 | DA Minor D vs EIC S1 (arbitrated) | minor | should_fix | sentence: Abstract | `warn_basis:D3` → Abstract |
| REV-81 | SC-81 | S66 | DA Ignored Alternatives 1 | minor [SEVERITY-SOURCE: letter-fallback] | consider | other: §8 | `optional_extension` |
| REV-82 | SC-82 | S67 | DA Ignored Alternatives 2 | minor [SEVERITY-SOURCE: letter-fallback] | consider | re_analysis: finite-ε runs | `optional_extension` |
| REV-83 | SC-83 | S68 | DA Ignored Alternatives 3 | minor [SEVERITY-SOURCE: letter-fallback] | consider | re_analysis: CIFAR-10 runs | `optional_extension` |
| REV-84 | SC-84 | S69 | DA Missing Stakeholder Perspectives | minor [SEVERITY-SOURCE: letter-fallback] | consider | section: §1 or §8 | `optional_extension` |
| REV-85 | SC-85 | S70 | DA Unexamined Premise | minor [SEVERITY-SOURCE: letter-fallback] | consider | sentence: §1 p. 2 | `claim_scope_narrowing` |

**Counts by obligation class**: must_fix 15 (R1–R15); should_fix 39; consider 31; total 85.

### Source-Traceability Checklist

> This checklist keeps the immutable source order and suggests no work order. The author records `will_address`, `wont_address` or `not_on_point` later, in the separate author-adjudication checkpoint.

- [ ] REV-1 / R1 — obligation `must_fix`: motivate the positive-prior regime with documented evidence, or reframe the blend results as properties of the regression target (EIC W1; DA M1)
- [ ] REV-2 / R2 — obligation `must_fix`: state the shared-label result and its local scope in the main text (EIC W1; DA M1)
- [ ] REV-3 / R3 — obligation `must_fix`: correct "none for three or more fields" to agree with Theorem B.7 (R1 W15 vs EIC W1, arbitrated)
- [ ] REV-4 / R4 — obligation `must_fix`: limit the practical consequences to finite-cutoff, learned-field evidence (EIC W2; DA M1)
- [ ] REV-5 / S1 — obligation `should_fix`: reduce the appendix-pointer density of the body (EIC W3)
- [ ] REV-6 / S2 — obligation `should_fix`: restate Proposition C.8 as Proposition 5.7 (EIC W4; R1)
- [ ] REV-7 / S3 — obligation `should_fix`: define v̄ and the threshold reference in Figure 1 (EIC W5)
- [ ] REV-8 / S4 — obligation `should_fix`: define profiles, ξ and faces before Contribution 2 uses them (EIC W5)
- [ ] REV-9 / R5 — obligation `must_fix`: credit Liu & Zuazua in the main text for Theorem 5.2(b) at fixed w > 0 (EIC W6; R2 W1)
- [ ] REV-10 / S5 — obligation `should_fix`: move the deployed-pipeline bridge from the Impact Statement into the body (EIC W7)
- [ ] REV-11 / S6 — obligation `consider`: remove the D, F, C notation overloads (EIC)
- [ ] REV-12 / S7 — obligation `consider`: make reference formatting consistent (EIC)
- [ ] REV-13 / S8 — obligation `consider`: use neutral script and folder names (EIC)
- [ ] REV-14 / S9 — obligation `consider`: say which §7 computations can fail (EIC)
- [ ] REV-15 / R6 — obligation `must_fix`: relabel Figure 4 (R1 W1)
- [ ] REV-16 / R7 — obligation `must_fix`: correct the scope remark on Theorem 5.4(d) and Contribution 2 (R1 W2)
- [ ] REV-17 / R8 — obligation `must_fix`: qualify the negative-guidance glossary row and record the h = 0 case (R1 W3)
- [ ] REV-18 / R9 — obligation `must_fix`: state (S1) with boundedness (R1 W4)
- [ ] REV-19 / R10 — obligation `must_fix`: prove Corollary 5.6(a) for w < 0, or restrict it (R1 W5)
- [ ] REV-20 / R11 — obligation `must_fix`: localise Lemma C.3 (R1 W6)
- [ ] REV-21 / R12 — obligation `must_fix`: fix the endpoints of Is in Proposition C.8(b) (R1 W7)
- [ ] REV-22 / R13 — obligation `must_fix`: correct the reason in Table 6 (R1 W8)
- [ ] REV-23 / R14 — obligation `must_fix`: restrict the schedule class in Figure 5(a) (R1 W9)
- [ ] REV-24 / S10 — obligation `should_fix`: cite Table 19 in the Figure 2(b) caption (R1 W10)
- [ ] REV-25 / S11 — obligation `should_fix`: add a per-run handoff-audit table (R1 W11)
- [ ] REV-26 / S12 — obligation `should_fix`: say where Assumption 1(iii) is replaced (R1 W12)
- [ ] REV-27 / R15 — obligation `must_fix`: correct the (S2) sufficient condition (R1 W13)
- [ ] REV-28 / S13 — obligation `should_fix`: narrow the "one template" claim (R1 W14 vs EIC S4, arbitrated)
- [ ] REV-29 / S14 — obligation `should_fix`: give per-pair CIFAR-10 fractions or reword (R1 W16)
- [ ] REV-30 / S15 — obligation `consider`: fix the "Thm 4.2" citation in Figure 5(a) (R1)
- [ ] REV-31 / S16 — obligation `consider`: m ≠ 0 → κ ≠ 0 (R1)
- [ ] REV-32 / S17 — obligation `consider`: B/2 → κ/2 (R1)
- [ ] REV-33 / S18 — obligation `consider`: correct the slope in App. B.3 (R1)
- [ ] REV-34 / S19 — obligation `consider`: correct the w-set of the second example in App. B.3 (R1)
- [ ] REV-35 / S20 — obligation `consider`: add the Proposition D.1(b) hypotheses in §1 (R1)
- [ ] REV-36 / S21 — obligation `consider`: replace "regular" in Table 9 (R1)
- [ ] REV-37 / S22 — obligation `should_fix`: weighted centres in the shared-label cells of Table 1 (R2 W2)
- [ ] REV-38 / S23 — obligation `should_fix`: split the identifying three-field cell of Table 1 (R2 W2)
- [ ] REV-39 / S24 — obligation `should_fix`: state (5) for real weights (R2 W2)
- [ ] REV-40 / S25 — obligation `should_fix`: state the margin of Theorem 5.2(c) precisely (R2 W3)
- [ ] REV-41 / S26 — obligation `should_fix`: qualify the composition novelty against Bradley et al. (R2 W4)
- [ ] REV-42 / S27 — obligation `should_fix`: credit prior evidence of guidance concentration (R2 W5)
- [ ] REV-43 / S28 — obligation `should_fix`: regroup Garipov et al. (R2 W6)
- [ ] REV-44 / S29 — obligation `should_fix`: add the positive-prior qualifier to the product-of-experts clause (R2 W6)
- [ ] REV-45 / S30 — obligation `should_fix`: specify the negative-prompt recipe (R2 W7)
- [ ] REV-46 / S31 — obligation `should_fix`: cite LogDiff (R2 W8)
- [ ] REV-47 / S32 — obligation `should_fix`: cite Signed Rectified Flow (R2 W8)
- [ ] REV-48 / S33 — obligation `should_fix`: credit Baptista et al. Theorem 4.3 (R2 W9)
- [ ] REV-49 / S34 — obligation `should_fix`: "label-conditional" terminology (R2 W10)
- [ ] REV-50 / S35 — obligation `should_fix`: state the latent-code assumption (R2 W11)
- [ ] REV-51 / S36 — obligation `should_fix`: time-independent priors in Theorem 5.1 and the abstract (R2 W12)
- [ ] REV-52 / S37 — obligation `consider`: Pierret et al. Theorem 8 and the Laguerre wording (R2)
- [ ] REV-53 / S38 — obligation `consider`: credit Wan et al. on p. 1 (R2)
- [ ] REV-54 / S39 — obligation `consider`: describe Kim et al. Theorem 3 accurately (R2)
- [ ] REV-55 / S40 — obligation `consider`: attribute the uniform bound to App. C.1 (R2)
- [ ] REV-56 / S41 — obligation `consider`: version note for Jiang & Ma (R2)
- [ ] REV-57 / S42 — obligation `should_fix`: correct the over-credit in the Appendix A preamble (R2; DA Minor C)
- [ ] REV-58 / S43 — obligation `consider`: qualify "formal guarantees come from private training" (R2)
- [ ] REV-59 / S44 — obligation `consider`: guidance 7.5 is w = 6.5 (R2)
- [ ] REV-60 / S45 — obligation `consider`: optional note in the positive-prior cells of Table 1 (R2)
- [ ] REV-61 / S46 — obligation `consider`: optional and concurrent references (R2)
- [ ] REV-62 / S47 — obligation `should_fix`: thresholds, FPRs and polarity in §7 (R3 W1)
- [ ] REV-63 / S48 — obligation `should_fix`: name the access model for leaks and the odd cycle (R3 W2)
- [ ] REV-64 / S49 — obligation `should_fix`: control or qualify for the supplied half (R3 W3)
- [ ] REV-65 / S50 — obligation `should_fix`: measure or reword "neither ranking transfers" (R3 W4)
- [ ] REV-66 / S51 — obligation `should_fix`: per-query qualifier and chosen-query worst case (R3 W5)
- [ ] REV-67 / S52 — obligation `should_fix`: cite the reconstruction literature (R3 W6)
- [ ] REV-68 / S53 — obligation `should_fix`: "extraction criterion" throughout (R3 W7)
- [ ] REV-69 / S54 — obligation `should_fix`: disambiguate δ and ε (R3 W7)
- [ ] REV-70 / S55 — obligation `should_fix`: "SSCD copy" for the thresholded sense (R3 W7)
- [ ] REV-71 / S56 — obligation `should_fix`: scope the §1 attribution to deterministic samplers (R3 W8)
- [ ] REV-72 / S57 — obligation `consider`: Carlini et al. trained on halves (R3)
- [ ] REV-73 / S58 — obligation `consider`: Somepalli SD 1.4 defaults (R3)
- [ ] REV-74 / S59 — obligation `consider`: "instantiates its threat model" (R3)
- [ ] REV-75 / S60 — obligation `consider`: name the SSCD checkpoint (R3)
- [ ] REV-76 / S61 — obligation `consider`: state the ratio in A.4 (R3)
- [ ] REV-77 / S62 — obligation `consider`: Pizzi et al. at CVPR 2022 (R3)
- [ ] REV-78 / S63 — obligation `should_fix`: "affine" or "summing to one" in the statements of the sign rule (DA Minor A)
- [ ] REV-79 / S64 — obligation `should_fix`: narrow the Conclusion's deployed-pipeline sentence (DA Minor B)
- [ ] REV-80 / S65 — obligation `should_fix`: add "as t → 1 at fixed h" to the abstract (DA Minor D vs EIC S1, arbitrated)
- [ ] REV-81 / S66 — obligation `consider`: stochastic samplers (DA)
- [ ] REV-82 / S67 — obligation `consider`: finite-cutoff fractions near wc for large B (DA)
- [ ] REV-83 / S68 — obligation `consider`: global bandwidth on CIFAR-10 (DA)
- [ ] REV-84 / S69 — obligation `consider`: guidance for shared-label practitioners and auditors (DA)
- [ ] REV-85 / S70 — obligation `consider`: recombination, not generalisation, in the framing (DA)

### Response Letter Template

Respond to every roadmap item in the format of `templates/revision_response_template.md`, keyed to the transport references above.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary (EIC)
- Recommendation: Major Revision | Confidence: 4 (venue fit, originality, significance and structure; did not check proofs or numerics)
- Contract scores: D5 = warn, D6 = warn; D1–D4 not_assessed (ineligible).
- Key Point: The question fits ICML, the delta over Jiang & Ma and Liu & Zuazua is stated, and the claims keep their qualifiers. The case for significance is thin: the blend results live in a regime with no documented use (W1), transfer to trained samplers holds only under oracle conditions (W2), and the 8-page body leans heavily on the appendix and the Impact Statement (W3–W7).

### Reviewer 1 (Methodology) Summary
- Recommendation: Minor Revision | Confidence: 4 (proofs in focus checked line by line; certified bounds and one-dimensional tables rerun; CIFAR-10 and trained networks not rerun)
- Contract scores: D1 = warn, D3 = warn.
- Key Point: The template lemmas, Theorems 5.2–5.4, Proposition 5.5 and the critical case are correct, and the certified numbers reproduce to the printed digits (44 receipts: 40 consistent, 4 not computable, 0 mismatches). Sixteen minor findings concern proof steps the reader must reconstruct (Corollary 5.6(a) for w < 0, the localisation of Lemma C.3, the hypotheses of (S1) and (S2)) and figures, tables and remarks that state correct theorems too broadly or narrowly. R1 supplies the closing arguments for two of these.

### Reviewer 2 (Domain) Summary
- Recommendation: Minor Revision | Confidence: 4 (domain statements, cited results and closed forms checked; appendix proofs not checked line by line)
- Contract scores: D2 = warn.
- Key Point: The closed forms, identity (5), the CFG and VP translations and wc = 1/sinh²B are correct, and the exact field is kept apart from networks. Twelve minor credit and precision points remain: Liu & Zuazua for Theorem 5.2(b), "with jumps", Bradley et al., guidance-concentration precedents, the Garipov grouping, the negative-prompt recipe, LogDiff and Signed Rectified Flow, Baptista et al. Theorem 4.3, "conditional", the latent-code assumption, and time-independent priors.

### Reviewer 3 (Perspective) Summary
- Recommendation: Minor Revision | Confidence: 4 (privacy, membership-inference and copy-detection remit; no claim about the proofs)
- Contract scores: D4 = warn.
- Key Point: The privacy readings of the exact field are correct and well fenced, and the replication instruments are calibrated on held-out non-members. The gaps are in communication: thresholds and polarity are appendix-only, the access model is unnamed, the whole-image tests are confounded by the supplied half, one non-transfer claim is unmeasured, the worst-case exposure is omitted from the Impact Statement, and the mixture-reconstruction literature is not cited.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Contract scores: D3 = warn.
- Key Challenge: No unresolved Critical challenge; the CRITICAL table is empty. The single Major finding, M1, is a so-what challenge: the significance claims reach beyond any regime in which the atom-versus-blend distinction is shown to be visible. It corroborates EIC W1/W2 and is an unscored input to D6. The central chain was verified. Four minor loose links (A–D) and several ignored alternatives were noted.

### Appendix: Full Reviewer Reports

The five complete Phase 2 reports are in the work folder. They are not reproduced here.
- Journal-Fit Reviewer (`eic`, EIC): `docs/review/paperA_panel_2026-12-18_icml/work/eic.phase2.md` (seat card `card_eic.md`)
- Reviewer 1 (`methodology`, R1): `docs/review/paperA_panel_2026-12-18_icml/work/methodology.phase2.md` (seat card `card_methodology.md`; includes 44 arithmetic receipts)
- Reviewer 2 (`domain`, R2): `docs/review/paperA_panel_2026-12-18_icml/work/domain.phase2.md` (seat card `card_domain.md`)
- Reviewer 3 (`perspective`, R3): `docs/review/paperA_panel_2026-12-18_icml/work/perspective.phase2.md` (seat card `card_perspective.md`)
- Devil's Advocate (`da`, DA): `docs/review/paperA_panel_2026-12-18_icml/work/da.phase2.md` (no seat card)

---

## Part 4: Synthesis Working Record

### 4.1 Step 1a — Reviewer Summary Matrix

| Dimension | Journal-Fit Reviewer (EIC) | R1 (Methodology) | R2 (Domain) | R3 (Perspective) | DA (not in consensus count) |
|---|---|---|---|---|---|
| Overall Recommendation | Major Revision | Minor Revision | Minor Revision | Minor Revision | N/A — findings only |
| Confidence / scope disclosure | 4; no proofs or numerics checked | 4; proofs in focus and certified numerics checked; trained networks not rerun | 4; appendix proofs not checked line by line | 4; privacy remit; proofs taken as stated | per-finding only (M1: 3; Minor A–D: 5, 4, 3, 4) |
| Contract scores (eligible only) | D5 warn; D6 warn | D1 warn; D3 warn | D2 warn | D4 warn | D3 warn |
| Key Strengths | S1 claims scoped as proved; S2 delta stated; S3 sharp structural results; S4 readable proof structure; S5 well-posed question; S6 Table 1 and Figure 1 | S1 template lemmas; S2 Lyapunov–Perron spectral criterion; S3 critical case closed; S4 sign rule; S5 certified bounds reproduce; S6 one-dimensional tables reproduce; S7 honest labelling | S1 score sum versus product; S2 guided-target caveat and translations; S3 CFG regime placement; S4 threshold checks out; S5 exact versus trained kept apart; S6 versions pinned | S1 target versus samplers; S2 atomless is not safe; S3 membership/DP translation; S4 non-member controls; S5 calibrated glossary; S6 proportionate dual use | central chain verified; separation of target and network; explicit scope |
| Key Weaknesses | W1–W7 (→ Step 1b) | W1–W16 (→ Step 1b) | W1–W12 (→ Step 1b) | W1–W8 (→ Step 1b) | M1; Minor A–D; Ignored Alternatives; Stakeholders; Premise (→ Step 1b) |
| # of Questions | 5 | 4 | 6 | 4 | 0 |
| # of Minor Issues | 4 | 8 | 9 | 7 | 4 (Minor A–D) |

### 4.2 Step 1b — Weakness Sub-Claim Register and Position Inventory

There is one row per sub-claim and non-silent reviewer position. The last column names the non-DA seats that are `not-mentioned` (silent) on the sub-claim. Silence is neither agreement nor opposition. Severity and confidence are transported. Rows from Minor Issues lists use the section band and the seat's report-level confidence (EIC, R1, R2 and R3 all 4).

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence | silent (non-DA) |
|---|---|---|---|---|---|---|---|
| SC-1 | EIC W1 (regime motivation) | EIC | raised | W1; text: §1, p. 1 "we know of no deployed pipeline …" | major | 4 | R1, R2, R3 |
| SC-1 | EIC W1 | DA | corroborated (not counted) | M1; same anchor | major | 3 | — |
| SC-2 | EIC W1 (no global shared-label result; appendix-only) | EIC | raised | W1 stronger option; Q3 | major | 4 | R1, R2, R3 |
| SC-2 | EIC W1 | DA | corroborated (not counted) | M1; text: p. 8, Sec. 9 "for shared labels we have only local results" | major | 3 | — |
| SC-3 | EIC W1 ("nothing for three or more fields") | EIC | raised | W1; Q3 | major | 4 | R2, R3 |
| SC-3 | EIC W1 | R1 | disputed | W15; text: Section 9 (p. 8) "… none for three or more fields" — Thm B.7 covers (22) for any K | minor | 4 | — |
| SC-3 | EIC W1 | DA | corroborated premise (not counted) | M1 "none for three or more fields" | major | 3 | — |
| SC-4 | EIC W2 (transfer evidence narrow; practical claims) | EIC | raised | W2; table: Table 2, p. 8 | major | 4 | R1, R2, R3 |
| SC-4 | EIC W2 | DA | corroborated (not counted) | M1; text: p. 7, Sec. 6 "does not survive regular approximation" | major | 3 | — |
| SC-5 | EIC W3 (appendix dependence) | EIC | raised | W3; text: §1 p. 2, §5.1 p. 4 | minor | 4 | R1, R2, R3 |
| SC-6 | EIC W4 (Prop 5.7 / C.8 numbering) | EIC | raised | W4; text: App. C.8 p. 65 vs p. 14 | minor | 5 | R2, R3 |
| SC-6 | EIC W4 | R1 | corroborated | Minor Issues bullet 1 (p. 65) | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | — |
| SC-7 | EIC W5 (Figure 1 notation) | EIC | raised | W5; figure: Figure 1 (c), p. 2 | minor | 5 | R1, R2, R3 |
| SC-8 | EIC W5 (profile/face terms before definition) | EIC | raised | W5; Contribution 2 p. 2, §1 p. 3 | minor | 5 | R1, R2, R3 |
| SC-9 | EIC W6 (Liu & Zuazua overlap appendix-only) | EIC | raised | W6; text: App. C.1, p. 37 | minor | 4 | R1, R3 |
| SC-9 | EIC W6 | R2 | corroborated | W1; text: §5.2, Theorem 5.2(b), p. 5 | minor | 5 | — |
| SC-10 | EIC W7 (Impact Statement carries argument) | EIC | raised | W7; text: Impact Statement, p. 9 | minor | 4 | R1, R2, R3 |
| SC-11 | EIC Minor Issues (D, F, C overloads) | EIC | raised | Minor Issues 1 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | R1, R2, R3 |
| SC-12 | EIC Minor Issues (reference format) | EIC | raised | Minor Issues 2 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | R1, R2, R3 |
| SC-13 | EIC Minor Issues (internal names) | EIC | raised | Minor Issues 3 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | R1, R2, R3 |
| SC-14 | EIC Minor Issues (§7 opening) | EIC | raised | Minor Issues 4 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | R1, R2, R3 |
| SC-15 | R1 W1 (Figure 4 labels) | R1 | raised | W1; figure: Figure 4 (p. 23) | minor | 5 | EIC, R2, R3 |
| SC-16 | R1 W2 (scope remark vs Step 2) | R1 | raised | W2; text: App. C p. 57 vs p. 62 | minor | 5 | EIC, R2, R3 |
| SC-16 | R1 W2 | DA | compatible reading (not counted) | D3 Assessment: "the spectral test is labelled exact only for the central profile of symmetric configurations" | — | — | — |
| SC-17 | R1 W3 (negative-guidance glossary row) | R1 | raised | W3; text: Table 3 (p. 14), App. B.3 (p. 32) | minor | 4 | EIC, R2, R3 |
| SC-18 | R1 W4 ((S1) boundedness) | R1 | raised | W4; text: §5 template p. 4; Lemma C.2 p. 40 | minor | 5 | EIC, R2, R3 |
| SC-19 | R1 W5 (Cor 5.6(a) range) | R1 | raised | W5; text: Cor 5.6(a), Thm C.14, p. 69 | minor | 4 | EIC, R2, R3 |
| SC-20 | R1 W6 (Lemma C.3 localisation) | R1 | raised | W6; text: remark p. 56; Lemma C.3 p. 40 | minor | 4 | EIC, R2, R3 |
| SC-21 | R1 W7 (Prop C.8(b) endpoints) | R1 | raised | W7; text: Prop C.8(b), p. 65 | minor | 5 | EIC, R2, R3 |
| SC-22 | R1 W8 (Table 6 reason) | R1 | raised | W8; table: Table 6 (p. 24) | minor | 5 | EIC, R2, R3 |
| SC-23 | R1 W9 (Figure 5(a) schedules) | R1 | raised | W9; figure: Figure 5(a) (p. 25) | minor | 5 | EIC, R2, R3 |
| SC-24 | R1 W10 (Fig 2(b) caption table) | R1 | raised | W10; figure: Figure 2(b) caption (p. 6) | minor | 5 | EIC, R2, R3 |
| SC-25 | R1 W11 (handoff totals) | R1 | raised | W11; text: App. F.2 (p. 89) | minor | 3 | EIC, R2, R3 |
| SC-26 | R1 W12 (Assumption 1(iii)) | R1 | raised | W12; text: Table 1 caption p. 3 vs Assumption 1 p. 4 | minor | 5 | EIC, R2, R3 |
| SC-27 | R1 W13 ((S2) condition vacuous) | R1 | raised | W13; text: App. A.3 (p. 21) | minor | 5 | EIC, R2, R3 |
| SC-28 | R1 W14 (template reach) | R1 | raised | W14; text: §5 (p. 4), Table 4 caption (p. 15) | minor | 4 | R2, R3 |
| SC-28 | R1 W14 | EIC | disputed (implicit, via strength) | S4; text: §5, p. 4 "All results of this section follow one two-step template" | — (strength; no severity) | — | — |
| SC-29 | R1 W16 (CIFAR per-pair) | R1 | raised | W16; text: §7 (p. 8), App. F.2 (p. 78) | minor | 4 | EIC, R2, R3 |
| SC-30 | R1 Minor Issues ("Thm 4.2") | R1 | raised | Minor Issues 2 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-31 | R1 Minor Issues (m → κ) | R1 | raised | Minor Issues 3 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-32 | R1 Minor Issues (B/2 → κ/2) | R1 | raised | Minor Issues 4 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-33 | R1 Minor Issues (slope in B.3) | R1 | raised | Minor Issues 5 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-34 | R1 Minor Issues (w-set in B.3) | R1 | raised | Minor Issues 6 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-35 | R1 Minor Issues (Prop D.1 hypotheses in §1) | R1 | raised | Minor Issues 7 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-36 | R1 Minor Issues ("regular" in Table 9) | R1 | raised | Minor Issues 8 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R2, R3 |
| SC-37 | R2 W2(a) (shared-label cells vs B.7) | R2 | raised | W2; table: Table 1, p. 3 | minor | 5 | EIC, R1, R3 |
| SC-38 | R2 W2(b) (identifying three-field cell) | R2 | raised | W2; table: Table 1, p. 3 | minor | 5 | EIC, R1, R3 |
| SC-39 | R2 W2(c) ((5) for real weights) | R2 | raised | W2; equation (5) | minor | 5 | EIC, R1, R3 |
| SC-40 | R2 W3 ("with jumps") | R2 | raised | W3; text: Contribution 3, p. 2 | minor | 4 | EIC, R1, R3 |
| SC-41 | R2 W4 (Bradley et al.) | R2 | raised | W4; text: App. A.2, p. 19 | minor | 4 | EIC, R1, R3 |
| SC-42 | R2 W5 (concentration precedents) | R2 | raised | W5; text: Impact Statement, p. 9 | minor | 5 | EIC, R1, R3 |
| SC-43 | R2 W6(a) (Garipov grouping) | R2 | raised | W6; text: §2, p. 3 | minor | 4 | EIC, R1, R3 |
| SC-44 | R2 W6(b) (product-of-experts qualifier) | R2 | raised | W6; text: §2, p. 3 | minor | 4 | EIC, R1, R3 |
| SC-45 | R2 W7 (negative-prompt recipe) | R2 | raised | W7; text: Impact Statement, p. 9 | minor | 4 | EIC, R1, R3 |
| SC-46 | R2 W8(a) (LogDiff) | R2 | raised | W8; absence: §2, App. A.2 | minor | 3 | EIC, R1, R3 |
| SC-47 | R2 W8(b) (Signed Rectified Flow) | R2 | raised | W8; absence: §2, App. A.2 | minor | 3 | EIC, R1, R3 |
| SC-48 | R2 W9 (Baptista Thm 4.3) | R2 | raised | W9; absence: App. A.2, Table 8 | minor | 5 | EIC, R1, R3 |
| SC-49 | R2 W10 ("conditional") | R2 | raised | W10; text: Abstract, p. 1 | minor | 3 | EIC, R1, R3 |
| SC-50 | R2 W11 (latent codes) | R2 | raised | W11; text: App. A.1, p. 16 | minor | 3 | EIC, R1, R3 |
| SC-51 | R2 W12 (time-independent priors) | R2 | raised | W12; text: App. A.2, p. 18 | minor | 4 | EIC, R1, R3 |
| SC-52 | R2 Minor Issues (Pierret) | R2 | raised | Minor Issues 1 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-53 | R2 Minor Issues (Wan et al. on p. 1) | R2 | raised | Minor Issues 2 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-54 | R2 Minor Issues (Kim et al.) | R2 | raised | Minor Issues 3 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-55 | R2 Minor Issues (Jiang & Ma uniform bound) | R2 | raised | Minor Issues 4 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-56 | R2 Minor Issues (Jiang & Ma v3) | R2 | raised | Minor Issues 5 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-57 | R2 Minor Issues (App. A preamble over-credit) | R2 | raised | Minor Issues 6; text: p. 14 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-57 | R2 Minor Issues | DA | corroborated (not counted) | Minor C; text: p. 14, App. A | minor | 3 | — |
| SC-58 | R2 Minor Issues (private-training sentence) | R2 | raised | Minor Issues 7 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-59 | R2 Minor Issues (guidance 7.5) | R2 | raised | Minor Issues 8 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-60 | R2 Minor Issues (optional Table 1 note) | R2 | raised | Minor Issues 9 ("Optional") | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-61 | R2 Missing Key References (optional/concurrent) | R2 | raised | Missing Key References | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R3 |
| SC-62 | R3 W1 (thresholds appendix-only) | R3 | raised | W1; text: §7, p. 8 | minor | 5 | EIC, R1, R2 |
| SC-63 | R3 W2 (access model) | R3 | raised | W2; text: Impact Statement, p. 9 | minor | 4 | EIC, R1, R2 |
| SC-64 | R3 W3 (supplied half) | R3 | raised | W3; text: App. F.1, pp. 73–74 | minor | 4 | EIC, R1, R2 |
| SC-65 | R3 W4 (ranking transfer unmeasured) | R3 | raised | W4; text: App. A.1, p. 17 | minor | 4 | EIC, R1, R2 |
| SC-66 | R3 W5 (worst-case exposure) | R3 | raised | W5; text: Impact Statement, p. 9 | minor | 5 | EIC, R1, R2 |
| SC-67 | R3 W6 (reconstruction literature) | R3 | raised | W6; absence: A.1, A.2, Impact Statement | minor | 4 | EIC, R1, R2 |
| SC-68 | R3 W7(a) ("ratio criterion" alias) | R3 | raised | W7; text: App. A.1, p. 17 | minor | 5 | EIC, R1, R2 |
| SC-69 | R3 W7(b) (δ, ε overloads) | R3 | raised | W7 | minor | 5 | EIC, R1, R2 |
| SC-70 | R3 W7(c) ("copy" senses) | R3 | raised | W7 | minor | 5 | EIC, R1, R2 |
| SC-71 | R3 W8 (§1 attribution scope) | R3 | raised | W8; text: §1, p. 2 | minor | 3 | EIC, R1, R2 |
| SC-71 | R3 W8 | DA | compatible observation (not counted) | Observations, bullet 2 ("For a deterministic sampler this follows …") | — (non-defect) | — | — |
| SC-72 | R3 Minor Issues (Carlini halves) | R3 | raised | Minor Issues 1 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R2 |
| SC-73 | R3 Minor Issues (Somepalli defaults) | R3 | raised | Minor Issues 2 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R2 |
| SC-74 | R3 Minor Issues (threat model wording) | R3 | raised | Minor Issues 3 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R2 |
| SC-75 | R3 Minor Issues (SSCD checkpoint) | R3 | raised | Minor Issues 4 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R2 |
| SC-76 | R3 Minor Issues (ratio in A.4) | R3 | raised | Minor Issues 5 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R2 |
| SC-77 | R3 Minor Issues (Pizzi CVPR) | R3 | raised | Minor Issues 6 | minor [SEVERITY-SOURCE: section-band] | 4 [CONFIDENCE-SOURCE: report-level] | EIC, R1, R2 |
| SC-78 | DA Minor A (sign rule "summing to one") | DA | raised | Minor A; text: p. 1 Abstract; p. 7 Prop. 5.5 | minor | 5 | EIC, R1, R2, R3 |
| SC-79 | DA Minor B (Conclusion vs §1 on positive priors) | DA | raised | Minor B; text: p. 8 Sec. 9; p. 1; p. 9 | minor | 4 | EIC, R1, R2, R3 |
| SC-80 | DA Minor D (abstract limit qualifier) | DA | raised | Minor D; text: p. 1 Abstract; p. 8 Sec. 9 | minor | 4 | R1, R2, R3 |
| SC-80 | DA Minor D | EIC | disputed (implicit, via strength) | S1; Title & Abstract ("keeps every qualifier") | — (strength; no severity) | — | — |
| SC-81 | DA Ignored Alternatives 1 (stochastic samplers) | DA | raised | Ignored Alternatives 1 | minor [SEVERITY-SOURCE: letter-fallback] | not stated | EIC, R1, R2, R3 |
| SC-82 | DA Ignored Alternatives 2 (finite cutoff near wc) | DA | raised | Ignored Alternatives 2 | minor [SEVERITY-SOURCE: letter-fallback] | not stated | EIC, R1, R2, R3 |
| SC-83 | DA Ignored Alternatives 3 (global bandwidth) | DA | raised | Ignored Alternatives 3 | minor [SEVERITY-SOURCE: letter-fallback] | not stated | EIC, R1, R2, R3 |
| SC-84 | DA Missing Stakeholder Perspectives | DA | raised | Missing Stakeholder Perspectives | minor [SEVERITY-SOURCE: letter-fallback] | not stated | EIC, R1, R2, R3 |
| SC-85 | DA Unexamined Premise (recombination vs generalisation) | DA | raised | Unexamined Premise | minor [SEVERITY-SOURCE: letter-fallback] | not stated | EIC, R1, R2, R3 |

Decomposition notes:
- R1 W15 is not a separate sub-claim. It is R1's `disputed` position on SC-3. Its remedy is carried by REV-3.
- No sub-claim was created that a seat did not raise.
- EIC's Questions and R1–R3's Questions for Authors are not counted as weaknesses.
- DA Strongest Counter-Argument restates M1 and creates no further sub-claim.
- DA Observations are labelled "Non-Defects" by the DA and create no sub-claim. Observation 2 is recorded as a compatible position on SC-71.
- R3's Detailed Comments and Cross-Disciplinary Reading Recommendations restate W2, W3, W4 and W6 or are offered as opportunities. They create no further sub-claim.

### 4.3 Step 2 — Dispositions (denominator = 4 non-DA seats)

| Sub-claims | agree | conflict | silent | Disposition |
|---|---|---|---|---|
| SC-3 | 1 (EIC) | 1 (R1) | 2 | [SPLIT] → arbitration record A |
| SC-28 | 1 (R1) | 1 (EIC) | 2 | [SPLIT] → arbitration record B |
| SC-6 | 2 (EIC, R1) | 0 | 2 | corroborated finding |
| SC-9 | 2 (EIC, R2) | 0 | 2 | corroborated finding |
| SC-1, SC-2, SC-4 | 1 (EIC) | 0 | 3 | single-reviewer finding (DA M1 corroborates; not counted) |
| SC-5, SC-7, SC-8, SC-10, SC-11, SC-12, SC-13, SC-14 | 1 (EIC) | 0 | 3 | single-reviewer finding |
| SC-15 to SC-27, SC-29 to SC-36 | 1 (R1) | 0 | 3 | single-reviewer finding (SC-16: DA compatible reading recorded) |
| SC-37 to SC-56, SC-58 to SC-61 | 1 (R2) | 0 | 3 | single-reviewer finding |
| SC-57 | 1 (R2) | 0 | 3 | single-reviewer finding (DA Minor C corroborates; not counted) |
| SC-62 to SC-77 | 1 (R3) | 0 | 3 | single-reviewer finding (SC-71: DA compatible observation recorded) |
| SC-78, SC-79, SC-81 to SC-85 | 0 | 0 | 4 | DA-only finding (outside the consensus count) |
| SC-80 | 0 | 1 (EIC) | 3 | DA-only finding with a non-DA contrary position → arbitration record C (not a SPLIT, since agree = 0 among non-DA seats) |

CONSENSUS-4: none. CONSENSUS-3: none. DA-CRITICAL: none.

### 4.4 Step 3 — Arbitration Records

**Record A — SC-3 (existence disagreement on a factual premise).**
- EIC side: in the shared-label regime the paper has "nothing for three or more fields" (W1), so a three-field statement should be sought (Q3).
- R1 side: Theorem B.7 is stated for (22), K conditions plus the unconditional field, for any K, so a local result for three or more fields exists (W15).
- Evidence check: the manuscript defines (22) as v = (1 + w) Σ_k λ_k v_{p_k} − w v_{p_u}. The setting of Theorem B.7 is "(22) with pairwise disjoint supports S_k (as for class labels)", with no bound on K. The sentence in §9 (p. 8) reads "for shared labels we have only local results, none for three or more fields".
- Result: R1 upheld, on evidence and on expertise (scope of a theorem). The roadmap item (REV-3 / R3, must_fix) corrects the sentence. EIC's surviving concern, that the shared-label regime has no global result, stays in SC-2 / R2. The DA's use of the same premise in M1 is superseded on this point only.

**Record B — SC-28 (existence disagreement; a strength against a weakness).**
- R1 side: the claim that the template is universal overstates its reach (W14).
- EIC side: S4 credits that one template "organises every result of Section 5".
- Evidence check: Remark B.6 reads "The template (S1) of Section 5, whose limits lie in C′, is specific to positive priors". Section 5 (p. 4) reads "All results of this section follow one two-step template".
- Result: R1 upheld, on evidence and on expertise (proof structure). EIC disclosed that it did not check proofs. The roadmap item is REV-28 / S13 (should_fix; no result is affected). EIC's strength survives for the null-set results with positive priors.

**Record C — SC-80 (DA finding against an EIC strength; outside the consensus count).**
- DA side: the reweighting sentence of the abstract lacks "as t → 1 at fixed h", and the non-uniformity in h cannot be recovered from the abstract (Minor D).
- EIC side: S1 and Title & Abstract say the abstract keeps every qualifier, including t → 1 at fixed h.
- Evidence check: the abstract contains "endpoints of the deterministic flow" and no "t → 1" or "fixed h". The Conclusion contains "only reweight the training examples as t → 1 at fixed h".
- Result: the DA is upheld on the text. The roadmap item is REV-80 / S65 (should_fix, minor as rated). EIC's general strength on claim scoping is otherwise unaffected.

**Noted, no conflict.** SC-16: the DA's reading of the labelling of Theorem 5.4 as cautious and R1's finding that the remark understates Step 2 are compatible, since neither finds an overstatement. SC-71: DA Observation 2 assumes the deterministic-sampler scope that R3 W8 asks to be written into the sentence.

**Recommendation-level spread.** EIC recommends Major and R1–R3 Minor. This is a perspective and severity difference at the level of the overall recommendation. No non-DA seat disputes SC-1, SC-2 or SC-4. The difference is not arbitrated, because under the sprint contract the decision is computed from dimension scores (editorial_decision_standards.md §0). It is preserved here as stated dissent on overall weight.

**Unresolved disputes**: none. Every recorded conflict was resolvable on the manuscript text.

**Surface-form parity**: each arbitration above was decided by quoting manuscript text, not by the register or specificity of a seat's prose. No sub-claim was marked unevaluable.

### 4.5 Sprint Arithmetic

**Pre-check.** Panel size 5 of 5, with all reports usable. Contract roles bind as follows: EIC→`eic`, R1→`methodology`, R2→`domain`, R3→`perspective`, DA→`da`. Every card scores only its eligible dimensions and gives `not_assessed` for the rest. There are no abstentions. The unbound criteria run is disclosed by all five cards (see Calibration Resolution). The dispatching session ran the arithmetic-receipt gate: 44 receipts, 0 mismatches.

**Step 1 — role-scoped matrix (per dimension).**

| Dim | Name | Priority | Eligible roles | Assessed eligible scores | Excluded (ineligible `not_assessed`) | n | Worst | Fatal declared |
|---|---|---|---|---|---|---|---|---|
| D1 | methodology_rigor | mandatory | methodology | R1 = warn | EIC, R2, R3, DA | 1 | warn | no |
| D2 | domain_accuracy | mandatory | domain | R2 = warn | EIC, R1, R3, DA | 1 | warn | no |
| D3 | argumentative_coherence | mandatory | da, methodology | DA = warn; R1 = warn | EIC, R2, R3 | 2 | warn | no |
| D4 | cross_disciplinary_relevance | high | perspective | R3 = warn | EIC, R1, R2, DA | 1 | warn | no |
| D5 | writing_and_structure | normal | eic | EIC = warn | R1, R2, R3, DA | 1 | warn | no |
| D6 | venue_fit_and_contribution | mandatory | eic | EIC = warn | R1, R2, R3, DA | 1 | warn | no |

Every dimension has at least one eligible assessed seat, so no `DIMENSION-UNASSESSED` abort.

**Step 2 — failure conditions (each expression parsed against §9).**

| ID | Severity | Quantifier | Expression | §9 pattern | Per-dimension evaluation | Dimension quantifier | Fired |
|---|---|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block | 6 (fatal, mandatory scope) | D1, D2, D3, D6: no assessed eligible seat declared a fatal block → all false | any | false |
| F2 | 90 | any | any mandatory dimension scores 'block' | 1 | D1 warn, D2 warn, D3 warn/warn, D6 warn: no seat scores block → all false | any | false |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse | 2 | D1: n = 1, owner R1 warn → true. D2: n = 1, owner R2 warn → true. D3: n = 2, both seats needed, DA warn and R1 warn → true. D6: n = 1, owner EIC warn → true | two or more: 4 true ≥ 2 | **true** |
| F4 | 60 | any | any high-priority dimension scores 'block' | 1 | D4: R3 warn → false | any | false |
| F5 | 40 | any | any dimension scores 'warn' or worse | 7 | D1–D6: each has ≥ 1 seat at warn → all true | any | **true** |
| F0 | 10 | all | every dimension scores 'pass' | 9 | D1–D6: no dimension has all seats at pass → all false | every | false |

Every expression was recognised, so no `EXPRESSION-UNRECOGNISED` abort.

**Step 3 — precedence.** The fired conditions are F3 (severity 70; action major revision) and F5 (severity 40; action minor revision). The highest severity is F3, with no tie. The selected action is major revision. It is emitted once, in the Decision section of Part 1, together with the per-dimension verdicts, the list of fired conditions and the empty Devil's Advocate CRITICAL adjudication list. The audit lines are not repeated elsewhere.

**Markers emitted**: none. There was no abort (`PANEL-SHRUNK`, `DIMENSION-UNASSESSED` or `EXPRESSION-UNRECOGNISED`) and no `DA-CRITICAL-VS-ACCEPT` escalation, because the decision is not Accept and there are no DA CRITICAL IDs. No cross-model marker was emitted, because the check is inactive.

**Forbidden-operation check.** No averaging or voting within a dimension; the majority quantifier was applied only where F3 requests it. No fired action was softened. No substitute scores were made. No ineligible seat voted. Confidence values were not used in any count, disposition or arbitration.

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Alesiani, F. et al. (2026) "Logical Guidance for the Exact Composition of Diffusion Models" arXiv:2602.05549 | Found in an index |
| R2 | 2 | Liao, R. et al. (2026) "Signed Rectified Flow: Negativity-Controlled Generation" arXiv:2607.18516 | Found in an index |
| R2 | 3 | Rombach, R. et al. (2022) "High-Resolution Image Synthesis with Latent Diffusion Models" arXiv:2112.10752 | Found in an index |
| R2 | 4 | Lyu, Y. et al. (2025) "Resolving Memorization in Empirical Diffusion Model for Manifold Data in High-Dimensional Spaces" arXiv:2505.02508 | Found in an index |
| R2 | 5 | Li, S. et al. (2024) "A Good Score Does not Lead to A Good Generative Model" arXiv:2401.04856 | Found in an index |
| R2 | 6 | Gabriel, F. et al. (2025) "Kernel-Smoothed Scores for Denoising Diffusion: A Bias-Variance Study" arXiv:2505.22841 | Found in an index |
| R2 | 7 | Biccari, U. et al. (2026) "Late-Time Dynamics of Flow Matching: Distance Geometry and Learning" arXiv:2611.27653 | Found in an index |
| R2 | 8 | Gerhartz, G. et al. (2026) "Logical Guidance of Stochastic Interpolants" arXiv:2610.38648 | Found in an index |
| R2 | 9 | Cheng, W. et al. (2026) "Privacy Accounting for Empirical Denoisers" arXiv:2610.27710 | Found in an index |
| R2 | 10 | Pfrommer, D. et al. (2026) "Understanding Mode Collapse in Diffusion Models under Classifier-Free Guidance" arXiv:2611.33719 | Found in an index |
| R3 | 1 | Huang, Y. et al. (2020) "InstaHide: Instance-hiding Schemes for Private Distributed Learning" arXiv:2010.02772 | Found in an index |
| R3 | 2 | Carlini, N. et al. (2021) "Is Private Learning Possible with Instance Encoding?" arXiv:2011.05315 | Found in an index |
| R3 | 3 | Huang, B. et al. (2020) "InstaHide's Sample Complexity When Mixing Two Private Images" arXiv:2011.11877 | Found in an index |
| R3 | 4 | Balle, B. et al. (2022) "Reconstructing Training Data with Informed Adversaries" arXiv:2201.04845 | Found in an index |
| R3 | 5 | Carlini, N. et al. (2022) "Membership Inference Attacks From First Principles" arXiv:2112.03570 | Found in an index |
| R3 | 6 | Kairouz, P. et al. (2015) "The Composition Theorem for Differential Privacy" arXiv:1311.0776 | Found in an index |
| R3 | 7 | Carlini, N. et al. (2022) "The Privacy Onion Effect: Memorization is Relative" arXiv:2206.10469 | Found in an index |
| R3 | 8 | Meeus, M. et al. (2023) "Achilles' Heels: Vulnerable Record Identification in Synthetic Data Publishing" arXiv:2306.10308 | Found in an index |
| R3 | 9 | Rao, M. et al. (2025) "Score-based Membership Inference on Diffusion Models" arXiv:2509.25003 | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

---

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 44 of 44 findings from 5 reviewers: it marked 2 as contradicted, and 0 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Journal-Fit Reviewer · W6: An overlap with Liu &amp; Zuazua (2026) is acknowledged only in the appendix
  > “for a fixed w &gt; 0, Liu &amp; Zuazua (2026, Theorem 2.5(ii) and Corollary 3.7) give the rate O(ε) after the change of variables of Appendix C.1” (Appendix A.3, paragraph after Example A.3 (p. 22))
- Reviewer 1 · W5: Corollary 5.6(a) is stated for every w ≤ wc, but its proof covers only 0 ≤ w ≤ wc
  > “the profile 0 has Fw′ &lt; 0 exactly when w &gt; 1/ sinh2 B, and for w ≤ 1/ sinh2 B it is the only profile.” (Appendix C.8, proof of Proposition 5.5, Step 5 (p. 65))

The judge also marked Devil's Advocate · M1 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

---

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 8759: ROS2 (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 65 | Not defined | CIFAR | 40 |
| Body | 306 | Not defined | AND | 3 |
| Body | 374 | Not defined | PN | 37 |
| Body | 686 | Not defined | DL | 2 |
| Body | 691 | Not defined | PL | 78 |
| Body | 1030 | Not defined | MLP | 5 |
| Body | 1081 | Not defined | AI | 2 |
| Body | 1155 | Not defined | RK4 | 15 |
| Body | 1185 | Not defined | ETH | 1 |
| Body | 1232 | Defined again | ICML | 12 |
| Body | 1248 | Not defined | USENIX | 2 |
| Body | 1252 | Not defined | CVF | 3 |
| Body | 1252 | Not defined | IEEE | 4 |
| Body | 1256 | Defined again | ICLR | 12 |
| Body | 1272 | Not defined | MCMC | 2 |
| Body | 1272 | Defined again | ICML | 12 |
| Body | 1277 | Defined again | ICML | 12 |
| Body | 1293 | Not defined | NJ | 1 |
| Body | 1312 | Defined again | CVPR | 3 |
| Body | 1322 | Defined again | ICLR | 12 |
| Body | 1325 | Defined again | ICLR | 12 |
| Body | 1327 | Defined again | ICML | 12 |
| Body | 1342 | Defined again | ICLR | 12 |
| Body | 1364 | Defined again | ICLR | 12 |
| Body | 1365 | Not defined | PDE | 1 |
| Body | 1378 | Defined again | ECCV | 2 |
| Body | 1381 | Defined again | ICLR | 12 |
| Body | 1383 | Not defined | DPM | 2 |
| Body | 1383 | Not defined | ODE | 16 |
| Body | 1401 | Defined again | ICML | 12 |
| Body | 1423 | Defined again | ICLR | 12 |
| Body | 1428 | Not defined | CADS | 1 |
| Body | 1430 | Defined again | ICLR | 12 |
| Body | 1441 | Defined again | ICML | 12 |
| Body | 1447 | Defined again | ICML | 12 |
| Body | 1450 | Defined again | ICLR | 12 |
| Body | 1462 | Defined again | CVPR | 3 |
| Body | 1467 | Defined again | ICLR | 12 |
| Body | 1473 | Defined again | ICML | 12 |
| Body | 1484 | Defined again | ICLR | 12 |
| Body | 1487 | Defined again | ICML | 12 |
| Body | 1793 | Not defined | GPU | 3 |
| Body | 1793 | Not defined | NVIDIA | 1 |
| Body | 1794 | Not defined | CUDA | 3 |
| Body | 1795 | Not defined | CPU | 4 |
| Body | 1813 | Not defined | SSCD | 16 |
| Body | 1821 | Not defined | LAION | 3 |
| Body | 1949 | Not defined | DDIM | 2 |
| Body | 1949 | Not defined | DDPM | 2 |
| Body | 1960 | Not defined | SDE | 2 |
| Body | 1997 | Not defined | OR | 1 |
| Body | 2798 | Not defined | DTi | 2 |
| Body | 3085 | Not defined | EhU | 1 |
| Body | 3789 | Not defined | HT | 3 |
| Body | 3789 | Not defined | ZT | 5 |
| Body | 3832 | Not defined | CFM | 6 |
| Body | 3890 | Not defined | FM | 1 |
| Body | 4021 | Not defined | DKL | 7 |
| Body | 4245 | Not defined | RLet | 2 |
| Body | 4306 | Not defined | BL | 1 |
| Body | 4455 | Not defined | KL | 2 |
| Body | 4514 | Not defined | CovQ | 1 |
| Body | 4807 | Not defined | XR | 1 |
| Body | 5850 | Not defined | LSODA | 3 |
| Body | 5870 | Not defined | tPL | 1 |
| Body | 6060 | Not defined | DA | 14 |
| Body | 6070 | Not defined | rDA | 1 |
| Body | 6253 | Not defined | CN | 10 |
| Body | 6372 | Not defined | DQ | 1 |
| Body | 6388 | Not defined | kDQ | 2 |
| Body | 6396 | Not defined | CK | 5 |
| Body | 6420 | Not defined | kDEk | 1 |
| Body | 6420 | Not defined | kDRk | 1 |
| Body | 6515 | Not defined | BR0 | 5 |
| Body | 6567 | Not defined | wIL | 1 |
| Body | 6598 | Not defined | IL | 7 |
| Body | 6687 | Not defined | PK | 1 |
| Body | 6693 | Not defined | RK | 1 |
| Body | 7007 | Not defined | CS | 7 |
| Body | 7014 | Not defined | PCS | 1 |
| Body | 7017 | Not defined | CO | 2 |
| Body | 7022 | Not defined | kCO | 1 |
| Body | 7022 | Not defined | kCS | 1 |
| Body | 7027 | Not defined | DF | 7 |
| Body | 7027 | Not defined | NF | 8 |
| Body | 7031 | Not defined | DF2 | 1 |
| Body | 7248 | Not defined | LR | 2 |
| Body | 7505 | Not defined | SiLU | 1 |
| Body | 7944 | Not defined | DOP853 | 1 |
| Body | 8086 | Not defined | LIMIT | 2 |
| Body | 8110 | Not defined | PrN | 1 |
| Body | 8343 | Not defined | RS | 2 |
| Body | 8349 | Not defined | RS2 | 3 |
| Body | 8509 | Not defined | LF | 1 |
| Body | 8512 | Not defined | PLF | 1 |
| Body | 9764 | Not defined | README | 1 |
