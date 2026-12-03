# Paper A figure fixes, 2026-12-03

Implements `docs/review/figures_audit_2026-12-03_paperA.md` (items 1-5 as approved). Nothing committed.
Builds: `submit/build.py A_iclr A_tmlr A_arxiv` (tectonic). Figure numbers below are those of the
new builds; "before" pages are from the audit.

## Gates (final build)

| gate | result |
|---|---|
| builds | A_iclr 74 pp (was 74), A_tmlr 78 pp (was 77), A_arxiv 78 pp (was 77): all ok |
| `??` in PDF text | 0 in all three |
| ICLR Conclusion | ends on page 9 (Ethics starts p10) |
| Overfull > 2 pt from figures (A_iclr log) | none. The 41.7 pt (Fig 1) and 35.5 pt (Fig 4) boxes are gone. The 9 remaining boxes (5.5, 4.2, 40.2, 34.4, 40.2, 33.6, 37.7, 13.9, 10.1 pt) are the Table 2 tabular, `\placeblock{templatetab}`, `\placeblock{thmposmixblk}` and displays in the proofs; none of these were touched. A_tmlr and A_arxiv have none. |
| `check_notation.py A` | clean (same `(1-t)` warning as the baseline) |
| `verify_paper_numbers.py` | 882 passed, 8 failed (baseline: 882 / 8) |

## Cross-figure style (item 5)

- New `scripts/figures/figstyle_paperA.py`: wraps the shared `figstyle.py`, which is not edited. It is
  imported by every paper A script. Contents:
  - Colour roles: vermillion = blend only; blue `#0072B2` = exact field; ink/greys = atoms, baselines
    and theory lines.
  - `ATOM_FILL` (`#4d9cc9,#66b566,#7262da`): the atom identities in the basin maps. Validated as a set
    with the blend colour by `validate_palette.js --pairs all`: CVD worst 9.1, normal-vision worst 16.1, PASS.
  - `B_RAMP` (`#56B4E9,#0072B2,#003a5c`): ordered parameters. `--ordinal` PASS.
  - `BLEND_RAMP`: the probability-of-blend colour map, shared by Fig 7(b) and the phase diagram.
  - Line widths: data 1.5, theory 1.0 dashed, axes 0.8. Text is never below 7 pt.
  - `assert_inside_canvas()`.
- One sans face: `main.tex` preamble defines `\figsf`. Under fontspec (ICLR) it selects the OTF TeX Gyre
  Heros; otherwise it is `\fontfamily{qhv}`. All three TikZ files use `font=\figsf...`, with a
  `\providecommand` fallback for standalone previews. `pdffonts` now shows only TeX Gyre Heros in the TikZ
  figures and Nimbus Sans TT in the matplotlib figures; these have the same outlines, and LM Sans is gone.
  Math stays CM/LM.
- Status glyphs (check mark and cross) are removed everywhere. Endpoints are written neutrally as
  "-> training atom", "-> blend" or "null basin". Text is in ink, panel titles are a bold letter followed
  by regular text, and the colour sits on the marks.
- Both `fig_signed_combinations*.pdf` were rebuilt in one run on fm-lab-09. Their theorem numbers were
  checked against the PDF text of both builds.

## Per figure

| figure (label) | what changed | script / params | page before -> after (ICLR; TMLR) |
|---|---|---|---|
| Basin maps `fig:unrolled` | **Blocker fixed**: panel (d) is now on the canvas (maps `side=1.38, gap=0.10`, (d) at 4.47-5.45 in, `ts=0.42`), `savefig(bbox_inches=None)` + assert that every axes is inside the canvas. (a) retitled "One exact field"; (b) "Guidance, w=2.32" (absolute value, no implied threshold); (c) `(1+w) v̄ - w v*_unc`. New validated atom trio; centre = solid vermillion, edge midpoints = hatched vermillion (texture, also in the bars); atom labels in every map; ink text. (d) uses the native 32x32 images 158/230 from `results/cifar_composition_replay/selected_images.npz`, unresampled (`interpolation="none"`). ICLR variant without the two group headers (0.26 in lower). Caption: new colours; ICLR has a shorter caption. | `make_theory_hero_figure.py`; `LAYOUT=iclr` -> `fig_unrolled_exact_iclr.pdf` (new file), default -> `fig_unrolled_exact.pdf` | ICLR p18 (App. A) -> **p2, Figure 1** (the data teaser); TMLR p2 -> p2 (Fig 2) |
| Hero schematic `fig:overview` | **Blocker fixed**: `x=y=0.88cm` gives a natural width of 391 pt, under the 397.5 pt ICLR text width (was +41.7 pt overfull). (c) is titled "Guidance" and `w≥0` moved to the formula; two-line formulas in (c) and (e); text raised to `\footnotesize` (8 pt); "any c∈ℝ" moved to (1.1,1.35) off the arrow; a3 moved inside the panel; neutral verdicts; blend star in vermillion. | `figures/tikz/hero_interventions.tex` | ICLR p2 -> **p17, App. A.1 (Figure 3)** via `\moveblock{overviewfig}`; TMLR p2 -> p2 (Fig 1) |
| Tie mechanism `fig:tie-mechanism` | `\resizebox{0.72}` removed. The drawing is shrunk instead (`u=1.3`, natural width 295 pt), so text is 8 pt. Separator rule in both panels. In (b) the conditional arrows are 1.3x those of (a), and the sums at +p are +0.195 / -0.195. Verdicts "tie repels: -> atom" / "tie attracts: -> blend" fit inside the frames. "sum v" and titles in ink; blend star in vermillion. | `figures/tikz/tie_mechanism.tex` | ICLR p6 -> **p22, App. A.3 (Figure 4)** via `\moveblock{tiefig}`; TMLR p12 -> p12 (Fig 3) |
| Spectral basins `fig:spectral-basins` | **Overflow fixed**: `x=0.9cm`, `y=(0.45,0.4)cm`, panel spacing 4.62. Natural width 391 pt (was +35.5 pt). Titles are "Sink / Saddle / Source: ..."; neutral verdicts ("-> blend: Pr>0", "null basin: Pr=0"); ink headers; (c) basin line drawn full height, dashed below L; (b) white box behind ξ* removed; "decays" in grey. | `figures/tikz/spectral_basins.tex` | ICLR p22 -> p23 (Fig 6); TMLR p14 -> p14 (Fig 6) |
| Composition threshold `fig:composition` | **Moved into ICLR Section 5.3** in place of the tie cartoon: `\moveblock{compfig}` became a plain figure, and the appendix `\placeblock{compfig}` was removed. B is now a sequential blue ramp, not a categorical trio. "tie repels" no longer crosses the arrows (left arrows at x=0.74, labels on two lines); cosh-label moved; the three overlapping "B=k: P0=1" labels are replaced by a B legend plus one "dotted: P0=1" label, all in ink; theory line 1.0 pt. Height 2.55 -> 1.9 in. ICLR has a short caption; TMLR keeps the full caption plus "light to dark blue". "appendix" was dropped from the ICLR references to it. | `make_composition_figure.py` | ICLR p67 -> **p6 (Figure 2)**; TMLR p13 -> p13 (Fig 4) |
| **New** phase diagram `fig:phase` | Shows P0 over log10 w ∈ [-3,2] (41) × B ∈ [0.25,4] (39). Each cell above w_c is an exact-flow computation: it uses `composition_counterexample.py` unchanged (Radau, exact stopping rules, bisection tol 1e-8); below w_c P0 = 0 by Thm 5.3(b) (598 cells, white). Overlays: `w_c=1/sinh²B` (solid), `4e^{-2B}` (dashed), contours at 0.1/0.5/0.9, and a strip for guidance on one field, where P0 = 0 by Thm 5.2. Check against `results/theory_composition_20261019`: P0(B=1, 2w_c) = 0.4058990 vs 0.4058990. 1001 cells integrated in 515 s on 40 CPU processes. | new `scripts/figures/make_phase_diagram_figure.py`; cache `results/paperA_figs_20261203/{phase_diagram.npz,summary.json}` | **Did not fit** the full 9-page ICLR main text: it is in ICLR App. A.3, p22 (Figure 5), via `\moveblock{phasefig}`; TMLR Section 5.3, p14 (Fig 5) as the audit suggests. +1 TMLR page. |
| Signed combinations `fig:signed` | The 18 in-region cells with P < 0.01 now get the lightest ramp step instead of white; caption and docstring updated. Proved zeros: "0 (Thm x.y)" with no black tick. Values and leaders are in ink. "Pr(midpoint)" column header and colour-bar label are in the sans face. "w grows" sits on a leader arrow along the dashed line. `BLEND_RAMP` is used. | `make_signed_combinations_figure.py`, default and `LAYOUT=iclr` in one run | ICLR p24 -> p24 (Fig 7); TMLR p17 -> p18 (Fig 7) |
| Learned composition `fig:learned-composition` | Seed dots at alpha 0.55, ≥3 pt. ±SD bars clipped to [0,1] (caption says so). Legend moved to (b), lower right. Text 7 pt in ink. | `make_learned_composition_figure.py` | ICLR p25 -> p26 (Fig 8); TMLR p20 -> p20 (Fig 8) |
| Kernel tracking `fig:kernel-tracking` | The n_eff row has a header "n_eff:" plus values (xlim widened), so nothing touches the spine; x-axis labelled "(categorical axis)", caption says "equally spaced"; (b) per-condition markers in grey (alpha 0.5) with the three fits in colour; reference lines 1.0 pt; legend moved clear of the error bar. | `make_theory_kernel_tracking_figure.py` | ICLR p64 -> p65 (Fig 9); TMLR p68 -> p68 (Fig 9) |
| Intervention diagnostics `fig:intervention-validation` | (a) the four arms are drawn in ink with distinct hollow markers, dodged by 1.3^k in x, and the legend is titled "all four coincide" (y down to 1e-12 to hold it). (b) squares dodged ×1.8 so they show; the h=1 label in ink. (c) median line added (0.042 against a mean of 0.143); `direct_label` at 7 pt. Caption updated. | `make_intervention_validation_figure.py` | ICLR p65 -> p65 (Fig 10); TMLR p69 -> p69 (Fig 10) |
| CIFAR pairs `fig:cifar-composition` | Lower-case labels; columns numbered 1-8 and each grey line labelled at its end with its column number; x label "(categorical axis)"; images embedded at native 32 px (`interpolation="none"`). `fig_cifar_curve.json` is rewritten identically. | `make_theory_cifar_composition_figure.py` | ICLR p73 -> p72 (Fig 11); TMLR p76 -> p76 (Fig 11) |

## Text changes in `paper_theory/main.tex` (layout only)

No theorem, lemma or proposition statement or proof was changed, and the AI-use statement was not
touched. The changes:

- Preamble: `\figsf`.
- `\moveblock{overviewfig}`, `\moveblock{tiefig}` and `\moveblock{phasefig}` added, with their
  `\placeblock`s in App. A.1 and A.3.
- The unrolled figure and the composition figure are printed in place in both layouts.
- ICLR-only references: the intro cites Figure `fig:unrolled` instead of `fig:overview`; "appendix" was
  dropped before `fig:composition`; App. A.1 and A.3 lead sentences updated.
- Captions:
  - Figs `unrolled`, `composition`: ICLR-only short captions.
  - Fig `unrolled`: colours.
  - Fig `signed`: "lightest shade".
  - Fig `learned`: clipped bars.
  - Fig `kernel`: equally spaced, grey.
  - Fig `intervention`: dodge, median.
  - Fig `cifar`: column numbers.
  - Fig `phase`: new caption.
- To fit 9 pages (audit proposal 1 asked to trim about 4 lines), the ICLR-only "What this means in
  practice" paragraph was trimmed from 11 to 7 lines. These were dropped from it:
  - the "only the score-sum conjunction changes the support" clause (it duplicates contribution 1);
  - the "in our positive control ... end at training atoms" clause;
  - the copy-detection and `a_j=2z-a_i` details.

  The full text stays in App. A.1 (`\placeblock{practice}`).

## Not done / left as is

- `scripts/figures/build_all.sh` is shared with paper B, so it was not edited. To regenerate paper A in
  full, also run:
  - `LAYOUT=iclr` for `make_theory_hero_figure.py` and `make_signed_combinations_figure.py`;
  - `make_phase_diagram_figure.py`, which reads the cache and recomputes only with `--compute`.
- The overfull-hbox gate script for `scripts/checks/` (cross-figure item 3) was not added.
- Optional items not done:
  - square-root axis for Fig `learned` (c,d);
  - moving Fig `intervention`(c) next to Fig `learned`;
  - dropping the "at 10w_c" row of Fig `cifar`;
  - ToUnicode maps for the matplotlib CM glyphs (text extraction from Fig `signed` stays garbled);
  - removing theorem numbers from the Fig `signed` graphic (they were checked against both PDFs instead).
- The previous figure files were all regenerated in place. The new files are
  `fig_unrolled_exact_iclr.pdf` and `fig_phase_diagram.pdf`; nothing was deleted.
