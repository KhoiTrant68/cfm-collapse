[LEGACY-NO-CONTRACT]
# Phase 2A: Evidence Verdict (persuasion-blind), paper B re-review

- **Mode**: re-review in explicit legacy mode (`ARS_RE_REVIEW_LEGACY=1`). Records follow the field set of the archived `shared/contracts/re_review/legacy/v1_0/verdict_record.schema.json`. This markdown is not machine-validated. Extra context (obligation class, notes) sits in markdown outside the JSON blocks, so each JSON block keeps to the schema's fields.
- **round_id**: `paperB-rereview-2026-12-05-neurips`
- **Phase-1 artifact read**: `phase1_precommitment.md`, file sha256 `11a0224c411ffdc2089fd867b2aeeea1514563bf9d2208c2c70a6b2f761f40ef` (recomputed before reading; it matches the dispatch). The schema's `precommitment_hash` is defined over a JCS-canonical JSON artifact. The legacy Phase-1 output is markdown, so the file sha256 above is the binding hash. No JCS hash is invented.
- **Phase-1 output handling**: read as fenced data `<phase1_output>`. Every must_fix/should_fix verdict is assigned against the committed operationalization, with `equivalence_policy: allowed` applied where the record permits it (each such use is noted). There are no dissents.
- **Inputs read**: `manuscript_original.txt` (Round-1 PDF, 54 pp), `manuscript_revised.txt` (current B_neurips PDF, 59 pp), `paper_mechanism/main.tex` (header only, to locate the style line), Round-1 `editorial_decision.md` (S12/S18 rows only), and the four frozen cards.
- **Not read (withheld until 2B)**: the response letter, every other `docs/` file, `results/`, and git log messages. Nothing here relies on or anticipates the author's arguments.
- **Anchor convention**: `l.N` is the review line number printed in the revised PDF text. `txt l.N` is the line of `manuscript_revised.txt`, used for captions and tables, which carry no review line numbers. Quotes are verbatim from the revised text, apart from pdftotext ligature and spacing artefacts.
- **Page limit**: checked. The main text runs from page 1 to page 9. §6 Conclusion ends at l.308 on page 9, and References start at l.309 on the same page. There is no page-limit violation.

---

## must_fix

### REV-R1 (must_fix; verified_by EIC, Journal-Fit Reviewer / NeurIPS AC)

```json
{
  "item_id": "REV-R1",
  "verdict": "NOT_ADDRESSED",
  "evidence_anchor": [
    "text: txt l.53 footer 'Submitted to 40th Conference on Neural Information Processing Systems (NeurIPS 2026). Do not distribute.'",
    "text: l.381-382 '13419v3. Version 3, revised 8 October 2026.'",
    "text: l.376 'of memorization basins in diffusion trajectories. arXiv preprint arXiv:2611.01775, 2026.'",
    "absence: no occurrence of 'concurrent' (any case) anywhere in the revised manuscript; no prior/concurrent classing of any 2026 reference in §2 (l.81-114) or Appendix A.2 (l.569-663)"
  ],
  "change_summary": "The footer is unchanged ('NeurIPS 2026'), and the set of 2026-dated references is identical to the original (arXiv 2602-2611 and revisions dated 7, 8 and 29 October 2026). §2 and A.2 were rewritten around the held-out test, but no reference is classed as prior or concurrent.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- (a) fails. The footer names a cycle (NeurIPS 2026, deadline in May 2026) that predates references revised in October and November 2026, and none of those references is marked concurrent.
- (b) fails. None of the flagged works (Dodson, Kaiser and Kollmann, Liu et al. 2026, Sesmat) and none of the other 2026 references is classed as prior or concurrent.
- (c) partly happens: Dodson et al. is now engaged (re-run in §4.2). This alone does not meet the partial pattern, because the footer is unchanged and no classing was done.
- The MADE_WORSE discriminators do not fire: no references were added, nothing was relabelled concurrent, and the footer is unchanged.
- A source comment in `main.tex` (l.4-9) says the target is NeurIPS 2027 and that the 2027 style file is not yet out. That is a build-source comment, not manuscript text. The PDF is authoritative.
- Part (d), whether the venue named in the response letter matches the footer, is **deferred to Phase 2B**.

### REV-R2 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R2",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.56 '• A held-out test for denoiser swaps (Sections 3 and 4.2).'",
    "text: l.65-66 '• An expected null, checked (Table 2). On the public model no seen-minus-unseen difference is detected at a resolution of about 7 points'",
    "text: l.42 'The test is informative on the models that memorise.'",
    "text: l.183 'Where the training set matters. On the subset models the test is informative (Table 1, Figure 2).'",
    "text: l.202-205 'The public model: an expected null. ... This is the outcome that the insensitivity of generalising models to which images they saw predicts [Kadkhodaie et al., 2024, Zhang et al., 2024]'"
  ],
  "change_summary": "The contribution list now leads with the held-out test, then the subset and 2000-image contrasts ('Where the training set matters'), then the public model as 'An expected null'; §4.2 puts the subset/2000-image paragraph before the public-model paragraph, and §2's 'What we add is the combination' is gone.",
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
    "text: l.237-241 'In the model exchange of Dodson et al. [2026] (Figure 3c), the 500-image model outside σ ∈ [0.14, 8.4] and the public model inside gives 0.4% copies, and the reverse 92.2% ... against unseen images both give at most 0.2%, so the copies they locate in the medium-noise band are specific to the training images.'",
    "text: l.1499-1502 'Model exchange [Dodson et al., 2026]: share of copies (d1 /d2 < 1/3) against the 500-image model's training images and against 500 training images outside its subset'",
    "figure: Figure 3(c) caption, txt l.470-471 'The model exchange of Dodson et al. [2026] ... share of samples that copy a training image (filled) or an unseen image (hollow).'"
  ],
  "change_summary": "Adds a Branch-A re-run of Dodson et al.'s published EDM model exchange (σ ∈ [0.14, 8.4]), with both a seen and an unseen reference, the models and reference sets stated, both arms' numbers reported, and an explicit statement of what the held-out test adds to the published reading. It also adds a seen/unseen reading of the exact→net sweep on Bertrand et al.'s time axis.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- Branch A is met by the Dodson re-run on its own.
- An advisory tension, which does not change the verdict: l.70-73 says the test "qualifies" Bertrand et al.'s reading, and l.246-248 says "A loss of generalisation read off training images alone at t ≳ 0.6 is therefore, on the public model, a property of the exact field". Yet A.2 l.627-629 still calls the axis alignment "not a like-for-like comparison", and Bertrand's own threshold (τ ≥ 0.3) falls where the public model lands nothing (Table 17).
- The Bertrand reading is a re-read on the paper's own EDM setup, so it is not a re-run of the prior protocol. It is not presented as a correction of Bertrand's τ = 0.3 result, so the MADE_WORSE discriminator does not fire.

### REV-R4 (must_fix; verified_by R2, Domain)

```json
{
  "item_id": "REV-R4",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: title, txt l.1-2 'Copying or Just Converging? A Held-Out Test for Memorisation in Diffusion Samplers'",
    "text: l.5-7 'We add a held-out test: the same swaps with the exact field built from as many images the network never saw. Only the seen-minus-unseen difference is specific to the training set.'",
    "text: l.7-9 'On class-conditional EDM models of CIFAR-10 with a deterministic sampler'",
    "text: l.11-12 'For the public model (all 50000 images, 200 Mimg, augmentation) we detect no difference'"
  ],
  "change_summary": "The title drops 'Chosen Early, Landed Late: When Trained Diffusion Models Copy' and is now about the held-out test. The abstract is now organised as: confound, then held-out test, then subset models that are training-specific from every swap level, then the public model with no detected difference. Dataset and model scope are stated (class-conditional EDM, CIFAR-10, deterministic sampler).",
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
    "text: l.67-69 'A per-trajectory landing condition, stated and proved in the appendix (Theorem A.4), names the quantities we measure; no experiment here tests it.'",
    "text: l.123-126 'Appendix A.4 gives a condition on that error, for one trajectory at a time, under which a learned trajectory lands on a training image (Theorem A.4). We use it only to name the quantities we measure; no experiment of this paper tests it.'",
    "text: l.744-745 (Appendix A.4, after the theorem) 'In short, landing is decided by the contraction that the relative error leaves late in sampling, not by the size of the error.'",
    "text: l.293-294 'No prediction derived from Theorem A.4 was stated in advance and tested; the measurements are compatible with the theorem but are not evidence for it.'"
  ],
  "change_summary": "Former §4 (Theorem 4.1, Figure 2 geometry and the l.169-170 sentence) moved to Appendix A.4 as Theorem A.4. The main text keeps only pointers. The 'decided by the contraction' sentence now sits in the appendix, in the theorem's idealised context.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- This is Branch B, applied under `equivalence_policy: allowed`. A clause about the theorem remains inside contribution bullet 3 (l.67-69). It is worded as a pointer to the appendix ("stated and proved in the appendix") with an explicit no-test disclaimer, so the theorem is no longer a main-text contribution.
- Condition 2 holds. The remaining main-text mentions (l.254 "We read Theorem A.4 as a description of how landing happens, not as a test for memorisation"; l.293-295) are interpretive or disclaiming, and none draws an empirical conclusion about trained networks from the theorem.

### REV-R6 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R6",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.8-12 'models trained here on 500 to 2000 images (10 Mimg, no augmentation) ... For the public model (all 50000 images, 200 Mimg, augmentation)'",
    "text: l.16-19 'A model trained with the subset recipe on all 50000 images behaves like the public model, so on these models the contrast follows the training-set size rather than the training length or augmentation.'",
    "text: l.194-201 'The subset and public models also differ in training length and augmentation. The 50000-image model trained with the subset recipe (10 Mimg, no augmentation) removes that difference ... it is an observation on five subset models and one model per recipe at 50000 images, not a scaling law.'",
    "text: l.192-194 'The undertrained 1000-image model shows no =L gap but lands on its training images from s = 1.33 against 0.39; we do not use it as evidence about fully trained models.'",
    "table: Table 1 row '50000, subset recipe 1.000 0.904 0.918 −0.014 [−0.048, 0.022] 0.406 0.382 +0.024 [−0.034, 0.084] 0.53 0.54' (txt l.264)"
  ],
  "change_summary": "The abstract now names both recipes. A recipe-matched 50000-image model (10 Mimg, no augmentation) is added and reported in Table 1. The contrast sentences are scoped to 'these models' and backed by that run. The 1000-image model is explicitly excluded as evidence about fully trained models.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- This is an EIC-seat verdict on significance. It is advisory and does not affect the decision.
- The recipe-matched model's training adequacy is not characterised: no sample-quality or convergence check, and 10 Mimg on 50000 images is 200 epochs. The paper treats the 1000-image model at 0.5 Mimg (500 epochs) as undertrained.
- The abstract's "rather than the training length" is literally supported, since Mimg is matched. Whether "behaves like the public model" partly reflects under-training is not discussed.
- This concern traces to R6, so it is not a new issue. It is flagged for 2B and the next round.

### REV-R7 (must_fix; verified_by R1, Methodology)

```json
{
  "item_id": "REV-R7",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 1 caption, txt l.249-250 '∆: seen minus unseen, with a paired bootstrap 95% interval over latents (4000 resamples).'",
    "table: Table 1 public row 'public (50000) 1.000 0.900 0.896 +0.004 [−0.034, 0.042] 0.384 0.396 −0.012 [−0.072, 0.046] 0.56 0.56' (txt l.262)",
    "text: l.202-204 'every paired difference in =L lies within [−0.08, +0.07] at all eight swap levels, and the half-landing level is 0.56 for both sets (ratio 1.00, 95% interval [0.94, 1.07]).'",
    "text: l.259-261 'Its resolution on the public model is about 7 points of =L and about 7% of the half-landing level (95% paired intervals); a smaller training-set-specific effect is not excluded, and we did not fix an equivalence margin before the run.'",
    "text: l.1459-1460 'On the public model the 95% intervals of the =L difference are [−0.072, 0.046], [−0.054, 0.064], [−0.034, 0.042] and [−0.032, 0.020] at s = 5, 2, 1 and 0.5, and narrower below.'",
    "text: l.12-14 'we detect no difference: every paired seen-minus-unseen difference in which image is reached lies within ±0.08 (95% intervals)'"
  ],
  "change_summary": "Paired seen-minus-unseen differences with paired bootstrap intervals over latents now appear in Table 1 (=L at s = 1 and 5) and in the text (all eight levels for the public model, plus the half-landing ratio interval). The sameness wording in the abstract, §4.2 and §6 is replaced by 'no difference detected at a resolution of about 7 points'. No equivalence margin is stated, and the paper says so.",
  "residual_gap": {
    "text": "(b) No equivalence margin: the paper states 'we did not fix an equivalence margin before the run' (l.260), and none is derived from an external quantity such as a fraction of the memorising models' gap. Under the Phase-1 note, the resolution-X fallback without a margin is PARTIALLY_ADDRESSED. (a) Table 1, the successor control table, gives paired differences only at s = 1 and s = 5, with no paired interval for the half-landing level. Levels 2 and 0.5 are given only in Appendix F prose, and s ≤ 0.2 only as 'narrower below'. (c) and (d) are satisfied: the wording is honest and the differences match the arm values in every Table 1 row (checked).",
    "residual_magnitude": "should_fix"
  },
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-R8 (must_fix; verified_by R1)

```json
{
  "item_id": "REV-R8",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.166-172 'Before the run we stated one comparison, =L at s = 1 and 0.5, with two readings ... Neither reading held as written: the public model does not fall, and the 500-image models fall by 9.8 and 13.6 points at s = 1 and by 5.0 and 5.8 at s = 0.5 (Appendix F). Everything else below, including =L at s = 5 and the landing comparison, was chosen after the first runs and is exploratory.'",
    "table: Table 1 caption, txt l.252-253 '=L at s = 1 was stated before the run; † marks exploratory columns.' with header '=L at s = 5†' and 'half land from s =†' (txt l.256)",
    "text: l.264-266 'The readings we stated before the run concerned =L at s = 1 and 0.5 only, and neither held as written (Section 4.2); the s = 5 and landing comparisons are exploratory.'"
  ],
  "change_summary": "The failure of the pre-stated readings moved from Appendix F into the main text next to Table 1, and is repeated in §5. Table 1 marks the s = 5 and landing columns as exploratory (†). The Appendix F disclosure is kept (l.1434).",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Notes:
- (c): no main-text sentence uses confirmatory language for the s = 5 or landing contrasts.
- The Round-1 extra request ("present s = 1 and 0.5 first") is outside `fully_addressed`, per the Phase-1 note. Table 1 does put =L at s = 1 first. s = 0.5 is not tabulated in the main text and is given in text at l.170-171. This is recorded as a residual observation only.

### REV-R9 (must_fix; verified_by R1)

```json
{
  "item_id": "REV-R9",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 2 row 3, txt l.317 '3 seen, five disjoint folds (range) 0.862–0.922 0.364–0.402 0.56–0.60'",
    "table: Table 2 row 5, txt l.319 '5 seen, all 5000 per class 0.896 0.306 0.51'",
    "text: l.206-207 'The unseen arm's =L falls inside the range of five disjoint seen folds, and its half-landing level at the lower edge of that range.'",
    "text: l.209-211 'Reference density matters more than whether the images were seen: with all 5000 training images per class, =L at s = 5 is 0.306 instead of 0.384, so we compare the two arms only at equal density.'",
    "text: l.231-235 'from the same states, handed over at s = 1 by the exact field of the 2000-image model's training images, that model lands every sample (1.000) and the public model 0.476; handed over by the exact field of the test images, which neither model saw, the 2000-image model lands 0.006 and the public model 0.328 (Appendix F).'",
    "text: l.1511-1513 'The two reference sets differ in density (200 against 1000 images per class), so only the comparison between networks at the same set is controlled.'"
  ],
  "change_summary": "Adds five disjoint 1000-per-class seen folds with their range, compared against the unseen arm. Adds an explicit all-5000-per-class row that explains 0.51 against 0.56 and 0.306 against 0.384, and a stated rule to compare arms only at equal density. Table 1, Table 2 and the Figure 2 captions label the public model's 1000-per-class seen and unseen sets.",
  "residual_gap": {
    "text": "(c) fails for one main-text seen/unseen comparison. The new fixed hand-over (l.231-236) compares landing against the 2000-image model's training images (200 per class) with landing against the test set (1000 per class), and draws the conclusion 'The 2000-image model's late field pulls toward its own training images and not toward other images' (l.235-236). The density mismatch is stated only in Appendix F (l.1511-1513), not where the main-text comparison is made, and the appendix itself says only the between-network comparison is controlled. Fix: state the mismatch at l.231-236, or rerun at matched density. The hand-over-binned comparison at matched density (l.223-227) supports the same conclusion, hence should_fix. (a) and (b) are otherwise met.",
    "residual_magnitude": "should_fix"
  },
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-R10 (must_fix; verified_by R1)

```json
{
  "item_id": "REV-R10",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 1 rows '500, first ... 0.996 0.898 ... ≥ 5 0.15' and '500, second ... 0.996 0.860 ... ≥ 5 0.14' and '2000, second run 0.468 0.906 0.844 +0.062 [0.022, 0.102] 0.584 0.318 +0.266 [0.208, 0.324] ≥ 5 0.22' (txt l.258-263)",
    "text: l.262-264 'the spread over five seen folds (up to 6 points of =L), over two latent seeds (2.4 points at s = 5) and between the two 500-image training runs (3.8 points of unseen =L at s = 1) is of the same order'",
    "text: l.1473-1475 'whose subsets and training seeds both differ (subset seed and training seed are the same number, so the two cannot be separated)'",
    "text: l.199-201 'it is an observation on five subset models and one model per recipe at 50000 images, not a scaling law.'",
    "text: l.261 'The intervals are over latents of one network and one reference draw'"
  ],
  "change_summary": "Table 1 shows per-run seen and unseen =L and half-landing for both 500-image runs and both 2000-image runs (the second is new). The between-run spread is stated next to the sample-level intervals, Appendix F states that subset and training seeds are tied for the 500-image runs, and the scaling sentence is rephrased as an observation on the runs performed.",
  "residual_gap": {
    "text": "(b) is incomplete for the runs added in revision. The second 2000-image model is described only as 'another subset and seed' (Table 1 caption, txt l.254; l.190), and the 50000-image subset-recipe model has no seed information. Their subset and training seed values, and whether the two are tied, are not stated: Appendix E 'Models and sampling' (l.1254-1260) still lists only the original models. (a), (c) and (d) are met.",
    "residual_magnitude": "consider"
  },
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

### REV-R11 (must_fix; verified_by R2)

```json
{
  "item_id": "REV-R11",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.95-102 'Which images a model saw. Generalising diffusion models depend little on which training images they saw: networks trained on disjoint halves of a dataset produce nearly the same image from the same noise [Kadkhodaie et al., 2024], and different architectures and training runs map the same noise to the same image [Zhang et al., 2024]. ... These results predict our public-model outcome ... The held-out test confirms this prediction and measures where, and by how much, models that memorise depart from it.'",
    "text: l.204-205 'This is the outcome that the insensitivity of generalising models to which images they saw predicts [Kadkhodaie et al., 2024, Zhang et al., 2024]'",
    "text: l.483-485 'Huijie Zhang, Jinfan Zhou, Yifu Lu, Minzhe Guo, Peng Wang, Liyue Shen, and Qing Qu. The emergence of reproducibility and generalizability in diffusion models. In International Conference on Machine Learning (ICML), 2024. arXiv:2310.05264.'"
  ],
  "change_summary": "Adds a §2 paragraph citing Kadkhodaie et al. for the disjoint-subset result and Zhang et al. (new reference) for reproducibility. It connects both to the public model's seen = unseen outcome as a prediction and states what the test adds; §4.2 repeats the link.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

Notes:
- A minor slip, not decision-relevant: A.2 l.617-618 attributes "disjoint halves" to both Kadkhodaie and Zhang. The §2 text attributes it correctly.

### REV-R12 (must_fix; verified_by R3, Perspective)

```json
{
  "item_id": "REV-R12",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.487-489 'Comparing a model on training images and on held-out images is already the standard baseline of membership inference [Carlini et al., 2022]; our consequence for sensitive data is narrower.'",
    "text: l.491-492 'the held-out comparison, applied to swaps, adds the noise level at which the training set starts to matter.'",
    "text: l.494-495 'we have not compared it with established copy detectors, and we offer it as a hypothesis for audits, not a recommendation.'",
    "text: l.108-113 'Comparing a model on training images and on held-out images is the standard baseline of membership inference [Carlini et al., 2022] ... What the swaps add to that comparison is a noise level'"
  ],
  "change_summary": "The broader-impact statement now names MI practice as the existing baseline, states that the swap adds a noise level, and turns 'An audit ... should use the distance' into a hypothesis. §2 matches, and §1 makes no prescriptive audit claim.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

### REV-R13 (must_fix; verified_by R3)

```json
{
  "item_id": "REV-R13",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.495-498 'All of this concerns near-exact copies in pixel space (with a feature-space check in Appendix F) of small, class-conditional, unguided CIFAR-10 models ... partial or structural replication, text guidance, latent models and duplicated data are untested.'",
    "text: l.266-267 'Every readout concerns near-exact copies in pixel space or in one copy-detection feature space, and partial or structural replication is not measured.'",
    "text: l.211-213 'In the SSCD feature space the half-landing levels are 1.44 and 1.31, and 11.4% and 9.2% of the network's own samples are feature-space copies of a seen or an unseen image, against 82% and 3.8% for the 2000-image model.'",
    "text: l.15-16 'five disjoint seen subsets, a deduplicated test set and a copy-detection feature space give the same result.'",
    "table: Table 2 rows 6-7, txt l.320-321 'seen, fold 0, SSCD feature space – – 1.44' / 'unseen, test set, SSCD feature space – – 1.31'"
  ],
  "change_summary": "Adds an SSCD feature-space rerun of landing for both the public and the 2000-image models, seen and unseen; =L is omitted with a stated reason. Broader impact and Limitations are scoped to near-exact pixel copies plus one feature space.",
  "residual_gap": {
    "text": "The privacy-facing abstract sentence does not match what the feature-space check shows. The abstract (l.15-16) says the copy-detection feature space gives 'the same result'. But the public model's SSCD half-landing levels differ by about 10% (1.44 against 1.31, seen higher), which exceeds the 7% half-landing resolution the paper states (l.259). Own-sample feature copies are also higher for seen (11.4% against 9.2%). No paired interval is reported for any SSCD readout (Table 2 rows 6-7, l.211-213, l.1490-1496). Branch B's 'sentences match what it shows' is therefore not established. Fix: report paired intervals for the SSCD readouts and scope or soften the abstract sentence. Feature-space =L is not reported (justified at l.1494-1495), so Branch B is met only for landing.",
    "residual_magnitude": "should_fix"
  },
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

---

## should_fix

### REV-S1 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S1",
  "verdict": "NOT_ADDRESSED",
  "evidence_anchor": [
    "text: l.280-283 'The learned experiments (Appendix A.5) use five seeds, the synthetic problems d ≤ 10, and the inpainting experiments one mask and N =2000, with instance and optimisation randomness confounded there.'",
    "text: l.285-288 'On EXP-1 this error exceeds the training-law error by orders of magnitude near t = 1 (Appendix D). At positive bandwidth the transfer bound is only local (Theorem A.5(b)), so it does not explain the off-atom CIFAR-10 inpainting samples of Appendix D.'",
    "text: l.92 '(Appendix E, Figure 11)'",
    "absence: no main-text figure or table carries the posterior-concentration comparison (former Figure 8, now appendix Figure 11, txt l.2558); the main-text figures are Figures 1-3"
  ],
  "change_summary": "§5 Limitations still discusses EXP-1, the synthetic d ≤ 10 problems, inpainting and the transfer theorem, none of which the main text introduces beyond the one-line pointer at l.140-142 (unchanged from the original). The posterior-concentration figure is still appendix-only (now Figure 11).",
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
    "text: l.177-179 'the nearest reference image of the network's state at the swap level, which is the argmax of the exact posterior weights there, agrees with =L within 0.04 on every model for s ≤ 1, on both reference sets (Appendix F).'",
    "text: l.1468-1470 'The state readout ... is within 0.04 of =L on every model and both reference sets for s ≤ 1 (public model at s = 1: 0.902 and 0.908 against =L 0.900 and 0.896).'",
    "absence: Table 1 (txt l.245-264) has no state-argmax column; §1 (l.20-80) does not state that the =L readout largely coincides with the state's nearest image"
  ],
  "change_summary": "The state-argmax comparison is extended to both reference sets and quoted in §4.2 and Appendix F, but it is not in the control table and not in §1.",
  "residual_gap": {
    "text": "Add the state-argmax next to =L in Table 1, and add one §1 sentence saying the 'agreement' readout largely coincides with the state's nearest image.",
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
    "text: l.213-217 'Under the four on-atom criteria and the two switch-placement conventions of Appendix F, the public model's seen and unseen half-landing levels differ by at most 7% (0.19 and 0.18, 0.56 and 0.56, 1.22 and 1.17, 0.148 and 0.148), while the 500-image models land on their training images from every swap level under all four criteria and the 2000-image model under three.'",
    "text: l.1461-1465 'The log ratio of the seen to the unseen half-landing level has interval [−0.06, 0.07] at the criterion d1 /d2 < 1/3; under the criteria d1 /d2 < 0.2 and 0.5 and the absolute criterion of Table 15, and with the switch placed at the geometric mean ..., its point value is between 0.00 and 0.07 and its interval includes 0 except at d1 /d2 < 0.5'",
    "absence: no table gives seen AND unseen half-landing and =L with paired differences per criterion and convention; Tables 14-15 remain seen-only"
  ],
  "change_summary": "Adds seen/unseen half-landing for the four criteria (nominal convention) in text, plus a prose summary of the paired log-ratio intervals across criteria and conventions, with a statement that the conclusion holds.",
  "residual_gap": {
    "text": "No table gives per-criterion and per-convention seen and unseen values with paired differences. =L under the geometric-mean convention is not given for the unseen arm. Only point ranges and one exception are reported in prose.",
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
    "absence: no occurrence of 'companion' or '[Anonymous, 2026]' anywhere in the revised manuscript; the original's §3 'Overlap with the companion submission' paragraph (orig l.132-137), §2 l.72 'Companion work [Anonymous, 2026]', A.2 l.544 and reference l.317 are all removed",
    "text: l.1037-1038 'The no-atom statement used in Appendix A.3 is the following lemma, which we state and prove here. Lemma B.3 (Regular learned fields).'",
    "text: l.710-711 'Propositions A.1 and A.2 and Theorem A.3 are known (references in their headings); we restate them because Section A.5 and Appendix B use them.'"
  ],
  "change_summary": "The revision deletes every disclosure of the companion submission, including the statement that Lemma B.3 and its proof are taken from the companion. Lemma B.3 is kept, now presented as 'which we state and prove here' with no attribution. Neither a supplied companion nor a shared/not-shared list is mentioned.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- The generic MADE_WORSE discriminator for should_fix items fires: the original's overlap disclosure was the subject of S4, and it is now gone while the formerly shared Lemma B.3 remains.
- The manuscript alone cannot show whether the companion still exists or still contains Lemma B.3. If the letter shows the overlap was removed at the source, a `scope_correction` in 2B is the admissible path. The 2A evidence is the deletion.

### REV-S5 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S5",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: checklist l.1778-1782 'Answer: [No] Justification: Only in part: ... it does not give training wall-clock times or the compute of the synthetic and U-Net experiments.'",
    "text: checklist l.1936-1939 'and were used to cross-check printed numbers against the result files and to read the written proofs for errors; every proof was written and verified by the authors'",
    "text: l.1272-1277 'Compute. Each subset model is trained on one NVIDIA A30 GPU for 10 Mimg ... The runs of Appendix F used one NVIDIA H100 GPU, one to two minutes per run.'"
  ],
  "change_summary": "Checklist Q16 now says explicitly that LLMs were used to read the written proofs for errors. Q8 is unchanged ([No]): training wall-clock times and synthetic/U-Net compute are still missing.",
  "residual_gap": {
    "text": "Add training wall-clock times and synthetic/U-Net compute (and the compute of the two models trained in revision, which Appendix E 'Compute' does not cover), then answer Q8 [Yes] with a pointer.",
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
    "table: Table 2 row 4, txt l.318 '4 unseen, test set deduplicated (9593) 0.902 0.402 0.57'",
    "text: l.1480-1483 'removes from the test set the 407 images whose nearest training image is closer than the 3.3% quantile of that distance or than 0.7 times the distance to the second-nearest training image, an approximation in pixel space of the near-duplicates that Barz and Denzler [2020] replace (we do not use their files).'",
    "text: l.207-209 'Removing the 407 test images closest to the training set, an approximation of the deduplication of Barz and Denzler [2020], moves no readout by more than 0.02.'"
  ],
  "change_summary": "Adds a rerun of the public-model unseen arm with a stated pixel-space near-duplicate threshold that removes 407 test images. The values are reported (Table 2 row 4), and so is the change (≤ 0.02).",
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
    "text: l.221-227 'We recorded the hand-over state ... Compared within bins of this ratio, the 500- and 2000-image models land from every bin on their training images and from almost none on unseen images (at s = 1, 1.00 against at most 0.01 in every bin), so their training-set specificity sits in the late field, not in the hand-over.'",
    "text: l.227-230 'The public model lands equally from equal hand-overs (0.76 and 0.76 for d1 /d2 ∈ [0.5, 0.7) at s = 0.5), and its landing depends strongly on the hand-over (0.76, then 0.16 to 0.26, then 0.05 to 0.07 as the ratio grows).'",
    "figure: Figure 3(a) caption, txt l.464-467 'Share of exact→net samples that land, within bins of the ratio d1 /d2 of the state the exact field hands to the network'"
  ],
  "change_summary": "Adds a recording of the hand-over state, landing conditional on hand-over d1/d2 bins for the public and subset models (Figure 3a), and a fixed-hand-over intervention (Figure 3b). The text says the subset models' specificity sits in the late field, while the public model's landing level is set by the hand-over distance.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Note: the density caveat on the fixed-hand-over cross-set reading is judged under REV-R9.

### REV-S8 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S8",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.60-63 'On the subset models it matters from the highest swap level: the 500-image models reach and land on their training images from σ = 5, and the 2000-image model, half of whose samples are new, lands on its training images from every swap level.'"
  ],
  "change_summary": "The contribution clause on the 2000-image model now claims landing only, with no 'settles'.",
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
    "text: l.517-519 'The four subset EDM checkpoints (0.8 GB with SHA-256 checksums) exceed the supplement size limit; we will release them with the paper'",
    "text: checklist l.1706-1708 'The four subset-model checkpoints (0.8 GB) exceed the supplement size limit and will be released with the paper'"
  ],
  "change_summary": "The 'weights are not released' sentence is replaced by a commitment to release the subset checkpoints (with checksums) with the paper.",
  "residual_gap": {
    "text": "Where the checkpoints will be released is not named (no anonymised link or location). 'The four subset EDM checkpoints' is also ambiguous after the revision added two trained models: the second 2000-image model and the 50000-image subset-recipe model. Six models were trained here in total.",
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
    "text: l.180-181 'we therefore read =L as agreement with the nearest reference image, not as a choice of an image'",
    "figure: Figure 1 caption, txt l.89-90 'Vermillion frame: the reference image nearest to the network's sample (=L); grey: another image.'",
    "text: l.130-131 'the readout is =L, agreement with the nearest reference image'"
  ],
  "change_summary": "'Choice' and 'image chosen' are gone from the main text: the old Figure 1(b) labels are replaced and §3/§4.2 define =L as 'agreement with the nearest reference image'. The only remaining main-text 'chosen' (l.172) refers to analysis choices.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

### REV-S11 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S11",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.867-870 'The parameterisation alone does not force the relative error to one: what does is that any denoiser consistent at small noise, D(x; σ) → x, has relative error |x − m⋆ |/|x − a| → 1 at a state that stays a bounded distance from its image'",
    "text: l.877-878 'The rise of ϱ to one at the last levels on off-atom samples therefore follows from consistency at a bounded distance and says nothing more about the sample'",
    "text: l.249-251 'and new samples approach one, as the EDM parameterisation alone does (Appendix A.7).'"
  ],
  "change_summary": "The appendix attribution is corrected from the parameterisation to the consistency of any denoiser at bounded distance. The main-text 'Not a better detector' echo is unchanged.",
  "residual_gap": {
    "text": "The main-text echo at l.250-251 ('as the EDM parameterisation alone does') can be read as the attribution the appendix now rejects ('The parameterisation alone does not force the relative error to one', l.867-868). Reword it, for example to 'as the null field c_skip x does'.",
    "residual_magnitude": "consider"
  },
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
    "text: l.741-742 'Appendix C restates the theorem in EDM's noise coordinates with an explicit trapping ball (Proposition C.1).'",
    "text: l.824 'Coordinates. We measure in EDM's own coordinates, that is, through Proposition C.1, the form that Theorem A.4 takes there. These are not the quantities of Theorem A.4 in the coordinates t = 1/(1 + σ) and Z = tx, where nt = |tx − a|'",
    "text: l.291-292 'On EDM models we measure the quantities of Proposition C.1 in EDM coordinates, n = |x − a|, not the distance |tx − a| in the coordinates of Theorem A.4.'"
  ],
  "change_summary": "The theorem moved entirely to Appendix A.4 (under R5). The appendix statement links to its EDM-coordinate form (Prop. C.1), and A.6 gives the coordinate change t = 1/(1+σ), Z = tx explicitly. This is the equivalent fix the operationalization allows.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

Note: the A.6 'Coordinates' bullet and the Prop. C.1 pointer were already in the original appendix. What changed is that the main-text statement in flow-matching coordinates no longer exists.

### REV-S14 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S14",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.135-137 'A readout that is the same for the two reference sets describes what a denoiser does near any dense set of images; only the seen-minus-unseen difference is specific to the training set'",
    "text: l.259-261 'Its resolution on the public model is about 7 points of =L and about 7% of the half-landing level (95% paired intervals); a smaller training-set-specific effect is not excluded'",
    "absence: no sentence reconciles the public model's null with reported train/held-out membership-inference signals on CIFAR-10 diffusion models (Carlini et al. 2023, Duan et al. 2023, Kaiser and Kollmann 2026); §2 l.108-113 cites them only as the MI baseline"
  ],
  "change_summary": "The 'does not depend on the training set' sentence is replaced by a statement scoped to the readout, and the comparison's resolution is stated (about 7 points of =L, about 7% of half-landing).",
  "residual_gap": {
    "text": "Part (3) is missing: add at least one sentence reconciling the public-model null with known MI train/held-out signals on CIFAR-10 diffusion models, for example noting that those signals are below the stated resolution or concern a different readout.",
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
    "text: l.98-100 'Phase-transition and Gaussian-score accounts explain which features are fixed at which noise level from the data distribution alone [Sclocchi et al., 2025, Wang and Vastola, 2024].'",
    "text: l.618-620 'phase-transition and Gaussian-score accounts fix the features of a sample from the data law alone [Sclocchi et al., 2025, Wang and Vastola, 2024]. These results predict the public-model outcome below.'",
    "text: l.449-451 'Antonio Sclocchi, Alessandro Favero, and Matthieu Wyart. A phase transition in diffusion models reveals the hierarchical nature of data. Proceedings of the National Academy of Sciences, 2025. doi: 10.1073/pnas.2408799121. arXiv:2402.16991.'",
    "text: l.474-476 'Binxu Wang and John J. Vastola. The unreasonable effectiveness of Gaussian score approximation for diffusion models and its applications. Transactions on Machine Learning Research, 2024. arXiv:2412.09726.'"
  ],
  "change_summary": "Both works are new references, cited in §2 and in Appendix A.2 as accounts of when sample features are fixed.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

Notes:
- The A.2 placement is in the 'Hybrid samplers' paragraph, not 'Two times'. The operationalization's "or equivalent" covers this.
- Bibliographic check: not possible offline. The Wang and Vastola arXiv identifier (2412.09726) could not be confirmed. The reviewer recalls the TMLR paper as a later version of arXiv:2311.10892, at confidence 2 of 5. Phase 2B or a citation check should confirm it. The verdict holds on the discussion criteria.

### REV-S16 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S16",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.496-498 'of small, class-conditional, unguided CIFAR-10 models with a deterministic sampler and no duplicated training images; partial or structural replication, text guidance, latent models and duplicated data are untested.'"
  ],
  "change_summary": "Adds a broader-impact scoping sentence naming the tested setting and the untested factors: guidance, latent models and duplicated data. 'Text guidance' is accepted as equivalent to classifier-free guidance under the equivalence policy.",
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
    "text: l.498-499 'Threat model: an attacker who holds candidate records and the model could compare its swap readouts on them'",
    "text: l.500-505 'per-record membership inference on that model is already easy without the exact field: noising each of its 2000 training images and 2000 held-out images to σ ≤ 1 and denoising once separates them perfectly (AUC 1.000; true-positive rate 1.000 at a 0.1% false-positive rate), and at σ = 5 a full sampler run from the noised image raises the true-positive rate at a 1% false-positive rate from 0.46 to 0.64 (AUC 0.84 for both; Appendix F). The swaps add a noise level, not a stronger attack.'",
    "text: l.1513-1518 'Membership inference: members are the 2000-image model's training images, non-members the 2000 disjoint training images of Table 1 ... The one-step score ... gives AUC 1.000 at σ ∈ {0.2, 0.5, 1}'"
  ],
  "change_summary": "Adds a stated threat model and a per-record evaluation of reconstruction-based MI on the 2000-image model, with TPR at 0.1% and 1% FPR.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

Note: this verdict relies on the equivalence policy. No swap-readout score is evaluated against the MI score. But the reconstruction baseline already separates members perfectly (AUC 1.000, TPR 1.000 at 0.1% FPR) at σ ≤ 1. That is a ceiling no swap-based score can beat on this model, so the claim "not a stronger attack" is supported there rather than merely asserted.

### REV-S19 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S19",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: checklist l.1809-1813 'The broader impact statement says that held-out comparison is already the baseline of membership inference and what the swaps add to it (the noise level at which the training set starts to matter), limits the reading to near-exact copies on small, unguided, class-conditional CIFAR-10 models, discusses the use of the comparison by an attacker who holds candidate records, and states that the work gives no formal privacy guarantee.'"
  ],
  "change_summary": "The checklist item-10 justification is rewritten to match the revised broader-impact statement. The 'suits audits rather than deployment' description is gone.",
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
    "text: l.120-121 'For a class-conditional model the sum runs over the images of the sample's class, so the class field is the unconditional field of that class's images.'",
    "text: l.710-711 'Propositions A.1 and A.2 and Theorem A.3 are known (references in their headings); we restate them because Section A.5 and Appendix B use them.'"
  ],
  "change_summary": "§3 now states that the class field reduces to the per-class unconditional field, and former Props 3.1-3.2 and Thm 3.3 moved to Appendix A.3 (as A.1-A.3).",
  "verified_by": "EIC",
  "applied_criterion": "not_precommitted"
}
```

### REV-S18 (consider; verified_by EIC)

```json
{
  "item_id": "REV-S18",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.492-493 'The swaps need the exact field, so only a party holding the training set can run them.'",
    "absence: no discussion of whether a k-nearest-neighbour (truncated) approximation of the exact field preserves the held-out test"
  ],
  "change_summary": "The broader-impact text now says who can run the audit, but the feasibility of a k-NN approximation is not discussed.",
  "residual_gap": {
    "text": "Say whether a k-nearest-neighbour approximation of the exact field would preserve the seen/unseen control.",
    "residual_magnitude": "consider"
  },
  "verified_by": "EIC",
  "applied_criterion": "not_precommitted"
}
```

---

## New issues (not traceable to any roadmap item). This set freezes at [EVIDENCE-COMMITTED].

```json
[
  {
    "new_issue_id": "NEW-1",
    "description": "The Table 1 caption discloses the review history in an anonymous submission: 'Bottom rows, trained after the first round: a second 2000-image model ...'. A NeurIPS submission should not mention a prior review round, and the phrase means nothing to a fresh reader.",
    "location_anchor": "table: Table 1 caption, txt l.253-254 'Bottom rows, trained after the first round: a second 2000-image model (another subset and seed)'",
    "severity": "minor",
    "found_by": "EIC",
    "confidence": 5,
    "competence_basis": "NeurIPS AC seat: venue anonymity and presentation norms (card_eic focus 3).",
    "attribution": "regression",
    "attribution_evidence": "Present in the revised manuscript only. The original Table 3 caption (orig txt l.490-496) has no bottom rows and no 'first round' text, and 'first round' occurs nowhere in manuscript_original.txt.",
    "nearest_roadmap_item": "REV-R6",
    "non_match_rationale": "R6 asks for the recipe difference to be named and contrasts to be scoped, and recommends a recipe-matched run. It says nothing about caption wording that reveals review history."
  },
  {
    "new_issue_id": "NEW-2",
    "description": "The new abstract and conclusion range for unseen landing, 'σ ≈ 0.15 to 0.23' for 'models trained here on 500 to 2000 images', leaves out the second 500-image model, whose unseen half-landing level is 0.14 in Table 1. The range should read 0.14 to 0.23.",
    "location_anchor": "text: l.9-11 'models trained here on 500 to 2000 images ... land on their training images from every swap level, but on unseen images only from σ ≈ 0.15 to 0.23' (also l.302-304)",
    "severity": "minor",
    "found_by": "R1",
    "confidence": 5,
    "competence_basis": "Methodology seat: numerical consistency between the abstract, tables and text (card_methodology).",
    "attribution": "regression",
    "attribution_evidence": "The original abstract (orig l.8-9) says only 'A model that memorises ... on unseen images only from σ ≈ 0.15' (one model); the range over all subset models is new in the revision. Revised Table 1 (txt l.259) gives '500, second ... ≥ 5 0.14'.",
    "nearest_roadmap_item": "REV-R4",
    "non_match_rationale": "R4 concerns the title and the abstract's framing and scope (dataset and model), not the numerical accuracy of a range quoted in the abstract."
  },
  {
    "new_issue_id": "NEW-3",
    "description": "Contribution bullet 2 overclaims the replication behind the Table 1 numbers. The bullet says 'Paired intervals, two latent seeds and two 500-image training runs come with each number', but Table 1 is latent seed 0 only. The second latent seed (Table 18) covers only the seen arm of the five original models, not the unseen arms and not the two models added in revision, and the two 500-image runs apply only to the 500-image numbers.",
    "location_anchor": "text: l.63-64 'Paired intervals, two latent seeds and two 500-image training runs come with each number.'",
    "severity": "minor",
    "found_by": "R1",
    "confidence": 4,
    "competence_basis": "Methodology seat: the level at which uncertainty is quantified and the replicates behind each reported number (card_methodology focus 2).",
    "attribution": "regression",
    "attribution_evidence": "The sentence is new: the original contribution bullet (orig l.53-57) has no replication claim. Revised Table 1 caption (txt l.248) says 'latents (seed 0, 500 samples)', and Table 18 (txt l.2934-2948) lists only the five original models with seen-reference readouts.",
    "nearest_roadmap_item": "REV-R10",
    "non_match_rationale": "R10 requires per-run values, seed bookkeeping and a scoped scaling sentence. This issue is a new blanket claim that every number carries seed and run replicates, which R10 does not cover."
  },
  {
    "new_issue_id": "NEW-4",
    "description": "Off-atom ('new') shares for the same subset models are quoted from different, unlabelled sample sets. §4.1 gives the 2000-image model '50.1% off-atom' and the first 500-image model '41 of 1000 samples (4.1%)'. Table 1 'new' and §4.2 give 0.472, '47%', 0.038 and 0.042 (the 500 swap latents), while the intro and abstract say 'half'. Nothing tells the reader that these come from 1000-sample runs against 500-latent swap runs.",
    "location_anchor": "text: l.154-155 'The 500-image models memorise: 41 of 1000 samples (4.1%) are off-atom, and 4.4% for the second subset. The 2000-image model is balanced, with 50.1% off-atom.' against l.187 'and with 47% of its own samples new'",
    "severity": "minor",
    "found_by": "R1",
    "confidence": 4,
    "competence_basis": "Methodology seat: internal consistency of reported shares (card_methodology).",
    "attribution": "previously_missed",
    "attribution_evidence": "Present in both versions: the original §5.1 l.187-188 has '41 of 1000 samples (4.1%)' and '50.1% off-atom', and the original Table 3 (orig txt l.499-501) has learned-new 0.038 and 0.472. The revision adds a third figure ('47%', l.187) in the same section.",
    "nearest_roadmap_item": "REV-R9",
    "non_match_rationale": "R9 concerns the reference density of public-model numbers. This issue concerns which sample set the subset models' off-atom shares come from."
  }
]
```

---

## Dissents

None. Every must_fix and should_fix item was judged against its committed operationalization. Where a record allows equivalent fixes, the equivalence policy was applied visibly (R5, S13, S15, S16, S17). That is not a change of criterion.

## Escalation exceptions

None. No issue falls in the research_integrity, ethics, safety, legal_compliance or fatal_validity classes with an original-side anchor.

The S4 deletion of the companion-overlap disclosure is the nearest candidate, as a dual-submission transparency concern. It is a revision-introduced change already carried by the S4 MADE_WORSE verdict, so it is not an exception.

---

## Tallies (for information; the decision is derived later)

| obligation class | FULLY_ADDRESSED | PARTIALLY_ADDRESSED | NOT_ADDRESSED | MADE_WORSE | CANNOT_VERIFY | total |
|---|---|---|---|---|---|---|
| must_fix | 8 (R2, R3, R4, R5, R6, R8, R11, R12) | 4 (R7 → should_fix, R9 → should_fix, R10 → consider, R13 → should_fix) | 1 (R1) | 0 | 0 | 13 |
| should_fix | 9 (S6, S7, S8, S10, S13, S15, S16, S17, S19) | 6 (S2 → consider, S3 → consider, S5 → should_fix, S9 → consider, S11 → consider, S14 → consider) | 1 (S1) | 1 (S4) | 0 | 17 |
| consider | 1 (S12) | 1 (S18 → consider) | 0 | 0 | 0 | 2 |

- **should_fix_addressed_rate** = |{FULLY, PARTIALLY}| / |should_fix| = (9 + 6) / 17 = 15/17 = **88.2%**, computed on the 2A verdicts. The final rate is computed post-2B.
- **No must_fix or should_fix PARTIALLY_ADDRESSED item has a must_fix residual.**
- **New issues**: 4 in total.
  - Regressions: 3, all minor (NEW-1, NEW-2, NEW-3).
  - Previously missed: 1, minor (NEW-4).
  - Indeterminate: 0.
- **Rule matches on the 2A verdicts** (decision deferred):
  - B3 is met by R1 NOT_ADDRESSED.
  - B5 conditions are also present: must_fix PARTIALLY items with should_fix or consider residuals, S4 should_fix MADE_WORSE, and minor regressions.
  - B1 and B2 are not met: no critical items, and 1/13 must_fix items are NOT_ADDRESSED or MADE_WORSE.

[EVIDENCE-COMMITTED]
