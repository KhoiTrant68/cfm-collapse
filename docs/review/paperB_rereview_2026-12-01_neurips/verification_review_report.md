[LEGACY-NO-CONTRACT]

# Verification Review Report: paper B, NeurIPS 2026 version (2026-12-01)

## Judge Record (#539)

- **Verification judge**: Claude Opus 5.5 (the session model). Two fresh subagents of the same model judged the items: one took R1–R13, the other S1–S17 plus a new-issue scan. Neither saw the other's output or the session's own view of the revision.
- **Round-1 panel provenance**: `docs/review/paperB_panel_2026-12-01_mlconf/` (provenance builder failed in Round 1 on a contract-sha mismatch, disclosed there); all axes `unknown` here.
- **Blind cross-model pass**: not_configured.
- **Pre-committed criteria**: none (legacy — no contract). Items were judged against the Round-1 acceptance criteria as written in `round1_roadmap.md`.
- **Prompt/rubric surfaces**: `academic-paper-reviewer/references/re_review_mode_protocol.md` § Legacy Mode and § Re-Review Output Format.
- **Reviewer configuration**: `round1_cards_reused` (`round1_cards.md`).
- **Routing**: card_mapped (each item judged from its source seat's angle).
- **Apply-report chain**: `not_run_no_reports`.
- **Evidence seen by the judge**: revised manuscript (`revised_manuscript.txt`, from `submit/pdf/B_neurips.pdf`, sha256 `929482cc…0e08`), original manuscript (`original_manuscript.txt`), Round-1 roadmap and cards, LaTeX source. No author response letter and no author-adjudication sidecar exist.
- **Judging budget**: two subagent calls, about 340k tokens and 35 tool calls.

This verification round ran on the same model family that drove the revisions; over-optimization to this judge's latent biases is possible (Ren et al. 2026, arXiv:2607.13104 §8.1.2).

The session spot-checked eight findings against the revised text (N1, N4, N7, the "Sections 5.1–A.6" range, the "second gives the same conclusions" sentence, A.2 "s = 0.5 (t = 0.67)", the abstract's posterior-concentration sentence, and the companion reference); all eight hold.

## Decision

**Major Revision.** Five must_fix items are NOT_ADDRESSED (R1, R2, R5, R11, R13), including the DA CRITICAL R13. All five need new runs. None of the 30 items was made worse.

## Revision Response Checklist

### must_fix — Required Revisions

| Transport ref | Original Review Comment | Author triage | Author's Claim | Response Status | Revision Location | Verified? | Cross-model (#539) | Quality Assessment |
|---|---|---|---|---|---|---|---|---|
| R1 | Replicate swaps across models and a second latent seed | — | — | NOT_ADDRESSED | §6 l.273–275; App. A.7(iii) | ❌ No | not_configured | No swaps on the second 500-image or the 2000-image model, no second seed, no between-model spread |
| R2 | Breadth beyond one setting | — | — | NOT_ADDRESSED | §6 l.271–273; A.7(v),(vii),(viii) | ❌ No | not_configured | No second dataset or sampler; no transfer paragraph on latent or text-conditioned diffusion |
| R3 | Sharpen the delta over collapse-time and hybrid-sampler work | — | — | FULLY_ADDRESSED | Abstract l.8–9; Contributions l.46–51; §2 l.73–80; App. E | ✅ Yes | not_configured | Met. Side effect: the abstract sentence reads as covering all three models (NEW-6) |
| R4 | Reposition or strengthen Theorem 4.1 | — | — | PARTIALLY_ADDRESSED | §1 l.38–44, l.52–54; §4 l.136–137 | ◐ Partial | not_configured | "Main result" is gone, but the theorem is not positioned against cited classical perturbation results (also S11) |
| R5 | Break the training-recipe confound | — | — | NOT_ADDRESSED | §6 l.275–279 | ❌ No | not_configured | No within-recipe or recipe-crossed comparison; the abstract, contributions and §7 are not qualified as recipe-confounded |
| R6 | Restructure to a 9-page main text | — | — | FULLY_ADDRESSED | pp. 1–9; Figure 1 p. 2; Tables 1–3 | ✅ Yes | not_configured | Met; side effects are NEW-1 to NEW-5 |
| R7 | Half-landing level as a criterion range | — | — | FULLY_ADDRESSED | Abstract l.10–12; §5.2 l.237–240; §7 l.304–306; Tables 3, 14, 15 | ✅ Yes | not_configured | Met. The threshold-free summary (Table 15) is not cited from the main text, and App. A.2 l.581 still says "s = 0.5 (t = 0.67)" (NEW-7) |
| R8 | Fix the "≥ 97%" figure | — | — | PARTIALLY_ADDRESSED | §5.2 l.235–237; Tables 3, 13 | ◐ Partial | not_configured | Out of the abstract; Wilson intervals and n in the tables. The text's "at least 0.97" gives n only for the public model, has no interval, and uses geometric-mean values not in Table 3 |
| R9 | Release artefacts and report compute | — | — | PARTIALLY_ADDRESSED | App. E "Compute"; Reproducibility statement; Checklist Q5 | ◐ Partial | not_configured | Compute is given for EDM runs only (no training time), and no checkpoints or per-sample outputs are released |
| R10 | Correct "on every model" | — | — | PARTIALLY_ADDRESSED | Abstract l.6–8; §7 l.300–301 | ◐ Partial | not_configured | The model set is named; the abstract gives no interval for the 83% minimum (the Conclusion does) |
| R11 | Control for EDM preconditioning | — | — | NOT_ADDRESSED | App. A.6 l.712–727; Table 6 | ❌ No | not_configured | Neither the parameterisation effect nor a null-denoiser control is reported |
| R12 | Restrict the deployer sentence | — | — | FULLY_ADDRESSED | §7 l.310–313 | ✅ Yes | not_configured | Met |
| R13 | Control for the geometric rival of the choice clock (DA C1, CRITICAL) | — | — | NOT_ADDRESSED | §6 l.287–295; A.7(ix) | ❌ No | not_configured | Named in Limitations as "planned and not run"; no control result; title and "chosen early" wording unchanged |

No author triage or response letter exists for this round, so the triage and claim columns are empty.

### should_fix — Suggested Revisions

| # | Original Review Comment | Response Status | Notes |
|---|---|---|---|
| S1 | Drop or move loss certification; cite PF-ODE error analyses | PARTIALLY_ADDRESSED | Moved to the appendix but still listed as a contribution in §1; no PF-ODE citations |
| S2 | Attach the companion; restate the deferred argument as a lemma | NOT_ADDRESSED | App. A.3 l.651–656 still defers to the companion |
| S3 | One convention-robust headline number | FULLY_ADDRESSED | Abstract l.6–8 |
| S4 | Hand-verify Prop. B.2 hypothesis; conference template | PARTIALLY_ADDRESSED | Template done; the hypothesis is still "checked only by model-based audits" |
| S5 | Intervals on interpolated levels are conditional; give grid levels | NOT_ADDRESSED | §5.2 l.207–209 unchanged |
| S6 | Nearest-image-of-Dθ reference curve | NOT_ADDRESSED | Needs the E1/E2 runs (recorder already in `n3_swap.py`) |
| S7 | Robustness script in the reproducibility statement | NOT_ADDRESSED | Named in App. E only |
| S8 | Drop "written before the run" or timestamp | NOT_ADDRESSED | §5.2 l.224–226 unchanged |
| S9 | Control that fixes the handed state | NOT_ADDRESSED | "is not run" |
| S10 | Compact robustness and caveat summary in the main text | FULLY_ADDRESSED | Table 3, "Reading", §6 |
| S11 | Cite classical perturbation and contraction results | NOT_ADDRESSED | No such citations |
| S12 | Separate the two meanings of "collapse" | PARTIALLY_ADDRESSED | Main text clean only because §5.1 moved; App. A.2 still mixes them |
| S13 | Align theorem coordinates with measured EDM quantities | NOT_ADDRESSED | §6 l.267–268 disclosure only |
| S14 | TPR at 1% and 0.1% FPR | NOT_ADDRESSED | Table 7 AUC only |
| S15 | Relate d1/d2 to Carlini; all-class search; descriptor check | NOT_ADDRESSED | — |
| S16 | Untested-paragraph on early flagging | PARTIALLY_ADDRESSED | The §7 sentence is gone, but the claim stays unlabelled in §1 and the Fig. 3 caption |
| S17 | Restrict "by intervention, not only by correlation" | NOT_ADDRESSED | §5.2 l.188–189 unchanged |

should_fix addressed rate: 2 full + 4 partial of 17.

## New Issues (Discovered During Revision)

Merged from both verifiers and deduplicated; all are minor.

| # | Attribution | Severity | Location | Description |
|---|---|---|---|---|
| NEW-1 | regression | minor | App. A.3 l.649 | "Section 5.1 measures the relative error"; that material is now App. A.6 (a hard-coded section number inside a moved block) |
| NEW-2 | regression | minor | App. A.4 l.668; App. D l.1010 | "(Section 4)" points to the no-atoms argument, now in A.3 |
| NEW-3 | regression | minor | Appendix organisation l.504, l.507 | "transfer results of Section 4" and "Sections 5.1–A.6" |
| NEW-4 | regression | minor | Table 16 caption | "Section 2 places the switch times": those values are only in App. A.2 |
| NEW-5 | regression | minor | §6 l.260–270 | Limitations uses EXP-1, inpainting and "five seeds", which the main text no longer introduces; no pointer to A.4 |
| NEW-6 | regression | minor | Abstract l.8–9; Contribution 2 | "close to where the exact posterior … concentrates" reads as covering all three models; App. E supports it for the public model only |
| NEW-7 | previously_missed | minor | App. A.2 l.581 | "lands half of them only when the swap comes at s = 0.5 (t = 0.67)": the point value R7 removed elsewhere |
| NEW-8 | previously_missed | minor | §5.1 l.185 | "the second gives the same conclusions", although the second 500-image model was never swapped |
| NEW-9 | regression | minor | §5.2 (Table 7), Table 3 (Tables 13–14), §4 (Fig. 5) | Appendix tables and figures cited by number only; the "not a better detector" claim rests on appendix Table 7 |
| NEW-10 | regression | minor | Contributions | The bullet drops "(one undertrained)" and the interval that the abstract and §7 carry |
| NEW-11 | regression | minor | §5.2 "at least 0.97" | Not traceable from Table 3 (geometric-mean values are in Table 13 only) |
| NEW-12 | previously_missed | minor | §1 l.58 vs §5.2 l.255 | Two AUCs for one comparison: 0.988 "at σ ≈ 1" and 0.990 at σ = 0.585 |
| NEW-13 | regression | minor | Checklist Q1 | Says the abstract and introduction state "one latent seed, 500 samples per model"; they do not |
| NEW-14 | regression | minor | Checklist Q8 | [Yes] "for each experiment", but compute covers EDM runs only (no training time, nothing for EXP-1/2/3 or the U-Nets) |
| NEW-15 | regression | minor | Checklist Q12 | Licences of CIFAR-10 and MNIST are not named |
| NEW-16 | regression | minor | Checklist Q3, Q4, Q5, Q7; reproducibility statement | Q3 [Yes] "complete and correct" beside a model-audited proof step; Q4 cites "checkpoints"; Q5 and "regenerates every number" overstate a supplement without subset weights; Q7 claims Wilson intervals that main Table 1 and Fig. 1(b) lack |
| NEW-17 | previously_missed | minor | References | Companion cited by full title ("Which interventions keep a conditional flow on its training set?"); check NeurIPS dual-submission and anonymity rules |
| NEW-18 | previously_missed | minor | §5.1 | "Mimg" is never defined |

## Decision Rationale

Legacy derivation: a must_fix item that is NOT_ADDRESSED keeps the decision at Major Revision. Five are, and one of them (R13) is the validated DA CRITICAL, which by itself blocks Accept. The presentation items the 9-page cut could fix are met (R3, R6, R7, R12) or partly met (R4, R8, R10). The open items all need new runs or new citations rather than rewording: R1 and R13 are the E2 and E1 runs of `revision_wip/paperB_gpu_bundle/`; R5, R2 and R11 are E3b, E5 and E4 of `docs/plan/paperB_gpu_plan_2026-12-01.md`. No new issue is above minor, and none escalates the decision.

## Residual Issues (If Any)

- **Need runs:** R1, R13 (E1/E2 bundle, ready to run on the jovyan host); R5 (E3b or exact→net on the 2000-image model); R11 (E4, about 10 min); R2 (E5, second dataset); S6, S9, S14.
- **Text only, can be done now:** R4 and S11 (classical perturbation citations); R8 (n and interval for "at least 0.97"); R10 (interval in the abstract); R9 (training time and a release statement); NEW-1 to NEW-18, in particular the checklist answers (NEW-13 to NEW-16), the stale section numbers in moved blocks (NEW-1 to NEW-4) and the posterior-concentration scope (NEW-6); S5, S7, S8, S12, S16, S17.
- **If not done before submission, record as Acknowledged Limitations:** R2 (one dataset and sampler) and R5 (recipe confound) are already stated in §6; R13 is stated as planned.

Detailed per-item evidence and quotes: `verify_must_fix.md` and `verify_should_fix_and_new.md` in this folder.

## Addendum (2026-12-01, after the report): text-only fixes applied

Not re-verified by a fresh judge; listed so the next round can check them.

- **Stale references in moved blocks (NEW-1 to NEW-4):** the conference layouts now point to Appendix A.3/A.6/A.2 instead of the TMLR section numbers.
- **Appendix pointers (NEW-5, NEW-9):** "appendix Table …" and "Appendix Figure …" in the main text; Limitations points to Appendix A.4 for EXP-1.
- **Abstract, contributions, §7:**
  - The abstract and Contribution 2 limit the posterior-concentration claim to the public model (NEW-6).
  - The abstract gives the lowest 95% interval for the 83% figure (R10).
  - Contribution 2 says "(one undertrained)" (NEW-10).
  - The conference contribution list no longer has a loss-certification bullet; the landing-condition bullet points to it in the appendix (S1).
- **§5:**
  - "the second (not swapped)" (NEW-8).
  - "at least 0.970 [0.951, 0.985] on either axis" with n = 23/133/488 and a pointer to Table 13 (R8, NEW-11).
  - The interpolation caveat with bracketing levels (S5).
  - "the swaps separate the choice (=L) from the landing (exact→net)" (S17).
  - The window expectation is no longer framed as "written down before the run" (S8; the appendix is also changed).
  - Mimg is defined (NEW-18).
- **§1:** "AUC 0.988 at σ = 1.09", and the early flag is labelled untested (NEW-12, S16).
- **§4:** Part (b) is cited as a classical vanishing-perturbation argument (Khalil 2002, Ch. 9) (R4, S11).
- **App. A.2:**
  - Error bounds cite PF-ODE convergence analyses (Li et al. 2024; Chen et al. 2023) (S1).
  - "s = 0.51 (t = 0.66) under our criterion, 0.148–1.132 under four criteria" (NEW-7, R7).
  - The training-time sense of "collapse" is separated (S12).
- **Reproducibility statement:** names `paperB_robustness_20261130.py` (S7).
- **Checklist:** Q1, Q3, Q4, Q5, Q7 and Q12 are reworded to match the paper. Q8 is now [No], since training times and non-EDM compute are not given (NEW-13 to NEW-16).
- **Not changed:**
  - R9 release statement (author's decision).
  - Companion citation (NEW-17; author's decision on dual-submission/anonymity).
  - S2, S13–S15, and all run-dependent items.
