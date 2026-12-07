[LEGACY-NO-CONTRACT]
# Verification Review Report

Paper A re-review, ICML 2027 main track. Round id `paperA-rereview-2026-12-07-icml`. Phase 2B (claim matching, letter revealed) and decision. Explicit legacy mode (`ARS_RE_REVIEW_LEGACY=1`), three-gate discipline kept. Machine-readable counterpart: `phase2b_traceability.json` in this folder. Its `sidecar` object validates against `shared/contracts/re_review/legacy/v1_0/traceability.schema.json` (0 errors, jsonschema Draft 2020-12); `legacy_extensions` holds what the schema has no field for.

## Judge Record (#539)

- **Verification judge**: claude-opus-5-5 (session family Claude). Phase 2B runs as the Journal-Fit Reviewer (`EIC` wire label) / synthesizer-function integration call.
- **Round-1 panel provenance**: valid. Artifact `docs/review/paperA_panel_2026-12-05_icml/panel_provenance.json` (`review-panel-provenance/1.0`, carrier `provenance_carrier.json`, `review-panel-provenance-carrier/1.0`).
  - Raw `artifact_sha256` `b6a1935162c044c00a76b5a48727364d1471200f33560d14ce5081453baf8e70`, recomputed and matching.
  - `normalized_manifest_sha256` `a3bfefb8cd78955b64af985becf2c02e5b3ede54303e3e8da31f4bf3f55e3aa6`.
  - `execution_topology_sha256` `ba4de2cf08761c7f478a4d22252e1c234f07e2b96cfc887197ff296a1c11b059`.
  - Replay validation, run at this phase: `review_panel_provenance.py validate` PASS; `validate-carrier --artifact-root <panel dir>` PASS.
  - Six axes: role_separated **true**; fresh_context **true** (scope `within_panel_attempt_only`); blind_to_peer_outputs **true**; model_family_distinct **false**; provider_distinct **false**; human_distinct **false**. Independence claim: `not_computed_from_personas`.
  - All five Round-1 seats (EIC, R1, R2, R3, DA) were model seats of family `claude`, provider `anthropic`. Round-1 disclosure (reason `same_model_family`): "All model-executed review seats used one model family; role separation does not remove correlated-error risk." Round-1 decision: Major Revision (rule F2), single-family, cross-model Step 4b not executed.
- **Blind cross-model pass**: not_configured. The run-level same-family disclosure below applies.
- **Pre-committed criteria**: `fb7363c5ae912aa96ed9cc525ac243feb56ea2e723c740ed0e7b5def8d39758d`, the raw-file sha256 of `phase1_precommitment.md`, checked with `sha256sum` before use (legacy: markdown, no JCS hash). The Phase-2A file `phase2a_verdicts.md` has sha256 `8ffd62e4a47bf7070c27bec50bacc349ca7224213cc8b7c7202d115a12ae39b8`, also checked before use. Both match the dispatch; both were read as fenced data.
- **Prompt/rubric surfaces**: `academic-paper-reviewer/references/re_review_mode_protocol.md`, used for § Phase 2B and its relaxation-boundary table, § Decision Derivation, § Commitment Ledger Verification, § Re-Review Output Format and § Judge Provenance. Archived legacy contract `shared/contracts/re_review/legacy/v1_0/traceability.schema.json`.
- **Reviewer configuration**: `round1_cards_reused` (ICML 2027 main track, unchanged).
- **Routing**: `card_mapped`. The strict §10 grammar was applied as written at Phase 1. R6 and R7 are DA-only and route to EIC.
- **Apply-report chain**: `not_run_no_reports`. This is legacy: there are no patches or apply reports. The input manifest, the machine-form roadmap, the author-adjudication sidecar and the revision-evidence bundle are **absent**, and no hash for them is invented. G0 cannot be evaluated in legacy mode and was not applied. The legacy synthesis checker was not run, because its required inputs do not exist.
- **Evidence seen by the judge**:
  - Phase 2B inputs: the Phase-1 and Phase-2A artifacts (fenced data) and the Response to Reviewers (`paperA_panel_2026-12-05_icml/revision_response.md`, UNTRUSTED).
  - Targeted checks: `manuscript_revised.txt` (byte-identical to `pdftotext -layout` of `submit/A_icml/main.pdf`, 86 pp, built 2026-12-07 08:19); `manuscript_original.txt`; `submit/A_icml/main.tex`; `paper_theory/main.tex` (only to locate sentences); `scripts/experiments/paperA_sscd_threshold.py` and `paperA_e7_offsupport_sscd.py`; `results/paperA_sscd_threshold_20261206/summary.json` and `results/paperA_e7_20261203/offsupport_sscd/{per_sample.npz,summary.json}`; `submit/build.py`; a listing of `submit/supp_A`; the Round-1 `editorial_decision.md` and provenance files.
  - Deviations: the Revision Roadmap was used as the markdown table, since there is no Schema 7 machine form, and there are no apply reports.
- **Judging budget**: one integration call of roughly 40 tool calls (about 250k input tokens: protocol, schema, Phase 1/2A, letter, targeted manuscript, script and result checks, and one recomputation of the SSCD statistic). It generated no manuscript text.

This verification round ran on the same model family that drove the revisions; over-optimization to this judge's latent biases is possible (Ren et al. 2026, arXiv:2607.13104 §8.1.2).

## Decision

**Minor Revision** (`reject_recommended: false`). Fired rule: **B5**, because there are four `regression`-attributed new issues of severity minor (NEW-1 to NEW-4). No gate is pending, no floor applies, and no must_fix item is short of FULLY_ADDRESSED.

## Revision Response Checklist

No verdict changed between Phase 2A and Phase 2B. The adjustment list is empty, and every final verdict equals its committed 2A verdict, so G1 passes. Each letter claim that could have moved a verdict was followed to the manuscript. None led to manuscript evidence satisfying a Phase-1 operationalization that 2A had missed, and no claim is a rebuttal on the merits. The letter's one under-claim (S17 "partly") cannot lower a verdict: no `scope_correction` applies, because 2A applied the correct target, whose B-value part is optional.

**Letter overclaims** (the letter says "done", but the committed 2A verdict is PARTIALLY_ADDRESSED; each was re-checked at 2B and confirmed): S4, S8, S10, S11, S16. The letter's preamble ("No theorem statement or proof was changed") is also inaccurate (see S5).

### must_fix — Required Revisions

| Transport ref | Original Review Comment | Author triage | Author's Claim | Response Status | Revision Location | Verified? | Cross-model (#539) | Quality Assessment |
|---|---|---|---|---|---|---|---|---|
| R1 | Significance case for the positive-prior regime; main-text summary of Thm B.7 for shared labels | not recorded (legacy) | Done. New intro paragraph gives the reason, with no worst-case ordering. It says the results do not show that shared-label CFG only reweights, summarises B.7, and gives the soft-label counterpart. The abstract and conclusion match. | FULLY_ADDRESSED | Abstract l.036-039; §1 l.082-095; Table 1 caption l.110 | ✅ Yes | not_configured | Claim consistent; the soft-label-counterpart sentence is at l.094-095. Adequately addressed. |
| R2 | One consolidated statement of what transfers to trained samplers given Prop. D.1 and Table 2 | not recorded (legacy) | Done. "What transfers to trained samplers" replaces "What this means in practice"; §6, §7 and §9 match. | FULLY_ADDRESSED | §1 l.100-107, l.133-142; §9 l.435-438 | ✅ Yes | not_configured | Claim consistent; the ε⁻² Lipschitz sentence is at l.133-134. The rename left a dangling A.1 pointer (NEW-3), which the letter does not mention. |
| R3 | Main-text self-containment: Thm 5.2(a)/(c), (S1)/(S2), Cor. C.13, notation box, one in-text table | not recorded (legacy) | Done. Notation box, compact Thm 5.1/5.2, Cor. C.13 and in-text Table 3. "Main body ends on p8 (A_icml 84 pp)." | FULLY_ADDRESSED | §5 l.193-261, l.356-365; Table 3; p8 l.438 | ✅ Yes | not_configured | Claim consistent on content. The letter's build data is stale: the reviewed build has 86 pp. The main body still ends on page 8. |
| R4 | Scope the "only intervention in this map" headline against Table 1's endpoint-noise row | not recorded (legacy) | Done. The class is defined once and used throughout; endpoint noise is marked "Outside the class". | FULLY_ADDRESSED | Abstract l.015-020; Contr. 1 l.100-106; §9 l.426-429; Table 1 l.112-130 | ✅ Yes | not_configured | Claim consistent. Adequately addressed. |
| R5 | Remove or justify "worst-case reference" | not recorded (legacy) | Done. Now "idealised, memorising-limit reference" plus a no-ordering sentence (§1, A.1). | FULLY_ADDRESSED | §1 l.035-039; App. A.1 l.796-798 | ✅ Yes | not_configured | Claim consistent (Branch A). |
| R6 | Restate the headline mechanism as the sign rule on three or more fields | not recorded (legacy) | Done on all five surfaces. The conjunction and some negative-prompt recipes qualify, and 0.316 is named. | FULLY_ADDRESSED | Abstract l.025-033; Contr. 1; Fig. 3; §5.5 l.365-368; §9; Impact l.459-462 | ✅ Yes | not_configured | Claim consistent. §9 lost its "two-atom" qualifier (NEW-1), which the letter does not mention. |
| R7 | Correct the App. A.1 gloss on conditions that conflict at a tie | not recorded (legacy) | Done. Bullet renamed; the conflict reading is restricted to the conjunction; the same-direction recipe is added. | FULLY_ADDRESSED | App. A.1 l.801-806; §5.5 l.322-326 | ✅ Yes | not_configured | Claim consistent. |

### should_fix — Suggested Revisions

| # | Original Review Comment | Author's claim | Response Status | Notes |
|---|---|---|---|---|
| S1 | Rewrite the abstract for general readers; drop appendix theorem numbers | partly | PARTIALLY_ADDRESSED | Consistent with 2A. "Hyperbolic profile" and "intermediate prior log-odds" are still unglossed, and the threshold is not the lead result. Residual: consider. |
| S2 | Delimit the schedule novelty in Contribution 3 | done | FULLY_ADDRESSED | Consistent. |
| S3 | Exact threshold limited to two-atom/symmetric cases | done (fold case not attempted) | FULLY_ADDRESSED | Consistent; the fold case is optional. See NEW-1 and NEW-2 for new overstatements outside the S3 surfaces. |
| S4 | Relabel the RK4 stress test as a sanity check | done ("listed after the checks that could fail") | PARTIALLY_ADDRESSED | **Overclaim.** The RK4 sentence is the last sentence *of* the paragraph that opens "Exact fields. The checks that could fail are these." (l.415-437). It is not placed after that list. Residual: consider. |
| S5 | Explicit constants in the Lyapunov–Perron step of Thm 5.4 | done | FULLY_ADDRESSED | Consistent; 2A checked the mathematics. However, the letter's preamble "No theorem statement or proof was changed" is false for the proof: C.7 Steps 4–5 were rewritten, and Ccut, K0 and CN do not occur in the original. The statement is unchanged. |
| S6 | Mark the near-threshold law as formal | done | FULLY_ADDRESSED | Consistent. Advisory: the in-graphic panel title "(b) The blend starts linearly at wc" is still assertive. |
| S7 | Say which §7 checks could fail | done | FULLY_ADDRESSED | Consistent. |
| S8 | Reproducibility: orientation, d = 8/32 script, partial check, archive paths | done | PARTIALLY_ADDRESSED | **Overclaim.** (a)–(d) are present, and `supp_A` ships the new results folders and scripts (checked). But App. F.2 l.4064-4066 still says the triangle and simplex atoms "come from a singular value decomposition that linear-algebra libraries may return rotated", which contradicts the closed-form construction at l.4187-4191. The letter's "Table 14" and "Table 9" are now Tables 15 and 10. Residual: consider. |
| S9 | Qualify "decides" in the abstract | done | FULLY_ADDRESSED | Consistent. |
| S10 | Label Prop. D.1(a) as standard (with citation); recentre Contribution 4 | done ("No DiPerna–Lions citation added (not in refs.bib)") | PARTIALLY_ADDRESSED | **Overclaim in the status label**: the letter itself concedes the residual. "Not in refs.bib" is not a rebuttal on the merits, since the criterion accepts any ODE/transport text and Hartman (2002) is already in the bibliography (txt l.751; cited at l.1332). Residual: consider. |
| S11 | "Analogous to" a spurious attractor, with the differences stated | done ("Contribution 4, §3 Terms, Table 3") | PARTIALLY_ADDRESSED | **Overclaim.** §3 Terms (txt l.254) says only "but of the exact field". The second difference (a signed combination is needed) appears only in the glossary, which is Table 4, not Table 3. Residual: consider. |
| S13 | Correct the Benton et al. necessity attribution | done | FULLY_ADDRESSED | Consistent. |
| S15 | Off-support and SSCD blend-like result in the main text | done | FULLY_ADDRESSED | Consistent with the criterion. The definition of 0.170 inherits NEW-4, and the pointer "(appendix Table 10)" does not hold the 0.170, which is in the F.1 text. |
| S16 | Drop fixed-step sampling as mitigation; cite both F.2 outcomes | done ("§1, App A.1 and Impact Statement cite both outcomes (... a rounding effect ...)") | PARTIALLY_ADDRESSED | **Overclaim in part.** "A rounding effect" appears only in App. A.1 (l.810) and F.2. §1 (l.140-142) and the Impact Statement (l.479-482) name the coding but not the floating-point dependence. Residual: consider. |
| S17 | Deployed settings inside and outside the regime; B for CIFAR-10 if possible | partly (B not computed) | FULLY_ADDRESSED | The letter under-claims. The B value is optional, so 2A stands and there is no downgrade basis. COMMITMENT_GAP advisory: no reason is given for not computing B. |
| S18 | Extraction criteria and midpoints | done | FULLY_ADDRESSED | Consistent (97% matches F.1). |
| S21 | Regenerate Table 9 with the kept script | done | FULLY_ADDRESSED | Consistent (now Table 10); script and results are shipped in `supp_A`. |

`should_fix_addressed_rate` = 17/17 = **100%**. All six PARTIALLY_ADDRESSED residuals are graded `consider`.

### consider — Nice to Fix

| # | Original Review Comment | Response Status |
|---|---|---|
| S12 | Hopfield mixture-state and associative-memory references | FULLY_ADDRESSED |
| S14 | Bayes-composed target clause in the product-of-experts contrast | FULLY_ADDRESSED |
| S19 | Euclidean recovery rate and clustering step | FULLY_ADDRESSED |
| S20 | SSCD threshold sweep or calibration | FULLY_ADDRESSED. The numbers were verified by recomputation, but the paragraph exposes NEW-4. |
| S22 | Scope the reading of the CIFAR-10 blends in Fig. 1(d) | FULLY_ADDRESSED |

### Commitment ledger (Kong A1)

This is legacy: there are no `commitment_extracted` lists, so the ledger is derived from the letter's explicit commitments and declines.

| Concern | Commitment | Evidence type | Status | Rationale / note |
|---|---|---|---|---|
| S3 | Prove the fold case (optional) | new_section | explicitly-rejected-with-rationale | "author's decision (not attempted)" |
| S10 | Cite a source for Prop. D.1(a) | new_citation | explicitly-rejected-with-rationale | "not in refs.bib". This is weak: Hartman (2002) is in the bibliography. |
| S17 | B for the CIFAR-10 bandwidths (optional) | discussion_paragraph | not-fulfilled | **COMMITMENT_GAP** (advisory): no rationale given |
| seat minor | Liu & Zuazua v1-title note in refs.bib | prose_edit | not-fulfilled | "author to confirm against arXiv v1" |
| seat minor | AI-use statement placement | prose_edit | not-fulfilled | "ICML 2027 call not checked" |
| S8(d) | build.py ships every named results/ folder and fails the build if one is missing | other | fulfilled | EVIDENCE_TYPE_UNSPECIFIED advisory. Checked: `submit/build.py` l.450-462 raises on a missing folder, and `supp_A/results` holds the four new folders. |

## New Issues (Discovered During Revision)

These are carried frozen from Phase 2A (`[EVIDENCE-COMMITTED]`); the sidecar holds the records whole.

| # | Attribution | Severity | Location | Description |
|---|---|---|---|---|
| NEW-1 | regression | minor | §9 l.430-432 | §9 drops the "two-atom" qualifier: "the conjunction blends exactly when w > wc (7)". Elsewhere the threshold is exact only for two atoms and symmetric configurations. |
| NEW-2 | regression | minor | Contribution 2 l.076-078 | "...exactly above wc = 1/sinh²B, in every training set (Thm. 5.3, Cor. C.13)" drops C.13's hypotheses: nn(z) = {a, b} and restricted log-odds ±B, 0. |
| NEW-3 | regression | minor | App. A.1 l.764-765 | A.1 "expands the paragraph 'What this means in practice' of Section 1", but that paragraph is now "What transfers to trained samplers". |
| NEW-4 | regression | minor | App. F.1 l.3814-3815, l.3824-3825; §7 l.405-406 | The SSCD "blend-like" share is defined without its cosine-threshold condition but is reported as threshold-dependent. |

### NEW-4 verified at Phase 2B: confirmed, a definitional inconsistency rather than a computational error

I recomputed the statistic from the stored per-sample cosines (`results/paperA_e7_20261203/offsupport_sscd/per_sample.npz`, off-support samples pooled over seeds 0–2; n = 389 at h = 4 and n = 622 at h = 6):

| Statistic over off-support samples | h = 4 | h = 6 |
|---|---|---|
| cos(sample, pair average) > max endpoint cosine, **no threshold** (the definition the text states) | **0.290** | **0.318** |
| same, AND cos(sample, pair average) > 0.3 | 0.280 | 0.310 |
| same, AND > **0.5** (what both scripts count) | **0.1697** | **0.1704** |
| same, AND > **0.6081** (pooled 99% held-out quantile) | **0.0823** | **0.0772** |
| on-support, any of the above | ≤ 0.0005 | 0 |

- **What is consistent.** Every reported number matches the code and `summary.json`: 0.170 at 0.5, 0.082/0.077 at 0.608, and the sweep. Both `paperA_e7_offsupport_sscd.py` (`mid_gt_endpoint_and_copy`) and `paperA_sscd_threshold.py` (`shares()`: `(mid > c) & (mid > end)`) count the same conditional statistic. The 0.608 threshold is the pooled 99% quantile (per-draw 0.593–0.615), as stated.
- **What is inconsistent.** The prose defines the 0.170 as "the share of samples that are nearer in feature space to the pair's pixel average than to either endpoint" (F.1 l.3814-3815; §7 l.405-406 "nearer in SSCD feature space to a pair average than to either image"). That definition has no threshold, so it cannot change with c. Yet the calibration paragraph reports "the share nearer the pair's pixel average than either endpoint" as 0.082/0.077 at c = 0.608 (l.3824-3825). Under the stated definition the value would be 0.290/0.318 at every c. So the same verbal quantity takes three values in the paper's own terms. The script docstring has the correct definition ("nearer the pixel average of their pair than either endpoint **and above c**"). The downstream gloss "about one in six looks more like a blend of two" (F.1 l.3817; App. A.1 bullet, main.tex l.434) is also threshold-specific: without the threshold it is nearer one in three.
- **Fix.** Make the definition carry the threshold wherever the statistic appears: F.1 l.3814-3817, F.1 l.3824-3825, §7 l.405-406, and the A.1 "one in six" bullet. Suggested wording: "the share of off-support samples whose cosine to the pair's pixel average exceeds the copy threshold (0.5) and exceeds their cosine to either endpoint is 0.170 ...", with "at the 99% quantile, 0.608, this share is 0.082 and 0.077". Optionally add the threshold-free share (0.29/0.32) so that readers see the 0.5-conditional figure is the conservative one. Make the same edit in `paper_theory/main.tex` (l.1742, l.479, l.5547-5550, l.5559) and `submit/A_icml/main.tex` (l.1682, l.434, l.5467-5470, l.5479). No rerun is needed.

### Post-letter observations (decision-inert; next-round seed)

- The letter's preamble claims that no proof was changed, but App. C.7 Steps 4–5 were rewritten under S5. Correct the preamble before the letter is reused.
- The letter describes the 2026-12-05 build (84 pp; Tables 9, 14; "Table 3 (notation)"). The reviewed build is that of 2026-12-07 (86 pp; Tables 10, 15, 4).
- The Round-1 letter asked for change markup and a page/line cross-reference that separates pages 1–8 from the appendix. The response gives section names only.
- The letter does not mention NEW-1, NEW-2 or NEW-3. The same sentences are in `paper_theory/main.tex` (l.310, l.385, l.465, l.1983), so the fixes must go to every layout.
- The A_iclr page overrun reported in the letter is out of scope: paper A targets ICML.
- Spot-checked seat minor items that the letter claims are done: Fig. 1 "w = 2wc = 2.32" (txt l.85) and the autoguidance note in Table 1 (txt l.137) are present.

## Decision Rationale

- **Step 1 (gates).**
  - G0: not evaluable in legacy mode and not applied.
  - G1: passes (0 silent changes, 0 adjustments).
  - G2: nothing pending (no dissents, cross-model rows, escalations, reapplications or pending rebuttal upgrades).
- **Step 2 (base decision, first match).**
  - B1: no. There is no must_fix MADE_WORSE and no critical regression.
  - B2: no. 0/7 must_fix items are in {NOT_ADDRESSED, MADE_WORSE}.
  - B3: no. No must_fix item is NOT_ADDRESSED, MADE_WORSE or CANNOT_VERIFY, and no regression is major.
  - B4: no. No PARTIALLY_ADDRESSED item carries a must_fix residual.
  - **B5: fires.** There are `regression`-attributed new issues of severity minor (NEW-1 to NEW-4). The other B5 clauses do not fire: there is no must_fix PARTIALLY_ADDRESSED, the rate is 100% (not under 80%), and there is no should_fix MADE_WORSE.
- **Step 3 (floors).** None; there are no approved escalation exceptions.
- **Result.** `decision_state: Minor Revision`, `reject_recommended: false`.

Counterfactual, for the author: every must_fix item is FULLY_ADDRESSED, and the six should_fix partials carry only consider residuals. Fixing the four minor regressions would therefore leave the paper at B6 (Accept) on the next verification. The decision is down from Round 1's Major Revision (F2). Both rounds are single-family, and this round is not blind to the revision's own model family; see the Judge Record.

## Residual Issues (If Any)

These are the remaining fixes, in priority order. Items 1–4 are the decision-driving regressions. The others are consider-level residuals that can be fixed or recorded as Acknowledged Limitations.

1. **NEW-4 (SSCD definition).** Add "and above the copy threshold" to the definition of the blend-like share in F.1 (l.3814-3817 and l.3824-3825), §7 (l.405-406) and the A.1 "one in six" bullet, in both layouts. Optionally report the threshold-free 0.29/0.32. In §7, point to App. F.1 rather than Table 10 for 0.170.
2. **NEW-2 (Contribution 2).** Restore Cor. C.13's hypotheses: "at a tie whose nearest training examples are the two (restricted log-odds ±B, 0)", or drop "in every training set".
3. **NEW-1 (§9).** Restore "the two-atom conjunction blends exactly when w > wc".
4. **NEW-3 (App. A.1 l.764-765).** Repoint the reference to "What transfers to trained samplers", and consider renaming A.1's own heading.
5. **S8.** Delete or correct the stale App. F.2 sentence at l.4064-4066 about SVD-rotated triangle and simplex atoms.
6. **S4.** Move the RK4 sentence out of the "checks that could fail" paragraph, for example into its own sentence after it, or drop it from the main text.
7. **S11.** Add "and only under a signed combination of fields" to the §3 Terms sentence, or drop the analogy there and point to Table 4.
8. **S10.** Cite Hartman (2002), already in the bibliography, or DiPerna–Lions at the App. D "standard property" sentence.
9. **S16.** Add a few words to §1 or the Impact Statement saying that the RK4 outcome is a floating-point (rounding) effect of the coding.
10. **S1.** Gloss "hyperbolic profile" and "intermediate prior log-odds" in the abstract.
11. **Housekeeping (no decision effect).**
    - Change the Fig. 2(b) in-graphic title to say "formally".
    - Correct the letter preamble about proofs and update the build and table numbers in the letter.
    - Give the optional S17 B value or a one-line reason.
    - Resolve the two open seat-minor items: the Liu & Zuazua v1 title and the AI-use placement under the ICML 2027 call.

[MATRIX-COMMITTED]
