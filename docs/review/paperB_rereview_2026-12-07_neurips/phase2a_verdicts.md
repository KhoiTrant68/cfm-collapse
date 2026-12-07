[LEGACY-NO-CONTRACT]
# Phase 2A: Evidence Verdict (persuasion-blind), paper B second re-review

- **Mode**: re-review in explicit legacy mode (`ARS_RE_REVIEW_LEGACY=1`). Records follow the field set of the archived `shared/contracts/re_review/legacy/v1_0/verdict_record.schema.json`. This markdown is not machine-validated. Extra context (obligation class, notes) sits in markdown outside the JSON blocks, so each JSON block keeps to the schema's fields.
- **round_id**: `paperB-rereview-2026-12-07-neurips`
- **Phase-1 artifact read**: `phase1_precommitment.md`, file sha256 `11a0224c411ffdc2089fd867b2aeeea1514563bf9d2208c2c70a6b2f761f40ef`. I recomputed it before reading, and it matches the dispatch. This is the revision-blind Phase-1 output committed on 2026-12-05 against the Round-1 (2026-12-03) roadmap, reused unchanged so the yardstick stays the same between rounds. Its internal `round_id` line (`paperB-rereview-2026-12-05-neurips`) is the commit round, not this one. The schema's `precommitment_hash` is defined over a JCS-canonical JSON artifact. The legacy Phase-1 output is markdown, so the file sha256 above is the binding hash. No JCS hash is invented.
- **Phase-1 output handling**: read as fenced data `<phase1_output>`. Every must_fix/should_fix verdict is assigned against the committed operationalization. Where a record allows it, `equivalence_policy: allowed` is applied, and each such use is noted. There are no dissents.
- **Inputs read**:
  - `manuscript_original.txt` (Round-1 PDF, 54 pp).
  - `manuscript_revised.txt` (current `submit/B_neurips/main.pdf`, 61 pp). Its sha256 `da43a5d9…6e96` equals that of a fresh `pdftotext -layout` of the PDF, so the text is the current PDF.
  - The header of `submit/B_neurips/main.tex`, for the style line.
  - From the previous round (`paperB_rereview_2026-12-05_neurips/`), only `phase2a_verdicts.md` and `manuscript_revised.txt`, used to re-check the old new issues and to locate what changed since 12-05.
  - `results/paperB_rr_20261206/PAIRED_ALL.md`, only to check the public-model paired intervals the manuscript prints. They match.
- **Not read (withheld until 2B)**: every `revision_response.md`, the 12-05 `verification_review_report.md` and `phase2b_traceability.json`, every other `docs/` file, and git log messages. Nothing here relies on or anticipates the author's arguments.
- **Verdicts judged afresh**: every verdict below comes from the current evidence, not from the 12-05 verdicts. Where a verdict equals last round's, the anchors were re-located in the current text.
- **Anchor convention**: `l.N` is the review line number printed in the revised PDF text. `txt l.N` is the line of `manuscript_revised.txt`, used for captions, tables and footers, which carry no review line numbers. `orig l.N` / `orig txt l.N` are the same for `manuscript_original.txt`. Quotes are verbatim from the revised text, apart from pdftotext ligature and spacing artefacts.

## Page limit and style footer

- **Page limit: passes.** The main text runs from page 1 to page 9:
  - §5 Limitations starts on page 8, and page 8 ends at l.291 (txt l.520).
  - §6 Conclusion ends at l.318 on page 9.
  - References start at l.319 on page 9; the page-9 footer is at txt l.574.
  - Broader impact (l.496), the AI-use and reproducibility statements, the appendix and the checklist (l.1627 on) all follow the references, as NeurIPS allows.
  - The PDF has 61 pages in total.
- **Style footer / venue line: still names the wrong cycle.**
  - txt l.53 reads 'Submitted to 40th Conference on Neural Information Processing Systems (NeurIPS 2026). Do not distribute.'
  - `main.tex` l.6 loads `\usepackage{neurips_2026}`, and `submit/B_neurips/neurips_2026.sty` is the style file used.
  - The source comment about a 2027 target, noted last round, is no longer in the header.
  - The venue line is judged under REV-R1.

---

## must_fix

### REV-R1 (must_fix; verified_by EIC, Journal-Fit Reviewer / NeurIPS AC)

```json
{
  "item_id": "REV-R1",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: txt l.53 footer 'Submitted to 40th Conference on Neural Information Processing Systems (NeurIPS 2026). Do not distribute.'",
    "text: l.117-118 'All works cited here, including the 2026 preprints, appeared before this submission and are treated as prior work.'",
    "text: l.390-392 'arXiv preprint arXiv:2603.13419, 2026. URL https://arxiv.org/abs/2603.13419v3. Version 3, revised 8 October 2026.'",
    "text: l.386 'Spectral signatures of memorization basins in diffusion trajectories. arXiv preprint arXiv:2611.01775, 2026.'",
    "text: l.333-334 and l.400-401 'In Advances in Neural Information Processing Systems (NeurIPS), 2026.' (Beltran-Velez et al.; Kim et al.)",
    "text: l.1529 'paired bootstrap intervals over the 500 latents (4000 resamples, seed 20261205)'; l.552 'paperB_robustness_20261130.py'"
  ],
  "change_summary": "Since Round 1 the manuscript adds one §2 sentence that classes every cited work, the 2026 preprints included, as prior work. Dodson et al. is now engaged through a re-run (§4.2), and Sesmat et al. and Kaiser and Kollmann are placed in the §2 membership-inference paragraph. The footer still names NeurIPS 2026, and the set of 2025/2026 arXiv identifiers is identical to the original's.",
  "residual_gap": {
    "text": "(a) fails. The footer names NeurIPS 2026, whose deadline is in May 2026. The reference list holds works revised in October 2026, a November 2026 preprint (arXiv 2611) and two NeurIPS 2026 proceedings papers. The manuscript itself carries analysis seeds and script names dated 30 November to 5 December 2026. The new sentence now explicitly classes all of these as having 'appeared before this submission'. Under the printed cycle that is impossible, so the footer/date inconsistency is now stated rather than implicit. (b) is met only in blanket form. 'All works cited here' sits at the end of §2 and does not say whether it covers the A.2-only 2026 references (Briq, Cheng, López Amado, Verma, Jaziri, Li 2026a/b, Beltran-Velez, Kim). (c) is met for Dodson et al. and adequately for Sesmat, Kaiser and Kollmann, and Liu et al. 2026. Fix: make the footer/venue line name a cycle whose deadline follows the latest-dated reference (NeurIPS 2027), or mark the post-deadline works concurrent, and scope the classing sentence to the whole paper.",
    "residual_magnitude": "must_fix"
  },
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- **Why PARTIALLY_ADDRESSED and not NOT_ADDRESSED.** The manuscript now does part of what the criterion asks: it classes the 2026 works, in §2, as the criterion allows. That matches the shape of the committed partial pattern "the works are classed but …". The footer, which is condition (a), is unchanged, so the core of EIC W1 remains. That is why the residual is graded must_fix.
- **MADE_WORSE discriminators considered and not applied.**
  - No references were added; the arXiv-ID set is identical to the original's.
  - No work was relabelled concurrent.
  - The venue line itself is unchanged.
  - The new sentence makes the contradiction explicit. But it is the same inconsistency the original carried implicitly, not a new one.
- **Deferred to Phase 2B**: part (d), whether the venue named in the response letter matches the footer.

### REV-R2 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R2",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.57 '• A held-out test for denoiser swaps (Sections 3 and 4.2).'",
    "text: l.61 '• Where the training set matters (Table 1). On the subset models it matters from the highest swap level'",
    "text: l.66-67 '• An expected null, checked (Table 2). On the public model no seen-minus-unseen difference is detected in pixel space at a resolution of about 7 points'",
    "text: l.188 'Where the training set matters. On the subset models the test is informative (Table 1, Figure 2).'",
    "text: l.208-211 'The public model: an expected null. ... This is the outcome that the insensitivity of generalising models to which images they saw predicts [Kadkhodaie et al., 2024, Zhang et al., 2024]'"
  ],
  "change_summary": "The contribution list leads with the held-out test, then the subset/2000-image contrasts as the informative result, then the public model as 'An expected null, checked'. §4.2 puts 'Where the training set matters' before 'The public model: an expected null'. The Round-1 §2 'What we add is the combination' is gone.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

### REV-R3 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R3",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.247-251 'In the model exchange of Dodson et al. [2026] (Figure 3c), the 500-image model outside σ ∈ [0.14, 8.4] and the public model inside gives 0.4% copies, and the reverse 92.2% (the 500-image model alone: 96.2%), consistent with their finding that this band decides copying; against unseen images both give at most 0.2%, so the copies they locate in the medium-noise band are specific to the training images.'",
    "text: l.1541-1544 'Model exchange [Dodson et al., 2026]: share of copies (d1 /d2 < 1/3) against the 500-image model's training images and against 500 training images outside its subset: 500-image model alone 0.962 and 0.002; ... the reverse 0.922 and 0.002.'",
    "figure: Figure 3(c) caption, txt l.419-420 'The model exchange of Dodson et al. [2026] (one network inside σ ∈ [0.14, 8.4], the other outside): share of samples that copy a training image (filled) or an unseen image (hollow).'"
  ],
  "change_summary": "Branch A is met. The manuscript re-runs Dodson et al.'s published EDM model exchange with a seen and an unseen reference, states the models and reference sets, reports both arms, and says what the test adds to the published reading. It also gives a seen/unseen re-reading on the time axis of Bertrand et al.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes (advisory; the verdict is unchanged):
- **The Bertrand reading overstates sameness.**
  - l.74-75 says the copies of the hybrid sampler on the public model past t ≈ 0.6 'appear equally for unseen images'.
  - l.253-254 gives 96% against 93% at t = 0.83.
  - Table 21 (txt l.3064-3065) gives that difference as +0.028 [0.004, 0.054], an interval that excludes 0. At t = 0.5 (s = 1) the difference is +0.040 [0.006, 0.074].
  - The 'equally' wording is judged under REV-R7. The re-run under Branch A is unaffected.
- **A.2 tension remains.** A.2 (l.640-643) still calls the τ-axis alignment 'not a like-for-like comparison'. The main-text reading is on the paper's own exact→net runs and does not claim to correct Bertrand's τ ≥ 0.3, so the MADE_WORSE discriminator does not fire.

### REV-R4 (must_fix; verified_by R2, Domain)

```json
{
  "item_id": "REV-R4",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: title, txt l.1-2 'Copying or Just Converging? A Held-Out Test for Memorisation in Diffusion Samplers'",
    "text: l.5-7 'We add a held-out test: the same swaps with the exact field built from as many images the network never saw. Only the seen-minus-unseen difference is specific to the training set.'",
    "text: l.7-8 'On class-conditional EDM models of CIFAR-10 with a deterministic sampler'",
    "text: l.12-13 'For the public model (all 50000 images, 200 Mimg, augmentation) we detect no difference in pixel space'"
  ],
  "change_summary": "The title is about the held-out test and drops the 'Chosen Early, Landed Late' slogan. The abstract runs confound → held-out test → subset models (training-specific from every swap level) → public model (no pixel-space difference detected; a small feature-space difference). Dataset and model scope are stated.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

### REV-R5 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R5",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.69-71 'A per-trajectory landing condition, stated and proved in the appendix (Theorem A.4), names the quantities we measure; no experiment here tests it.'",
    "text: l.128-131 'Appendix A.4 gives a condition on that error, for one trajectory at a time, under which a learned trajectory lands on a training image (Theorem A.4). We use it only to name the quantities we measure; no experiment of this paper tests it.'",
    "text: l.303-305 'No prediction derived from Theorem A.4 was stated in advance and tested; the measurements are compatible with the theorem but are not evidence for it.'",
    "text: l.263-264 'We read Theorem A.4 as a description of how landing happens, not as a test for memorisation.'"
  ],
  "change_summary": "Branch B. The theorem lives in Appendix A.4, and the main text keeps only pointers with no-test disclaimers. The Round-1 l.169-170 'decided by the contraction' sentence survives only in the appendix, in the theorem's idealised setting.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Note:
- Branch B is applied under `equivalence_policy: allowed`. The appendix-pointer clause inside contribution bullet 3 is a pointer with a disclaimer, not a contribution claim.

### REV-R6 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R6",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.8-12 'models trained here on 500 to 2000 images (10 Mimg, no augmentation) ... For the public model (all 50000 images, 200 Mimg, augmentation)'",
    "text: l.18-20 'A model trained with the subset recipe on all 50000 images behaves like the public model, so on these models the contrast follows the training-set size rather than the training length or augmentation.'",
    "text: l.201-207 'The 50000-image model trained with the subset recipe (10 Mimg, no augmentation) removes that difference, and it behaves like the public model ... it is an observation on five subset models and one model per recipe at 50000 images, not a scaling law.'",
    "text: l.199-200 'The undertrained 1000-image model shows no =L gap but lands on its training images from s = 1.33 against 0.39; we do not use it as evidence about fully trained models.'",
    "table: Table 1 row '50000, subset recipe 1.000 0.904 0.918 −0.014 [−0.048, 0.022] 0.406 0.382 +0.024 [−0.034, 0.084] 0.53 0.54' (txt l.264)"
  ],
  "change_summary": "Both recipes are named in the abstract. A recipe-matched 50000-image model is reported in Table 1 and backs the contrast sentences, which are scoped to 'these models'. §5 (l.285-288) adds that it is one run at one recipe. The 1000-image model is excluded as evidence about fully trained models.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes (advisory; carried observation, not decision-relevant):
- The recipe-matched 50000-image model's training adequacy is still not characterised. It is trained for 10 Mimg (200 epochs), with no sample-quality or convergence check.
- §5 l.279-280 counts 'four fully trained subset models' and lists the 50000-image model separately, without any adequacy statement.

### REV-R7 (must_fix; verified_by R1, Methodology)

```json
{
  "item_id": "REV-R7",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 1 caption, txt l.247-252 '∆: seen minus unseen, with a paired bootstrap 95% interval over latents (4000 resamples; every level and criterion in Tables 20–22). ... No equivalence margin was fixed in advance, so the intervals give the resolution of the comparison.'",
    "table: Table 20, txt l.3050-3051 'public (50000) −0.012 +0.006 +0.004 −0.006 −0.008 +0.002 +0.002 +0.002 / [−0.072, 0.046] [−0.054, 0.064] [−0.034, 0.042] [−0.032, 0.020] [−0.024, 0.006] [−0.008, 0.012] [0.000, 0.006] [0.000, 0.006]'",
    "table: Table 22, txt l.3100-3101 'public (50000) +0.03 +0.04 +0.00 +0.00 +0.04 +0.07 +0.00 +0.00 / [−0.03, 0.10] [−0.04, 0.11] [−0.06, 0.07] [−0.06, 0.07] [0.00, 0.08] [0.00, 0.13] [−0.02, 0.02] [−0.02, 0.02]'",
    "text: l.208-210 'every paired difference in =L lies within [−0.08, +0.07] at all eight swap levels, and the half-landing level is 0.56 for both sets (ratio 1.00, 95% interval [0.94, 1.07]).'",
    "text: l.268-270 'Its resolution on the public model is about 7 points of =L and about 7% of the half-landing level (95% paired intervals); a smaller training-set-specific effect is not excluded, and we did not fix an equivalence margin before the run.'",
    "text: l.1497-1503 'On the public model 3 of the 40 level-wise intervals (=L and the four landing shares at eight levels) exclude 0, all in the landing share and positive: +0.040 [0.006, 0.074] at s = 1 and +0.028 [0.004, 0.054] at s = 0.2 under d1 /d2 < 1/3, and +0.036 [0.012, 0.062] at s = 0.1 under d1 /d2 < 0.2 ... That all four are positive is consistent with a training-set-specific effect of a few points that the comparison does not resolve (Section 5).'"
  ],
  "change_summary": "Since the 12-05 round, paired intervals for =L at every swap level (Table 20), for the landing share under every criterion (Table 21) and for the half-landing log ratio under every criterion and convention (Table 22) were added in Appendix F, with a Table 1 pointer. The Table 1 caption now states that no margin was fixed and that the intervals give resolution. The 'no difference detected at resolution X' wording is kept.",
  "residual_gap": {
    "text": "(b) still fails. No equivalence margin is stated or derived from an external quantity, and the caption and §5 say so. Under the Phase-1 note, the resolution fallback without a margin is PARTIALLY_ADDRESSED. (a) is met in substance: Table 1 covers the levels it shows, and Tables 20-22 cover every level and the half-landing level. Table 1 itself still has no interval for the half-landing level, which is given only in the text (l.209-210) and Table 22. (c) has a new gap. Three main-text sameness phrasings are not supported by the appendix's own intervals, and the main text never mentions the uncorrected exclusions of 0 that Appendix F reports. (1) l.74-75 says the hybrid-sampler copies past t ≈ 0.6 'appear equally for unseen images', but at t = 0.83 the difference is +0.028 [0.004, 0.054] (Table 21). (2) The abstract and l.66-67 say 'no seen-minus-unseen difference is detected in pixel space', but under the paper's primary criterion at s = 1 the landing share differs by +0.040 [0.006, 0.074]. (3) l.49-50 says 'every paired difference lies within ±0.08' without restricting it to =L, but a Table 21 landing interval reaches 0.096 ([−0.004, 0.096], s = 1, d1/d2 < 0.5). Fix: state a margin, or keep the resolution wording and add one main-text sentence reporting the 3-of-40 positive uncorrected exclusions; replace 'equally' at l.74-75 and l.235-236; restrict l.49-50 to =L. (d) is met: the Table 1 differences match the arm values in every row (checked), and the Table 20-22 values match `results/paperB_rr_20261206/PAIRED_ALL.md`.",
    "residual_magnitude": "should_fix"
  },
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Note:
- MADE_WORSE was considered and not applied. The abstract, §4.2 and the conclusion do not make the sameness claim stronger than in the previous version. The 'appear equally' sentence was already in the 12-05 text. The appendix discloses the exclusions candidly, so the defect is that the main text omits them, not that it misstates the intervals.

### REV-R8 (must_fix; verified_by R1)

```json
{
  "item_id": "REV-R8",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.171-177 'Before the run we stated one comparison, =L at s = 1 and 0.5, with two readings ... Neither reading held as written: the public model does not fall, and the 500-image models fall by 9.8 and 13.6 points at s = 1 and by 5.0 and 5.8 at s = 0.5 (Appendix F). Everything else below, including =L at s = 5 and the landing comparison, was chosen after the first runs and is exploratory.'",
    "table: Table 1 caption, txt l.251 '=L at s = 1 was stated before the run; † marks exploratory columns.' and header '=L at s = 5†', 'half land from s =†' (txt l.256)",
    "text: l.273-275 'The readings we stated before the run concerned =L at s = 1 and 0.5 only, and neither held as written (Section 4.2); the s = 5 and landing comparisons are exploratory.'"
  ],
  "change_summary": "The failure of the pre-stated readings is in the main text next to Table 1 and again in §5. Table 1 marks the s = 5 and landing columns as exploratory. The Appendix F disclosure is kept.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Notes:
- (c) holds: no main-text sentence uses confirmatory language for the s = 5 or landing contrasts.
- Residual observation only, since it is outside `fully_addressed` per the Phase-1 note: s = 0.5 is still not tabulated in the main text. It is now given in the text with paired intervals (l.193-195, Appendix F).

### REV-R9 (must_fix; verified_by R1)

```json
{
  "item_id": "REV-R9",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 2 row 3, txt l.315 '3 seen, five disjoint folds (range) 0.862–0.922 0.364–0.402 0.56–0.60'",
    "table: Table 2 row 5, txt l.317 '5 seen, all 5000 per class 0.896 0.306 0.51'",
    "text: l.212-217 'The unseen arm's =L falls inside the range of five disjoint seen folds, and its half-landing level at the lower edge of that range. ... Reference density matters more than whether the images were seen: with all 5000 training images per class, =L at s = 5 is 0.306 instead of 0.384, so we compare the two arms only at equal density.'",
    "text: l.243-244 'The two sets differ in density (200 against 1000 images per class), so only the comparison between the two networks at the same set is controlled.'",
    "table: Table 1 caption, txt l.245 'or for the public model 1000 training against 1000 test images per class'"
  ],
  "change_summary": "Five disjoint seen folds with their range and an all-5000-per-class row explaining 0.51 against 0.56 were already present. Since 12-05, the density mismatch of the fixed hand-over is stated at the main-text comparison itself (l.243-244), no longer only in Appendix F.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Notes:
- (c) is now met: the mismatch is stated where the comparison is made.
- The remaining cross-set sentence (l.244-245, 'pulls toward its own training images and not toward other images') is conservative under the stated mismatch. The unseen set is the denser one, and denser references make landing easier, yet the 2000-image model lands 0.006 against it.

### REV-R10 (must_fix; verified_by R1)

```json
{
  "item_id": "REV-R10",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 1 rows '500, first ... ≥ 5 0.15', '500, second ... ≥ 5 0.14', '2000 0.472 0.934 0.808 ...', '2000, second run 0.468 0.906 0.844 +0.062 [0.022, 0.102] 0.584 0.318 +0.266 [0.208, 0.324] ≥ 5 0.22' (txt l.258-263)",
    "table: Table 1 caption, txt l.252-254 'a second 2000-image model (subset and training seed 1) and the same architecture trained with the subset recipe (10 Mimg, no augmentation, training seed 0) on all 50000 images'",
    "text: l.1270-1273 '50 images per class with subset and training seed 0 (the first 500-image model) and seed 1 (the second), and 200 images per class with seed 0 (the 2000-image model) ... (100 images per class; subset and training seed 0)'",
    "text: l.1508-1509 '(subset seed and training seed are the same number, so the two cannot be separated)'",
    "text: l.270-273 'The intervals are over latents of one network and one reference draw; the spread over five seen folds (up to 6 points of =L), over two latent seeds (2.4 points at s = 5) and between the two 500-image training runs (3.8 points of unseen =L at s = 1) is of the same order'",
    "text: l.206-207 'it is an observation on five subset models and one model per recipe at 50000 images, not a scaling law.'"
  ],
  "change_summary": "Per-run values for both 500-image and both 2000-image runs, the between-run spread, the tied subset/training seed for every run (now including the two models added in revision, in the Table 1 caption) and a scaling sentence scoped to the runs performed.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Note:
- (b) is met for every run. The two models added in revision are covered in the Table 1 caption rather than in Appendix E 'Models and sampling' (l.1268-1274), which still lists only the original models. The criterion allows 'the text or Appendix E'.

### REV-R11 (must_fix; verified_by R2)

```json
{
  "item_id": "REV-R11",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.97-104 'Generalising diffusion models depend little on which training images they saw: networks trained on disjoint halves of a dataset produce nearly the same image from the same noise [Kadkhodaie et al., 2024], and different architectures and training runs map the same noise to the same image [Zhang et al., 2024]. ... These results predict our public-model outcome ... The held-out test confirms this prediction and measures where, and by how much, models that memorise depart from it.'",
    "text: l.210-211 'This is the outcome that the insensitivity of generalising models to which images they saw predicts [Kadkhodaie et al., 2024, Zhang et al., 2024]'",
    "text: l.493-495 'Huijie Zhang, Jinfan Zhou, Yifu Lu, Minzhe Guo, Peng Wang, Liyue Shen, and Qing Qu. The emergence of reproducibility and generalizability in diffusion models. In International Conference on Machine Learning (ICML), 2024. arXiv:2310.05264.'"
  ],
  "change_summary": "§2 cites Kadkhodaie et al. for the disjoint-subset result and Zhang et al. for reproducibility. Both are tied to the public model's outcome as a prediction, with the test's addition stated, and §4.2 repeats the link.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

Note (carried minor slip, not decision-relevant):
- A.2 l.630-632 still attributes 'disjoint halves' to both Kadkhodaie and Zhang. §2 attributes it correctly.

### REV-R12 (must_fix; verified_by R3, Perspective)

```json
{
  "item_id": "REV-R12",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.497-499 'Comparing a model on training images and on held-out images is already the standard baseline of membership inference [Carlini et al., 2022]; our consequence for sensitive data is narrower.'",
    "text: l.501-502 'the held-out comparison, applied to swaps, adds the noise level at which the training set starts to matter.'",
    "text: l.506-507 'we have not compared it with established copy detectors, and we offer it as a hypothesis for audits, not a recommendation.'",
    "text: l.110-116 'Comparing a model on training images and on held-out images is the standard baseline of membership inference [Carlini et al., 2022] ... What the swaps add to that comparison is a noise level along the sampler's own trajectory'"
  ],
  "change_summary": "The broader-impact statement names MI practice as the baseline, states what the swaps add (a noise level), and words the nearest-image distance as a hypothesis. §1/§2 are consistent and make no prescriptive audit claim.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

### REV-R13 (must_fix; verified_by R3)

```json
{
  "item_id": "REV-R13",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.12-17 'we detect no difference in pixel space ... In a copy-detection feature space a small seen-higher landing difference remains (+0.10 at σ = 1, against +0.93 for the 2000-image model).'",
    "text: l.217-222 'In the SSCD feature space a small difference remains: exact→net endpoints are feature-space copies at s = 1 for 0.808 of samples against seen and 0.708 against unseen images (+0.100, [0.052, 0.148]), and the half-landing levels are 1.44 and 1.31 (ratio 1.10, [1.05, 1.15]), against +0.93 and a ratio of at least 17 for the 2000-image model'",
    "text: l.1528-1536 'paperB_feature_copies_paired.py recomputes these readouts per sample and gives paired bootstrap intervals over the 500 latents ... The public model therefore shows a small seen-higher difference in this feature space that pixel space does not resolve.'",
    "text: l.507-509 'All of this concerns near-exact copies in pixel space (with a feature-space check in Appendix F, where a small seen-higher difference remains on the public model)'",
    "text: l.275-277 'Every readout concerns near-exact copies in pixel space or in one copy-detection feature space, whose threshold was set for higher-resolution images and is applied here to upsampled 32 × 32 images; partial or structural replication is not measured.'",
    "text: l.314-315 'On the public model the test detects no difference in pixel space at a resolution of about 7 points'"
  ],
  "change_summary": "Since 12-05: the SSCD readouts now carry paired intervals, and the abstract, contribution bullet 3, §4.2, the broader impact statement and §5 now report the small seen-higher feature-space difference instead of 'the same result'. The pixel-space null is scoped 'in pixel space' in the abstract, §1 and the conclusion.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

Notes:
- Branch B: a feature-space rerun for the public and 2000-image models, seen and unseen, with privacy-facing sentences that now match it. Landing only: the reason feature-space =L is not meaningful is given at l.1536-1537.
- Branch A also holds: every privacy-facing public-model sentence is scoped to pixel space or to the stated feature space.
- The abstract's '+0.93' for the 2000-image model falls in the appendix range '+0.91 to +0.94 for s ≥ 1' (l.1533-1534).

---

## should_fix

### REV-S1 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S1",
  "verdict": "NOT_ADDRESSED",
  "evidence_anchor": [
    "text: l.290-292 'The learned experiments (Appendix A.5) use five seeds, the synthetic problems d ≤ 10, and the inpainting experiments one mask and N =2000, with instance and optimisation randomness confounded there.'",
    "text: l.294-298 'Scope of the theory. The landing condition and the transfer theorem are conditional on the error along learned trajectories ... On EXP-1 this error exceeds the training-law error by orders of magnitude near t = 1 (Appendix D). At positive bandwidth the transfer bound is only local (Theorem A.5(b)), so it does not explain the off-atom CIFAR-10 inpainting samples of Appendix D.'",
    "text: l.145-147 'That trained networks approach the exact endpoint at hard conditioning, late in training, and the relative error along the sampler's own trajectories are reported in Appendices A.5 and A.7.'",
    "absence: the main-text figures and tables are Figures 1-3 and Tables 1-2; the posterior-concentration comparison is still appendix-only (Figure 11, caption txt l.2548, referenced at l.94 and l.178)"
  ],
  "change_summary": "No change on this item. §5 still discusses EXP-1, the synthetic problems, inpainting and the transfer theorem, which the main text introduces only by the one-line pointer at l.145-147. The posterior-concentration figure is still appendix-only.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

### REV-S2 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S2",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.182-184 'the nearest reference image of the network's state at the swap level, which is the argmax of the exact posterior weights there, agrees with =L within 0.04 on every model for s ≤ 1, on both reference sets (Appendix F).'",
    "text: l.1486-1489 'The state readout, the nearest reference image of the network's state at the hand-over step, is within 0.04 of =L on every model and both reference sets for s ≤ 1 (public model at s = 1: 0.902 and 0.908 against =L 0.900 and 0.896).'",
    "absence: Table 1 (txt l.243-264) has no state-argmax column; §1 (l.21-82) does not say the =L readout largely coincides with the state's nearest image"
  ],
  "change_summary": "Unchanged since 12-05. The state-argmax comparison is in §4.2 text and Appendix F for both reference sets, but not in the control table and not in §1.",
  "residual_gap": {
    "text": "Add the state-argmax next to =L in Table 1 (or its successor), and one §1 sentence saying the =L readout largely coincides with the state's nearest image.",
    "residual_magnitude": "consider"
  },
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

### REV-S3 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S3",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 21 caption, txt l.3058-3060 'Seen minus unseen share of exact→net endpoints on a training image at every swap level, under each on-atom criterion of Table 15, for the two models trained on all 50000 images (paired 95% intervals as in Table 20).'",
    "table: Table 22 caption, txt l.3084-3087 'Log ratio of the seen to the unseen half-landing level under each on-atom criterion, on the nominal axis and with the switch at the geometric mean of the two schedule levels around s (paired 95% intervals).'",
    "text: l.222-226 'Under the four on-atom criteria and the two switch-placement conventions of Appendix F, the public model's seen and unseen half-landing levels differ by at most 7% (0.19 and 0.18, 0.56 and 0.56, 1.22 and 1.17, 0.148 and 0.148)'",
    "absence: no table gives the seen and unseen =L under the geometric-mean switch convention (Table 20 is nominal only; Table 14 gives the geometric-mean =L for the seen reference only)"
  ],
  "change_summary": "Since 12-05, paired seen-minus-unseen intervals were added for the half-landing level under every criterion and both conventions, for all seven models (Table 22), and for the landing share under every criterion (Table 21). The text states that the conclusion holds.",
  "residual_gap": {
    "text": "The committed pattern names =L under both conventions. =L under the geometric-mean switch placement is not given for the unseen arm, so no paired =L difference is given under that convention. Table 22 gives log ratios, not the seen and unseen levels themselves, except the four public-model pairs in the text.",
    "residual_magnitude": "consider"
  },
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

### REV-S4 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S4",
  "verdict": "MADE_WORSE",
  "evidence_anchor": [
    "absence: no occurrence of 'companion' or '[Anonymous, 2026]' anywhere in the revised manuscript; the original's §3 'Overlap with the companion submission' paragraph (orig l.132-137), §2 'Companion work [Anonymous, 2026]' (orig l.72), A.2 (orig l.544) and the reference (orig l.317) are all absent",
    "text: l.1051-1052 'The no-atom statement used in Appendix A.3 is the following lemma, which we state and prove here. Lemma B.3 (Regular learned fields).'",
    "text: l.724 'Propositions A.1 and A.2 and Theorem A.3 are known (references in their headings); we restate them'"
  ],
  "change_summary": "Unchanged since 12-05. Every disclosure of the companion submission is gone, including the original statement that Lemma B.3 and its proof are taken from the companion. Lemma B.3 is kept and presented as stated and proved here, with no attribution and no shared/not-shared statement.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- The generic should_fix MADE_WORSE discriminator fires against the original. The subject of S4 was the overlap disclosure, and it is now removed while the formerly shared Lemma B.3 remains.
- The manuscript alone cannot show whether the companion still exists or still contains Lemma B.3. If it does not, `scope_correction` in 2B is the admissible path.

### REV-S5 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S5",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: checklist l.1820-1824 'Answer: [No] Justification: Only in part: Appendix E (paragraph \"Compute\") gives the GPU type and training length of the subset models and the measured run time of each kind of EDM measurement; it does not give training wall-clock times or the compute of the synthetic and U-Net experiments.'",
    "text: checklist l.1977-1981 'and were used to cross-check printed numbers against the result files and to read the written proofs for errors; every proof was written and verified by the authors, and no result depends on a model's check.'",
    "text: l.1286-1291 'Compute. Each subset model is trained on one NVIDIA A30 GPU for 10 Mimg ... The runs of Appendix F used one NVIDIA H100 GPU, one to two minutes per run.'"
  ],
  "change_summary": "Checklist Q16 states explicitly that LLMs were used to read the proofs for errors. Q8 is still [No]: training wall-clock times and synthetic/U-Net compute are missing.",
  "residual_gap": {
    "text": "Add training wall-clock times and the synthetic/U-Net compute, plus the compute of the 50000-image subset-recipe model (10 Mimg on 50000 images), then answer Q8 [Yes] with a pointer.",
    "residual_magnitude": "should_fix"
  },
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

### REV-S6 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S6",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 2 row 4, txt l.316 '4 unseen, test set deduplicated (9593) 0.902 0.402 0.57'",
    "text: l.1514-1517 'removes from the test set the 407 images whose nearest training image is closer than the 3.3% quantile of that distance or than 0.7 times the distance to the second-nearest training image, an approximation in pixel space of the near-duplicates that Barz and Denzler [2020] replace (we do not use their files).'",
    "text: l.213-215 'Removing the 407 test images closest to the training set, an approximation of the deduplication of Barz and Denzler [2020], moves no readout by more than 0.02.'"
  ],
  "change_summary": "Public-model unseen arm rerun with a stated pixel-space near-duplicate threshold (407 removed), with values and the change reported.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-S7 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S7",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.229-235 'We recorded the hand-over state ... Compared within bins of this ratio, the 500- and 2000-image models land from every bin on their training images and from almost none on unseen images (at s = 1, 1.00 against at most 0.01 in every bin), so their training-set specificity sits in the late field, not in the hand-over.'",
    "text: l.235-238 'The public model lands equally from equal hand-overs (0.76 and 0.76 for d1 /d2 ∈ [0.5, 0.7) at s = 0.5), and its landing depends strongly on the hand-over ... Its late landing is therefore what its late field does from a given distance, for any reference images.'",
    "figure: Figure 3(a)-(b) caption, txt l.413-418"
  ],
  "change_summary": "The paper records the hand-over state, reports landing in hand-over-ratio bins for the public and subset models, and runs a fixed-hand-over intervention. It states how much the late field contributes, as opposed to the hand-over.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-S8 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S8",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.61-64 'On the subset models it matters from the highest swap level: the 500-image models reach and land on their training images from σ = 5, and the 2000-image model, half of whose samples are new, lands on its training images from every swap level.'"
  ],
  "change_summary": "The contribution clause on the 2000-image model claims landing only, with no 'settles'.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-S9 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S9",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.529-533 'The six EDM checkpoints trained here (four subset models, the second 2000-image model and the 50000-image model; 1.3 GB with SHA-256 checksums) exceed the supplement size limit; we will release them with the paper, and until then rerunning their sampling needs retraining them with the included configuration.'",
    "text: checklist l.1748-1750 'The six EDM checkpoints trained here (1.3 GB) exceed the supplement size limit and will be released'"
  ],
  "change_summary": "The release commitment now covers all six trained checkpoints, which fixes last round's 'four' ambiguity. 'Not released' is gone.",
  "residual_gap": {
    "text": "Where the checkpoints will be released is still not named: no anonymised link or location.",
    "residual_magnitude": "consider"
  },
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-S10 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S10",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.185-186 'we therefore read =L as agreement with the nearest reference image, not as a choice of an image'",
    "figure: Figure 1 caption, txt l.87-88 'Vermillion frame: the reference image nearest to the network's sample (=L); grey: another image.'",
    "text: l.134-135 'the readout is =L, agreement with the nearest reference image'"
  ],
  "change_summary": "'Choice' and 'image chosen' are gone from the main-text readout. =L is defined as agreement with the nearest reference image.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

### REV-S11 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S11",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: A.7 l.881-883 'The parameterisation alone does not force the relative error to one: what does is that any denoiser consistent at small noise, D(x; σ) → x, has relative error |x − m⋆ |/|x − a| → 1 at a state that stays a bounded distance from its image'",
    "text: A.7 l.891-892 'The rise of ϱ to one at the last levels on off-atom samples therefore follows from consistency at a bounded distance and says nothing more about the sample'",
    "text: l.258-260 'the samples a 500-image model copies keep the relative error well below one until the last steps, and new samples approach one, as the null field cskip x alone does (Appendix A.7).'"
  ],
  "change_summary": "Since 12-05, the main-text echo no longer says 'as the EDM parameterisation alone does'. It now says 'as the null field c_skip x alone does', which is consistent with the appendix's consistency-at-bounded-distance attribution.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

### REV-S13 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S13",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.301-302 'On EDM models we measure the quantities of Proposition C.1 in EDM coordinates, n = |x − a|, not the distance |tx − a| in the coordinates of Theorem A.4.'",
    "text: A.6 'Coordinates' bullet, txt l.1465-1466 'We measure in EDM's own coordinates, that is, through Proposition C.1, the form that Theorem A.4 takes there.'"
  ],
  "change_summary": "The theorem is appendix-only, under R5. The appendix statement links to its EDM-coordinate form (Prop. C.1) and gives the coordinate change. This is the equivalent fix the operationalization allows.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

### REV-S14 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S14",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.140-142 'A readout that is the same for the two reference sets describes what a denoiser does near any dense set of images; only the seen-minus-unseen difference is specific to the training set'",
    "text: l.268-270 'Its resolution on the public model is about 7 points of =L and about 7% of the half-landing level (95% paired intervals); a smaller training-set-specific effect is not excluded'",
    "text: A.2 l.648-650 'the relative gap between the denoising errors on held-out and on training images, a measure of overfitting and not of copying, is also largest [Kaiser and Kollmann, 2026]'",
    "absence: no sentence reconciles the public model's pixel-space null with train/held-out membership-inference signals reported on CIFAR-10 diffusion models; §2 l.110-114 cites them only as the MI baseline"
  ],
  "change_summary": "Parts (1) and (2) are met: the readout is scoped, and the resolution is stated. Part (3) is unchanged.",
  "residual_gap": {
    "text": "Part (3): add one sentence reconciling the public-model null with known MI train/held-out signals on CIFAR-10 diffusion models. For example, note that those signals concern a different readout (per-record denoising loss) or lie below the stated resolution. A.2's 'a measure of overfitting and not of copying' points that way but does not connect to the public-model result.",
    "residual_magnitude": "consider"
  },
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

### REV-S15 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S15",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.100-102 'Phase-transition and Gaussian-score accounts explain which features are fixed at which noise level from the data distribution alone [Sclocchi et al., 2025, Wang and Vastola, 2024].'",
    "text: A.2 l.632-634 'phase-transition and Gaussian-score accounts fix the features of a sample from the data law alone [Sclocchi et al., 2025, Wang and Vastola, 2024]. These results predict the public-model outcome below.'",
    "text: l.459-461 'Antonio Sclocchi, Alessandro Favero, and Matthieu Wyart. A phase transition in diffusion models reveals the hierarchical nature of data. Proceedings of the National Academy of Sciences, 2025.'",
    "text: l.484-486 'Binxu Wang and John J. Vastola. The unreasonable effectiveness of Gaussian score approximation for diffusion models and its applications. Transactions on Machine Learning Research, 2024. arXiv:2412.09726.'"
  ],
  "change_summary": "Both works are cited in §2 and Appendix A.2 as accounts of when sample features are fixed.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

Note (carried):
- The Wang and Vastola arXiv identifier (2412.09726) still cannot be confirmed offline (reviewer confidence 2/5 that it differs from the TMLR paper's arXiv record). A citation check should confirm it.

### REV-S16 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S16",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.507-511 'of small, class-conditional, unguided CIFAR-10 models with a deterministic sampler and no duplicated training images; partial or structural replication, text guidance, latent models and duplicated data are untested.'"
  ],
  "change_summary": "The broader-impact statement scopes itself to the tested setting and names guidance, latent models and duplicated data as untested. 'Text guidance' is accepted for classifier-free guidance under the equivalence policy.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

### REV-S17 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S17",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.511-512 'Threat model: an attacker who holds candidate records and the model could compare its swap readouts on them'",
    "text: l.513-518 'per-record membership inference on that model is already easy without the exact field: noising each of its 2000 training images and 2000 held-out images to σ ≤ 1 and denoising once separates them perfectly (AUC 1.000; true-positive rate 1.000 at a 0.1% false-positive rate) ... The swaps add a noise level, not a stronger attack.'",
    "text: l.1555-1560 'Membership inference: members are the 2000-image model's training images, non-members the 2000 disjoint training images of Table 1 ... With 2000 non-members a 0.1% false-positive rate is two records.'"
  ],
  "change_summary": "A stated threat model and a per-record reconstruction-based MI evaluation on the 2000-image model, with TPR at 0.1% and 1% FPR.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

Note:
- This relies on the equivalence policy. No swap-readout score is scored against the MI baseline, but the baseline already reaches the ceiling (AUC 1.000) at σ ≤ 1, so 'not a stronger attack' is supported rather than merely asserted.

### REV-S19 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S19",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: checklist l.1851-1855 'The broader impact statement says that held-out comparison is already the baseline of membership inference and what the swaps add to it (the noise level at which the training set starts to matter), limits the reading to near-exact copies on small, unguided, class-conditional CIFAR-10 models, discusses the use of the comparison by an attacker who holds candidate records, and states that the work gives no formal privacy guarantee.'"
  ],
  "change_summary": "The item-10 justification describes the revised broader-impact statement. The 'suits audits rather than deployment' wording is gone.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

---

## consider (no Phase-1 record; decision-inert)

### REV-S12 (consider; verified_by EIC)

```json
{
  "item_id": "REV-S12",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.125-126 'For a class-conditional model the sum runs over the images of the sample's class, so the class field is the unconditional field of that class's images.'",
    "text: l.724 'Propositions A.1 and A.2 and Theorem A.3 are known (references in their headings); we restate them'"
  ],
  "change_summary": "§3 states the per-class reduction, and the background results live in Appendix A.3.",
  "verified_by": "EIC",
  "applied_criterion": "not_precommitted"
}
```

### REV-S18 (consider; verified_by EIC)

```json
{
  "item_id": "REV-S18",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.502-504 'The swaps need the exact field, so only a party holding the training set can run them; they compute exact nearest images over the reference set, and an approximate nearest-neighbour search, which a large training set would need, was not tested.'"
  ],
  "change_summary": "Since 12-05, the broader-impact text states who can run the audit and that an approximate nearest-neighbour version, which large training sets would need, is untested.",
  "verified_by": "EIC",
  "applied_criterion": "not_precommitted"
}
```

---

## Status of the 12-05 Phase-2A new issues and observations

| 12-05 id | status now | evidence |
|---|---|---|
| NEW-1 (Table 1 caption 'trained after the first round') | **Resolved at that location** | Table 1 caption now reads 'Bottom rows: a second 2000-image model (subset and training seed 1) …' (txt l.252-253). 'first round' occurs nowhere in the text. A similar revision-history disclosure appears in Appendix F instead; see NEW-5. |
| NEW-2 (abstract/conclusion range 0.15–0.23 omitted 0.14) | **Resolved** | Abstract l.10 'σ ≈ 0.14 to 0.23' and conclusion l.313-314 'σ ≈ 0.14 to 0.23'. The intro (l.46) and §4.2 (l.191) round the two 500-image models to 's ≈ 0.15', which is an acceptable approximation. |
| NEW-3 (bullet claimed two latent seeds and two 500-image runs for 'each number') | **Partly resolved** | The bullet now reads 'Every number comes with a paired interval, the 500- and 2000-image models with two training runs each; a second latent seed is in Appendix F' (l.64-65), which fixes the run and seed claims. Two residual parts remain: 'Every number comes with a paired interval' still overclaims for Table 1's 'new' and half-landing columns, and §5 l.281-282 says 'The swaps use two latent seeds' although the second seed covers only the seen arm of the five original models (l.1505-1511). Re-recorded as NEW-6. |
| NEW-4 (off-atom shares from unlabelled sample sets) | **Resolved** | §4.1 l.160 '50.1% of 1000 samples off-atom', and the Table 1 caption txt l.250 'New: share of the network's own samples (these 500 latents)'. |
| Obs. R6: adequacy of the recipe-matched model | **Not resolved** (advisory) | No sample-quality or convergence check. See REV-R6. |
| Obs. R3: Bertrand tension / A.2 'not like-for-like' | **Not resolved** (advisory) | A.2 l.643 is unchanged. The 'appear equally' wording is now also contradicted by Table 21; judged under REV-R7. |
| Obs. R11: A.2 'disjoint halves' attributed to Zhang too | **Not resolved** (minor) | A.2 l.630-632. |
| Obs. S15: Wang and Vastola arXiv id | **Unverified** | l.486. |
| Obs. R8: s = 0.5 not tabulated in the main text | **Improved** | Paired s = 0.5 gaps are now in the text (l.193-195) and in Table 20. They are still not in Table 1. |
| Obs. S9: 'four subset checkpoints' ambiguous | **Resolved** | l.529-531 'six EDM checkpoints trained here (four subset models, the second 2000-image model and the 50000-image model …)'. |
| Obs. R13: abstract 'the same result' vs SSCD 1.44/1.31 | **Resolved** | See REV-R13. |
| Obs. S11: main-text 'EDM parameterisation alone' echo | **Resolved** | l.259-260 'as the null field cskip x alone does'. |

## Fresh new-issues scan of the regions changed since 12-05

Regions compared word by word with the 12-05 `manuscript_revised.txt`:
- abstract;
- §1 contribution bullets;
- §2 last paragraph;
- §4.1 and the Table 1 caption;
- §4.2 (s = 2 / 0.5 gaps, the SSCD paragraph, the density caveat, 'Not a better detector');
- §5 (SSCD threshold caveat);
- conclusion;
- broader impact (ANN sentence, feature-space clause);
- reproducibility statement (six checkpoints, new scripts);
- A.7 (the null field paragraph, which was moved);
- Appendix F (s = 2 / 0.5 gaps, 'Every swap level and criterion', Tables 20-22, paired SSCD).

The rest of the appendix changed only in layout and figure placement.

Numbers spot-checked and consistent:
- Table 1 Δ = seen − unseen in all seven rows.
- §4.2 s = 2 / 0.5 gaps against Table 20.
- The SSCD +0.100 = 0.808 − 0.708.
- Bertrand-axis shares against l.1546-1548.
- The 50000-image model's log-ratio interval [−0.09, 0.05], against Table 22 and l.1496.
- The public-model rows of Tables 20-22 against `results/paperB_rr_20261206/PAIRED_ALL.md`.

The sameness-wording inconsistencies found in the scan are traceable to REV-R7 and are recorded there, not as new issues.

---

## New issues (not traceable to any roadmap item). This set freezes at [EVIDENCE-COMMITTED].

```json
[
  {
    "new_issue_id": "NEW-5",
    "description": "Appendix F discloses revision history and an internal repository path in an anonymous submission. It reads 'the two models added last, whose first analysis was not kept' and points the reader to 'results/paperB_rr_20261206/PAIRED_ALL.md', a working-directory path whose name encodes a review-round label and a December 2026 date. A fresh NeurIPS reader cannot resolve either, and the date adds to the cycle inconsistency of REV-R1.",
    "location_anchor": "text: l.1491-1495 '(Tables 20–22; every model and criterion in results/paperB_rr_20261206/PAIRED_ALL.md). ... the other two are the half-landing log ratios of the two models added last, whose first analysis was not kept'",
    "severity": "minor",
    "found_by": "EIC",
    "confidence": 4,
    "competence_basis": "NeurIPS AC seat: venue anonymity and presentation norms (card_eic focus 3).",
    "attribution": "regression",
    "attribution_evidence": "Not in the original: 'added last', 'not kept' and any 'results/' path occur nowhere in manuscript_original.txt. Also absent from the 12-05 revised text; introduced with the 'Every swap level and criterion' paragraph.",
    "nearest_roadmap_item": "REV-R1",
    "non_match_rationale": "R1 concerns the footer cycle and the classing of 2026 references. This issue is about revision-history wording and a repository path inside the appendix text, which R1's criterion does not cover. Only the date it carries bears on R1."
  },
  {
    "new_issue_id": "NEW-6",
    "description": "Replication is still claimed more broadly than it was done, in two places (carried from 12-05 NEW-3, partly fixed). (1) Contribution bullet 2 says 'Every number comes with a paired interval', but Table 1's 'new' column has no interval and its half-landing columns carry none in the table. (2) §5 says 'The swaps use two latent seeds and 500 samples per model', but the second latent seed covers only the seen arm of the five original models: no unseen arm, and neither of the two models added in revision.",
    "location_anchor": "text: l.64-65 'Every number comes with a paired interval, the 500- and 2000-image models with two training runs each; a second latent seed is in Appendix F.'; l.281-282 'The swaps use two latent seeds and 500 samples per model'; against l.1505-1511 'With the seen reference, the two latent seeds give =L at s = 5 of 0.306 and 0.282 on the public model ...'",
    "severity": "minor",
    "found_by": "R1",
    "confidence": 4,
    "competence_basis": "Methodology seat: the level at which uncertainty is quantified and the replicates behind each reported number (card_methodology focus 2).",
    "attribution": "regression",
    "attribution_evidence": "The original has neither sentence: the original contribution bullet (orig l.53-57) makes no replication claim, and the original limitations do not claim two latent seeds for all swaps. Introduced by the revision, and partly corrected since 12-05.",
    "nearest_roadmap_item": "REV-R10",
    "non_match_rationale": "R10 requires per-run values, seed bookkeeping and a scoped scaling sentence, and all are met. This issue is a blanket claim about which replicates and intervals accompany every number, which R10 does not cover."
  },
  {
    "new_issue_id": "NEW-7",
    "description": "The 'not a better detector' comparison is quoted with different numbers in §1 and §4.2. The §1 version is not like-for-like. §1 compares the denoiser-output distance at σ = 1.09 (AUC 0.988) with the late contraction C (0.983), says the distance is 'at least as well', and gives no paired interval. C is accumulated over σ ∈ [0.002, 0.585], so it uses information from after σ = 1.09. §4.2 makes the comparison at σ = 0.585 (0.990 against 0.983), which is the comparison Table 8 backs with a paired interval [0.004, 0.010].",
    "location_anchor": "text: l.76-78 'the distance from the denoiser output to the nearest training image already tells which samples copy at σ ≈ 1 (AUC 0.988 at σ = 1.09 on the 2000-image model), at least as well as the late contraction (0.983)'; against l.261-263 'on the 2000-image model at σ = 0.585 that distance gives AUC 0.990, against 0.983 for the late contraction (appendix Table 8)'",
    "severity": "minor",
    "found_by": "R1",
    "confidence": 3,
    "competence_basis": "Methodology seat: internal consistency of reported comparisons and whether each is backed by an interval (card_methodology).",
    "attribution": "previously_missed",
    "attribution_evidence": "The §1 sentence with 'AUC 0.988 at σ = 1.09' is present in the original (orig txt l.127) and unchanged since.",
    "nearest_roadmap_item": "REV-R12",
    "non_match_rationale": "R12 concerns presenting the nearest-image distance as a hypothesis in the broader-impact text and §1, which is met. This issue is about which numerical comparison supports the §1 claim, not about its prescriptive wording."
  }
]
```

---

## Dissents

None. Every must_fix and should_fix item was judged against its committed operationalization. Where a record allows equivalent fixes, the equivalence policy was applied visibly: R1(b) blanket classing, R5, S13, S15, S16 and S17. That is not a change of criterion.

## Escalation exceptions

None. No issue falls in the research_integrity, ethics, safety, legal_compliance or fatal_validity classes with an original-side anchor.

The S4 deletion of the companion-overlap disclosure is the nearest candidate, as a dual-submission transparency concern. It is introduced by the revision and is already carried by the S4 MADE_WORSE verdict, so it is not an exception.

---

## Tallies (for information; the decision is derived later)

| obligation class | FULLY_ADDRESSED | PARTIALLY_ADDRESSED | NOT_ADDRESSED | MADE_WORSE | CANNOT_VERIFY | total |
|---|---|---|---|---|---|---|
| must_fix | 11 (R2, R3, R4, R5, R6, R8, R9, R10, R11, R12, R13) | 2 (R1 → must_fix, R7 → should_fix) | 0 | 0 | 0 | 13 |
| should_fix | 10 (S6, S7, S8, S10, S11, S13, S15, S16, S17, S19) | 5 (S2 → consider, S3 → consider, S5 → should_fix, S9 → consider, S14 → consider) | 1 (S1) | 1 (S4) | 0 | 17 |
| consider | 2 (S12, S18) | 0 | 0 | 0 | 0 | 2 |

- **should_fix_addressed_rate** = |{FULLY, PARTIALLY}| / |should_fix| = (10 + 5) / 17 = 15/17 = **88.2%**. This is computed on the 2A verdicts; the final rate is computed after 2B.
- **must_fix PARTIALLY_ADDRESSED with a must_fix residual**: one, REV-R1 (footer/cycle).
- **New issues**: 3 in total.
  - Regressions: 2, both minor (NEW-5, NEW-6).
  - Previously missed: 1, minor (NEW-7).
  - Indeterminate: 0.
- **Rule matches on the 2A verdicts** (decision deferred):
  - B1, B2 and B3 are not met. No must_fix item is NOT_ADDRESSED, MADE_WORSE or CANNOT_VERIFY, and there is no critical or major regression.
  - B4 is met by REV-R1, which is PARTIALLY_ADDRESSED with a must_fix residual.
  - B5 conditions are also present: R7 PARTIALLY with a should_fix residual, S4 should_fix MADE_WORSE, S1 NOT_ADDRESSED, and minor regressions.

[EVIDENCE-COMMITTED]
