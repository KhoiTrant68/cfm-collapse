# Paper B — author triage (revision-coach, 2026-12-01)

**Source:** the immutable roadmap of the 2026-12-01 panel (`docs/review/paperB_panel_2026-12-01_mlconf/editorial_decision.md`).

**Status column:** taken from the legacy re-review of the NeurIPS version (`docs/review/paperB_rereview_2026-12-01_neurips/`), plus the text fixes made afterwards (marked "fixed after re-review, not re-verified").

**The author must choose exactly one option per row:**
- `will_address`: give the targets.
- `wont_address`: give a reason.
- `not_on_point`: give a reason.

**About the suggestion column:**
- It is only a starting point for the author. It is not a decision, and nothing becomes a choice until the author confirms it.
- It gives no work order and no time estimate.
- "Runs" means the planned GPU experiments in `docs/plan/paperB_gpu_plan_2026-12-01.md`.

## must_fix

| Ref | Item | Status now | Suggested triage | Suggested target / reason |
|---|---|---|---|---|
| R1 | Replicate the swaps across models and a second latent seed | NOT_ADDRESSED | will_address | Runs E2 (bundle ready); then Tables 1–3 and Figure 1 |
| R2 | Breadth: a second dataset and sampler; transfer paragraph on latent / text-conditioned models | NOT_ADDRESSED | will_address (paragraph only) — or wont_address for the dataset | A §6/§7 paragraph on latent and text-conditioned models (text only); a second dataset is E5 (costly) |
| R3 | Delta over collapse-time and hybrid-sampler work | FULLY_ADDRESSED | will_address (done) | Abstract, §1, §2 |
| R4 | Reposition Theorem 4.1; cite classical results | PARTIALLY → classical citation added after re-review | will_address (done) | §1, §4 |
| R5 | Break the training-recipe confound | NOT_ADDRESSED | will_address | Exact→net on the 2000-image model (covered by the E2 swaps); a recipe-crossed model is E3b |
| R6 | Restructure to 9 pages | FULLY_ADDRESSED | will_address (done) | Whole main text |
| R7 | Half-landing level as a criterion range | FULLY_ADDRESSED; App. A.2 fixed after re-review | will_address (done) | Abstract, §5, §7, App. A.2 |
| R8 | "≥ 97%" figure with n and interval | PARTIALLY → fixed after re-review | will_address (done) | §5.2 Reading |
| R9 | Release checkpoints and per-sample outputs; report compute | PARTIALLY | author decision | Release statement, and whether to report training time |
| R10 | "On every model" → named models with interval | PARTIALLY → abstract interval added after re-review | will_address (done) | Abstract, §7 |
| R11 | Preconditioning null control | NOT_ADDRESSED | will_address | Run E4 (about 10 min); then §5.4 / App. A.6 |
| R12 | Restrict the deployer sentence | FULLY_ADDRESSED | will_address (done) | §7 |
| R13 | Disjoint-reference control for the choice clock (DA CRITICAL) | NOT_ADDRESSED | will_address | Run E1 (bundle ready); then title/abstract/§5.2 wording per the registered prediction; acknowledge C1 in the response letter |

## should_fix / consider

| Ref | Item | Status now | Suggested triage | Suggested target / reason |
|---|---|---|---|---|
| S1 | Loss-certification contribution; PF-ODE citations | PARTIALLY → bullet folded and PF-ODE citations added after re-review | will_address (done) | §1, App. A.2 |
| S2 | Companion: appendix lemma; attach companion | Lemma added after re-review | will_address | Lemma B.3 done; attaching anonymised A as supplementary is the author's choice |
| S3 | One convention-robust headline number | FULLY_ADDRESSED | will_address (done) | Abstract |
| S4 | Hand-verify the Prop. C.2 last-step hypothesis | PARTIALLY | will_address (author) | Author checks the proof by hand; then the LLM statement can drop the caveat (author edits that paragraph) |
| S5 | Interpolation caveat for interval levels | fixed after re-review | will_address (done) | §5.2 |
| S6 | Nearest-image-of-Dθ reference curve | NOT_ADDRESSED | will_address | The E1/E2 runs record it (`proxyD_nn`); then Figure 1(b) |
| S7 | Robustness script in the reproducibility statement | fixed after re-review | will_address (done) | Reproducibility statement |
| S8 | Drop "written before the run" | fixed after re-review | will_address (done) | §5.2, App. E |
| S9 | Control holding the handed state fixed | NOT_ADDRESSED | will_address or wont_address | A new window-swap variant (GPU); otherwise keep as a stated limitation |
| S10 | Compact robustness summary in the main text | FULLY_ADDRESSED | will_address (done) | Table 3 |
| S11 | Classical perturbation citations | fixed after re-review | will_address (done) | §4 |
| S12 | Two meanings of "collapse" | fixed after re-review | will_address (done) | App. A.2 |
| S13 | Theorem coordinates vs measured EDM quantities | NOT_ADDRESSED (consider) | wont_address | Subsumed by R4 option (b), which the paper did not take; the disclosure in §6 stays |
| S14 | TPR at 1% and 0.1% FPR | NOT_ADDRESSED | will_address | Recompute from the stored per-sample outputs (CPU); Table 7 |
| S15 | d1/d2 vs Carlini criterion; all-class search | NOT_ADDRESSED | will_address (sentence) | One sentence relating the criteria; an all-class search needs a run |
| S16 | Early-flagging paragraph labelled untested | fixed after re-review | will_address (done) | §1 |
| S17 | Restrict "by intervention" | fixed after re-review | will_address (done) | §5.2 |

## Author decision (2026-12-01)

The author accepted the suggested triage. The author's words, from the session question "Bạn muốn xử lý thế nào?": "Chấp nhận các gợi ý".

**What becomes a choice.** Every row whose suggestion is a single `will_address` or `wont_address` is now the author's choice, with the suggested target or reason.

**What stays open.** Some rows were written as "author decision" or offer two options. They are still undecided, and nothing has been inferred for them:
- Paper B: R2, R9, S9.
- Paper A: R7, S5, S15, S16.

**Limits.**
- No `author-adjudication/1.0` machine sidecar was built. The papers are LaTeX, and there is no anchored block manifest, so exact block targets cannot be given without fabricating them (revision-coach Step 5). This file is the human-readable record.
- No claim-strength replacement and no collateral authorization was given.
