# Response to Reviewer Comments

## Manuscript Information
- **Title**: Copying or Just Converging? A Held-Out Test for Memorisation in Diffusion Samplers (was: Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images)
- **Manuscript ID**: paper B (anonymised NeurIPS build; panel `paperB-2026-12-03-neurips`)
- **Revision Date**: 2026-12-03 (`paper_mechanism/main.tex`, `refs.bib`, `neurips_checklist.tex`; not committed)
- **Target**: NeurIPS 2027 (author decision of 2026-12-03). The NeurIPS 2026 style file is kept until the 2027 one exists.

Locations are LaTeX labels and section names of the NeurIPS build (`submit/pdf/B_neurips.pdf`, 62 pages as of 2026-12-07 (round 4); main text pages 1-9, Conclusion in Section 6, the held-out test in Section 4.2).

## Round-2 changes (re-review of 2026-12-05)

The legacy re-review (`docs/review/paperB_rereview_2026-12-05_neurips/verification_review_report.md`) returned Major Revision on R1 alone, with partial items R7, R9, R10, R13 and three minor regressions. Changes made in response:

| Item | Change |
|---|---|
| R1 | Section 2 (hybrid samplers and membership inference): "All works cited here, including the 2026 preprints, appeared before this submission and are treated as prior work"; Sesmat et al. now has a sentence (membership signals along the flow-matching path, against which the swaps add a noise level along the sampler's own trajectory). The footer still reads NeurIPS 2026 because the 2027 style file is not released. |
| R7 | Table 1 caption: no equivalence margin was fixed, so the intervals are read as the resolution. Section 4.2 gives the paired =L gaps at s = 2 and 0.5 for the subset models. **2026-12-06:** new `paperB_paired_all_levels.py` (`results/paperB_rr_20261206/PAIRED_ALL.{json,md}`) gives paired intervals at all 8 swap levels and under all 4 landing criteria for all 7 models; new appendix Tables `tab:paired-eqL` (=L, every level, every model), `tab:paired-landing` (landing share, every level and criterion, the two 50000-image models) and `tab:paired-half` (half-landing log ratio, every criterion, both axes, every model); Table 1's caption points to them. It reproduces 96 of the 98 intervals cited before; the other two (half-landing of the two models added on 12-04, whose first analysis was not kept) differ in the third decimal, and the subset-recipe interval in Section 4.2 is now [-0.09, 0.05]. Reported in the appendix: on the public model 3 of 40 level-wise intervals exclude 0 (all landing shares, all positive, at most +0.040), 1 of 40 on the subset-recipe model, with no multiplicity correction. Still no equivalence margin (none was fixed in advance; adding one now would be post hoc). |
| R9 | Section 4.2, fixed hand-over: the two reference sets differ in density (200 against 1000 per class), so only the comparison between networks at the same set is controlled. |
| R10 | Table 1 caption: subset and training seed 1 for the second 2000-image model, training seed 0 for the 50000-image model. |
| R13 | New `paperB_feature_copies_paired.py` (`results/paperB_rr_20261205/`): paired intervals for the SSCD readouts. On the public model a small seen-higher difference remains in feature space (landing at s = 1 0.808 vs 0.708, +0.100 [0.052, 0.148]; half-landing ratio 1.10 [1.05, 1.15]), against +0.93 and a ratio of at least 17 for the 2000-image model. The abstract, contributions, Section 4.2, Table `tab:public-checks`, limitations, conclusion and broader impact now say "no difference in pixel space" and report this feature-space difference; the limitations note that the SSCD threshold is applied to upsampled 32×32 images. |
| NEW-1 | "trained after the first round" removed from the Table 1 caption. |
| NEW-2 | Range corrected to σ ≈ 0.14 to 0.23 (abstract, conclusion). |
| NEW-3 | Contribution 2 reworded: the differences in Table 1 come with paired intervals, two training runs for the 500- and 2000-image models, a second latent seed (seen arm, five models) in the appendix (wording corrected in round 3; see NEW-6). |
| NEW-4 | Section 4.1: "50.1% of 1000 samples"; Table 1 "New" is the share among the 500 swap latents. |
| S9 | Reproducibility statement and checklist Q5: six checkpoints, 1.3 GB. **Release still needs author confirmation.** |
| S11 | Section 4.2 (9-page layout): "as the null field c_skip x alone does". |
| S18 | Broader impact: approximate nearest-neighbour search not tested. |

## Round-3 changes (re-review of 2026-12-07)

The second re-review (`docs/review/paperB_rereview_2026-12-07_neurips/verification_review_report.md`) returned Major Revision (rule B4) on R1 alone: the footer still names NeurIPS 2026. Text-only changes made in response; the items needing an author decision are listed after the table.

| Item | Change |
|---|---|
| R1 | Section 2: "All works cited in this paper, including the 2026 preprints in this section and in Appendix A.2, appeared before this submission and are treated as prior work." The footer (part (a), (d)) waits for `neurips_2027.sty`; no footnote naming 2027 is added, since the PDF would then name two cycles. |
| R7 | Abstract: "within ±0.08" restricted to =L. Section 4.2: same restriction, plus "Without correction for multiplicity, 3 of the 40 level-wise intervals exclude 0, all positive landing-share differences of at most +0.04". Introduction: Bertrand-axis copies "appear almost as often for unseen images (96% against 93% at t = 0.83)". Related work (Section 2) and Appendix A.2: "reaches it equally" → "at the same level, within the resolution of the comparison". Appendix (Bertrand axis): "largely a property of the exact field … a seen-higher difference of a few points remains". Still no equivalence margin; the half-landing interval is not added to Table 1 (it is in Table `tab:paired-half`). |
| NEW-5 | Appendix F: "whose first analysis was not kept" and the dated `results/` path removed; the table source is "the supplementary file PAIRED_ALL.md" (still shipped in supp_B). |
| NEW-6 | Contribution 2: "The differences in Table 1 come with paired intervals …; a second latent seed (seen arm, five models)". Limitations: "The swaps use one latent seed and 500 samples per model, with a second seed for the seen arm of five models". |
| NEW-7 | Introduction: the detector comparison now uses the like-for-like numbers (AUC 0.990 at σ = 0.585 against 0.983 for the late contraction; paired interval in Table `tab:auc`). |
| R11 | Appendix A.2: "disjoint halves" attributed to Kadkhodaie et al. only. |

## Round-4 changes (R7, author decision of 2026-12-07)

The author chose a confirmatory run with equivalence margins fixed before it (options in `docs/review/paperB_rereview_2026-12-07_neurips/R7_decision.tex`, option 4).

| Item | Change |
|---|---|
| R7 (b) | `scripts/mechanism/paperB_r7_prereg.py` wrote `results/paperB_rr_20261207/PREREG.{json,md}` at 2026-12-07 15:15:14 UTC, before either run existed (the script refuses to run otherwise; `paperB_r7_confirm.py` asserts that both result files are newer). Margin rule: in every cell where both 2000-image models' paired intervals exclude 0 (35 of 48 cells: =L at 5 levels, landing at 22 level/criterion pairs, half-landing log ratio at 8 criterion/axis pairs), m = ½ × the mean of their two seen-minus-unseen differences, a quantity that does not involve the public model. Test: the public model's paired 95% interval lies in [−m, m]; every cell reported. sha256 of PREREG.json `3246abf6…4730`, PREREG.md `2da4e84e…cea`. |
| R7 run | `scripts/mechanism/run_paperB_r7.sh` on GPU 6: public model, both arms, latent seed 2, 2000 latents (200 per class), reference sets as in Table 1 (7.5 and 5.3 min). `paperB_r7_confirm.py` → `CONFIRM.{json,md}`. |
| R7 result | All 35 informative cells inside their margins (=L 5/5, landing 22/22, half-landing 8/8). No =L interval excludes 0. With 4× the latents, 11 of 48 intervals exclude 0, all positive and all in landing: landing shares +0.01 to +0.06 (largest +0.056 [0.033, 0.080] at s = 1, d1/d2 < 0.5, margin 0.47), half-landing levels 4-8% higher on the seen set (1/3 criterion: s = 0.59 against 0.56, log ratio +0.044 [0.016, 0.070]). The 13 uninformative cells have intervals within ±0.004. |
| R7 (c) | Abstract, contribution 2, Section 4.2, conclusion: "detect no difference in pixel space" replaced by "inside an equivalence margin fixed before a confirmatory run", with =L within 0.06 and landing seen-higher by at most 0.06 (against up to 1.00 for the 2000-image models). Section 3 "and equally for unseen images" → "to within 0.02 at s = 1 (95% interval, 2000 latents)". Section 4.2 "lands equally from equal hand-overs" → "at the same rate on both sets … point values, without an interval". Abstract "give the same result" → "show no larger difference". Table 1 caption, limitations (third seed for both arms of the public model; effect below the margin bounded, not excluded) and checklist Q7 point to the new run. Appendix F: new paragraph and Table `tab:r7-confirm`; the 3-of-40 sentence now says the confirmatory run resolves the few-point effect. |
| Gates | `verify_paper_numbers.py` 1036 pass (60 new checks against `CONFIRM.json`); notation lint clean; B_neurips 62 pp., References start on p. 9; no `??`. B_iclr: Conclusion on p. 9, but the broader-impact statement now runs about 7 lines onto p. 10. |

Open, author's decision: R1 footer (style file); S4 (Lemma B.3 overlaps Proposition "Regular learned fields"(a) of the companion paper; author decision of 2026-12-07: kept as is, no disclosure); S1 (Section 5 layout); S5 (GPU hours, Q8); S9 (checkpoint release); S3 (geometric-mean =L, small compute); R6 (quality check of the recipe-matched model); S2/S14 (consider); R3 (A.2 "not a like-for-like comparison" against the main-text reading).

Not changed: S1 (Figure `fig:posterior` is in the appendix in every layout; the row below is corrected), S4 (independence of the two papers is the author's decision; see the note below), S5 (Q8 stays [No]), S2/S3/S14 (consider). New computations: `results/paperB_20261203/` (E3 runs on GPU 6, `scripts/mechanism/run_paperB_e3.sh`), `SEEN_UNSEEN_STATS.md`, `HANDOVER.md`, `FEATURE_COPIES.md`. No theorem or proof was changed; in the 9-page layout Sections 3-4 (setting, Theorem `thm:relerr`, Theorem `thm:transfer`) were moved unchanged to Appendix A.

## Summary of Changes

The paper is reframed around its one transferable contribution, the held-out (seen/unseen) test for swap readouts. Title, abstract, introduction, contributions and conclusion now lead with the test; the public-model equality is presented as the expected null (predicted by Kadkhodaie et al. 2024 and Zhang et al. 2024) and the subset/2000-image models as the informative results. Every seen-minus-unseen difference now carries a paired bootstrap interval; the pre-stated readings and their failure are stated in the main text; and new GPU runs check the public null against five disjoint seen folds, a deduplicated test set, the hand-over state and a copy-detection feature space. The theorem moved to the appendix in the 9-page layout and is no longer a main-text contribution.

### New experiments (GPU 6, 15 runs, latent seed 0, 500 samples each)
| Item | Run | Result |
|---|---|---|
| R9 | public model, four more disjoint 1000-per-class seen folds | =L s=1: 0.862–0.922, s=5: 0.364–0.402, half land 0.56–0.60; unseen (0.896, 0.396, 0.56) inside or at the edge |
| S6 | public model, test set minus 407 images nearest the training set (pixel-space approximation of ciFAIR) | =L 0.902 / 0.402, half land 0.57; differences vs original unseen ≤ 0.02 |
| S7 | all models, hand-over state recorded (n3_swap.py `--record-handover`) | hand-over d1/d2 almost equal for seen/unseen (public 0.862 vs 0.865 at s=1); at equal hand-over the 500/2000 models land on training images (1.00) and not on unseen (≤0.01); public lands equally (0.76 vs 0.76) |
| R13 | public and 2000-image models, endpoints embedded with SSCD | public: feature copies 11.4% vs 9.2%, half land 1.44 vs 1.31; 2000: 82% vs 3.8%, lands from every level vs 0.29 |
| check | rerun of the stored seen arm | reproduces every stored value exactly |

## Required revisions

**R1 — venue/cycle and prior vs concurrent work.** Venue is now NeurIPS 2027 (author). All 2026 works are treated as prior work; no "concurrent" wording remains. The footer stays the NeurIPS 2026 style until the 2027 style file is released. *Location*: response only; related work unchanged in classification wording.

**R2 — control as primary contribution; public equality as expected outcome.** Done. Contributions (Section 1): (i) the held-out test, (ii) where the training set matters (subset models), (iii) "an expected null, checked". New related-work paragraph "Which images a model saw" states that the public result is predicted by Kadkhodaie et al. 2024 / Zhang et al. 2024; Section 5.2 paragraph "The public model: an expected null".

**R3 — bite on prior work.** Done (first branch, new runs E6): the model exchange of Dodson et al. is re-run with the held-out test (copies 92.2% against training images, ≤0.2% against unseen: their reading is confirmed), and the hybrid sampler is read on the time axis of Bertrand et al. (public model: 58% copies at t=0.67 against both training and unseen images, 96% against 93% at t=0.83, so the apparent loss of generalisation there is largely a property of the exact field rather than of memorisation, with a seen-higher difference of a few points remaining, e.g. +0.028 [0.004, 0.054] at t=0.83; 2000-image model: 86% at t=0.17 against training images, 0 against unseen). Section 5.2 paragraph "Two published protocols under the test", contributions text, related work; details in Appendix app:swap-rep.

**R4 — title and abstract.** Retitled (author's choice: "Copying or Just Converging? A Held-Out Test for Memorisation in Diffusion Samplers"). The abstract names the dataset, model, sampler, both training recipes and the scope.

**R5 — Theorem 4.1.** Moved: in the 9-page layout a short "Setting: the exact field and the swap" section replaces Sections 3-4; the setting, Theorem `thm:relerr` and Theorem `thm:transfer` are in Appendix A ("Setting…", "When a learned trajectory lands…") with statements and proofs unchanged. The theorem is no longer a listed contribution; the one remaining sentence says no experiment tests it. The TMLR layout keeps the old structure.

**R6 — recipe confound.** Done with a new model (E5): the same architecture trained with the subset recipe (10 Mimg, no augmentation) on all 50000 images behaves like the public model (all samples new; =L gap at s=5 +0.024 [−0.034, 0.084]; half land 0.53 vs 0.54). On these models the contrast follows training-set size, not training length or augmentation (abstract, Section 5.2, Table 1 bottom row, limitations). One run per recipe and no sizes between 2000 and 50000: stated as such.

**R7 — paired differences, intervals, equivalence.** Done: Table `tab:seen-unseen` now gives seen, unseen and Δ with a paired bootstrap 95% interval (4000 resamples over latents) at s=1 and s=5; Appendix `app:swap-rep` gives the intervals at every level and criterion. The sameness wording is replaced by "no difference detected at a resolution of about 7 points" / "within ±0.08" (the latter now restricted to =L; round 3 also rewords "appear equally", "reaches it equally" and the Bertrand-axis reading, and states the 3-of-40 uncorrected exclusions in Section 4.2). **Round 4 (2026-12-07):** equivalence margins were fixed in `PREREG.json` before a confirmatory run (public model, latent seed 2, 2000 latents), at half the mean difference of the two 2000-image models in each informative cell; all 35 informative cells lie inside their margins, and a seen-higher landing difference of at most +0.06 is resolved and reported (see Round-4 changes). Table 1's own run (seed 0) still had no margin fixed before it, and its caption says so.

**R8 — pre-stated readings.** Done: Section 5.2 states the two pre-stated readings and that neither held; Table `tab:seen-unseen` puts the pre-stated column (=L at s=1) first and marks s=5 and landing with † as exploratory; limitations repeat it.

**R9 — seen-arm subsample variance, reference density.** Done with new runs (above): Table `tab:public-checks` rows 1-5; the main text compares arms only at equal density and labels the 5000-per-class numbers.

**R10 — per-run values.** Done: Appendix app:swap-rep "Per-run values", and a second 2000-image training run (E5, another subset and seed) reproduces the first (new 0.468 vs 0.472; =L gap at s=5 +0.266 vs +0.264; lands on training images from every level vs unseen from s=0.22 vs 0.23; Table 1 bottom rows).

**R11 — disjoint-training-set evidence.** Done: new related-work paragraph (9-page layout) and the full related work cite Kadkhodaie et al. 2024, Zhang et al. 2024, Sclocchi et al. 2025 and Wang & Vastola 2024 (arXiv:2412.09726, TMLR 2024). Round 3: "disjoint halves" is attributed to Kadkhodaie et al. only; Zhang et al. is cited for different architectures and training runs.

**R12 — audit recommendation.** Done: broader impact now says held-out comparison is the membership-inference baseline (Carlini et al. 2022), states what the swaps add (the noise level at which the training set starts to matter), that only a training-set holder can run them, and offers the nearest-image distance as a hypothesis, not a recommendation.

**R13 — privacy scope.** Done, with the optional feature-space rerun (SSCD; Table `tab:public-checks` rows 6-7, Appendix `app:swap-rep`). Broader impact limits the reading to near-exact copies in pixel space plus one feature space, and names partial/structural replication as unmeasured.

## Suggested revisions

| Item | Status | What changed |
|---|---|---|
| S1 | not done | Correction (round 2): Figure `fig:posterior` is in the appendix in every layout, not in the main text; the limitations still mention appendix experiments (EXP-1, d ≤ 10, inpainting) |
| S2 | partly | No state-argmax column in Table 1 and no sentence in the introduction. Section 5.2 "What =L reads": state readout within 0.04 of =L on every model and both reference sets; public values in Appendix `app:swap-rep` |
| S3 | partly | The unseen =L under the geometric-mean convention is not given. Appendix `app:swap-rep` "Paired differences, criteria and conventions": four criteria × two conventions, seen/unseen log-ratio intervals |
| S4 | done differently (author decision) | Papers A and B are now independent: B no longer cites the companion, the "Overlap with the companion submission" paragraph is removed, the three background facts are cited to their original sources (Baptista et al.; Wan et al.), and the no-atom lemma is stated and proved in B's own appendix (apx:no-atom). The B supplement no longer contains `verify_paper_numbers.py` (which reads both papers) or comments naming paper A |
| S5 | partly | Q16 wording made explicit; Q8 stays [No] because training wall-clock times are not recorded |
| S6 | done | Deduplicated unseen set (pixel-space approximation of ciFAIR, 407 images removed; ciFAIR files not loaded) |
| S7 | done | Hand-over recorded and analysed, and the fixed-handed-state control run (E6): from the same handed state the 2000-image model lands 1.000 on its training images and 0.006 on test images, the public model 0.476 and 0.328 (Section 5.2 "Landing and the hand-over") |
| S8 | done | Contribution (ii) restricts the 2000-image clause to landing |
| S9 | partly | The six checkpoints (1.3 GB) exceed the supplement limit; reproducibility statement and checklist Q5 now say they will be released with the paper — **author must confirm** |
| S10 | done | "=L, agreement with the nearest reference image, not a choice"; Figure `fig:swap` caption reworded, and its panel label reads "=L" |
| S11 | done | Appendix (parameterisation null): the rise to one follows from consistency at a bounded distance, not from c_skip alone |
| S12 | done | Section 3 moved to the appendix in the 9-page layout; the short setting says the class field is the unconditional field of the class's images |
| S13 | done | Theorem in the appendix; the protocol box keeps the coordinate statement |
| S14 | partly | The quoted sentence ("A readout that is the same for both sets, to the resolution of the comparison, does not reveal a dependence on the training set") is in the full-length layout only; the 9-page layout states the resolution in Section 4.2 and the limitations. No reconciliation with published membership-inference signals |
| S15 | done | Sclocchi et al. 2025, Wang & Vastola 2024 added |
| S16 | done | Broader impact names guidance, latent models, duplication and partial copies as untested |
| S17 | done | Per-record MI on the 2000-image model (E6): one-step loss attack AUC 1.000 at σ≤1 (TPR 1.000 at FPR 0.1%); at σ=5 a full sampler run raises TPR@1%FPR from 0.46 to 0.64 (AUC 0.84); broader impact now cites these numbers |
| S18 | done (round 2) | Broader impact: only a training-set holder can run the swaps; the k-NN approximation sentence was added in round 2 |
| S19 | done | Checklist item 10 aligned with the broader impact |

## Answers to seat questions (short)
- **EIC Q1 (venue/cycle)**: NeurIPS 2027.
- **EIC Q2 / Domain Q1 (what changes for prior work)**: no claim that prior conclusions change; see R3.
- **Methodology Q1 (equivalence)**: no margin was pre-specified for the first run; a confirmatory run with margins fixed in advance (half the 2000-image models' differences) puts all 35 testable cells inside them (R7, Round-4 changes).
- **Methodology Q2 (fold variance)**: five folds run (R9).
- **Methodology Q3 (hand-over)**: recorded (S7).
- **Perspective Q1 (what the swap adds to MI)**: the noise level at which the training set matters (R12).
- **Perspective Q2 (feature space)**: SSCD check (R13).
- Remaining questions are answered by the corresponding R/S rows.

## Not done (needs new training or an author decision)
1. (done in E5: recipe-matched 50000-image model; second 2000-image run.)
2. (done in E6: Dodson exchange, Bertrand axis, fixed hand-over, per-record MI.)
4. Release of the subset checkpoints (S9): text says "will be released with the paper"; please confirm or revert.

## Gates (2026-12-07, round 3)
- Builds: B_neurips 61 pp (References start on p. 9), B_iclr 55 pp (Conclusion p. 9, AI Use from p. 10), B_tmlr 57 pp; no `??`.
- supp_B 71.1 MB, includes `results/paperB_rr_20261206/PAIRED_ALL.{json,md}`.
- `verify_paper_numbers.py` 976 passed / 0 failed; notation lint clean.

## Gates (2026-12-05, round 2)
- Builds: B_neurips 60 pp (Conclusion and References start on p. 9), B_iclr 54 pp (Conclusion p. 9), B_tmlr 55 pp; no `??`.
- supp_B 71.1 MB, includes `paperB_feature_copies_paired.py` and `results/paperB_rr_20261205/`.
- `verify_paper_numbers.py` 950 passed / 0 failed (stale strings updated; new checks for the SSCD paired readouts and the s = 2, 0.5 differences); `paperB_verify_swaprep.py` passes; notation lint clean.

## Gates (2026-12-03)
- Builds: B_neurips 56 pp (main text ends p. 8), B_iclr 50 pp, B_tmlr 51 pp; no `??`.
- supp_B 70 MB (large E3 arrays omitted with regeneration notes in build.py).
- `paperB_verify_swaprep.py` passes (new checks for `tab:seen-unseen` and `tab:public-checks`); `paperB_verify_swap` 215/215; notation lint clean; `verify_paper_numbers.py` 882 passed / 8 failed (same 8 as before the revision).
