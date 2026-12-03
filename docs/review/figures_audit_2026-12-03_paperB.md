# Figure audit, paper B ("Copying or Just Converging? A Held-Out Test for Memorisation in Diffusion Samplers")

Date: 2026-12-03. Build audited: `submit/pdf/B_neurips.pdf` (57 pp.; main text pp. 1-8, references start mid p. 8),
cross-checked against `submit/pdf/B_tmlr.pdf` (51 pp.). Source `paper_mechanism/main.tex` (09:38), figure files
`paper_mechanism/figures/*.pdf` (all dated 12-02 07:03, i.e. drawn **before** the reframing and before the
`paperB_20261203` runs). Standard: the `dataviz` skill (form, colour by job, fixed palette, thin marks, selective
direct labels, legend for >= 2 series, no colour-only identity) plus NeurIPS/ICLR reviewer expectations.
Read-only audit; the only things written are this report and a prototype in `/mnt/data/khoitm8/cache/tmp/figaudit_B/`.

## Figure map

| NeurIPS # (page) | TMLR # (page) | label | file | script |
|---|---|---|---|---|
| 1 (p2, main) | 6 (p13) | fig:swap | fig_swap.pdf | make_swap_figure.py |
| 2 (p5, main) | 8 (p38, appx) | fig:posterior | fig_posterior_choice.pdf | make_collapse_choice_figure.py |
| 3 (p15, appx) | 1 (p2, main) | fig:overview | tikz/overview.tex | (TikZ) |
| 4 (p16, appx) | 2 (p3, main) | fig:intuition | fig_teaser.pdf | make_paperB_figures_v2.py `fig_teaser` |
| 5 (p19, appx) | 3 (p7) | fig:landing-geometry | tikz/landing_geometry.tex | (TikZ) |
| 6 (p20, appx) | 4 (p8) | fig:mechanism | fig_mechanism.pdf | make_paperB_figures_v2.py |
| 7 (p21, appx) | 5 (p10) | fig:collapse | fig_collapse.pdf | make_paperB_figures_v2.py `fig_collapse` |
| 8 (p25, appx) | 7 (p17) | fig:landing | fig_landing.pdf | make_paperB_figures_v2.py `fig_landing` |
| 9 (p39, appx) | 9 (p40) | (Heun) | fig_heun.pdf | make_paperB_figures.py |
| 10 (p47, appx) | 10 (p49) | (collapse details) | fig_collapse_details.pdf | make_paperB_figures_v2.py |
| 11 (p49, appx) | 11 (p50) | (image training) | fig_image_training.pdf | make_paperB_figures.py |
| 12 (p50, appx) | 12 (p51) | (image class) | fig_image_class.pdf | make_paperB_figures.py |

The NeurIPS main text has exactly two figures, and **both show the old framing** (training images only).
None of the figures shows the paper's main result, the seen-minus-unseen difference.

## Summary table

| Fig (NeurIPS) | Verdict | Top issue | Severity |
|---|---|---|---|
| 1 fig:swap | Replace in main text; demote and relabel for the appendix | The page-2 figure argues "chosen early, landed late" (panel title, "image chosen"/"choice" bands) and compares against the undertrained 1000-image model, not the unseen arm; the caption has to open by saying the figure "says nothing about memorisation". Its public curves use the 5000/class reference (=L 0.306 at s=5), but Table 1 uses 1000/class (0.384) | **Blocker** (for the reframed story) |
| 2 fig:posterior | Move to appendix, relabel | Legend "network's choice"; training images only; data from older runs (`paperB_20261121`), public at 5000/class, again not matching Table 1; (b)/(c) titles run into each other | **Major** |
| 3 fig:overview | Redraw labels (TMLR page 2!) | Marker 1 "half chosen (s≈2.5)" and "which image was chosen" are old framing; no seen/unseen reference set anywhere | Major (TMLR) / minor (NeurIPS) |
| 4 fig:intuition | Keep; extend with an unseen-arm row (basis of new Fig 1) | Training-only; last caption sentence "when the images are chosen" | Minor |
| 5 fig:landing-geometry | Keep | Sans/serif mix inside one TikZ figure | Minor |
| 6 fig:mechanism | Keep | Direct label "1−ϱ_t→0" is crossed by the solid curve in (d) | Minor |
| 7 fig:collapse | Keep | "cosine 0.12" label collides with the row label "60 000 tr 0.431" of panel (b) | Minor |
| 8 fig:landing | Keep (it backs "Not a better detector") | (c): ϱ curve and C point share the purple colour; the (a) legend sits on the dashed curve | Minor |
| 9 Heun | Keep | Labels "c_k>1", "extrapolates (κ<0)" sit on the data | Minor |
| 10 collapse details | Keep | None of substance | OK |
| 11 image training | Keep | Uses a full page; acceptable for an appendix | OK |
| 12 image class | Keep | Serif (CM) y-label and h labels in an otherwise sans figure; tall, sparse panel (a) | Minor |

---

## Per-figure findings

### Figure 1: fig:swap (p2, main; TMLR Fig. 6, p13)
`fig_swap.pdf`, `scripts/figures/make_swap_figure.py`, data `results/n3_followup_20261111/{swap_summary.json, swap_public/swap_per_sample.npz}`.

**Does it serve the new story?** No. It is the first thing a reviewer sees after the abstract. The panel title
"(b) chosen early, landed late", the shaded bands "image chosen" / "landed" and the direct label "choice" make
the old claim. The caption's first sentence then retracts it ("so this picture alone says nothing about
memorisation") and its (b) part has to apologise for the word ("'Choice' (=L, ... not a choice in any stronger
sense)"). A reviewer will read this as a figure left over from an earlier paper. The thin-line comparison is the
1000-image model, which Section 4.2 says is undertrained and "we do not use as evidence". The comparison the
paper is about (seen against unseen) is not drawn.

**Accuracy (spot checks, `fig_swap.json` vs results):**
- Public =L (`nn_eq_learned`), s = 5, 2, 1: 0.306, 0.560, 0.896. These match `SEEN_UNSEEN_STATS.md` "Per-run
  values", row `public|seed0` (5000/class reference). Table 1 and Table 2 row 1 (seen arm, 1000/class fold 0)
  give **0.384, 0.614, 0.900**. Table 2 row 5 (0.306) and the text (l. 200-201: "with all 5000 ... 0.306
  instead of 0.384, so we compare the two arms only at equal density") confirm that the figure is drawn at the
  density the paper says it does not use for the comparison. Its caption points to Table 1 in the first
  sentence, so a reader comparing them will find different numbers. **Major.**
- Public landing at s = 1 and 0.5: 0.044 and 0.508 in the figure. Against the 1000/class reference
  (`paperB_e6_20261203/BERTRAND_AXIS.md`, `HANDOVER.md`) they are 0.116 and 0.576, the numbers quoted on p7
  (l. 231-232 "58% ... at t = 0.67"). The same quantity has two values in the paper.
- 1000-image model: =L 0.492 at s=5 matches Table 1. Landing 0.768 at s=1 and 0.118 at s=2 are consistent
  with a half-landing level of 1.33. Correct.
- Caption: "a switch at s = 1 already ends on the network's image for 89.6% (Table 5)": correct (5000/class).
  "s ≤ 0.2, from which at least 93% ... land": 0.930. Correct.

**Aesthetics:**
- The "image chosen" band label is centred on `sqrt(hi*1)` and overruns the y-spine; the "i" touches the
  axis (zoom at 500 dpi). Minor.
- Legend "1000-image model" is set with mathtext `$1000$`, so the digits are Computer Modern and the words are
  sans. Minor.
- Colour semantics clash. In (a), blue means "the exact field's image". In (b), blue means *landing*, which is
  an exact→net readout whose endpoint comes from the network. In Fig. 2 the same landing readout is black.
- (a) leaves about 30% of its height empty below the tiles for one footer line ("switch later (s↓) →").
  The rows are chosen ("first latent of its class whose image changes ..."). The caption discloses this, which is
  correct. 

**Fix:**
1. Main text: replace with the new test-idea figure (N2 below). Move fig:swap to the appendix next to Table 5.
2. If kept anywhere (`make_swap_figure.py`):
   - Rename the panel title (l. 151) to "readouts against training images only".
   - Delete the band texts at l. 140-142 or rename them to neutral thresholds ("=L ≥ 0.9", "≥ 93% land").
   - Rename the direct label "choice" (l. 147) to "=L".
   - Replace the `swap_sub1000` run (l. 120) with the **unseen** arm of the public model,
     `results/paperB_20261203/public_unseen/swap_per_sample.npz`, drawn dashed in the same colour.
   - Switch the seen arm to `results/paperB_20261203/public_fold0` (1000/class), so the figure reproduces
     Table 1.
   - Fix the legend label with `"1000-image model"` (no `$...$`).
   - Shift the band label to `ha="left"` at x = hi/1.05.

### Figure 2: fig:posterior (p5, main; TMLR Fig. 8, appendix)
`fig_posterior_choice.pdf`, `make_collapse_choice_figure.py`, data `results/paperB_20261121/{collapse_sigma/summary.json, swap/swap_clocks.json}`.

**Story:** this figure supports one interpretive paragraph ("What =L reads", l. 172-182): =L rises where the exact
posterior concentrates. That is still a useful point. But it is again training-only, and its legend says
"network's choice (net→exact on its own image)", which the text a few lines below tells the reader not to read
as a choice. TMLR already puts it in the appendix. NeurIPS gives it ~0.4 page of main text that the main
result needs.

**Accuracy:**
- (a) public, =L at s = 5: 0.306 (5000/class, `swap_clocks.json` → n3_followup_20261111). Table 1 has 0.384.
  This is the same mismatch as in Fig. 1.
- (c) 500-image, =L at s = 5: **0.928** (old run `n3_followup_sub500_20261111`). Table 1 has **0.926**
  (`paperB_20261201/e2_sub500s0_seed0`). The values are not material but are visibly different, and they come
  from different runs. Regenerate from the runs the tables use.
- The swap points are drawn at the nominal s ("drawn at σ = s"). The exact field takes over at the first
  schedule level ≤ s (s_eff = 4.16, 2.50, 0.80, 0.42, ... per `swap_clocks.json handover_brackets`). The
  figure's claim is an *alignment along σ* between the swap curves and the posterior curves, so the nominal
  placement shifts the vermillion and black curves right by up to ×1.25 relative to the blue ones (s=1 → 0.80).
  Either plot at `s_eff`, or show both as a horizontal bracket. Minor to major, depending on how much weight
  the paragraph puts on "close to what posterior geometry predicts".
- (c): the 500-image curves start at their plateau (=L 0.93, landing 1.0 at s=5), so the panel has no
  information in the swap range except "≥ 5". That is fine but wasteful.

**Aesthetics:**
- The panel titles "(b) 1000 images, 100 per class" and "(c) 500 images, 50 per class" nearly touch at 5.5 in
  (`wspace=0.08`, l. 96). Shorten them ("1000 images", "500 images") and put the per-class counts in the
  caption.
- Five legend entries in two columns above the panels: acceptable. Three blue line styles are told apart by
  dash only, which is fine in print (they are monotone curves).
- The panel (b) model is the undertrained one; same objection as in Fig. 1.

**Fix:** move to the appendix (NeurIPS as in TMLR), and use the freed space for N1. In the script:
- `entries[3]` → "=L (net→exact ends on the nearest image of the network's own sample)".
- Read `paperB_20261201`/`paperB_20261203` (fold0 for public).
- Optionally add the posterior-concentration curve for the **unseen** reference set (the collapse_sigma code
  already takes the reference set as input). That turns it into a seen/unseen figure: on the public model the
  two concentration curves and the two =L curves should coincide.

### Figure 3: fig:overview (NeurIPS p15 appendix; TMLR Fig. 1, p2)
`figures/tikz/overview.tex`.
- Story: the bottom axis's first and most prominent marker is "half chosen (s ≈ 2.5)" (l. 87). The
  right-hand key says "net→exact: which image was chosen above s". The caption says "the sampler settles the
  image it heads for". In TMLR this is the page-2 figure, next to an intro that still reads "Choice and landing,
  with a training-set control" (main.tex l. 235-310; the TMLR intro branch has not been reframed). In NeurIPS
  it is appendix-only, so it matters less.
- Accuracy: "s ≈ 2.5" is consistent with the 5000/class run (log-interpolating 0.306 → 0.560 crosses 0.5 at
  s ≈ 2.48). With the Table 1 reference (0.384 → 0.614) it crosses at ≈ 3.3. Use one reference throughout.
- Aesthetics: tidy, colour roles correct (vermillion network, blue exact, grey state). It sets text in the
  serif body font while every matplotlib figure is sans. That is acceptable for a schematic, but the bold
  serif headings ("EDM sampler: ...", "Swaps at level s") differ from the sans bold panel titles elsewhere.
- Fix:
  - Marker 1 → "=L reaches 1/2 (s ≈ 3), same for unseen images".
  - Right panel: add a third mini-row "reference set {a_j}: training (seen) | held-out (unseen)", with the
    readout "seen − unseen".
  - Key text: "net→exact: which reference image is reached".
  - Caption: replace "settles the image it heads for".

### Figure 4: fig:intuition (NeurIPS p16 appendix; TMLR Fig. 2, p3)
`fig_teaser.pdf`, `make_paperB_figures_v2.py::fig_teaser`.
- It is the most legible and attractive figure in the paper. The frame semantics (vermillion network, blue
  exact, black = that training image) are correct and explained.
- Accuracy: the caption's claims (exact prediction settles at σ = 1.9 for the public model and before 5.3 for
  the 500-image model; d1/d2 = 0.94 and 0.04) match the tile frames.
- Story: the public-model pair is exactly where the new point is made visually. The exact field settles on a
  training image at σ = 1.9, but it would equally settle on a *test* image if built from test images. Adding a
  third row "exact field, unseen images m*_U(x)" for the public model (and for the 500-image model, where it
  should *not* match the network) turns this into the paper's best page-1 figure (N2).
- Minor: the last caption sentence ("when the images are chosen ... Figure 1(b)") uses old wording. The
  references to Fig. 1(b)/2(c) will break if those move.

### Figure 5: fig:landing-geometry (p19)
TikZ, theory.
- Clear. Colours are consistent (blue m*, orange radial part, vermillion prediction).
- The in-panel captions ("radial part < n_t: ...") are sans and the math is serif: a mild mix. Fine for an
  appendix.
- No action.

### Figure 6: fig:mechanism (p20)
`fig_mechanism.pdf`.
- Strong one-dimensional illustration.
- (d): the direct label "1−ϱ_t→0" is struck through by the solid curve. Move the label to x ≈ 0.55 of the
  axis, y = 0.78, or put it right of the curve end.
- (d)/(e) are ~0.9 in wide. They are legible at 7 pt but cramped.
- (e) uses labels "(a)", "(b)", "(c)" for curves, which collide semantically with panel letters. Use "exact",
  "ϱ=0.6", "ϱ→1".
- Minor.

### Figure 7: fig:collapse (p21)
`fig_collapse.pdf`, `fig_collapse()`.
- The annotation `f"cosine\n{ts_[-1]:.2f}"` (l. 449) runs into panel (b)'s row label "60 000 / tr 0.431".
  Use `xytext=(-30, -10)`, `ha="right"`, or put the label below the curve.
- Otherwise clean: mean ± SD band, colour roles consistent.
- This figure is off the new story (training-time collapse). That is fine in the appendix.

### Figure 8: fig:landing (p25)
`fig_landing.pdf`, `fig_landing()`.
- Story: it backs "Not a better detector". Keep it in the appendix.
- Accuracy: the assertions in the script pin 0.990 (distance of D_θ at σ = 0.585) and 0.983 (C). The caption,
  text and Table 7 agree. The off-atom median for the 500-image model passes 0.9 by σ = 0.14 (Table 7: 0.957 at
  0.140). Correct.
- (c): ϱ (curve) and C (single point) are both `OI["purple"]`. C is a different statistic, so draw it black,
  or as a hollow marker with a leader label. Green/purple are adjacent with CVD ΔE 7.6 (deutan; validator WARN).
  That is legal only with secondary encoding, which the direct labels provide. Keep the labels.
- (a): the legend box (500/2000/public line styles) sits on top of the dashed 2000-image curves. Move it to
  `loc="lower left"`, where the curves are near 0.
- (b): the grey "AUC 1.000 / 0.983" text is fine.
- Minor.

### Figure 9: Heun (p39)
`fig_heun.pdf`.
- Correct and readable.
- (a): "extrapolates (κ<0)" overlaps the κ curve.
- (b): "c_k>1" and "c_k<1" sit on markers. Nudge them.
- Pink/green for 64/36 steps: CVD floor band, direct-labelled. OK.
- Minor.

### Figure 10: collapse details (p47), Figure 11: image training (p49)
No issues of substance. Fig. 11 takes a full page. That is acceptable in an appendix, though 3 checkpoints
instead of 6 would halve it.

### Figure 12: image class (p50)
`fig_image_class.pdf`, `make_paperB_figures.py`.
- (a): the y-label "tr Cov of completions" and the "h = 0/0.4" labels render in CM serif.
- (a) is a tall 2-line panel with large empty area. Make it shorter (match the height of the (b) block).
- The page has ~45% blank space from float placement.
- Minor.

---

## Cross-figure consistency and style guide

The infrastructure is good: one style module (`figstyle.py`), Okabe-Ito with named roles, every figure drawn
at 5.5 in with a 7-pt floor (prints at size in NeurIPS/ICLR, ×1.18 in TMLR), TrueType-embedded TeX Gyre Heros
plus CM math, vector output with only image tiles and scatter rasterised. The issues are semantic, not
technical:

1. **Colour roles drift.** `figstyle.COLORS` fixes vermillion = network ("learned"), blue = exact field,
   black = training image / on-atom. Fig. 1b breaks this: landing is blue. Fig. 2 draws landing black.
   - Rule: **colour = which field produced the thing** (vermillion network, blue exact, black training
     image); **line style = reference set** (solid seen, dashed unseen); **grey = paired difference**.
   - For the new seen/unseen figures, do *not* reuse vermillion/blue for seen/unseen (my prototype does, which
     shows the clash). Use black solid (seen) vs grey `#7a7a7a` dashed with hollow markers (unseen), and a black
     difference line with a grey CI band.
   - Or add two new roles to `COLORS`, e.g. `"seen": OI["black"], "unseen": OI["sky"]` (black vs sky passes
     every CVD check).
2. **Vocabulary.** Retire "choice", "chosen", "image chosen", "network's choice" in every figure, panel title,
   legend and caption (fig_swap l. 140/147/151, make_collapse_choice l. 89, overview.tex l. 87 and its right
   key, teaser caption). Use "=L" (with a gloss in the caption), "landing", "swap level s".
   - The x-axis names are currently "switch noise level s" (Fig. 1), "noise level σ" (Fig. 2/8/9) and "swap
     level" (text). Use "swap level s" whenever the x-variable is the swap level, and "noise level σ" otherwise.
3. **One reference set per quantity.** Every plotted public-model =L or landing value must use the Table 1
   reference (1000 images/class, fold 0) unless the caption says otherwise. Today Figs 1-3 use 5000/class, and
   the text explicitly says the two densities differ (0.306 vs 0.384).
4. **One data vintage.** Figs 1-2 read `n3_followup_20261111` / `paperB_20261121`, while all tables read
   `paperB_20261201` / `paperB_20261203`. Repoint the scripts and add an assert (as `fig_landing` already does)
   that the plotted value equals the table value, e.g. `assert eqL_public_s1 == 0.900`.
5. **Nominal vs hand-over level.** Wherever swap readouts share an axis with σ-indexed curves, plot at the
   hand-over level `s_eff` (or state in the caption that nominal s is used and the hand-over is at the first
   schedule level ≤ s).
6. **Panel titles that assert a conclusion** ("chosen early, landed late", "new images lose contraction
   first") are a good practice only if the conclusion is the paper's current one. Audit them with the text.
7. **Fonts:** remove stray mathtext for plain numbers (`$1000$` in Fig. 1 legend). Use `\mathrm{tr}` only for
   the operator, not whole labels (Fig. 12). TikZ figures may stay serif, but use one heading style.
8. **Reproducibility paragraph** (main.tex l. 1712-1718) lists the figure scripts. Update it when the figures
   change.

---

## Proposed new figures (ranked by value / effort)

Page budget (NeurIPS): the main text ends at l. 295 on p8 and the references start halfway down p8, so
**≈ 1.4 pages** are free under the 9-page limit. Moving Figs 1 and 2 (≈ 0.9 page together) to the appendix
frees more.

### N1. Main result: seen vs unseen, five models, paired differences. Value: very high; effort: low (≈ 0.5 day)
- **Purpose:** the figure version of Table 1, and the paper's headline. It shows where the training set
  matters (from s = 5 on the subset models) and that the public model shows a flat zero with tight CIs.
- **Section:** 4.2, replacing Fig. 2 (fig:posterior → appendix). Table 1 can then shrink to the s=1/s=5
  columns or move to the appendix.
- **Data:**
  - =L seen/unseen/diff/CI per s: `results/paperB_20261203/SEEN_UNSEEN_STATS.json["models"][m]["eqL"]`,
    already computed.
  - Landing per s: compute on-atom share `exact2net@s:d1/d2 < 1/3` with the same paired bootstrap, from the
    per-sample npz. Reuse `scripts/mechanism/paperB_seen_unseen_stats.py::load(m, arm)`: seen =
    `paperB_20261201/e2_{m}_seed0` (public: `e1_public_seen1000` = `paperB_20261203/public_fold0`), unseen =
    `e1_{m}_unseen`.
  - Seed/run spread: `runs` and `public_folds` (a thin grey band of the five public folds on the seen curve
    makes the "within fold variation" point visually).
- **Layout:** full width 5.5 × 2.9 in, small multiples:
  - Columns: 500 (two runs overlaid, thin), 2000, public. The 1000-image model goes in the appendix, or as a
    4th narrow column greyed out.
  - Row 1: =L seen (solid) vs unseen (dashed).
  - Row 2: landing seen vs unseen.
  - Row 3: seen − unseen for both readouts, with paired 95% bands and a zero line.
  - Shared x "swap level s" (log, decreasing), shared y per row.
- **Prototype** (=L rows only, all five models, from the JSON, 30 lines):
  `/mnt/data/khoitm8/cache/tmp/figaudit_B/proto_seen_unseen.png` (script:
  `/tmp/claude-1006/-mnt-data-khoitm8-cfm-collapse/1f377fba-8038-41ad-9a32-b486a9b205b6/scratchpad/proto_seen_unseen.py`).
  It confirms the form works: the 500/2000 gap is obvious and the public difference hugs zero inside a ±0.06
  band. It uses vermillion/blue for seen/unseen only as a placeholder; see style rule 1.
- **Displaces:** Fig. 2 (≈ 0.45 page). Net cost ≈ +0.1 page.

### N2. Page-2 test-idea figure. Value: very high; effort: medium (1-1.5 days)
- **Purpose:** make the held-out test understandable in 10 seconds: same latent, same network, same handed
  state; the exact field is built once from seen images and once from unseen ones.
- **Section:** replaces Fig. 1 (fig:swap → appendix).
- **Layout (5.5 × 2.4 in):**
  - (a) Schematic, left ~45%. A noise → network-until-s bar. Then a fork into "exact field from training
    images {a_j}∈S" and "exact field from held-out images {a_j}∈U". Each branch ends in an endpoint tile with
    its readout (=L ✓/✗). Below: "difference = what is specific to the training set". Reuse the
    overview.tex TikZ blocks (orange/blue boxes) for visual continuity.
  - (b) Image strip, right ~55%. Teaser style: for one latent of the public model and one of the 500-image
    model, rows network D_θ, exact (seen), exact (unseen), columns the swap levels. On the public model both
    exact rows settle on *an* image at the same level. On the 500-image model only the seen row reaches the
    network's image.
- **Data:**
  - (b) from swap endpoints only, no new inference: `paperB_20261203/{public_fold0, public_unseen,
    sub500s0_seen, sub500s0_unseen}/endpoints.npz` (float16 endpoints; regenerable, see that folder's README)
    plus `swap_per_sample.npz` `net2exact@s:nn`. CIFAR-10 test images come from the reference_sets folder.
  - A per-σ "m*(x)" strip like the teaser would need the network states. Exact-field evaluation on 1000
    images/class is CPU-cheap, but the states must be re-sampled (GPU, minutes).
- **Displaces:** Fig. 1 (≈ 0.55 page). Net ≈ 0.

### N3. Hand-over and fixed hand-over. Value: medium-high; effort: low (≈ 0.5 day)
- **Purpose:** show, rather than list, that the subset models' training-set specificity sits in the late field
  and not in the handed state. This is the paragraph on p7, l. 209-225, which is currently a wall of numbers.
- **Data:**
  - (a) `results/paperB_20261203/HANDOVER.json`: landing share by hand-over d1/d2 bin, seen vs unseen, for
    public / 2000 / 500 at s = 1 and 0.5.
  - (b) `results/paperB_e6_20261203/handover.json`: fixed states handed over by the exact field of the
    2000-image training set or of the test set, landing of the public vs the 2000-image network at s = 1, 0.5,
    0.2 (1.000/0.476 and 0.006/0.328 at s=1).
- **Layout:** 5.5 × 1.7 in.
  - (a) Dot plot: x = hand-over d1/d2 bin, y = landing share, one small multiple per model, seen solid
    vs unseen hollow; bin n as marker size or in the caption.
  - (b) Slope/dot chart: two hand-over sources × two networks, at three s.
- **Displaces:** ~12 lines of text in 4.2 (which can shrink to 4 lines). Cost ≈ +0.25 page. Fits in the
  free space.

### N4. Two published protocols under the test (Dodson / Bertrand). Value: medium; effort: low (≈ 0.3 day)
- **Purpose:** the "confirms one, qualifies the other" claim from the abstract/intro, at a glance.
- **Data:**
  - `results/paperB_e6_20261203/bertrand_axis.json`: copy share vs t = 1/(1+s), seen/unseen, public / 2000 /
    500.
  - `dodson.json`: 4 exchange configurations × seen/unseen.
- **Layout:** 5.5 × 1.6 in, two panels.
  - (a) Bertrand axis: three model colours, solid seen / dashed unseen. The public pair overlaps, while the
    2000 and 500 pairs separate by up to 1.0.
  - (b) Dodson: dot plot of copy share for "500 alone / public alone / 500 out, public in / public out,
    500 in", seen filled vs unseen hollow.
- **Combine with N3** into one 1×3 or 2×2 "mechanism and applications" figure (≈ 0.35 page) if space is
  tight.
- **Displaces:** ≈ 8 lines of "Two published protocols".

### N5. Public-null robustness forest plot. Value: medium-low; effort: low (≈ 0.3 day)
- Table 2 as a forest plot. Rows: fold 0-4 / test / dedup / all-5000 / SSCD seen / SSCD unseen. Columns: =L at
  s=1, =L at s=5, half-landing (log scale). Draw a vertical band for the unseen value ± the paired CI.
- It makes the "unseen arm falls inside the range of five seen folds" claim visual.
- Data: `SEEN_UNSEEN_STATS.json["public_folds"/"public_dedup"]`, `FEATURE_COPIES.json`.
- Appendix, or the main text only if N3/N4 are cut. The table already serves well, so this is the lowest
  priority.

**Recommended main-text plan (NeurIPS, 9 pages):**
- N2 replaces Fig. 1 on p2.
- N1 replaces Fig. 2 in 4.2.
- N3+N4 go in as one compact strip figure in the free ≈ 1 page.
- Figs 1 and 2 move to the appendix with the relabelling above.
- Net: three main-text figures that all show seen vs unseen; none show training-only readouts.
- TMLR: apply the same plan. Its overview (page 2) and teaser (page 3) must also be relabelled (or the teaser
  extended per N2), because there they are the opening figures.
