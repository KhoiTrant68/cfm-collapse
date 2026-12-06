# Paper B coherence rewrite, 2026-12-04

File: `paper_mechanism/main.tex` only (checklist untouched). No number, table cell, figure, theorem/proof
statement or AI-use paragraph changed. Edits made with Edit only.

## Per section

- **Abstract**: unchanged (already matched the held-out framing).
- **Introduction**: one intro for all layouts. The TMLR branch that led with Theorem `thm:relerr` and the
  flight analogy ("two decisions", "picks its airport", "early choice and late landing") is removed; TMLR
  now uses the 9-page paragraphs (hybrid samplers -> held-out test -> results) plus one short paragraph
  presenting Sections 3-4 as supporting theory that no experiment tests. Research question unified
  ("how much of where a sampler lands, and when, is specific to the training images"). "Why it matters"
  block rewritten for the test (generalisation / noise level for audits / where mitigation could act).
  "Early choice and late landing" sentence reworded as agreement with the nearest image + landing.
- **Contributions**: the three 9-page bullets are now shared; TMLR drops "Choice and landing", "A landing
  condition", "What the loss cannot certify", "Collapse" and gets one "Supporting theory" bullet instead.
  Section refs made layout-correct. Following paragraph tightened (no content change).
- **Related work**: "our first decision corresponds to the collapse" / "the level at which the image is
  chosen" replaced by "=L (agreement with the nearest reference image) rises at the collapse level" in
  both short and full versions; "control" -> "held-out test".
- **Setting (9-page)**: =L defined once as "agreement with the nearest reference image"; "reference set",
  seen/unseen and landing defined here. Heading "held-out control" -> "held-out test".
- **Theory sections (TMLR) / App. A (9-page)**: TMLR landing-section intro no longer calls Thm `thm:relerr`
  "the main result"; says it is supporting theory not tested by the experiments. Fixed a wrong pointer
  (TMLR: relative error on EDM is measured in Sec. `sec:contraction`, not `sec:edm`).
- **Experiments intro**: removed "when is the image chosen / settles on an image"; both layouts state
  the held-out test as the question.
- **Sec. 4.1/5.2 (renamed "EDM models of CIFAR-10", was "Landing in EDM image models")**: one list of
  models; the second 2000-image model and the 50000-image model trained with the subset recipe are
  named here once; the duplicate sentence introducing the 1000-image model removed in the 9-page layout.
- **Sec. 4.2/5.3 (renamed "The held-out test on swap readouts")**: one shared protocol paragraph
  (levels, arms, pairing, pre-stated readings and their failure) for all layouts — the TMLR branch now
  also states the pre-stated readings, as limitations already referred to them. TMLR gets a short
  definition paragraph for net->exact/=L/=E/exact->net/reference set. The old TMLR paragraph "The image
  is settled at medium noise" became "What =L reads" (same numbers; "settles/selects/re-selects/chosen"
  replaced; its last sentences that repeated Table 1 numbers were dropped). Window-swap paragraph:
  "images are settled" -> "=L passes one half" (table cell "half settled" kept and pointed to).
  Transitions added to "Where the training set matters" (recipe sentence), "Landing and the hand-over"
  (opening question; "fixed hand-over" named), "Two published protocols" (topic sentence).
- **Contraction / "Not a better detector"**: "memorising model" -> "500-image model"; "balanced
  2000-image model" -> "2000-image model"; TMLR "the control that holds the handed state" -> "the fixed
  hand-over".
- **Limitations**: reordered (held-out test first, then experiments, then theory) and de-duplicated: the
  recipe caveat appeared twice and is now stated once (all caveats kept: one run, one recipe, no sizes
  between 2000 and 50000; resolution ~7 points; no equivalence margin; pre-stated readings failed;
  pixel/SSCD only; run-to-run spread). Stale inventory fixed: "three fully trained subset models (two at
  500, one at 2000)" -> "four (two at 500, two at 2000)" plus the 50000-image subset-recipe model, as in
  Table `tab:seen-unseen`. The sentence "the 2000-image model shows landing specificity does not need full
  memorisation" removed here (it is a result, stated in Sec. 4.2).
- **Conclusion**: the 9-page conclusion is now shared; TMLR adds one paragraph on the supporting theory
  (theorem compatible, untested; nearest-image distance is the better detector), keeps Implications
  (minus the sentence that repeated the first paragraph) and Open questions ("how the two decisions
  behave under guidance" -> "how the seen-minus-unseen gap behaves at intermediate sizes, other datasets,
  under guidance and for partial copies").
- **Teaser caption**: "the image is settled early" removed.
- **Appendices**: moved-material intro no longer claims the theorem is in the main text (stale since the
  move); appendix organisation and the `app:swap-rep` title describe the held-out-test material;
  "Choice and the exact posterior" -> "=L and the exact posterior" (all "choice/chosen" -> =L wording);
  `tab:robust-choice` / `tab:robust-landing` captions reworded; "settling level" -> "=L level";
  pre-stated reading "a choice specific to the network" -> "a readout specific to the training images"
  (matches main text); "Second seed and balanced model" -> "Second 500-image model and the 2000-image model".
- **Reproducibility**: "recipe-matched 50000-image model" -> "50000-image model trained with the subset recipe".

## Gates

- Builds: B_neurips 59 pp, B_iclr 53 pp (was 52; appendix float placement), B_tmlr 54 pp; no `??`.
  Conclusion ends on p. 9 in NeurIPS and ICLR.
- `paperB_verify_swaprep` passes; `check_notation.py B` clean; `verify_paper_numbers.py` 882 passed / 8
  failed (baseline identical).
- PDF number diff (`pdf_numbers.py` snapshots before/after, with a presence check): no value absent from
  the baseline appears in any layout except page-margin line numbers (ICLR 2808-2861, NeurIPS 802);
  every removed value is still present in the same layout (TMLR: 0.45, 0.896, 0.900, 0.93, "5.2";
  NeurIPS/ICLR: 0.5, and line numbers 1944/102/104). Count increases only of existing values (TMLR now
  shares the 9-page intro/conclusion/pre-stated readings: 0.15, 0.23, 0.08, 9.8, 13.6, 5.0, 5.8, 500,
  2000, 50000, years of citations; NeurIPS/ICLR: 500, 2000, section number 4.2).

## Deliberately left

- Table cells "half settled by s=" / "90% land / settled" (tables are frozen); prose now points to them.
- Notation-table row "=L, =E: agreement of the nearest training image..." (table cell).
- Figure file name `fig_posterior_choice.pdf` and the figure's own panel labels.
- Main text "the unseen arm falls inside the range of five seen folds" vs appendix "inside or at the
  edge": not changed, to keep the claim exactly as before; the author may want to align them.
- Checklist Q2 justification still says "recipe-matched $50000$-image run" and "the control"; not a
  contradiction, so untouched per scope.
