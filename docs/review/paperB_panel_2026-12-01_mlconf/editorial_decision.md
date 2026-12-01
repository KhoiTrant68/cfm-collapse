# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Current runtime boundary: this package is not upgraded from any candidate or prose-named profile. `PROFILE_MEASURED` is unavailable until a closed profile artifact and replay validator bind the target fields to the completed panel's `execution_topology_sha256`, and here no provenance artifact exists (see below).

## Manuscript Information

- **Title**: Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images
- **Manuscript ID**: not assigned (simulated panel `paperB_panel_2026-12-01_mlconf`)
- **Field**: Empirical science of diffusion models (memorisation versus novelty in trained samplers)
- **Submission Date**: not provided
- **Decision Date**: 2026-12-01
- **Review Round**: Round 1 against a new target (top ML conferences). Earlier rounds against other targets were not inputs to this panel.
- **Target and criteria binding**: `criteria_binding_unavailable`. The author named ICLR, ICML and NeurIPS as targets. No single venue or call for papers was confirmed, so this letter makes no venue-specific CFP claim. All five Phase 1 cards disclose `criteria_binding_unavailable`. The panel judged by general top-ML-conference standards, including whether the paper stands at an 8–9-page main text.
- **Contract**: `reviewer/reviewer_full/v2` (baseline v3.20.0, panel_size 5)

## Review Panel Provenance (#540/#740)

**Provenance artifact failure (fail-visible).** The typed `review-panel-provenance/1.0` artifact was NOT built. The plugin builder (`scripts/review_panel_provenance.py`) pins contract SHA-256 `e9712090d2469fea15a37b8e22d4e137afbcb2bf38d5789939c5df56738ef7af`. The installed `reviewer_full` template, copied unchanged to `contract.json`, hashes to `d3bb7ff98ee0c3034f0067eb39f04d491bd7d4b97cec125540a12dd3a3f987e2`. The builder exited 2. No clean provenance block is rendered. Every artifact-derived value below is `unknown`.

- **Typed artifact**: none (builder exit 2, contract digest mismatch)
- **Artifact SHA-256**: unknown
- **Panel ID**: unknown
- **Normalized manifest SHA-256**: unknown
- **Execution topology SHA-256**: unknown
- **Fresh-context scope**: `within_panel_attempt_only` (does not compare retries or prior rounds)

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC (Journal-Fit Reviewer) | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| R1 (methodology) | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| R2 (domain) | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| R3 (perspective) | unknown | unknown | unknown | unknown | unknown | unknown | unknown |
| DA (Devil's Advocate) | unknown | unknown | unknown | unknown | unknown | unknown | unknown |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | unknown |
| Within-panel invocation-context separation | unknown |
| Blind to peer outputs | unknown |
| Model-family distinct | unknown |
| Provider distinct | unknown |
| Human-reviewer distinct | unknown |

- **Binary independence claim**: Not computed. Persona or role diversity proves only role separation; this panel is not described as independent.
- **Orchestrator-reported facts (not artifact-verified; they do not change any axis above)**: all five seats ran on model family `claude`, provider `anthropic`. Each seat ran in a separate subagent context and did not see peer outputs. Within each seat, Phase 1 was written and linted before the manuscript was opened. Two seats were re-run in fresh contexts after a first attempt failed the Phase 2 conformance check on format grounds: DA (`DA-TABLE-PARSE`) and methodology (`ANCHOR-INVALID`, unbalanced interval brackets in an anchor). The failed attempts are archived and were not used in this synthesis.
- **Correlated-error disclosure**: The model-family axis is `unknown` because the provenance artifact is missing. The orchestrator reports that all five seats, and this synthesizer, ran on the same model family (`claude`) from the same provider (`anthropic`). Same-family reviewers can share blind spots and systematic errors. Agreement among the seats is therefore weaker evidence than agreement among reviewers with independent error processes, and a concern that all seats missed is not shown to be absent. Consensus labels below count role-separated seats; they are not independent votes.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript "Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images" for assessment against top ML conference standards (ICLR / ICML / NeurIPS; no single venue bound). Your manuscript was reviewed by five role-separated review seats, including a Journal-Fit Reviewer seat. Their execution provenance is reported above and is not reduced to a binary independence claim.

## Decision *

### Major Revision

The decision follows mechanically from the sprint contract. Three mandatory dimensions carry a repairable block (D1 methodology rigour, D3 argumentative coherence, D6 venue fit and contribution). No seat declared a fatal block. Every scoring seat independently recommends Major Revision.

### Mechanical audit (sprint contract v2, three-step protocol)

Step 1 role-scoped scoring matrix (assessed eligible seats only):

| Dimension | Priority | Eligible seats | Assessed scores | Verdict (worst) |
|---|---|---|---|---|
| D1 methodology_rigor | mandatory | methodology | methodology = block (repairable) | block |
| D2 domain_accuracy | mandatory | domain | domain = warn | warn |
| D3 argumentative_coherence | mandatory | da, methodology | methodology = warn; da = block (repairable) | block |
| D4 cross_disciplinary_relevance | high | perspective | perspective = warn | warn |
| D5 writing_and_structure | normal | eic | eic = warn | warn |
| D6 venue_fit_and_contribution | mandatory | eic | eic = block (repairable) | block |

Step 2 failure conditions:

- F1 (95, any; any mandatory dimension has a fatal block): no seat declared `block_class: fatal`. Not fired.
- F2 (90, any; any mandatory dimension scores 'block'): D1, D3 and D6 each have at least one block. Fired.
- F3 (70, majority; two or more mandatory dimensions score 'warn' or worse): D1 (n=1, block), D2 (n=1, warn), D3 (n=2, majority = both seats; warn and block) and D6 (n=1, block) all qualify. Fired.
- F4 (60, any; any high-priority dimension scores 'block'): D4 is warn. Not fired.
- F5 (40, any; any dimension scores 'warn' or worse): fired.
- F0 (10, all; every dimension scores 'pass'): not fired.

Step 3 precedence: the highest-severity fired condition is F2 (90), action major revision.

```
dimension_verdicts: [D1=block, D2=warn, D3=block, D4=warn, D5=warn, D6=block]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: [C1=VALIDATED]
editorial_decision=major_revision
```

No `[DA-CRITICAL-VS-ACCEPT]` marker applies, because the decision is not Accept. The cross-model blind decision check (#518) was not run, since `ARS_CROSS_MODEL` is unset.

### DA-CRITICAL adjudication

**C1 (DA, D3, transported severity: critical, block_class repairable): the "chosen early" clock has an unaddressed rival explanation.**

- **DA's argument**: net→exact asks whether the training image nearest to the network's state at level s (judged by the exact posterior) is also the one nearest to the final output. Once the denoiser's prediction stops changing, that holds for almost any smooth sampler. Appendix D shows the share ending on the network's image (90% and 96% at s = 1 and 0.5) is close to the share of noised *test* points at which the exact posterior has concentrated (85% and 96%). On the public model, outputs are nearly equidistant from their two nearest training images (median d1/d2 = 0.977; only 23 of 500 are not near-tied). The "choice" may therefore be a property of training-set geometry, and "chose but did not reach" may be close to tautological for non-memorising models. The DA asks for a control in which the exact field is built from a disjoint reference set (test images, or a held-out half of the class), plus a network that never saw the training set. Anchor: `text: Appendix D "is close to the share of points whose largest weight at σ = s is at least 0.9, 85 and 96%" and Section 5.3 "the learned endpoint is almost equidistant from its two nearest training images"`. Confidence 4.
- **Corroboration by scoring seats (none saw the DA card)**: R2 W4 independently reads the same Appendix D / Figure 8 comparison: the public model's choice level "falls at the concentration of the exact posterior at noised test images", and "chosen early" is "largely what collapse-time theory predicts". R2 W6 independently finds that on the public model "the image the network chose" is only "the one that is marginally nearest" and that 97% rests on 23 samples. R1 W8 independently finds that =L has no reference curve, so it "cannot be shown to add information over a trivial nearest-neighbour proxy at the same level". EIC W2 independently notes that the net→exact endpoint is on-atom by construction, so only the =L readout carries information, and that the delta is narrow.
- **Contrary evidence weighed**: EIC S1, R1 S1, R2 S2 and R3 S4 credit the two-direction swap as a genuine intervention, and R2 S2 reports the network-first direction as new relative to prior hybrid-sampler work. These strengths establish that the *design* is interventional and new. None of them tests whether the =L clock would differ under a disjoint reference set, so they do not answer C1.
- **Journal-Fit Reviewer assessment**: the EIC seat was blind to the DA card and did not assess this specific rival explanation. Its own W2 reaches a consistent conclusion: only =L is informative, and the delta over collapse-time work is narrow.
- **Adjudication: VALIDATED.** The existence of the unaddressed rival explanation rests on the paper's own Appendix D numbers. Three scoring seats reached overlapping concerns independently. The panel does *not* decide that the rival explanation is true. Running the control decides that, and the panel leaves the outcome open.
- **Required author response**: roadmap item R13. Run the disjoint-reference-set control (and the never-trained-on-the-set network control). Add R1's reference curve (S6). Then restate the "chosen early" claim to match the result. If =L barely changes under the control, the title claim must be recast as a geometric property of nearest-image ordering rather than a choice made by the network.

---

## Blocking Issues * (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---------------|----------------|--------------------|-----------------|------------------------|
| R1 | Model-level claims rest on one network per condition and one latent seed; existing 2000-image and second 500-image models were not swapped (drives the D6 block) | EIC, R1 (DA M3) | text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images" | R1 (with R2) |
| R5 | Memorising versus non-memorising contrast is confounded with training recipe (drives the D1 block) | EIC, R1, R3 (DA M3) | text: §6 Scope of the experiments "the contrast between them is therefore not a contrast in training-set size alone" | R5 |
| R13 | "Chosen early" clock has an unaddressed rival explanation from training-set geometry (DA C1, VALIDATED; drives the D3 block) | DA (corroborated by R2, R1, EIC) | text: Appendix D "is close to the share of points whose largest weight at σ = s is at least 0.9, 85 and 96%" and Section 5.3 "the learned endpoint is almost equidistant from its two nearest training images" | R13 |

---

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|----------|------|---------------|------------|
| Journal-Fit Reviewer (EIC) | Area chair, generative models, empirical science of diffusion models | Major | Not stated at report level (per-finding 3–5) |
| Reviewer 1 (R1) | Methodologist for empirical deep learning (intervention design, statistical reporting, reproducibility) | Major | 4 |
| Reviewer 2 (R2) | Diffusion theory, statistical-physics background (collapse times, empirical-optimal score, solver error) | Major | 4 |
| Reviewer 3 (R3) | Generative-model safety and privacy (extraction, copy detection, mitigation) | Major | 4 |
| Devil's Advocate (DA) | Fixed adversarial seat | N/A — findings only | N/A — per-finding only |

Confidence is a self-reported scope disclosure only. It was not used to weight, count or resolve any finding.

### Step 1a — Reviewer summary matrix

| Dimension | EIC | R1 (Methodology) | R2 (Domain) | R3 (Perspective) |
|---|---|---|---|---|
| Overall recommendation | Major | Major | Major | Major |
| Contract score(s) | D5 warn, D6 block (repairable) | D1 block (repairable), D3 warn | D2 warn | D4 warn |
| Key strengths | Interventional two-direction swap; candid negative results; specific overlap disclosure; script-level reproducibility | Real intervention; bookkeeping separated from evidence; threshold and convention tables recomputed; mechanism loses to baseline and paper says so; step-count check | Honest about untested theory; network-first swap new; fair collapse-time positioning; Heun analysis correct; operational collapse measurement | Mitigation labelled as hypothesis; fair detector comparison; audit-versus-deployment boundary stated; reusable swap protocol |
| Key weaknesses | Step 1b | Step 1b | Step 1b | Step 1b |
| Weakness subsections | 7 (W1–W7) | 13 (W1–W13) + 5 arithmetic receipts (all consistent) | 8 (W1–W8) | 6 (W1–W6) |

### Step 1b — Weakness sub-claim inventory

Severity and confidence are transported per reviewer row from that reviewer's parent finding. DA rows are listed as corroboration only and are not counted toward consensus.

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-1 | narrow experimental base | EIC | raised | EIC W1: text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images" | major | 5 |
| SC-1 | no model-level replication | R1 | raised | R1 W2: text: §6 "swaps use one latent seed and 500 samples per model. They leave out the 2000-image model" | major | 4 |
| SC-2 | narrow experimental base (dataset, sampler, flow matching) | EIC | raised | EIC W1 (as above) | major | 5 |
| SC-2 | no latent / text-conditioned evidence | R3 | raised | R3 W1: absence: §5–§7 and planned experiments — expected a latent-space or text-conditioned/guided swap experiment… | major | 4 |
| SC-3 | narrow delta over hybrid samplers / collapse times | EIC | raised | EIC W2: text: Section 2 "What we add is narrower." | major | 4 |
| SC-3 | "chosen early" predicted by collapse-time theory | R2 | raised | R2 W4: figure: Figure 8, network choice (=L, vermillion) against the exact-posterior concentration curves (blue) on the three models | major | 4 |
| SC-4 | untested theorem as headline (EIC W2 suggestion) | EIC | raised | EIC W2 (as above) | major | 4 |
| SC-4 | Theorem 4.1 elementary, not needed by the message | R2 | raised | R2 W1: text: Section 1, "Our main result is a landing condition for one trajectory at a time (Theorem 4.1)." | major | 5 |
| SC-4 | landing condition untestable on a finite schedule | R2 | raised | R2 W2: text: Section 5.4, "the hypothesis of Theorem 4.1(b) fail, since 34 of the 41" | major | 4 |
| SC-5 | loss-certification contribution close to known results | EIC | raised | EIC W2 (as above) | major | 4 |
| SC-5 | Prop A.2 unpositioned against ODE error analyses | R2 | corroborated | R2 W5: absence: Section 2 and Section 4 — expected citations of classical perturbation and contraction stability results… | minor | 4 |
| SC-6 | contrast confounded with training recipe | EIC | raised | EIC W3: text: Section 6 "not a contrast in training-set size alone" | major | 4 |
| SC-6 | contrast confounded with training recipe | R1 | raised | R1 W1: text: §6 Scope of the experiments "the contrast between them is therefore not a contrast in training-set size alone" | major | 4 |
| SC-6 | deployer implications rest on the confounded contrast | R3 | corroborated | R3 W6: text: §6 Scope of the experiments "not a contrast in training-set size alone" | minor | 3 |
| SC-7 | companion reliance not reviewable | EIC | raised | EIC W4: text: Section 4 "the companion submission (Anonymous, 2026) gives the details" | minor | 3 |
| SC-8 | main text about twice the limit; result not in Figure 1 | EIC | raised | EIC W5: figure: Figure 1 (page 2) versus Figure 6 (page 12) | major | 5 |
| SC-8 | 9-page cut needed; §5.1 to appendix | R1 | corroborated | R1 W13: text: §5.3 Reading "Both readouts depend on conventions." | minor | 3 |
| SC-8 | "a 9-page conference version needs to decide which paper it is" | R2 | corroborated | R2 Summary Assessment, final paragraph | major [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-8 | note on the 9-page cut (§5.1, Theorem 4.2, Heun certificate to appendix) | R3 | corroborated | R3 Detailed Comments, "Note on the 9-page conference cut" | major [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-9 | abstract numbers hard to parse, convention-dependent | EIC | raised | EIC W6: text: Abstract "on every model (88% with the switch at the nominal level)" | minor | 4 |
| SC-10 | proof step checked only by model-based audits | EIC | raised | EIC W7: text: Use of large language models "which so far has been checked only by model-based audits" | minor | 3 |
| SC-10 | same | R1 | corroborated | R1 W11 (same anchor) | minor | 3 |
| SC-10 | same (R2 hand-checked the step and found it correct) | R2 | corroborated | R2 W8: text: Section 4.2 measurement protocol, "These are not the quantities of Theorem 4.1 in the coordinates" | minor | 4 |
| SC-11 | "half from σ ≈ 0.5" criterion-specific | R1 | raised | R1 W3: table: Table 13, rows for the half-landing level under the four on-atom criteria | major | 5 |
| SC-12 | 97% subgroup small, selected, interval understated | R1 | raised | R1 W4: table: Table 12, the public-model column restricted to d1/d2 below 0.9 with 23 samples kept | major | 4 |
| SC-12 | "chosen image" weak on public model; 97% on 23 samples | R2 | corroborated | R2 W6: table: Table 12, column =L for d1/d2 below 0.9, public model kept on 23 of 500 samples | major | 4 |
| SC-13 | checkpoints, compute, per-sample outputs not released | R1 | raised | R1 W5: absence: Reproducibility statement and Appendices D and E — expected a compute budget and a release statement… | major | 4 |
| SC-13 | reproducibility "meets the conference reproducibility checklist well" | EIC | disputed | EIC S4: text: Reproducibility statement "The anonymised supplementary code regenerates every number in the paper." | (strength) | — |
| SC-14 | "on every model" overstates scope | R1 | raised | R1 W6: text: Abstract "the exact denoiser then reaches for at least 83% of samples on every model" | major | 5 |
| SC-15 | interpolated levels finer than the grid | R1 | raised | R1 W7: text: §5.3 "Interpolated in log s between swap levels, this share passes 50% at s = 2.48 and" | minor | 4 |
| SC-16 | no reference curve for =L | R1 | raised | R1 W8: text: §5.3 "So =L does not mean that the network's sample comes close to a training image." | minor | 3 |
| SC-17 | robustness script missing from statement | R1 | raised | R1 W9: text: Appendix D "Tables 12–15 recompute them from the stored per-sample outputs" | minor | 5 |
| SC-18 | pre-written predictions lack a record | R1 | raised | R1 W10: text: §5.3 "Two predictions were written down before the run" | minor | 4 |
| SC-19 | state-versus-late-field control missing | R1 | raised | R1 W12: text: §5.4 "A control that holds the handed state" | minor | 4 |
| SC-20 | robustness and scope caveats must stay in a 9-page main text | R1 | raised | R1 W13 (as above) | minor | 3 |
| SC-20 | same (scope caveats, Limitations paragraph) | R3 | corroborated | R3 Detailed Comments, "Note on the 9-page conference cut" | minor [SEVERITY-SOURCE: letter-fallback] | 4 [CONFIDENCE-SOURCE: report-level] |
| SC-21 | EDM preconditioning forces relative error toward one | R2 | raised | R2 W3: absence: Sections 5.2–5.4, Algorithm 2 and Appendix D — expected a statement that EDM VP preconditioning… | major | 4 |
| SC-22 | classical stability references missing | R2 | raised | R2 W5 (as above) | minor | 4 |
| SC-23 | "collapse" used with two meanings | R2 | raised | R2 W7: text: Section 5.1, "Trained networks collapse at hard conditioning, late in training." | minor | 5 |
| SC-24 | theorem coordinates differ from measured ones | R2 | raised | R2 W8 (as above) | minor | 4 |
| SC-25 | deployer sentence generalises from the exact field | R3 | raised | R3 W2: text: §7 Implications "Swapping in a diﬀerent ﬁeld at sampling time, at the levels where the image is chosen, does not stop a memorising model from copying" | major | 4 |
| SC-26 | detector judged by AUC, not low-FPR TPR | R3 | raised | R3 W3: table: Table 4 — AUC only (baseline / C 0.990 / 0.983) on the 2000-image model… | minor | 4 |
| SC-27 | copy criterion not mapped to standard measures | R3 | raised | R3 W4: text: Appendix D "Top-2 and non-pixel versions of =L cannot be computed from the stored outputs." | minor | 4 |
| SC-28 | early-flagging finding not developed | R3 | raised | R3 W5: text: §7 "Which samples will copy can already be read at σ ≈ 1" | minor | 3 |

DA corroboration (not counted): M1 → SC-11; M2 → SC-4; M3 → SC-1, SC-6; M4 → SC-12; M5 → SC-2; M6 → SC-3; C1 → handled separately (R13). DA minor notes bear on SC-10, SC-24, SC-8 and Disagreements 3–4.

### Step 1c — Surface-form parity

Several corroborations come from narrative passages rather than W-subsections (R2 and R3 on SC-8, R3 on SC-20). They were judged on substance. Each states a specific, checkable restructuring view, and none was down-rated for its format. Fallback severity and confidence tags mark their provenance.

---

## Consensus Analysis *

Counts are over the four non-DA seats (EIC, R1, R2, R3). Silence (`not-mentioned`) is neither agreement nor opposition.

### Points of Agreement (Consensus)

**[CONSENSUS-4]** (all four non-DA scoring seats agree):

1. **SC-8: the main text must be restructured to conference length around the swap results.** EIC W5 measures about 19 pages against a 9-page target, with the result figure (Figure 6) first on page 12. R1 W13 asks to move Section 5.1 to the appendix and keep a compact robustness summary. R2 says the 9-page version "needs to decide which paper it is" and should centre the late non-landing result. R3's cut note keeps Figure 1, Table 1, Figure 6, Table 2, Table 4 and Limitations, and moves Section 5.1, Theorem 4.2 and the Heun certificate. The cuts are compatible: all four keep the swaps in the main text, and EIC, R1 and R3 move Section 5.1 explicitly. EIC judges that "the paper still stands after this cut; arguably it reads better".

**[CONSENSUS-3]** (three of four agree; the fourth is silent):

1. **SC-6: the memorising versus non-memorising contrast is confounded with training recipe** (200 Mimg with augmentation against 10 Mimg without, plus an undertrained 0.5 Mimg model). EIC W3 and R1 W1 raise it at Major. R3 W6 corroborates it and asks that the deployer implications be stated as resting on this confounded contrast. **Silent: R2.** R3's transported Minor tag belongs to its narrower parent finding (deployer implications). R3 states it is giving a "practical reading of a point the methodology seat owns" and proposes a compatible remedy (planned item vi), so it is not a severity dispute.
2. **SC-10: a proof hypothesis added to Proposition B.2 has been checked only by model-based audits.** EIC W7, R1 W11 and R2 W8 raise it (all Minor). R2 checked the step by hand and found it correct. **Silent: R3.**

**Corroborated findings (two of four, no conflict; below the consensus bar):** SC-1 (no model-level replication: EIC, R1), SC-2 (generality beyond one pixel-space class-conditional setting: EIC, R3), SC-3 (narrow delta; "chosen early" predicted by collapse theory: EIC, R2), SC-4 (Theorem 4.1 as headline but untested or untestable: EIC, R2), SC-5 (loss-certification contribution close to known results: EIC, R2), SC-12 (97% figure on a small, outcome-selected subgroup: R1, R2), SC-20 (caveats must survive the cut: R1, R3).

**Single-reviewer findings:** SC-7, SC-9 (EIC); SC-11, SC-14, SC-15–SC-19 (R1); SC-21–SC-24 (R2); SC-25–SC-28 (R3). Each is assessed on its own criterion and anchor. SC-11, SC-14, SC-21 and SC-25 are Major and carry must-fix obligations on their anchored evidence. SC-11 and SC-12 are further corroborated by DA M1 and M4.

### Points of Disagreement

**Disagreement 1: Are the reproducibility affordances adequate? (SC-13, [SPLIT])**
- **EIC view (S4)**: every number is tied to named scripts in the supplementary code, which "meets the conference reproducibility checklist well".
- **R1 view (W5, Major)**: regenerating the swap numbers needs the subset checkpoints and the 1000-image snapshot, which are not stated to be released. No compute budget is given. The stored per-sample outputs keep only d1, d2 and the nearest index.
- **Disagreement type**: Existence disagreement (partial).
- **Editor's Resolution**: R1's sub-claim stands as a must-fix item (R9).
- **Resolution Rationale**: Expertise and evidence first. Reproducibility auditing is the methodology seat's remit, and R1's absence anchor lists the surfaces it checked. EIC's strength concerns script coverage, which R1 does not dispute (R1 S3 credits the stored per-sample outputs). EIC did not address checkpoint release or compute, so the two views are reconcilable: the scripts exist, but the artefacts the scripts need are not stated as released.

**Disagreement 2: How severe is the argumentative-coherence problem? (D3: R1 warn against DA block)**
- **R1 view**: individual claims overreach, but "the central thesis survives once wording is tightened" (warn).
- **DA view**: "a plausible rival explanation of the main result is unaddressed" (block, repairable; C1).
- **Disagreement type**: Severity disagreement.
- **Editor's Resolution**: Under the contract the D3 verdict is the worst assessed eligible score (block). On substance, C1 is VALIDATED as an unaddressed rival explanation, with its truth left open (see the DA-CRITICAL adjudication).
- **Resolution Rationale**: The arithmetic is fixed by the contract (no averaging). The substantive adjudication rests on the paper's Appendix D numbers and on independent overlap from R2 W4/W6, R1 W8 and EIC W2. The decision would be Major Revision under F2 from D1 and D6 alone, so this disagreement does not drive the decision.

**Disagreement 3: Should the paper tie its choice level more closely to the collapse literature, or less? (SC-3)**
- **R2 view (W4)**: say in the abstract and introduction that the choice level reproduces the collapse level, and compute the Biroli–Mézard collapse-time estimate per subset size against =L at 0.5 and 0.9.
- **DA view (minor issue)**: Section 2's equation of the first decision with Biroli et al.'s collapse time is too strong. Biroli et al. define collapse at noised training points, and Appendix D finds the public model's choice later than concentration there. The DA suggests "at or near concentration at test points".
- **Disagreement type**: Direction disagreement (strengthen against weaken the stated link).
- **Editor's Resolution**: Both seats agree the choice level matches exact-posterior concentration at noised *test* points. The author should state the correspondence at that level, not as identity with Biroli et al.'s training-point definition, and should run R2's quantitative collapse-time comparison as the test (folded into R3).
- **Resolution Rationale**: Evidence first. Both positions cite the same Appendix D comparison and differ only on the reference point. The quantitative comparison R2 requests settles the wording on data.

**Disagreement 4: Is "by intervention, not only by correlation" accurate for both directions?**
- **EIC S1 and R1 S1**: the two-direction swap is a real intervention. R1 adds that the off-atom column of net→exact is uninformative by construction.
- **DA (minor issue)**: the phrase is too strong for net→exact, whose off-atom readout holds by construction. Only =L and exact→net are interventional readouts.
- **Disagreement type**: Perspective difference.
- **Editor's Resolution**: Both hold. Restrict the phrase to the =L readout and the exact→net direction (S17, consider).
- **Resolution Rationale**: R1's own strength already draws the same boundary, so the rewording is consistent with all three seats.

---

## Decision Rationale *

All four scoring seats recommend Major Revision independently, and the contract fires F2 because three mandatory dimensions carry a repairable block: D1 (R1: "a key comparison co-varies an uncontrolled factor that could produce the effect"), D3 (DA: an unaddressed rival explanation) and D6 (EIC: "the general claim rests on too narrow a set of models, datasets or seeds"). F3 and F5 also fire. No seat declared a fatal block, so Reject (F1) does not apply.

The panel agrees on what is strong. The bidirectional swap is a clean intervention (EIC S1, R1 S1, R2 S2, R3 S4). The paper is unusually candid about bookkeeping, untested theory and its losing detector (EIC S2, R1 S2/S4, R2 S1, R3 S2). The arithmetic R1 recomputed is internally consistent (AR1–AR5). Nothing in the cards suggests the core measurements are invalid.

A lighter decision is not available because the blocks are about evidence, not wording. The model-level claim needs replication across existing checkpoints and seeds (SC-1), the recipe confound needs a within-recipe contrast (SC-6), and the choice clock needs the disjoint-reference-set control (C1). Each requires new runs. R1 judges that the swap replicates on existing checkpoints are "inference-scale work that fits one revision cycle".

A stricter decision is not warranted. Every block is classed repairable. The seats propose concrete, feasible runs, most already listed among the authors' planned items. EIC judges that the paper "still stands" after a 9-page cut.

The central risk is significance. Two scoring seats and the DA independently find the delta over collapse-time and hybrid-sampler work narrow (SC-3, M6). The headline theorem is untested on a finite schedule (SC-4). The paper therefore needs both the experiments and a reframing around its genuinely new result: the late non-landing of a generalising network from an already-collapsed state.

---

## Part 2: Revision Roadmap

Seat labels in the Source column are EIC, R1 (methodology), R2 (domain), R3 (perspective) and DA. The `R<n>` and `S<n>` transport references are not work ranks. Items follow immutable source-traceability order: first source seat (EIC, R1, R2, R3, DA), then that seat's finding number, then sub-claim id.

## Required Revisions * (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Replicate the swaps across existing models and a second latent seed, and report between-model spread | SC-1 | major | text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images" ; text: §6 "swaps use one latent seed and 500 samples per model. They leave out the 2000-image model" | 5 (EIC); 4 (R1) | EIC, R1 | must_fix | re_analysis: §5.3 Tables 1–2, §6 | evidence_gap_remains → claim: model-level headline ("on every model") |
| R2 | Add breadth beyond one pixel-space class-conditional setting | SC-2 | major | text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images" ; absence: §5–§7 and planned experiments — expected a latent-space or text-conditioned/guided swap experiment, or at least a discussion of whether the exact field and the two-decision picture carry over there; checked Abstract, §1, §2, §5.2–5.4, §6 items (v), (vii), (viii), §7, Broader impact statement | 5 (EIC); 4 (R3) | EIC, R3 | must_fix | new_data: §5, §6 planned items (v)–(viii) | claim_scope_unsupported → claim: title and abstract generality |
| R3 | Sharpen the contribution against collapse-time and hybrid-sampler work | SC-3 | major | text: Section 2 "What we add is narrower." ; figure: Figure 8, network choice (=L, vermillion) against the exact-posterior concentration curves (blue) on the three models | 4 (EIC); 4 (R2) | EIC, R2 | must_fix | section: Title, Abstract, §1, §2; re_analysis: Appendix D | claim_scope_unsupported → claim: "chosen early" as a new finding |
| R4 | Reposition or strengthen Theorem 4.1 | SC-4 | major | text: Section 1, "Our main result is a landing condition for one trajectory at a time (Theorem 4.1)." ; text: Section 5.4, "the hypothesis of Theorem 4.1(b) fail, since 34 of the 41" | 4 (EIC); 5, 4 (R2) | EIC, R2 | must_fix | section: §1, §4 (or re_analysis: exact→net runs with hand-over distance) | claim_scope_unsupported → claim: "main result" |
| R5 | Break the training-recipe confound in the memorising versus non-memorising contrast | SC-6 | major (EIC, R1); minor (R3) | text: §6 Scope of the experiments "the contrast between them is therefore not a contrast in training-set size alone" | 4 (EIC); 4 (R1); 3 (R3) | EIC, R1, R3 | must_fix | new_data: one subset-recipe non-memorising or recipe-crossed model; re_analysis: exact→net on 2000-image model | evidence_gap_remains → claim: memorisation contrast in Abstract, Contributions, §7 |
| R6 | Restructure to a ~9-page main text led by the result | SC-8 | major (EIC); minor (R1); major [SEVERITY-SOURCE: letter-fallback] (R2, R3) | figure: Figure 1 (page 2) versus Figure 6 (page 12) | 5 (EIC) | EIC, R1, R2, R3 | must_fix | section: whole main text | editorial_conformance_unmet → manuscript |
| R7 | Report the half-landing level as a criterion range, not σ ≈ 0.5 | SC-11 | major | table: Table 13, rows for the half-landing level under the four on-atom criteria | 5 | R1 | must_fix | sentence: Abstract, §7; re_analysis: threshold-free summary | claim_scope_unsupported → claim: "lands half from σ ≈ 0.5" |
| R8 | Fix the "≥ 97% when not near-tied" figure | SC-12 | major | table: Table 12, the public-model column restricted to d1/d2 below 0.9 with 23 samples kept | 4 (R1); 4 (R2) | R1, R2 | must_fix | sentence: Abstract; re_analysis: Table 12 intervals | reporting_requirement_unmet → table: Table 12 |
| R9 | Release checkpoints and per-sample outputs; report compute | SC-13 | major | absence: Reproducibility statement and Appendices D and E — expected a compute budget and a release statement for the subset-model checkpoints and the per-sample swap outputs; checked the Reproducibility statement, Appendix D Models and sampling, Appendix D Swap protocol, Appendix E and Section 6 | 4 | R1 (SPLIT with EIC S4; arbitrated) | must_fix | section: Reproducibility statement, supplementary material | method_reproducibility_unresolved → dataset: subset checkpoints and per-sample swap outputs |
| R10 | Correct "on every model" | SC-14 | major | text: Abstract "the exact denoiser then reaches for at least 83% of samples on every model" | 5 | R1 | must_fix | sentence: Abstract, Conclusion | claim_scope_unsupported → claim: "on every model" |
| R11 | Control for EDM preconditioning in the relative-error measurements | SC-21 | major | absence: Sections 5.2–5.4, Algorithm 2 and Appendix D — expected a statement that EDM VP preconditioning (skip coefficient 1, output coefficient −σ) makes the relative error tend to one as σ tends to 0 for off-atom states; checked main text, Algorithm 2, Table 3 and Figure 7 captions, Appendix D, and a search for skip, precondition and parameterisation | 4 | R2 | must_fix | re_analysis: §5.4, Algorithm 2, Appendix D | interpretive_ambiguity_remains → section: §5.4 |
| R12 | Restrict the deployer sentence in §7 | SC-25 | major | text: §7 Implications "Swapping in a diﬀerent ﬁeld at sampling time, at the levels where the image is chosen, does not stop a memorising model from copying" | 4 | R3 | must_fix | sentence: §7 Implications | claim_scope_unsupported → claim: sampling-time mitigation |
| R13 | Control for the rival geometric explanation of the "choice" clock (DA C1) | — | critical | text: Appendix D "is close to the share of points whose largest weight at σ = s is at least 0.9, 85 and 96%" and Section 5.3 "the learned endpoint is almost equidistant from its two nearest training images" | 4 | DA (corroborated by R2 W4, R2 W6, R1 W8, EIC W2) | must_fix | re_analysis: net→exact with exact field built from a disjoint reference set; new_data: network not trained on the set | evidence_gap_remains → claim: "chosen early" (title) |

### Required Item Details

> **Ordinal contract (#576/#670):** `R<n>` is a transport reference, never a work rank. Numbering follows immutable roadmap source order filtered to `must_fix`. Blocks are exactly R1..R13.

**R1: Replicate swaps across models and seeds**
- **Problem**: Each swap readout comes from one network, one latent seed and 500 latents. The intervals are conditional on that network and those latents. The second 500-image and the balanced 2000-image models exist but were not swapped.
- **Source**: EIC W1 ("Top ML conference reviewers will treat this as a single-setting case study"); R1 W2 ("the variance across training seeds and subsets, which is the unit those claims are about, is unmeasured"). DA M3 concurs.
- **Requirement**: Run both swap directions on the second 500-image model and the 2000-image model with a second latent seed. Report the spread across models next to the within-model intervals, including for the 83% figure and the half-landing level.
- **Acceptance criteria**: Tables 1–2 (or successors) include at least the two additional subset models and a second latent seed, with between-model spread reported beside within-model intervals.

**R2: Breadth beyond one setting**
- **Problem**: The evidence covers one dataset (CIFAR-10), one architecture and sampler (EDM, 18-step Heun), and pixel-space class-conditional models only. Copying matters in practice in latent, text-conditioned, guided systems.
- **Source**: EIC W1 (second dataset; second sampler or a flow-matching model); R3 W1 (latent / text-conditioned transfer). DA M5 concurs.
- **Requirement**: Add at least one second dataset (CelebA-32 or ImageNet-64, already planned) and a second sampler or flow-matching model, as EIC requires. Add a paragraph in §6 or §7 on what transfers to latent and text-conditioned diffusion, including whether the exact field is computable there (R3's minimum remedy). R3's stronger option, a swap on a latent model fine-tuned on a small captioned set, is encouraged.
- **Acceptance criteria**: The swap results are reported on at least one additional dataset and one additional sampler or model family, and a transfer and feasibility paragraph for latent and text-conditioned diffusion is present.

**R3: Sharpen the contribution against collapse-time and hybrid-sampler work**
- **Problem**: Exact→net hybrids, early and late decisions, and network swaps are prior work. The "chosen early" choice level matches the exact-posterior concentration that collapse theory predicts, and the title and abstract do not say so.
- **Source**: EIC W2 ("a narrow delta with an untested theorem and a negative detection result is likely to be judged incremental"); R2 W4 ("The novelty claim must rest on the exact→net and window results"). DA M6 concurs. Wording per Disagreement 3.
- **Requirement**: State in the abstract and introduction that the choice level matches exact-posterior concentration at noised test points, not as identity with Biroli et al.'s training-point collapse. Compute the collapse-level estimate for each subset size against the s at which =L reaches 0.5 and 0.9. Make the generalising network's late non-landing from an already-collapsed state the central claim.
- **Acceptance criteria**: The abstract and introduction state the correspondence with posterior concentration, a quantitative collapse-level comparison per subset size is reported, and the contributions list leads with the late non-landing result.

**R4: Reposition or strengthen Theorem 4.1**
- **Problem**: Theorem 4.1 is called the main result. R2 finds it is a classical vanishing-perturbation lemma. Its sufficient condition holds for 34 of 41 non-landing samples, its converse is asymptotic, and the paper says the measurements do not test it.
- **Source**: EIC W2 (test a prediction or present it as supporting explanation); R2 W1 (demote it); R2 W2 (state a finite-horizon, time-varying-ϱ form and test it). DA M2 concurs.
- **Requirement**: Do one of two things. (a) Demote Theorem 4.1 to a supporting proposition, cite the classical perturbation results, and state the empirical intervention as the primary contribution. Or (b) state a finite-horizon, time-varying-ϱ bound in EDM coordinates, record the hand-over distance in exact→net runs, and test its per-sample prediction (planned item ii).
- **Acceptance criteria**: Either the theorem is no longer labelled the main result and is positioned against cited classical results, or a finite-horizon prediction is stated and tested against recorded per-sample hand-over and endpoint distances.

**R5: Break the training-recipe confound**
- **Problem**: The memorising models (10 Mimg, no augmentation), the public model (200 Mimg, augmentation) and the undertrained 1000-image model (0.5 Mimg) differ in recipe as well as N. The contrast attributed to memorisation therefore cannot be isolated.
- **Source**: EIC W3; R1 W1 ("the late-landing failure is a property of that recipe and not of non-memorisation"); R3 W6 (deployer implications rest on it). DA M3 concurs. [CONSENSUS-3, R2 silent]
- **Requirement**: Run exact→net on the 2000-image model and report landing separately for its on-atom and off-atom samples. Add at least one model that crosses recipe and N once (a subset-recipe model at larger N, or a 500-image model trained with augmentation, planned item vi). Until then, restate the abstract, contributions, Implications and §7 deployer text as recipe-confounded.
- **Acceptance criteria**: At least one within-recipe or recipe-crossed comparison is reported, and every place that attributes the contrast to memorisation is either supported by it or explicitly qualified.

**R6: Restructure to a ~9-page main text**
- **Problem**: The main text runs to about 19 pages. Figure 1 is a sampler schematic, and the result figure first appears on page 12. Section 5.1 answers a different question.
- **Source**: EIC W5; R1 W13; R2 (summary); R3 (note on the cut). [CONSENSUS-4]
- **Requirement**: Cut to the conference page limit. Lead with Figure 2 and a simplified Figure 6(b). Keep §5.2–5.3 with Tables 1–2 and Figure 6, the Table 4 conclusion, and the Limitations scope paragraph. Move §5.1, Theorem 4.2, Algorithm 2, the Heun certificate and most of §5.4 to the appendix. Keep the caveats required by S10.
- **Acceptance criteria**: The main text fits a 9-page conference limit in the conference template, its first figure shows the choice-versus-landing result, and the swap tables plus a compact robustness summary remain in the main text.

**R7: Half-landing level as a criterion range**
- **Problem**: Across the four on-atom criteria of Table 13, the public model's half-landing level is 0.166, 0.506, 1.132 and 0.148. The 1/3 threshold sits in no gap of the d1/d2 distribution. Only the ordering (landing after choice) survives.
- **Source**: R1 W3. DA M1 concurs (the landing level may follow the threshold and hand-over distance).
- **Requirement**: State the robust ordering in the abstract and conclusion and give the half-landing level as a range across criteria. Add a threshold-free summary (the full d1/d2 curve or an AUC-type summary over s).
- **Acceptance criteria**: The abstract and conclusion no longer quote σ ≈ 0.5 or t = 0.67 as a model property without its criterion range, and a threshold-free summary is reported.

**R8: Fix the "≥ 97% when not near-tied" figure**
- **Problem**: On the public model the subgroup is 23 of 500 samples, selected on the network's own endpoint. The percentile bootstrap on it is degenerate, and for near-tied outputs "the chosen image" is only marginally nearest.
- **Source**: R1 W4; R2 W6. DA M4 concurs.
- **Requirement**: Report the per-model subgroup sizes wherever the figure appears. Use Wilson, Clopper-Pearson or Bayesian intervals for subgroup shares. Either drop the public-model subgroup figure or rephrase it as preservation of nearest-image ordering.
- **Acceptance criteria**: Every occurrence of the subgroup figure states its n, uses a non-degenerate interval, and no longer presents the public-model subgroup as the headline.

**R9: Release artefacts and report compute**
- **Problem**: The subset checkpoints and 1000-image snapshot are not stated as released. No compute budget is given. Per-sample outputs keep only d1, d2 and the nearest index.
- **Source**: R1 W5 (arbitrated against EIC S4 in Disagreement 1).
- **Requirement**: Release the subset checkpoints and per-sample swap outputs (anonymised for review). Report compute per training run and per swap sweep. Store top-k indices and distances per endpoint in future runs.
- **Acceptance criteria**: The reproducibility statement lists released checkpoints and per-sample outputs and gives compute per training run and per swap sweep.

**R10: Correct "on every model"**
- **Problem**: "At least 83% … on every model" covers three swapped models, one of them undertrained. The 2000-image and second 500-image models are not included, and "at least" reads as a bound when it is the minimum point estimate.
- **Source**: R1 W6.
- **Requirement**: Write "on each of the three swapped models (one undertrained)" with its interval, or run the missing swaps (R1) and restate.
- **Acceptance criteria**: The abstract and conclusion name the set of swapped models and give an interval for the minimum figure.

**R11: Control for EDM preconditioning**
- **Problem**: Under EDM VP preconditioning, D = x − σF, so the relative error tends to one near σ = 0 for any off-atom state. Part of the "approach ϱ = 1" reading is structural.
- **Source**: R2 W3.
- **Requirement**: State the parameterisation and its consequence. Compute ϱ and the radial ratio for a null denoiser (F = 0), or for an F of matched norm and random direction, along the same trajectories. Report only the excess over this control as learned contraction.
- **Acceptance criteria**: §5.4 states the parameterisation effect, and the null-denoiser control curves are reported next to the learned ones at least at σ = 0.585, 0.14 and 0.023.

**R12: Restrict the deployer sentence**
- **Problem**: "Swapping in a different field … does not stop a memorising model from copying" is supported only for swapping in the exact field, itself a perfect memoriser. Because it sits before the hypothesis label, it reads as a tested result.
- **Source**: R3 W2.
- **Requirement**: Restrict the sentence to "swapping in the exact field", or move it under the hypothesis label. Optionally run a trained-model swap (public model into the 500-image model, both directions).
- **Acceptance criteria**: The §7 sentence names the exact field as the swapped field or is under the hypothesis label, or a trained-model swap is reported that supports it.

**R13: Control for the rival explanation of the choice clock (DA C1, VALIDATED)**
- **Problem**: The =L clock tracks exact-posterior concentration at noised test points, which may be a property of training-set geometry. On the public model the "chosen" image is a near-tied nearest-neighbour label.
- **Source**: DA C1; corroborated by R2 W4, R2 W6, R1 W8 and EIC W2 (see DA-CRITICAL adjudication).
- **Requirement**: Rerun net→exact with the exact field built from a disjoint reference set (class test images or a held-out half), and with a network that never saw the training set. Add the reference curve of S6. Restate the "chosen early" claim to match the outcome. The author must acknowledge C1 in the response letter whatever the outcome.
- **Acceptance criteria**: The control results are reported against the original =L curve, and the title, abstract and §5.3 wording are consistent with what the control shows.

## Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Drop or move the loss-certification contribution, positioned against probability-flow ODE error analyses | SC-5 | major (EIC parent W2); minor (R2) | text: Section 2 "What we add is narrower." ; absence: Section 2 and Section 4 — expected citations of classical perturbation and contraction stability results and of probability-flow ODE error analyses requiring Jacobian control; checked the reference list, Section 2, Section 4, Appendix A.2 and Appendix B | 4; 4 | EIC, R2 | should_fix | section: §1 contributions, Appendix A.2 | claim_scope_unsupported → claim: third contribution |
| S2 | Attach the anonymised companion; restate the deferred argument as an appendix lemma | SC-7 | minor | text: Section 4 "the companion submission (Anonymous, 2026) gives the details" | 3 | EIC (R2 Question 5) | should_fix | section: new appendix lemma; supplementary material | editorial_conformance_unmet → manuscript |
| S3 | One convention-robust headline number in the abstract | SC-9 | minor | text: Abstract "on every model (88% with the switch at the nominal level)" | 4 | EIC | should_fix | sentence: Abstract | reader_traceability_reduced → section: Abstract |
| S4 | Hand-verify the Proposition B.2 hypothesis and say so; switch to the conference template | SC-10 | minor | text: Use of large language models "which so far has been checked only by model-based audits" | 3 (EIC); 3 (R1); 4 (R2) | EIC, R1, R2 | should_fix | sentence: LLM statement; Appendix B | reporting_requirement_unmet → section: Use of large language models |
| S5 | State that intervals on interpolated levels are conditional on interpolation; give bracketing grid levels | SC-15 | minor | text: §5.3 "Interpolated in log s between swap levels, this share passes 50% at s = 2.48 and" | 4 | R1 | should_fix | sentence: §5.3 | interpretive_ambiguity_remains → section: §5.3 |
| S6 | Add a nearest-image-of-Dθ reference curve to Figure 6b | SC-16 | minor | text: §5.3 "So =L does not mean that the network's sample comes close to a training image." | 3 | R1 | should_fix | re_analysis: Figure 6b | evidence_gap_remains → figure: Figure 6b |
| S7 | List the robustness script in the reproducibility statement | SC-17 | minor | text: Appendix D "Tables 12–15 recompute them from the stored per-sample outputs" | 5 | R1 | consider | sentence: Reproducibility statement | reader_traceability_reduced → section: Reproducibility statement |
| S8 | Drop the "written before the run" framing or timestamp future predictions | SC-18 | minor | text: §5.3 "Two predictions were written down before the run" | 4 | R1 | consider | sentence: §5.3 | interpretive_ambiguity_remains → section: §5.3 |
| S9 | Run the control that holds the handed state fixed and varies only the late field | SC-19 | minor | text: §5.4 "A control that holds the handed state" | 4 | R1 | should_fix | re_analysis: §5.4 window swaps | evidence_gap_remains → claim: landing depends on the handed state |
| S10 | Keep a compact robustness and scope-caveat summary in the 9-page main text | SC-20 | minor; minor [SEVERITY-SOURCE: letter-fallback] (R3) | text: §5.3 Reading "Both readouts depend on conventions." | 3 | R1, R3 | should_fix | section: §5.3 under Table 2; Limitations | reader_traceability_reduced → table: Table 2 |
| S11 | Cite classical perturbation and contraction results for Theorem 4.1(b) and Proposition B.1 | SC-22 | minor | absence: Section 2 and Section 4 — expected citations of classical perturbation and contraction stability results and of probability-flow ODE error analyses requiring Jacobian control; checked the reference list, Section 2, Section 4, Appendix A.2 and Appendix B | 4 | R2 | should_fix | sentence: §2, §4 | reader_traceability_reduced → section: §4 |
| S12 | Separate the two meanings of "collapse" | SC-23 | minor | text: Section 5.1, "Trained networks collapse at hard conditioning, late in training." | 5 | R2 | should_fix | sentence: §5.1, §2 | interpretive_ambiguity_remains → section: §5.1 |
| S13 | Align the theorem's coordinates with the measured EDM quantities | SC-24 | minor | text: Section 4.2 measurement protocol, "These are not the quantities of Theorem 4.1 in the coordinates" | 4 | R2 (DA minor concurs) | consider | section: §4.2 (subsumed by R4 option b) | interpretive_ambiguity_remains → section: §4.2 |
| S14 | Report TPR at 1% and 0.1% FPR for the detector comparison | SC-26 | minor | table: Table 4 — AUC only (baseline / C 0.990 / 0.983) on the 2000-image model with 501 of 1000 samples off-atom; no TPR at fixed low FPR | 4 | R3 | should_fix | re_analysis: Table 4 | evidence_gap_remains → table: Table 4 |
| S15 | Relate d1/d2 to the Carlini criterion; one all-class search; plan a descriptor-based check | SC-27 | minor | text: Appendix D "Top-2 and non-pixel versions of =L cannot be computed from the stored outputs." | 4 | R3 | should_fix | sentence: §5.2; re_analysis: all-class nearest-neighbour search | reader_traceability_reduced → section: Appendix D |
| S16 | One labelled-as-untested paragraph on early flagging at σ ≈ 1 and its cost | SC-28 | minor | text: §7 "Which samples will copy can already be read at σ ≈ 1" | 3 | R3 | consider | sentence: §7 | interpretive_ambiguity_remains → section: §7 |
| S17 | Restrict "by intervention, not only by correlation" to =L and exact→net | — | minor [SEVERITY-SOURCE: letter-fallback] | text: Section 5.3 "by intervention, not only by correlation" | — | DA (minor issue; see Disagreement 4) | consider | sentence: §5.3 | interpretive_ambiguity_remains → section: §5.3 |

## Revision Roadmap *

### Source-traceability checklist

> Immutable source order. This is not a work order. The author records `will_address`, `wont_address` or `not_on_point` later at the separate author-adjudication checkpoint.

- [ ] R1 — obligation `must_fix`: replicate swaps on the 2000-image and second 500-image models with a second latent seed; report between-model spread
- [ ] R2 — obligation `must_fix`: second dataset plus second sampler or flow-matching model; transfer paragraph for latent and text-conditioned diffusion
- [ ] R3 — obligation `must_fix`: sharpen the delta; state the correspondence with posterior concentration; collapse-level comparison per subset size
- [ ] R4 — obligation `must_fix`: demote Theorem 4.1, or state and test a finite-horizon EDM-coordinate bound
- [ ] R5 — obligation `must_fix`: within-recipe or recipe-crossed contrast; qualify memorisation attributions
- [ ] R6 — obligation `must_fix`: restructure to a 9-page main text led by the result figure
- [ ] R7 — obligation `must_fix`: half-landing level as a criterion range plus a threshold-free summary
- [ ] R8 — obligation `must_fix`: subgroup sizes and non-degenerate intervals for the ≥ 97% figure
- [ ] R9 — obligation `must_fix`: release checkpoints and per-sample outputs; report compute
- [ ] R10 — obligation `must_fix`: replace "on every model" with the swapped-model set and its interval
- [ ] R11 — obligation `must_fix`: state the EDM preconditioning effect; null-denoiser control
- [ ] R12 — obligation `must_fix`: restrict the §7 deployer sentence to the exact field or label it as a hypothesis
- [ ] R13 — obligation `must_fix`: disjoint-reference-set and unrelated-network control for the =L clock (DA C1)
- [ ] S1 — obligation `should_fix`: drop or move the loss-certification contribution, with ODE-error positioning
- [ ] S2 — obligation `should_fix`: attach the anonymised companion; appendix lemma for the deferred argument
- [ ] S3 — obligation `should_fix`: one convention-robust abstract figure
- [ ] S4 — obligation `should_fix`: hand-verify the Proposition B.2 hypothesis; conference template
- [ ] S5 — obligation `should_fix`: interpolation caveat and bracketing grid levels
- [ ] S6 — obligation `should_fix`: reference curve in Figure 6b
- [ ] S7 — obligation `consider`: list the robustness script
- [ ] S8 — obligation `consider`: pre-written-prediction framing
- [ ] S9 — obligation `should_fix`: handed-state control
- [ ] S10 — obligation `should_fix`: robustness and scope caveats kept in the main text
- [ ] S11 — obligation `should_fix`: classical stability citations
- [ ] S12 — obligation `should_fix`: disambiguate "collapse"
- [ ] S13 — obligation `consider`: theorem coordinates versus measured quantities
- [ ] S14 — obligation `should_fix`: low-FPR detector evaluation
- [ ] S15 — obligation `should_fix`: map the copy criterion to standard measures
- [ ] S16 — obligation `consider`: early-flagging paragraph
- [ ] S17 — obligation `consider`: restrict the "by intervention" wording

**Machine artifact note.** The closed `revision-roadmap/1.0` JSON core is not emitted here. No block manifest was bound for `proposed_targets[]`, and this synthesis was limited to writing this letter. The table rows above carry every field the core needs except block-level targets. The orchestrator should build the core with `scripts/revision_roadmap.py` against a block manifest.

## Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`
- No deadline, duration or work estimate is inferred.

## Response Letter Instructions

Please respond to every reviewer comment item by item, using `templates/revision_response_template.md`.

**Must include**:
1. A response and revision description for each Required Revision (R1–R13), including an explicit acknowledgement of DA C1 (R13)
2. A response for each Suggested Revision (S1–S17), adopted or with the reason for not adopting
3. Change markup (all changes marked in the revised manuscript)
4. A cross-reference table of new page numbers and paragraphs, including what moved to the appendix under R6

## Closing

We encourage you to consider the reviewers' comments carefully and to submit a substantially revised manuscript. The panel found the two-direction swap a clean, reusable instrument and valued the paper's candour about what its measurements do and do not show. The revision should establish that the model-level findings hold beyond one network, one recipe and one setting, and that the "choice" readout carries information beyond training-set geometry. The revised manuscript will undergo another round of review.

---

## Part 3: Reviewer Report Summary (Appendix)

Full reports: `eic.phase2.md`, `methodology.phase2.md`, `domain.phase2.md`, `perspective.phase2.md`, `da.phase2.md` (with their Phase 1 cards) in this panel directory.

### Journal-Fit Review Report Summary
- Recommendation: Major | Confidence: per-finding 3–5 (no report-level score)
- Key point: The interventional design is attractive and in scope, but the model-level claim rests on too narrow a base (D6 block), the delta is narrow, and the main text is about twice the conference length (D5 warn).

### Reviewer 1 (Methodology) Summary
- Recommendation: Major | Confidence: 4
- Key point: The bookkeeping is sound (AR1–AR5 consistent), but the memorisation contrast is confounded with recipe and no swap number is replicated across models (D1 block). Headline numbers overreach their criteria and subgroups (D3 warn).

### Reviewer 2 (Domain) Summary
- Recommendation: Major | Confidence: 4
- Key point: The theorems checked are correct, but Theorem 4.1 is elementary and untestable as stated, "chosen early" is largely predicted by collapse theory, and EDM preconditioning drives part of the relative-error reading (D2 warn).

### Reviewer 3 (Perspective) Summary
- Recommendation: Major | Confidence: 4
- Key point: Implications are mostly labelled as hypotheses and the detector comparison is fair, but transfer to latent and text-conditioned systems is unaddressed and one deployer sentence overreaches (D4 warn).

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key challenge: The "choice" clock may reflect training-set geometry rather than a decision by the network (C1, VALIDATED as unaddressed; control required). Six Major challenges (M1–M6) are each corroborated by at least one scoring seat.

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Khalil, H. K. (2002) "Nonlinear Systems" | Found in an index |
| R2 | 2 | Lohmiller, W. et al. (1998) "On contraction analysis for non-linear systems" | Found in an index |
| R2 | 3 | Chen, S. et al. (2023) "The probability flow ODE is provably fast" | Found in an index |
| R2 | 4 | Li, G. et al. (2024) "Towards non-asymptotic convergence for diffusion-based generative models" | Title not matched; no DOI or arXiv ID to check |
| R2 | 5 | Sclocchi, A. et al. (2025) "A phase transition in diffusion models reveals the hierarchical nature of data" | Found in an index |
| R2 | 6 | Biroli, G. et al. (2024) "Dynamical regimes of diffusion models" doi:10.1038/s41467-024-54281-3 arXiv:2402.18491 | Found in an index |
| R2 | 7 | Biroli, G. et al. (2023) "Generative diffusion in very large dimensions" arXiv:2306.03518 | Found in an index |
| R2 | 8 | Bonnaire, T. et al. (2025) "Why diffusion models don't memorize: The role of implicit dynamical regularization in training" arXiv:2505.17638 | Found in an index |
| R2 | 9 | Kadkhodaie, Z. et al. (2024) "Generalization in diffusion models arises from geometry-adaptive harmonic representations" | Found in an index |
| R2 | 10 | Karras, T. et al. (2022) "Elucidating the design space of diffusion-based generative models" | Found in an index |
| R3 | 1 | Carlini, N. et al. (2023) "Extracting Training Data from Diffusion Models" arXiv:2301.13188 | Found in an index |
| R3 | 2 | Somepalli, G. et al. (2023) "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models" arXiv:2212.03860 | Found in an index |
| R3 | 3 | Somepalli, G. et al. (2023) "Understanding and Mitigating Copying in Diffusion Models" arXiv:2305.20086 | Found in an index |
| R3 | 4 | Pizzi, E. et al. (2022) "A Self-Supervised Descriptor for Image Copy Detection" arXiv:2202.10261 | Found in an index |
| R3 | 5 | Carlini, N. et al. (2022) "Membership Inference Attacks From First Principles" arXiv:2112.03570 | Found in an index |
| R3 | 6 | Wen, Y. et al. (2024) "Detecting, Explaining, and Mitigating Memorization in Diffusion Models" | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 41 of 41 findings from 5 reviewers: it marked 2 as contradicted, and 3 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Devil's Advocate · M5: D3
  > “EXP-3 is MNIST inpainting with N = 500 and a small U-Net, three seeds” (Appendix E.1, paragraph EXP-2 and EXP-3)
- Reviewer 1 · W12: The state-versus-late-field decomposition is asserted without the control that isolates it
  > “The refutation criterion was a diﬀerence in median d1 between windows with the same σlo” (Section 5.3, paragraph The reverse and window swaps)

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.


## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 2365: ZT (the initials before its parentheses do not spell it)
- Body, line 2366: YT (the initials before its parentheses do not spell it)
- Body, line 2473: LawU (the initials before its parentheses do not spell it)
- Body, line 2477: LawYT (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 1 | Defined after first use | TMLR | 43 |
| Body | 12 | Not defined | CIFAR | 21 |
| Body | 12 | Not defined | EDM | 30 |
| Body | 246 | Not defined | ODE | 2 |
| Body | 264 | Not defined | DDPM | 3 |
| Body | 309 | Not defined | FFHQ | 1 |
| Body | 319 | Not defined | FID | 2 |
| Body | 327 | Not defined | SDE | 1 |
| Body | 343 | Not defined | isPD | 1 |
| Body | 745 | Not defined | EXP | 16 |
| Body | 745 | Not defined | MLP | 4 |
| Body | 746 | Not defined | RK4 | 4 |
| Body | 765 | Not defined | MNIST | 3 |
| Body | 1446 | Not defined | AUC | 22 |
| Body | 1894 | Not defined | RL | 1 |
| Body | 1910 | Not defined | USENIX | 1 |
| Body | 1912 | Defined again | ICLR | 6 |
| Body | 1930 | Not defined | CVF | 3 |
| Body | 1930 | Not defined | IEEE | 3 |
| Body | 1940 | Defined again | ICLR | 6 |
| Body | 1945 | Defined again | ICML | 9 |
| Body | 1955 | Defined again | ICML | 9 |
| Body | 1961 | Defined again | ICML | 9 |
| Body | 1963 | Defined again | ICLR | 6 |
| Body | 1967 | Defined again | CVPR | 3 |
| Body | 1968 | Not defined | PDE | 1 |
| Body | 1975 | Defined again | ICLR | 6 |
| Body | 1984 | Defined again | ICML | 9 |
| Body | 1995 | Defined again | ICML | 9 |
| Body | 1997 | Defined again | ICML | 9 |
| Body | 2001 | Defined again | CVPR | 3 |
| Body | 2009 | Defined again | ICML | 9 |
| Body | 2012 | Defined again | ICLR | 6 |
| Body | 2361 | Not defined | BT | 6 |
| Body | 2396 | Not defined | RT | 2 |
| Body | 2422 | Not defined | kZT | 1 |
| Body | 2473 | Not defined | EV | 1 |
| Body | 2477 | Not defined | EYT | 1 |
| Body | 2747 | Not defined | DK | 1 |
| Body | 2882 | Not defined | VP | 1 |
| Body | 2884 | Not defined | EMA | 1 |
| Body | 4289 | Not defined | SiLU | 1 |
| Body | 4446 | Not defined | SGD | 3 |
