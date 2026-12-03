# Figure fixes and new figures, paper B (2026-12-03)

Implements `docs/review/figures_audit_2026-12-03_paperB.md` (author-approved order N1, N2, N3+N4, framing, style).
Nothing committed; no files deleted; CPU only. `.tex` edited only with the Edit tool.

## New shared style (paper B only)

- `scripts/figures/figstyle_paperB.py` (new; `figstyle.py` untouched). Roles: vermillion = network, blue = exact
  field, black = training/reference image; solid + filled markers = seen, dashed + hollow = unseen; grey band +
  dark line = paired seen-minus-unseen difference; seen black / unseen mid-grey where a readout is not tied to one
  field. Helpers `seen_kw`, `unseen_kw`, `swap_axis` ("swap level s"), `assert_close` (plotted == printed).

## 1. N1, main result: `fig:seen-unseen` (+ appendix `fig:seen-unseen-all`)

- New `scripts/figures/make_seen_unseen_figure.py` -> `fig_seen_unseen.pdf` (500 run 1, 500 run 2, 2000, public),
  `fig_seen_unseen_all.pdf` (+ 1000-image model), `fig_seen_unseen.json`.
- Rows: =L, its paired difference, landing, its paired difference; 95% paired bootstrap bands (=L from
  `SEEN_UNSEEN_STATS.json` as stored; landing bootstrap computed here, B = 4000, seed 20261204).
- Data: `paperB_20261201` per-sample npz via `paperB_seen_unseen_stats.load` (public seen = 1000/class fold 0).
- Asserts: =L seen/unseen/diff/CI at s = 1 and 5 and half-landing levels == Table `tab:seen-unseen` (all five
  models); landing == `paperB_e6_20261203/bertrand_axis.json` (public, 2000, 500 first); =L recomputed == JSON.
- Placement: right after `tab:public-checks` in Section 5.2 (all layouts; NeurIPS p6). Referenced in "Where the
  training set matters" and in "Two published protocols" (the landing rows are the Bertrand et al. axis). Appendix
  version in `app:swap-rep` after "An unseen reference set".
- `fig:posterior` moved to the appendix in the 9-page layouts: the `\ificlr\posteriorfigure` call in Section 5.2 is
  gone and the appendix call (EDM experiments) is now unconditional; "What =L reads" now says "(appendix)".

## 2. N2, page-2 test figure: `fig:test`

- New `scripts/figures/make_test_idea_figure.py` -> `fig_test_idea.pdf` (+ `.json`): (a) vector schematic (net->exact /
  exact->net bars, reference set seen vs unseen, "seen - unseen"); (b) raster tiles from stored endpoints.
- **Deviation:** endpoints were saved only for `public_fold0`, `public_unseen`, `sub2000_seen`, `sub2000_unseen`
  (no 500-image endpoints), so the memorising example is the **2000-image model** (latent 4), not a 500-image model;
  public latent 5. Rule (caption + docstring): first latent with the most common non-trivial =L pattern. Rows are
  "network alone" (own sample) then net->exact endpoints with the seen and the unseen exact field, s = 5 ... 0.2;
  vermillion frame = the reference image nearest the network's sample (=L). The script checks that these runs
  reproduce the `paperB_20261201` nearest-image indices exactly.
- 9-page layouts: `\testfigure` replaces `\swapfigure` in the introduction (NeurIPS/ICLR p2); the intro sentence
  "(Figure fig:swap)" now points to `fig:test`. `fig:swap` is placed in Appendix "Measurement protocol" after
  `tab:swap` (NeurIPS p24). TMLR: `fig:test` then `fig:swap` at the start of Section 5.3.

## 3. N3+N4 strip: `fig:handover`

- New `scripts/figures/make_handover_figure.py` -> `fig_handover.pdf` (+ `.json`): (a) landing by hand-over d1/d2 bin,
  seen vs unseen (500 first and 2000 at s = 1, public at s = 0.5, as the text quotes; bins with n < 5 not drawn),
  (b) fixed hand-over (`handover.json`), (c) Dodson model exchange (`dodson.json`). The Bertrand axis is not a
  separate panel: it is exactly the landing rows of `fig:seen-unseen` (asserted equal), and the N1 caption and
  text say so.
- Asserts: subset seen bins all 1.00 and unseen bins <= 0.01 at s = 1; public s = 0.5 bins 0.76/0.76, 0.16/0.26,
  0.07/0.05; fixed hand-over 1.000/0.476/0.006/0.328; Dodson 0.004, 0.922, 0.962, unseen <= 0.002.
- Fits in the NeurIPS main text (p7). References added to "Landing and the hand-over" and "Two published protocols".

## 4. Old framing removed, data repointed, captions

- `make_swap_figure.py`: data `paperB_20261201/{e1_public_seen1000, e1_public_unseen}` (1000/class, the density of
  `tab:seen-unseen`); tiles from the fold-0 reference images; the 1000-image-model curves replaced by the unseen arm
  (dashed); "chosen early, landed late", "image chosen", "landed" bands and "choice" label removed; `$1000$`
  mathtext gone; asserts vs `tab:seen-unseen` (=L s = 1, 5) and `bertrand_axis.json` (landing). Figure height
  2.65 -> 2.3 in (empty space under the tiles). Caption rewritten; its "89.6% (Table tab:swap)" became "90.0%
  (Table tab:seen-unseen)" and the "at least 93% land for s <= 0.2" band sentence was dropped, because the figure
  now plots the 1000/class runs (both values are printed in the tables).
- `make_collapse_choice_figure.py`: swap readouts recomputed from `paperB_20261201` per-sample files
  (`e2_public_seed0`, 5000/class, = `tab:swap` and the posterior paragraph; `e2_sub1000_seed0`; `e2_sub500s0_seed0`
  = `tab:seen-unseen`), Wilson intervals; asserts vs `tab:swap` (public, 1000) and `tab:seen-unseen` (500).
  Legend "network's choice" -> "=L (net->exact ends on the image nearest to the network's sample)"; panel titles
  shortened; readouts black circles/squares, posterior thresholds dark/light blue (dashed now means unseen
  everywhere). The script no longer writes into `results/paperB_20261121/collapse_sigma/` (an earlier run of mine
  overwrote those three tracked files; they were restored byte-for-byte from the git index).
- `figures/tikz/overview.tex`: "half chosen" -> "=L reaches 1/2 (s ~ 2.5)"; key "which image was chosen above s" ->
  "which reference image is reached"; new note "m* from the training images (seen) or as many held-out ones
  (unseen); readout: seen - unseen"; legend moved down.
- Captions: overview (no "settles the image it heads for"/"was chosen"; states the 5000/class density of s ~ 2.5
  and the seen/unseen readout), teaser (last sentence now points to `fig:seen-unseen`), `fig:swap`,
  `fig:posterior` (density per panel, "drawn at sigma = s, hand-over at the first schedule level <= s").
- Reproducibility statement lists `make_seen_unseen_figure.py`, `make_test_idea_figure.py`,
  `make_handover_figure.py` (supp_B picks them and `figstyle_paperB.py` up).

## 5. Minor per-figure fixes (audit list)

- Fig. mechanism (d): "1 - rho_t -> 0" moved off the solid curve; (e) curve tags "(a)/(b)/(c)" -> "exact",
  "rho_t = 0.6", "rho_t -> 1".
- Fig. collapse (a): "cosine 0.12" now below-left of the curve end, one line (no collision with panel (b));
  ylim 0.07 -> 0.05.
- Fig. landing: (c) C point and label black (was the rho purple); (a) legend moved above the curves (smaller),
  "late window of C" right-aligned.
- Fig. Heun: (a) "extrapolates (kappa<0)" off the kappa curve; (b) "c_k >= 1" and "c_k < 1" off the markers.
- Fig. image class: sans y-label "trace of covariance of completions" and "h = 0/0.4" (no CM serif); panel (a)
  shortened to the height of the (b) block.

## Not done / left alone

- `scripts/figures/build_all.sh` and `scripts/README.md` (figure owner table) are shared with paper A, so the
  three new scripts are not added there; run them directly (`PYTHONPATH=. python scripts/figures/<name>.py`).
- Teaser figure itself unchanged (caption only); no unseen-arm row (would need new GPU inference of the states).
- Fig. posterior still plotted at nominal s (caption states the hand-over convention), not at s_eff.
- N5 (forest plot of the public null) not made (not in the approved list).
- Text outside figure environments/figure-referring sentences (e.g. the appendix paragraph "Choice and the exact
  posterior") still uses "choice" wording; out of scope for this pass.

## Build and gates (after the last change)

- `submit/build.py B_neurips B_iclr B_tmlr supp_B`: all ok. NeurIPS 58 pp. (main text: Conclusion starts p8, ends
  p9, References p9), ICLR 52 pp., TMLR 54 pp., supp_B 70.0 MB (cap 95).
- No `??`, no undefined references. Overfull boxes: NeurIPS/ICLR 22.6 pt and 13.6 pt in two appendix proof
  displays (pre-existing, not figures); TMLR 2.5 pt in Table `tab:seen-unseen` (table, not a figure).
- `paperB_verify_swaprep`: passes. `check_notation.py B`: clean (2 pre-existing (1-t) warnings).
- Every changed figure page was looked at in the built PDFs (NeurIPS pp. 2, 6, 7, 8, 15, 16, 24, 39, 46; ICLR p6;
  TMLR pp. 13, 18) and each regenerated figure standalone.
