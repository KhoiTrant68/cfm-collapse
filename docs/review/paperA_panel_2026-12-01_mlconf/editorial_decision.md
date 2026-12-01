# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from any candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the target fields to the completed panel's `execution_topology_sha256`, and no such artifact exists for this panel (see Review Panel Provenance).

## Manuscript Information

- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Field**: Theory of generative models (conditional flow matching, memorisation of the exact empirical field)
- **Manuscript ID**: not available
- **Submission Date**: not provided
- **Decision Date**: 2026-12-01
- **Review Round**: new round (Round 1) against a new target, top ML conferences. Earlier rounds against other targets were not inputs to this panel.
- **Mode / contract**: `reviewer_full`, sprint contract `reviewer/reviewer_full/v2`, panel_size 5
- **Criteria binding**: `criteria_binding_unavailable`. The author named ICLR, ICML and NeurIPS as targets; no single venue or call for papers was confirmed. This letter makes no venue-specific CFP claim. All five seats disclosed `criteria_binding_unavailable` in Phase 1 and judged against general top-ML-conference standards (novelty, significance, soundness, clarity, reproducibility), including whether the paper stands at an 8 to 9 page main text.

## Review Panel Provenance (#540/#740)

**Provenance artifact failure (fail-visible).** The typed `review-panel-provenance/1.0` artifact was NOT built. The plugin builder (`scripts/review_panel_provenance.py`) pins contract SHA-256 `e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`, while the installed `reviewer_full` template, copied unchanged to `contract.json`, hashes to `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2`. The builder exited 2. No carrier check could be run, so every axis is rendered `unknown` and no clean block is fabricated.

- **Typed artifact**: none (builder exit 2, contract digest mismatch)
- **Artifact SHA-256**: unknown
- **Panel ID**: unknown
- **Normalized manifest SHA-256**: unknown
- **Execution topology SHA-256**: unknown
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| Journal-Fit Reviewer | eic | unknown | unknown | unknown | unknown | unknown | unknown |
| Reviewer 1 (Methodology) | methodology | unknown | unknown | unknown | unknown | unknown | unknown |
| Reviewer 2 (Domain) | domain | unknown | unknown | unknown | unknown | unknown | unknown |
| Reviewer 3 (Perspective) | perspective | unknown | unknown | unknown | unknown | unknown | unknown |
| Devil's Advocate | da | unknown | unknown | unknown | unknown | unknown | unknown |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | unknown |
| Within-panel invocation-context separation | unknown |
| Blind to peer outputs | unknown |
| Model-family distinct | unknown |
| Provider distinct | unknown |
| Human-reviewer distinct | unknown |

- **Binary independence claim**: Not computed. Persona or role diversity proves at most role separation; the panel is not relabelled as independent.
- **Correlated-error disclosure (family unknown at artifact level)**: Because no replay-valid artifact exists, model-family distinctness cannot be established from the artifact, and correlated errors across seats cannot be ruled out.

**Orchestrator-reported facts (not artifact-backed; stated by the dispatcher, not verified by replay):**

- All five seats ran on model family `claude`, provider `anthropic`, each in a separate subagent context, without seeing peer outputs.
- Within each seat, Phase 1 (contract paraphrase and scoring plan) was written and linted before the manuscript was opened.
- The methodology seat was re-run with a fresh context after its first attempt failed the Phase 2 conformance check on format grounds (`ANCHOR-INVALID`, a half-open interval in an anchor). The failed attempt is archived and was not used in this synthesis.
- **Same-family correlated-error disclosure**: By the dispatcher's report, every seat was produced by the same model family and provider. Agreement among seats is therefore not evidence from independent error processes; shared blind spots, shared priors about the literature, and shared reading errors may appear as consensus. Consensus labels below count role-separated positions, not independent verifications.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript "Which Interventions Keep a Conditional Flow on Its Training Set?" for assessment against the standards of top machine-learning conferences (ICLR, ICML, NeurIPS were named; no single venue was confirmed). Your manuscript was reviewed through five role-separated review seats: a Journal-Fit Reviewer (area-chair profile), a methodology reviewer, a domain reviewer, a cross-disciplinary (privacy and copyright) reviewer, and a Devil's Advocate. Their execution provenance is reported above and is not reduced to a binary independence claim.

### Decision: Major Revision

Under the sprint contract this decision is mechanical. The Journal-Fit Reviewer scored the mandatory venue-fit-and-contribution dimension (D6) `block`, with `block_class: repairable`, on the trigger "its size requires a restructuring before it fits the targeted venue type". That fires F2 (severity 90, action major revision). Every other dimension was scored `warn`. No seat declared a fatal block, so F1 (reject) did not fire. The Devil's Advocate raised no CRITICAL finding.

### Mechanical audit (sprint contract v2, §8)

Role-scoped scoring matrix (assessed eligible seats only; `not_assessed` values from ineligible seats are excluded from numerator and denominator):

| Dim | Name | Priority | Eligible roles | Assessed scores | Verdict |
|---|---|---|---|---|---|
| D1 | methodology_rigor | mandatory | methodology | methodology=warn | warn |
| D2 | domain_accuracy | mandatory | domain | domain=warn | warn |
| D3 | argumentative_coherence | mandatory | da, methodology | da=warn, methodology=warn | warn |
| D4 | cross_disciplinary_relevance | high | perspective | perspective=warn | warn |
| D5 | writing_and_structure | normal | eic | eic=warn | warn |
| D6 | venue_fit_and_contribution | mandatory | eic | eic=block (repairable) | block |

Failure-condition evaluation:

| Condition | Severity | Quantifier | Expression | Evaluation | Fired |
|---|---|---|---|---|---|
| F1 | 95 | any | any mandatory dimension has a fatal block | D6 block is `repairable`; no fatal block on D1, D2, D3, D6 | false |
| F2 | 90 | any | any mandatory dimension scores 'block' | D6: 1 of 1 eligible seat (eic) scores block | true |
| F3 | 70 | majority | two or more mandatory dimensions score 'warn' or worse | D1 (1/1), D2 (1/1), D3 (2/2, n=2 needs both), D6 (1/1) all at warn or worse: 4 mandatory dimensions | true |
| F4 | 60 | any | any high-priority dimension scores 'block' | D4 = warn | false |
| F5 | 40 | any | any dimension scores 'warn' or worse | all six dimensions | true |
| F0 | 10 | all | every dimension scores 'pass' | no dimension passes | false |

Highest-severity fired condition: F2 (90), action major revision.

```
dimension_verdicts: [D1=warn, D2=warn, D3=warn, D4=warn, D5=warn, D6=block]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision
```

### DA CRITICAL adjudication

The Devil's Advocate's CRITICAL table is present and empty (DA phase 2, "#### CRITICAL", header row only). There are no DA CRITICAL IDs to adjudicate, so the adjudication list is empty and no `[DA-CRITICAL-VS-ACCEPT]` marker applies (the decision is not Accept in any case). The DA's seven MAJOR findings (M1 to M7) are recorded below in the Consensus Analysis and mapped to roadmap items; they are visible to the author but carry no veto.

### Reviewer Summary

| Reviewer | Role | Recommendation (as stated in card) | Confidence |
|---|---|---|---|
| Journal-Fit Reviewer (eic) | Area chair, probabilistic methods and generative-model theory | No enum stated; "not in this form, but a conference paper exists inside it"; D5 warn, D6 block (repairable) | Per-finding only (3 to 5) |
| Reviewer 1 (methodology) | Applied mathematician, ODE dynamics and measure transport | No enum stated; D1 warn, D3 warn; "Methodologically the paper stands after that cut" | Per-finding only (3 to 5) |
| Reviewer 2 (domain) | Diffusion/flow-matching generalisation, guidance and composition | Major Revision (seat view); D2 warn | 4 |
| Reviewer 3 (perspective) | Privacy and copyright of generative models | Minor Revision (seat view); D4 warn | 3 |
| Devil's Advocate (da) | Fixed adversarial seat | N/A — findings only; D3 warn | N/A — per-finding only |

Confidence values are self-reported scope disclosures. They were not totalled, averaged or used to weight any finding.

### Consensus Analysis

Consensus is counted per sub-claim over the four non-DA seats (Journal-Fit, Methodology, Domain, Perspective). Silence is not agreement. The full sub-claim inventory is in Part 3.

#### Points of Agreement (Consensus)

**[CONSENSUS-4]**

1. **SC-1: The manuscript must be restructured to stand as an 8 to 9 page conference paper.** Journal-Fit W1 (Major): "a 20-page TMLR main text with a 50-page appendix and two partially separate stories"; Methodology Review Body, "Conference compression", lists what must stay and what can move; Domain "Contribution to the Field" gives a compatible keep/move list; Perspective W7 accepts the cut and constrains what must survive it. All four seats agree that the paper stands after a cut centred on the composition results (Theorems 5.3 to 5.5, Proposition 5.6, Table 3) and that the label-noise / CIFAR variance thread can move out. Journal-Fit adds that keeping full scope and targeting TMLR or JMLR is a legitimate alternative.

**[CONSENSUS-3]**

1. **SC-4: Practical significance currently rests on the exact field alone; the practice and auditing implications need a scoped, concrete form.** Journal-Fit W4 (Major), Perspective W1 (Major), Domain (Theoretical Framework: name the memorisation regime where the exact field is a good proxy). Silent: Methodology (whose related point on limit statements is SC-10). DA M1 and M6 argue the same direction.
2. **SC-5: The label-noise reference and CIFAR variance-slope thread should leave the main text.** Journal-Fit W5 (Minor), Methodology Review Body, Domain Contribution to the Field. Silent: Perspective.
3. **SC-6: Hypotheses and caveats must stay in the main text with the theorems after the cut.** Journal-Fit W6 (Minor: main text leans on appendix objects), Methodology Review Body ("provided the boundary-case caveats of W2 travel with the theorems"), Perspective W7 (Minor). Silent: Domain. The DA's minor "Conference compression" observation makes the same point.

**Corroborated findings (two seats, no conflict)**

- **SC-2: The delta of Contribution 1 over 2026 work is not in the front matter, and Contribution 1 leads although it is largely derivable at fixed strength.** Journal-Fit W2 (Major), Domain W4 (Major). DA M7 concurs.
- **SC-10: Almost-sure, limit-support statements are used for practice and auditing claims without a finite-cutoff, finite-precision or δ-near-copy bound.** Methodology W2 (Major), Perspective W2 (Major). DA M1 concurs.

**Single-seat findings retained on their criterion and anchor**: SC-7, SC-8 (Journal-Fit); SC-9, SC-11, SC-12, SC-13, SC-15, SC-16 (Methodology); SC-17, SC-18, SC-19, SC-20, SC-21, SC-22 (Domain); SC-23, SC-24, SC-25 (Perspective). See Part 3.

**Strengths the seats agree on.** All four non-DA seats and the DA credit the careful separation of exact-field statements from trained-model behaviour (Journal-Fit S4, Domain S3, Perspective S1/S2, DA "Genuine Strengths"). Journal-Fit S2 and Domain S2 both single out the sign rule (Proposition 5.6, Table 3) as the most practitioner-legible result. Domain states the three-field blend result is, to its knowledge, new for the exact empirical field. Methodology found no false theorem statement and calls the solver positive control "unusually careful".

#### Points of Disagreement

**Disagreement 1 — SC-3: How severe is the gap between the positive-prior regime and practical conditioning?**

- **Journal-Fit view (W3, Major)**: the "two fields reweight, three fields blend" headline holds only for identifying labels and strictly positive priors on a common support; under hard conditioning two fields already blend; the paper does not map its regime onto classifier-free guidance with a null token and shared class labels. Anchor: `text: Section 5.1, "Under hard conditioning, an average of two ﬁelds therefore already blends."`
- **Domain view (W5, Minor)**: the same gap exists but is a matter of connecting w_c → 0 as B grows to Equation 12; two sentences after Theorem 5.4 fix it.
- **Perspective view (W4, Minor)**: the prompt vocabulary of Table 3 / Figure 6 invites a text-to-image reading; a caption sentence fixes it.
- **Disagreement type**: Severity disagreement (all three agree the problem exists; remedies are compatible).
- **Editor's Resolution**: must_fix. Each seat's transported severity is preserved on its own row; the editorial obligation is must_fix because the remedy is what Journal-Fit's D6 block (a mandatory dimension) names as part of the significance argument, and DA M2 independently argues the same gap at Major. The Domain and Perspective remedies are adopted as parts of the acceptance criterion.
- **Resolution Rationale**: Evidence first: the anchor is the paper's own sentence that two hard-conditioned fields already blend, and the theorems' own exclusion of mixtures with different supports. The disagreement is about cost, not existence, and the combined remedy is section-level, so there is nothing left unresolved.

**Disagreement 2 — SC-14: Do practical guidance strengths exceed the conjunction threshold?**

- **Methodology view (W6, Minor)**: "so guidance strengths used in practice exceed it" is unsupported; B is not estimated for any deployed conditioner, and the paper's trained networks do not reach the blend. Perspective (Minor Issues) asks for the same exact-field qualifier.
- **Journal-Fit view (S3)**: lists the exponentially small threshold, and the inference that practical strengths exceed it, as a strength that gives the result practical bite.
- **Disagreement type**: Existence disagreement (is the sentence a supported strength or an overreach).
- **Editor's Resolution**: must_fix, at sentence cost: qualify the claim as a statement about the exact field at the B values studied, or estimate B for a real conditioner. Journal-Fit's underlying point, that the threshold is not confined to an exotic corner of the exact field, survives the qualification.
- **Resolution Rationale**: Evidence first: the paper's own Section 7 results (no blend in any standard trained network at any guidance strength) are the evidence Methodology cites; Journal-Fit's strength does not cite contrary evidence and its card discloses that it did not verify the proofs. Expertise: the question of what a sampler does at given strengths is within Methodology's experimental-design remit. DA M5 argues the same at Major. The qualifier does not remove the strength Journal-Fit identified.

No other sub-claim drew a disputed position. No disagreement was left unresolved.

### Decision Rationale

The contract decides this letter, and the seats' narrative views agree with it. Journal-Fit judges the core mathematical contribution "real and ... original on its composition side" but finds the manuscript, in its current form, a journal-length paper: a 20-page main text, a 50-page appendix, two partially separate stories, and the novel composition result first appearing on page 10. Its D6 block is explicitly repairable, so F1 does not fire and Reject is not warranted; F2 fires, and the decision is Major Revision. Accept or Minor Revision would require the D6 block to be absent, and the other five dimensions all sit at `warn`, so even without D6 the contract would fire F3 (four mandatory dimensions at warn or worse) and still land at Major Revision.

The substance of the revision is consistent across seats. All four non-DA seats agree on a cut (SC-1) that leads with Theorems 5.4 and 5.5, Proposition 5.6 and Table 3. Two seats each (Journal-Fit and Domain; Methodology and Perspective) independently ask for an explicit novelty delta over the 2026 convergence work (SC-2) and for a finite-cutoff bound or explicit caveat on every practical claim (SC-10). Domain adds that the blend is a property of the score-sum conjunction rather than of the product-of-experts target (SC-17), which changes how the headline should be worded. None of the seats found a false theorem; Methodology's D1 warn is about reporting and the reach of almost-sure statements, not correctness. Domain's Major Revision and Perspective's Minor Revision seat views differ mainly in how much repositioning they think is needed; the contract does not average them, and the roadmap carries both seats' items with their own severities. The two arbitrated disagreements (SC-3, SC-14) were severity or overreach questions with compatible remedies.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | Manuscript is journal-length; must be restructured to an 8 to 9 page main text led by the composition results (drives the D6 block) | EIC; Methodology, Domain, Perspective corroborate | `text: Appendix organisation, "Table 7 shows where each result is proved and what it uses"` | R1 (SC-1) |
| R2 | Contribution 1's delta over Jiang & Ma / Liu & Zuazua / Azangulov et al. / Cao et al. (2026) is not in the front matter, and Contribution 1 leads | EIC, Domain; DA M7 | `text: Section 2, "Combined with the pathwise convergence of Liu & Zuazua (2026), it gives atomic endpoints for almost every initial point at ﬁxed guidance strength"` | R2 (SC-2) |
| R7 | Practical and auditing claims rest on limit-support, almost-sure statements with no finite-cutoff, finite-precision or δ-near-copy bound | Methodology, Perspective; DA M1 | `text: Section 8, Limitations "we give no bound on that mass uniform in h"` | R7 (SC-10) |

---

## Part 2: Revision Roadmap

Items are in immutable source order (seat order EIC, Methodology, Domain, Perspective, DA; then the seat's finding number). Transport refs `R<n>` / `S<n>` are references, not a work rank. Severity, evidence anchor and confidence are transported from the driving finding; where a seat's corroboration came from its Review Body rather than a tagged weakness, that row carries `[SEVERITY-SOURCE: letter-fallback]`. Seat references in the Source column use role names (EIC, Methodology, Domain, Perspective, DA) to avoid collision with the `R<n>` transport refs.

**Machine-artifact note.** The closed `revision-roadmap/1.0` JSON core is not emitted in this file (the synthesizer's write scope is this letter only). No bound block manifest was supplied, so `proposed_targets[]` block ids cannot be given; the orchestrator should build the JSON core from this table once a manifest exists.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Restructure to an 8 to 9 page main text led by the composition result; condense Thms 5.1/5.3 into one no-blend theorem; move Section 4 / CIFAR variance thread, Example 5.2, Prop D.1, Prop 6.1(b) and Thm 5.5(c),(d) to the appendix (or keep full scope and retarget a journal) | SC-1 | major (EIC W1); Methodology, Domain corroboration [SEVERITY-SOURCE: letter-fallback]; minor (Perspective W7) | `text: Appendix organisation, "Table 7 shows where each result is proved and what it uses"` | 5 — EIC core competence (conference fit, page budgets) | EIC; Methodology, Domain, Perspective | must_fix | section: whole manuscript (main text / appendix split) | editorial_conformance_unmet — target: manuscript |
| R2 | Rewrite Contribution 1 with a one-sentence delta each over Jiang & Ma, Liu & Zuazua, Azangulov et al., Cao et al. (2026); move Cao et al. into Section 2; lead the abstract and contributions with the three-field blend and sign rule | SC-2 | major (EIC W2); major (Domain W4) | `text: Section 2, "Combined with the pathwise convergence of Liu & Zuazua (2026), it gives atomic endpoints for almost every initial point at ﬁxed guidance strength"` | 4 — EIC; 4 — Domain (neither verified the 2026 preprints) | EIC, Domain | must_fix | section: Abstract, Section 1 contributions, Section 2 | claim_scope_unsupported — target: claim (Contribution 1) |
| R3 | State the positive-prior / common-support regime where the headline is made; relate it to hard conditioning (w_c → 0 as B grows; Equation 12) and to shared-label CFG with a null token; caption Table 3 / Figure 6 so "prompt" means a field with positive prior on the atoms and text conditioning is untested | SC-3 | major (EIC W3); minor (Domain W5); minor (Perspective W4) — SPLIT, arbitrated | `text: Section 5.1, "Under hard conditioning, an average of two ﬁelds therefore already blends."` | 4 — EIC; 4 — Domain; 4 — Perspective | EIC, Domain, Perspective | must_fix | section: Abstract, Section 1, after Theorem 5.4, Table 3 caption | claim_scope_unsupported — target: claim (two-vs-three-field headline) |
| R4 | Frame the results as a theory of the regression target (what a perfectly fit sampler does); name the memorisation regime where it applies; give the auditing implication a concrete form (a "for auditors" paragraph with testable steps on a trained sampler), or state explicitly that the results give no deployer-side test | SC-4 | major (EIC W4); major (Perspective W1); Domain corroboration [SEVERITY-SOURCE: letter-fallback] | `text: Abstract, "standard velocity networks miss these blends, and a network reproduces one only"` | 4 — EIC; 4 — Perspective | EIC, Perspective, Domain | must_fix | section: Section 1 "What this means in practice", Section 8 | claim_scope_unsupported — target: section (practice bullets) |
| R5 | For each retained theorem keep its hypothesis-checking remark, the boundary-case caveats, the practice-box first sentence, the learned-network limitations and Table 4 in the main text; cite the appendix only for proofs and protocols | SC-6 | minor (EIC W6); minor (Perspective W7); Methodology corroboration [SEVERITY-SOURCE: letter-fallback] | `text: Section 7, "Table 13 in Appendix E.2"` | 4 — EIC; 3 — Perspective | EIC, Methodology, Perspective | must_fix | section: main text after restructuring | reader_traceability_reduced — target: manuscript |
| R6 | Remove the d = 8 / d = 32 learned-network sentence from the abstract and contributions and keep it as an appendix pilot, or complete the grid with the tie-centred input and report all runs including unfinished ones | SC-9 | major (Methodology W1) | `text: Abstract "in d = 8 and d = 32 none of our"` | 4 — Methodology core expertise | Methodology | must_fix | sentence: Abstract, contributions (or re_analysis: Appendix E.2 runs) | evidence_gap_remains — target: claim (d = 8/32 finding) |
| R7 | Give a finite-ε / finite-cutoff bound on near-blend or δ-near-copy mass (at least two atoms, as a function of h and ε), or measure it numerically in float32/float64 at practical cutoffs; attach the limit-support caveat to each practical claim | SC-10 | major (Methodology W2); major (Perspective W2) | `text: Section 8, Limitations "we give no bound on that mass uniform in h"` | 4 — Methodology; 4 — Perspective | Methodology, Perspective | must_fix | re_analysis: Section 5 / Section 7 (or section: caveats in Section 1) | claim_scope_unsupported — target: section (practice bullets, Broader Impact) |
| R8 | Qualify "so guidance strengths used in practice exceed it" as an exact-field statement at the B values studied, or estimate B for a real conditioner | SC-14 | minor (Methodology W6) — SPLIT, arbitrated; DA M5 major | `text: Section 1, practice bullets "so guidance strengths used in practice exceed it"` | 3 — Methodology (adjacent field) | Methodology, Perspective | must_fix | sentence: Section 1 practice bullets | claim_scope_unsupported — target: claim (practical-strength sentence) |
| R9 | Add a remark that the exact field of the product-of-experts target over positive priors only reweights (by Thm 5.1), so the blend belongs to the score-sum conjunction; reword "only the composition of conditions can return blends" accordingly; link to the Du et al. (2023) non-product result | SC-17 | major (Domain W1) | `text: Section 2, Composition, "These works ask whether composition samples the intended law."` | 4 — Domain core expertise | Domain | must_fix | section: Section 2, Section 5.5, Abstract | claim_scope_unsupported — target: claim (blend attribution) |
| R10 | Engage locality/creativity accounts and closed-form smoothed samplers as competing routes off the training set (Kamb & Ganguli; Niedoba et al.; Scarvelis et al.; Chen; Aithal et al.); add score smoothing to Table 1 or declare it out of scope (the local-score-machine experiment is optional) | SC-18 | major (Domain W2) | `text: Section 2, Memorisation by the empirical optimum, "generalise through inductive biases or training dynamics that keep them away from it"` | 4 — Domain core expertise | Domain | must_fix | section: Section 2, Table 1 | evidence_gap_remains — target: table (Table 1) |
| R11 | Follow the blend-as-leak observation through: for hull-near off-support samples fit the best two-image convex combination and report residual and recovery error of the second image; otherwise move the observation from the practice bullets to future work | SC-23 | major (Perspective W3) | `text: Section 7, label-noise reference in trained networks "so whether these samples leak a training record is not assessed"` | 4 — Perspective core expertise | Perspective | must_fix | re_analysis: Section 7 / Table 9 (or sentence: Section 1) | evidence_gap_remains — target: claim (blend-as-leak) |

### Required Item Details

**R1: Restructure to a conference-length paper**
- **Problem**: Main text to page 20, appendix to page 75, two partially independent stories; the composition result first appears on page 10.
- **Source**: EIC W1 ("A 9-page conference main text cannot hold both"); Methodology Review Body "Conference compression"; Domain "Contribution to the Field"; Perspective W7.
- **Requirement**: Adopt a cut that leads with Theorem 5.4, Theorem 5.5(a),(b), Proposition 5.6 and Table 3, with a condensed no-blend theorem; move the label-noise / CIFAR variance thread to the appendix or a companion paper. Alternatively keep the full scope and target TMLR or JMLR.
- **Acceptance criteria**: The main text fits 8 to 9 pages, states the composition result within the first two pages, and every retained theorem's statement and hypotheses appear in the main text.

**R2: State the novelty delta of Contribution 1 in the front matter**
- **Problem**: Contribution 1 is listed first although, at fixed strength, it follows from Jiang & Ma (2026) with Liu & Zuazua (2026); Azangulov et al. give the stochastic analogue; Cao et al. (2026) appear only in the appendix.
- **Source**: EIC W2; Domain W4; DA M7.
- **Requirement**: Reorder abstract and contributions to lead with the three-field blend and sign rule; restate Contribution 1 as an extension to arbitrary mixing measures and bounded nonnegative BV schedules with one-sentence deltas per prior work; move Cao et al. into Section 2.
- **Acceptance criteria**: The abstract and contribution list name what is new over each of the four 2026 works, and Contribution 1 is no longer presented as the lead result.

**R3: Scope the headline to its regime and map it to practical conditioning**
- **Problem**: The two-vs-three-field headline needs strictly positive priors on a common support; under hard conditioning two fields already blend; shared-label CFG and text prompts are not mapped.
- **Source**: EIC W3; Domain W5; Perspective W4; DA M2.
- **Requirement**: State the regime in the abstract's results sentence and the headline; add the w_c → 0 / Equation 12 connection after Theorem 5.4; add a paragraph or Table 1 row on shared-label class conditioning and how positive priors arise in practice; qualify "prompt" in the Table 3 and Figure 6 captions.
- **Acceptance criteria**: The positivity and common-support hypothesis appears in the abstract and headline, and the text states what is and is not known for hard conditioning and shared-label CFG.

**R4: Give practical significance a scoped, concrete form**
- **Problem**: Trained networks reach neither the blends nor the label-noise reference, so the practice bullets describe a field no deployed model implements, and no auditor procedure is given.
- **Source**: EIC W4; Perspective W1; Domain "Theoretical Framework"; DA M1, M6.
- **Requirement**: Frame the results as a theory of the regression target and name the memorisation regime; add a short "for auditors" paragraph with testable steps (or an explicit statement that no deployer-side test follows).
- **Acceptance criteria**: The main text states what an auditor of a trained sampler should compute, or states that the results provide no such test, and the practice bullets name the regime in which they apply.

**R5: Keep hypotheses and caveats in the main text after the cut**
- **Problem**: Main-text claims rely on appendix tables, algorithms and remarks; a cut to nine pages risks dropping the qualifiers that keep the framing honest.
- **Source**: EIC W6; Methodology Review Body; Perspective W7; DA minor "Conference compression".
- **Requirement**: Retain each theorem's hypothesis-checking remark, the boundary-case caveats, the first sentence of the practice box, the learned-network limitations and Table 4 in the main text.
- **Acceptance criteria**: No main-text claim depends on an appendix object for its hypotheses or caveats; the appendix is cited only for proofs and protocols.

**R6: Withdraw or complete the d = 8 / d = 32 learned-network claim**
- **Problem**: Only 10 of 27 planned runs finished, d = 128 failed, unfinished runs were dropped, four finished runs left the unit ball, and the tie-centred input was not tested; the abstract states the outcome as a finding.
- **Source**: Methodology W1; DA minor (higher-dimensional runs incomplete).
- **Requirement**: Either complete the grid with the tie-centred input and report all runs, or remove the sentence from abstract and contributions and keep it as an appendix pilot.
- **Acceptance criteria**: The abstract makes no d = 8 / d = 32 claim unless every planned run, including unfinished ones, is reported with the tie-centred configuration included.

**R7: Bound or caveat the finite-cutoff gap**
- **Problem**: Theorems give Lebesgue-null exceptional sets and limits as t → 1 with no rate; samplers stop at a positive cutoff in finite precision; privacy and copyright use δ-near-copy criteria.
- **Source**: Methodology W2; Perspective W2; DA M1.
- **Requirement**: Provide a finite-ε bound on near-blend / near-atom mass (at least for two atoms as a function of h and ε), or report it numerically at practical cutoffs in float32 and float64; attach the limit-support caveat to each practical claim.
- **Acceptance criteria**: Each practical claim in the main text either cites a finite-cutoff bound or measurement or carries an explicit statement that it concerns limiting support of the exact field only.

**R8: Qualify the practical-strength sentence**
- **Problem**: "so guidance strengths used in practice exceed it" transfers an exact-field, label-noise B to deployed samplers without an estimate of B.
- **Source**: Methodology W6; Perspective Minor Issues; DA M5; arbitrated against EIC S3.
- **Requirement**: Rephrase as an exact-field statement at the B values studied, or estimate B for a real conditioner.
- **Acceptance criteria**: The sentence is explicitly scoped to the exact field or is supported by a reported B estimate for a named conditioner.

**R9: Attribute the blend to the score-sum conjunction**
- **Problem**: The product-of-experts target over positive priors is itself a single positive-prior field that only reweights, so the blend comes from the score-sum approximation; the abstract and Section 5.5 attribute it to composition in general.
- **Source**: Domain W1.
- **Requirement**: Add a remark or short proposition on the product-of-experts field; reword "only the composition of conditions can return blends" as "only the score-sum conjunction"; add the related-work link to Du et al. (2023).
- **Acceptance criteria**: The manuscript states that an exact product-of-experts field over positive priors only reweights and attributes blends to the score-sum conjunction wherever composition is named as the cause.

**R10: Engage the competing closed-form routes off the training set**
- **Problem**: Locality/equivariance and score-smoothing accounts appear only as passing citations, and Table 1 lists only endpoint noise as a support-moving mechanism.
- **Source**: Domain W2.
- **Requirement**: Add a paragraph contrasting score smoothing, locality and equivariance, and signed composition; add score smoothing to Table 1 or state it is out of scope.
- **Acceptance criteria**: Section 2 (or the discussion) contrasts the three routes, and Table 1 either includes score smoothing or carries an explicit out-of-scope note.

**R11: Develop or demote the blend-as-leak observation**
- **Problem**: The paper argues a midpoint leaks one record to a holder of the other, and Table 9 shows hull-near off-support samples, but leakage is explicitly not assessed.
- **Source**: Perspective W3.
- **Requirement**: Fit best two-image convex combinations to hull-near samples and report residual and recovery error, or move the observation from the practice bullets to future work.
- **Acceptance criteria**: Either a reconstruction analysis of hull-near samples is reported, or the practice bullets no longer present blend leakage as a practical finding.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Move the label-noise endpoint law / W2 floor to a short Fact and the CIFAR variance-slope comparison (Tables 9 to 11) to the appendix or a companion paper | SC-5 | minor (EIC W5); Methodology, Domain corroboration [SEVERITY-SOURCE: letter-fallback] | `text: Section 7, "Networks retrained on three draws of the training set give slopes from 0.32 to 0.43 at h = 4"` | 4 — EIC | EIC, Methodology, Domain | should_fix | section: Section 4, Section 7 | editorial_conformance_unmet — target: section (Sections 4, 7) |
| S2 | State the existence character of the positive result; bring the CIFAR-pair exact-field result into the main text as evidence on genericity | SC-7 | minor (EIC W7); DA M3 major | `text: Section 5.4, "in symmetric conﬁgurations, such as a regular simplex with one conditional prior favouring each vertex"` | 3 — EIC | EIC | should_fix | sentence: contributions list, Section 5.4 | claim_scope_unsupported — target: claim (generality of blends) |
| S3 | Keep one overview figure (Figure 1 (c)–(e)); move Figure 2 to Section 7; shorten the first two introduction paragraphs | SC-8 | minor (EIC W8) | `figure: Figure 1 and Figure 2, panels (a) to (e) and (a) to (d)` | 4 — EIC | EIC | should_fix | section: Section 1, Figures 1–2 | reader_traceability_reduced — target: figure (Figures 1, 2) |
| S4 | Rerun the fixed-step stress test with the stiff solver and proof-based stopping rules, or present it only as an implementation sanity check | SC-11 | minor (Methodology W3) | `text: Appendix E.2 "so a scheme biased towards the atoms would pass the test as well"` | 4 — Methodology | Methodology | should_fix | re_analysis: Table 13 (or sentence: Section 7) | evidence_gap_remains — target: table (Table 13) |
| S5 | Add a capacity and training-budget sweep for the plain velocity network, tune per parametrisation, report sample SDs or bootstrap intervals | SC-12 | minor (Methodology W4) | `text: Appendix E.2 "the lowest held-out CFM loss among"` | 3 — Methodology (adjacent field) | Methodology | should_fix | new_data: Appendix E.2 learned runs | method_reproducibility_unresolved — target: table (Table 4) |
| S6 | Label the near-threshold linear law as a formal asymptotic in Section 7 and the Figure 4 caption | SC-13 | minor (Methodology W5) | `text: Appendix B.6 "We have not bounded the neglected terms, so this is a formal asymptotic law, not a theorem."` | 5 — Methodology | Methodology | should_fix | sentence: Section 7, Figure 4 caption | interpretive_ambiguity_remains — target: figure (Figure 4) |
| S7 | State that occupancy is a finite-cutoff proxy justified by Proposition 6.1, and report the unclassified fraction next to every occupancy in Table 4 | SC-15 | minor (Methodology W7) | `text: Appendix E.2 "leaves 0.16, 0.70 and 0.79 of its sources"` | 4 — Methodology | Methodology | should_fix | section: Section 7, Table 4 | reporting_requirement_unmet — target: table (Table 4) |
| S8 | Make the random CIFAR-10 pairs the primary result; report per-pair fractions with intervals | SC-16 | minor (Methodology W8); DA minor | `text: Appendix E.2 "over the eight pairs selected for their margin"` | 4 — Methodology | Methodology | should_fix | section: Figure 2(d), Appendix E.2 | interpretive_ambiguity_remains — target: figure (Figure 2(d)) |
| S9 | State the coefficient class (constant or time-only) in the practice bullets and the Table 3 caption; name state-dependent and projected guidance as open | SC-19 | minor (Domain W3) | `text: Introduction, "A practitioner who uses label noise, guidance schedules or negative prompts against copying"` | 3 — Domain | Domain | should_fix | sentence: Section 1, Table 3 caption | claim_scope_unsupported — target: table (Table 3) |
| S10 | Add main-text positioning for negative-prompt analyses, high-dimensional CFG theory, compositional operators and compositional generalisation in trained models | SC-20 | minor (Domain W6) | `absence: Section 2 Related work — expected main-text positioning of Cao et al. (2026) and of negative-prompt and compositional-generalisation analyses; checked Section 2, Section 5.5, Section 8, reference list` | 3 — Domain | Domain | should_fix | section: Section 2 | evidence_gap_remains — target: section (Section 2) |
| S11 | Add a sentence on how conjunction blends (at circumcentres) and smoothness interpolants (Aithal et al., 2024) would differ in the location of off-support samples | SC-21 | minor (Domain W7) | `text: Section 2, "who attribute them to the smoothness of learned scores rather than to the exact"` | 3 — Domain (interpretive) | Domain | consider | sentence: Section 7 or discussion | interpretive_ambiguity_remains — target: section (discussion) |
| S12 | Correct the description of Ho et al. (2022): noise is added to the conditioning signal, not labels | SC-22 | minor (Domain W8) | `text: Introduction, "Training can add noise to the labels (Ho et al., 2022)"` | 4 — Domain | Domain | should_fix | sentence: Section 1 | reader_traceability_reduced — target: section (Section 1) |
| S13 | Position Theorem 4.2 as an exact attribution law and the blend result against near-access-freeness, counterfactual memorisation and data attribution | SC-24 | minor (Perspective W5) | `absence: Section 2 Related work, Replication, membership and privacy paragraph — expected engagement with formal copy-protection, counterfactual-memorisation and data-attribution literature; checked Section 2, Section 8, Broader impact statement and the reference list` | 4 — Perspective | Perspective | should_fix | section: Section 2 | evidence_gap_remains — target: section (Section 2) |
| S14 | Add one plain-language sentence to the abstract glossing "hyperbolic profiles", "spectral test" and "intermediate prior log-odds" | SC-25 | minor (Perspective W6) | `text: Abstract "a spectral test classiﬁes such blends in any dimension"` | 3 — Perspective | Perspective | should_fix | sentence: Abstract | reader_traceability_reduced — target: section (Abstract) |
| S15 | Analyse, or at least compute, conjunctions of compatible conditions (conditions sharing a favoured atom) and state when blends cannot occur | — (DA-only) | major (DA M4) | `absence: Sections 5.3 and 5.5 — expected analysis of conjunctions whose conditions favour a common training example; checked Sections 5.3, 5.5, Table 3, Figure 6, Section 8 and Appendix E.2` | 3 — DA (inference about the unanalysed case) | DA | consider | re_analysis: Section 5.5 | claim_scope_unsupported — target: claim (composition boundary) |
| S16 | Add a qualifier such as "exact" to the title | — (DA-only) | minor (DA minor issue) | `text: title "Which Interventions Keep a Conditional Flow"` | 4 — DA | DA | consider | sentence: title | claim_scope_unsupported — target: manuscript |

### Source-Traceability Checklist

Kept in immutable source order. No work order is implied. The author records `will_address`, `wont_address` or `not_on_point` later in the separate author-adjudication checkpoint.

- [ ] R1 — obligation `must_fix`: Restructure to an 8 to 9 page main text led by the composition results (or retarget a journal)
- [ ] R2 — obligation `must_fix`: Put Contribution 1's delta over the 2026 works in the front matter; lead with the three-field result
- [ ] R3 — obligation `must_fix`: State the positive-prior regime in the headline and map it to hard / shared-label / text conditioning
- [ ] R4 — obligation `must_fix`: Frame as theory of the target; give a concrete auditor procedure or say none follows
- [ ] R5 — obligation `must_fix`: Keep hypotheses and caveats in the main text after the cut
- [ ] R6 — obligation `must_fix`: Remove or complete the d = 8 / d = 32 claim
- [ ] R7 — obligation `must_fix`: Finite-cutoff / δ-near-copy bound or measurement, or explicit caveat on each practical claim
- [ ] R8 — obligation `must_fix`: Qualify the practical-guidance-strength sentence
- [ ] R9 — obligation `must_fix`: Product-of-experts remark; attribute blends to the score-sum conjunction
- [ ] R10 — obligation `must_fix`: Engage locality / smoothing routes; Table 1 row or out-of-scope note
- [ ] R11 — obligation `must_fix`: Reconstruction analysis of hull-near samples, or move leakage to future work
- [ ] S1 — obligation `should_fix`: Move label-noise / CIFAR variance thread out of the main text
- [ ] S2 — obligation `should_fix`: State existence character; CIFAR-pair genericity evidence in main text
- [ ] S3 — obligation `should_fix`: One overview figure; shorter opening
- [ ] S4 — obligation `should_fix`: Stress test with stiff solver, or demote to sanity check
- [ ] S5 — obligation `should_fix`: Capacity / budget sweep; per-parametrisation tuning; sample SDs
- [ ] S6 — obligation `should_fix`: Label near-threshold law as formal
- [ ] S7 — obligation `should_fix`: Occupancy as finite-cutoff proxy; unclassified fractions in Table 4
- [ ] S8 — obligation `should_fix`: Random CIFAR pairs primary, with intervals
- [ ] S9 — obligation `should_fix`: State coefficient class; name state-dependent guidance as open
- [ ] S10 — obligation `should_fix`: Add missing guidance / composition literature
- [ ] S11 — obligation `consider`: Distinguish conjunction blends from smoothness interpolants
- [ ] S12 — obligation `should_fix`: Correct Ho et al. (2022) description
- [ ] S13 — obligation `should_fix`: Position against copyright, memorisation and attribution definitions
- [ ] S14 — obligation `should_fix`: Plain-language gloss in the abstract
- [ ] S15 — obligation `consider`: Compatible-condition conjunctions (DA M4)
- [ ] S16 — obligation `consider`: "Exact" qualifier in the title (DA)

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED
- No deadline, duration or work estimate is inferred.

### Response Letter Instructions

Please use the format in `templates/revision_response_template.md` to respond item by item. Include: (1) a response and revision description for each Required Revision R1 to R11; (2) a response for each Suggested Revision S1 to S16 (adopted, or the reason for not adopting); (3) change markup in the revised manuscript; (4) a cross-reference table of new page and section locations. Because the revision changes the main-text / appendix split, the cross-reference table should map every retained theorem, table and figure to its new location.

### Closing

We encourage you to consider the reviewers' comments carefully and submit a substantially revised manuscript. All seats regard the composition result, the conjunction threshold and the sign rule as a genuine contribution; the required work is chiefly restructuring, repositioning against 2026 work, and scoping the practical claims, not repairing the mathematics. The revised manuscript will undergo another round of review. If you prefer to keep the full scope, the Journal-Fit Reviewer notes that TMLR or JMLR is a natural home; that choice would change the target and therefore the venue-fit assessment.

---

## Part 3: Sub-Claim Inventory and Reviewer Report Summary (Appendix)

### Step 1b — Weakness sub-claim inventory

Positions over the four non-DA seats; `not-mentioned` rows are omitted except where they name the silent seat of a CONSENSUS-3. Severity and confidence are transported from each seat's finding.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | Journal-length scope | EIC | raised | W1, `text: Appendix organisation, "Table 7 shows where each result is proved and what it uses"` | major | 5 |
| SC-1 | Conference compression | Methodology | corroborated | Review Body, "Conference compression" | [SEVERITY-SOURCE: letter-fallback] n/a | [CONFIDENCE-SOURCE: report-level] n/a |
| SC-1 | 9-page version | Domain | corroborated | Detailed Comments, "Contribution to the Field" | [SEVERITY-SOURCE: letter-fallback] n/a | [CONFIDENCE-SOURCE: report-level] 4 |
| SC-1 | Conference cut caveats | Perspective | corroborated | W7, `text: Section 1, Organisation "All proofs are in the appendices."` | minor | 3 |
| SC-2 | Delta not in front matter | EIC | raised | W2, Section 2 Liu & Zuazua anchor | major | 4 |
| SC-2 | Contribution 1 derivable | Domain | corroborated | W4, Section 2 Liu & Zuazua anchor | major | 4 |
| SC-3 | Regime excludes practitioner setting | EIC | raised | W3, Section 5.1 hard-conditioning anchor | major | 4 |
| SC-3 | Hard-conditioning limit | Domain | disputed (severity) | W5, Section 5.1 anchor | minor | 4 |
| SC-3 | Prompt vocabulary | Perspective | disputed (severity) | W4, `table: Table 3, recipe rows phrased as positive and negative prompts` | minor | 4 |
| SC-4 | Significance stops at exact field | EIC | raised | W4, Abstract anchor | major | 4 |
| SC-4 | Exact field as proxy only in memorisation regime | Domain | corroborated | Detailed Comments, "Theoretical Framework" | [SEVERITY-SOURCE: letter-fallback] n/a | [CONFIDENCE-SOURCE: report-level] 4 |
| SC-4 | No deployer recipe | Perspective | raised | W1, Section 1 practice anchor | major | 4 |
| SC-4 | — | Methodology | not-mentioned (silent 4th) | — | — | — |
| SC-5 | Label-noise thread dilutes | EIC | raised | W5, Section 7 slopes anchor | minor | 4 |
| SC-5 | Conference compression | Methodology | corroborated | Review Body | [SEVERITY-SOURCE: letter-fallback] n/a | [CONFIDENCE-SOURCE: report-level] n/a |
| SC-5 | 9-page version | Domain | corroborated | Contribution to the Field | [SEVERITY-SOURCE: letter-fallback] n/a | [CONFIDENCE-SOURCE: report-level] 4 |
| SC-5 | — | Perspective | not-mentioned (silent 4th) | — | — | — |
| SC-6 | Main text leans on appendix | EIC | raised | W6, Section 7 Table 13 anchor | minor | 4 |
| SC-6 | Caveats must travel | Methodology | corroborated | Review Body, "Conference compression" | [SEVERITY-SOURCE: letter-fallback] n/a | [CONFIDENCE-SOURCE: report-level] n/a |
| SC-6 | Cut risks dropping caveats | Perspective | raised | W7 | minor | 3 |
| SC-6 | — | Domain | not-mentioned (silent 4th) | — | — | — |
| SC-7 | Symmetric configurations | EIC | raised | W7 | minor | 3 |
| SC-8 | Dense opening figures | EIC | raised | W8 | minor | 4 |
| SC-9 | d = 8/32 runs incomplete | Methodology | raised | W1 | major | 4 |
| SC-10 | Almost-sure vs finite cutoff | Methodology | raised | W2 | major | 4 |
| SC-10 | Limit support vs δ-near-copy | Perspective | raised | W2 | major | 4 |
| SC-11 | Stress test lacks power | Methodology | raised | W3 | minor | 4 |
| SC-12 | One architecture, one seed | Methodology | raised | W4 | minor | 3 |
| SC-13 | Formal law shown as prediction | Methodology | raised | W5 | minor | 5 |
| SC-14 | Practical strengths exceed w_c | Methodology | raised | W6 | minor | 3 |
| SC-14 | Practical strengths exceed w_c | Perspective | corroborated | Minor Issues, first bullet | [SEVERITY-SOURCE: letter-fallback] minor | [CONFIDENCE-SOURCE: report-level] 3 |
| SC-14 | Threshold gives practical bite | EIC | disputed (existence) | S3, `equation: Eq. (15), the threshold w_c = 1/sinh^2 B` | n/a (strength) | n/a |
| SC-15 | Missing blend vs non-convergence | Methodology | raised | W7 | minor | 4 |
| SC-16 | CIFAR pair selection | Methodology | raised | W8 | minor | 4 |
| SC-17 | Product-of-experts contrast | Domain | raised | W1 | major | 4 |
| SC-18 | Locality / smoothing not engaged | Domain | raised | W2 | major | 4 |
| SC-19 | Coefficient class | Domain | raised | W3 | minor | 3 |
| SC-20 | Missing related work | Domain | raised | W6 | minor | 3 |
| SC-21 | Mode interpolation relation | Domain | raised | W7 | minor | 3 |
| SC-22 | Ho et al. described as labels | Domain | raised | W8 | minor | 4 |
| SC-23 | Blend-as-leak not followed through | Perspective | raised | W3 | major | 4 |
| SC-24 | Copy / attribution definitions | Perspective | raised | W5 | minor | 4 |
| SC-25 | Abstract terms opaque | Perspective | raised | W6 | minor | 3 |

Surface-form parity: no sub-claim was down-rated or credited for its phrasing. The SC-14 arbitration turned on the paper's own Section 7 results, not on the wording of either side.

### DA findings (tracked outside consensus counting)

| DA ID | Band | Mapped to | Corroborated by non-DA seat? |
|---|---|---|---|
| (none) | CRITICAL | — | — |
| M1 | MAJOR | R7 (SC-10), R4 (SC-4) | yes — Methodology W2, Perspective W2, EIC W4 |
| M2 | MAJOR | R3 (SC-3) | yes — EIC W3, Domain W5, Perspective W4 |
| M3 | MAJOR | S2 (SC-7) | yes — EIC W7 |
| M4 | MAJOR | S15 | no (DA-only) |
| M5 | MAJOR | R8 (SC-14) | yes — Methodology W6, Perspective Minor Issues |
| M6 | MAJOR | R4 (SC-4), R6 (SC-9) | yes — EIC W4, Methodology W1 |
| M7 | MAJOR | R2 (SC-2) | yes — EIC W2, Domain W4 |

### Journal-Fit Review Report Summary
- Recommendation: no enum stated; D5 warn, D6 block (repairable) | Confidence: per-finding, 3 to 5
- Key Point: The composition result and sign rule are original, but the manuscript is a journal-length paper that needs a cut to nine pages, a front-matter novelty delta, and its regime stated where ML readers will see it.

### Reviewer 1 (Methodology) Summary
- Recommendation: no enum stated; D1 warn, D3 warn | Confidence: per-finding, 3 to 5
- Key Point: No false theorem found and the numerics for attracting ties are careful, but almost-sure statements are used for practice claims without a finite-cutoff bound, and the d = 8/32 learned result in the abstract rests on an incomplete, filtered set of runs.

### Reviewer 2 (Domain) Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: The three-field blend and sign rule are new for the exact field, but the product-of-experts contrast, the locality and smoothing literature, and an honest framing of Contribution 1 as an extension are missing.

### Reviewer 3 (Perspective) Summary
- Recommendation: Minor Revision | Confidence: 3
- Key Point: The privacy and copyright framing is restrained and not misleading, but it gives auditors nothing they can run on a trained model and does not speak the δ-near-copy language of extraction criteria.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key Challenge: No CRITICAL challenge. Strongest counter-argument: the theory concerns an object no Lipschitz network realises (Proposition 6.1(a)), so without a finite-cutoff bridge the practical headline is not earned and the contribution reduces to an elegant two-atom bifurcation plus a local spectral test.

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Hinton, G. E. (2002) "Training products of experts by minimizing contrastive divergence" doi:10.1162/089976602760128018 | Found in an index |
| R2 | 2 | Pavasovic, K. L. (2025) "Understanding Classifier-Free Guidance: High-Dimensional Theory and Non-Linear Generalizations" | Title not matched; no DOI or arXiv ID to check |
| R2 | 3 | Ban, Y. (2024) "Understanding the Impact of Negative Prompts: When and How Do They Take Effect?" | Found in an index |
| R2 | 4 | Koulischer, F. (2025) "Dynamic Negative Guidance of Diffusion Models" | Found in an index |
| R2 | 5 | Lin, S. (2024) "Common Diffusion Noise Schedules and Sample Steps are Flawed" | Found in an index |
| R2 | 6 | Sadat, S. (2025) "Eliminating Oversaturation and Artifacts of High Guidance Scales in Diffusion Models" | Found in an index |
| R2 | 7 | Garipov, T. (2023) "Compositional Sculpting of Iterative Generative Processes" | Found in an index |
| R2 | 8 | Okawa, M. (2023) "Compositional Abilities Emerge Multiplicatively: Exploring Diffusion Models on a Synthetic Task" | Found in an index |
| R2 | 9 | Liang, Q. (2024) "How Diffusion Models Learn to Factorize and Compose" | Found in an index |
| R3 | 1 | Vyas, N. et al. (2023) "On Provable Copyright Protection for Generative Models" arXiv:2302.10870 | Found in an index |
| R3 | 2 | Elkin-Koren, N. et al. (2023) "Can Copyright be Reduced to Privacy?" | Found in an index |
| R3 | 3 | Feldman, V. (2020) "Does Learning Require Memorization? A Short Tale about a Long Tail" arXiv:1906.05271 | Found in an index |
| R3 | 4 | Zhang, C. et al. (2023) "Counterfactual Memorization in Neural Language Models" | Found in an index |
| R3 | 5 | Zheng, X. (2024) "Intriguing Properties of Data Attribution on Diffusion Models" | Found in an index |
| R3 | 6 | Ghalebikesabi, S. (2023) "Differentially Private Diffusion Models Generate Useful Synthetic Images" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 38 of 38 findings from 5 reviewers: it marked 7 as contradicted, and 0 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 1 · W8: CIFAR-10 pair selection inflates the headline blend fraction
  > “On eight selected and twelve random CIFAR-10 pairs (d = 3072), the exact ﬁeld gives the midpoint a positive fraction for every pair at 2wc (Appendix E.2).” (Section 7, Guided label averaging paragraph)
- Journal-Fit Reviewer · W7: The general-dimension positive result rests on symmetric configurations
  > “On eight selected and twelve random CIFAR-10 pairs (d = 3072), the exact ﬁeld gives the midpoint a positive fraction for every pair at 2wc (Appendix E.2).” (Section 7, Guided label averaging paragraph)
- Devil's Advocate · M1: Logic chain (D3)
  > “in d ≤ 2 ours reproduce the basin only with an input centred at a tie known in advance (Sec. 7).” (Section 1, Contributions, item 4)
- Devil's Advocate · M3: Overgeneralisation (D3)
  > “The eﬀect does not rely on symmetry: by Theorem 5.4(c) it persists under perturbation of the priors, the mixture weights and the guidance strength.” (Section 5.3, paragraph after the proof sketch of Theorem 5.4)
- Reviewer 1 · W4: Learned-network conclusions in low dimension come from one architecture with hyperparameters tuned on a single seed
  > “log-uniform 1 − t” (Table 16, a row in the B=2 and B=3 blocks as well as B=1)
- Reviewer 3 · W6: Abstract and key terms are hard for adjacent-field readers
  > “When exactly two examples tie for nearest to the blend, a point equally close to both and closer to them than to any other example” (Section 1, Introduction, first page)
- Journal-Fit Reviewer · W1: The manuscript is a journal paper in scope and needs restructuring to be a conference paper
  > “2. A signed three-ﬁeld combination can blend. The conjunction of compositional generation gives a midpoint positive probability exactly above a threshold wc (Thm. 5.4)” (Section 1, Contributions, item 2 (page 3))

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.


## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 6979: BQ (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Not defined | TMLR | 75 |
| Body | 152 | Not defined | CIFAR | 16 |
| Body | 337 | Not defined | ODE | 9 |
| Body | 364 | Not defined | MCMC | 2 |
| Body | 366 | Not defined | AND | 1 |
| Body | 366 | Not defined | OR | 1 |
| Body | 572 | Not defined | PN | 29 |
| Body | 1067 | Not defined | DL | 3 |
| Body | 1068 | Not defined | PL | 59 |
| Body | 1461 | Not defined | MLP | 1 |
| Body | 1511 | Not defined | RK4 | 9 |
| Body | 1514 | Not defined | ROS2 | 1 |
| Body | 1621 | Not defined | CFM | 6 |
| Body | 1899 | Not defined | ETH | 1 |
| Body | 1933 | Not defined | USENIX | 1 |
| Body | 1935 | Not defined | CVF | 3 |
| Body | 1935 | Not defined | IEEE | 4 |
| Body | 1937 | Defined again | ICLR | 8 |
| Body | 1948 | Defined again | ICML | 10 |
| Body | 1954 | Defined again | ICML | 10 |
| Body | 1964 | Not defined | NJ | 1 |
| Body | 1974 | Defined again | CVPR | 3 |
| Body | 1981 | Defined again | ICLR | 8 |
| Body | 1983 | Defined again | ICML | 10 |
| Body | 2000 | Defined again | ICLR | 8 |
| Body | 2001 | Not defined | PDE | 1 |
| Body | 2010 | Defined again | ICLR | 8 |
| Body | 2018 | Defined again | ICML | 10 |
| Body | 2029 | Not defined | CADS | 1 |
| Body | 2030 | Defined again | ICLR | 8 |
| Body | 2034 | Defined again | ICML | 10 |
| Body | 2042 | Defined again | ICLR | 8 |
| Body | 2054 | Defined again | CVPR | 3 |
| Body | 2060 | Defined again | ICML | 10 |
| Body | 2065 | Defined again | ICLR | 8 |
| Body | 2068 | Defined again | ICML | 10 |
| Body | 2260 | Not defined | DTi | 2 |
| Body | 2545 | Not defined | EhU | 1 |
| Body | 2916 | Not defined | HT | 3 |
| Body | 2916 | Not defined | ZT | 5 |
| Body | 3015 | Not defined | FM | 1 |
| Body | 3043 | Not defined | SDE | 1 |
| Body | 3149 | Not defined | DKL | 7 |
| Body | 3434 | Not defined | BL | 1 |
| Body | 3564 | Not defined | KL | 2 |
| Body | 3635 | Not defined | CovQ | 1 |
| Body | 3888 | Not defined | XR | 1 |
| Body | 4212 | Not defined | XZ | 1 |
| Body | 4866 | Not defined | tPL | 1 |
| Body | 5040 | Not defined | DA | 5 |
| Body | 5050 | Not defined | rDA | 1 |
| Body | 5338 | Not defined | DQ | 2 |
| Body | 5424 | Not defined | BR0 | 5 |
| Body | 5533 | Not defined | IL | 5 |
| Body | 5615 | Not defined | PK | 1 |
| Body | 5619 | Not defined | RK | 1 |
| Body | 5739 | Not defined | BP | 1 |
| Body | 5819 | Not defined | LR | 1 |
| Body | 5848 | Not defined | LR0 | 1 |
| Body | 6094 | Not defined | SiLU | 1 |
| Body | 6102 | Not defined | DDPM | 1 |
| Body | 6595 | Not defined | PrN | 1 |
| Body | 6666 | Not defined | LF | 1 |
| Body | 6668 | Not defined | PLF | 1 |
