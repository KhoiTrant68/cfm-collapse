# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: do not upgrade this package from a candidate or prose-named profile. `PROFILE_MEASURED` remains unavailable until a closed profile artifact and replay validator bind the exact target fields to the actual completed-panel `execution_topology_sha256`. Every seat card also reports `NOT_CALIBRATED`.

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript titled "Which Interventions Keep the Exact Conditional Flow on Its Training Set?" to ICML 2027 (main track). Your manuscript has been reviewed through 5 role-separated review seats, including a Journal-Fit Reviewer role. Their execution provenance is reported below and is not reduced to a binary independence claim.

### Manuscript Information

- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set? (anonymous submission)
- **Manuscript ID**: none
- **Submission Date**: not provided
- **Decision Date**: 2026-12-13
- **Review Round**: 1
- **Venue**: ICML 2027, main track; no article type was given
- **Criteria binding**: explicitly unbound run. All five seat cards disclose `criteria_binding_unavailable`. This letter makes no criterion-level venue-alignment claim beyond what the cards themselves state.
- **Material reviewed**: the 87-page submission PDF (main text, references, appendix). No supplementary material (code or result files) was given to any seat.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: work/panel-provenance.json (`review-panel-provenance/1.0`, replay-validated by the dispatching session)
- **Artifact SHA-256**: d00ec3cf4f1f9a4c512f7cf37d6ec428d6b29688729d6f9d394dddcbed9fc95e
- **Panel ID**: paperA-icml2027-panel-2026-12-13-round1
- **Normalized manifest SHA-256**: 17114e02a78a840552d76a2fc40c18e44985fc36f7cd483f126455181bb59cf1
- **Execution topology SHA-256**: b7e84332d480b461e6a7a3ad6578006edda0842a2bb5d43f96ec083b62bb3094
- **Fresh-context scope**: `within_panel_attempt_only` [does not compare retries or prior rounds]
- **Bound contract**: reviewer/reviewer_full/v2 (artifact `contract_sha256` d958bc2ade7d9d154954c33fd424766697a8b6ef664854800a3106d804ee7e5c)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | wf_87cc7853-ded/agent-a5b420e7dfc2be907 | `unknown` | claude | anthropic | `unknown` |
| R1 | methodology | model | wf_87cc7853-ded/agent-af638b2ac3e505bbc | `unknown` | claude | anthropic | `unknown` |
| R2 | domain | model | wf_87cc7853-ded/agent-af9881562a6d83301 | `unknown` | claude | anthropic | `unknown` |
| R3 | perspective | model | wf_87cc7853-ded/agent-a7b174cd2da1c2695 | `unknown` | claude | anthropic | `unknown` |
| DA | da | model | wf_87cc7853-ded/agent-a65493ad73c4de45e | `unknown` | claude | anthropic | `unknown` |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | true |
| Within-panel invocation-context separation | true |
| Blind to peer outputs | unknown |
| Model-family distinct | false |
| Provider distinct | false |
| Human-reviewer distinct | false |

- **Binary independence claim**: Not computed. Persona or role diversity proves only `role_separated`; do not relabel the panel as independent. (Artifact `independence_claim`: `not_computed_from_personas`.)
- **Correlated-error disclosure**: All model-executed review seats used one model family; role separation does not remove correlated-error risk.

**Dispatch notes** (disclosures from the dispatching session about how the panel ran; they are not evidence and do not enter the scoring matrix or the roadmap):

- Each seat ran a paper-blind Phase 1 call and then a paper-visible Phase 2 call, each in its own subagent context. Every call used one model (claude-opus-5-5, provider Anthropic).
- Reviewer 1 also ran a paper-visible numeric-extraction call. The 182 GRIM receipts in its card were computed by `recompute_receipts.py` from that extraction and injected; the receipts were re-run byte-identically.
- Reviewer 1's Phase 2 call also received proof-audit notes from 10 non-seat helper agents. Each helper was checked by a refute-verifier: 21 issues were raised, and the verifier verdicts were attached.
- Reviewer 2's Phase 2 call received prior-work notes from 6 non-seat helper agents with verifiers, which compared the manuscript's citations with the cited papers.
- The helpers saw no seat output, and no seat received another seat's notes or output.
- Seats could reach the shared work folder through file tools and were told not to open other seats' files. A transcript audit found no seat opened another seat's file, although folder listings showed file names. `peer_outputs_visible` is therefore recorded as unknown.
- Seats looked up cited works and the ICML 2027 call for papers on the web. No search used the manuscript's title or text.
- The review covers the 87-page submission PDF: main text, references and appendix. No supplementary material (code or result files) was given to any seat.

### Decision: Major Revision

The decision is computed mechanically under the sprint contract reviewer/reviewer_full/v2. The derivation is shown in the Decision Rationale and in Part 4 (§4.6).

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]

fired_conditions: [F3, F5]

da_critical_adjudications: []

editorial_decision=major_revision

#### Devil's Advocate CRITICAL items

The Devil's Advocate's `#### CRITICAL` table (work/da.phase2.md, line 80) has no rows. The DA's own singleton test states that "no defect I found, alone, invalidates a result or makes acceptance impossible". There is therefore no CRITICAL item to adjudicate, no CRITICAL corroboration to check against a non-DA seat, and no CRITICAL-driven author response. The DA's single MAJOR row (M1, the fixed-bandwidth limit behind the partition) is not a CRITICAL item. It reports the same sub-claims as the Journal-Fit Reviewer's W1 and W2 and is carried as DA-corroboration of SC-1 and SC-4 (roadmap items R1 and R4), where the author must respond to it.

### Blocking Issues (0–3, immutable source order)

Under the contract, every must_fix item bears on a fired condition: any warn keeps F5 fired, and acceptance (F0) needs every dimension at pass. The table lists only the three must_fix items whose transported severity reaches Major, either from the driving finding (EIC W1) or from the DA's MAJOR row M1, which reports the same sub-claim. The other 43 must_fix items are Minor and are listed under Required Revisions.

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | The blend results (sign rule, exact threshold, spectral test) hold only in a positive-prior regime with no deployed counterpart, and B has no measured value or class/text analogue, so their stated significance is thin | EIC (DA-corroborated: DA M1) | text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value"; DA M1: text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | R1 |
| R2 | In the deployed regime of hard conditioning on shared labels, composition gets only the local result of Theorem B.7 (no global result, no result for three or more fields) | EIC | text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value" | R2 |
| R4 | No bound links the t → 1 thresholds to the mass at a positive cutoff, and the near-tie mass is not bounded uniformly in h | EIC (DA-corroborated: DA M1) | text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation"; DA M1: text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | R4 |

### Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|----------|------|---------------|------------|
| Journal-Fit Reviewer | Senior Area Chair for ICML 2027 (main track); theory of diffusion and flow-based samplers | No per-seat recommendation (retired in sprint v2). Dimension scores: D5 warn, D6 warn (D1–D4 not_assessed) | 3–5 (range of per-finding Confidence; the card states no report-level value) |
| Reviewer 1 | Applied mathematician in nonautonomous ODEs, singular perturbation, blow-up and Lyapunov–Perron methods | No per-seat recommendation (retired in sprint v2). Dimension scores: D1 warn, D3 warn (D2, D4–D6 not_assessed) | 4 (report-level, "Seat confidence: 4 of 5") |
| Reviewer 2 | Researcher in the theory and practice of diffusion and flow-matching models (memorisation, guidance, composition) | No per-seat recommendation (retired in sprint v2). Dimension scores: D2 warn (others not_assessed) | 4 (report-level, "Confidence in this card: 4 of 5") |
| Reviewer 3 | Researcher in ML privacy and security (extraction, membership inference, copy detection, differential privacy) | No per-seat recommendation (retired in sprint v2). Dimension scores: D4 warn (others not_assessed) | 4 (report-level, on the privacy and replication readings; no claim about proofs) |
| Devil's Advocate | Fixed adversarial seat | N/A — findings only (D3 warn) | N/A — per-finding only (M1: 4) |

### Consensus Analysis

#### Points of Agreement (Consensus)

None. No weakness sub-claim is raised by three or all four of the non-DA seats (Journal-Fit Reviewer, Reviewer 1, Reviewer 2, Reviewer 3). The denominator is always 4, and silence is not counted as agreement.

The seats do share one appraisal of a strength, which is not a counted label: each states that the paper keeps the exact field and trained samplers apart (EIC S3, R2 S5, R3 S1, the Reviewer 1 D3 rationale, and the DA under "What the paper does well").

#### Below the Consensus Bar (#1100)

- [CORROBORATED] EIC, R2 — Contribution 3 and App. C.1 credit prior work with fixed-strength reweighting, but the C.1 deduction does not cover convex mixtures c ∈ (0, 1) (EIC W3, R2 W1) — SC-5
- [CORROBORATED] EIC, R2 — The main-text positioning of the closest prior result is circular, §5.1 → §2 → §1/App. C.1 (EIC W4, R2 W1) — SC-6
- [SINGLE-REVIEWER] EIC — The blend results live in a positive-prior regime with no deployed counterpart, so their consequence for ICML readers is thin (EIC W1, Major) — SC-1
  - DA-corroborated: the DA reports the same sub-claim (DA M1, MAJOR). The DA is not an independent seat and does not change the count.
- [SINGLE-REVIEWER] EIC — Deployed hard shared-label composition gets only the local Theorem B.7 result (EIC W1, Major) — SC-2
- [SINGLE-REVIEWER] EIC — The learned-field evidence shows a blend basin only with a tie-centred oracle input (EIC W2) — SC-3
- [SINGLE-REVIEWER] EIC — No quantitative link from the t → 1 thresholds to a positive cutoff; the near-tie mass is not bounded uniformly in h (EIC W2) — SC-4
  - DA-corroborated: the DA reports the same sub-claim (DA M1, MAJOR). The DA is not an independent seat and does not change the count.
- [SINGLE-REVIEWER] EIC — §2 does not say what the closest results leave open; the pinned preprint versions keep changing (EIC W4) — SC-7, SC-8
- [SINGLE-REVIEWER] EIC — The Abstract, Contributions and Conclusion omit the restriction to the deterministic flow (EIC W5) — SC-9
- [SINGLE-REVIEWER] EIC — Results numbered in the main text but stated only in the appendix; advertised claims formalised only there; space allocation (EIC W6) — SC-10, SC-11, SC-12
- [SINGLE-REVIEWER] EIC — The abstract is too long and too technical (EIC W7) — SC-13
- [SINGLE-REVIEWER] EIC — B and wc change meaning between configurations, including within Table 2 (EIC W8) — SC-14
- [SINGLE-REVIEWER] EIC — Supporting propositions exist only in an extended version; artefact paths appear in proofs (EIC W9) — SC-15, SC-16
- [SINGLE-REVIEWER] R1 — Remark C.6(iii) wrongly asserts r-dependence (R1 W1) — SC-17
- [SINGLE-REVIEWER] R1 — Corollary C.15(c) drops absolute continuity (R1 W2) — SC-18
- [SINGLE-REVIEWER] R1 — The Theorem 5.1 proof idea misstates the Lyapunov function and the Θ mechanism (R1 W3) — SC-19, SC-20
- [SINGLE-REVIEWER] R1 — The (S2) gloss fails for signed Θ (R1 W4) — SC-21
- [SINGLE-REVIEWER] R1 — §5.4 implies exactness of the matrix threshold beyond two-atom ties (R1 W5) — SC-22
- [SINGLE-REVIEWER] R1 — The §1 summary sentence and the Table 1 conjunction cell drop the ±B hypothesis (R1 W6) — SC-23
- [SINGLE-REVIEWER] R1 — The w ≥ 0 hypothesis is dropped for hard-conditioning guidance, and the hard-label schedule result is unnumbered (R1 W7) — SC-24, SC-25
- [SINGLE-REVIEWER] R1 — The F.2 combined-perturbation claim is unspecified, does not reproduce, and overstates Theorem 5.3(c) (R1 W8) — SC-26, SC-27
- [SINGLE-REVIEWER] R1 — The near-threshold points of Figure 2(b) are untabulated (R1 W9) — SC-28
- [SINGLE-REVIEWER] R1 — No protocol is given for "143 of 3841" (R1 W10) — SC-29
- [SINGLE-REVIEWER] R1 — The Table 16 caption matches no reported estimate (R1 W11) — SC-30
- [SINGLE-REVIEWER] R1 — Table 6 cites Theorem C.14 outside its range (R1 W12) — SC-31
- [SINGLE-REVIEWER] R1 — The remark after Example A.1 misplaces the exceptional hyperplane (R1 W13) — SC-32
- [SINGLE-REVIEWER] R1 — The Lipschitz order quoted in §6 is the data predictor's, not the velocity's (R1 W14) — SC-33
- [SINGLE-REVIEWER] R2 — The qualitative core of Theorem B.5 is uncredited to Liu & Zuazua (2026) (R2 W2) — SC-34
- [SINGLE-REVIEWER] R2 — Eq. (5) is uncredited to Dasgupta et al. (2026) (R2 W3) — SC-35
- [SINGLE-REVIEWER] R2 — Biroli & Mézard (2023) is cited for a result it does not contain (R2 W4) — SC-36
- [SINGLE-REVIEWER] R2 — Wan et al. (2025) are misdescribed, and the C.1 change of variables is uncredited (R2 W5) — SC-37
- [SINGLE-REVIEWER] R2 — Wu et al. (2024) is cited for a claim it does not make (R2 W6) — SC-38
- [SINGLE-REVIEWER] R2 — The predictor-corrector reading lacks its restriction to stochastic sampling (R2 W7) — SC-39
- [SINGLE-REVIEWER] R2 — Kim et al. (2026) is misdescribed as a report on trained models (R2 W8) — SC-40
- [SINGLE-REVIEWER] R2 — Recent closely related analyses are not discussed (R2 W9) — SC-41
- [SINGLE-REVIEWER] R2 — The transfer to the variance-preserving latent models of the text-to-image studies is unstated (R2 W10) — SC-42
- [SINGLE-REVIEWER] R2 — Aithal et al. are misgrouped, and Scarvelis et al.'s barycentre endpoints are left out (R2 W11) — SC-43, SC-44
- [SINGLE-REVIEWER] R2 — The glossary limits blends to signed combinations (R2 W12) — SC-45
- [SINGLE-REVIEWER] R2 — Vastola and Bertrand et al. are presented as agreeing (R2 W13) — SC-46
- [SINGLE-REVIEWER] R2 — §7 uses two memorisation criteria without citing or defining them (R2 W14) — SC-47
- [SINGLE-REVIEWER] R2 — Chen et al.'s anti-memorisation guidance is implied to fall under Theorem 5.2 (R2 W15) — SC-48
- [SINGLE-REVIEWER] R2 — Example A.1 over-credits Liu & Zuazua (2026, Remark 2.7) (R2 W16) — SC-49
- [SINGLE-REVIEWER] R2 — The Table 8 row mislabels Azangulov et al.'s Remark 4 as Theorem 3 (R2 W17) — SC-50
- [SINGLE-REVIEWER] R3 — The adversary is weaker than the label-holding extraction adversary, and the "who alone has them" premise (R3 W1) — SC-51, SC-52
- [SINGLE-REVIEWER] R3 — Exposure is counted per query and on average; the query budget and the DP consequence are not drawn (R3 W2) — SC-53, SC-54, SC-55
- [SINGLE-REVIEWER] R3 — Blends leak through odd-cycle inversion, and the harm model of blends is unstated (R3 W3) — SC-56, SC-57
- [SINGLE-REVIEWER] R3 — Replication and leakage terms shift meaning (R3 W4) — SC-58, SC-59, SC-60
- [SINGLE-REVIEWER] R3 — The §7 control contrast is a floor effect (R3 W5) — SC-61
- [SINGLE-REVIEWER] R3 — The Impact Statement opens without the exact-field scope (R3 W6) — SC-62

That only one or two seats raise a sub-claim does not make it less important; each finding was weighed against its named criterion and its anchored evidence. The DA's five peripheral defects (m1–m5, band minor) sit outside its issue tables, so they create no sub-claims and no DA rows. Part 4 (§4.4) records them for visibility, and the authors should answer them in the response letter.

#### Points of Disagreement

None among the four non-DA seats. No sub-claim has a `disputed` position, so no Journal-Fit Reviewer arbitration was required. Part 4 (§4.5) records the apparent tensions that were checked and found not to be disputes, together with the differences between the DA and individual seats. Those differences are not disputes, because the DA is not one of the four.

### Decision Rationale

The decision follows the sprint contract mechanically. Every assessed eligible score is warn: Reviewer 1 on D1 and D3, Reviewer 2 on D2, Reviewer 3 on D4, the Journal-Fit Reviewer on D5 and D6, and the DA on D3. No seat scored block, and none declared a fatal block, so F1, F2 and F4 do not fire, and F0 (every dimension at pass) cannot fire. F3 fires because all four mandatory dimensions (D1, D2, D3, D6) are at warn under its majority quantifier, which is the owner seat for the single-seat dimensions and both seats for D3, and only two are needed. F5 fires because at least one dimension is at warn. F3 has the higher severity (70 against 40), so the decision is Major Revision. The contract forbids softening a fired action on post-hoc grounds.

The cards agree that the core holds:
- Reviewer 1 checked the load-bearing proofs line by line and reproduced the recomputed probabilities.
- Reviewer 2 found the domain core stated correctly.
- Reviewer 3 found the privacy reading carefully scoped.
- The DA rebuilt every headline chain and found each one intact.
- The Journal-Fit Reviewer judged the new results original.

The warn scores rest on two kinds of finding:
- (i) One Major finding on significance. The blend results live in a regime with no deployed counterpart (EIC W1). The DA's MAJOR row M1 reports the same sub-claim and adds that the partition is a limit at fixed h.
- (ii) Sixty Minor sub-claims, each repairable without new theory. They cover statements in remarks, glosses, summaries and table cells that drop a hypothesis or are wrong as worded (Reviewer 1); prior-work credit and citation errors (Reviewer 2 and EIC W3); missing connections to the privacy literature and loose replication terms (Reviewer 3); and main-text compression (Journal-Fit Reviewer).

Only SC-5 and SC-6 are raised by two seats. No seat disputes another, so there was nothing to arbitrate.

Material dissent is kept on record. Reviewer 1's card states an advisory seat-level view of minor revision, and most required changes are sentence-level. Under sprint v2 that view carries no weight, and four mandatory warns fire F3 whatever the fixes cost. A stricter decision has no basis: there is no block and no fatal block, and every seat calls its defects repairable. The revised manuscript will be re-reviewed. The cross-model blind decision check (Step 4b) was not run, because `ARS_CROSS_MODEL` is not set.

### Required Revisions (Must Fix)

`R<n>` is a transport reference in immutable source order, filtered to must_fix. It is not a work rank, and it is distinct from the seat labels R1–R3, which this package always writes with a finding id (for example R1 W5).

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Re-centre the significance case in §1 and §9: state that the blend results hold only in a positive-prior regime with no deployed counterpart, and lead with what is new and usable | SC-1 | Major (EIC W1); DA M1: MAJOR (band; DA-corroborating, not counted) | EIC W1 — text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value"; DA M1 — text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | EIC W1: 4 — area-chair competence in the theory of flow and diffusion samplers; significance is this seat's remit, and I checked the facts about the regime in §1, Table 1 and App. A.1; DA M1: 4: I checked the limit argument, Table 15 and Theorem B.5(e) in the manuscript; weighing significance is a judgement | EIC (DA-corroborated: DA M1) | must_fix | section: §1, p. 2 (also §9 per remedy) | warn_basis: D6 |
| R2 | State that, in the deployed regime of hard conditioning on shared labels, composition has only the local result of Theorem B.7 (no global result, no row for three or more fields) | SC-2 | Major (EIC W1) | EIC W1 — text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value" | 4 — area-chair competence in the theory of flow and diffusion samplers; significance is this seat's remit, and I checked the facts about the regime in §1, Table 1 and App. A.1 | EIC | must_fix | sentence: §1, p. 2; Table 1 (also §9) | warn_basis: D6 |
| R3 | Present Contribution 4 as a scope result and a limitation: learned networks reach the blend basin only with a tie-centred oracle input | SC-3 | Minor (EIC W2) | EIC W2 — text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation" | 4 — checked §6, §7, Table 2 and the statement of Proposition D.1 | EIC | must_fix | section: §6, p. 7 (also §1 Contribution 4, §7) | warn_basis: D6 |
| R4 | State that no bound links the t → 1 thresholds to the mass at a positive cutoff, and that the near-tie mass is not bounded uniformly in h | SC-4 | Minor (EIC W2); DA M1: MAJOR (band; DA-corroborating, not counted) | EIC W2 — text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation"; DA M1 — text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | EIC W2: 4 — checked §6, §7, Table 2 and the statement of Proposition D.1; DA M1: 4: I checked the limit argument, Table 15 and Theorem B.5(e) in the manuscript; weighing significance is a judgement | EIC (DA-corroborated: DA M1) | must_fix | sentence: §6, p. 7; App. F.2, p. 78 (also §1, §8, §9) | warn_basis: D6 |
| R5 | Restrict the prior-work attribution in Contribution 3 and App. C.1 to the cases the C.1 deduction covers, and state that convex mixtures c ∈ (0, 1) follow only from Theorem 5.1 | SC-5 | Minor (EIC W3); Minor (R2 W1) | EIC W3 — text: §5.1, p. 4 "whose fixed-strength core follows from prior work (Section 2)"; R2 W1 — text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength" | EIC W3: 3 — checked App. C.1 and the statements of the two cited theorems in the pinned arXiv versions; did not look for another route; R2 W1: 4 — I checked the sign in the C.1 deduction and read Liu & Zuazua v2 Theorem 2.5 and Section 7 myself; I did not read Jiang & Ma. | EIC, R2 | must_fix | sentence: §5.1, p. 4; §1 Contributions item 3, p. 2; App. C.1 | warn_basis: D2 |
| R6 | Remove the circular pointers between §5.1, §2 and §1/App. C.1, so that §2 itself states the fixed-strength prior result | SC-6 | Minor (EIC W4); Minor (R2 W1) | EIC W4 — text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)"; R2 W1 — text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength" | EIC W4: 4 — read §1, §2, §5.1, App. A.2 and C.1, and the arXiv records of the two preprints; R2 W1: 4 — I checked the sign in the C.1 deduction and read Liu & Zuazua v2 Theorem 2.5 and Section 7 myself; I did not read Jiang & Ma. | EIC, R2 | must_fix | sentence: §2, p. 3; §5.1 | warn_basis: D2 |
| R7 | Rebalance the main text and appendix: state or renumber Fact 4.1 and Theorem 4.2; state Corollary C.15 and Proposition C.8 in the main text; add a proof idea for Proposition 5.5; recover space from §§5.1–5.2 and §7 | SC-10, SC-11, SC-12 | Minor (EIC W6) | EIC W6 — text: §5.1, p. 5 "Strict positivity of the priors is essential. By Fact 4.1(b)(i)," | 4 — counted the main text's pointers into the appendix and compared App. A.3 with the main-text statements | EIC | must_fix | section: §5.1, p. 5 (also §4, §5, §7, App. A.3) | warn_basis: D5 |
| R8 | Shorten the abstract to ICML's guidance and define every term it uses; move the spectral criterion and negative prompts to the Introduction | SC-13 | Minor (EIC W7) | EIC W7 — text: Abstract, p. 1 "In any dimension, eigenvalue signs decide, at each nondegenerate profile (a rescaled limit of the approach to a blend)" | 5 — counted its sentences against the ICML 2027 author instructions | EIC | must_fix | section: Abstract, p. 1 | warn_basis: D5 |
| R9 | Use a distinct symbol for the vertex log-weight, and give the triangle's wc in the Table 2 caption | SC-14 | Minor (EIC W8) | EIC W8 — table: Table 2 — the two-atom rows read B as half log-odds at the tie while the triangle rows read it as the prior log-weight of the favoured vertex, and the caption defers the latter to "Triangle B: appendix Table 3" | 5 — compared Table 2 with Table 3 and §5.5 | EIC | must_fix | sentence: Table 2 (also Table 3, §5.5) | warn_basis: D5 |
| R10 | Fold the needed statements of the extended version (Propositions F.4, F.10–F.12) into the appendix, and move artefact paths out of proof sections | SC-15, SC-16 | Minor (EIC W9) | EIC W9 — text: Reproducibility statement (App. A), p. 16 "are stated and proved in the extended version in the supplementary material" | 4 — read the reproducibility statement, App. F.2 and the 2027 instructions on supplementary material | EIC | must_fix | section: Reproducibility statement (App. A), p. 16 (also App. F.2, App. C.9) | warn_basis: D5 |
| R11 | Replace the r-dependence clause of Remark C.6(iii) by the r-invariance statement and its two-line proof | SC-17 | Minor (R1 W1) | R1 W1 — text: App. C.6, Remark C.6(iii), p. 53 "the basin interval, and hence the probability of z, depend on r" | 5 — explicit change of variables checked by hand and numerically | R1 | must_fix | sentence: App. C.6, Remark C.6(iii), p. 53 | warn_basis: D1 |
| R12 | Add absolute continuity of the source to Corollary C.15(c) | SC-18 | Minor (R1 W2) | R1 W2 — text: App. C.9, Corollary C.15(c), p. 68 "if the source charges every nonempty open set" | 5 — explicit counterexample from the paper's own Theorem 5.3(b) | R1 | must_fix | sentence: App. C.9, Corollary C.15(c), p. 68 | warn_basis: D1 |
| R13 | Correct the Theorem 5.1 proof idea (energy with the ½εR² term; Θ bounded below only when m_Π is away from the atoms) in §5.1, Table 5 and the C.4 overview | SC-19, SC-20 | Minor (R1 W3) | R1 W3 — text: Section 5.1, proof idea after Theorem 5.1, p. 5 "whose time dependence only lowers the" | 4 — direct computation from Lemma C.1(a) with a one-atom example | R1 | must_fix | sentence: §5.1 proof idea, p. 5 (also Table 5, App. C.4) | warn_basis: D1 |
| R14 | Restrict the (S2) gloss to Θ ≥ 0, or state the condition the proofs actually use | SC-21 | Minor (R1 W4) | R1 W4 — text: App. A.3, remark before Theorem 5.1, p. 20 "may hold only on average over unit intervals of" | 4 — explicit counterexample computed in closed form | R1 | must_fix | sentence: App. A.3, p. 20 | warn_basis: D1 |
| R15 | Limit the exactness wording after Theorem 5.4 to what is proved: wc is exactly where ξ⋆ becomes a sink, and exactness of Pr(X₁ = z) is proved only at two-atom ties | SC-22 | Minor (R1 W5) | R1 W5 — text: Section 5.4, paragraph after Theorem 5.4, p. 6 "such as a regular simplex; elsewhere the wc of (d) is sufficient, not exact" | 4 — follows from the paper's own C.7 Step 4 formulas and the scope of Theorem C.14 | R1 | must_fix | sentence: §5.4, p. 6 | warn_basis: D3 |
| R16 | Add the half log-odds ±B hypothesis to the §1 summary sentence and to the Table 1 conjunction cell | SC-23 | Minor (R1 W6) | R1 W6 — text: Section 1, What the answer changes, p. 3 "a conjunction of two conditions that favour different examples at a tie blends them" | 4 — the paper's own A.3 example, re-checked numerically | R1 | must_fix | sentence: §1, p. 3 (also Table 1) | warn_basis: D3 |
| R17 | Give the hard-label schedule result a numbered statement (b′), cite it in Table 1 and App. A.3, and add w ≥ 0 wherever it is dropped | SC-24, SC-25 | Minor (R1 W7) | R1 W7 — text: Impact Statement, p. 9 "if the prompt identifies one training image, then fixed guidance, or guidance withheld up to a fixed time" | 4 — proof step inspected; counterexample integrated numerically | R1 | must_fix | section: Impact Statement, p. 9 (also App. C.5, Table 1, App. A.3) | warn_basis: D3 |
| R18 | Specify the F.2 combined-perturbation configuration, and report its value, its range and the bisection seed; replace "as Theorem 5.3(c) predicts" | SC-26, SC-27 | Minor (R1 W8) | R1 W8 — text: App. F.2, Guided label averaging, p. 75 "or a combination of all three keep basin probabilities between 0.71 and 0.86, as Theorem 5.3(c) predicts" | 4 — recomputed with my own stiff integrator and the paper's stopping rules | R1 | must_fix | re_analysis: App. F.2, Guided label averaging, p. 75 | warn_basis: D1 |
| R19 | Tabulate the near-threshold points of Figure 2(b), or reword the F.2 sentence about Table 17 | SC-28 | Minor (R1 W9) | R1 W9 — text: App. F.2, Guided label averaging, p. 75 "Table 17 lists the probabilities shown in Figure 2(b)" | 4 — figure and table compared directly | R1 | must_fix | section: App. F.2, p. 75; Table 17 | warn_basis: D1 |
| R20 | Report the protocol behind "143 of 3841" random signed combinations | SC-29 | Minor (R1 W10) | R1 W10 — absence: App. F.2, Signed combinations paragraph — expected the sampling law, profile-detection rule and full counts behind the 143 of 3841 random signed combinations; checked Section 7, App. A.4, App. F.2 and the Reproducibility statement | 4 — searched every mention of the count | R1 | must_fix | sentence: App. F.2, Signed combinations paragraph | warn_basis: D1 |
| R21 | Make the edge-midpoint masses in the Table 16 caption trace to a reported estimate | SC-30 | Minor (R1 W11) | R1 W11 — text: Table 16 caption, App. F.2, p. 80 "take a further 0.42 and 0.29" | 3 — comparison of printed values; the underlying samples are not available to me | R1 | must_fix | sentence: Table 16 caption, App. F.2, p. 80 | warn_basis: D1 |
| R22 | Correct the Table 6 pointer for w′ < 0 (cite Proposition 5.5(a)), or extend the C.9 setting | SC-31 | Minor (R1 W12) | R1 W12 — text: Table 6, last row, p. 23 "probability 0 at or below it (Thm. C.14, which allows any" | 3 — algebra of the grouped coefficients | R1 | must_fix | sentence: Table 6, p. 23 | warn_basis: D1 |
| R23 | Correct the remark after Example A.1 on where the exceptional hyperplane lies | SC-32 | Minor (R1 W13) | R1 W13 — text: App. A.3, remark after Example A.1, p. 21 "The hyperplane passes through the source mean, not through the midpoint" | 4 — one-line computation | R1 | must_fix | sentence: App. A.3, p. 21 | warn_basis: D1 |
| R24 | In §6, distinguish the Lipschitz order of the data predictor (ε^−2) from that of the velocity (ε^−3) | SC-33 | Minor (R1 W14) | R1 W14 — text: Section 6, p. 7 "Matching the exact field at a tie requires a spatial Lipschitz constant of order" | 3 — direct differentiation of the two-atom field | R1 | must_fix | sentence: §6, p. 7 | warn_basis: D3 |
| R25 | Credit Liu & Zuazua (2026, Thm 2.5(i)) for the qualitative core of Theorem B.5 | SC-34 | Minor (R2 W2) | R2 W2 — table: Table 1, Conjunction row, Hard identifying-labels cell, which cites only Thm. B.5 | 4 — I checked the hypotheses of Theorem 2.5 and the definition of the equilibrium set in Liu & Zuazua v2; the reduction is a two-line computation. | R2 | must_fix | sentence: Table 1, Conjunction row (also Theorem B.5, App. C.1) | warn_basis: D2 |
| R26 | Credit Dasgupta et al. (2026, §3.2) for the hard-conditioning label-averaging collapse of eq. (5) | SC-35 | Minor (R2 W3) | R2 W3 — equation: Eq. (5), Section 5.1, p. 5 — the average of hard fields equals (z − x)/ε with z the weighted average of atoms, so every source ends at z | 5 — I read Dasgupta et al. v3, Section 3.2. | R2 | must_fix | sentence: Eq. (5), §5.1, p. 5 (also Abstract, §9, Table 1) | warn_basis: D2 |
| R27 | Remove Biroli & Mézard (2023) as support for memorisation by the empirical minimiser | SC-36 | Minor (R2 W4) | R2 W4 — text: Section 2, p. 3 "The empirical minimiser memorises (Gu et al., 2025; Biroli & Mézard, 2023; Bertrand et al., 2025)" | 4 — I read the abstract and searched the full text for memorisation, collapse and empirical-score statements. | R2 | must_fix | sentence: §2, p. 3 (also §1, App. A.2) | warn_basis: D2 |
| R28 | Correct the description of Wan et al. (2025), and credit them for the change of variables in App. C.1 | SC-37 | Minor (R2 W5) | R2 W5 — text: App. C.1, p. 34 "Wan et al. (2025) instead analyse" | 5 — I read Wan et al. v4, Propositions 2.1 and 2.2. | R2 | must_fix | sentence: App. C.1, p. 34 | warn_basis: D2 |
| R29 | For the claim that guidance does not sample the guided target law, replace Wu et al. (2024) with works that make that claim | SC-38 | Minor (R2 W6) | R2 W6 — text: Section 2, p. 3 "Guidance does not sample the guided target law (Chidambaram et al., 2024; Wu et al., 2024)" | 4 — I read the abstract of Wu et al. v1 and searched the full text; I checked Theorem 2 of Bradley & Nakkiran. | R2 | must_fix | sentence: §2, p. 3 (also App. A.2) | warn_basis: D2 |
| R30 | Restrict the predictor-corrector reading of Bradley & Nakkiran to stochastic sampling | SC-39 | Minor (R2 W7) | R2 W7 — text: App. A.2, Guidance paragraph, p. 18 "With exact denoisers it acts as a" | 5 — I read Theorem 3 and Section 5.2 of Bradley & Nakkiran v2. | R2 | must_fix | sentence: App. A.2, p. 18 | warn_basis: D2 |
| R31 | Describe Kim et al. (2026) as theory of the exact predictor under guidance, and position Theorem 5.2(b) against it | SC-40 | Minor (R2 W8) | R2 W8 — text: Impact Statement, p. 9 "with reports that guidance raises memorisation in trained models (Jain et al., 2025; Kim et al., 2026)" | 4 — I read the abstract and the Section 3 setup of v2; I did not read its proofs. | R2 | must_fix | sentence: Impact Statement, p. 9 (also App. A.2) | warn_basis: D2 |
| R32 | Discuss the recent closely related analyses: Pierret et al. 2026; Jin, Shi & Gu 2026; Ventura et al. 2026; Skreta, Akhound-Sadegh et al. 2025 | SC-41 | Minor (R2 W9) | R2 W9 — absence: Section 2 and App. A.2 — expected discussion of exact semi-discrete flow-matching basins (Pierret et al. 2026), basin-level and exact-score analyses of classifier-free guidance (Jin et al. 2026, Ventura et al. 2026) and Feynman-Kac product-of-experts samplers (Skreta, Akhound-Sadegh et al. 2025); checked Section 2, App. A.2, App. C.1 with Table 8, Table 1 caption, Section 8 and the reference list | 4 — I read the abstracts of all four and the cited theorem or section of Jin et al. and Ventura et al. | R2 | must_fix | section: §2 and App. A.2 | warn_basis: D2 |
| R33 | State the transfer from the linear-interpolant velocity field to the variance-preserving latent models of the cited text-to-image studies, or narrow the claim | SC-42 | Minor (R2 W10) | R2 W10 — text: App. A.1, p. 16 "the exact-field result says that a reduction of the copy share does not come from the limiting regression target" | 4 — this rests on the standard reparametrisation, which I checked in Wan et al.; I did not check the samplers used by Somepalli et al. and Jain et al. | R2 | must_fix | section: App. A.1, p. 16 (also Impact Statement) | warn_basis: D2 |
| R34 | Move Aithal et al. (2024) out of the closed-form routes, and relate Scarvelis et al.'s (2025) closed-form barycentre endpoints to the blends | SC-43, SC-44 | Minor (R2 W11) | R2 W11 — text: Section 2, p. 3 "Two closed-form routes leave" | 4 — I read Section 4.3 of Aithal et al. and Theorem 5.1 of Scarvelis et al. | R2 | must_fix | sentence: §2, p. 3 | warn_basis: D2 |
| R35 | Restrict the glossary's blend entry to positive priors | SC-45 | Minor (R2 W12) | R2 W12 — text: Table 3, p. 14 "but of the exact field and only under a signed combination of fields" | 5 — I compared the entry with eq. (5) and Theorems B.5 and B.7. | R2 | must_fix | sentence: Table 3, p. 14 | warn_basis: D2 |
| R36 | State that Bertrand et al. (2025) dispute Vastola's (2025) mechanism | SC-46 | Minor (R2 W13) | R2 W13 — text: App. A.2, p. 17 "Vastola, 2025), and Bertrand et al. (2025) show" | 4 — I read the introduction and Section 3 of Bertrand et al. v2. | R2 | must_fix | sentence: App. A.2, p. 17 | warn_basis: D2 |
| R37 | Name, define and cite the two memorisation criteria where §7 reports them | SC-47 | Minor (R2 W14) | R2 W14 — text: Section 7, p. 8 "of the samples outside a memorisation test" and "are SSCD copies of" | 5 — I searched the main text for both citations and for a definition of SSCD. | R2 | must_fix | sentence: §7, p. 8 | warn_basis: D2 |
| R38 | Add a caveat that Chen et al.'s (2024) anti-memorisation guidance falls outside Theorem 5.2 | SC-48 | Minor (R2 W15) | R2 W15 — text: App. A.2, p. 18 "guidance that combines two exact fields falls under Theorem 5.2" | 4 — I read Eqs. (10) to (17) of Chen et al. | R2 | must_fix | sentence: App. A.2, p. 18 | warn_basis: D2 |
| R39 | Correct the credit for Example A.1: Liu & Zuazua (2026, Remark 2.7) for the one-dimensional case, and Liu & Zuazua (2025, Remark 3.6, Figure 3) for the planar example | SC-49 | Minor (R2 W16) | R2 W16 — text: App. A.3, p. 21 "Remark 2.7 of Liu & Zuazua (2026) gives it in one dimension" | 4 — I read Remark 2.7 of the 2026 paper and located Remark 3.6 and Figure 3 of the 2025 paper. | R2 | must_fix | sentence: App. A.3, p. 21 | warn_basis: D2 |
| R40 | Relabel the Table 8 Azangulov et al. row: the −1/2 bound is in Remark 4, not Theorem 3 | SC-50 | Minor (R2 W17) | R2 W17 — table: Table 8, App. C.1, p. 36 — the row labelled Azangulov et al. (2026, Thm. 3), whose conclusion cell states the bound of −1/2 | 5 — I read Theorem 3 and Remark 4 of arXiv:2505.19367v2. | R2 | must_fix | sentence: Table 8, App. C.1, p. 36 | warn_basis: D2 |
| R41 | Add the label-holding (extraction) adversary to App. A.1 and the Impact Statement, and qualify "who alone has them" | SC-51, SC-52 | Minor (R3 W1) | R3 W1 — text: App. A.1, p. 17 "membership test by an adversary who holds ai and tests for an exact match" and "the data holder, who alone has them, can rank the records" | 4 — threat models for extraction and membership attacks are my research area; I checked the threat model and Section 5.3 of Carlini et al. (2023) against their arXiv text. | R3 | must_fix | re_analysis: App. A.1, p. 17 (also Impact Statement) | warn_basis: D4 |
| R42 | Report exposure per record and in the worst case, state the query-budget form, and add the one-line differential-privacy bound | SC-53, SC-54, SC-55 | Minor (R3 W2) | R3 W2 — text: App. A.1, p. 17 "the most exposed record is returned with probability at least" and "over the 48 conditions of Table 11 is 2.6 at h = 4 and 74.9 at h = 6" | 4 — privacy accounting (true- and false-positive rates, the hypothesis-testing view of differential privacy) is within my working knowledge. | R3 | must_fix | re_analysis: App. A.1, p. 17 | warn_basis: D4 |
| R43 | Add the odd-cycle inversion of blends to App. A.1, and state the harm model of blends in the Impact Statement | SC-56, SC-57 | Minor (R3 W3) | R3 W3 — text: App. A.1, p. 17 "Whether a blend leaks depends on the criterion" | 4 — reconstruction of training data is my area; the algebra below uses only the paper's own configuration, and I checked the instance-encoding attack on arXiv. | R3 | must_fix | section: App. A.1, p. 17 (also Impact Statement) | warn_basis: D4 |
| R44 | Make the replication and leakage terms consistent: map criteria to definitions, rename the trained-sample category, qualify thresholded copy shares, define "exposure", and report the Carlini et al. criterion | SC-58, SC-59, SC-60 | Minor (R3 W4) | R3 W4 — text: §7, p. 8 "Most off-support samples of a second integration at the same step are SSCD copies of one image" | 3 — copy detection is my area; how far the wording misleads is a judgement call. | R3 | must_fix | re_analysis: §7, p. 8 (also App. F.1, App. A.1) | warn_basis: D4 |
| R45 | Drop the §7 held-out control contrast, which is a floor effect, or report it with the conditional rates | SC-61 | Minor (R3 W5) | R3 W5 — text: §7, p. 8 "against 0.002 of held-out images (farther away)" | 3 — evaluation against non-member baselines is my area; this reading rests on the paper's own F.1 numbers. | R3 | must_fix | sentence: §7, p. 8 | warn_basis: D4 |
| R46 | Make the exact field the subject of the Impact Statement's opening sentence | SC-62 | Minor (R3 W6) | R3 W6 — text: Impact Statement, p. 9 "This work studies when conditional flow-matching samplers return training examples" | 3 — the next sentence restores the scope; the concern is readers who stop early. | R3 | must_fix | sentence: Impact Statement, p. 9 | warn_basis: D4 |

The `Sub-Claim(s)` column carries the Step 1b `sub_claim_id`(s) the item traces to. No item in this package lacks a sub-claim id.

### Required Item Details

> **Ordinal contract (#576/#670):** `R<n>` is a transport reference, never a work rank. Numbering follows the immutable Revision Roadmap's deterministic source-traceability order filtered to `obligation_class == must_fix`; it never reads author-selected display order or author triage. Required blocks are exactly `R1..R46` with no gaps, duplicates, or extras.

**R1: The significance case rests on a regime with no deployed counterpart**
- **Problem**: The headline blend results (Theorems 5.3–5.4, Proposition 5.5, Corollary C.15) need strictly positive priors, which come from label noise on identifying labels that are averaged, guided or composed across records. The manuscript states that no deployed pipeline does this, and App. A.1 adds that B has no direct analogue for class or text conditioning. A reader can therefore claim the threshold and the sign rule only for a stylised recipe.
- **Source**: EIC W1 (work/eic.phase2.md:98), Severity Major. DA-corroborated: DA M1 (work/da.phase2.md:89, MAJOR) reports the same sub-claim ("Appendix A.1 says B is not estimated and has no direct analogue for class or text conditioning"; the stated significance is "materially" weakened). The DA is not an independent seat and does not change the count.
- **Requirement**: State the limitation in the Introduction and the Conclusion. Lead the significance case with what is new and usable: the answer to the endpoint-selection question that the closest prior work leaves open, and the App. A.1 consequence that reductions in copying under label noise or early-withheld guidance do not come from the limiting target. The EIC also offers a stronger, optional remedy at substantial cost: a measured B in a pipeline that composes per-record conditioning signals.
- **Acceptance criteria**: §1 and §9 state that the blend results apply only to the positive-prior regime, which has no known deployed instance and no measured B, and the significance paragraph leads with the answer to the open question and the App. A.1 consequence.

**R2: Deployed composition under hard shared labels gets only a local result**
- **Problem**: In the regime where compositional generation is actually deployed, hard conditioning on shared class or text labels, Table 1 gives only the local result of Theorem B.7: the conjunction charges a two-class tie for every w ≥ 0. There is no global result, and the row for three or more fields is empty.
- **Source**: EIC W1 (work/eic.phase2.md:98), Severity Major.
- **Requirement**: State this limitation where significance is argued (§1, §9) and where Table 1 is discussed. The EIC's stronger, optional remedy, at substantial cost, is a global result for the conjunction under shared hard labels.
- **Acceptance criteria**: The Introduction and the Conclusion state that only the local Theorem B.7 result is available under hard shared labels and that combinations of three or more fields are not covered.

**R3: The learned-field evidence shows representability only with an oracle input**
- **Problem**: Contribution 4 rests on two things: a property the paper itself calls standard (a regular network has no endpoint atom), and negative evidence. Standard velocity MLPs miss the blend at every guidance strength, and networks reach the basin in more than one seed only with an input centred at a tie known in advance (Table 2).
- **Source**: EIC W2 (work/eic.phase2.md:109), Severity Minor.
- **Requirement**: Present item 4 of the Contributions as a scope result and a limitation rather than as a contribution. The EIC's stronger, optional remedy is a trained sampler without an oracle input whose mass near the midpoint tracks wc.
- **Acceptance criteria**: Contribution 4 and §§6–7 describe the learned-field results as a scope result and a limitation, and state that blends were reached only with the tie-centred oracle input.

**R4: No quantitative bridge from the t → 1 limit to a positive cutoff**
- **Problem**: The paper gives no bound that links the exact-field thresholds to the mass at a finite cutoff, and it notes that the mass near a tie at a positive cutoff is not bounded uniformly in h.
- **Source**: EIC W2 (work/eic.phase2.md:109), Severity Minor. DA-corroborated: DA M1 (work/da.phase2.md:89, MAJOR) reports the same sub-claim. At any fixed cutoff the partition is not uniform in h: by App. F.2, the two-field label average sends essentially every source to within 0.05 of the midpoint as h → 0, and wc also tends to 0. The two classes therefore separate only where εB is small. The two seats' severities differ (EIC Minor, DA MAJOR); the gap is shown, not arbitrated, because the DA is not an independent seat and does not change the count.
- **Requirement**: In §6 and §8, and wherever §1 and §9 summarise the reweighting/blend partition, state that the exact-field results are t → 1 limits at fixed h, that they give no bound at a positive cutoff, and that the near-tie mass is not bounded uniformly in h. The DA row's minimum remedy is shown beside it and is not counted: give the εB condition wherever the rule is stated, including the Abstract and Table 1, and note that Tables 2 and 18 sit at εB of order 10^−5. Stronger, optional options: a stability statement for fields close to the exact one near a tie (EIC), or a finite-cutoff comparison of the two classes over (h, ε) (DA).
- **Acceptance criteria**: §6, §8 and the §1 and §9 summaries of the partition state that it is a t → 1 limit at fixed h, with no bound at a positive cutoff that is uniform in h.

**R5: Prior-work credit for convex two-field mixtures**
- **Problem**: Contribution 3 and the opening of App. C.1 credit the fixed-strength reweighting result to Jiang & Ma (2026) with Liu & Zuazua (2026, version 2). The C.1 deduction, however, is written only for 1 + w ≥ 1, and it covers c ≤ 0 by swapping p and q. For convex mixtures c ∈ (0, 1), for example Theorem 5.1(e) with w ∈ [−1, 0) or a two-point Π, the Jiang & Ma factor is at least one, so no uniform bound follows. Liu & Zuazua prove convergence but not endpoints on the atoms from almost every initial point. Only the paper's own Theorem 5.1 delivers these cases.
- **Source**: EIC W3 (work/eic.phase2.md:118), Minor; R2 W1 (work/domain.phase2.md:72), Minor. Corroborated (2/4 non-DA seats).
- **Requirement**: State exactly which cases the deduction covers (c outside (0, 1)) in Contribution 3 and at the opening of App. C.1, and claim convex mixtures as new if they are (R2 Question 1).
- **Acceptance criteria**: Contribution 3 and App. C.1 restrict the prior-work route to c outside (0, 1) and attribute the case c ∈ (0, 1) to Theorem 5.1.

**R6: Circular positioning of the closest prior result**
- **Problem**: §5.1 sends the reader to Section 2 for the fixed-strength core, and Section 2 sends the reader back to Section 1 and App. C.1.
- **Source**: EIC W4 (work/eic.phase2.md:127), Minor; R2 W1 (work/domain.phase2.md:72, first of its "Two further points"), Minor. Corroborated (2/4 non-DA seats).
- **Requirement**: Make §2 state the prior fixed-strength result itself, so that the pointer in §5.1 resolves without a loop.
- **Acceptance criteria**: Following the §5.1 pointer leads to a §2 sentence that states the prior fixed-strength result, with no pointer back.

**R7: The main text leaves cited results and advertised claims to the appendix**
- **Problem**: Fact 4.1 and Theorem 4.2 carry main-text numbers but are stated only in App. A.3, while the main text cites their sub-parts. The formal statements behind three advertised claims are only in the appendix: negative prompts (Proposition C.8), the critical case w = wc (Theorem C.14, Corollary C.15) and hard conditioning (Theorems B.5, B.7). Proposition 5.5 has no proof idea beyond the identity in its part (a). Pages 1–8 point into the appendix more than fifty times, while about two-thirds of a page goes to Theorems 5.1–5.2.
- **Source**: EIC W6 (work/eic.phase2.md:143), Minor.
- **Requirement**:
  - State Corollary C.15 and Proposition C.8 in the main text.
  - Add a two-line proof idea for Proposition 5.5.
  - State Fact 4.1 and Theorem 4.2 in the main text, or renumber them as appendix results.
  - Recover the space from §§5.1–5.2 and from the numerical detail of §7.
- **Acceptance criteria**: Corollary C.15, Proposition C.8 and a proof idea for Proposition 5.5 appear on pages 1–8, and no result numbered in the main text is stated only in the appendix.

**R8: The abstract**
- **Problem**: The abstract has eight sentences and about 270 words, more than ICML's guidance of ideally four to six sentences. It introduces profiles, face conditions and log-odds ±2B before defining them.
- **Source**: EIC W7 (work/eic.phase2.md:160), Minor.
- **Requirement**: Keep the question, the reweighting result, the sign rule with its threshold, the contrast with hard conditioning and the caveat about learned networks. Move the spectral criterion and negative prompts to the Introduction.
- **Acceptance criteria**: The abstract meets ICML's sentence guidance and uses no term it leaves undefined.

**R9: B and wc change meaning**
- **Problem**: B has three meanings: the half log-odds B(p) in (12); u0ℓ/h² in Theorem 5.3; and, on the triangle and the simplex, the prior log-weight of the favoured vertex. Likewise, wc is 1/sinh²B for two atoms but (1 − m²)/m² for the triangle. The rows of Table 2 cannot be compared without App. A.
- **Source**: EIC W8 (work/eic.phase2.md:169), Minor.
- **Requirement**: Use a distinct symbol for the vertex weight, and give the triangle's wc in the Table 2 caption.
- **Acceptance criteria**: Table 2 can be read without App. A, because its caption defines each row's parameter and the triangle's wc.

**R10: Dependence on an extended version outside the archival record**
- **Problem**: The floating-point checks of App. F.2 rest on Propositions F.4 and F.10–F.12 of a separate extended version in the supplementary material, which ICML 2027 does not publish with the camera-ready paper. Internal artefact paths also appear inside proof sections (for example App. C.9).
- **Source**: EIC W9 (work/eic.phase2.md:183), Minor.
- **Requirement**: Fold the needed statements into the appendix, and keep artefact paths in the reproducibility statement.
- **Acceptance criteria**: Every result that App. F.2 relies on is stated in the 87-page paper, and no proof section contains an artefact path.

**R11: Remark C.6(iii)**
- **Problem**: The remark calls r = 1 an extra hypothesis and says that the basin interval and Pr(X₁ = z) depend on the pair separation r. Under the change of variables q(t) = λ(t) y(s(t)), the set of ⟨x₀, e⟩ that end at z does not depend on r. R1 confirms this numerically: the basin edge is 1.6036625 and P₀ = 0.8912 for r = 0.5, 1 and 2. Theorem 5.3(a)–(c), Table 17 and Figure 2(b) therefore hold for any two atoms in R^d under N(0, I_d).
- **Source**: R1 W1 (work/methodology.phase2.md:66), Minor.
- **Requirement**: Replace the last clause by the r-invariance statement with its two-line proof, and drop "extra hypothesis" (R1 Question 4).
- **Acceptance criteria**: Remark C.6(iii) states and proves that Pr(X₁ = z) does not depend on r.

**R12: Corollary C.15(c)**
- **Problem**: Part (c) asserts that Pr(X₁ = z) > 0 exactly when w > wc, for every source that charges every nonempty open set. The direction w ≤ wc ⇒ Pr = 0, however, holds only for absolutely continuous sources; ½N(0, 1) + ½δ₀ is a counterexample. No main-text claim is affected.
- **Source**: R1 W2 (work/methodology.phase2.md:73), Minor.
- **Requirement**: Change the condition to "if the source is absolutely continuous and charges every nonempty open set".
- **Acceptance criteria**: Corollary C.15(c) carries the absolute-continuity hypothesis.

**R13: The proof idea of Theorem 5.1**
- **Problem**: The sketch calls the flow the gradient flow of E = ½‖x‖² − F and says that F's time dependence only lowers E. By Lemma C.1(a), however, the explicit τ-derivative of E has a nonnegative term that can dominate, as a one-atom example shows. The appendix proof is correct only because it uses W = E + ½εR². The (S2) half of the sentence, "keeps Θ away from zero near off-support limits", fails pointwise: in Example A.1, Θ → 0 near the midpoint. App. C.4 obtains the lower bound only at good times.
- **Source**: R1 W3 (work/methodology.phase2.md:80), Minor.
- **Requirement**: State the energy with the ½εR² term. Say that Θ is bounded below whenever m_Π is away from the atoms, which holds on most of each late unit time interval. Make the same edit in Table 5 and in the C.4 overview.
- **Acceptance criteria**: The §5.1 proof idea, Table 5 and the C.4 overview name W = E + ½εR² and state the good-times lower bound on Θ.

**R14: The (S2) gloss for signed Θ**
- **Problem**: The template admits signed combinations, so Θ can be negative. A positive liminf of unit-interval averages of Θ then does not give ∫(βΘ − d) dτ → +∞, because β weights the end of each interval more heavily. R1's closed-form counterexample takes Θ = 3 on the first half of each interval and Θ = −2 on the second; with β = e^{2τ} − e^τ the integral over an interval is −2.09 e^{2n} + O(eⁿ). No proof relies on the gloss as worded.
- **Source**: R1 W4 (work/methodology.phase2.md:87), Minor.
- **Requirement**: Restrict the gloss to Θ ≥ 0, or state the condition the proofs actually use: the positive part bounded below on average, and the integral of the negative part over each unit interval tending to 0.
- **Acceptance criteria**: The gloss in App. A.3 is either restricted to Θ ≥ 0 or states the condition the proofs use.

**R15: Exactness of the matrix threshold**
- **Problem**: The sentence after Theorem 5.4 implies that wc of (10) is the exact threshold for Pr(X₁ = z) > 0 in symmetric configurations such as the regular simplex. The proof of (d) gives only Γ_w(ξ⋆) ≺ 0 ⇔ w > wc, which holds in every configuration with a common equilibrium. The converse is proved only for two-atom ties (Theorem C.14, Corollary C.15). For the regular simplex with N ≥ 3, Γ(0) = 0 on the whole of L at w = wc, which lies outside parts (a)–(c) and outside Theorems C.13–C.14. The Introduction carries the right qualifier, but §5.4 drops it.
- **Source**: R1 W5 (work/methodology.phase2.md:94), Minor. The DA's rebuild of the argument chain reads the same sentence as correct (Part 4, §4.5, note f). The DA is not counted.
- **Requirement**: Say that, in every configuration with a common equilibrium, wc is exactly where ξ⋆ becomes a sink and is sufficient for a blend, and that exactness for Pr(X₁ = z) is proved for two-atom ties (Corollary C.15). Alternatively, supply the argument for the regular simplex (R1 Question 3).
- **Acceptance criteria**: §5.4 no longer implies exactness of Pr(X₁ = z) beyond two-atom ties, unless a proof for the regular simplex is added.

**R16: The symmetric log-odds hypothesis is dropped**
- **Problem**: The §1 sentence assumes only "two conditions that favour different examples", and the Table 1 conjunction cell states "positive probability exactly for w > wc" with no hypothesis. Theorem 5.3, Proposition 5.5(c) and Corollary C.15 all assume half log-odds ±B, and 0 at the tie. The paper's own App. A.3 example (conditional odds 3 and 4/5 with a uniform unconditional prior) favours different examples, yet its midpoint repels for every w ≥ 0.
- **Source**: R1 W6 (work/methodology.phase2.md:101), Minor.
- **Requirement**: Write "two conditions with half log-odds ±B at a tie" in the Introduction. Add the same hypothesis to the Table 1 cell, and point to Proposition 5.5 and Theorem 5.4 for other cases.
- **Acceptance criteria**: The §1 sentence and the Table 1 conjunction cell both carry the ±B hypothesis.

**R17: Hard-conditioning guidance: the sign condition and an unnumbered schedule result**
- **Problem**: Theorem 5.2(b) is proved for fixed w ≥ 0; Step 3 of its proof in C.5 uses w ≥ 0. The Impact Statement nonetheless says "fixed guidance" with no sign condition, and App. A.3 states the O(ε^{−γ}) schedule claim without w ≥ 0. With w = −3/4 under an identifying hard label, the flow blends: sources at −10, −3 and −1 end at −½. Table 1 also credits "(Thm. 5.2)" for bounded nonnegative schedules under hard identifying labels, a case proved only in the unnumbered paragraph that closes the C.5 proof.
- **Source**: R1 W7 (work/methodology.phase2.md:108), Minor.
- **Requirement**:
  - Promote the C.5 paragraph to a numbered part (b′) for measurable w with 0 ≤ w(t) ≤ W₀ε^{−γ} on [t₀, 1).
  - Cite (b′) in Table 1 and App. A.3.
  - Add "w ≥ 0" to the Impact Statement and to App. A.3.
- **Acceptance criteria**: A numbered statement covers the hard-label schedule case and is cited in Table 1 and App. A.3, and every hard-conditioning guidance claim carries w ≥ 0.

**R18: The F.2 robustness claim for the combined perturbation**
- **Problem**: The text states neither the weight-to-B pairing nor the sign of B_u for "a combination of all three", and the result depends strongly on both. Under the convention of Theorem 5.3(c), R1 obtains 0.661 and 0.289, the latter with a basin that does not contain 0. With B_u = −0.3, R1 obtains 0 and 0.759. Only a reading that contradicts the stated convention falls in [0.71, 0.86]. Theorem 5.3(c) is a local existence statement and predicts no numerical range. Algorithm 1 seeds its bisection at x₀ = 0, which is valid only for symmetric F_w, and the text does not say how the asymmetric runs were seeded.
- **Source**: R1 W8 (work/methodology.phase2.md:119), Minor.
- **Requirement**:
  - State the exact configuration, and report its value and the observed range.
  - Replace "as Theorem 5.3(c) predicts" with "consistent with Theorem 5.3(c)".
  - Describe the bisection seed for asymmetric F (R1 Question 1).
- **Acceptance criteria**: App. F.2 gives the configuration, value, range and seeding rule, so that a reader can reproduce the combined-perturbation number, and it no longer says that Theorem 5.3(c) predicts the range.

**R19: The near-threshold points of Figure 2(b)**
- **Problem**: Figure 2(b) plots about ten points per B, at w/wc − 1 from about 10^{−3.5} up to 9. Table 17 lists only w/wc ∈ {≤ 0.9, 1.1, 2, 10} and w ∈ {1, 3}. The plotted values that support "grows linearly just above it" therefore have no numerical source, and the F.2 sentence overstates what Table 17 contains.
- **Source**: R1 W9 (work/methodology.phase2.md:130), Minor.
- **Requirement**: Tabulate the plotted near-threshold probabilities for B = 1, 2, 3, or reword the F.2 sentence.
- **Acceptance criteria**: Every point plotted in Figure 2(b) has a tabulated value, or the F.2 sentence no longer claims that Table 17 lists them.

**R20: The protocol behind the count of 143 of 3841**
- **Problem**: §7 and App. A.4 cite "143 of 3841" random signed combinations as evidence for Proposition 5.5 and for its insufficiency. The paper does not give how the combinations were sampled (number of fields, B(p), coefficients, and whether the coefficients sum to one), the rule that detected a profile (grid, range, tolerance), or how many sampled combinations subtract an intermediate prior without having a sink.
- **Source**: R1 W10 (work/methodology.phase2.md:137), Minor.
- **Requirement**: Add two or three sentences with these details to App. F.2 (R1 Question 2).
- **Acceptance criteria**: App. F.2 states the sampling law and the detection rule, and gives the count of combinations that subtract an intermediate prior without a sink.

**R21: The Table 16 caption**
- **Problem**: The caption gives 0.42 and 0.29 at 2 and 5 wc. F.2 reports 0.409 and 0.294 on 32768 sources, and Table 2 and the Table 18 caption give 0.426 and 0.306 on 4096 sources. The caption's 0.42 rounds from neither. No conclusion changes.
- **Source**: R1 W11 (work/methodology.phase2.md:144), Minor.
- **Requirement**: Print F.2's values, or name the sample behind the caption and give its counts.
- **Acceptance criteria**: The values in the Table 16 caption match a reported estimate, with its sample size.

**R22: The Table 6 pointer**
- **Problem**: At a simplex edge midpoint the effective strength is w′ = 2(1 + w)/N − 1. It is negative for 0 ≤ w < N/2 − 1, while Theorem C.14 assumes 0 ≤ w′ ≤ wc. The claim of probability 0 still holds there through Proposition 5.5(a); only the pointer is incomplete.
- **Source**: R1 W12 (work/methodology.phase2.md:151), Minor.
- **Requirement**: Cite Proposition 5.5(a) for w′ ≤ 0 and Theorem C.14 for 0 ≤ w′ ≤ wc, or extend the C.9 setting to w′ ≥ −1.
- **Acceptance criteria**: The last row of Table 6 cites a result that covers every w it addresses.

**R23: The exceptional hyperplane in Example A.1**
- **Problem**: The exceptional set is {x₀ : ν·x₀ = 0}. For the midpoint c, ν·c = (‖a₁‖² − ‖a₂‖²)/4, so the hyperplane passes through the midpoint exactly when the two atoms have equal norm. The remark says that it does not pass through the midpoint.
- **Source**: R1 W13 (work/methodology.phase2.md:158), Minor. R2 S1 confirms the source-mean part and is silent on the midpoint clause (Part 4, §4.5, note a).
- **Requirement**: Add "unless ‖a₁‖ = ‖a₂‖".
- **Acceptance criteria**: The remark states the equal-norm exception.

**R24: The Lipschitz order in §6**
- **Problem**: At a two-atom tie, the spatial derivative of the exact velocity is of order ε^{−3}. Only the data predictor (the posterior mean) has a slope of order ε^{−2}. Yet §6 attributes ε^{−2} to "the exact field", which §6 treats as the velocity.
- **Source**: R1 W14 (work/methodology.phase2.md:165), Minor.
- **Requirement**: Write "of order ε^{−2} for a data predictor (ε^{−3} for the velocity)".
- **Acceptance criteria**: §6 states the order separately for the data predictor and for the velocity.

**R25: Credit for the qualitative core of Theorem B.5**
- **Problem**: By eq. (5), the hard conjunction at identifying labels is a positive-weight combination of two finite atomic laws at λ = 1 + w. After the change of variables in App. C.1, this meets the hypotheses of Liu & Zuazua (2026, Theorem 2.5), whose equilibrium set reduces to x*_w. Their theorem therefore already gives that every trajectory converges to x*_w. Theorem B.5 cites no prior work, and the C.1 list of hard-conditioning consequences leaves this case out.
- **Source**: R2 W2 (work/domain.phase2.md:89), Minor.
- **Requirement**: Credit Liu & Zuazua for the qualitative core, and state what B.5 adds: the proximal characterisation, the quantitative bound, and parts (c) and (d) (R2 Question 2).
- **Acceptance criteria**: Theorem B.5 and the Table 1 cell for the conjunction under hard identifying labels credit Liu & Zuazua (2026, Theorem 2.5(i)) for convergence to x*_w.

**R26: Credit for eq. (5)**
- **Problem**: Dasgupta et al. (version 3, §3.2, eqs. (32)–(41)) show that, with a partition-of-unity basis that interpolates the training labels, every sample arrives at the weighted training mean. This is the identity of eq. (5), and it also gives the Table 1 entries for label averaging and for fixed affine two-field combinations under identifying hard labels. The manuscript states the result in the Abstract and the Conclusion without credit, and cites Dasgupta et al. only for §3.3. Their overtrained-network result also bears on whether trained samplers reach blends.
- **Source**: R2 W3 (work/domain.phase2.md:101), Minor.
- **Requirement**: Credit Dasgupta et al. at eq. (5) and in the related Table 1 entries. Note their trained-network observation where the paper discusses whether trained samplers reach blends (R2 Question 2).
- **Acceptance criteria**: Eq. (5) and the related Table 1 entries cite Dasgupta et al. (2026, §3.2).

**R27: Biroli & Mézard (2023)**
- **Problem**: §1, §2 and App. A.2 cite Biroli & Mézard (2023) for the claim that the empirical minimiser memorises and that the exact flow returns training examples almost surely. That paper studies a Gaussian model and the Curie-Weiss model, and it does not contain the claim. The co-cited works carry it; Biroli et al. (2024) is probably the intended reference.
- **Source**: R2 W4 (work/domain.phase2.md:109), Minor.
- **Requirement**: Remove the citation from that claim, or replace it with the intended reference.
- **Acceptance criteria**: No passage cites Biroli & Mézard (2023) for memorisation by the empirical minimiser.

**R28: Wan et al. (2025)**
- **Problem**: App. C.1 says that Wan et al. analyse the flow-matching ODE directly. Their Proposition 2.2, however, uses x_σ = x_t/α_t with σ = β_t/α_t, which for α_t = t and β_t = 1 − t is the change of variables of C.1 (y = x/t, ς = ε/t). C.1 presents that change of variables without a citation. No result depends on it.
- **Source**: R2 W5 (work/domain.phase2.md:115), Minor.
- **Requirement**: Correct the description of Wan et al., and credit them for the change of variables.
- **Acceptance criteria**: App. C.1 describes Wan et al. as analysing the same heat-flow ODE and cites them for the change of variables.

**R29: Wu et al. (2024)**
- **Problem**: §2 and App. A.2 cite Wu et al. (2024) for the claim that guidance does not sample the guided target law. For Gaussian mixtures, Wu et al. prove that guidance raises classification confidence and lowers differential entropy, and they make no statement about the tilted law. The claim belongs to Chidambaram et al. (2024) and to Bradley & Nakkiran (2025, Theorem 2), which is already in the bibliography.
- **Source**: R2 W6 (work/domain.phase2.md:121), Minor.
- **Requirement**: Cite Chidambaram et al. and Bradley & Nakkiran (Theorem 2) for the claim instead of Wu et al.
- **Acceptance criteria**: In §2 and App. A.2, only works that make the claim are cited for it.

**R30: The predictor-corrector reading**
- **Problem**: App. A.2 says that, with exact denoisers, guidance acts as a predictor-corrector. Bradley & Nakkiran prove this only in the SDE limit and only for the stochastic CFG variant (Theorem 3), and they say they cannot extend it to the deterministic variant. The manuscript analyses only the deterministic flow.
- **Source**: R2 W7 (work/domain.phase2.md:127), Minor.
- **Requirement**: State the restriction to stochastic sampling, and say that the reading does not carry over to the deterministic flows studied here.
- **Acceptance criteria**: App. A.2 restricts the predictor-corrector reading to the stochastic variant.

**R31: Kim et al. (2026)**
- **Problem**: The Impact Statement and App. A.2 present Kim et al. as a report on trained models. The cited NeurIPS 2026 version (arXiv v2) is a theory paper. It assumes Bayes-optimal (posterior-mean) predictions on a finite training set, which makes it the nearest prior theory for Theorem 5.2(b) and for the Table 1 cell on guidance under hard identifying labels. The paper's novelty stands, because Kim et al. prove no almost-sure atomic endpoints and do not treat composition.
- **Source**: R2 W8 (work/domain.phase2.md:133), Minor.
- **Requirement**: Describe Kim et al. as theory of the exact predictor under guidance, and position Theorem 5.2(b) against it.
- **Acceptance criteria**: The Impact Statement and App. A.2 describe Kim et al. (2026) as theory of the exact predictor and state how Theorem 5.2(b) goes beyond it.

**R32: Recent closely related analyses**
- **Problem**: Section 2 and App. A.2 do not discuss four closely related works:
  - Pierret et al. (2026): basins of the exact semi-discrete flow-matching field.
  - Jin, Shi & Gu (ICLR 2026): CFG basins that do not depend on the guidance weight.
  - Ventura et al. (NeurIPS 2026): exact-score CFG, and a schedule negative near the data end, the class §8 lists as not covered.
  - Skreta, Akhound-Sadegh et al. (ICML 2025): a Feynman-Kac sampler for the product-of-experts target.

  R2 notes that two of them may postdate the manuscript. None pre-empts the positive-prior results.
- **Source**: R2 W9 (work/domain.phase2.md:145), Minor.
- **Requirement**: Discuss each work at the statement it bears on: Fact 4.1, Theorem 4.2 and Example A.1; "guidance only reweights"; the schedules §8 does not cover; and the product target in A.2.
- **Acceptance criteria**: §2 or App. A.2 discusses the four works at the statements named, noting any that may postdate the manuscript.

**R33: The transfer to text-to-image studies**
- **Problem**: Every theorem concerns the velocity field of the linear interpolant (Assumption 1(ii)). Yet App. A.1 and the Impact Statement draw a conclusion about reductions in the copy share in Somepalli et al. (2023a) and Jain et al. (2025), which use variance-preserving latent diffusion with noise or v prediction. The transfer holds for deterministic samplers, for two reasons: the probability-flow ODE reparametrised by the noise-to-signal ratio is the heat-flow ODE of C.1, and the combination coefficients sum to one. The paper states neither step, and it does not say whether those studies sampled deterministically.
- **Source**: R2 W10 (work/domain.phase2.md:155), Minor. The DA's peripheral item m4, outside its issue tables, makes the same point; it is recorded in Part 4 and not counted.
- **Requirement**: Add one paragraph that states both steps and which samplers those studies used, or narrow the claim to the case where the steps hold (R2 Question 3).
- **Acceptance criteria**: App. A.1 states the bridge from the linear-interpolant velocity field to the cited studies' models and samplers, or confines the claim to settings where the bridge holds.

**R34: The score-smoothing route**
- **Problem**: §2 lists Aithal et al. (2024) as a closed-form route off the training set, but their study is empirical, on trained networks, and finds no mode interpolation with the true score. Conversely, Scarvelis et al. (2025, Theorem 5.1) give closed-form endpoints off the atoms, at barycentres, but are cited only for a kernel reading.
- **Source**: R2 W11 (work/domain.phase2.md:167), Minor.
- **Requirement**: Move Aithal et al. out of the closed-form routes (App. A.2 already describes them correctly), and relate Scarvelis et al.'s barycentre endpoints to the paper's blends.
- **Acceptance criteria**: The closed-form routes in §2 contain only closed-form analyses, and they include Scarvelis et al.'s barycentre endpoints with their relation to the blends.

**R35: The glossary entry for blend**
- **Problem**: Table 3 says a blend occurs only under a signed combination of fields. Under hard conditioning, however, the unsigned two-field average sends every source to a weighted average of atoms (eq. (5), Table 1), and class-label averaging at w = 0 charges a two-class tie (Theorem B.7(c)).
- **Source**: R2 W12 (work/domain.phase2.md:175), Minor. The DA's peripheral item m1 makes the same point and adds App. A.2, p. 18; it is recorded in Part 4 and not counted.
- **Requirement**: Restrict the qualifier to positive priors (R2 Question 4).
- **Acceptance criteria**: The Table 3 entry restricts "only under a signed combination" to positive priors.

**R36: Vastola and Bertrand et al.**
- **Problem**: App. A.2 lists Vastola (2025) among works in which trained denoisers generalise. It then cites Bertrand et al. (2025) as showing that in flow matching this departure is not caused by the stochasticity of the target. That stochasticity is Vastola's mechanism, and Bertrand et al. name Vastola as the view they challenge.
- **Source**: R2 W13 (work/domain.phase2.md:181), Minor.
- **Requirement**: State that the two works disagree, and on what.
- **Acceptance criteria**: App. A.2 presents Bertrand et al. as disputing Vastola's mechanism.

**R37: The memorisation criteria in §7**
- **Problem**: §7 reports off-support fractions under a nearest-to-second-nearest ratio test and copy shares under SSCD at cosine 0.5. Pages 1–8 neither cite Yoon et al. (2023) or Pizzi et al. (2022) nor spell out SSCD; both criteria are attributed only in Appendices A.1 and F.1.
- **Source**: R2 W14 (work/domain.phase2.md:187), Minor.
- **Requirement**: Name and cite both criteria where the numbers appear, and spell out SSCD.
- **Acceptance criteria**: §7 cites Yoon et al. (2023) and Pizzi et al. (2022) and expands SSCD at first use.

**R38: Chen et al. (2024)**
- **Problem**: Right after describing Chen et al.'s anti-memorisation guidance, App. A.2 says that guidance combining two exact fields falls under Theorem 5.2. Chen et al.'s method does not fit that description:
  - it is switched on by a state-dependent indicator;
  - its scales depend on a similarity;
  - it uses the caption of the nearest neighbour;
  - one of its terms is a similarity gradient.

  Theorem 5.2 covers only constant or time-only coefficients. The same paragraph excludes dynamic negative guidance for exactly this reason.
- **Source**: R2 W15 (work/domain.phase2.md:197), Minor.
- **Requirement**: Add the same caveat for Chen et al.
- **Acceptance criteria**: App. A.2 states that Chen et al.'s method is not covered by Theorem 5.2.

**R39: Credit in Example A.1**
- **Problem**: Example A.1 credits Remark 2.7 of Liu & Zuazua (2026), which gives the one-dimensional field and only the midpoint case. The full planar example is in Liu & Zuazua (2025, version 3, Remark 3.6 and Figure 3), which the manuscript cites only for Theorem 3.7. This is a matter of credit, not of novelty.
- **Source**: R2 W16 (work/domain.phase2.md:209), Minor.
- **Requirement**: Credit each paper for what it states.
- **Acceptance criteria**: Example A.1 cites Liu & Zuazua (2025, Remark 3.6, Figure 3) for the planar example.

**R40: The Table 8 row label**
- **Problem**: Theorem 3 of Azangulov et al. (2026) assumes positive bounded guidance; the extension to guidance above −1/2 is their Remark 4. App. A.2 cites both correctly; only the row label in Table 8 is wrong.
- **Source**: R2 W17 (work/domain.phase2.md:215), Minor.
- **Requirement**: Relabel the row.
- **Acceptance criteria**: The Table 8 row attributes the −1/2 bound to Remark 4.

**R41: The adversary model**
- **Problem**: The only formal privacy reading in App. A.1 is a membership test by an adversary who already holds the record, and the same passage presents label-based ranking of records as a capability of the data holder, "who alone has" the labels. The cited extraction work assumes a different adversary. Carlini et al. (2023) give their adversary training captions but not the images, and their §5.3 attacks CIFAR-10 diffusion models by inpainting. The manuscript's CIFAR-10 design ("the label of an image is its top half") instantiates that threat model. When captions are public, an adversary holds the labels it needs to rank records.
- **Source**: R3 W1 (work/perspective.phase2.md:77), Minor. The DA's peripheral item m5 challenges the same premise by a different route; it is recorded in Part 4 and not counted.
- **Requirement**:
  - Add the label-holding adversary to App. A.1 and the Impact Statement.
  - Report p_i^(h)(y^i) at the 48 CIFAR-10 training conditions as that adversary's one-query success probability.
  - Cite Carlini et al. (2023, §5.3).
  - Replace "who alone has them" with a statement of when labels are public.
- **Acceptance criteria**: App. A.1 and the Impact Statement treat the label-holding adversary, cite the inpainting threat model and report the 48 one-query success probabilities, and they no longer assert that only the data holder has the labels.

**R42: Per-record, worst-case and query-budget exposure**
- **Problem**: App. A.1 summarises exposure by n_eff at a single query, averaged over 48 conditions. R3 draws three consequences:
  - (i) The mean hides the most exposed records: records with isolated labels stay exposed, label noise at a fixed query moves exposure between records rather than removing it, and an adversary-chosen query can push the weight of a record whose label is a vertex of the labels' convex hull toward one.
  - (ii) M queries return record i at least once with probability 1 − (1 − p_i)^M, so the weights set a query budget, not whether a record can be returned.
  - (iii) The membership reading implies that any (ε, δ)-DP claim for one exact-field sample needs δ ≥ max_i p_i^(h)(y) ≥ 1/N.
- **Source**: R3 W2 (work/perspective.phase2.md:93), Minor.
- **Requirement**:
  - Report the distribution (minimum, median, maximum) of the self-weight and of max_i p_i^(h)(y) over the conditions.
  - State the query-budget form and the limit under an adversary-chosen query.
  - Add the one-line DP bound (R3 Question 1).
- **Acceptance criteria**: App. A.1 reports the per-record distribution, the query-budget form, the limit under an adversary-chosen query, and the DP lower bound on δ.

**R43: Leakage through blends**
- **Problem**: App. A.1 treats a blend as leaking only to an adversary who holds one endpoint (a_j = 2z − a_i). Whenever the charged midpoints contain an odd cycle, however, the atoms are linear functions of the blends alone, for example a_i = m_ij + m_ik − m_jk; on the triangle, a_k = 3c − 2m_ij. No record is needed, and at 10wc the blends carry nearly all the mass. The Impact Statement also calls blends a risk without stating the harm model. Under the exact field every output that is not a blend is a verbatim record, so what blends add is leakage that passes nearest-neighbour audits.
- **Source**: R3 W3 (work/perspective.phase2.md:115), Minor.
- **Requirement**: Add the odd-cycle inversion to App. A.1, and state the harm model of blends in the Impact Statement.
- **Acceptance criteria**: App. A.1 states the odd-cycle inversion, and the Impact Statement states what harm blends add relative to verbatim outputs.

**R44: Replication and leakage terminology**
- **Problem**: The paper uses four operational notions of replication:
  - membership of the support, in the theory;
  - the ratio test of Yoon et al., which the paper calls the memorisation test;
  - SSCD cosine at 0.5 and 0.608;
  - the criterion of Carlini et al. (2023, §5.1), invoked for an exact midpoint but never applied to the CIFAR-10 samples.

  The labels then cross over:
  - §7 calls samples "off-support" that are mostly SSCD copies; by R3's arithmetic, about 0.95 and 0.93 of all samples are SSCD copies at a threshold that flags 5% of non-members.
  - "Copy share" means the exact-atom share in the theory but an SSCD share in F.1.
  - "Exposure" is used informally, although in privacy it names a canary metric.
- **Source**: R3 W4 (work/perspective.phase2.md:129), Minor.
- **Requirement**:
  - Add a short table that maps each criterion, including "exposure", to its definition and to the passages that use it.
  - Rename the trained-sample category, for example to "fails the one-third ratio test".
  - Qualify the copy share whenever it is thresholded.
  - Report the Carlini et al. criterion for the CIFAR-10 samples (R3 Question 4).
- **Acceptance criteria**: Each replication term has one stated definition that is used consistently, the trained-sample category is renamed, and the Carlini et al. criterion is reported for the CIFAR-10 samples.

**R45: The control contrast in §7**
- **Problem**: §7 contrasts the 0.170 of off-support samples whose SSCD cosine to a pair average exceeds 0.5 with 0.002 of held-out images. F.1 shows that the contrast carries no information about blending:
  - without the cosine floor the order reverses: 0.455–0.465 of test images against 0.290 and 0.318 of samples;
  - among images that clear the floor, the rates are similar;
  - the contrast comes from the samples lying closer to the training set (median nearest distance 6.5 against 20.6).
- **Source**: R3 W5 (work/perspective.phase2.md:152), Minor.
- **Requirement**: Drop the held-out comparison from §7, or report the conditional rates. A control matched in distance to the training set is optional.
- **Acceptance criteria**: §7 either omits the 0.170-against-0.002 contrast or reports it with the conditional rates, which remove the floor effect.

**R46: The opening of the Impact Statement**
- **Problem**: The first sentence of the Impact Statement names conditional flow-matching samplers in general as its subject. The restriction to the exact field arrives only in the second sentence, whereas the rest of the paper states the scope first.
- **Source**: R3 W6 (work/perspective.phase2.md:165), Minor.
- **Requirement**: Make the exact field the subject of the opening sentence, and keep the definition of a leak as it stands.
- **Acceptance criteria**: The first sentence of the Impact Statement names the exact field as its subject.

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review.

---

## Part 2: Revision Roadmap

No block manifest is bound, because this is a LaTeX/PDF submission rather than an anchorized draft. The `revision-roadmap/1.1` JSON is therefore not emitted, and each row's locator is the manuscript section, appendix, table, figure, equation or page taken from the driving finding's Evidence Anchor.

> The `Sub-Claim(s)` column carries the Step 1b `sub_claim_id`(s) each item traces to, so the decomposed granularity survives to the output boundary. Rows follow immutable source order: seat order EIC, R1, R2, R3, DA, then finding ordinal. A row with two sources sits at its first source. The DA's MAJOR row M1 has no row of its own; it is a corroborating source of SC-1 and SC-4.

**Obligation rule applied.** All six dimensions are at warn, and both fired conditions (F3, F5) are driven by those warns. A sub-claim is must_fix when a finding that raises it is named by its seat as part of the basis of that seat's warn score:
- Reviewer 1's criterion table: W1–W4 and W8–W13 for D1; W5–W7 and W14 for D3.
- Reviewer 2's D2 verdict: all seventeen findings.
- Reviewer 3's criterion table: W1–W6 for D4.
- The Journal-Fit Reviewer's two reservations: (i) W1–W2 for D6, and (ii) W6–W9 for D5.

The EIC W1 sub-claims are also must_fix as a Major finding. EIC W3, W4 and W5 are not among the Journal-Fit Reviewer's warn-setting reservations. Their sub-claims are should_fix unless a warn-setting finding of another seat raises the same sub-claim; that is the case for SC-5 and SC-6, through R2 W1. No VALIDATED or UNRESOLVED DA CRITICAL exists.

**Typed fields.**
- Cost scope types: `sentence`, `section`, `re_analysis`, `new_data`, `other`, each followed by a locator.
- Bounded consequence codes (the closed set used here):
  - `warn_basis:<Dn>`: the driving seat names the finding as part of the basis of its warn on Dn. While the finding is unresolved, it bears on F5, and also on F3 when Dn is one of the mandatory D1, D2, D3 or D6.
  - `response_only:<locator>`: no seat ties the finding to a dimension score. A response is owed, but no gate attaches.

### Required Revisions (Must Fix)

> **Ordinal contract (#576/#670):** `R<n>` follows immutable roadmap source order filtered to `obligation_class == must_fix`; author-selected display order and triage never enter the derivation. Blocks are exactly `R1..R46`. Each Acceptance criteria value is a single-line bullet in Part 1, Required Item Details.

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Re-centre the significance case in §1 and §9: state that the blend results hold only in a positive-prior regime with no deployed counterpart, and lead with what is new and usable | SC-1 | Major (EIC W1); DA M1: MAJOR (band; DA-corroborating, not counted) | EIC W1 — text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value"; DA M1 — text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | EIC W1: 4 — area-chair competence in the theory of flow and diffusion samplers; significance is this seat's remit, and I checked the facts about the regime in §1, Table 1 and App. A.1; DA M1: 4: I checked the limit argument, Table 15 and Theorem B.5(e) in the manuscript; weighing significance is a judgement | EIC (DA-corroborated: DA M1) | must_fix | section: §1, p. 2 (also §9 per remedy) | warn_basis: D6 |
| R2 | State that, in the deployed regime of hard conditioning on shared labels, composition has only the local result of Theorem B.7 (no global result, no row for three or more fields) | SC-2 | Major (EIC W1) | EIC W1 — text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value" | 4 — area-chair competence in the theory of flow and diffusion samplers; significance is this seat's remit, and I checked the facts about the regime in §1, Table 1 and App. A.1 | EIC | must_fix | sentence: §1, p. 2; Table 1 (also §9) | warn_basis: D6 |
| R3 | Present Contribution 4 as a scope result and a limitation: learned networks reach the blend basin only with a tie-centred oracle input | SC-3 | Minor (EIC W2) | EIC W2 — text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation" | 4 — checked §6, §7, Table 2 and the statement of Proposition D.1 | EIC | must_fix | section: §6, p. 7 (also §1 Contribution 4, §7) | warn_basis: D6 |
| R4 | State that no bound links the t → 1 thresholds to the mass at a positive cutoff, and that the near-tie mass is not bounded uniformly in h | SC-4 | Minor (EIC W2); DA M1: MAJOR (band; DA-corroborating, not counted) | EIC W2 — text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation"; DA M1 — text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | EIC W2: 4 — checked §6, §7, Table 2 and the statement of Proposition D.1; DA M1: 4: I checked the limit argument, Table 15 and Theorem B.5(e) in the manuscript; weighing significance is a judgement | EIC (DA-corroborated: DA M1) | must_fix | sentence: §6, p. 7; App. F.2, p. 78 (also §1, §8, §9) | warn_basis: D6 |
| R5 | Restrict the prior-work attribution in Contribution 3 and App. C.1 to the cases the C.1 deduction covers, and state that convex mixtures c ∈ (0, 1) follow only from Theorem 5.1 | SC-5 | Minor (EIC W3); Minor (R2 W1) | EIC W3 — text: §5.1, p. 4 "whose fixed-strength core follows from prior work (Section 2)"; R2 W1 — text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength" | EIC W3: 3 — checked App. C.1 and the statements of the two cited theorems in the pinned arXiv versions; did not look for another route; R2 W1: 4 — I checked the sign in the C.1 deduction and read Liu & Zuazua v2 Theorem 2.5 and Section 7 myself; I did not read Jiang & Ma. | EIC, R2 | must_fix | sentence: §5.1, p. 4; §1 Contributions item 3, p. 2; App. C.1 | warn_basis: D2 |
| R6 | Remove the circular pointers between §5.1, §2 and §1/App. C.1, so that §2 itself states the fixed-strength prior result | SC-6 | Minor (EIC W4); Minor (R2 W1) | EIC W4 — text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)"; R2 W1 — text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength" | EIC W4: 4 — read §1, §2, §5.1, App. A.2 and C.1, and the arXiv records of the two preprints; R2 W1: 4 — I checked the sign in the C.1 deduction and read Liu & Zuazua v2 Theorem 2.5 and Section 7 myself; I did not read Jiang & Ma. | EIC, R2 | must_fix | sentence: §2, p. 3; §5.1 | warn_basis: D2 |
| R7 | Rebalance the main text and appendix: state or renumber Fact 4.1 and Theorem 4.2; state Corollary C.15 and Proposition C.8 in the main text; add a proof idea for Proposition 5.5; recover space from §§5.1–5.2 and §7 | SC-10, SC-11, SC-12 | Minor (EIC W6) | EIC W6 — text: §5.1, p. 5 "Strict positivity of the priors is essential. By Fact 4.1(b)(i)," | 4 — counted the main text's pointers into the appendix and compared App. A.3 with the main-text statements | EIC | must_fix | section: §5.1, p. 5 (also §4, §5, §7, App. A.3) | warn_basis: D5 |
| R8 | Shorten the abstract to ICML's guidance and define every term it uses; move the spectral criterion and negative prompts to the Introduction | SC-13 | Minor (EIC W7) | EIC W7 — text: Abstract, p. 1 "In any dimension, eigenvalue signs decide, at each nondegenerate profile (a rescaled limit of the approach to a blend)" | 5 — counted its sentences against the ICML 2027 author instructions | EIC | must_fix | section: Abstract, p. 1 | warn_basis: D5 |
| R9 | Use a distinct symbol for the vertex log-weight, and give the triangle's wc in the Table 2 caption | SC-14 | Minor (EIC W8) | EIC W8 — table: Table 2 — the two-atom rows read B as half log-odds at the tie while the triangle rows read it as the prior log-weight of the favoured vertex, and the caption defers the latter to "Triangle B: appendix Table 3" | 5 — compared Table 2 with Table 3 and §5.5 | EIC | must_fix | sentence: Table 2 (also Table 3, §5.5) | warn_basis: D5 |
| R10 | Fold the needed statements of the extended version (Propositions F.4, F.10–F.12) into the appendix, and move artefact paths out of proof sections | SC-15, SC-16 | Minor (EIC W9) | EIC W9 — text: Reproducibility statement (App. A), p. 16 "are stated and proved in the extended version in the supplementary material" | 4 — read the reproducibility statement, App. F.2 and the 2027 instructions on supplementary material | EIC | must_fix | section: Reproducibility statement (App. A), p. 16 (also App. F.2, App. C.9) | warn_basis: D5 |
| R11 | Replace the r-dependence clause of Remark C.6(iii) by the r-invariance statement and its two-line proof | SC-17 | Minor (R1 W1) | R1 W1 — text: App. C.6, Remark C.6(iii), p. 53 "the basin interval, and hence the probability of z, depend on r" | 5 — explicit change of variables checked by hand and numerically | R1 | must_fix | sentence: App. C.6, Remark C.6(iii), p. 53 | warn_basis: D1 |
| R12 | Add absolute continuity of the source to Corollary C.15(c) | SC-18 | Minor (R1 W2) | R1 W2 — text: App. C.9, Corollary C.15(c), p. 68 "if the source charges every nonempty open set" | 5 — explicit counterexample from the paper's own Theorem 5.3(b) | R1 | must_fix | sentence: App. C.9, Corollary C.15(c), p. 68 | warn_basis: D1 |
| R13 | Correct the Theorem 5.1 proof idea (energy with the ½εR² term; Θ bounded below only when m_Π is away from the atoms) in §5.1, Table 5 and the C.4 overview | SC-19, SC-20 | Minor (R1 W3) | R1 W3 — text: Section 5.1, proof idea after Theorem 5.1, p. 5 "whose time dependence only lowers the" | 4 — direct computation from Lemma C.1(a) with a one-atom example | R1 | must_fix | sentence: §5.1 proof idea, p. 5 (also Table 5, App. C.4) | warn_basis: D1 |
| R14 | Restrict the (S2) gloss to Θ ≥ 0, or state the condition the proofs actually use | SC-21 | Minor (R1 W4) | R1 W4 — text: App. A.3, remark before Theorem 5.1, p. 20 "may hold only on average over unit intervals of" | 4 — explicit counterexample computed in closed form | R1 | must_fix | sentence: App. A.3, p. 20 | warn_basis: D1 |
| R15 | Limit the exactness wording after Theorem 5.4 to what is proved: wc is exactly where ξ⋆ becomes a sink, and exactness of Pr(X₁ = z) is proved only at two-atom ties | SC-22 | Minor (R1 W5) | R1 W5 — text: Section 5.4, paragraph after Theorem 5.4, p. 6 "such as a regular simplex; elsewhere the wc of (d) is sufficient, not exact" | 4 — follows from the paper's own C.7 Step 4 formulas and the scope of Theorem C.14 | R1 | must_fix | sentence: §5.4, p. 6 | warn_basis: D3 |
| R16 | Add the half log-odds ±B hypothesis to the §1 summary sentence and to the Table 1 conjunction cell | SC-23 | Minor (R1 W6) | R1 W6 — text: Section 1, What the answer changes, p. 3 "a conjunction of two conditions that favour different examples at a tie blends them" | 4 — the paper's own A.3 example, re-checked numerically | R1 | must_fix | sentence: §1, p. 3 (also Table 1) | warn_basis: D3 |
| R17 | Give the hard-label schedule result a numbered statement (b′), cite it in Table 1 and App. A.3, and add w ≥ 0 wherever it is dropped | SC-24, SC-25 | Minor (R1 W7) | R1 W7 — text: Impact Statement, p. 9 "if the prompt identifies one training image, then fixed guidance, or guidance withheld up to a fixed time" | 4 — proof step inspected; counterexample integrated numerically | R1 | must_fix | section: Impact Statement, p. 9 (also App. C.5, Table 1, App. A.3) | warn_basis: D3 |
| R18 | Specify the F.2 combined-perturbation configuration, and report its value, its range and the bisection seed; replace "as Theorem 5.3(c) predicts" | SC-26, SC-27 | Minor (R1 W8) | R1 W8 — text: App. F.2, Guided label averaging, p. 75 "or a combination of all three keep basin probabilities between 0.71 and 0.86, as Theorem 5.3(c) predicts" | 4 — recomputed with my own stiff integrator and the paper's stopping rules | R1 | must_fix | re_analysis: App. F.2, Guided label averaging, p. 75 | warn_basis: D1 |
| R19 | Tabulate the near-threshold points of Figure 2(b), or reword the F.2 sentence about Table 17 | SC-28 | Minor (R1 W9) | R1 W9 — text: App. F.2, Guided label averaging, p. 75 "Table 17 lists the probabilities shown in Figure 2(b)" | 4 — figure and table compared directly | R1 | must_fix | section: App. F.2, p. 75; Table 17 | warn_basis: D1 |
| R20 | Report the protocol behind "143 of 3841" random signed combinations | SC-29 | Minor (R1 W10) | R1 W10 — absence: App. F.2, Signed combinations paragraph — expected the sampling law, profile-detection rule and full counts behind the 143 of 3841 random signed combinations; checked Section 7, App. A.4, App. F.2 and the Reproducibility statement | 4 — searched every mention of the count | R1 | must_fix | sentence: App. F.2, Signed combinations paragraph | warn_basis: D1 |
| R21 | Make the edge-midpoint masses in the Table 16 caption trace to a reported estimate | SC-30 | Minor (R1 W11) | R1 W11 — text: Table 16 caption, App. F.2, p. 80 "take a further 0.42 and 0.29" | 3 — comparison of printed values; the underlying samples are not available to me | R1 | must_fix | sentence: Table 16 caption, App. F.2, p. 80 | warn_basis: D1 |
| R22 | Correct the Table 6 pointer for w′ < 0 (cite Proposition 5.5(a)), or extend the C.9 setting | SC-31 | Minor (R1 W12) | R1 W12 — text: Table 6, last row, p. 23 "probability 0 at or below it (Thm. C.14, which allows any" | 3 — algebra of the grouped coefficients | R1 | must_fix | sentence: Table 6, p. 23 | warn_basis: D1 |
| R23 | Correct the remark after Example A.1 on where the exceptional hyperplane lies | SC-32 | Minor (R1 W13) | R1 W13 — text: App. A.3, remark after Example A.1, p. 21 "The hyperplane passes through the source mean, not through the midpoint" | 4 — one-line computation | R1 | must_fix | sentence: App. A.3, p. 21 | warn_basis: D1 |
| R24 | In §6, distinguish the Lipschitz order of the data predictor (ε^−2) from that of the velocity (ε^−3) | SC-33 | Minor (R1 W14) | R1 W14 — text: Section 6, p. 7 "Matching the exact field at a tie requires a spatial Lipschitz constant of order" | 3 — direct differentiation of the two-atom field | R1 | must_fix | sentence: §6, p. 7 | warn_basis: D3 |
| R25 | Credit Liu & Zuazua (2026, Thm 2.5(i)) for the qualitative core of Theorem B.5 | SC-34 | Minor (R2 W2) | R2 W2 — table: Table 1, Conjunction row, Hard identifying-labels cell, which cites only Thm. B.5 | 4 — I checked the hypotheses of Theorem 2.5 and the definition of the equilibrium set in Liu & Zuazua v2; the reduction is a two-line computation. | R2 | must_fix | sentence: Table 1, Conjunction row (also Theorem B.5, App. C.1) | warn_basis: D2 |
| R26 | Credit Dasgupta et al. (2026, §3.2) for the hard-conditioning label-averaging collapse of eq. (5) | SC-35 | Minor (R2 W3) | R2 W3 — equation: Eq. (5), Section 5.1, p. 5 — the average of hard fields equals (z − x)/ε with z the weighted average of atoms, so every source ends at z | 5 — I read Dasgupta et al. v3, Section 3.2. | R2 | must_fix | sentence: Eq. (5), §5.1, p. 5 (also Abstract, §9, Table 1) | warn_basis: D2 |
| R27 | Remove Biroli & Mézard (2023) as support for memorisation by the empirical minimiser | SC-36 | Minor (R2 W4) | R2 W4 — text: Section 2, p. 3 "The empirical minimiser memorises (Gu et al., 2025; Biroli & Mézard, 2023; Bertrand et al., 2025)" | 4 — I read the abstract and searched the full text for memorisation, collapse and empirical-score statements. | R2 | must_fix | sentence: §2, p. 3 (also §1, App. A.2) | warn_basis: D2 |
| R28 | Correct the description of Wan et al. (2025), and credit them for the change of variables in App. C.1 | SC-37 | Minor (R2 W5) | R2 W5 — text: App. C.1, p. 34 "Wan et al. (2025) instead analyse" | 5 — I read Wan et al. v4, Propositions 2.1 and 2.2. | R2 | must_fix | sentence: App. C.1, p. 34 | warn_basis: D2 |
| R29 | For the claim that guidance does not sample the guided target law, replace Wu et al. (2024) with works that make that claim | SC-38 | Minor (R2 W6) | R2 W6 — text: Section 2, p. 3 "Guidance does not sample the guided target law (Chidambaram et al., 2024; Wu et al., 2024)" | 4 — I read the abstract of Wu et al. v1 and searched the full text; I checked Theorem 2 of Bradley & Nakkiran. | R2 | must_fix | sentence: §2, p. 3 (also App. A.2) | warn_basis: D2 |
| R30 | Restrict the predictor-corrector reading of Bradley & Nakkiran to stochastic sampling | SC-39 | Minor (R2 W7) | R2 W7 — text: App. A.2, Guidance paragraph, p. 18 "With exact denoisers it acts as a" | 5 — I read Theorem 3 and Section 5.2 of Bradley & Nakkiran v2. | R2 | must_fix | sentence: App. A.2, p. 18 | warn_basis: D2 |
| R31 | Describe Kim et al. (2026) as theory of the exact predictor under guidance, and position Theorem 5.2(b) against it | SC-40 | Minor (R2 W8) | R2 W8 — text: Impact Statement, p. 9 "with reports that guidance raises memorisation in trained models (Jain et al., 2025; Kim et al., 2026)" | 4 — I read the abstract and the Section 3 setup of v2; I did not read its proofs. | R2 | must_fix | sentence: Impact Statement, p. 9 (also App. A.2) | warn_basis: D2 |
| R32 | Discuss the recent closely related analyses: Pierret et al. 2026; Jin, Shi & Gu 2026; Ventura et al. 2026; Skreta, Akhound-Sadegh et al. 2025 | SC-41 | Minor (R2 W9) | R2 W9 — absence: Section 2 and App. A.2 — expected discussion of exact semi-discrete flow-matching basins (Pierret et al. 2026), basin-level and exact-score analyses of classifier-free guidance (Jin et al. 2026, Ventura et al. 2026) and Feynman-Kac product-of-experts samplers (Skreta, Akhound-Sadegh et al. 2025); checked Section 2, App. A.2, App. C.1 with Table 8, Table 1 caption, Section 8 and the reference list | 4 — I read the abstracts of all four and the cited theorem or section of Jin et al. and Ventura et al. | R2 | must_fix | section: §2 and App. A.2 | warn_basis: D2 |
| R33 | State the transfer from the linear-interpolant velocity field to the variance-preserving latent models of the cited text-to-image studies, or narrow the claim | SC-42 | Minor (R2 W10) | R2 W10 — text: App. A.1, p. 16 "the exact-field result says that a reduction of the copy share does not come from the limiting regression target" | 4 — this rests on the standard reparametrisation, which I checked in Wan et al.; I did not check the samplers used by Somepalli et al. and Jain et al. | R2 | must_fix | section: App. A.1, p. 16 (also Impact Statement) | warn_basis: D2 |
| R34 | Move Aithal et al. (2024) out of the closed-form routes, and relate Scarvelis et al.'s (2025) closed-form barycentre endpoints to the blends | SC-43, SC-44 | Minor (R2 W11) | R2 W11 — text: Section 2, p. 3 "Two closed-form routes leave" | 4 — I read Section 4.3 of Aithal et al. and Theorem 5.1 of Scarvelis et al. | R2 | must_fix | sentence: §2, p. 3 | warn_basis: D2 |
| R35 | Restrict the glossary's blend entry to positive priors | SC-45 | Minor (R2 W12) | R2 W12 — text: Table 3, p. 14 "but of the exact field and only under a signed combination of fields" | 5 — I compared the entry with eq. (5) and Theorems B.5 and B.7. | R2 | must_fix | sentence: Table 3, p. 14 | warn_basis: D2 |
| R36 | State that Bertrand et al. (2025) dispute Vastola's (2025) mechanism | SC-46 | Minor (R2 W13) | R2 W13 — text: App. A.2, p. 17 "Vastola, 2025), and Bertrand et al. (2025) show" | 4 — I read the introduction and Section 3 of Bertrand et al. v2. | R2 | must_fix | sentence: App. A.2, p. 17 | warn_basis: D2 |
| R37 | Name, define and cite the two memorisation criteria where §7 reports them | SC-47 | Minor (R2 W14) | R2 W14 — text: Section 7, p. 8 "of the samples outside a memorisation test" and "are SSCD copies of" | 5 — I searched the main text for both citations and for a definition of SSCD. | R2 | must_fix | sentence: §7, p. 8 | warn_basis: D2 |
| R38 | Add a caveat that Chen et al.'s (2024) anti-memorisation guidance falls outside Theorem 5.2 | SC-48 | Minor (R2 W15) | R2 W15 — text: App. A.2, p. 18 "guidance that combines two exact fields falls under Theorem 5.2" | 4 — I read Eqs. (10) to (17) of Chen et al. | R2 | must_fix | sentence: App. A.2, p. 18 | warn_basis: D2 |
| R39 | Correct the credit for Example A.1: Liu & Zuazua (2026, Remark 2.7) for the one-dimensional case, and Liu & Zuazua (2025, Remark 3.6, Figure 3) for the planar example | SC-49 | Minor (R2 W16) | R2 W16 — text: App. A.3, p. 21 "Remark 2.7 of Liu & Zuazua (2026) gives it in one dimension" | 4 — I read Remark 2.7 of the 2026 paper and located Remark 3.6 and Figure 3 of the 2025 paper. | R2 | must_fix | sentence: App. A.3, p. 21 | warn_basis: D2 |
| R40 | Relabel the Table 8 Azangulov et al. row: the −1/2 bound is in Remark 4, not Theorem 3 | SC-50 | Minor (R2 W17) | R2 W17 — table: Table 8, App. C.1, p. 36 — the row labelled Azangulov et al. (2026, Thm. 3), whose conclusion cell states the bound of −1/2 | 5 — I read Theorem 3 and Remark 4 of arXiv:2505.19367v2. | R2 | must_fix | sentence: Table 8, App. C.1, p. 36 | warn_basis: D2 |
| R41 | Add the label-holding (extraction) adversary to App. A.1 and the Impact Statement, and qualify "who alone has them" | SC-51, SC-52 | Minor (R3 W1) | R3 W1 — text: App. A.1, p. 17 "membership test by an adversary who holds ai and tests for an exact match" and "the data holder, who alone has them, can rank the records" | 4 — threat models for extraction and membership attacks are my research area; I checked the threat model and Section 5.3 of Carlini et al. (2023) against their arXiv text. | R3 | must_fix | re_analysis: App. A.1, p. 17 (also Impact Statement) | warn_basis: D4 |
| R42 | Report exposure per record and in the worst case, state the query-budget form, and add the one-line differential-privacy bound | SC-53, SC-54, SC-55 | Minor (R3 W2) | R3 W2 — text: App. A.1, p. 17 "the most exposed record is returned with probability at least" and "over the 48 conditions of Table 11 is 2.6 at h = 4 and 74.9 at h = 6" | 4 — privacy accounting (true- and false-positive rates, the hypothesis-testing view of differential privacy) is within my working knowledge. | R3 | must_fix | re_analysis: App. A.1, p. 17 | warn_basis: D4 |
| R43 | Add the odd-cycle inversion of blends to App. A.1, and state the harm model of blends in the Impact Statement | SC-56, SC-57 | Minor (R3 W3) | R3 W3 — text: App. A.1, p. 17 "Whether a blend leaks depends on the criterion" | 4 — reconstruction of training data is my area; the algebra below uses only the paper's own configuration, and I checked the instance-encoding attack on arXiv. | R3 | must_fix | section: App. A.1, p. 17 (also Impact Statement) | warn_basis: D4 |
| R44 | Make the replication and leakage terms consistent: map criteria to definitions, rename the trained-sample category, qualify thresholded copy shares, define "exposure", and report the Carlini et al. criterion | SC-58, SC-59, SC-60 | Minor (R3 W4) | R3 W4 — text: §7, p. 8 "Most off-support samples of a second integration at the same step are SSCD copies of one image" | 3 — copy detection is my area; how far the wording misleads is a judgement call. | R3 | must_fix | re_analysis: §7, p. 8 (also App. F.1, App. A.1) | warn_basis: D4 |
| R45 | Drop the §7 held-out control contrast, which is a floor effect, or report it with the conditional rates | SC-61 | Minor (R3 W5) | R3 W5 — text: §7, p. 8 "against 0.002 of held-out images (farther away)" | 3 — evaluation against non-member baselines is my area; this reading rests on the paper's own F.1 numbers. | R3 | must_fix | sentence: §7, p. 8 | warn_basis: D4 |
| R46 | Make the exact field the subject of the Impact Statement's opening sentence | SC-62 | Minor (R3 W6) | R3 W6 — text: Impact Statement, p. 9 "This work studies when conditional flow-matching samplers return training examples" | 3 — the next sentence restores the scope; the concern is readers who stop early. | R3 | must_fix | sentence: Impact Statement, p. 9 | warn_basis: D4 |

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Add two sentences to §2 stating what each closest result proves and leaves open (two laws only; which equilibria are reached is open), and re-check the pinned theorem numbers against the current preprint versions | SC-7, SC-8 | Minor (EIC W4) | EIC W4 — text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)" | 4 — read §1, §2, §5.1, App. A.2 and C.1, and the arXiv records of the two preprints | EIC | should_fix | sentence: §2, p. 3; reference list | response_only: §2, p. 3 |
| S2 | State the restriction to the deterministic flow in the first sentence of the Abstract, in the Contributions and in the Conclusion | SC-9 | Minor (EIC W5) | EIC W5 — absence: Abstract, §1 (Contributions and What the answer changes) and §9 — expected a statement that the results concern the deterministic flow and not stochastic samplers; checked the Abstract, §1, §9, §8 and the Impact Statement, where it appears only in §8 and the Impact Statement | 5 — text search of the main text | EIC | should_fix | sentence: Abstract, §1, §9 | response_only: Abstract, §1, §9 |

No item is classed `consider`.

> Transported metadata reaches every row: each item carries the driving sub-claim's transported Severity, the finding's typed Evidence Anchor and its per-finding Confidence. No fallback tag was needed: every finding in every card carries an explicit Severity and a per-finding Confidence, and the DA's row carries its table band.

### Source-Traceability Checklist

> Preserve source order and do not suggest a work order. Author triage is collected later as an explicit, complete sidecar.

- [ ] R1 — obligation `must_fix`: State in §1 and §9 that the blend results hold only in a positive-prior regime with no deployed counterpart, and lead with what is new and usable (EIC W1; DA M1).
- [ ] R2 — obligation `must_fix`: State that deployed hard shared-label composition has only the local Theorem B.7 result (EIC W1).
- [ ] R3 — obligation `must_fix`: Present Contribution 4 as a scope result and a limitation (EIC W2).
- [ ] R4 — obligation `must_fix`: State that the results are t → 1 limits at fixed h, with no uniform-in-h bound at a positive cutoff (EIC W2; DA M1).
- [ ] R5 — obligation `must_fix`: Restrict the prior-work attribution to c outside (0, 1) (EIC W3; R2 W1).
- [ ] R6 — obligation `must_fix`: Remove the circular §5.1 → §2 → §1/App. C.1 pointers (EIC W4; R2 W1).
- [ ] S1 — obligation `should_fix`: Say in §2 what the closest results leave open, and re-check the pinned preprint versions (EIC W4).
- [ ] S2 — obligation `should_fix`: State the deterministic-flow restriction in the Abstract, Contributions and Conclusion (EIC W5).
- [ ] R7 — obligation `must_fix`: Rebalance the main text and appendix (EIC W6).
- [ ] R8 — obligation `must_fix`: Shorten the abstract (EIC W7).
- [ ] R9 — obligation `must_fix`: Separate the meanings of B and wc in Table 2 (EIC W8).
- [ ] R10 — obligation `must_fix`: Remove the dependence on the extended version and the artefact paths in proofs (EIC W9).
- [ ] R11 — obligation `must_fix`: Restate Remark C.6(iii) as r-invariance (R1 W1).
- [ ] R12 — obligation `must_fix`: Add absolute continuity to Corollary C.15(c) (R1 W2).
- [ ] R13 — obligation `must_fix`: Correct the Theorem 5.1 proof idea, Table 5 and the C.4 overview (R1 W3).
- [ ] R14 — obligation `must_fix`: Correct the (S2) gloss for signed Θ (R1 W4).
- [ ] R15 — obligation `must_fix`: Limit the exactness wording in §5.4 (R1 W5).
- [ ] R16 — obligation `must_fix`: Add the ±B hypothesis in §1 and Table 1 (R1 W6).
- [ ] R17 — obligation `must_fix`: Add a numbered hard-label schedule statement and w ≥ 0 (R1 W7).
- [ ] R18 — obligation `must_fix`: Specify and report the F.2 combined perturbation (R1 W8).
- [ ] R19 — obligation `must_fix`: Tabulate the Figure 2(b) near-threshold points (R1 W9).
- [ ] R20 — obligation `must_fix`: Report the protocol for "143 of 3841" (R1 W10).
- [ ] R21 — obligation `must_fix`: Make the Table 16 caption traceable (R1 W11).
- [ ] R22 — obligation `must_fix`: Fix the Table 6 pointer (R1 W12).
- [ ] R23 — obligation `must_fix`: Fix the hyperplane remark after Example A.1 (R1 W13).
- [ ] R24 — obligation `must_fix`: Fix the Lipschitz order in §6 (R1 W14).
- [ ] R25 — obligation `must_fix`: Credit Liu & Zuazua for the core of Theorem B.5 (R2 W2).
- [ ] R26 — obligation `must_fix`: Credit Dasgupta et al. for eq. (5) (R2 W3).
- [ ] R27 — obligation `must_fix`: Correct the Biroli & Mézard citation (R2 W4).
- [ ] R28 — obligation `must_fix`: Correct the Wan et al. description and credit (R2 W5).
- [ ] R29 — obligation `must_fix`: Correct the Wu et al. citation (R2 W6).
- [ ] R30 — obligation `must_fix`: Restrict the predictor-corrector reading (R2 W7).
- [ ] R31 — obligation `must_fix`: Reposition Kim et al. (R2 W8).
- [ ] R32 — obligation `must_fix`: Discuss the four recent related analyses (R2 W9).
- [ ] R33 — obligation `must_fix`: State the transfer to the variance-preserving latent studies (R2 W10).
- [ ] R34 — obligation `must_fix`: Regroup Aithal et al. and add Scarvelis et al. (R2 W11).
- [ ] R35 — obligation `must_fix`: Restrict the glossary's blend entry (R2 W12).
- [ ] R36 — obligation `must_fix`: State the Vastola–Bertrand disagreement (R2 W13).
- [ ] R37 — obligation `must_fix`: Cite and define the §7 memorisation criteria (R2 W14).
- [ ] R38 — obligation `must_fix`: Add the Chen et al. caveat (R2 W15).
- [ ] R39 — obligation `must_fix`: Correct the credit for Example A.1 (R2 W16).
- [ ] R40 — obligation `must_fix`: Relabel the Table 8 Azangulov et al. row (R2 W17).
- [ ] R41 — obligation `must_fix`: Add the label-holding adversary (R3 W1).
- [ ] R42 — obligation `must_fix`: Report per-record and worst-case exposure, the query budget and the DP bound (R3 W2).
- [ ] R43 — obligation `must_fix`: Add the odd-cycle inversion and the harm model of blends (R3 W3).
- [ ] R44 — obligation `must_fix`: Make the replication terminology consistent (R3 W4).
- [ ] R45 — obligation `must_fix`: Fix the §7 floor-effect contrast (R3 W5).
- [ ] R46 — obligation `must_fix`: Fix the opening sentence of the Impact Statement (R3 W6).

### Response Letter Template

Please use the format in `templates/revision_response_template.md` to respond to every revision item (R1–R46, S1–S2) point by point. The response should:
- Give a response and a description of the revision for each Required Revision, and a response for each Suggested Revision (adopted, or the reason for not adopting it).
- Answer the reviewers' Questions for Authors: Reviewer 1 Q1–Q4, Reviewer 2 Q1–Q4 and Reviewer 3 Q1–Q4. Several are cross-referenced in the items above.
- Answer Reviewer 2's "Missing Key References" list.
- Answer the Devil's Advocate's MAJOR row M1 (under R1 and R4) and its peripheral items m1–m5.

Please mark all changes in the revised manuscript, and include a table that cross-references the new page numbers and paragraphs.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: No per-seat recommendation (retired in sprint v2); dimension scores D5 warn, D6 warn (D1–D4 not_assessed) | Confidence: 3–5 (range of per-finding Confidence; no report-level value stated)
- Key Point: The new results (the three-field sign rule, the exact threshold wc = 1/sinh²B and the spectral test) are original and in scope for ICML. Their significance for its readers is thin, because they live in a regime with no deployed counterpart (W1, Major), and the 8-page main text leaves several advertised claims to the appendix (W6–W9).

### Reviewer 1 (Methodology) Summary
- Recommendation: No per-seat recommendation (retired in sprint v2); dimension scores D1 warn, D3 warn (D2, D4–D6 not_assessed) | Confidence: 4 (report-level; per-finding 3–5)
- Key Point: Every load-bearing proof checks line by line, and the recomputed exact-field probabilities reproduce. Fourteen Minor defects sit in a corollary part, remarks, proof sketches, summary sentences and numerical reporting. The card body also states an advisory seat-level view of minor revision, which lies outside the sprint-v2 schema.

### Reviewer 2 (Domain) Summary
- Recommendation: No per-seat recommendation (retired in sprint v2); dimension score D2 warn (others not_assessed) | Confidence: 4 (report-level; per-finding 4–5)
- Key Point: The domain core is stated correctly, but seventeen Minor errors sit in the layer that describes and credits prior work: misattributed or missing credit, miscited works, missing recent analyses, and an unstated transfer to text-to-image studies.

### Reviewer 3 (Perspective) Summary
- Recommendation: No per-seat recommendation (retired in sprint v2); dimension score D4 warn (others not_assessed) | Confidence: 4 (report-level, on the privacy and replication readings; per-finding 3–4)
- Key Point: The privacy reading is carefully confined to the exact target. Six Minor gaps leave the connections to extraction, membership inference, differential privacy and copy detection unmade, or use boundary-crossing terms loosely.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key Challenge: No unresolved Critical challenge, because the CRITICAL table is empty. MAJOR row M1 argues that the partition is proved for t → 1 at fixed h and is not uniform in h at a fixed cutoff, so its significance holds only where εB is small, a regime the paper does not delimit. M1 is carried as DA-corroboration of SC-1 and SC-4. The DA scores D3 warn on five peripheral defects (m1–m5) and finds every headline chain intact.

### Appendix: Full Reviewer Reports

The five full reports ship unchanged beside this package:
- work/eic.phase2.md — Journal-Fit Reviewer (EIC)
- work/methodology.phase2.md — Reviewer 1 (methodology), including the 182 script-computed arithmetic receipts
- work/domain.phase2.md — Reviewer 2 (domain)
- work/perspective.phase2.md — Reviewer 3 (perspective)
- work/da.phase2.md — Devil's Advocate

---

## Part 4: Synthesis Working Record

### 4.0 Pre-synthesis checks

- **Contract and roles.** The contract is reviewer/reviewer_full/v2 with panel_size 5. The cards' `contract_role` values are eic (eic.phase2.md:1), methodology (methodology.phase2.md:3), domain (domain.phase2.md:1), perspective (perspective.phase2.md:3) and da (da.phase2.md:1). The panel is complete, so no panel-shrink condition applies.
- **Criteria binding (explicitly unbound run).** All five cards disclose `criteria_binding_unavailable`: eic.phase2.md:25, methodology.phase2.md:27, domain.phase2.md:25, perspective.phase2.md:29 and da.phase2.md:26. No criterion-level venue-alignment claim is made. Binding conformance is not a score, a failure condition, a severity or a verdict.
- **Block class.** No card declares `block_class`, and no score is block.
- **Arithmetic receipts (R1).** Of the 182 receipts (all GRIM), a grep of `status:` gives 137 consistent, 45 not_computable and 0 mismatch. R1 states that none of its findings rests on them.
- **Manuscript.** A targeted scan of manuscript.txt found no text addressed to reviewers or to an automated editor. The AI Use Statement (manuscript.txt:1053) is an author disclosure, not a directive. No other manuscript reading was needed: there is no DA CRITICAL and no disputed point.
- **Cross-model blind decision check (Step 4b).** Not run, because `ARS_CROSS_MODEL` is not set.

### 4.1 Step 1a — Reviewer Summary Matrix

| Dimension | Journal-Fit Reviewer | R1 (Methodology) | R2 (Domain) | R3 (Cross-disciplinary) |
|-----------|----------------------|-------------------|-------------|------------------------|
| Overall Recommendation | No per-seat recommendation (retired in sprint v2) | No per-seat recommendation (retired in sprint v2); the body states an advisory seat-level view of "minor revision" | No per-seat recommendation (retired in sprint v2) | No per-seat recommendation (retired in sprint v2) |
| Contract scores | D5 warn, D6 warn; D1–D4 not_assessed | D1 warn, D3 warn; D2, D4, D5, D6 not_assessed | D2 warn; all others not_assessed | D4 warn; all others not_assessed |
| Confidence / scope disclosure | No report-level value; per-finding 3–5. Did not check proofs or numerical protocols; the originality judgement relies on the paper's description, spot-checked against the two pinned preprints | 4 of 5. Proofs in focus checked line by line and 1-D computations re-run; the d = 2 interval cover, the learned networks and the CIFAR-10 runs were not re-run | 4 of 5. Works on the exact optimum, guidance and composition; did not check proofs line by line | 4 of 5 on the privacy and replication readings; makes no claim about the proofs |
| Key Strengths | S1 delta tabulated (Table 8); S2 sign rule and wc; S3 honest scope; S4 Table 1 and other navigation devices; S5 figures | S1 template lemmas correct; S2 Lyapunov–Perron argument for Thm 5.4; S3 critical case proved (Thms C.13–C.14); S4 numerics separate from proofs, with proof-derived stopping rules; S5 limitations; S6 Table 17 reproduces | S1 exact target and regimes stated correctly; S2 CFG placed correctly in Table 1; S3 composition literature mapped correctly; S4 version-pinned comparison; S5 claims confined to the target | S1 target and deployed samplers kept apart; S2 translation to TPR at zero FPR; S3 SSCD calibrated on non-members; S4 near-duplicate runs; S5 no heuristic defence claimed |
| Key Weaknesses | (→ Step 1b) | (→ Step 1b) | (→ Step 1b) | (→ Step 1b) |
| # of Questions | 0 | 4 | 4 | 4 |
| # of Minor Issues | 8 Minor (W2–W9), plus 1 Major (W1) | 14 Minor (W1–W14) | 17 Minor (W1–W17), plus a "Missing Key References" list of 7 | 6 Minor (W1–W6) |

The Devil's Advocate is a fixed seat outside the matrix. It scores D3 warn; its CRITICAL table is empty; it has one MAJOR row (M1, Confidence 4); and it lists five peripheral defects (m1–m5, band minor) outside its issue tables.

### 4.2 Step 1b — Sub-claim register

Each sub-claim is an atomic part of a weakness that a seat actually raised. No sub-claim was introduced by the synthesizer, and no DA row creates a sub-claim.

| SC | Atomic sub-claim | Parent bundle(s) |
|---|---|---|
| SC-1 | The blend results need positive priors from label noise on identifying labels composed across records; no deployed pipeline does this, and B has no measured value or class/text analogue; so the consequence for ICML readers is thin | EIC W1 |
| SC-2 | In the deployed hard shared-label regime, composition gets only a local result (Thm B.7): no global result, no result for three or more fields | EIC W1 |
| SC-3 | Contribution 4 rests on a standard property plus negative evidence; networks reach the blend basin only with a tie-centred oracle input | EIC W2 |
| SC-4 | No bound links the exact-field thresholds to the mass at a positive cutoff; the near-tie mass at a positive cutoff is not bounded uniformly in h | EIC W2 |
| SC-5 | The C.1 deduction from prior work covers only 1 + w ≥ 1 (and c ≤ 0), not convex mixtures c ∈ (0, 1), yet Contribution 3 credits prior work with them | EIC W3; R2 W1 |
| SC-6 | The main-text positioning is circular: §5.1 → §2 → §1/App. C.1 | EIC W4; R2 W1 |
| SC-7 | Only the appendix (A.2, Table 8) states what the closest results leave open | EIC W4 |
| SC-8 | The positioning rests on unrefereed preprints whose versions change; the pinned theorem numbers need re-checking | EIC W4 |
| SC-9 | The Abstract, Contributions and Conclusion omit the restriction to the deterministic flow | EIC W5 |
| SC-10 | Fact 4.1 and Thm 4.2 carry main-text numbers but are stated only in App. A.3 | EIC W6 |
| SC-11 | The formal statements of advertised claims (Prop C.8, Thm C.14/Cor C.15, Thms B.5/B.7) are only in the appendix; Prop 5.5 lacks a proof idea | EIC W6 |
| SC-12 | Space allocation: more than fifty appendix pointers, while about 2/3 page goes to Thms 5.1–5.2 | EIC W6 |
| SC-13 | The abstract is too long and too technical | EIC W7 |
| SC-14 | B and wc change meaning between configurations, including within Table 2 | EIC W8 |
| SC-15 | Supporting propositions exist only in an extended version that ICML does not archive | EIC W9 |
| SC-16 | Internal artefact paths appear inside proof sections | EIC W9 |
| SC-17 | Remark C.6(iii) wrongly asserts r-dependence | R1 W1 |
| SC-18 | Cor C.15(c) drops absolute continuity | R1 W2 |
| SC-19 | The Thm 5.1 proof idea misstates the Lyapunov function (missing the ½εR² term) | R1 W3 |
| SC-20 | The (S2) half of the Thm 5.1 sketch (Θ away from zero) fails pointwise | R1 W3 |
| SC-21 | The (S2) gloss in App. A.3 fails for signed Θ | R1 W4 |
| SC-22 | §5.4 implies exactness of the matrix threshold in symmetric configurations | R1 W5 |
| SC-23 | The §1 sentence and the Table 1 conjunction cell drop the ±B hypothesis | R1 W6 |
| SC-24 | The w ≥ 0 hypothesis is dropped for hard-conditioning guidance (Impact Statement, A.3) | R1 W7 |
| SC-25 | The hard-label schedule result has no numbered statement; Table 1 cites Thm 5.2 | R1 W7 |
| SC-26 | The F.2 combined-perturbation configuration and seeding are unstated, and the stated range does not reproduce | R1 W8 |
| SC-27 | "As Theorem 5.3(c) predicts" overstates a local existence result | R1 W8 |
| SC-28 | The near-threshold points of Fig 2(b) are untabulated | R1 W9 |
| SC-29 | No protocol for "143 of 3841" | R1 W10 |
| SC-30 | Three triangle edge-midpoint estimates; the Table 16 caption traces to none | R1 W11 |
| SC-31 | Table 6 cites Thm C.14 for w′ < 0 | R1 W12 |
| SC-32 | The remark after Example A.1 misplaces the hyperplane relative to the midpoint | R1 W13 |
| SC-33 | The Lipschitz order in §6 is the data predictor's, not the velocity's | R1 W14 |
| SC-34 | The qualitative core of Thm B.5 is uncredited to Liu & Zuazua (2026) | R2 W2 |
| SC-35 | Eq. (5) is uncredited to Dasgupta et al. (2026) | R2 W3 |
| SC-36 | Biroli & Mézard (2023) is miscited | R2 W4 |
| SC-37 | Wan et al. (2025) are misdescribed; the C.1 change of variables is uncredited | R2 W5 |
| SC-38 | Wu et al. (2024) is miscited | R2 W6 |
| SC-39 | The predictor-corrector reading lacks its stochastic restriction | R2 W7 |
| SC-40 | Kim et al. (2026) is misdescribed | R2 W8 |
| SC-41 | Recent closely related analyses are not discussed | R2 W9 |
| SC-42 | The transfer to variance-preserving latent text-to-image studies is unstated | R2 W10 |
| SC-43 | Aithal et al. (2024) is misgrouped as closed-form | R2 W11 |
| SC-44 | Scarvelis et al.'s (2025) closed-form barycentre endpoints are not related to the blends | R2 W11 |
| SC-45 | The glossary limits blends to signed combinations | R2 W12 |
| SC-46 | Vastola and Bertrand et al. are presented without their disagreement | R2 W13 |
| SC-47 | §7 uses memorisation criteria without citing or defining them | R2 W14 |
| SC-48 | Chen et al.'s anti-memorisation guidance is implied to fall under Thm 5.2 | R2 W15 |
| SC-49 | Example A.1 over-credits Liu & Zuazua (2026, Remark 2.7) | R2 W16 |
| SC-50 | Table 8 mislabels Azangulov et al.'s Remark 4 as Theorem 3 | R2 W17 |
| SC-51 | The label-holding extraction adversary of the cited work is not considered | R3 W1 |
| SC-52 | The "who alone has them" premise on label privacy | R3 W1 |
| SC-53 | Mean, per-query exposure hides the most exposed records and who pays | R3 W2 |
| SC-54 | The per-query figure omits the query budget 1 − (1 − p_i)^M | R3 W2 |
| SC-55 | The differential-privacy consequence (δ ≥ 1/N) is not drawn | R3 W2 |
| SC-56 | Blends leak through odd-cycle inversion without any held record | R3 W3 |
| SC-57 | The Impact Statement does not state the harm model of blends | R3 W3 |
| SC-58 | "Off-support" samples are mostly SSCD copies (terms cross) | R3 W4 |
| SC-59 | "Copy share" shifts between exact and thresholded senses | R3 W4 |
| SC-60 | "Exposure" is used informally | R3 W4 |
| SC-61 | The §7 held-out control contrast is a floor effect | R3 W5 |
| SC-62 | The Impact Statement opens without the exact-field scope | R3 W6 |

### 4.3 Step 1b — Position inventory (one row per (sub_claim, reviewer) position)

Positions are assigned from a seat's weakness findings (W-items, and the DA's issue-table rows). Narrative agreement with a factual premise, by a seat that does not call it a defect, is recorded as not-mentioned, with a note. Where two non-DA seats raise the same sub-claim, the seat earlier in seat order is `raised` and the later one is `corroborated`; both count toward agree. Severity and Confidence are transported from the card.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | EIC W1 | EIC | raised | EIC W1 — text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value" | Major | 4 |
| SC-1 | — | R1 | not-mentioned | — | — | — |
| SC-1 | — | R2 | not-mentioned | — | — | — |
| SC-1 | — | R3 | not-mentioned | — (note: the assumption audit calls the regime "remote" for guidance practice "as the paper says" and "less remote" for privacy; not a weakness finding) | — | — |
| SC-1 | DA M1 | DA | raised | DA M1 — text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | MAJOR (band) | 4 |
| SC-2 | EIC W1 | EIC | raised | EIC W1 — text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value" | Major | 4 |
| SC-2 | — | R1 | not-mentioned | — | — | — |
| SC-2 | — | R2 | not-mentioned | — | — | — |
| SC-2 | — | R3 | not-mentioned | — | — | — |
| SC-3 | EIC W2 | EIC | raised | EIC W2 — text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation" | Minor | 4 |
| SC-3 | — | R1 | not-mentioned | — | — | — |
| SC-3 | — | R2 | not-mentioned | — (note: card focus 4 describes the oracle-input limit as accurately reported by the paper, "and the paper says so"; not a weakness finding) | — | — |
| SC-3 | — | R3 | not-mentioned | — | — | — |
| SC-4 | EIC W2 | EIC | raised | EIC W2 — text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation" | Minor | 4 |
| SC-4 | — | R1 | not-mentioned | — | — | — |
| SC-4 | — | R2 | not-mentioned | — | — | — |
| SC-4 | — | R3 | not-mentioned | — | — | — |
| SC-4 | DA M1 | DA | raised | DA M1 — text: Appendix F.2, p. 78, "so the flow tends to that of the hard average" and "by dominated convergence, essentially one" | MAJOR (band) | 4 |
| SC-5 | EIC W3 | EIC | raised | EIC W3 — text: §5.1, p. 4 "whose fixed-strength core follows from prior work (Section 2)" | Minor | 3 |
| SC-5 | — | R1 | not-mentioned | — | — | — |
| SC-5 | R2 W1 | R2 | corroborated | R2 W1 — text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength" | Minor | 4 |
| SC-5 | — | R3 | not-mentioned | — | — | — |
| SC-6 | EIC W4 | EIC | raised | EIC W4 — text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)" | Minor | 4 |
| SC-6 | — | R1 | not-mentioned | — | — | — |
| SC-6 | R2 W1 | R2 | corroborated | R2 W1 (first "further point": §5.1 → §2 → §1) — text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength" | Minor | 4 |
| SC-6 | — | R3 | not-mentioned | — | — | — |
| SC-7 | EIC W4 | EIC | raised | EIC W4 — text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)" | Minor | 4 |
| SC-7 | — | R1 | not-mentioned | — | — | — |
| SC-7 | — | R2 | not-mentioned | — | — | — |
| SC-7 | — | R3 | not-mentioned | — | — | — |
| SC-8 | EIC W4 | EIC | raised | EIC W4 — text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)" | Minor | 4 |
| SC-8 | — | R1 | not-mentioned | — | — | — |
| SC-8 | — | R2 | not-mentioned | — | — | — |
| SC-8 | — | R3 | not-mentioned | — | — | — |
| SC-9 | EIC W5 | EIC | raised | EIC W5 — absence: Abstract, §1 (Contributions and What the answer changes) and §9 — expected a statement that the results concern the deterministic flow and not stochastic samplers; checked the Abstract, §1, §9, §8 and the Impact Statement, where it appears only in §8 and the Impact Statement | Minor | 5 |
| SC-9 | — | R1 | not-mentioned | — | — | — |
| SC-9 | — | R2 | not-mentioned | — | — | — |
| SC-9 | — | R3 | not-mentioned | — | — | — |
| SC-10 | EIC W6 | EIC | raised | EIC W6 — text: §5.1, p. 5 "Strict positivity of the priors is essential. By Fact 4.1(b)(i)," | Minor | 4 |
| SC-10 | — | R1 | not-mentioned | — | — | — |
| SC-10 | — | R2 | not-mentioned | — | — | — |
| SC-10 | — | R3 | not-mentioned | — | — | — |
| SC-11 | EIC W6 | EIC | raised | EIC W6 — text: §5.1, p. 5 "Strict positivity of the priors is essential. By Fact 4.1(b)(i)," | Minor | 4 |
| SC-11 | — | R1 | not-mentioned | — | — | — |
| SC-11 | — | R2 | not-mentioned | — | — | — |
| SC-11 | — | R3 | not-mentioned | — | — | — |
| SC-12 | EIC W6 | EIC | raised | EIC W6 — text: §5.1, p. 5 "Strict positivity of the priors is essential. By Fact 4.1(b)(i)," | Minor | 4 |
| SC-12 | — | R1 | not-mentioned | — | — | — |
| SC-12 | — | R2 | not-mentioned | — | — | — |
| SC-12 | — | R3 | not-mentioned | — | — | — |
| SC-13 | EIC W7 | EIC | raised | EIC W7 — text: Abstract, p. 1 "In any dimension, eigenvalue signs decide, at each nondegenerate profile (a rescaled limit of the approach to a blend)" | Minor | 5 |
| SC-13 | — | R1 | not-mentioned | — | — | — |
| SC-13 | — | R2 | not-mentioned | — | — | — |
| SC-13 | — | R3 | not-mentioned | — | — | — |
| SC-14 | EIC W8 | EIC | raised | EIC W8 — table: Table 2 — the two-atom rows read B as half log-odds at the tie while the triangle rows read it as the prior log-weight of the favoured vertex, and the caption defers the latter to "Triangle B: appendix Table 3" | Minor | 5 |
| SC-14 | — | R1 | not-mentioned | — | — | — |
| SC-14 | — | R2 | not-mentioned | — | — | — |
| SC-14 | — | R3 | not-mentioned | — | — | — |
| SC-15 | EIC W9 | EIC | raised | EIC W9 — text: Reproducibility statement (App. A), p. 16 "are stated and proved in the extended version in the supplementary material" | Minor | 4 |
| SC-15 | — | R1 | not-mentioned | — | — | — |
| SC-15 | — | R2 | not-mentioned | — | — | — |
| SC-15 | — | R3 | not-mentioned | — | — | — |
| SC-16 | EIC W9 | EIC | raised | EIC W9 — text: Reproducibility statement (App. A), p. 16 "are stated and proved in the extended version in the supplementary material" | Minor | 4 |
| SC-16 | — | R1 | not-mentioned | — | — | — |
| SC-16 | — | R2 | not-mentioned | — | — | — |
| SC-16 | — | R3 | not-mentioned | — | — | — |
| SC-17 | — | EIC | not-mentioned | — | — | — |
| SC-17 | R1 W1 | R1 | raised | R1 W1 — text: App. C.6, Remark C.6(iii), p. 53 "the basin interval, and hence the probability of z, depend on r" | Minor | 5 |
| SC-17 | — | R2 | not-mentioned | — | — | — |
| SC-17 | — | R3 | not-mentioned | — | — | — |
| SC-18 | — | EIC | not-mentioned | — | — | — |
| SC-18 | R1 W2 | R1 | raised | R1 W2 — text: App. C.9, Corollary C.15(c), p. 68 "if the source charges every nonempty open set" | Minor | 5 |
| SC-18 | — | R2 | not-mentioned | — | — | — |
| SC-18 | — | R3 | not-mentioned | — | — | — |
| SC-19 | — | EIC | not-mentioned | — | — | — |
| SC-19 | R1 W3 | R1 | raised | R1 W3 — text: Section 5.1, proof idea after Theorem 5.1, p. 5 "whose time dependence only lowers the" | Minor | 4 |
| SC-19 | — | R2 | not-mentioned | — | — | — |
| SC-19 | — | R3 | not-mentioned | — | — | — |
| SC-20 | — | EIC | not-mentioned | — | — | — |
| SC-20 | R1 W3 | R1 | raised | R1 W3 — text: Section 5.1, proof idea after Theorem 5.1, p. 5 "whose time dependence only lowers the" | Minor | 4 |
| SC-20 | — | R2 | not-mentioned | — | — | — |
| SC-20 | — | R3 | not-mentioned | — | — | — |
| SC-21 | — | EIC | not-mentioned | — | — | — |
| SC-21 | R1 W4 | R1 | raised | R1 W4 — text: App. A.3, remark before Theorem 5.1, p. 20 "may hold only on average over unit intervals of" | Minor | 4 |
| SC-21 | — | R2 | not-mentioned | — | — | — |
| SC-21 | — | R3 | not-mentioned | — | — | — |
| SC-22 | — | EIC | not-mentioned | — | — | — |
| SC-22 | R1 W5 | R1 | raised | R1 W5 — text: Section 5.4, paragraph after Theorem 5.4, p. 6 "such as a regular simplex; elsewhere the wc of (d) is sufficient, not exact" | Minor | 4 |
| SC-22 | — | R2 | not-mentioned | — | — | — |
| SC-22 | — | R3 | not-mentioned | — | — | — |
| SC-23 | — | EIC | not-mentioned | — | — | — |
| SC-23 | R1 W6 | R1 | raised | R1 W6 — text: Section 1, What the answer changes, p. 3 "a conjunction of two conditions that favour different examples at a tie blends them" | Minor | 4 |
| SC-23 | — | R2 | not-mentioned | — | — | — |
| SC-23 | — | R3 | not-mentioned | — | — | — |
| SC-24 | — | EIC | not-mentioned | — | — | — |
| SC-24 | R1 W7 | R1 | raised | R1 W7 — text: Impact Statement, p. 9 "if the prompt identifies one training image, then fixed guidance, or guidance withheld up to a fixed time" | Minor | 4 |
| SC-24 | — | R2 | not-mentioned | — | — | — |
| SC-24 | — | R3 | not-mentioned | — | — | — |
| SC-25 | — | EIC | not-mentioned | — | — | — |
| SC-25 | R1 W7 | R1 | raised | R1 W7 — text: Impact Statement, p. 9 "if the prompt identifies one training image, then fixed guidance, or guidance withheld up to a fixed time" | Minor | 4 |
| SC-25 | — | R2 | not-mentioned | — | — | — |
| SC-25 | — | R3 | not-mentioned | — | — | — |
| SC-26 | — | EIC | not-mentioned | — | — | — |
| SC-26 | R1 W8 | R1 | raised | R1 W8 — text: App. F.2, Guided label averaging, p. 75 "or a combination of all three keep basin probabilities between 0.71 and 0.86, as Theorem 5.3(c) predicts" | Minor | 4 |
| SC-26 | — | R2 | not-mentioned | — | — | — |
| SC-26 | — | R3 | not-mentioned | — | — | — |
| SC-27 | — | EIC | not-mentioned | — | — | — |
| SC-27 | R1 W8 | R1 | raised | R1 W8 — text: App. F.2, Guided label averaging, p. 75 "or a combination of all three keep basin probabilities between 0.71 and 0.86, as Theorem 5.3(c) predicts" | Minor | 4 |
| SC-27 | — | R2 | not-mentioned | — | — | — |
| SC-27 | — | R3 | not-mentioned | — | — | — |
| SC-28 | — | EIC | not-mentioned | — | — | — |
| SC-28 | R1 W9 | R1 | raised | R1 W9 — text: App. F.2, Guided label averaging, p. 75 "Table 17 lists the probabilities shown in Figure 2(b)" | Minor | 4 |
| SC-28 | — | R2 | not-mentioned | — | — | — |
| SC-28 | — | R3 | not-mentioned | — | — | — |
| SC-29 | — | EIC | not-mentioned | — | — | — |
| SC-29 | R1 W10 | R1 | raised | R1 W10 — absence: App. F.2, Signed combinations paragraph — expected the sampling law, profile-detection rule and full counts behind the 143 of 3841 random signed combinations; checked Section 7, App. A.4, App. F.2 and the Reproducibility statement | Minor | 4 |
| SC-29 | — | R2 | not-mentioned | — | — | — |
| SC-29 | — | R3 | not-mentioned | — | — | — |
| SC-30 | — | EIC | not-mentioned | — | — | — |
| SC-30 | R1 W11 | R1 | raised | R1 W11 — text: Table 16 caption, App. F.2, p. 80 "take a further 0.42 and 0.29" | Minor | 3 |
| SC-30 | — | R2 | not-mentioned | — | — | — |
| SC-30 | — | R3 | not-mentioned | — | — | — |
| SC-31 | — | EIC | not-mentioned | — | — | — |
| SC-31 | R1 W12 | R1 | raised | R1 W12 — text: Table 6, last row, p. 23 "probability 0 at or below it (Thm. C.14, which allows any" | Minor | 3 |
| SC-31 | — | R2 | not-mentioned | — | — | — |
| SC-31 | — | R3 | not-mentioned | — | — | — |
| SC-32 | — | EIC | not-mentioned | — | — | — |
| SC-32 | R1 W13 | R1 | raised | R1 W13 — text: App. A.3, remark after Example A.1, p. 21 "The hyperplane passes through the source mean, not through the midpoint" | Minor | 4 |
| SC-32 | — | R2 | not-mentioned | — (note: S1 affirms that the hyperplane passes through the source mean; it is silent on the midpoint clause that R1 contests; see §4.5 note a) | — | — |
| SC-32 | — | R3 | not-mentioned | — | — | — |
| SC-33 | — | EIC | not-mentioned | — | — | — |
| SC-33 | R1 W14 | R1 | raised | R1 W14 — text: Section 6, p. 7 "Matching the exact field at a tie requires a spatial Lipschitz constant of order" | Minor | 3 |
| SC-33 | — | R2 | not-mentioned | — | — | — |
| SC-33 | — | R3 | not-mentioned | — | — | — |
| SC-34 | — | EIC | not-mentioned | — | — | — |
| SC-34 | — | R1 | not-mentioned | — | — | — |
| SC-34 | R2 W2 | R2 | raised | R2 W2 — table: Table 1, Conjunction row, Hard identifying-labels cell, which cites only Thm. B.5 | Minor | 4 |
| SC-34 | — | R3 | not-mentioned | — | — | — |
| SC-35 | — | EIC | not-mentioned | — | — | — |
| SC-35 | — | R1 | not-mentioned | — | — | — |
| SC-35 | R2 W3 | R2 | raised | R2 W3 — equation: Eq. (5), Section 5.1, p. 5 — the average of hard fields equals (z − x)/ε with z the weighted average of atoms, so every source ends at z | Minor | 5 |
| SC-35 | — | R3 | not-mentioned | — | — | — |
| SC-36 | — | EIC | not-mentioned | — | — | — |
| SC-36 | — | R1 | not-mentioned | — | — | — |
| SC-36 | R2 W4 | R2 | raised | R2 W4 — text: Section 2, p. 3 "The empirical minimiser memorises (Gu et al., 2025; Biroli & Mézard, 2023; Bertrand et al., 2025)" | Minor | 4 |
| SC-36 | — | R3 | not-mentioned | — | — | — |
| SC-37 | — | EIC | not-mentioned | — | — | — |
| SC-37 | — | R1 | not-mentioned | — | — | — |
| SC-37 | R2 W5 | R2 | raised | R2 W5 — text: App. C.1, p. 34 "Wan et al. (2025) instead analyse" | Minor | 5 |
| SC-37 | — | R3 | not-mentioned | — | — | — |
| SC-38 | — | EIC | not-mentioned | — | — | — |
| SC-38 | — | R1 | not-mentioned | — | — | — |
| SC-38 | R2 W6 | R2 | raised | R2 W6 — text: Section 2, p. 3 "Guidance does not sample the guided target law (Chidambaram et al., 2024; Wu et al., 2024)" | Minor | 4 |
| SC-38 | — | R3 | not-mentioned | — | — | — |
| SC-39 | — | EIC | not-mentioned | — | — | — |
| SC-39 | — | R1 | not-mentioned | — | — | — |
| SC-39 | R2 W7 | R2 | raised | R2 W7 — text: App. A.2, Guidance paragraph, p. 18 "With exact denoisers it acts as a" | Minor | 5 |
| SC-39 | — | R3 | not-mentioned | — | — | — |
| SC-40 | — | EIC | not-mentioned | — | — | — |
| SC-40 | — | R1 | not-mentioned | — | — | — |
| SC-40 | R2 W8 | R2 | raised | R2 W8 — text: Impact Statement, p. 9 "with reports that guidance raises memorisation in trained models (Jain et al., 2025; Kim et al., 2026)" | Minor | 4 |
| SC-40 | — | R3 | not-mentioned | — | — | — |
| SC-41 | — | EIC | not-mentioned | — | — | — |
| SC-41 | — | R1 | not-mentioned | — | — | — |
| SC-41 | R2 W9 | R2 | raised | R2 W9 — absence: Section 2 and App. A.2 — expected discussion of exact semi-discrete flow-matching basins (Pierret et al. 2026), basin-level and exact-score analyses of classifier-free guidance (Jin et al. 2026, Ventura et al. 2026) and Feynman-Kac product-of-experts samplers (Skreta, Akhound-Sadegh et al. 2025); checked Section 2, App. A.2, App. C.1 with Table 8, Table 1 caption, Section 8 and the reference list | Minor | 4 |
| SC-41 | — | R3 | not-mentioned | — | — | — |
| SC-42 | — | EIC | not-mentioned | — (note: the D6 reading calls the App. A.1 consequence "usable and correctly hedged"; that judgement concerns the target-versus-network hedge, not the interpolant/sampler bridge; see §4.5 note b) | — | — |
| SC-42 | — | R1 | not-mentioned | — | — | — |
| SC-42 | R2 W10 | R2 | raised | R2 W10 — text: App. A.1, p. 16 "the exact-field result says that a reduction of the copy share does not come from the limiting regression target" | Minor | 4 |
| SC-42 | — | R3 | not-mentioned | — (note: Question 2 asks a related question about VAE latents; not a weakness finding) | — | — |
| SC-43 | — | EIC | not-mentioned | — | — | — |
| SC-43 | — | R1 | not-mentioned | — | — | — |
| SC-43 | R2 W11 | R2 | raised | R2 W11 — text: Section 2, p. 3 "Two closed-form routes leave" | Minor | 4 |
| SC-43 | — | R3 | not-mentioned | — | — | — |
| SC-44 | — | EIC | not-mentioned | — | — | — |
| SC-44 | — | R1 | not-mentioned | — | — | — |
| SC-44 | R2 W11 | R2 | raised | R2 W11 — text: Section 2, p. 3 "Two closed-form routes leave" | Minor | 4 |
| SC-44 | — | R3 | not-mentioned | — | — | — |
| SC-45 | — | EIC | not-mentioned | — | — | — |
| SC-45 | — | R1 | not-mentioned | — | — | — |
| SC-45 | R2 W12 | R2 | raised | R2 W12 — text: Table 3, p. 14 "but of the exact field and only under a signed combination of fields" | Minor | 5 |
| SC-45 | — | R3 | not-mentioned | — | — | — |
| SC-46 | — | EIC | not-mentioned | — | — | — |
| SC-46 | — | R1 | not-mentioned | — | — | — |
| SC-46 | R2 W13 | R2 | raised | R2 W13 — text: App. A.2, p. 17 "Vastola, 2025), and Bertrand et al. (2025) show" | Minor | 4 |
| SC-46 | — | R3 | not-mentioned | — | — | — |
| SC-47 | — | EIC | not-mentioned | — | — | — |
| SC-47 | — | R1 | not-mentioned | — | — | — |
| SC-47 | R2 W14 | R2 | raised | R2 W14 — text: Section 7, p. 8 "of the samples outside a memorisation test" and "are SSCD copies of" | Minor | 5 |
| SC-47 | — | R3 | not-mentioned | — (note: R3 W4 concerns how the same terms shift meaning, a distinct sub-claim, SC-58–SC-60) | — | — |
| SC-48 | — | EIC | not-mentioned | — | — | — |
| SC-48 | — | R1 | not-mentioned | — | — | — |
| SC-48 | R2 W15 | R2 | raised | R2 W15 — text: App. A.2, p. 18 "guidance that combines two exact fields falls under Theorem 5.2" | Minor | 4 |
| SC-48 | — | R3 | not-mentioned | — | — | — |
| SC-49 | — | EIC | not-mentioned | — | — | — |
| SC-49 | — | R1 | not-mentioned | — | — | — |
| SC-49 | R2 W16 | R2 | raised | R2 W16 — text: App. A.3, p. 21 "Remark 2.7 of Liu & Zuazua (2026) gives it in one dimension" | Minor | 4 |
| SC-49 | — | R3 | not-mentioned | — | — | — |
| SC-50 | — | EIC | not-mentioned | — | — | — |
| SC-50 | — | R1 | not-mentioned | — | — | — |
| SC-50 | R2 W17 | R2 | raised | R2 W17 — table: Table 8, App. C.1, p. 36 — the row labelled Azangulov et al. (2026, Thm. 3), whose conclusion cell states the bound of −1/2 | Minor | 5 |
| SC-50 | — | R3 | not-mentioned | — | — | — |
| SC-51 | — | EIC | not-mentioned | — | — | — |
| SC-51 | — | R1 | not-mentioned | — | — | — |
| SC-51 | — | R2 | not-mentioned | — | — | — |
| SC-51 | R3 W1 | R3 | raised | R3 W1 — text: App. A.1, p. 17 "membership test by an adversary who holds ai and tests for an exact match" and "the data holder, who alone has them, can rank the records" | Minor | 4 |
| SC-52 | — | EIC | not-mentioned | — | — | — |
| SC-52 | — | R1 | not-mentioned | — | — | — |
| SC-52 | — | R2 | not-mentioned | — | — | — |
| SC-52 | R3 W1 | R3 | raised | R3 W1 — text: App. A.1, p. 17 "membership test by an adversary who holds ai and tests for an exact match" and "the data holder, who alone has them, can rank the records" | Minor | 4 |
| SC-53 | — | EIC | not-mentioned | — | — | — |
| SC-53 | — | R1 | not-mentioned | — | — | — |
| SC-53 | — | R2 | not-mentioned | — | — | — |
| SC-53 | R3 W2 | R3 | raised | R3 W2 — text: App. A.1, p. 17 "the most exposed record is returned with probability at least" and "over the 48 conditions of Table 11 is 2.6 at h = 4 and 74.9 at h = 6" | Minor | 4 |
| SC-54 | — | EIC | not-mentioned | — | — | — |
| SC-54 | — | R1 | not-mentioned | — | — | — |
| SC-54 | — | R2 | not-mentioned | — | — | — |
| SC-54 | R3 W2 | R3 | raised | R3 W2 — text: App. A.1, p. 17 "the most exposed record is returned with probability at least" and "over the 48 conditions of Table 11 is 2.6 at h = 4 and 74.9 at h = 6" | Minor | 4 |
| SC-55 | — | EIC | not-mentioned | — | — | — |
| SC-55 | — | R1 | not-mentioned | — | — | — |
| SC-55 | — | R2 | not-mentioned | — | — | — |
| SC-55 | R3 W2 | R3 | raised | R3 W2 — text: App. A.1, p. 17 "the most exposed record is returned with probability at least" and "over the 48 conditions of Table 11 is 2.6 at h = 4 and 74.9 at h = 6" | Minor | 4 |
| SC-56 | — | EIC | not-mentioned | — | — | — |
| SC-56 | — | R1 | not-mentioned | — | — | — |
| SC-56 | — | R2 | not-mentioned | — | — | — |
| SC-56 | R3 W3 | R3 | raised | R3 W3 — text: App. A.1, p. 17 "Whether a blend leaks depends on the criterion" | Minor | 4 |
| SC-57 | — | EIC | not-mentioned | — | — | — |
| SC-57 | — | R1 | not-mentioned | — | — | — |
| SC-57 | — | R2 | not-mentioned | — | — | — |
| SC-57 | R3 W3 | R3 | raised | R3 W3 — text: App. A.1, p. 17 "Whether a blend leaks depends on the criterion" | Minor | 4 |
| SC-58 | — | EIC | not-mentioned | — | — | — |
| SC-58 | — | R1 | not-mentioned | — | — | — |
| SC-58 | — | R2 | not-mentioned | — | — | — |
| SC-58 | R3 W4 | R3 | raised | R3 W4 — text: §7, p. 8 "Most off-support samples of a second integration at the same step are SSCD copies of one image" | Minor | 3 |
| SC-59 | — | EIC | not-mentioned | — | — | — |
| SC-59 | — | R1 | not-mentioned | — | — | — |
| SC-59 | — | R2 | not-mentioned | — | — | — |
| SC-59 | R3 W4 | R3 | raised | R3 W4 — text: §7, p. 8 "Most off-support samples of a second integration at the same step are SSCD copies of one image" | Minor | 3 |
| SC-60 | — | EIC | not-mentioned | — | — | — |
| SC-60 | — | R1 | not-mentioned | — | — | — |
| SC-60 | — | R2 | not-mentioned | — | — | — |
| SC-60 | R3 W4 | R3 | raised | R3 W4 — text: §7, p. 8 "Most off-support samples of a second integration at the same step are SSCD copies of one image" | Minor | 3 |
| SC-61 | — | EIC | not-mentioned | — | — | — |
| SC-61 | — | R1 | not-mentioned | — | — | — |
| SC-61 | — | R2 | not-mentioned | — | — | — |
| SC-61 | R3 W5 | R3 | raised | R3 W5 — text: §7, p. 8 "against 0.002 of held-out images (farther away)" | Minor | 3 |
| SC-62 | — | EIC | not-mentioned | — | — | — |
| SC-62 | — | R1 | not-mentioned | — | — | — |
| SC-62 | — | R2 | not-mentioned | — | — | — |
| SC-62 | R3 W6 | R3 | raised | R3 W6 — text: Impact Statement, p. 9 "This work studies when conditional flow-matching samplers return training examples" | Minor | 3 |

### 4.4 Step 2 — Dispositions per sub-claim

The denominator is the 4 non-DA seats. agree = raised + corroborated, conflict = disputed, silent = not-mentioned. DA rows are never counted. The precedence is as follows: conflict ≥ 1 gives SPLIT; otherwise agree = 4 gives CONSENSUS-4, agree = 3 gives CONSENSUS-3, agree = 2 gives CORROBORATED, and agree = 1 gives SINGLE-REVIEWER.

| SC | agree | conflict | silent | Disposition | DA row | Roadmap |
|---|---|---|---|---|---|---|
| SC-1 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER, DA-corroborated | DA M1 (MAJOR, 4) | R1 |
| SC-2 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R2 |
| SC-3 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R3 |
| SC-4 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER, DA-corroborated | DA M1 (MAJOR, 4) | R4 |
| SC-5 | 2 (EIC, R2) | 0 | 2 | CORROBORATED | — | R5 |
| SC-6 | 2 (EIC, R2) | 0 | 2 | CORROBORATED | — | R6 |
| SC-7 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | S1 |
| SC-8 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | S1 |
| SC-9 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | S2 |
| SC-10 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R7 |
| SC-11 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R7 |
| SC-12 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R7 |
| SC-13 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R8 |
| SC-14 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R9 |
| SC-15 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R10 |
| SC-16 | 1 (EIC) | 0 | 3 | SINGLE-REVIEWER | — | R10 |
| SC-17 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R11 |
| SC-18 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R12 |
| SC-19 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R13 |
| SC-20 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R13 |
| SC-21 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R14 |
| SC-22 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R15 |
| SC-23 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R16 |
| SC-24 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R17 |
| SC-25 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R17 |
| SC-26 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R18 |
| SC-27 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R18 |
| SC-28 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R19 |
| SC-29 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R20 |
| SC-30 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R21 |
| SC-31 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R22 |
| SC-32 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R23 |
| SC-33 | 1 (R1) | 0 | 3 | SINGLE-REVIEWER | — | R24 |
| SC-34 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R25 |
| SC-35 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R26 |
| SC-36 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R27 |
| SC-37 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R28 |
| SC-38 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R29 |
| SC-39 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R30 |
| SC-40 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R31 |
| SC-41 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R32 |
| SC-42 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R33 |
| SC-43 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R34 |
| SC-44 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R34 |
| SC-45 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R35 |
| SC-46 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R36 |
| SC-47 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R37 |
| SC-48 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R38 |
| SC-49 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R39 |
| SC-50 | 1 (R2) | 0 | 3 | SINGLE-REVIEWER | — | R40 |
| SC-51 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R41 |
| SC-52 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R41 |
| SC-53 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R42 |
| SC-54 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R42 |
| SC-55 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R42 |
| SC-56 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R43 |
| SC-57 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R43 |
| SC-58 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R44 |
| SC-59 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R44 |
| SC-60 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R44 |
| SC-61 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R45 |
| SC-62 | 1 (R3) | 0 | 3 | SINGLE-REVIEWER | — | R46 |

**Totals.**
- Dispositions over the 62 sub-claims: CONSENSUS-4 0, CONSENSUS-3 0, CORROBORATED 2, SINGLE-REVIEWER 60 (2 of them DA-corroborated), SPLIT 0, DA-CRITICAL 0.
- Roadmap: 46 must_fix (R1–R46), 2 should_fix (S1–S2), 0 consider.

**DA findings outside the issue tables (m1–m5, band minor).** The DA lists these "peripheral defects" outside its CRITICAL and MAJOR tables; of m5 it says "it stays in this list rather than in the issue tables". They therefore create no sub-claim and no DA row, and they change no count. They are mapped here for visibility only:
- m1 (blend definition drift; Table 3, p. 14, and App. A.2, p. 18; confidence 5) is the same point as SC-45 (R2 W12), and adds the A.2 locus.
- m2 (the Impact Statement's mitigation inference from the fixed-step RK4 positive control; confidence 4) has no non-DA counterpart. It is related to, but distinct from, SC-57 (R3 W3, the harm model of blends). It enters no roadmap item, and the author should answer it in the response letter.
- m3 (an established limit stated as an open one; §1, p. 3; confidence 4) is the framing facet of M1, and so of SC-4.
- m4 (the coverage of Somepalli et al.'s arm asserted without its bridge; Impact Statement, p. 9; confidence 3) is the same point as SC-42 (R2 W10).
- m5 (who can exploit the exposure; Impact Statement, p. 9; confidence 4) challenges the same premise as SC-52 (R3 W1) by a different route: ranking by return frequency without labels.

### 4.5 Step 3 — Arbitration records

**SPLIT sub-claims: none.** No non-DA seat holds a `disputed` position on any sub-claim, so no Journal-Fit Reviewer arbitration was required and no unresolved dissent is carried as a SPLIT.

**Apparent tensions among non-DA seats, checked and found not to be disputes:**
- **a. SC-32 (R1 W13 against R2 S1).** R2 S1 affirms that the Example A.1 hyperplane passes through the source mean and says R2 re-derived the case. R1 W13 contests only the remark's further clause, "not through the midpoint", and shows that the hyperplane does pass through the midpoint when ‖a₁‖ = ‖a₂‖. R2 does not speak to that clause. Its position is therefore not-mentioned, not disputed.
- **b. SC-42 (R2 W10 against EIC's D6 reading of App. A.1).** The EIC calls the App. A.1 consequence "usable and correctly hedged", referring to the hedge between the exact target and trained samplers. R2 W10 concerns a different gap: the bridge from the linear-interpolant velocity field to variance-preserving latent models and their samplers. The EIC is silent on that bridge, so there is no existence conflict.
- **c. Table 1 cells (R1 W6, R1 W7, R2 W2 against EIC S4).** EIC S4 praises Table 1 as a navigation device. That strength does not argue that the specific cell defects are not problems, so there is no conflict.
- **d. SC-1 (EIC W1 against R3's assumption audit).** R3 agrees that the regime is remote "for guidance practice", and argues that it is less remote for privacy because deployed patterns approximate identifying labels. That argument concerns the hard identifying-label results, not the positive-prior blend results of SC-1. This is a perspective difference, recorded and not disputed.
- **e. SC-3 (EIC W2 against R2's card focus 4).** R2 describes the oracle-input limit as accurately reported by the paper and does not call it a defect. Its position is recorded as not-mentioned rather than as corroboration, under the rule that positions come from weakness findings. This choice lowers, not raises, the agree count.

**Differences between the DA and individual seats.** These are not disputes, because the DA is not one of the 4; each is kept visible beside the DA content:
- **f. SC-22.** The DA's rebuild of chain item 5 says that "the matrix threshold of (d) is correctly called sufficient outside symmetric configurations". R1 W5 says the same §5.4 sentence implies an unproved exactness of Pr(X₁ = z) in symmetric configurations. R1's anchored derivation (C.7 Step 4 gives Γ(0) = 0 on L at w = wc for the regular simplex with N ≥ 3; Theorem C.14 covers two-atom ties only) is specific and checkable, and the DA reading does not address the probability-exactness point. R1's single-reviewer finding stands on its criterion and evidence.
- **g. SC-14.** The DA's "Observations (not defects)" say that B has two meanings, that the Table 2 rows are therefore not comparable, and that the caption already points to Table 3. EIC W8 rates the same drift as a Minor finding. The DA's classification does not change the EIC's transported severity.
- **h. SC-4 severity.** The EIC rates W2 Minor and the DA rates M1 MAJOR. The gap is shown side by side in roadmap item R4 and is not arbitrated.
- **i. Scope statements.** DA M1 says the Abstract, Contribution 1, Table 1 and the Conclusion state the partition without the fixed-h/εB condition. EIC W5's scope check found the exact field and t → 1 stated consistently, and flagged only the deterministic-flow restriction. These are different conditions. The DA's specific remedy (state the εB condition wherever the rule is stated) has no non-DA sub-claim of its own, so it is carried only as the DA row's remedy beside SC-4 in R4.

**DA CRITICAL adjudication record.** The CRITICAL table has no rows, so the set of CRITICAL IDs is empty and no adjudication or rejection rationale is required. The decision is not accept, so the DA-critical-versus-accept escalation marker does not apply.

### 4.6 Sprint arithmetic (v3.6.2 Sprint Contract Synthesizer Protocol)

**Step 1: Role-scoped scoring matrix.** Ineligible `not_assessed` values are excluded from the numerator and the denominator; no eligible seat abstained.

| Dimension | Priority | Eligible roles (owner) | EIC | R1 | R2 | R3 | DA | Assessed eligible seats (n) | Verdict | Fatal declared |
|---|---|---|---|---|---|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology (methodology) | not_assessed (ineligible) | warn | not_assessed (ineligible) | not_assessed (ineligible) | not_assessed (ineligible) | R1 = warn (n = 1) | warn | no |
| D2 domain_accuracy | mandatory | domain (domain) | not_assessed (ineligible) | not_assessed (ineligible) | warn | not_assessed (ineligible) | not_assessed (ineligible) | R2 = warn (n = 1) | warn | no |
| D3 argumentative_coherence | mandatory | da, methodology (da) | not_assessed (ineligible) | warn | not_assessed (ineligible) | not_assessed (ineligible) | warn | R1 = warn, DA = warn (n = 2) | warn | no |
| D4 cross_disciplinary_relevance | high | perspective (perspective) | not_assessed (ineligible) | not_assessed (ineligible) | not_assessed (ineligible) | warn | not_assessed (ineligible) | R3 = warn (n = 1) | warn | no |
| D5 writing_and_structure | normal | eic (eic) | warn | not_assessed (ineligible) | not_assessed (ineligible) | not_assessed (ineligible) | not_assessed (ineligible) | EIC = warn (n = 1) | warn | no |
| D6 venue_fit_and_contribution | mandatory | eic (eic) | warn | not_assessed (ineligible) | not_assessed (ineligible) | not_assessed (ineligible) | not_assessed (ineligible) | EIC = warn (n = 1) | warn | no |

Every dimension has at least one assessed eligible seat, so no dimension is unassessed. The verdict of each dimension is the worst assessed eligible score, with pass < warn < block. Although the DA's MAJOR row M1 bears on D6 by its content, the DA's D6 value is not_assessed and the DA is not eligible for D6, so M1 does not enter the D6 arithmetic.

**Step 2: Failure-condition evaluation.** Every expression parses against the closed vocabulary, so none is unrecognised.

| Condition | Severity | Cross-reviewer quantifier | Expression → vocabulary pattern | Dimensions selected | Per-dimension evaluation over assessed eligible seats | Dimension quantifier | Fired | Action |
|---|---|---|---|---|---|---|---|---|
| F1 | 95 | any | "any mandatory dimension has a fatal block" → `any <priority> dimension has a fatal block` (fatal scope on mandatory: valid) | D1, D2, D3, D6 | D1 {R1}: fatal? no → false; D2 {R2}: no → false; D3 {R1, DA}: no → false; D6 {EIC}: no → false | any: 0 of 4 true → false | false | reject |
| F2 | 90 | any | "any mandatory dimension scores 'block'" → `any <priority> dimension scores '<score>'` | D1, D2, D3, D6 | D1 {R1 = warn}: any block? no → false; D2 {R2 = warn}: false; D3 {R1 = warn, DA = warn}: false; D6 {EIC = warn}: false | any: 0 of 4 true → false | false | major_revision |
| F3 | 70 | majority | "two or more mandatory dimensions score 'warn' or worse" → `two or more <priority> dimensions score '<score>' or worse` | D1, D2, D3, D6 | D1: n = 1, majority = the owner seat R1 (methodology) = warn ≥ warn → true; D2: n = 1, owner R2 (domain) = warn → true; D3: n = 2, majority = both seats, R1 = warn and DA = warn → true; D6: n = 1, owner EIC (eic) = warn → true | two or more: 4 of 4 true → true | true | major_revision |
| F4 | 60 | any | "any high-priority dimension scores 'block'" → `any <priority>-priority dimension scores '<score>'` | D4 | D4 {R3 = warn}: any block? no → false | any: 0 of 1 true → false | false | major_revision |
| F5 | 40 | any | "any dimension scores 'warn' or worse" → `any dimension scores '<score>' or worse` | D1–D6 | D1 {R1 = warn} → true; D2 {R2 = warn} → true; D3 {R1 = warn, DA = warn} → true; D4 {R3 = warn} → true; D5 {EIC = warn} → true; D6 {EIC = warn} → true | any: 6 of 6 true → true | true | minor_revision |
| F0 | 10 | all | "every dimension scores 'pass'" → `every dimension scores '<score>'` | D1–D6 | D1 {R1}: all pass? no → false; D2 {R2}: false; D3 {R1, DA}: false; D4 {R3}: false; D5 {EIC}: false; D6 {EIC}: false | every: 0 of 6 true → false | false | accept |

Condition records: {F1, fired: false}, {F2, fired: false}, {F3, fired: true}, {F4, fired: false}, {F5, fired: true}, {F0, fired: false}.

**Step 3: Precedence.**
- The fired set is F3 (severity 70) and F5 (severity 40).
- The highest severity is F3, so no tie-break is needed.
- The selected action is major_revision.
- Neither the action nor the decision was softened or hardened.
- The four audit lines appear once each, in Part 1 under "Decision: Major Revision".
- The DA-adjudication line is empty because the DA's CRITICAL table is empty.

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Liu, K. et al. (2026) "Convergence of Singular Dynamics Driven by Mixed Logarithmic Heat Gradients" arXiv:2605.12231 | Found in an index |
| R2 | 2 | Liu, K. et al. (2025) "A PDE Perspective on Generative Diffusion Models" arXiv:2511.05940 | Found in an index |
| R2 | 3 | Jiang, E. et al. (2026) "Analytic Distribution of Classifier-Free Guidance for Schedule Design" arXiv:2607.19725 | DOI or arXiv ID not found, and no title match |
| R2 | 4 | Dasgupta, A. et al. (2026) "Conditional flow matching for physics-constrained inverse problems with finite training data" arXiv:2603.14135 | Found in an index |
| R2 | 5 | Biroli, G. et al. (2023) "Generative diffusion in very large dimensions" arXiv:2306.03518 | Found in an index |
| R2 | 6 | Biroli, G. et al. (2024) "Dynamical regimes of diffusion models" doi:10.1038/s41467-024-54281-3 arXiv:2402.18491 | Found in an index |
| R2 | 7 | Wan, Z. et al. (2025) "Elucidating Flow Matching ODE Dynamics with Respect to Data Geometries and Denoisers" arXiv:2412.18730 | Found in an index |
| R2 | 8 | Wu, Y. et al. (2024) "Theoretical Insights for Diffusion Guidance: A Case Study for Gaussian Mixture Models" arXiv:2403.01639 | Found in an index |
| R2 | 9 | Bradley, A. et al. (2025) "Classifier-Free Guidance is a Predictor-Corrector" arXiv:2408.09000 | Found in an index |
| R2 | 10 | Chidambaram, M. et al. (2024) "What does guidance do? A fine-grained analysis in a simple setting" arXiv:2409.13074 | Found in an index |
| R2 | 11 | Kim, J. et al. (2026) "How Diffusion Models Memorize" arXiv:2509.25705 | Found in an index |
| R2 | 12 | Pierret, E. et al. (2026) "Tessellations of Semi-Discrete Flow Matching" arXiv:2605.07513 | Found in an index |
| R2 | 13 | Jin, C. et al. (2026) "Stage-wise Dynamics of Classifier-Free Guidance in Diffusion Models" arXiv:2509.22007 | Found in an index |
| R2 | 14 | Ventura, E. et al. (2026) "Emergence of Distortions in High-Dimensional Guided Diffusion Models" arXiv:2602.00716 | Found in an index |
| R2 | 15 | Skreta, M. et al. (2025) "Feynman-Kac Correctors in Diffusion: Annealing, Guidance, and Product of Experts" arXiv:2503.02819 | Found in an index |
| R2 | 16 | Sarkar, K. (2026) "Score Shocks: The Burgers Equation Structure of Diffusion Generative Models" arXiv:2604.07404 | Found in an index |
| R2 | 17 | Biccari, U. et al. (2026) "Late-Time Dynamics of Flow Matching: Distance Geometry and Learning" arXiv:2611.27653 | Found in an index |
| R2 | 18 | Deschenaux, J. et al. (2024) "Going beyond Compositions, DDPMs Can Produce Zero-Shot Interpolations" arXiv:2405.19201 | Found in an index |
| R2 | 19 | Scarvelis, C. et al. (2025) "Closed-form diffusion models" arXiv:2310.12395 | Found in an index |
| R2 | 20 | Aithal, S. K. et al. (2024) "Understanding hallucinations in diffusion models through mode interpolation" arXiv:2406.09358 | Found in an index |
| R2 | 21 | Vastola, J. J. (2025) "Generalization through variance: how noise shapes inductive biases in diffusion models" arXiv:2504.12532 | Found in an index |
| R2 | 22 | Bertrand, Q. et al. (2025) "On the closed-form of flow matching: Generalization does not arise from target stochasticity" arXiv:2506.03719 | Found in an index |
| R2 | 23 | Yoon, T. et al. (2023) "Diffusion probabilistic models generalize when they fail to memorize" | Title not matched; no DOI or arXiv ID to check |
| R2 | 24 | Pizzi, E. et al. (2022) "A self-supervised descriptor for image copy detection" arXiv:2202.10261 | Found in an index |
| R2 | 25 | Chen, C. et al. (2024) "Towards memorization-free diffusion models" arXiv:2404.00922 | Found in an index |
| R2 | 26 | Azangulov, I. et al. (2026) "Adaptive diffusion guidance via stochastic optimal control" arXiv:2505.19367 | Found in an index |
| R3 | 1 | Carlini, N. et al. (2023) "Extracting Training Data from Diffusion Models" arXiv:2301.13188 | Found in an index |
| R3 | 2 | Carlini, N. et al. (2021) "Is Private Learning Possible with Instance Encoding?" arXiv:2011.05315 | Found in an index |
| R3 | 3 | Huang, Y. et al. (2020) "InstaHide: Instance-hiding Schemes for Private Distributed Learning" arXiv:2010.02772 | Found in an index |
| R3 | 4 | Carlini, N. et al. (2022) "Membership Inference Attacks From First Principles" arXiv:2112.03570 | Found in an index |
| R3 | 5 | Kairouz, P. et al. (2015) "The Composition Theorem for Differential Privacy" arXiv:1311.0776 | Found in an index |
| R3 | 6 | Jagielski, M. et al. (2020) "Auditing Differentially Private Machine Learning: How Private is Private SGD?" arXiv:2006.07709 | Found in an index |
| R3 | 7 | Feldman, V. (2020) "Does Learning Require Memorization? A Short Tale about a Long Tail" arXiv:1906.05271 | Found in an index |
| R3 | 8 | Carlini, N. et al. (2022) "The Privacy Onion Effect: Memorization is Relative" arXiv:2206.10469 | Found in an index |
| R3 | 9 | Carlini, N. et al. (2019) "The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks" arXiv:1802.08232 | Found in an index |
| R3 | 10 | Das, D. et al. (2024) "Blind Baselines Beat Membership Inference Attacks for Foundation Models" arXiv:2406.16201 | Found in an index |
| R3 | 11 | Somepalli, G. et al. (2023) "Understanding and Mitigating Copying in Diffusion Models" arXiv:2305.20086 | Found in an index |
| R3 | 12 | Somepalli, G. et al. (2023) "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models" arXiv:2212.03860 | Found in an index |
| R3 | 13 | Jain, A. et al. (2025) "Classifier-Free Guidance inside the Attraction Basin May Cause Memorization" arXiv:2411.16738 | Found in an index |
| R3 | 14 | Dockhorn, T. et al. (2023) "Differentially Private Diffusion Models" arXiv:2210.09929 | Found in an index |
| R3 | 15 | Yoon, T. et al. (2023) "Diffusion Probabilistic Models Generalize when They Fail to Memorize" | Title not matched; no DOI or arXiv ID to check |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

---

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 47 of 47 findings from 5 reviewers: it marked 4 as contradicted, and 11 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 2 · W10: Applying the results to text-to-image studies relies on a transfer from the linear-interpolant velocity field that the paper does not state
  > “This holds for every weighted empirical law, hence for each prior-indexed field, and combinations of fields with weights summing to one become the same combinations of scores.” (App. C.1, opening change-of-variables paragraph)
- Reviewer 2 · W16: Example A.1 credits Remark 2.7 of Liu &amp; Zuazua (2026) with more than it states; the full example is in Liu &amp; Zuazua (2025)
  > “The probability-flow ODE of the heat flow, which Liu &amp; Zuazua (2025; 2026) integrate, and the flow-matching field of the linear interpolant, which we integrate, are related by an exact change of variables.” (App. C.1, opening paragraph)
- Reviewer 2 · W11: The score-smoothing route misgroups Aithal et al. and leaves out the closed-form barycentre endpoints of Scarvelis et al.
  > “Two closed-form routes leave he training set by changing the field itself, score smoothng (Scarvelis et al., 2025; Chen, 2026; Aithal et al., 2024)” (Section 2, paragraph 'Memorisation and other routes off the training set')
- Reviewer 2 · W14: The main text reports two memorisation criteria without citing or defining them
  > “they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples outside a memorisation test nearest image more than 31 as far as the second nearest)” (Section 7, paragraph 'Learned fields')

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

---

## Attachment: Retraction Check (advisory, #1108)

The retraction check did not run: it is opt-in, and it was not requested for this review.

---

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 8682: ROS2 (the initials before its parentheses do not spell it)
- Body, line 8737: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 34 | Not defined | MLP | 7 |
| Body | 66 | Not defined | CIFAR | 29 |
| Body | 290 | Not defined | AND | 3 |
| Body | 439 | Not defined | PN | 36 |
| Body | 695 | Not defined | DL | 2 |
| Body | 708 | Not defined | PL | 72 |
| Body | 968 | Not defined | SSCD | 10 |
| Body | 1010 | Not defined | RK4 | 17 |
| Body | 1027 | Not defined | AI | 2 |
| Body | 1107 | Not defined | ETH | 1 |
| Body | 1117 | Defined again | ICML | 11 |
| Body | 1156 | Not defined | USENIX | 1 |
| Body | 1163 | Not defined | CVF | 3 |
| Body | 1163 | Not defined | IEEE | 4 |
| Body | 1174 | Defined again | ICLR | 11 |
| Body | 1211 | Defined again | CVPR | 3 |
| Body | 1215 | Not defined | MCMC | 2 |
| Body | 1215 | Defined again | ICML | 11 |
| Body | 1228 | Defined again | ICML | 11 |
| Body | 1231 | Defined again | ICLR | 11 |
| Body | 1240 | Defined again | ICML | 11 |
| Body | 1261 | Defined again | ICLR | 11 |
| Body | 1268 | Not defined | NJ | 1 |
| Body | 1309 | Defined again | ICLR | 11 |
| Body | 1312 | Not defined | PDE | 1 |
| Body | 1325 | Defined again | ICLR | 11 |
| Body | 1341 | Defined again | ECCV | 2 |
| Body | 1343 | Not defined | CADS | 1 |
| Body | 1345 | Defined again | ICLR | 11 |
| Body | 1349 | Defined again | ICLR | 11 |
| Body | 1363 | Defined again | ICML | 11 |
| Body | 1373 | Defined again | ICLR | 11 |
| Body | 1380 | Defined again | ICML | 11 |
| Body | 1399 | Defined again | CVPR | 3 |
| Body | 1413 | Defined again | ICLR | 11 |
| Body | 1416 | Not defined | ODE | 9 |
| Body | 1416 | Defined again | ICML | 11 |
| Body | 1424 | Defined again | ICLR | 11 |
| Body | 1428 | Defined again | ICML | 11 |
| Body | 1733 | Not defined | GPU | 3 |
| Body | 1733 | Not defined | NVIDIA | 1 |
| Body | 1734 | Not defined | CUDA | 3 |
| Body | 1735 | Not defined | CPU | 3 |
| Body | 1757 | Not defined | LAION | 3 |
| Body | 1881 | Not defined | OR | 1 |
| Body | 2673 | Not defined | DTi | 2 |
| Body | 2972 | Not defined | EhU | 1 |
| Body | 3674 | Not defined | HT | 3 |
| Body | 3674 | Not defined | ZT | 5 |
| Body | 3720 | Not defined | CFM | 6 |
| Body | 3779 | Not defined | FM | 1 |
| Body | 3821 | Not defined | SDE | 1 |
| Body | 3908 | Not defined | DKL | 7 |
| Body | 4136 | Not defined | RLet | 1 |
| Body | 4206 | Not defined | BL | 1 |
| Body | 4358 | Not defined | KL | 2 |
| Body | 4423 | Not defined | CovQ | 1 |
| Body | 4724 | Not defined | XR | 1 |
| Body | 5793 | Not defined | LSODA | 2 |
| Body | 5817 | Not defined | tPL | 1 |
| Body | 6016 | Not defined | DA | 10 |
| Body | 6027 | Not defined | rDA | 1 |
| Body | 6222 | Not defined | CN | 10 |
| Body | 6382 | Not defined | DQ | 1 |
| Body | 6398 | Not defined | kDQ | 2 |
| Body | 6406 | Not defined | CK | 5 |
| Body | 6428 | Not defined | kDEk | 1 |
| Body | 6428 | Not defined | kDRk | 1 |
| Body | 6526 | Not defined | BR0 | 5 |
| Body | 6584 | Not defined | wIL | 1 |
| Body | 6631 | Not defined | IL | 8 |
| Body | 6723 | Not defined | PK | 1 |
| Body | 6730 | Not defined | RK | 1 |
| Body | 7083 | Not defined | CS | 7 |
| Body | 7088 | Not defined | PCS | 1 |
| Body | 7092 | Not defined | CO | 2 |
| Body | 7097 | Not defined | kCO | 1 |
| Body | 7097 | Not defined | kCS | 1 |
| Body | 7105 | Not defined | DF | 7 |
| Body | 7105 | Not defined | NF | 8 |
| Body | 7110 | Not defined | DF2 | 1 |
| Body | 7343 | Not defined | LR | 2 |
| Body | 7619 | Not defined | SiLU | 1 |
| Body | 7627 | Not defined | DDPM | 1 |
| Body | 7969 | Not defined | DOP853 | 1 |
| Body | 8115 | Not defined | LIMIT | 2 |
| Body | 8139 | Not defined | PrN | 1 |
| Body | 8361 | Not defined | RS | 2 |
| Body | 8368 | Not defined | RS2 | 1 |
| Body | 8433 | Not defined | LF | 1 |
| Body | 8436 | Not defined | PLF | 1 |
| Body | 9288 | Not defined | README | 1 |
