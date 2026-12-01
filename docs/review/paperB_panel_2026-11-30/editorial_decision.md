# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from any candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the target fields to the completed panel's `execution_topology_sha256`. Every seat card is also `NOT_CALIBRATED`.

## Manuscript Information

- **Title**: Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images
- **Manuscript ID**: paper B (anonymous submission; built in TMLR style)
- **Decision Date**: 2026-11-30
- **Review Round**: Round 1
- **Contract**: `reviewer/reviewer_full/v2` (panel_size 5; roles eic, methodology, domain, perspective, da)

## Criteria Binding

`criteria_binding_unavailable`. There is no author-confirmed venue target for this panel. The authors intend NeurIPS 2027, but no venue criteria were bound, so this letter makes **no venue-fit claim**. The D6 (venue_fit_and_contribution) judgement is a field-general maturity and originality judgement only, as the Journal-Fit Reviewer card itself states. All five seat cards disclose the same unbound state.

## Review Panel Provenance (#540/#740)

- **Typed artifact**: NOT BUILT. The `review-panel-provenance/1.0` artifact could not be produced: the plugin's provenance builder rejected the installed `reviewer_full` contract template because its raw-byte digest differs from the pinned value. This is an infrastructure fault, not a reviewer or manuscript issue. **Provenance artifact failure is flagged; no clean block is fabricated.**
- **Artifact SHA-256**: unknown (no artifact)
- **Panel ID**: unknown (no artifact)
- **Normalized manifest SHA-256**: unknown (no artifact)
- **Execution topology SHA-256**: unknown (no artifact)
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

Machine state (closed invalid/unknown state, because the carrier check cannot run without the artifact):

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | unknown |
| Within-panel invocation-context separation | unknown |
| Blind to peer outputs | unknown |
| Model-family distinct | unknown |
| Provider distinct | unknown |
| Human-reviewer distinct | unknown |

Orchestrator-reported execution facts. These are not artifact-backed and do not change the `unknown` machine axes above.
- All five seats ran on one model family (`claude`, provider `anthropic`), each in a separate subagent context, with no visibility of peer outputs.
- Within each seat, Phase 1 and Phase 2 ran in one agent context. Phase 1 (contract paraphrase and scoring plan) was written and linted before the manuscript was opened.
- Two methodology-seat dispatches failed Phase 2 grammar (one missing an Evidence Anchor; one with unbalanced brackets in an anchor) and were discarded. A third methodology seat with a new context replaced them. The methodology card synthesized here is that third card. The discarded attempts were not read for this synthesis and contribute nothing to it.
- **Binary independence claim**: not computed. Role separation is not evidence of independent error processes.
- **Correlated-error disclosure**: All five review seats were run on the same model family (claude, provider anthropic). Seats that share a model family can share blind spots and failure modes, so agreement between seats is weaker evidence than agreement between independent reviewers would be, and an error common to the family may go unflagged by every seat. Family-unknown disclosure (required because the artifact is missing): the model-family axis could not be verified from a typed artifact, so no cross-family assurance of any kind is given.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting "Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images". Five role-separated review seats reviewed it: a Journal-Fit Reviewer, a methodology reviewer, a domain reviewer, a practitioner-perspective reviewer and a Devil's Advocate. Their execution provenance is reported above. It is not reduced to a binary independence claim.

### Decision: Major Revision

The sprint contract determines this decision mechanically (audit lines below). The deciding condition is F2: a mandatory dimension, D3 (argumentative coherence), is scored `block`, repairable rather than fatal. F3 also fires, because four mandatory dimensions (D1, D2, D3, D6) score `warn` or worse under the majority quantifier. F5 fires as well. No fatal block was declared, so F1 (reject) does not fire.

### Mechanical Audit (sprint contract v2, three-step protocol)

Step 1, the role-scoped scoring matrix. It counts only eligible seats. Ineligible `not_assessed` entries are excluded from both numerator and denominator, and there were no eligible abstentions.

| Dim | Name | Priority | Eligible seats | Assessed scores | Verdict (worst) |
|---|---|---|---|---|---|
| D1 | methodology_rigor | mandatory | methodology | methodology=warn | warn |
| D2 | domain_accuracy | mandatory | domain | domain=warn | warn |
| D3 | argumentative_coherence | mandatory | da, methodology | da=block (repairable), methodology=warn | block |
| D4 | cross_disciplinary_relevance | high | perspective | perspective=warn | warn |
| D5 | writing_and_structure | normal | eic | eic=warn | warn |
| D6 | venue_fit_and_contribution | mandatory | eic | eic=warn | warn |

Step 2, failure conditions:
- F1 (any mandatory dimension has a fatal block, quantifier any): no seat declared `block_class: fatal`. Not fired.
- F2 (any mandatory dimension scores 'block', quantifier any): D3 has a block from the DA seat. **Fired.**
- F3 (two or more mandatory dimensions score 'warn' or worse, quantifier majority): D1 (n=1, owner seat warn), D2 (n=1, warn) and D6 (n=1, warn) qualify. D3 (n=2, so majority means both seats) also qualifies, since both seats score warn or worse. That is 4 qualifying dimensions, which is at least 2. **Fired.**
- F4 (any high-priority dimension scores 'block', quantifier any): D4 is warn. Not fired.
- F5 (any dimension scores 'warn' or worse, quantifier any): **Fired.**
- F0 (every dimension scores 'pass', quantifier all): Not fired.

Step 3, precedence: the fired conditions are F2 (severity 90), F3 (70) and F5 (40). The highest severity is F2, whose action is major revision.

```
dimension_verdicts: [D1=warn, D2=warn, D3=block, D4=warn, D5=warn, D6=warn]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: [C1=VALIDATED]
editorial_decision=major_revision
```

The decision is not Accept, so no DA-CRITICAL-versus-Accept marker applies.

### DA-CRITICAL Adjudication (Checkpoint Rule 4)

**C1 (DA, D3, severity critical, confidence 4): data-conclusion mismatch on the headline thesis. Verdict: VALIDATED (repairable, not fatal).**

- **The DA's argument**: The abstract and conclusion say, per trajectory, that whether a sample reaches its image is decided later than which image is chosen. The DA argues that the paper's own data show the reverse on the one swapped model where copying varies by sample. On the 500-image model, all 19 non-copies land when handed the exact state, even at s = 5, so their failure to land is set early. The outcome can be read at sigma about 1 (AUC 0.988), and rho separates the groups already at sigma = 1.92 (AUC 0.999). The window swap (0.1, 0.5] leaves 21% of samples off-atom against 0.2% for (0.1, inf), so the network's field above 0.5 changes landing. The DA concludes that the evidence licenses a model-level claim, not the per-trajectory timing.
- **Evidence check against the manuscript**: I checked every quoted anchor and number against `manuscript.txt`:
  - The Abstract says "Whether the trajectory reaches that image is decided later."
  - Appendix D (exact-to-net on the memorising model) says the 19 off-atom samples "all land under exact→net at every swap level, even s = 5 … so their failure to land is set by the state the network reaches above σ = 5."
  - The Conclusion says "Which samples will copy can already be read at σ ≈ 1 … (AUC 0.988 on the 2000-image model)."
  - Table 3 gives an AUC of ϱ of 0.999 for the subset model at σ = 1.92.
  - Appendix D reports that (0.1, 0.5] leaves 21% of samples off-atom, against 0.2% for the full exact window.

  One imprecision does not change the verdict. The 500-image model is the only *swapped* model with per-sample variation, because the 1000-image model lands none of its own samples. The balanced 2000-image model also varies per sample but was not swapped, which is the DA's own M4 point. The 0.988 AUC comes from the 2000-image model, and the DA's row does not attribute it elsewhere.
- **Corroboration by other seats**, each reached without seeing the DA card:
  - Methodology W6 independently finds that "the causal attribution of landing to the late field conflicts with the window result" (anchor: Section 5.4 "are what tie landing to the late ﬁeld causally").
  - Perspective W1 independently reads the same Appendix D fact: the memorising model's non-copies "avoid landing only because of the state the network reaches above a noise level of 5".
  - Methodology W3 corroborates that the post-refutation conclusion "landing depends on the handed state" was drawn post hoc.
  - The Journal-Fit Reviewer card does not address C1 directly. Its W1 and W7 independently find that the title and abstract frame a different kind of result than the body delivers.
- **Assessment**: Neither the Journal-Fit Reviewer nor any other seat disputes C1. The panel produced no Journal-Fit assessment of C1 itself, so the synthesizer adjudicated it against the manuscript. The quoted evidence exists as quoted and supports the DA's reading. For the one swapped model with per-sample variation, the manuscript's own appendix places the determinant of landing above σ = 5, not late. The per-trajectory claim "decided later" is therefore not licensed as stated. The model-level contrast survives: a memorising network's late field lands from any handed state, and the public network's late field mostly does not. This matches the DA's own `block_class: repairable`.
- **Required author response**: Restate the headline thesis at model level, and separate "decided" from "carried out" in the title, abstract, contributions and conclusion. Also reconcile the Section 5.4 causal sentence with the window-swap result (roadmap R12 and R16).

### Consensus Analysis

Consensus is computed per sub-claim over the four non-DA scoring seats (EIC, R1 methodology, R2 domain, R3 perspective). Silence is not agreement.

#### Points of Agreement (Consensus)

- **[CONSENSUS-4]**: none. No sub-claim was raised or corroborated by all four non-DA seats.
- **[CONSENSUS-3]**: none. No sub-claim reached three seats.

The strongest agreement is at the **corroborated (2/4)** level, with no conflict:
- SC-1, theorem-data contact (EIC W1 + R1 W2; DA M2 also corroborates).
- SC-3, delta over the two-stage literature (EIC W2 + R2 W2).
- SC-5, no forward prediction (EIC W4 + R1 W3).
- SC-6, title generality (EIC W5 + R3 W3).
- SC-11, the Prop. B.2 last-step hypothesis (EIC W9 + R1 W9).
- SC-15, threshold sensitivity of landing (R1 W4 + R2 W1).
- SC-16, comparator and training-recipe confound (R1 W5 + R3 W2; DA M4 also corroborates).

All other sub-claims are single-seat findings. Each was retained and judged against its named criterion and its anchored evidence.

#### Points of Disagreement

**Disagreement 1 (SC-7): severity of the thin swap replication (one latent seed, one training run per model, 2000-image model left out of the swaps)**
- **R1 (methodology) view**: Major (W5). The memorising versus non-memorising contrast compares two or three single runs whose between-run variance is unknown. Table 1 has no intervals, and the clock intervals resample samples only.
- **EIC view**: Major (W5). This is part of the generality concern. EIC asks at least for the reverse swap on the 2000-image model (planned item iii).
- **R3 (perspective) view**: Minor (W6). The narrow sampling setting and the missing 2000-image swaps mainly limit how far the crossover levels transfer to deployment settings.
- **Disagreement type**: severity disagreement. All three agree the problem exists.
- **Editor's Resolution**: Major, as a must-fix item (R7).
- **Resolution Rationale**: This is a methodology question, so expertise first: it defers to R1, whose concern (between-run variance of the central model contrast) is about inference validity. R3's Minor rating is about transfer to deployment samplers, a different consequence that this resolution does not contradict. The evidence agrees: Section 6 says "The swaps use one latent seed and 500 samples per model", and the 2000-image model is excluded. R3's distinct sub-claim about stochastic, few-step and guided samplers stays separate as SC-30 (consider).

**Non-conflict noted.** EIC reports that the abstract's numbers match the body (88% against Table 1 =L of 0.896 and 0.880). R1 W1 argues that the same 88% is a point estimate that depends on the floor model, the level convention and a near-tie metric. These two positions are compatible: one checks numerical transcription, the other checks interpretation. They are not recorded as a dispute.

**Surface-form parity.** No sub-claim was down-rated or credited for its phrasing. R2 W3 (companion overlap, confidence 3, companion text unavailable) and R3 W2 (public checkpoint recipe not verified against its release notes) carry self-declared scope limits. These were recorded as scope disclosures. They were not used as weights.

### Decision Rationale

The contract's mechanical engine fixes the decision at major revision through F2. That rests on the DA's repairable D3 block, which I validated above against the manuscript. The decision does not rest on the DA alone. Every scoring seat's eligible dimension is at warn, and the warns reach four mandatory dimensions (F3).
- Methodology (D1/D3) finds that the headline 88% figure, the landing clocks and the model contrast rest on one undertrained floor model, one latent seed, single training runs and an unstressed 1/3 threshold. It also finds that the theorem's finite-schedule hypothesis holds for landers and non-landers alike (R1 W1, W2, W4, W5).
- Domain (D2) finds that the closest hybrid-sampler interventions place the copy transition much earlier, and that the paper presents them as agreement (R2 W1). It also finds the two-stage headline only partly new (R2 W2) and the companion overlap unexplained (R2 W3).
- Journal-Fit (D5/D6) finds that the paper has not decided whether its contribution is the theorem or the measurement (EIC W1). It finds the delta over Biroli, Liu, Bertrand and Dodson asserted rather than argued, and finds the training-time account of Bonnaire et al. not separated (EIC W2, W3).
- Perspective (D4) finds that the Conclusion's mitigation reading goes beyond what the swaps show (R3 W1).

Reject is not chosen. No seat declared a fatal block, and the DA itself classes C1 as repairable by restating the thesis at model level. Several seats also identify a genuine and distinct contribution: a trained network commits to an exact-field basin and still does not land ("collapse without landing"; EIC S4, R2 S1, R2 W2). They also credit an unusually candid treatment of by-construction results (EIC S3, R1 S1, DA). Minor revision is not available: the required changes include re-analysis (thresholds, intervals, metric variants), at least one new swap set (planned item iii), and reframing of the central claim. This decision makes no claim about any venue.

### Blocking Issues (0–3, immutable source order)

Selection rule, stated so that it is not a ranking: the DA-CRITICAL item behind the only block-level verdict (D3), plus the first two must-fix items in source order that are corroborated by two seats on mandatory dimensions.

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | Theorem 4.1's hypotheses do not bite on the measured trained models; "consistent with the theorem" cannot fail as tested | EIC (W1), R1 (W2); DA M2 | text: Section 5.4 "consistent with, but does not verify" | REV-1 |
| R3 | Delta over the two-stage and hybrid-sampler literature asserted, not argued | EIC (W2), R2 (W2) | text: Section 2, Hybrid samplers "To our knowledge, the direction with the network" | REV-3 |
| R16 | Per-trajectory "decided later" thesis contradicted by the paper's own Appendix D on the memorising model | DA (C1); corroborated by R1 W6, R3 W1 | text: Abstract "Whether the trajectory reaches that image is decided later." ; App. D "their failure to land is set by the state the network reaches above σ = 5." | REV-30 |

---

## Part 2: Revision Roadmap

### Step 1a: Reviewer Summary Matrix

| Dimension | Journal-Fit Reviewer (EIC) | R1 (Methodology) | R2 (Domain) | R3 (Perspective) |
|---|---|---|---|---|
| Scored dimensions | D5 warn, D6 warn | D1 warn, D3 warn | D2 warn | D4 warn |
| Overall recommendation | Major revision (preliminary signal, not a decision) | Not stated (sprint v2 cards carry dimension scores only) | Not stated | Not stated |
| Confidence / scope disclosure | Per-finding 3–4; did not check proofs | Per-finding 3–5; privacy literature out of scope | Per-finding 3–4; did not check proofs; companion text unavailable | Per-finding 3–4; did not check proofs |
| Key strengths | S1 detection claim calibrated; S2 bidirectional swap; S3 disclosed bookkeeping; S4 image fixed but not reached; S5 reproducibility | S1 swap with by-construction caveats; S2 predictive anchor; S3 Heun step robustness; S4 interval reporting; S5 sharpness (Thm 4.1d) | S1 collapse-not-speciation mapping; S2 restored qualifiers; S3 honest detection scope; S4 standard copy criterion | S1 refusal to claim a detector; S2 reusable intervention; S3 accessible framing |
| Key weaknesses | W1–W9 (→ Step 1b) | W1–W9 (→ Step 1b) | W1–W7 (→ Step 1b) | W1–W6 (→ Step 1b) |
| # of questions | 4 | 4 | 3 | 4 |
| # of minor issues | 4 (W6–W9) | 3 (W7–W9) | 4 (W4–W7) | 3 (W4–W6) |

### Step 1b: Weakness Sub-Claim Inventory

Severity and confidence are transported from each seat's per-finding tags, never re-derived.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | EIC W1 theorem vs measurement | EIC | raised | text: Section 5.4 "consistent with, but does not verify" | major | 4 |
| SC-1 | R1 W2 hypothesis holds for non-landers | R1 | corroborated | text: Section 5.4 "keep ϱt < 1 at every level from σ = 0.585 to 0.002" | major | 5 |
| SC-2 | EIC W1 choose theorem or measurement framing | EIC | raised | text: Section 5.4 "consistent with, but does not verify" | major | 4 |
| SC-3 | EIC W2 delta asserted | EIC | raised | text: Section 2, Hybrid samplers "To our knowledge, the direction with the network" | major | 4 |
| SC-3 | R2 W2 partly a renaming | R2 | corroborated | text: §1 Contributions "The image is chosen early (Section 5.3)." ... "Landing is decided late" | major | 4 |
| SC-4 | EIC W3 training-time / inductive-bias accounts not engaged | EIC | raised | text: Section 2, Two times "on a time scale that grows with the training set" | major | 4 |
| SC-5 | EIC W4 no predictive payoff | EIC | raised | text: Section 5.4, Not a better detector "We read Theorem 4.1 as the mechanism of landing," | major | 4 |
| SC-5 | R1 W3 no registered forward prediction on headline quantities | R1 | corroborated | text: Section 5.3 "Two predictions were written down before the run, and the only one that did not restate earlier runs" | major | 4 |
| SC-6 | EIC W5 title generality | EIC | raised | text: Section 6, Scope of the experiments "The EDM experiments use one dataset, three fully trained subset models" | major | 4 |
| SC-6 | R3 W3 transfer to text-conditioned/latent | R3 | corroborated | absence: §6 Limitations and planned experiments and §7 Conclusion — expected a discussion of how the two-decision picture and the exact-field probe transfer to text-conditioned latent diffusion models with near-unique captions; checked Abstract, §1, §2, §6 including planned items (vii) and (viii), §7, Broader impact statement | major | 4 |
| SC-7 | EIC W5 one latent seed, reverse swap on 2000-image model | EIC | raised | text: Section 6, Scope of the experiments "The EDM experiments use one dataset, three fully trained subset models" | major | 4 |
| SC-7 | R1 W5 single runs, one seed, no between-run intervals | R1 | corroborated | text: Section 6 "The swaps use one latent seed and 500 samples per model." | major | 4 |
| SC-7 | R3 W6 2000-image model left out, one seed | R3 | disputed (severity) | text: §6 Scope of the experiments "They leave out the 2000-image model, on which half of" | minor | 4 |
| SC-8 | EIC W6 planned-experiments list | EIC | raised | text: Section 6, Planned experiments "none is reported here, and no claim of this paper depends on them." | minor | 4 |
| SC-9 | EIC W7 title/abstract frame a different kind of result | EIC | raised | text: Abstract "Our main result is a relative condition." | minor | 4 |
| SC-10 | EIC W8 length and appendix reliance | EIC | raised | text: Section 5.2, Measurement protocol "as in the proof of Proposition B.1" | minor | 4 |
| SC-11 | EIC W9 unverified proof step | EIC | raised | text: Use of large language models "which so far has been checked only by model-based audits" | minor | 3 |
| SC-11 | R1 W9 unverified proof step | R1 | corroborated | text: LLM statement "which so far has been checked only by model-based audits" | minor | 3 |
| SC-12 | R1 W1 88% figure: floor model, level, near-tie metric | R1 | raised | text: Abstract "the exact denoiser ends on the image nearest to the network’s own sample for at least 88% of samples" | major | 5 |
| SC-14 | R1 W3 predictions weakly falsifiable, post hoc absorption | R1 | raised | text: Section 5.3 "Two predictions were written down before the run, and the only one that did not restate earlier runs" | major | 4 |
| SC-15 | R1 W4 1/3 threshold not stress-tested on landing | R1 | raised | table: Table 2, bottom row half land from s, public model 0.51 with bootstrap interval 0.47 to 0.54 | major | 5 |
| SC-15 | R2 W1 recompute landing under another criterion for like-for-like comparison | R2 | corroborated | text: §2 Hybrid samplers "of samples in either direction, close" ... "the image determined" | major | 4 |
| SC-16 | R1 W5 undertrained comparator confound | R1 | raised | text: Section 6 "The swaps use one latent seed and 500 samples per model." | major | 4 |
| SC-16 | R3 W2 training-recipe confound | R3 | corroborated | text: §5.2 Landing in EDM image models "with the same architecture trained here for 10 Mimg without augmentation on class-balanced subsets" | major | 3 |
| SC-17 | R1 W6 causal attribution vs window result | R1 | raised | text: Section 5.4 "are what tie landing to the late ﬁeld causally" | major | 4 |
| SC-18 | R1 W7 AUCs without intervals; mechanical late AUCs | R1 | raised | table: Table 3, AUC of ϱ rows for the subset and 2000-image models | minor | 4 |
| SC-19 | R1 W8 hand-over distance not recorded | R1 | raised | text: Appendix D "the hand-over distance was not recorded" | minor | 4 |
| SC-20 | R2 W1 hybrid-sampler landing times conflict, presented as agreement | R2 | raised | text: §2 Hybrid samplers "of samples in either direction, close" ... "the image determined" | major | 4 |
| SC-21 | R2 W3 companion relation and overlap | R2 | raised | text: §2 "here the exact" ... "is only the reference" | major | 3 |
| SC-22 | R2 W4 Bonnaire et al. beyond hypotheses | R2 | raised | text: §2 Two times "with our late collapse (Section 5.1)" | minor | 4 |
| SC-23 | R2 W5 Biroli et al. asymptotic regime; attribution check | R2 | raised | text: §2 Two times "For the exact empirical score, Biroli et al. (2024) derive a speciation time" | minor | 3 |
| SC-24 | R2 W6 missing "when is it decided" literature | R2 | raised | absence: §2 Related work and References — expected forward-backward noise-and-regenerate experiments and later critical-window and step-attribution works; checked §1, §2, §5.3, §7, Appendix D and the reference list | minor | 3 |
| SC-25 | R2 W7 "headed for" means exact-field basin | R2 | raised | text: §5.3 "So =L does not mean that the network" | minor | 4 |
| SC-26 | R3 W1 mitigation reading overreaches | R3 | raised | text: §7 Conclusion, Implications paragraph "memorisation can therefore act at two stages" | major | 4 |
| SC-27 | R3 W3 scoping paragraph on transfer points (a)–(c) | R3 | raised | absence: §6 Limitations and planned experiments and §7 Conclusion — expected a discussion of how the two-decision picture and the exact-field probe transfer to text-conditioned latent diffusion models with near-unique captions; checked Abstract, §1, §2, §6 including planned items (vii) and (viii), §7, Broader impact statement | major | 4 |
| SC-28 | R3 W4 copy criterion not the one tooling uses | R3 | raised | text: §5.2 Measurement protocol, On-/off-atom bullet "class is less than 1/3 of that to the second nearest" | minor | 4 |
| SC-29 | R3 W5 baseline as mid-trajectory filter | R3 | raised | text: Broader impact statement "training set and so suits audits rather than deployment" | minor | 4 |
| SC-30 | R3 W6 stochastic, few-step, guided samplers | R3 | raised | text: §6 Scope of the experiments "They leave out the 2000-image model, on which half of" | minor | 4 |

The id SC-13 is not assigned: it was reserved during decomposition and then merged into SC-1, and the remaining ids were kept stable. The DA's findings are tracked separately and do not enter the consensus counts. C1 is adjudicated above. M2 corroborates SC-1. M3 bears on SC-15 and SC-19. M4 corroborates SC-16. M5 corroborates SC-25. M1 has no scoring-seat counterpart and becomes its own roadmap item (S15).

### Roadmap Core (immutable source order: seat EIC, R1, R2, R3, DA, then finding number of the first raising finding)

No block manifest was bound to this panel, so `proposed_targets[]` block IDs are not emitted. Locators are manuscript section, table and figure references only, and a proposal is not write authority. The closed machine artifact `revision-roadmap/1.0` was not serialized in this run. The fields below carry its content for the later `scripts/revision_roadmap.py` build. Author triage is collected later in the separate explicit-author sidecar.

| REV | Sub-Claim(s) | Obligation class | Transport ref |
|---|---|---|---|
| REV-1 | SC-1 | must_fix | R1 |
| REV-2 | SC-2 | must_fix | R2 |
| REV-3 | SC-3 | must_fix | R3 |
| REV-4 | SC-4 | must_fix | R4 |
| REV-5 | SC-5 | must_fix | R5 |
| REV-6 | SC-6 | must_fix | R6 |
| REV-7 | SC-7 | must_fix | R7 |
| REV-8 | SC-8 | consider | S1 |
| REV-9 | SC-9 | should_fix | S2 |
| REV-10 | SC-10 | should_fix | S3 |
| REV-11 | SC-11 | should_fix | S4 |
| REV-12 | SC-12 | must_fix | R8 |
| REV-13 | SC-14 | must_fix | R9 |
| REV-14 | SC-15 | must_fix | R10 |
| REV-15 | SC-16 | must_fix | R11 |
| REV-16 | SC-17 | must_fix | R12 |
| REV-17 | SC-18 | should_fix | S5 |
| REV-18 | SC-19 | should_fix | S6 |
| REV-19 | SC-20 | must_fix | R13 |
| REV-20 | SC-21 | must_fix | R14 |
| REV-21 | SC-22 | should_fix | S7 |
| REV-22 | SC-23 | should_fix | S8 |
| REV-23 | SC-24 | should_fix | S9 |
| REV-24 | SC-25 | should_fix | S10 |
| REV-25 | SC-26 | must_fix | R15 |
| REV-26 | SC-27 | should_fix | S11 |
| REV-27 | SC-28 | should_fix | S12 |
| REV-28 | SC-29 | consider | S13 |
| REV-29 | SC-30 | consider | S14 |
| REV-30 | — (DA C1) | must_fix | R16 |
| REV-31 | — (DA M1) | should_fix | S15 |

### Required Revisions (Must Fix)

`R<n>` follows the immutable roadmap source order filtered to `must_fix`. It is a transport reference, not a rank.

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Make Theorem 4.1 testable on the measured models, or stop presenting the measurements as support for it | SC-1 | major | text: Section 5.4 "consistent with, but does not verify" | 4 — EIC core area; R1 5 | EIC, R1 (DA M2) | must_fix | re_analysis: §5.4, App. B.1, App. D | claim_scope_unsupported — claim: abstract "consistent with the theorem" |
| R2 | Decide and state whether the contribution is the theorem or the swap measurement | SC-2 | major | text: Section 5.4 "consistent with, but does not verify" | 4 — EIC core area | EIC | must_fix | section: Abstract, §1 Contributions | interpretive_ambiguity_remains — section: Abstract |
| R3 | Argue the delta over Biroli, Liu, Bertrand and Dodson; name "collapse without landing" as the contribution | SC-3 | major | text: Section 2, Hybrid samplers "To our knowledge, the direction with the network" | 4 — EIC, R2 core area | EIC, R2 | must_fix | section: §1 Contributions, §2 | claim_scope_unsupported — claim: novelty of the two-decision picture |
| R4 | State what the sampling-time account predicts beyond the training-time account of Bonnaire et al., and test a small part of planned item (vi) | SC-4 | major | text: Section 2, Two times "on a time scale that grows with the training set" | 4 — EIC core area | EIC | must_fix | new_data: planned item (vi); §2 | evidence_gap_remains — claim: sampling time as an independent explanatory variable |
| R5 | Supply at least one successful registered forward prediction to replace the declined detection payoff | SC-5 | major | text: Section 5.4, Not a better detector "We read Theorem 4.1 as the mechanism of landing," | 4 — EIC, R1 | EIC, R1 | must_fix | new_data: planned item (ii) or 2000-image model | evidence_gap_remains — claim: significance of the mechanism |
| R6 | Narrow the title and abstract to the class-conditional CIFAR-10 EDM case, or add the second dataset | SC-6 | major | text: Section 6, Scope of the experiments "The EDM experiments use one dataset, three fully trained subset models" | 4 — EIC, R3 | EIC, R3 | must_fix | sentence: title, abstract (or new_data: planned item v) | claim_scope_unsupported — claim: title generality |
| R7 | Replicate the swaps: 2000-image and second 500-image models, more training seeds, Wilson intervals in Table 1, between-run interval component | SC-7 | major (SPLIT, arbitrated) | text: Section 6 "The swaps use one latent seed and 500 samples per model." | 4 — EIC, R1; R3 rated minor | EIC, R1 (R3 disputed severity) | must_fix | new_data: planned item (iii); Table 1, Table 2 | evidence_gap_remains — table: Table 1 |
| R8 | Report the 88% figure as a per-model point estimate with intervals, under both level conventions and a margin-filtered/top-2/non-pixel =L | SC-12 | major | text: Abstract "the exact denoiser ends on the image nearest to the network’s own sample for at least 88% of samples" | 5 — R1 core expertise | R1 | must_fix | re_analysis: Table 1, Abstract | claim_scope_unsupported — claim: abstract "at least 88%" |
| R9 | State refutation criteria for the swaps, register a theorem-derived prediction with a verifiable timestamp, and report the refuted window prediction as a limitation | SC-14 | major | text: Section 5.3 "Two predictions were written down before the run, and the only one that did not restate earlier runs" | 4 — R1 core expertise | R1 | must_fix | section: §5.3, §6 | acceptance_criterion_unmet — section: §5.3 |
| R10 | Recompute landing columns and clocks at thresholds 0.2, 0.5 and an absolute d1 cutoff, and show the d1/d2 distribution per swap level | SC-15 | major | table: Table 2, bottom row half land from s, public model 0.51 with bootstrap interval 0.47 to 0.54 | 5 — R1; R2 4 | R1, R2 (DA M3) | must_fix | re_analysis: Tables 1, 2, 7 | evidence_gap_remains — table: Table 2 |
| R11 | Separate the memorising vs non-memorising contrast from training length, augmentation and undertraining; state the public checkpoint's recipe | SC-16 | major | text: Section 6 "The swaps use one latent seed and 500 samples per model." | 4 — R1; R3 3 | R1, R3 (DA M4) | must_fix | new_data: fully trained 1000-image model or augmented model; App. D | claim_scope_unsupported — claim: late contraction distinguishes memorisation |
| R12 | Replace the causal "late field" sentence with the factorial reading the window design supports, and add a fixed-handed-state control | SC-17 | major | text: Section 5.4 "are what tie landing to the late ﬁeld causally" | 4 — R1 core expertise | R1 (corroborates DA C1) | must_fix | re_analysis: §5.4, Table 7 | claim_scope_unsupported — claim: landing caused by the late field |
| R13 | Reconcile the landing level with Bertrand et al. and Liu et al. on one time axis and a like-for-like criterion | SC-20 | major | text: §2 Hybrid samplers "of samples in either direction, close" ... "the image determined" | 4 — R2 core expertise | R2 | must_fix | re_analysis: §2, Table 1 | interpretive_ambiguity_remains — claim: "landed late" vs prior hybrid samplers |
| R14 | State which results are shared with the companion submission; restate or supply the atomless-flow lemma | SC-21 | major | text: §2 "here the exact" ... "is only the reference" | 3 — R2; companion text unavailable | R2 | must_fix | section: §2, §5.1, App. C | editorial_conformance_unmet — manuscript: companion overlap |
| R15 | Rewrite the Implications paragraph to state what the swaps imply for a deployer, with the two-stage statement labelled as a hypothesis | SC-26 | major | text: §7 Conclusion, Implications paragraph "memorisation can therefore act at two stages" | 4 — R3 core expertise | R3 | must_fix | section: §7 Implications | claim_scope_unsupported — claim: two-stage mitigation |
| R16 | Restate the headline thesis at model level and separate "decided" from "carried out" | — (DA-CRITICAL C1) | critical | text: Abstract "Whether the trajectory reaches that image is decided later." ; App. D "their failure to land is set by the state the network reaches above σ = 5." | 4 — DA, direct reading | DA (VALIDATED; corroborated by R1 W6, R3 W1) | must_fix | section: title, Abstract, §1, §7 | claim_scope_unsupported — claim: per-trajectory "decided later" |

### Required Item Details

**R1: Theorem-to-data contact**
- **Problem**: The finite-schedule hypothesis of Theorem 4.1(b) holds for 34 of 41 off-atom and 195 of 200 public-model samples, which do not land. Part (c) is asymptotic, and the measurements are in EDM coordinates, not the theorem's own.
- **Source**: EIC W1 ("consistent with, but does not verify"); R1 W2 ("keep ϱt < 1 at every level from σ = 0.585 to 0.002"); DA M2.
- **Requirement**: Evaluate the Prop. B.1 trapping conditions per sample (R1 W2). Give a finite-horizon corollary that puts a theorem-backed threshold on C. Run planned item (iv) so at least one measurement is in the theorem's coordinates.
- **Acceptance criteria**: The revision reports, per sample, whether the trapping conditions hold, plus at least one measurement whose outcome could have contradicted Theorem 4.1; otherwise the abstract no longer claims consistency with the theorem as evidence.

**R2: Contribution framing**
- **Problem**: The abstract names the relative condition as the main result, while the body concedes that the theorem is not verified on trained models and that the swap measurement carries the novelty.
- **Source**: EIC W1.
- **Requirement**: Lead with the swap measurement and the choose/land decomposition. Present Theorem 4.1 as the lens that names what to measure.
- **Acceptance criteria**: The abstract's first two sentences and the contributions list name the same primary contribution, and that contribution is supported by the paper's evidence as stated.

**R3: Delta over the two-stage literature**
- **Problem**: The paper's only explicit novelty claim relative to the closest works is the network-first swap direction, given in one sentence. The two-time structure is already in the literature.
- **Source**: EIC W2; R2 W2.
- **Requirement**: Add a positioning paragraph or table giving, for each closest work, what it measured, on which models, and what this paper adds. Name "collapse without landing" in the contributions.
- **Acceptance criteria**: The abstract and contributions state which part of the two-decision picture is known (with citations) and which part is new.

**R4: Training-time versus sampling-time account**
- **Problem**: The central model contrast is the one that the training-time scaling of Bonnaire et al. already predicts. The training-set-size and training-time grid is deferred.
- **Source**: EIC W3.
- **Requirement**: State a prediction the sampling-time decomposition makes beyond the training-time account, and run at least part of planned item (vi).
- **Acceptance criteria**: The manuscript reports at least one result that the training-time account alone would not predict, or it states explicitly that the two accounts are not separated.

**R5: Forward prediction**
- **Problem**: After declining the detection payoff, the paper has no successful forward prediction. The one non-restating registered prediction was refuted.
- **Source**: EIC W4; R1 W3.
- **Requirement**: Add one successful registered forward prediction, either planned item (ii) or a model-level prediction from the swap level at which landing starts.
- **Acceptance criteria**: At least one prediction, registered before its test run, is reported with its outcome on a model not used to form it.

**R6: Title generality**
- **Problem**: The title speaks of trained diffusion models in general, but the evidence is one dataset, one sampler and class-conditional pixel-space models.
- **Source**: EIC W5; R3 W3.
- **Requirement**: Narrow the title and abstract to the case studied, or add planned item (v).
- **Acceptance criteria**: Every general claim in the title and abstract is covered by the reported models, datasets and samplers.

**R7: Swap replication (arbitrated SPLIT)**
- **Problem**: The swaps use one latent seed and one training run per model, and exclude the 2000-image and second 500-image models. Table 1 has no intervals, and the clock intervals exclude between-run variation.
- **Source**: R1 W5 (major), EIC W5 (major), R3 W6 (minor; severity disputed, arbitrated to major on methodology expertise).
- **Requirement**: Run planned item (iii). Add at least two training seeds at one size. Report Table 1 with Wilson intervals and add a between-run component to the clock intervals.
- **Acceptance criteria**: The memorising versus non-memorising contrast is reported over more than one training run per condition, with intervals that include between-run variance.

**R8: The 88% figure**
- **Problem**: The figure is set by an undertrained floor model at a nominal level. It is a point estimate (Wilson 95% about 0.849 to 0.906), and it uses a metric that is near-tied when d1/d2 is near 1.
- **Source**: R1 W1.
- **Requirement**: Report =L at s = 1 for each model with intervals and under both level conventions. Add a d1/d2 < 0.9 subset, a top-2 variant and one non-pixel distance.
- **Acceptance criteria**: The abstract states the figure as a point estimate with its interval, names the floor model, and the robustness variants are reported.

**R9: Falsifiability of the predictions**
- **Problem**: The two registered predictions were for window swaps only. One restated earlier runs, the other was refuted, and the refutation was absorbed post hoc. No timestamp is given.
- **Source**: R1 W3.
- **Requirement**: State which observed outcomes would refute the two-decision picture. Register a quantitative prediction from Prop. B.1 or the measured contraction with a verifiable timestamp. Report the refutation as a limitation.
- **Acceptance criteria**: The manuscript lists explicit refutation criteria for the reported and planned swaps, and the refuted prediction appears as a limitation rather than as a finding.

**R10: Landing threshold sensitivity**
- **Problem**: The landing columns and clocks are reported only at d1/d2 < 1/3. The closest prior works use different resemblance criteria.
- **Source**: R1 W4; R2 W1; DA M3.
- **Requirement**: Recompute the landing columns and clocks of Tables 1, 2 and 7 at 0.2 and 0.5 and at one absolute d1 cutoff. Show the empirical CDF of d1/d2 per swap level.
- **Acceptance criteria**: The landing clocks are reported under at least three thresholds, and the text states whether the landing level moves.

**R11: Comparator and training-recipe confound**
- **Problem**: The non-memorising comparators are the public checkpoint (recipe not reported) and a 1000-image model stopped at 0.5 Mimg. Training-set size is therefore confounded with training length and augmentation.
- **Source**: R1 W5; R3 W2; DA M4.
- **Requirement**: State the public checkpoint's recipe in Appendix D. List augmentation and training length as confounds in §6. Add a fully trained 1000-image model or the augmented model from planned item (vi).
- **Acceptance criteria**: The text no longer attributes the contrast to training-set size alone unless a controlled comparison supports that attribution.

**R12: Causal attribution of landing**
- **Problem**: Exact-to-net changes both the late field and the handed state. The window swaps show that landing depends on the handed state.
- **Source**: R1 W6; corroborates DA C1.
- **Requirement**: Replace the causal sentence with the factorial reading the window design supports. Report the identifying contrast: the same exact-field state handed to the public and the 500-image models.
- **Acceptance criteria**: No sentence attributes landing to the late field alone, and a control holding the handed state fixed is reported.

**R13: Hybrid-sampler reconciliation**
- **Problem**: Bertrand et al. (exact-first, tau of 0.3) and Liu et al. (t = 0.2) locate the copy transition much earlier than this paper's half-landing at t = 0.67. The related-work text presents them as agreement.
- **Source**: R2 W1.
- **Requirement**: State what each prior experiment measures. Put the switch times on this paper's t = 1/(1+s) axis. Discuss the gap, and recompute under a looser criterion if feasible.
- **Acceptance criteria**: Section 2 explicitly reports and discusses the quantitative gap with each work, on a common axis.

**R14: Companion relation**
- **Problem**: The companion relation is stated in one sentence. The label-noise and hard-conditioning material appears to overlap, and an atomless-flow lemma is attributed to the companion without being shown.
- **Source**: R2 W3.
- **Requirement**: Add a shared/here-only/companion-only listing. Restate the lemma with a proof sketch or supply the companion anonymously. Justify or move the overlapping material.
- **Acceptance criteria**: A reader can tell from this manuscript alone which results are original to it, and every result the paper relies on is either proved here or available to reviewers.

**R15: Mitigation reading**
- **Problem**: The Implications paragraph says that methods "can therefore act at two stages". The paper's own memorising-model data imply that late-window interventions which keep the same network would not stop a copy.
- **Source**: R3 W1.
- **Requirement**: Rewrite the paragraph to state what the swaps imply for a deployer, label the two-stage statement a hypothesis, and optionally add the public-network-as-late-field swap.
- **Acceptance criteria**: The Implications paragraph contains no mitigation claim stronger than the swaps support, and it states the negative implication for late-window interventions on memorising networks.

**R16: DA-CRITICAL C1, per-trajectory thesis**
- **Problem**: On the 500-image model, Appendix D places the determinant of landing above σ = 5. Which samples copy can be read at σ ≈ 1. The per-trajectory "decided later" is not licensed.
- **Source**: DA C1 (VALIDATED); corroborated by R1 W6, R3 W1.
- **Requirement**: Restate the thesis at model level (a memorising network's late field lands from any handed state; a generalising one does not). Separate "decided" from "carried out" in the title, abstract, contributions and conclusion.
- **Acceptance criteria**: No sentence in the title, abstract, contributions or conclusion claims that the per-sample landing outcome is decided late, unless new evidence on a swapped model with per-sample variation supports it.

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Run the cheapest planned items and fold the rest into brief future work | SC-8 | minor | text: Section 6, Planned experiments "none is reported here, and no claim of this paper depends on them." | 4 — EIC | EIC | consider | section: §6 Planned experiments | editorial_conformance_unmet — section: §6 |
| S2 | Align title, abstract and body on the kind of result; end the abstract on the positive finding | SC-9 | minor | text: Abstract "Our main result is a relative condition." | 4 — EIC | EIC | should_fix | sentence: title, abstract | interpretive_ambiguity_remains — section: Abstract |
| S3 | Reduce length; bring the EDM-coordinate statement into the main text and move secondary material to the appendix | SC-10 | minor | text: Section 5.2, Measurement protocol "as in the proof of Proposition B.1" | 4 — EIC | EIC | should_fix | section: §4–§5, App. B, D | reader_traceability_reduced — section: §5.2–§5.4 |
| S4 | Verify the last-step hypothesis of Prop. B.2(b),(e) by hand, or drop it from the claims; make the reproducibility statement and the LLM disclosure agree | SC-11 | minor | text: Use of large language models "which so far has been checked only by model-based audits" | 3 — EIC, R1 | EIC, R1 (DA re-derived it as holding; a model-based check, not the requested human verification) | should_fix | section: App. B.2, LLM statement | method_reproducibility_unresolved — claim: Prop. B.2(b),(e) |
| S5 | Add bootstrap or DeLong intervals to every AUC; grey out anchor-shared late columns | SC-18 | minor | table: Table 3, AUC of ϱ rows for the subset and 2000-image models | 4 — R1 | R1 | should_fix | re_analysis: Table 3 | reporting_requirement_unmet — table: Table 3 |
| S6 | Record and report the measured hand-over distance | SC-19 | minor | text: Appendix D "the hand-over distance was not recorded" | 4 — R1 | R1 (DA M3) | should_fix | re_analysis: App. D | evidence_gap_remains — claim: late-contraction factor of 2 to 3 |
| S7 | State Bonnaire et al.'s result with its scaling and setting; qualify the hard-conditioning agreement claim | SC-22 | minor | text: §2 Two times "with our late collapse (Section 5.1)" | 4 — R2 | R2 | should_fix | sentence: §2 Two times | claim_scope_unsupported — claim: agreement with Bonnaire et al. |
| S8 | Add Biroli et al.'s asymptotic-regime qualifier; check the U-Net sample sizes | SC-23 | minor | text: §2 Two times "For the exact empirical score, Biroli et al. (2024) derive a speciation time" | 3 — R2 | R2 | should_fix | sentence: §2 Two times | interpretive_ambiguity_remains — claim: collapse-time attribution |
| S9 | Cite forward-backward, later critical-window and step-attribution works | SC-24 | minor | absence: §2 Related work and References — expected forward-backward noise-and-regenerate experiments and later critical-window and step-attribution works; checked §1, §2, §5.3, §7, Appendix D and the reference list | 3 — R2 | R2 | should_fix | sentence: §2 | reader_traceability_reduced — section: §2 |
| S10 | Replace "headed for" with exact-field-basin wording in abstract and conclusion | SC-25 | minor | text: §5.3 "So =L does not mean that the network" | 4 — R2 | R2 (DA M5) | should_fix | sentence: Abstract, §7 | interpretive_ambiguity_remains — claim: "headed for" |
| S11 | Add a §6 scoping paragraph on transfer to text-conditioned and latent models (points a–c) | SC-27 | major | absence: §6 Limitations and planned experiments and §7 Conclusion — expected a discussion of how the two-decision picture and the exact-field probe transfer to text-conditioned latent diffusion models with near-unique captions; checked Abstract, §1, §2, §6 including planned items (vii) and (viii), §7, Broader impact statement | 4 — R3 | R3 | should_fix | section: §6 | claim_scope_unsupported — claim: transfer of noise-level thresholds |
| S12 | Report the main results under one embedding-based copy metric, or restrict claims to pixel-space copies | SC-28 | minor | text: §5.2 Measurement protocol, On-/off-atom bullet "class is less than 1/3 of that to the second nearest" | 4 — R3 | R3 | should_fix | re_analysis: Tables 1, 4 | claim_scope_unsupported — claim: "no copies" on the public model |
| S13 | Quantify the nearest-image baseline as a mid-trajectory filter; separate provider from third-party audit use | SC-29 | minor | text: Broader impact statement "training set and so suits audits rather than deployment" | 4 — R3 | R3 | consider | sentence: Broader impact; Table 4 | interpretive_ambiguity_remains — section: Broader impact |
| S14 | Report one stochastic-sampler variant of the exact-to-net swap | SC-30 | minor | text: §6 Scope of the experiments "They leave out the 2000-image model, on which half of" | 4 — R3 | R3 | consider | new_data: exact-to-net swap | evidence_gap_remains — claim: crossover levels under other samplers |
| S15 | Do not claim Theorem 4.1 "decides" the outcome; state the gap between the non-complementary sufficient conditions (b) and (c) | — (DA M1) | major | text: §7 Conclusion "This paper states which property of that error decides the outcome." ; App. B.1 "is sufficient, not necessary" | 5 — DA | DA | should_fix | sentence: §7, §4 | claim_scope_unsupported — claim: "decides the outcome" |

### Source-Traceability Checklist

This checklist keeps source order and does not suggest a work order.

- [ ] R1 — obligation `must_fix`: make Theorem 4.1 testable on measured models (SC-1)
- [ ] R2 — obligation `must_fix`: choose theorem or measurement as the stated contribution (SC-2)
- [ ] R3 — obligation `must_fix`: argue the delta over the two-stage and hybrid-sampler literature (SC-3)
- [ ] R4 — obligation `must_fix`: separate the sampling-time account from Bonnaire's training-time account (SC-4)
- [ ] R5 — obligation `must_fix`: add a successful registered forward prediction (SC-5)
- [ ] R6 — obligation `must_fix`: narrow title and abstract, or add a dataset (SC-6)
- [ ] R7 — obligation `must_fix`: replicate the swaps across models and seeds, with intervals (SC-7)
- [ ] S1 — obligation `consider`: trim the planned-experiments list (SC-8)
- [ ] S2 — obligation `should_fix`: align title, abstract and body (SC-9)
- [ ] S3 — obligation `should_fix`: reduce length and appendix reliance (SC-10)
- [ ] S4 — obligation `should_fix`: verify the Prop. B.2 last-step hypothesis (SC-11)
- [ ] R8 — obligation `must_fix`: restate the 88% figure with intervals and robustness variants (SC-12)
- [ ] R9 — obligation `must_fix`: state refutation criteria and register predictions (SC-14)
- [ ] R10 — obligation `must_fix`: run threshold sensitivity on the landing clocks (SC-15)
- [ ] R11 — obligation `must_fix`: address the comparator and training-recipe confound (SC-16)
- [ ] R12 — obligation `must_fix`: correct the causal attribution of landing (SC-17)
- [ ] S5 — obligation `should_fix`: add AUC intervals (SC-18)
- [ ] S6 — obligation `should_fix`: record the hand-over distance (SC-19)
- [ ] R13 — obligation `must_fix`: reconcile with Bertrand et al. and Liu et al. (SC-20)
- [ ] R14 — obligation `must_fix`: delineate the companion relation (SC-21)
- [ ] S7 — obligation `should_fix`: state Bonnaire et al.'s hypotheses (SC-22)
- [ ] S8 — obligation `should_fix`: add the Biroli et al. regime qualifier (SC-23)
- [ ] S9 — obligation `should_fix`: cite the missing "when is it decided" works (SC-24)
- [ ] S10 — obligation `should_fix`: fix the "headed for" wording (SC-25)
- [ ] R15 — obligation `must_fix`: rewrite the mitigation Implications paragraph (SC-26)
- [ ] S11 — obligation `should_fix`: add a transfer scoping paragraph (SC-27)
- [ ] S12 — obligation `should_fix`: add an embedding-based copy metric or restrict claims (SC-28)
- [ ] S13 — obligation `consider`: quantify the baseline as a mid-trajectory filter (SC-29)
- [ ] S14 — obligation `consider`: run a stochastic-sampler swap variant (SC-30)
- [ ] R16 — obligation `must_fix`: restate the thesis at model level (DA C1)
- [ ] S15 — obligation `should_fix`: drop "decides the outcome" for Theorem 4.1 (DA M1)

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`

### Response Letter Instructions

Respond to every item using `templates/revision_response_template.md`:
1. Respond to each Required Revision (R1–R16) and describe the revision made.
2. Respond to each Suggested Revision (S1–S15), stating either that it was adopted or why it was not.
3. Mark all changes in the revised manuscript.
4. Include a cross-reference table of new section, table and figure locations.

A decline of any must-fix item stays visible and unresolved in the re-review; it is not silently closed.

### Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The revised manuscript will undergo another round of review. The panel found a genuine and distinctive observation in this work: a trained network commits to an exact-field basin and still does not land. It also found the paper's treatment of by-construction results unusually candid. The revision should make that observation the stated contribution and bring the headline claims within what the evidence licenses.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Major revision (preliminary signal) | Confidence: per-finding 3–4
- Key Point: The contribution is the swap measurement, not the theorem. Its delta over the two-stage literature and over the training-time account of Bonnaire et al. needs to be argued, and the declined detection payoff needs a predictive replacement.

### Reviewer 1 (Methodology) Summary
- Recommendation: not stated (D1 warn, D3 warn) | Confidence: per-finding 3–5
- Key Point: The qualitative choice/landing separation survives. The 88% figure, the landing clocks and the model contrast need intervals, threshold and metric robustness, and replication, and the theorem's finite-schedule hypothesis does not separate landers from non-landers.

### Reviewer 2 (Domain) Summary
- Recommendation: not stated (D2 warn) | Confidence: per-finding 3–4
- Key Point: Citation work is mostly careful. The closest hybrid-sampler results conflict quantitatively with the reported landing level, the two-stage headline is partly known, and the companion relation is unclear.

### Reviewer 3 (Perspective) Summary
- Recommendation: not stated (D4 warn) | Confidence: per-finding 3–4
- Key Point: The Conclusion's mitigation reading outruns the swaps and omits their negative implication. The public-model contrast is confounded with training recipe, and transfer to text-conditioned latent models is not discussed.

### Devil's Advocate Summary
- Recommendation: N/A — findings only (D3 block, repairable)
- Key Challenge: C1 (VALIDATED). The per-trajectory "decided later" thesis is contradicted by the paper's own Appendix D on the memorising model; a model-level restatement survives.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (partial).
Not read:
- R2: the report has no suggested-references block.
- R3: the report has no suggested-references block.
No suggested reference could be read.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 37 of 37 findings from 5 reviewers: it marked 1 as contradicted, and 3 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 3 · W2: Why the public model differs is not separated from training-recipe differences
  > “From s = 1 the 1000-image model lands 77% and the public model 4%, although the 1000-image model lands none of its own samples.” (Section 5.3, Reading paragraph (also Table 1: exact→net off 0.956 at s = 1))

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 2333: ZT (the initials before its parentheses do not spell it)
- Body, line 2334: YT (the initials before its parentheses do not spell it)
- Body, line 2440: LawU (the initials before its parentheses do not spell it)
- Body, line 2444: LawYT (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Defined after first use | TMLR | 40 |
| Body | 19 | Not defined | EDM | 30 |
| Body | 20 | Not defined | CIFAR | 22 |
| Body | 251 | Not defined | ODE | 2 |
| Body | 268 | Not defined | DDPM | 4 |
| Body | 303 | Not defined | FFHQ | 1 |
| Body | 309 | Not defined | FID | 2 |
| Body | 322 | Not defined | SDE | 1 |
| Body | 338 | Not defined | isPD | 1 |
| Body | 735 | Not defined | EXP | 18 |
| Body | 735 | Not defined | MLP | 4 |
| Body | 736 | Not defined | RK4 | 4 |
| Body | 755 | Not defined | MNIST | 3 |
| Body | 1441 | Not defined | AUC | 20 |
| Body | 1863 | Not defined | RL | 1 |
| Body | 1884 | Not defined | USENIX | 1 |
| Body | 1886 | Defined again | ICLR | 6 |
| Body | 1904 | Not defined | CVF | 3 |
| Body | 1904 | Not defined | IEEE | 3 |
| Body | 1910 | Defined again | ICLR | 6 |
| Body | 1915 | Defined again | ICML | 9 |
| Body | 1930 | Defined again | ICML | 9 |
| Body | 1936 | Defined again | ICML | 9 |
| Body | 1938 | Defined again | ICLR | 6 |
| Body | 1942 | Defined again | CVPR | 3 |
| Body | 1943 | Not defined | PDE | 1 |
| Body | 1950 | Defined again | ICLR | 6 |
| Body | 1954 | Defined again | ICML | 9 |
| Body | 1970 | Defined again | ICML | 9 |
| Body | 1972 | Defined again | ICML | 9 |
| Body | 1976 | Defined again | CVPR | 3 |
| Body | 1984 | Defined again | ICML | 9 |
| Body | 1987 | Defined again | ICLR | 6 |
| Body | 2329 | Not defined | BT | 7 |
| Body | 2369 | Not defined | RT | 2 |
| Body | 2389 | Not defined | kZT | 1 |
| Body | 2440 | Not defined | EV | 1 |
| Body | 2444 | Not defined | EYT | 1 |
| Body | 2714 | Not defined | DK | 1 |
| Body | 2854 | Not defined | VP | 1 |
| Body | 2856 | Not defined | EMA | 1 |
| Body | 3440 | Not defined | SiLU | 1 |
| Body | 3455 | Not defined | SGD | 3 |
