# Editorial Decision Package

## Manuscript Information
- **Title**: Which Interventions Leave the Training Set? Guidance and Composition in Exact Conditional Flow Matching
- **Manuscript ID**: not assigned (anonymous ICML 2027 submission, 67-page conference build)
- **Venue**: ICML 2027 main track (no article type)
- **Decision Date**: 2026-12-21
- **Review Round**: Round 1
- **Mode / contract**: `full` mode, `reviewer_full` sprint contract `reviewer/reviewer_full/v2`, panel_size 5

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from a candidate or prose-named profile. `PROFILE_MEASURED` remains unavailable until a closed profile artifact and replay validator bind the exact target fields to the completed panel's `execution_topology_sha256`. Every seat also reports `NOT_CALIBRATED`.

## Criteria Binding

All five Phase 2 reports (EIC, R1, R2, R3, DA) disclose `criteria_binding_unavailable`. This is an explicitly unbound run: no formal ICML criteria were bound, and nothing in this package claims alignment with formal venue criteria. The judgements below use the sprint contract's dimensions and the general standards each seat names.

## Cross-Model Decision Check

Not run. `ARS_CROSS_MODEL` is unset, so Step 4b does not apply and no handoff envelope is emitted. The decision below is single-model.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: `work/panel-provenance.json` (`review-panel-provenance/1.0`); Schema 6 carrier `work/panel-provenance-carrier.json`, status `valid` (carrier PASS reported by the dispatching session; raw-byte SHA-256 re-checked here and matches)
- **Artifact SHA-256**: `b8c9bb8721a7eada4df15e0d552cb2147ec0cce1e6f183e748c4501bea1ff8d9`
- **Panel ID**: `paperA-icml2027-panel-2026-12-21-round1`
- **Normalized manifest SHA-256**: `a3a7a96c3e51fc88d7a2aa100fe74f526aae828714ff6f5d785ff7a76af68a58`
- **Execution topology SHA-256**: `b7e84332d480b461e6a7a3ad6578006edda0842a2bb5d43f96ec083b62bb3094`
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | agent-a8d4537eb9b518535+agent-ad6471bbe6613dacf | `unknown` | claude | anthropic | `null` |
| R1 | methodology | model | agent-acffcc69e5317b150+agent-ad8f76f2e09458a85+agent-a0c3336375ce84ea5 | `unknown` | claude | anthropic | `null` |
| R2 | domain | model | agent-a54849d59139abe67+agent-ac84e902ce2c462b3 | `unknown` | claude | anthropic | `null` |
| R3 | perspective | model | agent-a6b0bea9f3e73294f+agent-aee0aeedc54d1a179 | `unknown` | claude | anthropic | `null` |
| DA | da | model | agent-acf39e40e963fc508+agent-a8337d6cc20b27a12 | `unknown` | claude | anthropic | `null` |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | `true` |
| Within-panel invocation-context separation | `true` |
| Blind to peer outputs | `unknown` |
| Model-family distinct | `false` |
| Provider distinct | `false` |
| Human-reviewer distinct | `false` |

- **Binary independence claim**: Not computed (`not_computed_from_personas`). Persona or role diversity proves only `role_separated`. The panel is not described as independent.
- **Correlated-error disclosure** (required, reason `same_model_family`): All model-executed review seats used one model family; role separation does not remove correlated-error risk.

---

# Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Which Interventions Leave the Training Set? Guidance and Composition in Exact Conditional Flow Matching" to the ICML 2027 main track. Five role-separated review seats assessed it: a Journal-Fit Reviewer, three peer reviewers (methodology, domain, perspective) and a Devil's Advocate. Their execution provenance is reported above. It is not reduced to a binary independence claim, and all five seats ran on one model family.

## Decision

### Major Revision

## Sprint-Contract Mechanical Audit

Step 1, the role-scoped scoring matrix (`judgement_scale: sprint_contract`; ineligible `not_assessed` values excluded from numerator and denominator):

| Dimension | Priority | Eligible roles | Assessed eligible scores | Verdict (worst) |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | R1 = warn | warn |
| D2 domain_accuracy | mandatory | domain | R2 = warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | DA = warn; R1 = warn | warn |
| D4 cross_disciplinary_relevance | high | perspective | R3 = warn | warn |
| D5 writing_and_structure | normal | eic | EIC = warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | EIC = warn | warn |

No seat declared a block or a fatal block. No eligible seat abstained. No dimension is unassessed.

Step 2, the failure conditions:

| Condition | Expression | Quantifier | Evaluation | Fired |
|---|---|---|---|---|
| F1 (95) | any mandatory dimension has a fatal block | any | no fatal block on D1, D2, D3 or D6 | false |
| F2 (90) | any mandatory dimension scores 'block' | any | no block on D1, D2, D3 or D6 | false |
| F3 (70) | two or more mandatory dimensions score 'warn' or worse | majority | D1 (n=1, owner warn), D2 (n=1, owner warn), D3 (n=2, both warn), D6 (n=1, owner warn): four mandatory dimensions meet the majority test | true |
| F4 (60) | any high-priority dimension scores 'block' | any | D4 = warn, not block | false |
| F5 (40) | any dimension scores 'warn' or worse | any | all six dimensions at warn | true |
| F0 (10) | every dimension scores 'pass' | all | no dimension passes | false |

Step 3: of the fired conditions, F3 has the highest severity (70), so its action applies. The DA's CRITICAL table is empty, so there are no DA-CRITICAL adjudications.

dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=warn]
fired_conditions: [F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

The seat-level recommendations were Major Revision (Journal-Fit Reviewer) and Minor Revision (R1, R2, R3). Under the sprint contract the mechanical result governs (`editorial_decision_standards.md` §0). The recommendation matrix is not used to soften F3's action.

## Blocking Issues (0–3, immutable source order)

Selection rule: the Required items whose driving finding carries a transported Major severity. The other Required items also have to be resolved, but each is a bounded statement-level repair.

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | The significance of the blend results (sign rule, wc, spectral test) for ICML readers is asserted, not argued. By the paper's own account the regime is undeployed, and standard networks miss the blends. | EIC, R2 | `text: §1 p. 1 "We know of no deployed pipeline that then averages, guides or composes such labels across records"` | REV-1 |
| R2 | Theorems 4.1 and 4.2 appear in the main text only as conclusions, and the template's conditions (Lemma C.2) are not stated there. The reweighting half cannot be followed from 8 pages. | EIC | `text: §4.2.1 p. 4 "Theorems 4.1 and 4.2 are stated in full in Appendix A.1 with their numbers; we state their conclusions."` | REV-3 |
| R4 | The finite-cutoff qualifier on "only reweight" (near-tie mass not uniform in h) is supported only by App. SF.2 and is not quantified in the submission. | EIC (DA M1 reports the same sub-claim) | `text: §1 Contributions item 3, p. 2 "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)"` | REV-9 |

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|----------|------|---------------|------------|
| Journal-Fit Reviewer | Senior Area Chair, ICML 2027; theory of diffusion and flow samplers | Major Revision | 4 |
| Reviewer 1 | Applied mathematician: nonautonomous ODEs, singular perturbation, basin measure theory | Minor Revision | 4 |
| Reviewer 2 | Diffusion and flow-matching theory and practice: memorisation, guidance, composition | Minor Revision | 4 |
| Reviewer 3 | Privacy and security of ML: extraction, membership inference, copy detection, DP | Minor Revision | 3 |
| Devil's Advocate | Fixed adversarial seat | N/A, findings only | N/A, per-finding only |

Confidence is self-reported scope and uncertainty only. It was not used to weight, count or arbitrate anything below.

### Step 1a: Reviewer Summary Matrix

| Dimension | Journal-Fit Reviewer | R1 (Methodology) | R2 (Domain) | R3 (Perspective) |
|---|---|---|---|---|
| Overall recommendation | Major Revision | Minor Revision | Minor Revision | Minor Revision |
| Confidence / scope disclosure | 4: proofs not checked line by line; supplement not seen | 4: proofs in Apps. B–E checked step by step and partly recomputed; supplement not seen; learned-network experiments not rerun | 4: sign rule, threshold algebra and the Table 2 exact column checked; 55 pages of proofs not checked line by line | 3: privacy readings in scope; mathematics taken as given; supplement not seen |
| Key strengths | Exact dataset-free threshold wc (Cor. 4.6); one proof template; explicit separation from the closest results (Table 7); a usable sign rule (Table 6); honest learned-field reporting; regime map (Table 1) | Template applied uniformly; critical case w = wc proved (App. C.9); formal and proved statements kept apart; exact values reproduced; negative-prompt result verified | Faithful positioning against Liu & Zuazua, Cao et al. and Azangulov et al.; standard objects defined correctly; sign rule and threshold checkable (P₀ reproduced); deployed CFG not over-claimed | Target and sampler kept separate in privacy text; an atomless law not taken as evidence against replication; Nadaraya–Watson reading; concrete adversaries and dual use |
| Key weaknesses | → Step 1b (W1–W8) | → Step 1b (W1–W6) | → Step 1b (W1–W5) | → Step 1b (W1–W8) |
| # of questions | 4 | 4 | 4 | 4 |
| # of minor issues | 6 | 4 | 3 | 3 |

### Step 1b: Weakness Sub-Claim Inventory

Compact rendering: one row per sub-claim, one column per seat. Each cell records `position · transported severity · per-finding confidence · source finding`. `—` means not-mentioned (silence, not opposition). The typed evidence anchors are transported to the roadmap rows in Part 2. A DA cell records a DA issue row that reports the same sub-claim. It is never counted in agree or conflict.

Severity convention for a SPLIT: where two seats raise the same sub-claim at materially different transported severities (Major against Minor), the seat later in source order is recorded as `disputed (severity)`. Severity is never re-rated. Every sub-claim split from one parent keeps that parent's severity.

| SC | Parent weakness | EIC | R1 | R2 | R3 | DA issue row | agree / conflict | Disposition |
|---|---|---|---|---|---|---|---|---|
| SC-1 | Significance of the blend results asserted, not argued | raised · major · 4 · W1 | — | corroborated · major · 4 · W1 | — | — | 2 / 0 | CORROBORATED |
| SC-2 | Deployed (hard, shared-label) composition gets only a local result, developed in App. B.3 (Thm. B.7) | raised · major · 4 · W1 | — | corroborated · major · 4 · W1 | — | — | 2 / 0 | CORROBORATED |
| SC-3 | Thms. 4.1/4.2 given as conclusions only; template conditions (Lemma C.2) not in the main text | raised · major · 4 · W2 | — | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-4 | Notation and regime terms used before definition (ξ⋆, v̄, hard conditioning, identifying labels, positive priors) | raised · major · 4 · W2 | — | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-5 | Stacked qualifiers obscure the logical order (§1 p. 2, §6 p. 8, abstract, Table 1) | raised · major · 4 · W2 | — | — | disputed (severity; Table 1 remedy) · minor · 3 · W8 | — | 1 / 1 | SPLIT |
| SC-6 | The "interval-certified" sink claim (§5.1, §6) rests on Prop. SF.5, Lemma SF.3 and Table S7, none of which is in the build | raised · major · 3 · W3 | disputed (severity) · minor · 4 · W2 | — | — | — | 1 / 1 | SPLIT |
| SC-7 | Other §5 numbers checkable only in S-tables (143/3841, CIFAR-10 exact-field pairs, factor Table S23) | raised · major · 3 · W3 | — | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-8 | Replication-criterion fractions (ratio test, copy detection; "most still copy") only in Table S9 | raised · major · 3 · W3 | — | — | disputed (severity) · minor · 4 · W3 | — | 1 / 1 | SPLIT |
| SC-9 | Finite-cutoff qualifier on "only reweight" (near-tie mass not uniform in h) supported only by App. SF.2, not quantified | raised · major · 3 · W3 | — | — | — | M1 · major · 4 | 1 / 0 | SINGLE-REVIEWER, DA-corroborated |
| SC-10 | Completeness statements (Reproducibility statement p. 15, Table 4, p. 13) claim proofs that are not in the build | raised · major · 3 · W3 | disputed (severity) · minor · 5 · W1 | — | — | — | 1 / 1 | SPLIT |
| SC-11 | Figure 4(a) cites result numbers that do not exist in this build | raised · minor · 5 · W4 | corroborated · minor · 5 · W4 | — | corroborated · minor `[SEVERITY-SOURCE: letter-fallback]` · 3 `[CONFIDENCE-SOURCE: report-level]` · Minor Issues | — | 3 / 0 | CONSENSUS-3 (R2 silent) |
| SC-12 | Appendix sentences send the reader to §5 for material §5 does not contain | raised · minor · 5 · W5 | — | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-13 | The title's question is broader than the class it is answered for | raised · minor · 4 · W6 | — | disputed (severity) · major · 4 · W1 ("narrower than the title suggests") | — | — | 1 / 1 | SPLIT |
| SC-14 | Contributions item 3 and the Table 1 guidance cell present results deducible from prior work as a contribution | raised · minor · 4 · W7 | — | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-15 | CIFAR-10 pair count: eight (Fig. 2(c)) against twenty (§5.1) | raised · minor · 4 · W8 | — | corroborated · minor · 4 · W3 | — | — | 2 / 0 | CORROBORATED |
| SC-16 | Protocol behind the learned-network and exact-field numerics absent (architectures, training, sampler, stopping rule, seeds) | — | raised · minor · 4 · W3 | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-17 | Other wrong pointers: §4.2.2 points to App. A.1 for a sketch that is in C.5; Table 6 attributes 1.368 wc to Thm. 4.4 | — | raised · minor · 5 · W4 | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-18 | The blend-harm readings leave unstated that the adversary must know which pair each midpoint came from | — | raised · minor · 3 · W5 | — | corroborated · minor `[SEVERITY-SOURCE: letter-fallback]` · 3 `[CONFIDENCE-SOURCE: report-level]` · Assumption Audit / Q4 | — | 2 / 0 | CORROBORATED |
| SC-19 | Exactness (t → 1 only) and occurrence premises of the harm claim unstated; App. SA.1 absent | — | raised · minor · 3 · W5 | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-20 | The triangle "exact" entries are Monte Carlo fractions without standard errors; Fig. 1(c) and Table 2 differ by about 1.6 points | — | raised · minor · 3 · W6 | — | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-21 | The abstract should state the deployment gap as plainly as §6 does | disputed (existence: "The abstract delimits the scope correctly") · minor · 4 · W6 | — | raised · major · 4 · W1 | — | — | 1 / 1 | SPLIT |
| SC-22 | The product-of-experts and AND-operator comparison in §2 is supported only by App. SA.2; the product statement needs its regime | — | — | raised · minor · 4 · W2 | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-23 | The "uncertified" status of the CIFAR-10 computation is missing from the Fig. 1(d) and Fig. 2(c) captions | — | — | raised · minor · 4 · W3 | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-24 | Relevant non-overlapping prior work not cited (early empirical-optimum results, target stochasticity, GMM guidance theory, Feynman–Kac correctors) | — | — | raised · minor · 4 · W4 | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-25 | §5.2 learned-field statements cannot be checked against Table 2 (B = 3 nonzero standard-velocity fractions, "every guidance strength", same-source comparison) | — | — | raised · minor · 3 · W5 | — | — | 1 / 0 | SINGLE-REVIEWER |
| SC-26 | The one-query extraction probability understates exposure under the cited adversary's 5,000-query threat model | — | — | — | raised · minor · 4 · W1 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-27 | Label noise moves exposure onto the records of third parties with nearby labels rather than lowering it | — | — | — | raised · minor · 4 · W2 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-28 | Replication criteria (thresholds, polarity) and "copy share" (exact vs thresholded) not defined in the main text | — | — | — | raised · minor · 4 · W3 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-29 | The blend harm is not connected to the instance-encoding and informed-adversary literature | — | — | — | raised · minor · 4 · W4 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-30 | "Averaged away by repeated queries" has no argument; it holds only for small ρ; DP link missing | — | — | — | raised · minor · 4 · W5 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-31 | The practical corollary of "such a reduction comes from elsewhere" is not drawn | — | — | — | raised · minor · 3 · W6 | — (see DA M2 below) | 1 / 0 | SINGLE-REVIEWER |
| SC-32 | The latent-diffusion transfer returns training latent codes; decoding is only a reconstruction | — | — | — | raised · minor · 3 · W6 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-33 | "Fixed-step sampling is not a reliable mitigation" does not say what it would mitigate; one positive control | — | — | — | raised · minor · 3 · W7 | — | 1 / 0 | SINGLE-REVIEWER |
| SC-34 | The privacy reading appears only in the Impact Statement; no plain-language statement in §1 of what "only reweight" and "blend" mean for copying | — | — | — | raised · minor · 3 · W8 | — | 1 / 0 | SINGLE-REVIEWER |

Surface-form parity (Step 1c): R3's two corroborations (SC-11 from its Minor Issues list, SC-18 from its Assumption Audit) are informal in placement and wording. They are counted on substance, because each names the same defect at the same anchor. No sub-claim was ruled unevaluable.

Editor's anchor note (no new finding): SC-2's anchor says the shared-label conjunction gets "only a local result, and only in Appendix B.3". The main text does state the conclusion of Thm. B.7(c) in passing (p. 2, and §4.2.5 on p. 6: "a local result that does not say where the other sources end"). What remains open in SC-2 is developing that result into the bridge to deployed composition that the EIC asks for, or extending it as R2 asks. Stating it again would not be enough.

## Consensus Analysis

### Points of Agreement (Consensus)

**[CONSENSUS-4]**: None.

**[CONSENSUS-3]** (three of the four non-DA seats agree, the fourth is silent):
1. SC-11: Figure 4(a) cites "Thm 5.1(d)", "Thm 5.2(a), (c)", "Prop 5.5(b)" and "Thm 5.3(b)", which do not exist in this build (EIC W4, R1 W4, R3 Minor Issues). R2 is silent. The main text cites this figure as the illustration of the sign rule, and its caption makes a claim about "the cited theorem", so the stale labels hide which hypotheses apply. → REV-11 (Required R6).

### Below the Consensus Bar (#1100)

- [CORROBORATED] EIC, R2: the significance of the blend results for the readership is asserted, not argued. SC-1 → REV-1 (Required R1).
- [CORROBORATED] EIC, R2: deployed composition (hard, shared labels) has only a local result, Thm. B.7. SC-2 → REV-2 (S1).
- [CORROBORATED] EIC, R2: the CIFAR-10 pair count differs between Fig. 2(c) and §5.1. SC-15 → REV-15 (S9).
- [CORROBORATED] R1, R3: the blend-harm readings leave the pair-identification premise unstated. SC-18 → REV-18 (S11).
- [SINGLE-REVIEWER] EIC: the finite-cutoff qualifier on "only reweight" rests only on App. SF.2. SC-9 → REV-9 (Required R4).
  - DA-corroborated: DA row M1 reports the same sub-claim. The DA is not an independent seat and does not change the count. Transported severities side by side: EIC major, DA major.
- [SINGLE-REVIEWER] EIC: Thms. 4.1/4.2 and the template conditions are not stated in the main text. SC-3 → REV-3 (Required R2).
- [SINGLE-REVIEWER] R1: the experimental protocol is absent from the build. SC-16 → REV-16 (Required R7).
- [SINGLE-REVIEWER] EIC: SC-4, SC-7, SC-12, SC-14. R1: SC-17, SC-19, SC-20. R2: SC-22, SC-23, SC-24, SC-25. R3: SC-26 to SC-34. Each goes to the Suggested table (REV-n = SC-n).

Few seats is not low importance. SC-3, SC-9 and SC-16 are single-seat findings, and each is Required on its own criterion and anchored evidence: venue convention for SC-3, the reading of the headline claim for SC-9, D1 reproducibility for SC-16.

### Points of Disagreement

The Journal-Fit Reviewer is a party to all four disagreements. The resolutions below therefore rest on the anchored evidence and on which dimension owns the question. The EIC's position gets no casting weight.

**Disagreement 1: How severe the dense, qualifier-laden exposition is, and what to do with Table 1 (SC-5)**
- **EIC view** (W2, Major): several main-text sentences carry three or four qualifiers each (p. 2 "What the answer changes", p. 8 Limitations). Cut the hedges in §1 and §6 to one statement of scope, because "Table 1 already carries the scope".
- **R3 view** (W8, Minor): the abstract and Table 1 pack many qualifiers into single sentences and cells. Add a plain-language statement to §1 and cut one regime column of Table 1 into a footnote.
- **Disagreement type**: Severity disagreement, plus a direction difference over Table 1.
- **Editor's Resolution**: Should fix (REV-5). Reduce the repeated scope hedges in §1 and §6 to one statement each. The Table 1 change is the author's choice, provided all three regimes (positive priors; hard, identifying labels; hard, shared labels) stay visible where Table 1 is read.
- **Resolution Rationale**: Both seats find the problem at the same pages, so it exists. Presentation belongs to D5, whose only eligible seat is the EIC, so the EIC's diagnosis is taken as authoritative on what the problem is. The Major weight of EIC W2 attaches mainly to the main-text omission of the theorems (SC-3, Required). The hedge reduction is a sentence-level edit. The two Table 1 remedies are compatible only if the scope stays visible. Neither seat shows that its version is the only fix, so that choice is left to the author (author-autonomy principle).

**Disagreement 2: How severe the dependence on the unreviewed supplement is (SC-6, SC-8, SC-10)**
- **EIC view** (W3, Major, confidence 3, supplement not seen): the experimental section, the certified-sink claim, the replication fractions and the finite-cutoff caveat cannot be assessed from the submission. The appendix also lists SF results as proved.
- **R1 view** (W1 and W2, Minor): the completeness statements are untrue of this build, and the certified-sink claim rests on Prop. SF.5 and Lemma SF.3, which are absent. Only secondary claims depend on them, and the core theorems are unaffected.
- **R3 view** (W3, Minor): the replication criteria and the fractions behind "most still copy" are deferred to Table S9.
- **Disagreement type**: Severity disagreement. All three seats agree on existence; the EIC also writes that "the S-pointers do not affect the theorems".
- **Editor's Resolution**: Each seat's severity is transported unchanged. Obligations are set on the evidence. SC-6 (certified sinks) and SC-10 (completeness statements) are Required (REV-6 = R3, REV-10 = R5). SC-8 (replication fractions) is Suggested (REV-8 = S5), handled together with R3's definitional request (REV-28).
- **Resolution Rationale**: SC-6 and SC-10 are statements the submission makes about itself: "proved in full in its appendices" and "interval arithmetic certifies". R1 checked both against the build's contents (confidence 5 and 4) and found them unsupported there. Methodology claims defer to R1's expertise, and R1's check is direct. Whatever their impact on the core, a statement about the submission that the submission cannot support must be corrected before acceptance. The repair is bounded either way: include the proofs or re-attribute the claims to the supplement. SC-8 concerns secondary empirical readings that the paper frames as a scope result. A sentence-level addition repairs it, so it does not rise to Required.

**Disagreement 3: Whether the title overreach is minor (SC-13)**
- **EIC view** (W6, Minor): the title asks a broader question than the regime answered. Name the regime in the title or a subtitle.
- **R2 view** (W1, Major bundle): the contribution "is narrower than the title ('Guidance and Composition') suggests". This is part of a Major finding about the deployment gap.
- **Disagreement type**: Severity disagreement (the transported parent severities differ).
- **Editor's Resolution**: Should fix (REV-13). Make the title or subtitle name the regime.
- **Resolution Rationale**: Both seats agree that the title promises more than the class answered. R2's Major attaches to the deployment gap itself, which is handled by REV-1 (Required) and REV-2. R2's suggested remedies do not target the title wording. On the title alone, the evidence (p. 2: "our results do not say that such guidance only reweights") supports a wording fix, not a structural one.

**Disagreement 4: Whether the abstract should state the deployment gap (SC-21)**
- **R2 view** (W1): state the deployment gap in the abstract (and on p. 2) as plainly as §6 does.
- **EIC view** (W6 and the D6 judgement row): "The abstract delimits the scope correctly, so the mismatch is confined to the title"; "The abstract is carefully delimited".
- **Disagreement type**: Existence disagreement.
- **Editor's Resolution**: Consider (REV-21). The author decides whether to add a clause to the abstract and explains the choice in the response. The p. 2 part of R2's request is not optional: it is covered by REV-1.
- **Resolution Rationale**: The abstract was checked as the anchor. It names the regime ("priors strictly positive on a common finite support, as under Gaussian label noise on identifying labels") and ends "These blends are properties of the regression target: our velocity networks (d ≤ 2) miss them, and whether trained compositional samplers reach them is open." It does not say that no known pipeline composes such labels. So the abstract is accurate (the EIC is right), and it is less explicit than §6 (R2 is right). Neither reading shows an error, so the item stays the author's choice. DA rows M1 and M3 also bear on the abstract (see below). They are recorded beside this item and do not change its count.

### Devil's Advocate Rows: Adjudication Record

The DA's CRITICAL table is empty, so there is no DA-CRITICAL adjudication and nothing blocks on DA grounds (`da_critical_adjudications: []`). The DA's score (D3 = warn) enters the scoring matrix as an eligible D3 seat, together with R1's D3 = warn. The three MAJOR rows were handled under #1098. A DA row is recorded only beside a sub-claim that a non-DA seat raised. It never creates a sub-claim, never changes a count, and is never treated as independent corroboration (all seats share one model family).

- **M1 (limit order carries the headline; major, confidence 4)**: reports the same sub-claim as EIC W3's finite-cutoff qualifier (SC-9). Recorded as DA-corroboration on REV-9 (Required R4). The DA's sub-point that the abstract states "only reweight" without the limit-order qualifier differs from the EIC's statement that the abstract delimits the scope correctly. That difference is shown beside REV-9 and REV-21. It is not a disputed non-DA position.
- **M2 (the trained-sampler significance claim is close to a tautology; major, confidence 4)**: no non-DA seat raised this sub-claim. It targets the passage "such a reduction comes from the fit, the finite cutoff or the discretisation" (p. 2; Impact Statement p. 9). R3 (W6, SC-31) and the EIC's Significance paragraph read the same passage as the paper's most actionable message. R3 asks the authors to draw its corollary; the DA asks for a testable consequence or a recast as a statement about the target alone. The two directions differ, and that difference stays visible beside REV-31. M2 creates no roadmap item.
- **M3 (unsupported scope premise: noised shared labels may fall under §4.2; major, confidence 3)**: no non-DA seat raised this sub-claim as a weakness. EIC W1 and R2 W1 take the "no deployed pipeline" premise as given, and R2's Question 4 asks whether any plausible pipeline produces the positive-prior regime. M3 creates no roadmap item. It bears directly on how REV-1 and REV-2 are answered.

The DA's M2 and M3, and R2's Question 4, are not roadmap obligations. Because they concern the premise on which REV-1 turns, the authors are asked to answer them in the response letter: does Gaussian noise on shared class or text labels fall under Theorems 4.1–4.4 and Corollary 4.6, and what follows for the deployment statements?

## Decision Rationale

The sprint contract decides this round mechanically. Four mandatory dimensions sit at warn and none at block: methodology rigor (R1), domain accuracy (R2), argumentative coherence (R1 and the DA) and venue fit and contribution (EIC). Condition F3 therefore fires, and its action, Major Revision, takes precedence over F5's Minor Revision. No seat found a mathematical error. R1 checked the proofs of Appendices C.3–C.9 step by step and found nothing that affects a stated result. R1, R2 and the DA each reproduced the exact two-atom probabilities in Table 2. The decision is not a judgement on the theorems.

It rests on four things:

- **Significance of the new core.** The EIC and R2 independently find that the significance of the blend results is not argued. The regime is one the paper itself calls undeployed, and the result closest to deployed composition is local (REV-1, REV-2).
- **Main-text followability.** Within 8 pages the reweighting half of the paper cannot be followed (REV-3).
- **Self-description.** The submission makes statements about itself that it cannot support: proofs "in full" and "certified" sinks whose arguments are only in the supplement (REV-6, REV-10).
- **Reproducibility and the headline caveat.** The protocol behind the learned-field scope result and the finite-cutoff caveat on the headline "only reweight" are both missing from the submission (REV-16, REV-9).

Three of the four non-DA seats signalled Minor Revision. A less strict outcome is still not available: the contract's precedence fixes the action, and softening a fired condition on post-hoc grounds is forbidden. A stricter one is not warranted either. No dimension is at block, no fatal block was declared, and every seat calls the core publishable or correct. Each Required item can be repaired by rewriting, moving existing material from the extended version into the conference appendix, or adding a protocol paragraph. The panel did not ask for new theorems or experiments. The four disagreements are resolved above. The DA's unanswered premise question (M3) is passed to the authors as a response-letter item, not as an obligation.

---

# Part 2: Revision Roadmap

Machine core: the `revision-roadmap/1.1` JSON artifact is not emitted in this package. Its required `base_draft_sha256`, `block_manifest_sha256` and per-item `proposed_targets[]` block IDs need a bound block manifest of the draft, and none was supplied to this synthesis. Block IDs are not invented here. The rows below carry every reviewer-owned field of the core (`id` = REV-n, `source_refs`, `sub_claim_ids`, severity, typed evidence anchor, confidence, `consensus_level`, `obligation_class`, typed `cost_scope`, closed `consequence_if_unaddressed`). `scripts/revision_roadmap.py` binds the block targets once a manifest exists. Rows are in immutable source order (seat EIC, R1, R2, R3, DA; then finding ordinal; then sub-claim ordinal). `R<n>` and `S<n>` are transport references, not ranks.

Obligation counts: must_fix 7, should_fix 24, consider 3; total 34. Editorial decision: Major Revision.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 (REV-1) | Argue the significance of the blend results for the ICML readership in the main text: name a concrete consumer, and say what the exact threshold predicts for, or how it could be tested on, a trained compositional sampler. Source refs EIC/finding/1/1, R2/finding/1/1. | SC-1 | major (EIC); major (R2) | `text: §1 p. 1 "We know of no deployed pipeline that then averages, guides or composes such labels across records"` (EIC); `text: §6, p. 8 "These blends need strictly positive priors on labels combined across records"` (R2) | 4: core expertise, theory of diffusion and flow samplers (EIC); 4: guidance and composition in practice (R2) | EIC, R2 · CORROBORATED | must_fix | section: §1 "What the answer changes" (p. 2) and §6 (p. 8) | claim_scope_unsupported → claim: significance of the blend results (§1, p. 2) |
| R2 (REV-3) | State Theorem 4.2(a)/(c) in full and Theorem 4.1 in one display in the main text, and state the Lemma C.2 conditions behind the (S1)–(S2) template in one sentence of §4.2. Source ref EIC/finding/2/1. | SC-3 | major | `text: §4.2.1 p. 4 "Theorems 4.1 and 4.2 are stated in full in Appendix A.1 with their numbers; we state their conclusions."` | 4: core expertise, reading and chairing ML theory submissions | EIC · SINGLE-REVIEWER | must_fix | section: §4.2.1–§4.2.2 (p. 4) | reader_traceability_reduced → section: §4.2 |
| R3 (REV-6) | Either include Prop. SF.5, Lemma SF.3 and the certified rows of Table S7 in the conference appendix, or reword §5.1 and §6 so that the claim is attributed to the supplement and not called certified in this paper. Source refs EIC/finding/3/1, R1/finding/2/0. | SC-6 | major (EIC); minor (R1) | `text: §5.1, p. 8 "interval arithmetic certifies Γ(0) ≺ 0 and a positive"` (R1); `text: §1 Contributions item 3, p. 2 "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)"` (EIC parent anchor) | 3: supplement not seen (EIC); 4: dependency clear from Table 4 (R1) | EIC, R1 · SPLIT (resolved: Disagreement 2) | must_fix | section: §5.1 (p. 8), §6, conference appendix | evidence_gap_remains → claim: interval-certified sink balls (§5.1, §6) |
| R4 (REV-9) | State in the main text that "only reweight" holds as t → 1 at fixed h. Give the size of the near-tie mass at the cutoff the samplers use (as a fraction of sources, for the Table 2 configurations), so a reader can tell when the reweighting and sign-rule reading applies. Source ref EIC/finding/3/4. | SC-9 | major (EIC); DA row M1: major | `text: §1 Contributions item 3, p. 2 "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)"` (EIC); DA M1: `text: Section 6 Limitations, p. 8 "grows as h decreases, tending to that of the hard average, so no bound uniform in h is small"` | 3: editorial judgement, supplement not seen (EIC); DA 4: close reading of §§1, 4, 6 | EIC · SINGLE-REVIEWER, DA-corroborated (corroborating_sources: DA M1) | must_fix | section: §1 Contributions item 3 (p. 2), §6 Limitations (p. 8) | claim_scope_unsupported → claim: "only reweight" at a finite cutoff (abstract; §1 item 3) |
| R5 (REV-10) | Restrict the completeness statements (Reproducibility statement p. 15; organisation paragraph p. 13) to results whose proofs this build contains, and mark the SF items in Table 4 as proved in the supplement, or move the proofs in. Source refs EIC/finding/3/5, R1/finding/1/0. | SC-10 | major (EIC); minor (R1) | `text: Reproducibility statement, p. 15 "theorem, proposition, lemma, corollary and example of this paper is proved in full in its appendices, including the"` (R1) | 5: direct check of the appendix contents (R1); 3 (EIC) | EIC, R1 · SPLIT (resolved: Disagreement 2) | must_fix | sentence: Reproducibility statement p. 15; p. 13 organisation paragraph; Table 4 SF rows | claim_scope_unsupported → claim: completeness of the proofs in this build |
| R6 (REV-11) | Regenerate Figure 4(a) with the conference numbering (Thm. 4.1(d),(e), Thm. 4.2(a),(c), Prop. 4.5(b), Thm. 4.3(b), as the reviewers identify them). Source refs EIC/finding/4/0, R1/finding/4/1, R3/editorial/1/0. | SC-11 | minor (EIC); minor (R1); minor `[SEVERITY-SOURCE: letter-fallback]` (R3) | `figure: Figure 4(a), p. 20 — right-column labels "Thm 5.1(d)" through "Thm 5.3(b)"` | 5 (EIC); 5 (R1); 3 `[CONFIDENCE-SOURCE: report-level]` (R3) | EIC, R1, R3 · CONSENSUS-3 (R2 silent) | must_fix | other (surface_id `figure_regeneration`): Figure 4(a), p. 20 | reader_traceability_reduced → figure: Figure 4(a) |
| R7 (REV-16) | Add a protocol paragraph or table to the conference appendix: architectures (width, depth), training pairs, loss and optimiser, steps, sampler and step count, cutoff, the exact-field stopping rule (stiff Radau and bisection), and how the five seeds differ. Source ref R1/finding/3/0. | SC-16 | minor | `absence: §5, Table 2 and Appendices A–E — expected network architectures, training hyperparameters, sampler cutoff and the exact-field stopping rule behind Table 2, Figure 2(b) and §5.1; checked §5.1, §5.2, §6, the Table 2 and Figure 2 captions, the Reproducibility statement on pp. 14–15, and Appendices A–E` | 4: reporting completeness directly checkable | R1 · SINGLE-REVIEWER | must_fix | section: conference appendix (new protocol paragraph or table) for Table 2, Fig. 2(b), §5.1 | method_reproducibility_unresolved → table: Table 2 and §5.1–§5.2 |

### Required Item Details

**R1: Argue the significance of the blend results**
- **Problem**: The sign rule, the threshold wc and the spectral test live in a regime that, by the paper's own account, no known pipeline uses ("we study it because every endpoint is determined there", p. 1). Standard networks miss the blends (Table 2). The "What the answer changes" paragraph (p. 2) argues only for the reweighting half.
- **Source**: EIC W1 ("the significance for ICML readers rests on theoretical interest that the paper asserts more than it argues"); R2 W1 ("The surprising part, the blends, has no demonstrated counterpart in a deployed sampler").
- **Requirement**: Add a main-text argument that names who uses the blend results and what changes for them. Possible routes the seats name: develop the hard shared-label conjunction (Thm. B.7(c)) as the bridge to deployed composition; state what wc predicts for a trained compositional sampler and how to test it; show a model-level quantity that tracks wc. R2's minimum is to state the deployment gap on p. 2 as plainly as §6 does and to say which results are local in the shared-label regime. In the response letter, also answer R2's Question 4 and DA M3: do noised shared labels fall under §4.2?
- **Acceptance criteria**: §1 or §6 contains an explicit argument naming at least one consumer of the blend results and one concrete prediction or test, and p. 2 states the deployment gap and which shared-label results are only local.

**R2: Make the reweighting half followable from the main text**
- **Problem**: Theorems 4.1 and 4.2 appear only as conclusions, and the (S1)–(S2) template depends on Lemma C.2 conditions that the main text does not state.
- **Source**: EIC W2 ("an ICML reviewer who stops at p. 8 can follow the threshold story (§4.2.3–4.2.5) but not the reweighting half or the template that ties the two together").
- **Requirement**: State Theorem 4.2(a)/(c) in full and Theorem 4.1 in one display, and add one sentence giving the Lemma C.2 boundedness, continuity and limit-point conditions, all within the 8-page limit.
- **Acceptance criteria**: The main text contains the full hypotheses and conclusions of Theorem 4.2(a)/(c), a display for Theorem 4.1, and the Lemma C.2 conditions, with the main text still ending by p. 8.

**R3: Support or re-attribute the certified-sink claim**
- **Problem**: §5.1 and §6 call the sink rows "interval-certified". The certificate's soundness rests on Prop. SF.5 and Lemma SF.3 (Table 4), and the rows are in Table S7. None of these is in the 67-page build.
- **Source**: R1 W2; EIC W3 (certified sink rows, Table S7; Prop. SF.5 listed as proved only in the supplement).
- **Requirement**: Include Prop. SF.5, Lemma SF.3 and the certified rows of Table S7 in the conference appendix, or reword §5.1 and §6 so the claim is attributed to the supplement and is not called certified in this paper.
- **Acceptance criteria**: Every main-text use of "certified" for the sink rows either points to a proof and table contained in the submission or is reworded as a claim proved in the supplement.

**R4: State and quantify the finite-cutoff qualifier on "only reweight"**
- **Problem**: "Only reweight" holds as t → 1 at fixed h. At a positive cutoff some mass stays near a tie, and no bound uniform in h is given. This qualifier governs how practitioners should read the headline, yet the submission supports it only by pointing to App. SF.2 and gives no size.
- **Source**: EIC W3 and Question 2. DA M1 reports the same sub-claim (not counted). The DA also asks that the limit order be stated in the abstract; the EIC holds that the abstract delimits the scope correctly. That point is left to the author under REV-21.
- **Requirement**: State the limit order where the headline is claimed (§1 Contributions item 3). Give in the main text the near-tie mass at the cutoff the samplers use, for the configurations of Table 2.
- **Acceptance criteria**: The main text states that the reweighting results hold in the limit t → 1 at fixed h and reports a numerical near-tie mass at the cutoff used, without requiring the supplement.

**R5: Correct the completeness statements**
- **Problem**: The Reproducibility statement (p. 15) says every result "is proved in full in its appendices" and names Prop. SF.4, Prop. SF.10, Cor. SF.11 and Prop. SF.12. Table 4 lists Prop. SF.5 as proved using Lemma SF.3. The organisation paragraph (p. 13) says the appendix contains "the proofs of every result stated in the main text". None of the SF items is in this build.
- **Source**: R1 W1 (confidence 5, direct check); EIC W3.
- **Requirement**: Restrict the statements to the results whose proofs this build contains, and mark the SF items as proved in the supplement, or move those proofs into the conference appendix.
- **Acceptance criteria**: Every result that the Reproducibility statement, the p. 13 paragraph or Table 4 describes as proved in this paper has its proof in the submitted PDF, and every other result is explicitly marked as proved in the supplement.

**R6: Fix the stale result labels in Figure 4(a)**
- **Problem**: The right column of Figure 4(a) cites "Thm 5.1(d)", "Thm 5.1(e)", "Thm 5.2(a), (c)", "Prop 5.5(b)" and "Thm 5.3(b)". This build has no Section 5 theorems.
- **Source**: EIC W4; R1 W4; R3 Minor Issues.
- **Requirement**: Regenerate the figure with the current numbering. The EIC suggests a build-time check that every result label printed inside a figure resolves.
- **Acceptance criteria**: Every result label in Figure 4(a) names a result that exists in the submitted build and whose hypotheses cover the configuration in its row.

**R7: Report the experimental protocol**
- **Problem**: Table 2, §5.1–5.2, Figure 2(b) and the CIFAR-10 fractions depend on a protocol that the build defers to Tables S20, S21 and S23 and App. SF. The protocol covers architectures, training budget, sampler and cutoff, the exact-field stopping rule, and the seeds. The abstract draws a conclusion from these runs.
- **Source**: R1 W3 and Question 2.
- **Requirement**: Add a short protocol paragraph or table to the conference appendix with the items listed in the row above.
- **Acceptance criteria**: A reader can find, within the submitted PDF, the architecture, training-set size, optimiser, training length, sampler, step count and cutoff for every learned column of Table 2, and the stopping rule for the exact-field integrations.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 (REV-2) | Develop the hard shared-label conjunction (Thm. B.7(c), already stated in passing in §4.2.5) as the bridge to deployed composition. R2's costlier option: extend Thm. B.7 toward a global statement for two-class conjunctions, or test a trained class-conditional compositional sampler. | SC-2 | major (EIC); major (R2) | `text: §1 p. 1 "We know of no deployed pipeline that then averages, guides or composes such labels across records"` (EIC); `text: §6, p. 8 "These blends need strictly positive priors on labels combined across records"` (R2) | 4 (EIC); 4 (R2) | EIC, R2 · CORROBORATED | should_fix | section: §4.2.5 (p. 6), App. B.3 Thm. B.7 | claim_scope_unsupported → claim: relevance to deployed composition |
| S2 (REV-4) | Define ξ⋆, v̄ (or use vφ,w), "hard conditioning", "identifying labels" and "positive priors" before first use. | SC-4 | major | `text: §4.2.1 p. 4 "Theorems 4.1 and 4.2 are stated in full in Appendix A.1 with their numbers; we state their conclusions."` | 4 | EIC · SINGLE-REVIEWER | should_fix | sentence: Contributions (p. 2), Fig. 1 caption, Table 1 and §1 | reader_traceability_reduced → section: §1–§3 |
| S3 (REV-5) | Reduce the stacked scope hedges in §1 (p. 2) and §6 (p. 8) to one statement each. The Table 1 change is the author's choice, provided all three regimes stay visible. | SC-5 | major (EIC); minor (R3) | `text: §4.2.1 p. 4 "Theorems 4.1 and 4.2 are stated in full in Appendix A.1 with their numbers; we state their conclusions."` (EIC); `text: p. 1, Abstract "only reweight the training examples"` (R3) | 4 (EIC); 3 (R3) | EIC, R3 · SPLIT (resolved: Disagreement 1) | should_fix | sentence: §1 p. 2, §6 p. 8, abstract, Table 1 | interpretive_ambiguity_remains → section: §1 and §6 |
| S4 (REV-7) | State in §5 the one or two numbers each S-pointer supports (143/3841, the CIFAR-10 exact-field pairs, the factor table), or supply them in the submission. | SC-7 | major | `text: §1 Contributions item 3, p. 2 "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)"` (parent anchor) | 3 | EIC · SINGLE-REVIEWER | should_fix | section: §5.1 (pp. 7–8) | evidence_gap_remains → section: §5.1 |
| S5 (REV-8) | Report in §5.2 the ratio-test and copy-detection fractions now in Table S9, including the fraction behind "most still copy one image". | SC-8 | major (EIC); minor (R3) | `text: §1 Contributions item 3, p. 2 "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)"` (EIC parent); `absence: §5.2 and §1 "What the answer changes" — expected the thresholds, polarity and the fraction behind "most" for the three replication criteria; checked pp. 1–9, Table 3 (p. 14), Appendices A–E` (R3) | 3 (EIC); 4 (R3) | EIC, R3 · SPLIT (resolved: Disagreement 2) | should_fix | sentence: §5.2 | evidence_gap_remains → claim: trained networks fail the ratio test yet still copy (§5.2) |
| S6 (REV-12) | Repoint or delete the appendix sentences that cite §5 for material §5 lacks (App. A.1 p. 18; Fig. 4 caption p. 20; Thm. 4.4 proof p. 51; Remark C.7 p. 57), and the App. A.1 reference to "the linear-Gaussian experiment" (p. 16). | SC-12 | minor | `text: App. A.1 p. 18 "Section 5 finds that the two give different atom assignments"` | 5 | EIC · SINGLE-REVIEWER | should_fix | sentence: App. A.1 pp. 16, 18; Fig. 4 caption p. 20; p. 51; Remark C.7 p. 57 | reader_traceability_reduced → section: Appendices A and C |
| S7 (REV-13) | Name the regime in the title or subtitle (for example "under Positive Priors" or "for the Exact Conditional Flow-Matching Target"). | SC-13 | minor (EIC); major (R2 parent) | `text: §1 p. 2 "our results do not say that such guidance only reweights."` (EIC); `text: §6, p. 8 "These blends need strictly positive priors on labels combined across records"` (R2) | 4 (EIC); 4 (R2) | EIC, R2 · SPLIT (resolved: Disagreement 3) | should_fix | sentence: title | claim_scope_unsupported → manuscript: title |
| S8 (REV-14) | Recast Contributions item 3 as an extension of the known fixed-strength result. Mark Thm. 4.2(a) at fixed w as recovering prior work, and credit Jiang & Ma and Liu & Zuazua in the Table 1 guidance cell. | SC-14 | minor | `text: §1 Contributions item 3, pp. 2–3 "this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2)"` | 4: based on App. C.1 and Table 7 | EIC · SINGLE-REVIEWER | should_fix | sentence: Contributions item 3, Thm. 4.2(a), Table 1 | claim_scope_unsupported → claim: Contributions item 3 |
| S9 (REV-15) | Reconcile the CIFAR-10 pair counts (eight in Fig. 2(c), twenty in §5.1), or name both sets and how each was selected. | SC-15 | minor (EIC); minor (R2) | `text: §5.1 p. 8 "a positive fraction on twenty CIFAR-10 pairs"` (EIC); `figure: Figure 2(c) and caption, p. 6 — pair count eight, against twenty in §5.1, p. 8` (R2) | 4 (EIC); 4 (R2) | EIC, R2 · CORROBORATED | should_fix | sentence: Fig. 2(c) caption, §5.1 | interpretive_ambiguity_remains → figure: Figure 2(c) |
| S10 (REV-17) | Point §4.2.2 to App. C.5 for the proof sketch, and cite Cor. 4.6 or Prop. 4.5(c) (not Thm. 4.4) for 1.368 wc in the last row of Table 6. | SC-17 | minor | `figure: Figure 4(a), right column labels "Thm 5.1(d)", "Prop 5.5(b)", "Thm 5.3(b)"` (parent anchor) | 5 | R1 · SINGLE-REVIEWER | should_fix | sentence: §4.2.2; Table 6 last row | reader_traceability_reduced → table: Table 6 |
| S11 (REV-18) | State in the Impact Statement that the blend-harm and odd-cycle readings assume the adversary knows which outputs are midpoints, and of which pairs. | SC-18 | minor (R1); minor `[SEVERITY-SOURCE: letter-fallback]` (R3) | `text: Impact Statement, p. 9 "midpoints along an odd cycle of pairs give every record on it to"` (R1) | 3 (R1); 3 `[CONFIDENCE-SOURCE: report-level]` (R3) | R1, R3 · CORROBORATED | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: blend-harm reading |
| S12 (REV-19) | State the exactness (t → 1) and occurrence premises of the harm claim, or move the App. SA.1 argument into this build. | SC-19 | minor | `text: Impact Statement, p. 9 "midpoints along an odd cycle of pairs give every record on it to"` | 3 | R1 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: blend-harm reading |
| S13 (REV-20) | Report binomial standard errors for the triangle "exact" entries, or use one source set for Fig. 1(c) and Table 2, or explain the 1.6-point difference. | SC-20 | minor | `table: Table 2, row triangle: edge midpoints, column exact, value 0.426 at 2wc` | 3 | R1 · SINGLE-REVIEWER | should_fix | sentence: Table 2 triangle rows; Fig. 1(c) caption | reporting_requirement_unmet → table: Table 2 |
| S14 (REV-21) | Optionally add one clause to the abstract stating that no known pipeline composes positive-prior labels across records. Explain the choice in the response. | SC-21 | major (R2 parent); EIC disputing: minor (W6) | `text: §6, p. 8 "These blends need strictly positive priors on labels combined across records"` (R2) | 4 (R2); 4 (EIC) | R2 (EIC disputes) · SPLIT (resolved: Disagreement 4) | consider | sentence: abstract | interpretive_ambiguity_remains → claim: abstract scope statement |
| S15 (REV-22) | Give the one-line argument for the product of experts in the positive-prior regime and say it does not apply under hard conditioning. Rephrase or drop the AND-operator clause. | SC-22 | minor | `text: §2, p. 3 "not its product, whose exact field ends on an atom"` | 4 | R2 · SINGLE-REVIEWER | should_fix | sentence: §2 p. 3 | claim_scope_unsupported → claim: product-of-experts / AND comparison (§2) |
| S16 (REV-23) | Add "floating-point, uncertified" to the Fig. 1(d) and Fig. 2(c) captions. | SC-23 | minor | `figure: Figure 2(c) and caption, p. 6 — pair count eight, against twenty in §5.1, p. 8` (parent anchor) | 4 | R2 · SINGLE-REVIEWER | should_fix | sentence: Fig. 1(d) and Fig. 2(c) captions | interpretive_ambiguity_remains → figure: Figures 1(d), 2(c) |
| S17 (REV-24) | Cite the early empirical-optimum results (Pidstrigach 2022; Yi et al. 2023; Li et al. 2023), Vastola (2025), Wu et al. (2024) and Skreta et al. (2025) in §2, one clause each. | SC-24 | minor | `absence: §2 Related work, p. 3 — expected citations of early empirical-optimum memorisation results, the target-stochasticity generalisation account, GMM guidance theory and product-of-experts correctors; checked §1, §2, Table 3, Table 7, Appendix C.1 and References pp. 9–12` | 4 | R2 · SINGLE-REVIEWER | should_fix | sentence: §2 | reader_traceability_reduced → section: §2 |
| S18 (REV-25) | Add the w = 0 control row and the exact fraction over the same 2048 sources to Table 2, or move the "every guidance strength" and per-seed claims to where the data are. | SC-25 | minor | `table: Table 2, p. 7 — row two atoms, B = 3, column velocity: 0.049 ± 0.088 (2wc), 0.051 ± 0.094 (5wc)` | 3 | R2 · SINGLE-REVIEWER | should_fix | section: §5.2 and Table 2 | evidence_gap_remains → claim: §5.2 learned-field statements |
| S19 (REV-26) | Report the expected number of queries 1/p_i(y), or recovery within n queries (e.g. n = 5000), next to the one-query medians. State N and the pixel scale of h. | SC-26 | minor | `text: p. 9, Impact Statement "returns that image in one query with median probability 0.93 at h = 4 and 0.15 at h = 6"` | 4 | R3 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | interpretive_ambiguity_remains → claim: one-query exposure figures |
| S20 (REV-27) | Rephrase: label noise lowers the exposure of the queried record and raises that of records with nearby labels. | SC-27 | minor | `text: p. 9, Impact Statement "as label noise lowers it by spreading the weights (Theorem A.2)"` | 4 | R3 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: label noise lowers exposure |
| S21 (REV-28) | Define in §5.2 each replication criterion with its threshold and polarity, and add "copy share" (exact and thresholded forms) to the terms in §3. | SC-28 | minor | `absence: §5.2 and §1 "What the answer changes" — expected the thresholds, polarity and the fraction behind "most" for the three replication criteria; checked pp. 1–9, Table 3 (p. 14), Appendices A–E` | 4 | R3 · SINGLE-REVIEWER | should_fix | sentence: §5.2; §3 | interpretive_ambiguity_remains → section: §5.2 |
| S22 (REV-29) | Connect the blend harm to instance-encoding attacks (InstaHide; Carlini et al. 2021) and the informed-adversary model (Balle et al. 2022). | SC-29 | minor | `text: p. 9, Impact Statement "Blends add a harm that verbatim outputs do not"` | 4 | R3 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: blends as a new kind of harm |
| S23 (REV-30) | Replace "averaged away by repeated queries" with the small-ρ clustering condition, and cite the Gaussian-mechanism literature. | SC-30 | minor | `text: p. 9, Impact Statement "which does not by itself hide the source record and is averaged away by repeated queries"` | 4 | R3 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: endpoint noise averaged away |
| S24 (REV-31) | Optionally state, as a hypothesis for trained models, the corollary that the mitigations work because the network does not fit its target. DA M2 reads this passage in the opposite direction (recast it as a statement about the target alone); the difference is shown here, and the choice is the author's. | SC-31 | minor | `text: p. 9, Impact Statement "so such a reduction comes from elsewhere"` | 3 | R3 · SINGLE-REVIEWER | consider | sentence: Impact Statement p. 9 | interpretive_ambiguity_remains → claim: "such a reduction comes from elsewhere" |
| S25 (REV-32) | Note that the latent-diffusion transfer returns training latent codes, whose decoding is a reconstruction. | SC-32 | minor | `text: p. 9, Impact Statement "so such a reduction comes from elsewhere"` (parent anchor) | 3 | R3 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: latent-diffusion transfer (App. C.1) |
| S26 (REV-33) | Say "is not a reliable way to avoid the blend" and name the single positive control. | SC-33 | minor | `text: p. 9, Impact Statement "Fixed-step sampling is not a reliable"` | 3 | R3 · SINGLE-REVIEWER | should_fix | sentence: Impact Statement p. 9 | claim_scope_unsupported → claim: fixed-step sampling as mitigation |
| S27 (REV-34) | Optionally add a two-sentence plain-language statement to §1 of what "only reweight" and "blend" mean for copying. | SC-34 | minor | `text: p. 1, Abstract "only reweight the training examples"` | 3 | R3 · SINGLE-REVIEWER | consider | sentence: §1 | reader_traceability_reduced → section: §1 |

Transported metadata: every row carries the driving finding's own severity, typed anchor and confidence. Where a sub-claim was split from a bundle, the row repeats the parent's anchor and says so. The two R3 rows that come from outside its weakness list carry the fallback tags.

### Source-Traceability Checklist

In immutable roadmap source order (all items). This is not a work order. The author records `will_address`, `wont_address` or `not_on_point` later, in the separate author-adjudication sidecar.

- [ ] R1 (REV-1) — obligation `must_fix`: argue the significance of the blend results for the ICML readership (EIC, R2)
- [ ] S1 (REV-2) — obligation `should_fix`: develop Thm. B.7(c) as the bridge to deployed composition, or extend it (EIC, R2)
- [ ] R2 (REV-3) — obligation `must_fix`: state Thms. 4.1/4.2 and the Lemma C.2 conditions in the main text (EIC)
- [ ] S2 (REV-4) — obligation `should_fix`: define notation and regime terms before first use (EIC)
- [ ] S3 (REV-5) — obligation `should_fix`: reduce stacked scope hedges; keep the three regimes visible (EIC, R3)
- [ ] R3 (REV-6) — obligation `must_fix`: support or re-attribute the interval-certified sink claim (EIC, R1)
- [ ] S4 (REV-7) — obligation `should_fix`: state in §5 the numbers behind the S-pointers (EIC)
- [ ] S5 (REV-8) — obligation `should_fix`: report the replication-criterion fractions in §5.2 (EIC, R3)
- [ ] R4 (REV-9) — obligation `must_fix`: state the limit order and quantify the near-tie mass at the cutoff used (EIC; DA M1 beside)
- [ ] R5 (REV-10) — obligation `must_fix`: correct the completeness statements and Table 4 (EIC, R1)
- [ ] R6 (REV-11) — obligation `must_fix`: regenerate Figure 4(a) with the current numbering (EIC, R1, R3)
- [ ] S6 (REV-12) — obligation `should_fix`: repoint or delete dangling §5 references in the appendices (EIC)
- [ ] S7 (REV-13) — obligation `should_fix`: name the regime in the title or subtitle (EIC, R2)
- [ ] S8 (REV-14) — obligation `should_fix`: recast Contributions item 3 and credit prior work at the point of claim (EIC)
- [ ] S9 (REV-15) — obligation `should_fix`: reconcile the CIFAR-10 pair counts (EIC, R2)
- [ ] R7 (REV-16) — obligation `must_fix`: add the experimental protocol to the conference appendix (R1)
- [ ] S10 (REV-17) — obligation `should_fix`: fix the §4.2.2 pointer and the Table 6 attribution (R1)
- [ ] S11 (REV-18) — obligation `should_fix`: state the pair-identification premise of the blend-harm readings (R1, R3)
- [ ] S12 (REV-19) — obligation `should_fix`: state the exactness and occurrence premises, or include SA.1 (R1)
- [ ] S13 (REV-20) — obligation `should_fix`: give standard errors for the triangle entries, or explain the Fig. 1(c)/Table 2 gap (R1)
- [ ] S14 (REV-21) — obligation `consider`: optional clause in the abstract on the deployment gap (R2; EIC disputes)
- [ ] S15 (REV-22) — obligation `should_fix`: support or rephrase the product-of-experts and AND comparison (R2)
- [ ] S16 (REV-23) — obligation `should_fix`: mark the CIFAR-10 figures as uncertified in their captions (R2)
- [ ] S17 (REV-24) — obligation `should_fix`: add the missing non-overlapping citations (R2)
- [ ] S18 (REV-25) — obligation `should_fix`: make §5.2 checkable against Table 2 (R2)
- [ ] S19 (REV-26) — obligation `should_fix`: report multi-query recovery next to the one-query medians (R3)
- [ ] S20 (REV-27) — obligation `should_fix`: state that label noise moves exposure onto third parties (R3)
- [ ] S21 (REV-28) — obligation `should_fix`: define the replication criteria and "copy share" in the main text (R3)
- [ ] S22 (REV-29) — obligation `should_fix`: connect the blend harm to the instance-encoding literature (R3)
- [ ] S23 (REV-30) — obligation `should_fix`: qualify "averaged away by repeated queries" (R3)
- [ ] S24 (REV-31) — obligation `consider`: optionally state the practical corollary as a hypothesis (R3; DA M2 beside)
- [ ] S25 (REV-32) — obligation `should_fix`: note the latent-code limit of the latent-diffusion transfer (R3)
- [ ] S26 (REV-33) — obligation `should_fix`: narrow the fixed-step-sampling sentence (R3)
- [ ] S27 (REV-34) — obligation `consider`: optionally add a plain-language statement of the copying reading to §1 (R3)

### Dissenting Opinions (carried into the roadmap core)

- SC-5: R3 prefers cutting a regime column of Table 1 to a footnote; the EIC prefers that Table 1 carry the scope. Resolved as the author's choice, with all three regimes kept visible.
- SC-6, SC-8, SC-10: the EIC rates the supplement dependence Major; R1 and R3 rate their strands Minor. Severities are transported unchanged; obligations are set as in Disagreement 2.
- SC-13: the EIC rates the title Minor; R2's parent finding is Major. Resolved as should_fix.
- SC-21: the EIC holds that the abstract is correctly delimited; R2 asks it to state the deployment gap. Resolved as consider.
- Beside the roadmap, not counted: DA M1 (the abstract lacks the limit-order qualifier) differs from the EIC on the abstract. DA M2 reads the "reduction comes from elsewhere" passage in the opposite direction from R3 W6. DA M3 contests the "no deployed pipeline" premise that EIC W1 and R2 W1 accept.

## Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED
- No deadline, duration or work estimate is inferred.

## Response Letter Instructions

Please use the format in `templates/revision_response_template.md` to respond to every item.

**Must include**:
1. A response and revision description for each Required item (R1–R7).
2. A response for each Suggested item (S1–S27): adopted, or the reason for not adopting it.
3. Answers to the reviewers' Questions for Authors (EIC Q1–Q4, R1 Q1–Q4, R2 Q1–Q4, R3 Q1–Q4) and to each seat's Minor Issues list. These are not roadmap items.
4. A response to the Devil's Advocate's MAJOR rows M2 and M3. In particular, say whether Gaussian noise on shared class or text labels falls under Theorems 4.1–4.4 and Corollary 4.6. These carry no roadmap obligation, but REV-1 turns on that premise.
5. Change markup: mark all changes in the revised manuscript with colour or tracked changes.
6. A cross-reference table of new page numbers and paragraphs.

## Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The panel found the mathematics sound and the scope stated with unusual care. The revision should make the significance of the blend results explicit, keep the reweighting half followable within the page limit, and make sure the submission supports every claim it makes about itself. Please note that the revised manuscript will undergo another round of review.

---

# Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: The exact threshold, the sign rule and the spectral test are a credible new core that fits ICML. Their significance for the readership is asserted rather than argued, and the 8-page main text is too compressed and leans on an unreviewed supplement (D5 = warn, D6 = warn).

### Reviewer 1 (Methodology) Summary
- Recommendation: Minor Revision | Confidence: 4
- Key Point: Every proof step checked in Appendices B–E holds, and the recomputed values match to printed precision. The weaknesses are build and reporting issues: completeness claims, the certified-sink dependency, the absent protocol, stale labels, privacy premises and Monte Carlo error (D1 = warn, D3 = warn).

### Reviewer 2 (Domain) Summary
- Recommendation: Minor Revision | Confidence: 4
- Key Point: Definitions, attributions and positioning against the closest work are accurate, and the exact P₀ values reproduce. The blend phenomenon has no known deployed counterpart, and attribution, citation and numerical-consistency gaps remain (D2 = warn).

### Reviewer 3 (Perspective) Summary
- Recommendation: Minor Revision | Confidence: 3
- Key Point: The privacy reading is carefully confined to the regression target. It understates multi-query exposure, misses third-party exposure, leaves the replication criteria undefined in the main text, and does not engage the instance-encoding and DP literatures (D4 = warn).

### Devil's Advocate Summary
- Recommendation: N/A, findings only
- Key Challenge: No unresolved Critical challenge (the CRITICAL table is empty). The strongest counter-argument is that the headline classifies a singular t → 1, fixed-h limit that is fragile toward trained models, toward small bandwidth and toward deployment. MAJOR rows M1 (limit order; recorded on REV-9), M2 (the trained-sampler significance claim is near-tautological) and M3 (the scope premise excluding noised shared labels is not established). D3 = warn.


## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Pidstrigach, J. (2022) "Score-Based Generative Models Detect Manifolds" arXiv:2206.01018 | Found in an index |
| R2 | 2 | Yi, M. et al. (2023) "On the Generalization of Diffusion Model" arXiv:2305.14712 | Found in an index |
| R2 | 3 | Li, P. et al. (2023) "On the Generalization Properties of Diffusion Models" arXiv:2311.01797 | Found in an index |
| R2 | 4 | Vastola, J. J. (2025) "Generalization through variance: how noise shapes inductive biases in diffusion models" arXiv:2504.12532 | Found in an index |
| R2 | 5 | Wu, Y. et al. (2024) "Theoretical Insights for Diffusion Guidance: A Case Study for Gaussian Mixture Models" arXiv:2403.01639 | Found in an index |
| R2 | 6 | Skreta, M. et al. (2025) "Feynman-Kac Correctors in Diffusion: Annealing, Guidance, and Product of Experts" arXiv:2503.02819 | Found in an index |
| R2 | 7 | Liu, K. et al. (2026) "Convergence of Singular Dynamics Driven by Mixed Logarithmic Heat Gradients" arXiv:2605.12231 | Found in an index |
| R2 | 8 | Liu, K. et al. (2025) "A PDE Perspective on Generative Diffusion Models" arXiv:2511.05940 | Found in an index |
| R2 | 9 | Jiang, E. et al. (2026) "Distribution-Guided Classifier-Free Guidance" arXiv:2607.19725 | Found in an index |
| R2 | 10 | Cao, R. et al. (2026) "On the Robustness of Distribution Support under Diffusion Guidance" arXiv:2605.07220 | Found in an index |
| R2 | 11 | Azangulov, I. et al. (2026) "Adaptive Diffusion Guidance via Stochastic Optimal Control" arXiv:2505.19367 | Found in an index |
| R2 | 12 | Wan, Z. et al. (2025) "Elucidating Flow Matching ODE Dynamics with Respect to Data Geometries and Denoisers" arXiv:2412.18730 | Found in an index |
| R2 | 13 | Baptista, R. et al. (2025) "Memorization and Regularization in Generative Diffusion Models" arXiv:2501.15785 | Found in an index |
| R3 | 1 | Carlini, N. et al. (2021) "Is Private Learning Possible with Instance Encoding?" arXiv:2011.05315 | Found in an index |
| R3 | 2 | Huang, Y. et al. (2020) "InstaHide: Instance-hiding Schemes for Private Distributed Learning" arXiv:2010.02772 | Found in an index |
| R3 | 3 | Balle, B. et al. (2022) "Reconstructing Training Data with Informed Adversaries" arXiv:2201.04845 | Found in an index |
| R3 | 4 | Dwork, C. et al. (2014) "The Algorithmic Foundations of Differential Privacy" doi:10.1561/0400000042 | Found in an index |
| R3 | 5 | Barz, B. et al. (2020) "Do We Train on Test Data? Purging CIFAR of Near-Duplicates" arXiv:1902.00423 | Found in an index |
| R3 | 6 | Carlini, N. et al. (2023) "Extracting Training Data from Diffusion Models" arXiv:2301.13188 | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.


## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 30 of 30 findings from 5 reviewers: it marked 4 as contradicted, and 0 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 3 · W8: The main text is hard for adjacent-field readers to enter
  > “Under the former the share of outputs that copy some training record tends to one, and only the endpoint weights, which set how often each record is returned, change.” (Section 1, paragraph 'What the answer changes', p. 2)
- Reviewer 1 · W3: The protocol behind the main-text numerical and learned-network results is absent
  > “within 0.05 of the target at ε = 10−5” (Table 2 caption, p. 7)
- Devil's Advocate · M3: D3
  > “Let d = k = 1 and D = {(−1, −ℓ), (1, ℓ)} with ℓ &gt; 0. Fix h &gt; 0, the query y = 0” (Theorem 4.3, Section 4.2.3)
- Journal-Fit Reviewer · W1: The significance of the blend results for the ICML readership is asserted, not argued
  > “the two-class conjunction gives Pr(X1 = z) &gt; 0 for every w ≥ 0 under a Gaussian source (Theorem B.7(c)), a local result that does not say where the other sources end.” (Section 4.2.5, p. 6)

The judge also marked Journal-Fit Reviewer · W6 as false, but its quote did not pass the check, so they are not shown as contradicted.

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.


## Attachment: Retraction Check (advisory, #1108)

The retraction check did not run: it is opt-in and was not requested.


## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 9254: MLP (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 69 | Not defined | CIFAR | 16 |
| Body | 126 | Not defined | SF | 21 |
| Body | 333 | Not defined | AND | 4 |
| Body | 338 | Not defined | SA | 3 |
| Body | 401 | Not defined | PN | 36 |
| Body | 463 | Not defined | ATOMS | 3 |
| Body | 463 | Not defined | FIELD | 1 |
| Body | 463 | Not defined | KEEP | 2 |
| Body | 463 | Not defined | THE | 4 |
| Body | 501 | Not defined | ANY | 2 |
| Body | 501 | Not defined | FIELDS | 1 |
| Body | 501 | Not defined | TWO | 2 |
| Body | 524 | Not defined | CAN | 1 |
| Body | 524 | Not defined | LEAVE | 1 |
| Body | 594 | Not defined | IN | 1 |
| Body | 613 | Not defined | DL | 2 |
| Body | 618 | Not defined | PL | 70 |
| Body | 1144 | Not defined | AI | 2 |
| Body | 1217 | Not defined | RK4 | 1 |
| Body | 1246 | Not defined | ETH | 1 |
| Body | 1293 | Defined again | ICML | 7 |
| Body | 1299 | Not defined | USENIX | 1 |
| Body | 1301 | Defined again | ICLR | 8 |
| Body | 1313 | Not defined | MCMC | 1 |
| Body | 1313 | Defined again | ICML | 7 |
| Body | 1329 | Not defined | NJ | 1 |
| Body | 1342 | Not defined | CVF | 2 |
| Body | 1342 | Not defined | IEEE | 2 |
| Body | 1352 | Defined again | ICLR | 8 |
| Body | 1354 | Defined again | ICML | 7 |
| Body | 1375 | Defined again | ICLR | 8 |
| Body | 1388 | Defined again | ICLR | 8 |
| Body | 1389 | Not defined | PDE | 1 |
| Body | 1402 | Defined again | ECCV | 2 |
| Body | 1405 | Defined again | ICLR | 8 |
| Body | 1410 | Defined again | ICML | 7 |
| Body | 1423 | Not defined | CADS | 1 |
| Body | 1425 | Defined again | ICLR | 8 |
| Body | 1431 | Defined again | ICLR | 8 |
| Body | 1440 | Defined again | CVPR | 2 |
| Body | 1445 | Not defined | ODE | 11 |
| Body | 1445 | Defined again | ICML | 7 |
| Body | 1767 | Not defined | GPU | 2 |
| Body | 1768 | Not defined | CUDA | 3 |
| Body | 1768 | Not defined | NVIDIA | 1 |
| Body | 1770 | Not defined | CPU | 2 |
| Body | 2294 | Not defined | BV | 1 |
| Body | 2436 | Not defined | DTi | 2 |
| Body | 2895 | Not defined | EhU | 1 |
| Body | 3925 | Not defined | HT | 3 |
| Body | 3925 | Not defined | ZT | 5 |
| Body | 4029 | Not defined | CFM | 1 |
| Body | 4138 | Not defined | FM | 1 |
| Body | 4181 | Not defined | SDE | 1 |
| Body | 4264 | Not defined | DKL | 7 |
| Body | 4558 | Not defined | RLet | 1 |
| Body | 4676 | Not defined | BL | 1 |
| Body | 4876 | Not defined | KL | 2 |
| Body | 4996 | Not defined | CovQ | 1 |
| Body | 5452 | Not defined | XR | 1 |
| Body | 7046 | Not defined | LSODA | 2 |
| Body | 7069 | Not defined | tPL | 1 |
| Body | 7364 | Not defined | DA | 9 |
| Body | 7375 | Not defined | rDA | 1 |
| Body | 7625 | Not defined | CN | 10 |
| Body | 7865 | Not defined | DQ | 1 |
| Body | 7881 | Not defined | kDQ | 2 |
| Body | 7889 | Not defined | CK | 5 |
| Body | 7909 | Not defined | kDEk | 1 |
| Body | 7909 | Not defined | kDRk | 1 |
| Body | 8061 | Not defined | BR0 | 5 |
| Body | 8173 | Not defined | wIL | 1 |
| Body | 8215 | Not defined | IL | 8 |
| Body | 8360 | Not defined | PK | 1 |
| Body | 8366 | Not defined | RK | 1 |
| Body | 8900 | Not defined | CS | 7 |
| Body | 8905 | Not defined | PCS | 1 |
| Body | 8908 | Not defined | CO | 2 |
| Body | 8913 | Not defined | kCO | 1 |
| Body | 8913 | Not defined | kCS | 1 |
| Body | 8918 | Not defined | DF | 7 |
| Body | 8918 | Not defined | NF | 8 |
| Body | 8922 | Not defined | DF2 | 1 |
| Body | 9308 | Not defined | LR | 2 |
