[LEGACY-NO-CONTRACT]
# Verification Review Report

Paper B re-review, NeurIPS track, second re-review round. Round id `paperB-rereview-2026-12-07-neurips`. Phase 2B (claim matching, letter revealed) and decision. Explicit legacy mode (`ARS_RE_REVIEW_LEGACY=1`), three-gate discipline kept. Machine-readable counterpart: `phase2b_traceability.json` in this folder. Its `sidecar` object validates against `shared/contracts/re_review/legacy/v1_0/traceability.schema.json` (checked with `jsonschema`, Draft 2020-12); `legacy_extensions` holds what the schema has no field for.

## Judge Record (#539)

- **Verification judge**: claude-opus-5-5 (session family Claude). Phase 2B runs as the Journal-Fit Reviewer (`EIC` wire label) / synthesizer-function integration call.
- **Round-1 panel provenance**: closed invalid form. Status `invalid`, reason `absent`: the Round-1 carrier was never built, and the builder hash mismatch (pinned `CONTRACT_SHA256` matches no shipped contract) is recorded in `paperB_panel_2026-12-03_neurips/editorial_decision.md`. Artifact SHA-256, normalized-manifest SHA-256 and execution-topology SHA-256 are not available. All six axes are `unknown`.
- **Blind cross-model pass**: not_configured. The run-level same-family disclosure below applies.
- **Pre-committed criteria**: `11a0224c411ffdc2089fd867b2aeeea1514563bf9d2208c2c70a6b2f761f40ef`, the raw-file sha256 of `phase1_precommitment.md`, checked with `sha256sum` before use. **Disclosure:** this Phase-1 file was committed on 2026-12-05 for round `paperB-rereview-2026-12-05-neurips` and is reused unchanged in this round so the yardstick stays the same across rounds. Its internal `round_id` line names the commit round. The legacy Phase-1 output is markdown, so there is no JCS hash. The Phase-2A file (`phase2a_verdicts.md`) sha256 is `dbc6de760cf8d90841f58a1a85f0b306ac69d91caab9e9bd91015c8a33534faf`, also checked before use. Both were read as fenced data.
- **Prompt/rubric surfaces**: `academic-paper-reviewer/references/re_review_mode_protocol.md`, used for: § Three-Gate Orchestration / Phase 2B and its relaxation-boundary table; § Decision Derivation steps 1-3; § Commitment Ledger Verification; § Re-Review Output Format; § Judge Provenance. Archived legacy contract `shared/contracts/re_review/legacy/v1_0/traceability.schema.json`.
- **Reviewer configuration**: `round1_cards_reused`. The target is NeurIPS 2027 (main track), the venue family Round 1 reviewed for; the frozen cards are unchanged.
- **Routing**: `card_mapped`, with the same disclosed deviation as the 12-05 round. Round-1 Source cells (Methodology/Domain/Perspective W<n>) were mapped to R1/R2/R3 through the Round-1 letter's seat key, not the strict §10 token grammar. A strict-grammar replay would give `[ROUTING-DEGRADED: unmapped labels — all items unparsed]`.
- **Apply-report chain**: `not_run_no_reports`. Legacy: the revision was done outside the ARS revision pipeline. The input manifest, the machine-form Revision Roadmap, the author-adjudication sidecar and the revision-evidence bundle are all **absent**; no hash for them is invented. G0 cannot be evaluated in legacy mode and was not applied.
- **Evidence seen by the judge**:
  - Phase 2B: the Phase-1 and Phase-2A artifacts (fenced data); the Response to Reviewers (`paperB_panel_2026-12-03_neurips/revision_response.md`, UNTRUSTED, updated after the 12-05 round with a "Round-2 changes" section); `manuscript_revised.txt` (sha256 `da43a5d9…6e96`, re-checked equal to a fresh `pdftotext -layout` of `submit/B_neurips/main.pdf`, 61 pp); `submit/pdf/B_neurips.pdf` (byte-identical to `submit/B_neurips/main.pdf`); the headers of `submit/B_neurips/main.tex` and `paper_mechanism/main.tex`; `submit/B_neurips/neurips_2026.sty` (footer macros); `paper_theory/main.tex` (paper A; targeted check of the no-atom result for S4); the existence of `scripts/mechanism/paperB_paired_all_levels.py`, `scripts/mechanism/paperB_feature_copies_paired.py`, `results/paperB_rr_20261205/` and `results/paperB_rr_20261206/`; the 12-05 `verification_review_report.md` and `phase2b_traceability.json` (format model and round comparison).
  - Deviations: no Schema 7 machine-form roadmap (the markdown roadmap table was used); no apply reports.
- **Judging budget**: Phase 2B was one integration call of roughly 25 tool calls (about 250k input tokens: protocol, schema, Phase 1/2A, letter, targeted manuscript, source and paper-A checks). It generated no manuscript text.

This verification round ran on the same model family that drove the revisions; over-optimization to this judge's latent biases is possible (Ren et al. 2026, arXiv:2607.13104 §8.1.2).

## Decision

**Major Revision** (`reject_recommended: false`). Fired rule: **B4**, because REV-R1 is PARTIALLY_ADDRESSED with a `must_fix` residual (the footer/venue line and, now checked, part (d)). No gate is pending and no floor applies.

## Changes since the 2026-12-05 round

- **Decision**: Major Revision in both rounds, but the fired rule moved from **B3** (R1 NOT_ADDRESSED) to **B4** (R1 PARTIALLY_ADDRESSED, must_fix residual). The §2 classing sentence (l.117-118) moved R1 up; the footer still blocks it.
- **must_fix**: 8 FULLY / 4 PARTIALLY / 1 NOT → 11 FULLY / 2 PARTIALLY / 0 NOT. R9, R10 and R13 moved to FULLY_ADDRESSED. R7 stays PARTIALLY_ADDRESSED: the appendix now has full paired-interval tables (Tables 20-22), but those tables expose a new part-(c) gap in the main-text sameness wording.
- **should_fix**: 9 FULLY / 6 PARTIALLY / 1 NOT / 1 MADE_WORSE → 10 FULLY / 5 PARTIALLY / 1 NOT / 1 MADE_WORSE. S11 moved to FULLY. S1 (NOT_ADDRESSED) and S4 (MADE_WORSE) are unchanged. should_fix_addressed_rate is 88.2% in both rounds. Consider: S18 moved to FULLY.
- **New issues**: of the 12-05 set, NEW-1, NEW-2 and NEW-4 are resolved; NEW-3 is partly resolved and re-recorded as NEW-6. Two further issues were found: NEW-5 (regression) and NEW-7 (previously missed). Numbering continues from the 12-05 round.
- **Letter**: the S1, S10 and S18 claims that the 12-05 round found unsupported now match the manuscript. New overclaims appear in the round-2 rows (R7, R3, NEW-3); see the Post-letter observations.
- **Yardstick**: the same Phase-1 file (hash above) is used. The verdicts were re-judged afresh at 2A against the current build.

## Revision Response Checklist

No verdict changed between Phase 2A and Phase 2B. The adjustment list is empty, and every final verdict equals its committed 2A verdict. Every letter pointer that could have moved a verdict was followed to the manuscript. None led to manuscript evidence that meets a Phase-1 operationalization the 2A reading had missed, and no letter argument met the bar of an admissible basis (see R1, R7 and S4).

### must_fix — Required Revisions

| Transport ref | Original Review Comment | Author triage | Author's Claim | Response Status | Revision Location | Verified? | Cross-model (#539) | Quality Assessment |
|---|---|---|---|---|---|---|---|---|
| R1 | Resolve the venue/cycle timeline and re-audit prior versus concurrent work | not recorded (no author-adjudication sidecar, legacy) | Target NeurIPS 2027; the 2026 style file is kept until the 2027 one exists. Round 2: §2 classes all cited works, the 2026 preprints included, as prior work; Sesmat et al. gets a sentence. Footer still NeurIPS 2026. | PARTIALLY_ADDRESSED | §2 l.113-114, l.117-118; footer txt l.53; `main.tex` l.6 | 🟡 PARTIAL | not_configured | The claim matches the manuscript. **Part (d), checked now, fails**: the letter names NeurIPS 2027 and the footer names the 40th conference, NeurIPS 2026. The unreleased 2027 style file (a fact) explains (a) and (d) but does not meet them. No admissible basis moves the verdict. The MADE_WORSE discriminator "venue line now contradicts the cycle" was considered and not applied: the line has not changed since Round 1, and a downgrade would also need a scope_correction basis. Residual (must_fix): (a), (d), and the scope of the (b) sentence. |
| R2 | Make the control the primary contribution; public-model equality as expected outcome; emphasis on subset and 2000-image models | not recorded | Done: contributions lead with the test, then the subset models, then "an expected null, checked". | FULLY_ADDRESSED | §1 l.57-67; §2 l.97-104; §4.2 l.188, l.208-211 | ✅ Yes | not_configured | Consistent; the letter's "Section 5.2" is §4.2. |
| R3 | Show the control's bite on prior work or remove correction claims | not recorded | Done, Branch A: Dodson exchange re-run (92.2% against ≤0.2%); Bertrand axis (58% against 58% at t=0.67), "a property of the exact field, not memorisation". | FULLY_ADDRESSED | §4.2 l.247-257; Fig. 3(c); App. F l.1541-1548 | ✅ Yes | not_configured | Branch A met. **Overclaim**: "not memorisation" is not supported at t = 0.83, where Table 21 gives +0.028 [0.004, 0.054]. This is judged under R7(c) and is decision-inert here. |
| R4 | Retitle and reframe the abstract; state dataset and model scope | not recorded | Retitled; abstract names dataset, model, sampler, recipes and scope. | FULLY_ADDRESSED | Title; Abstract l.1-20 | ✅ Yes | not_configured | Consistent. |
| R5 | Connect Theorem 4.1 to data or move it to the appendix | not recorded | Moved unchanged to Appendix A; no longer a contribution; no experiment tests it. | FULLY_ADDRESSED | §1 l.69-71; §3 l.128-131; §5 l.303-305 | ✅ Yes | not_configured | Consistent (Branch B). |
| R6 | Name the recipe difference; scope every contrast; recipe-matched run | not recorded | Done with a recipe-matched 50000-image model; contrast scoped; one run per recipe stated. | FULLY_ADDRESSED | Abstract l.8-20; §4.2 l.199-207; Table 1 | ✅ Yes | not_configured | Consistent. The advisory on training adequacy is still unanswered (decision-inert). |
| R7 | Paired seen-minus-unseen differences with paired intervals and a pre-justified equivalence margin | not recorded | Done: Table 1 Δ with intervals; Tables 20-22 at every level, criterion, axis and model; "the sameness wording is replaced"; 3 of 40 exclusions reported in the appendix; no margin ("adding one now would be post hoc"). | PARTIALLY_ADDRESSED | Table 1 caption; App. F l.1490-1504; Tables 20-22; §5 l.268-270 | 🟡 PARTIAL | not_configured | **Overclaim**: "the sameness wording is replaced" is contradicted by l.49-50 (unrestricted "±0.08"), l.74-75 ("appear equally"), l.96 ("reaches it equally") and l.255-257. The letter itself places the exclusions in the appendix only. The "post hoc" argument was not admitted as a valid_rebuttal, because Phase-1 (b) accepts a margin derived from an external quantity and (c) does not depend on a margin. Residual: should_fix. |
| R8 | State failed pre-stated readings next to Table 3; mark s=5 and landing exploratory | not recorded | Done. | FULLY_ADDRESSED | §4.2 l.171-177; Table 1 caption; §5 l.273-275 | ✅ Yes | not_configured | Consistent. |
| R9 | Reference-subsample variance (five folds); label reference density | not recorded | Done; round 2 adds the density caveat at the fixed hand-over. | FULLY_ADDRESSED | Table 2 rows 1-5; §4.2 l.212-217, l.243-244 | ✅ Yes | not_configured | Consistent. |
| R10 | Per-run values, separate seeds, scoped scaling claim | not recorded | Done; round 2 adds the seeds of the two added models in the Table 1 caption. | FULLY_ADDRESSED | Table 1 caption txt l.252-254; App. E l.1270-1273 | ✅ Yes | not_configured | Consistent. |
| R11 | Discuss disjoint-training-set and reproducibility evidence | not recorded | Done; "all verified on arXiv". | FULLY_ADDRESSED | §2 l.97-104; §4.2 l.210-211 | ✅ Yes | not_configured | Consistent. "Verified on arXiv" is an unverified assertion. |
| R12 | MI baseline; what the swap adds; recommendation as hypothesis | not recorded | Done. | FULLY_ADDRESSED | Broader impact l.497-507; §2 l.110-116 | ✅ Yes | not_configured | Consistent. |
| R13 | Restrict privacy sentences to pixel copies; optional feature-space rerun | not recorded | Done; round 2 adds SSCD paired intervals, and the privacy-facing sentences now report the small feature-space difference. | FULLY_ADDRESSED | Abstract l.12-17; §4.2 l.217-222; App. F l.1528-1536 | ✅ Yes | not_configured | Consistent; the script and result files exist. |

### should_fix — Suggested Revisions

| # | Original Review Comment | Response Status | Notes |
|---|---|---|---|
| S1 | Limit §6 to main-text content or summarise appendix experiments; move a compact Figure 8 panel into the main text | NOT_ADDRESSED | The letter now concedes "not done", which matches the manuscript. The explanation does not count toward the rate. |
| S2 | State-argmax alongside =L in Table 3; say so in the introduction | PARTIALLY_ADDRESSED | The letter says "done", which overstates: there is no Table 1 column and no §1 sentence. Residual: consider. |
| S3 | Seen/unseen half-landing and =L, with paired differences, under all criteria and conventions | PARTIALLY_ADDRESSED | The letter says "done", which overstates: the unseen =L under the geometric-mean convention is missing. Residual: consider. |
| S4 | Upload the companion for the AC; state what is and is not shared | MADE_WORSE | Author explanation: "done differently (author decision): papers A and B are now independent". **Targeted check:** paper A (`paper_theory/main.tex` l.1650-1657, Proposition "Regular learned fields", part (a); proof l.5298-5307) states the same result as B's Lemma B.3. The overlap persists and is now undisclosed. The letter documents independence of citation, not removal of the overlap, so **no scope_correction** applies. |
| S5 | Missing compute; Q8 [Yes]; explicit Q16 | PARTIALLY_ADDRESSED | Consistent. Q8 stays [No]. Residual: should_fix. |
| S6 | Deduplicate the unseen reference and rerun | FULLY_ADDRESSED | -- |
| S7 | Record hand-over distance or run the fixed-handed-state control | FULLY_ADDRESSED | -- |
| S8 | Restrict the 2000-image contribution clause to landing | FULLY_ADDRESSED | -- |
| S9 | Release the subset EDM checkpoints | PARTIALLY_ADDRESSED | The manuscript now says six checkpoints (1.3 GB), but the letter's suggested-revisions row still says "four (0.8 GB)". The letter says the release "still needs author confirmation" while the manuscript states it as a commitment. The location is not named. Residual: consider. |
| S10 | "Nearest-reference agreement" instead of "choice" | FULLY_ADDRESSED | The letter now matches the manuscript. |
| S11 | Rephrase the parameterisation-null attribution | FULLY_ADDRESSED | The letter's "Section 4.3" is §4.2 l.258-260. |
| S13 | Theorem in EDM coordinates or give the coordinate change | FULLY_ADDRESSED | -- |
| S14 | Scope "does not depend on the training set"; resolution; MI reconciliation | PARTIALLY_ADDRESSED | Consistent ("partly"). Residual: consider. |
| S15 | Add phase-transition and Gaussian-score accounts | FULLY_ADDRESSED | The Wang & Vastola arXiv id is still unverified. |
| S16 | Scope broader-impact audit implications | FULLY_ADDRESSED | -- |
| S17 | Threat model; soften dual-use or add TPR at low FPR | FULLY_ADDRESSED | -- |
| S19 | Align checklist item 10 with the broader impact | FULLY_ADDRESSED | -- |

**should_fix_addressed_rate** (over FINAL verdicts) = |{FULLY, PARTIALLY}| / |should_fix| = (10 + 5) / 17 = **15/17 = 88.2%** (≥ 80%).

### consider — Nice to Fix

| # | Original Review Comment | Response Status |
|---|---|---|
| S12 | Class conditioning reduces to the per-class field; move Props 3.1-3.2 and Thm 3.3 to the appendix | FULLY_ADDRESSED |
| S18 | Who can run the audit; k-NN approximation | FULLY_ADDRESSED (the letter now matches the manuscript) |

### Commitment ledger (Kong A1)

This is legacy: there are no `commitment_extracted` lists, so the ledger is derived from explicit commitments in the letter. Commitment outcomes never produce adjustment records.

| Concern | Commitment | Evidence type | fulfillment_status | Rationale / note |
|---|---|---|---|---|
| R1 | Switch the footer to `neurips_2027.sty` once released | prose_edit | not-fulfilled | The 2027 style file is unreleased (stated as fact by the user). A rationale is present. |
| R1 | "All 2026 works are treated as prior work" | prose_edit | partial | Now in §2 l.117-118, but "cited here" does not clearly cover the A.2-only 2026 references. **COMMITMENT_GAP** (advisory): the letter gives no rationale for the blanket form. |
| R7 | A pre-justified equivalence margin | methods_paragraph | explicitly-rejected-with-rationale | "none was fixed in advance; adding one now would be post hoc" |
| S4 | Supply the companion to the AC and state what is shared | prose_edit | explicitly-rejected-with-rationale | "papers A and B are independent (author decision)" |
| S5 | Training wall-clock times; Q8 [Yes] | methods_paragraph | explicitly-rejected-with-rationale | "training wall-clock times are not recorded" |
| S9 | Six checkpoints "will be released with the paper" | prose_edit | partial | They exceed the supplement limit, the location is not named, and the letter says author confirmation is pending. |

The letter's S4 claim about the supplement's contents concerns an input that is not admissible here. It is not entered as a commitment and is unverified.

## New Issues (Discovered During Revision)

This set was frozen at the Phase-2A `[EVIDENCE-COMMITTED]` and is reproduced unchanged. The sidecar carries the records byte-identical. The concrete fixes are in Residual Issues.

| # | Attribution | Severity | Location | Description |
|---|---|---|---|---|
| NEW-5 | regression | minor | App. F l.1491-1495 | Appendix F discloses revision history ("the two models added last, whose first analysis was not kept") and an internal path whose name encodes a December 2026 date (`results/paperB_rr_20261206/PAIRED_ALL.md`) in an anonymous submission. The date adds to the R1 cycle inconsistency. |
| NEW-6 | regression | minor | §1 l.64-65; §5 l.281-282 | Replication is claimed more broadly than it was done. "Every number comes with a paired interval" is not true of Table 1's 'new' and half-landing columns. "The swaps use two latent seeds" holds only for the seen arm of the five original models. (Carried from 12-05 NEW-3.) |
| NEW-7 | previously_missed | minor | §1 l.76-78 against §4.2 l.261-263 | The "not a better detector" comparison is quoted with different numbers in §1 and §4.2. The §1 version (σ = 1.09, AUC 0.988 against 0.983, "at least as well", no interval) is not like-for-like; §4.2 (σ = 0.585, 0.990 against 0.983, Table 8 interval) is. |

Status of the 12-05 new issues: NEW-1 resolved; NEW-2 resolved; NEW-3 partly resolved and continued as NEW-6; NEW-4 resolved.

### Post-letter observations (decision-inert; next-round seed)

1. **R1(d) outcome.** The letter names **NeurIPS 2027** (header "Target", EIC Q1), and the footer (txt l.53) prints "Submitted to 40th Conference on Neural Information Processing Systems (NeurIPS 2026)". **(d) fails.** The authors target NeurIPS 2027, and `neurips_2027.sty` has not been released, so the build uses `neurips_2026.sty`. That is an external, time-bound block on (a) and (d). It does not soften the verdict: until the 2027 style file exists, R1 cannot be FULLY_ADDRESSED and the decision cannot fall below Major Revision.
2. **R1, what the manuscript can do now and what must wait.**
   - *Now:* scope the classing sentence to the whole paper, Appendix A.2 included, and optionally name the 2026 works; remove the dated internal path (NEW-5).
   - *Not a fix:* a non-footer venue statement, such as a title-page footnote naming NeurIPS 2027. It would make the PDF name two cycles, and (a) asks for a single cycle in the footer/venue line. The venue belongs in the letter.
   - *Author decision:* redefining `\@neuripsyear`/`\@neuripsordinal` in the preamble would change the footer text now, but it relabels an outdated template. It is at most an internal-draft measure, and the submitted PDF must use the official 2027 file.
   - *Must wait:* swapping in `neurips_2027.sty` and re-checking the page limit and checklist against it.
3. **S4.** Paper A's Proposition "Regular learned fields"(a) is B's Lemma B.3. Independence of citation does not remove the overlap. The NeurIPS 2027 dual-submission policy is not yet published; check it when the CFP appears.
4. **Letter overclaims**:
   - R7: "the sameness wording is replaced".
   - R3: "property of the exact field, not memorisation".
   - NEW-3 row: "paired intervals with every number".
   - S2 and S3 are marked "done", but both are partial.
   - R11/S15: "all verified on arXiv".
5. **Letter staleness**:
   - The header still reads "Revision Date: 2026-12-03".
   - It says "60 pages", but the build has 61.
   - The gates stop at 2026-12-05, although Tables 20-22 were added on 2026-12-06.
   - S11 is cited as "Section 4.3".
   - The S9 row still says "four (0.8 GB)".
6. **R7 margin route** (author decision). Example: 25% of the 2000-image model's +0.266 gap is 0.067. The public-model landing intervals +0.040 [0.006, 0.074] and [−0.004, 0.096] would fall partly outside it, so the margin result must be reported whichever way it falls.
7. **S9.** The letter says the release is unconfirmed, but the manuscript commits to it.
8. **R6.** The training adequacy of the recipe-matched model is still not characterised.
9. **Unverified gate claims** in the letter ("950 passed / 0 failed", supplement contents). They were not needed for any verdict.

## Decision Rationale

**Step 1, gates.**
- G0 is not evaluable in legacy mode: the manifest is absent. This is recorded, not invented.
- G1 passes: no row has `final_verdict != phase2a_verdict`, and the adjustment list is empty.
- G2: nothing is pending. There are no dissents, no cross-model rows (not configured), no escalation exceptions, no reapplications and no pending rebuttal upgrades.

**Step 2, base decision (first match).**
- B1 does not fire: no must_fix item is MADE_WORSE, and the regressions (NEW-5, NEW-6) are minor.
- B2 does not fire: 0 of 13 must_fix items are NOT_ADDRESSED or MADE_WORSE.
- B3 does not fire: no must_fix item is NOT_ADDRESSED, MADE_WORSE or CANNOT_VERIFY, and there is no major regression.
- **B4 fires** on REV-R1, which is PARTIALLY_ADDRESSED with `residual_obligation_class: must_fix`. Base: **Major Revision**, without `reject_recommended`.

**Step 3, floors.** There are no approved escalation exceptions, so the decision state is **Major Revision**.

Context, which does not change the decision:
- The Major comes from R1 alone, and within R1 from the footer/venue line: parts (a) and (d).
- If R1 were fully addressed, the first match would be **B5 → Minor Revision**. The B5 triggers are the R7 should_fix residual, the S4 should_fix MADE_WORSE, and the minor regressions NEW-5 and NEW-6.
- Accept (B6) would also need R7 FULLY_ADDRESSED, S4 no longer MADE_WORSE, and no regression-attributed new issue.
- should_fix_addressed_rate is 88.2%, which does not trigger B5 on its own.

## Residual Issues (If Any)

These are listed in order of decision weight. [A] marks an item that needs an author decision, new information or compute. [M] marks a mechanical text edit.

1. **R1 (must_fix; drives the Major).**
   - [A, external] Swap in `neurips_2027.sty` as soon as it is released (`paper_mechanism/main.tex` l.25-27 carries the instruction), then re-check the page limit and checklist against it.
   - [M] Scope l.117-118 to the whole paper, for example: "All works cited in this paper, including the 2026 preprints in Section 2 and Appendix A.2, appeared before this submission and are treated as prior work."
   - [A] Decide whether internal drafts relabel the footer through a preamble override. It is not a fix for the submitted PDF.
   - [A] Until the 2027 style file exists, the user may record (a)/(d) at the Stage-3' checkpoint as an acknowledged, time-bound limitation. This report does not book it.
2. **R7 (should_fix residual).**
   - [M] Restrict l.49-50 to =L: "every paired difference in =L lies within ±0.08".
   - [M] Replace "appear equally for unseen images" at l.74-75 with, for example, "appear almost as often for unseen images (58% against 58% at t = 0.67; 96% against 93% at t = 0.83)".
   - [M] Change l.96 "reaches it equally" to "reaches it at the same level, within the resolution of the comparison".
   - [M] Change l.255-257 to "largely a property of the exact field near any dense image set; a seen-higher difference of a few points remains (Appendix F)".
   - [M] Add one main-text sentence in §4.2 or §5: "Without multiplicity correction, 3 of the 40 level-wise public-model intervals exclude 0, all positive landing-share differences of at most +0.04 (Appendix F)."
   - [M] Add the half-landing ratio interval to Table 1 (the values are in Table 22).
   - [A] FULLY_ADDRESSED also needs (b): a margin derived from an external quantity (see observation 6), with the result reported either way. Otherwise the item stays PARTIALLY_ADDRESSED.
3. **S4 (should_fix, MADE_WORSE; B5 trigger).** [A] Choose one:
   - (i) restore a neutral disclosure, for example "Lemma B.3 also appears in an anonymous concurrent submission, supplied to the AC; nothing else is shared", and supply that submission;
   - (ii) remove the overlap at the source, either by replacing B's proof of Lemma B.3 with a citation to a standard ODE-flow reference or by dropping part (a) from paper A. Then say nothing is shared.
   Option (ii) fits the stated independence decision.
4. **NEW-5 (minor regression).** [M] Delete "whose first analysis was not kept" and the `results/paperB_rr_20261206/` path. Refer to "the supplementary file PAIRED_ALL.md" instead.
5. **NEW-6 (minor regression).**
   - [M] Change bullet 2 to "The differences in Table 1 come with paired intervals; the 500- and 2000-image models have two training runs each; a second latent seed (seen arm, five models) is in Appendix F".
   - [M] Change §5 l.281-282 to "The swaps use one latent seed and 500 samples per model; a second seed for the seen arm of five models is in Appendix F".
6. **S1 (should_fix, NOT_ADDRESSED).** [A] Choose the layout. Either cut §5 l.290-298 to main-text content, or add a two-sentence summary of EXP-1, the d ≤ 10 problems and inpainting to the main text, or add a compact posterior-concentration inset.
7. **S5 (should_fix residual).** [A] Give GPU-hour estimates with their basis for the subset models, the synthetic and U-Net runs, and the 50000-image subset-recipe model, then answer Q8 [Yes]. Otherwise keep [No] as an acknowledged limitation.
8. **NEW-7 (previously missed, decision-inert).** [M] Use the like-for-like §4.2 numbers in §1 l.76-78: "at σ = 0.585 (AUC 0.990 against 0.983 for the late contraction; paired interval in Table 8)".
9. **Consider residuals.**
   - S2: [M] add a state-argmax column to Table 1 and one §1 sentence; the numbers are in App. F.
   - S3: [A, small compute] give the unseen =L under the geometric-mean convention and its paired difference.
   - S9: [A] confirm the release and name an anonymised location, or revert the sentence.
   - S14: [M] add one sentence noting that published MI signals on CIFAR-10 diffusion models use a per-record loss readout, or lie below the stated resolution.
10. **Carried advisories.**
    - R11: [M] in A.2 l.630-632, attribute "disjoint halves" to Kadkhodaie et al. only.
    - S15: [A] run a citation check on the Wang & Vastola arXiv identifier.
    - R6: [A, compute] add a sample-quality or convergence check for the recipe-matched model.
    - R3: [M] reconcile A.2's "not a like-for-like comparison" with the main-text reading.
11. **Response letter.** [M] Update it to the 61-page build dated 2026-12-06 or later, and add a gates line for that build.
    - Correct the R7 "sameness wording is replaced", the R3 "not memorisation" and the NEW-3 "every number" claims.
    - Mark S2 and S3 as partial.
    - Fix the S9 row (six checkpoints, 1.3 GB) and the S11 location.

[MATRIX-COMMITTED]
