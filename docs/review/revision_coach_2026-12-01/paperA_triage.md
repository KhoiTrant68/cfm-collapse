# Paper A: author triage (revision-coach, 2026-12-01)

Source: the immutable roadmap of the 2026-12-01 panel (`docs/review/paperA_panel_2026-12-01_mlconf/editorial_decision.md`).

The "Status now" column is the session's own record of the ICLR cut. Paper A has had no re-review, so these statuses are not verified.

**What the author fills in.** Pick one choice per row:
- `will_address`, with the targets;
- `wont_address`, with a reason;
- `not_on_point`, with a reason.

**What the "Suggested" column is.** A starting point for the author, not a decision. Nothing counts as a choice until the author confirms it. No work order and no time estimate are implied.

## must_fix

| Ref | Item | Status now | Suggested triage | Suggested target / reason |
|---|---|---|---|---|
| R1 | Restructure to an 8–9 page main text led by the composition result | Done in the ICLR layout (`A_iclr`); TMLR layout keeps full length | will_address (done for ICLR) | ICLR main text |
| R2 | Delta of Contribution 1 over the 2026 works; lead with the three-field blend | Done in ICLR abstract, contributions and short related work | will_address (done) | Abstract, §1, §2 |
| R3 | State the positive-prior regime in the headline | Done in ICLR abstract | will_address (done) | Abstract, §1 |
| R4 | Frame as a theory of the regression target; "for auditors" paragraph | Not done | will_address | One §1 paragraph plus a short "for auditors" paragraph (text only) |
| R5 | Keep hypotheses and caveats of each retained theorem in the main text | Done in the ICLR cut | will_address (done) | ICLR main text |
| R6 | Drop the d = 8/32 sentence from abstract and contributions | Done | will_address (done) | Abstract, §1 |
| R7 | Finite-cutoff bound or numerical measurement of near-blend mass | Not done | will_address (numerical) or wont_address (state as limitation) | A float32/float64 measurement at practical cutoffs (CPU) — or the limit-support caveat on each practical claim |
| R8 | Qualify "guidance strengths used in practice exceed it" | Done | will_address (done) | §1 practice bullet |
| R9 | Product-of-experts sentence | Done | will_address (done) | §2 |
| R10 | Locality / creativity / smoothed-sampler positioning | Done (short related work) | will_address (done) | §2 |
| R11 | Blend-as-leak: two-image convex-fit analysis, or move to future work | Not done | will_address (move to future work) | Move the observation from the practice bullets to future work (text only); the convex-fit analysis needs runs |

## should_fix / consider

| Ref | Item | Status now | Suggested triage | Suggested target / reason |
|---|---|---|---|---|
| S1 | Label-noise law to a short Fact; CIFAR variance slopes to the appendix | ICLR cut moved them | will_address (done for ICLR) | ICLR layout |
| S2 | Existence character of the positive result; CIFAR-pair result in the main text | Not checked | will_address | §5 sentence; numerics summary |
| S3 | One overview figure; shorten the first introduction paragraphs | ICLR cut | will_address (done for ICLR) | §1 |
| S4 | Stiff-solver rerun of the fixed-step stress test, or present as a sanity check | Not done | will_address (reframe) | Appendix E text (no run) |
| S5 | Capacity / budget sweep for the plain velocity network | Not done | wont_address or will_address | GPU sweep; otherwise a stated limitation |
| S6 | Label the near-threshold linear law as a formal asymptotic | Not checked | will_address | §7, Figure 4 caption |
| S7 | Occupancy as a finite-cutoff proxy; report the unclassified fraction | Not checked | will_address | Table 4 |
| S8 | Random CIFAR-10 pairs as the primary result, with intervals | Not checked | will_address | Appendix E.2 / numerics |
| S9 | State the coefficient class (constant or time-only) | Not checked | will_address | Practice bullets, Table 3 caption |
| S10 | Positioning: negative prompts, high-dim CFG theory, compositional operators | Partly in the short related work | will_address | §2 |
| S11 | Conjunction blends vs smoothness interpolants: where off-support samples lie | Not checked | will_address | §2 or §5, one sentence |
| S12 | Correct the description of Ho et al. (2022) | Not checked | will_address | §1 |
| S13 | Theorem 4.2 vs near-access-freeness, counterfactual memorisation, data attribution | Not checked | will_address | §2 |
| S14 | Gloss "hyperbolic profiles", "spectral test", "prior log-odds" in the abstract | Not checked | will_address | Abstract |
| S15 | Conjunctions of compatible conditions (DA M4) | Not done | author decision | New analysis (theory; author's proofs) or a stated scope limit |
| S16 | Add "exact" to the title (consider) | Not done | author decision | Title |

## Author decision (2026-12-01)

The author accepted the suggested triage. The author's words, from the session question "Bạn muốn xử lý thế nào?": "Chấp nhận các gợi ý".

**What becomes a choice.** Every row whose suggestion is a single `will_address` or `wont_address` is now the author's choice, with the suggested target or reason.

**What stays open.** Some rows were written as "author decision" or offer two options. They are still undecided, and nothing has been inferred for them:
- Paper B: R2, R9, S9.
- Paper A: R7, S5, S15, S16.

**Limits.**
- No `author-adjudication/1.0` machine sidecar was built. The papers are LaTeX, and there is no anchored block manifest, so exact block targets cannot be given without fabricating them (revision-coach Step 5). This file is the human-readable record.
- No claim-strength replacement and no collateral authorization was given.
