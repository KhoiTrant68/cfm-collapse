# Figure audit, paper A (exact CFM fields: which interventions leave the training set), 2026-12-03

Builds audited: `submit/pdf/A_iclr.pdf` (74 pp; main text pp. 1-9) and `submit/pdf/A_tmlr.pdf` (77 pp).
Source: `paper_theory/main.tex`, `paper_theory/figures/`, `paper_theory/figures/tikz/`, `scripts/figures/`.
Standard: the dataviz skill (form, colour roles, the palette validator, marks, labels) plus what ICLR/NeurIPS reviewers expect.
Method: every page that carries a figure was rendered and read, and figure PDFs were rendered at 220-300 dpi. I read the LaTeX logs (`submit/A_iclr/main.log`, `submit/A_tmlr/main.log`) and `pdffonts`/`pdfimages`. Copies of the scripts for Figs 6-9 (ICLR numbering) were re-run with their output sent to `/mnt/data/khoitm8/cache/tmp/figaudit_A/`. Plotted numbers were checked against `results/`. Nothing in the repository was modified.

## Figure map

| ICLR # (page) | TMLR # (page) | label | file | generator |
|---|---|---|---|---|
| 1 (p2, main) | 1 (p2) | `fig:overview` | `figures/tikz/hero_interventions.tex` | TikZ |
| 2 (p6, main) | 3 (p12) | `fig:tie-mechanism` | `figures/tikz/tie_mechanism.tex` | TikZ (ICLR: `\resizebox{0.72\textwidth}`) |
| 3 (p18, App. A) | 2 (p2) | `fig:unrolled` | `fig_unrolled_exact.pdf` | `make_theory_hero_figure.py` |
| 4 (p22, App. A) | 5 (p14) | `fig:spectral-basins` | `figures/tikz/spectral_basins.tex` | TikZ |
| 5 (p24, App. A) | 6 (p17) | `fig:signed` | `fig_signed_combinations{_iclr}.pdf` | `make_signed_combinations_figure.py` (`LAYOUT=iclr`) |
| 6 (p25, App. A) | 7 (p20) | `fig:learned-composition` | `fig_learned_composition.pdf` | `make_learned_composition_figure.py` |
| 7 (p64) | 8 (p68) | `fig:kernel-tracking` | `fig_kernel_tracking.pdf` | `make_theory_kernel_tracking_figure.py` |
| 8 (p65) | 9 (p69) | `fig:intervention-validation` | `fig_intervention_validation.pdf` | `make_intervention_validation_figure.py` |
| 9 (p67) | 4 (p13) | `fig:composition` | `fig_composition.pdf` | `make_composition_figure.py` |
| 10 (p73) | 10 (p76) | `fig:cifar-composition` | `fig_cifar_composition.pdf` | `make_theory_cifar_composition_figure.py` |

The ICLR main text (pp. 1-9) contains **only the two TikZ schematics**: there is no data figure. The ICLR text cites the moved figures as "appendix Figure 4/5/6/9".

## Summary

| Fig (ICLR) | Verdict | Top issue |
|---|---|---|
| 1 hero schematic | **Blocker** | Sticks out 41.7 pt (about 15 mm) past the right margin in the ICLR main text (`Overfull \hbox (41.68pt)` at l.106-136). The (c) title runs into (d). |
| 2 tie mechanism | **Major** | Scaled to 0.72: the text prints at about 5.8 pt and "subtracted" at about 5 pt. The verdict line in (b) is wider than its frame and crosses it. |
| 3 basin maps (`fig:unrolled`) | **Blocker** | The caption describes a panel (d) (CIFAR-10 pair) that is not in the PDF: the script draws it off the canvas. |
| 4 spectral basins | **Major** | Sticks out 35.5 pt past the right margin (ICLR appendix, l.108-2002). The ✓/× glyphs mark the paper's own result as a "failure". |
| 5 signed combinations | Minor | Hard-coded theorem numbers in two layout copies (they are correct today). The white "p<0.01" cells inside the region read as missing data. |
| 6 learned composition | Minor | The individual-seed dots are almost invisible. ±SD bars run past 1. Points crowd near 0 on the linear axes. |
| 7 kernel tracking | Minor | The `n_eff = 3.5` label collides with the y-axis spine. The top-right cluster in (b) cannot be read. |
| 8 intervention diagnostics | Minor | In (a) four lines coincide. In (b) the squares are hidden under the circles. In (c) the "mean of 5 seeds" is driven by one outlier seed. |
| 9 composition threshold | OK / minor | Accurate and the best figure in the paper, but it sits in the appendix in the ICLR build. Small label/arrow collision. |
| 10 CIFAR pairs | Minor | Categorical x-axis with unequal steps. The grey per-pair lines cannot be traced back to the image columns. Images are soft-resampled and the labels are in Title Case. |

Accuracy: every number I spot-checked matches its result file (details per figure). I found **no data error**. The two blockers are layout and caption-to-figure faults.

---

## Per-figure findings

### Fig 1 (ICLR p2; TMLR Fig 1 p2): `fig:overview`, `tikz/hero_interventions.tex`

What it shows: five panels on one geometry: exact field, label noise, guidance, two fields, three fields. Only (e) reaches the midpoint.

Aesthetics
- **Blocker: margin overflow in ICLR.** The natural width is 5×2.85+4×0.15 = 14.85 cm, and the (e) formula pokes out about 0.6 cm more. The ICLR `\textwidth` is 13.97 cm, and the figure is `\input` without scaling. The log has `Overfull \hbox (41.68044pt too wide) in paragraph at lines 106--136`. On page 2 of the PDF the figure visibly crosses the right margin, which is a formatting violation on the first figure a reviewer sees. TMLR (16.5 cm) is fine.
- Major: the title "(c) Guidance, $w\ge0$" is wider than its panel and runs into "(d) Two fields". It reads "$w \ge 0$ (d) Two fields", in both builds.
- Major: the formula line `\scriptsize` (7 pt; subscripts about 5 pt) and the in-panel labels ("width ∝ p_i^(h)", "any c ∈ ℝ", "midpoint") are below the 7 pt floor of the matplotlib figures. "any c ∈ ℝ" sits on the (d) arrow. The $a_3$ label touches the panel edge.
- Minor: the semantic glyphs. A green ✓ for "on training set" and a vermilion × for "blend" read as good/bad, which inverts the paper's message: the blend is the finding, not a failure. The same convention appears in Figs 2 and 4. The dataviz rule is that status colours (good/bad) are not used for identity.
- Minor: the words are in Latin Modern Sans and the matplotlib figures use a Helvetica clone (TeX Gyre Heros/Nimbus). That is two sans faces in one paper; see the cross-figure section.

Accuracy
- The caption matches the cited results: Thms 4.2, 5.1, 5.2 for (a)-(d) and 5.3, 5.4 for (e) in ICLR numbering; TMLR has 4.2, 5.1, 5.3 and 5.4, 5.5, checked against the text of each PDF. In (b) the line widths 1.6/0.8/0.4 pt are schematic, as the caption allows.
- (d) "any c∈ℝ" matches Thm 5.2 (any fixed affine combination of two positive-prior fields).

Fix (`hero_interventions.tex`)
- Set `\def\pw{2.55}`, `\def\gap{0.12}`, giving a width of 13.23 cm. Or wrap the figure in `\ificlr\resizebox{\textwidth}{!}{...}\fi` in `main.tex` l.163 (scale 0.94).
- Put the (e) formula on two lines (`\shortstack`), or write it as $(1+w)\bar v-w\,v^\star_{\rm unc}$ with $\bar v=\tfrac12(v_1+v_2)$ in the caption.
- Shorten (c) to "(c) Guidance" and move "$w\ge0$" into the formula line.
- Raise `formula` and the in-panel labels to `\footnotesize`.
- Move "any $c\in\mathbb R$" to (1.1,1.35), off the arrow.
- Replace the ✓/× pair with neutral "→ training atom" (black/grey) and "→ blend" (vermilion).

### Fig 2 (ICLR p6; TMLR Fig 3 p12): `fig:tie-mechanism`, `tikz/tie_mechanism.tex`

What it shows: the weighted fields at two probe points beside a tie, and their sum. The sum repels for $w<w_c$ and attracts for $w>w_c$.

Aesthetics
- **Major: legibility in ICLR.** `\resizebox{0.72\textwidth}` scales the 8 pt `\footnotesize` to about 5.8 pt, and the `\scriptsize` "subtracted" to about 5 pt. That is the smallest text in the paper, and it is in the main text.
- **Major:** the verdict "tie attracts: × blend at the midpoint" is wider than the (b) frame (2.8×1.75 = 4.9 cm) and crosses both vertical edges. It overflows in ICLR (p6, at 300 dpi) and only just touches the frame in TMLR.
- Minor: the separator rule between the summands and the "sum" row is drawn only in (a). In (b) the $\tfrac{1+w}{2}v_\pm$ arrows have the same length as in (a), although $(1+w)/2$ grows with $w$. The caption says "schematic", but a reader comparing columns will notice.
- Minor: "sum $v$" is set in vermilion text. Per the dataviz rule, text takes ink colour and the mark carries the hue.

Accuracy
- The arithmetic in each column is right: at $+p$, (a) 1.1−0.6−0.2 = +0.3 (outward) and (b) 1.1−0.6−0.8 = −0.3 (inward).
- The caption is consistent with Thm 5.3 and with $F_w'(0)=(1+w)\,{\rm sech}^2B-w$.

Fix
- Shrink the drawing rather than the font: `\def\u{1.3}` and a panel width of about 1.25\u, then drop the `\resizebox` (target ≥ 7 pt).
- Shorten the verdicts to "repels → atom" and "attracts → blend", or put them on two lines.
- Draw the separator in both panels.
- Scale the conditional arrows by $(1+w)/2$ in (b), e.g. ×1.3, and adjust the unconditional arrow so the sum stays −0.3.

### Fig 3 (ICLR p18, App. A; TMLR Fig 2 p2): `fig:unrolled`, `make_theory_hero_figure.py`

What it shows: basin maps on the triangle (one field, guidance at $2w_c$, conjunction at $2w_c$) with stacked endpoint bars.

Aesthetics and accuracy
- **Blocker: the missing panel (d).** The caption ends with "(d) Two CIFAR-10 images and their pixelwise midpoint…", but the figure has only (a)-(c). Cause: in `main()`, `xd = x0 + 3*(side+gap) + 0.04 = 5.56 in`, and the canvas is `W = FULL_W = 5.5 in`. The script saves with `fig.savefig(OUT, pad_inches=0.0)` and no `bbox_inches`, so (d) is drawn off the canvas and cut away. The three 138-px CIFAR tiles are still embedded in the PDF (`pdfimages` lists them) but are invisible. The "Composition can also reach blends" header runs to `W-0.03` and so covers only (c). This is in both builds.
- Major: panel (a) is titled "Label noise / one exact field $v_1$", but the caption says "a single conditional field favours $a_1$ ($B=2$)". In Fig 1, "Exact field" is (a) and "Label noise" is a different panel, (b). Retitle (a) "One exact field".
- Major (colour, by the validator): the 50 % tints `#80b8d8`/`#80ceb9`/`#e6bcd3`/`#eaae80` fail `validate_palette.js --pairs all`.
  - Pink↔green ΔE 4.2 under protanopia, and these two basins touch in (a) and (c).
  - Blue↔green ΔE 8.7 for normal vision, below the 15 floor.
  - The white contour lines and atom positions are the only secondary encoding.
- Minor: the caption calls `#CC79A7` "purple", but at a 50 % tint it prints pink.
- Minor: "$w_c=1.160$, Theorem 5.4(d)" is the conjunction threshold, used here for guidance, which has no threshold. Give the absolute value ($w=2.32$) to avoid implying one.
- Data check (`results/theory_basin_map_20261121/summary.json`):
  - `one_r0`: atoms 0.786/0.106/0.108. The figure shows 79 % and "11 % each" ✓.
  - `cfg_r2`: 0.996, 0.002/0.002. The figure shows 99.6 % and 0.2 % ✓.
  - `conj_r2`: 0.157/0.150/0.154, edges 0.410, centre 0.131. The figure shows 16/15/15/41/13 ✓.
  - `w_c` = 1.15959 ✓.

Fix (`make_theory_hero_figure.py`)
- Either widen to the TMLR width only, or shrink the maps so all four panels fit. With `side=1.38, gap=0.10` the maps end at 4.37 in and (d) fits at 4.45 to 5.45 in. Also keep `ts=0.42`.
- Use `savefig(..., bbox_inches=None)` and assert that every axes lies inside `[0, W]` (add `assert ax.get_position().x1 <= 1` for each axes).
- Retitle (a).
- Use darker tints (f = 0.65 to 0.70) or add a 1-character direct label in each basin ("→a₁"), so identity is not carried by colour alone.

### Fig 4 (ICLR p22, App. A; TMLR Fig 5 p14): `fig:spectral-basins`, `tikz/spectral_basins.tex`

What it shows: 3-D sketches of sink, saddle and source profiles and their basins.

- **Major: margin overflow in ICLR.** The log has `Overfull \hbox (35.51938pt too wide) in paragraph at lines 108--2002`, emitted right after `(figures/tikz/spectral_basins.tex)`, and the figure visibly crosses the right margin on p22. TMLR is fine.
- Minor: the same ✓/× semantics as Fig 1. In (c) the vermilion basin line shows only as a small stub below the plane; extend it to the full height. In (b) the white box behind $\xi_\star$ cuts into the orange surface.
- Minor: "decays" in sky blue, together with the basin-colour headers, adds two more coloured text roles.
- Accuracy: consistent with Thm 5.4(a,b) (ICLR numbering) and 5.5 (TMLR). In each panel the codimension matches the number of positive eigenvalues.
- Fix: `\ificlr\resizebox{\textwidth}{!}{\input{...}}\else\input{...}\fi` (scale 0.92), or reduce `x={(0.9cm,0cm)}` and the panel spacing. Use neutral verdict glyphs.

### Fig 5 (ICLR p24, App. A; TMLR Fig 6 p17): `fig:signed`, `make_signed_combinations_figure.py`

What it shows: (a) a scorecard of recipes with sign-pattern glyphs and Pr(midpoint); (b) a heat map of Pr(midpoint) over $(c_+,c_-)$ at $B=1$.

- Data check (`results/theory_signed_combinations_20261121/summary.json`):
  - `conjunction_equal_B1_w2wc` 0.40590, `conjunction_unequal_B2` 0.74187, `negative_prompt_milder` 0.31585. The figure shows 0.406/0.742/0.316 ✓.
  - Star at $c_\pm=(1+2w_c)/2=1.224$ and dot at 0.862 ($w_c=1/\sinh^21=0.724$) ✓.
  - Theorem labels: the ICLR copy shows 4.2/5.1/5.2/5.3/5.5 and the TMLR copy 4.2/5.1/5.3/5.4/5.6. Both match the PDF texts ✓.
- Major (robustness, not visible today): the theorem numbers are hard-coded in `REF` (l.56-60), and there are two layout copies of the figure. `check_refs()` runs only if `THEORY_AUX` is set. Make `build_all.sh` always pass the aux file for both layouts, or remove the theorem numbers from the graphic and put them in the caption, where `\ref` keeps them right.
- Minor: in (b) the 18 interior cells with $p<0.01$ are left white, so they read as holes or missing data. Use the lowest ramp step, or hatch them. The colour-bar label "Pr(midpoint)" is set in serif math while the axis labels are sans. "$w\uparrow$" floats without a leader.
- Minor: in (a) every proved zero is drawn as a black tick plus "0" plus a grey "Thm x.y" at 7 pt, which makes the column busy. A single "0 (Thm 5.1d)" in grey would be enough. Text extracted from the figure is garbled ("w 2 [¡1; 0)") because the Type 42 CM glyphs have no ToUnicode map; this is a minor accessibility point.
- Minor: the fonts differ between the two copies. The `_iclr` copy embeds Nimbus Sans TT; the TMLR copy and all other figures embed TeX Gyre Heros TT. The outlines are the same, but this shows the two copies were built on different machines; rebuild both in one run.

### Fig 6 (ICLR p25, App. A; TMLR Fig 7 p20): `fig:learned-composition`, `make_learned_composition_figure.py`

What it shows: learned versus exact midpoint fraction for four network parametrisations.

- Data check (re-run copy, stdout):
  - Mean deviations 0.2102/0.2069/0.0490/0.0032. The figure shows 0.210/0.207/0.049/0.003 ✓.
  - `cfm_v_s` at B=1, 2w_c: 0.294 ± 0.152, which equals Table 2 "velocity, oracle" ✓.
  - `cfm_x` at B=1, 2w_c: 0.083 ± 0.166, equal to Table 2 and to the "single seed" claim ✓.
- Minor: the per-seed dots ("dots show individual seeds") are drawn so light that they are invisible at print size. Raise alpha from about 0.3 to 0.55 and size to ≥ 8 px² (dataviz minimum marker).
- Minor: the ±SD bars run past 1 (in (c), B=2, $w=5w_c, 10w_c$). Use the min-max over seeds, or clip to [0,1] and say so.
- Minor: most points lie at $x<0.25$. Consider a square-root axis, or an inset, for (c)-(d).
- Minor: the in-axes legend in (a) sits under the diagonal. Move it to `loc="upper left"` in (b), where the plot is empty.
- Good: shapes give secondary encoding, the diagonal is direct-labelled, and the exact=blue / learned=vermilion roles follow figstyle.

### Fig 7 (ICLR p64; TMLR Fig 8 p68): `fig:kernel-tracking`, `make_theory_kernel_tracking_figure.py`

What it shows: (a) the ratio of generated to reference variance against bandwidth in d=2; (b) CIFAR-10 generated against reference trace on log-log axes, with fitted slopes.

- Data check: slopes printed 0.3438/0.3159/0.4267, against the legend's 0.34/0.32/0.43 and Table 11 ✓. The (a) mean at $h=0.01$ is about 1.31 with a bar from 0.93 to 1.68, against Table 10's 1.308 ± 0.376 ✓. The $n_{\rm eff}$ labels match Table 10 ✓.
- Minor: "$n_{\rm eff}=3.5$" overlaps the y-axis spine. Start the label row at x = 0.02 in axes coordinates, or put "$n_{\rm eff}$" once as a row header.
- Minor: the (a) x-axis is categorical (0.01, 0.05, 0.1, 0.5 equally spaced). Fine, but say so, or use a log axis.
- Minor: in (b) 144 hollow markers pile up in the top-right; the fit lines carry the message. Plot the conditions in light grey (`alpha=0.35`) and keep the three fits in colour. Make (b) square (`set_aspect('equal')`) so the slope-1 reference reads at 45°.

### Fig 8 (ICLR p65; TMLR Fig 9 p69): `fig:intervention-validation`, `make_intervention_validation_figure.py`

What it shows: three stress diagnostics: (a) exact fields reach atoms; (b) a source next to a tie; (c) learned against exact field averages.

- Data check, (c): per-seed values at radius 1.5 are 0.545/0.042/0.118/0.009/0.002 with mean 0.143. The plot shows "one seed" at 0.545 and the mean at 0.14 ✓.
- Minor: in (a) the four arms coincide to within line width, so the legend has nothing to tell apart. Either plot the ratio to the single-field arm, or keep one line and write "all four arms coincide" as a direct label.
- Minor: in (b) the $h=0.05$ circles and $h=0.2$ squares overlap exactly, so the squares are invisible. Offset them by ×1.15 in x, or use one marker and one label.
- Minor: in (c) the mean is pulled by one seed; add the median (0.042) or show the median as the thick line.
- Minor: (c) is a different experiment from (a)-(b). Consider moving it next to Fig 6 / Table 16.
- `direct_label(..., fontsize=6.5)` at l.84 is silently raised to 7 pt by the figstyle floor. Set it to 7 explicitly.

### Fig 9 (ICLR p67; TMLR Fig 4 p13): `fig:composition`, `make_composition_figure.py`

What it shows: (a) the pitchfork bifurcation of the profiles against $w/w_c$; (b) the rescaled midpoint probability collapsing on the near-threshold law.

- Data check (re-run copy): B=1 at $w/w_c-1=3\cdot10^{-4}$ gives $P_0=1.6\cdot10^{-4}$, and $1.6\cdot10^{-4}\times\cosh1/\sqrt{2/\pi}=3.1\cdot10^{-4}$, on the $y=x$ line ✓. The $P_0=1$ plateaus at 1.93/4.71/12.6 for B=1/2/3 sit on the dotted rules ✓. The caption's $F'_w(0)={\rm sech}^2B(1-w/w_c)$ is algebraically correct ✓.
- This is the paper's strongest quantitative figure: a theory curve and a computation on log-log axes, with a clean collapse. In the ICLR build it sits on p67.
- Minor: in (a) the "tie repels" label is crossed by the up-arrow at $w/w_c\approx0.6$. Move the label to x = 0.42.
- Minor: the B colours (blue/green/purple) are the same three hues as the atom identities $a_1,a_2,a_3$ in Fig 3, with a different meaning. Use a sequential ramp for B (ordered: light to dark blue), validated with `--ordinal`.
- Minor: the direct labels "B=3: $P_0=1$" are in series colour; per the dataviz rule they should be in ink, with a colour swatch.

### Fig 10 (ICLR p73; TMLR Fig 10 p76): `fig:cifar-composition`, `make_theory_cifar_composition_figure.py`

What it shows: (a) eight CIFAR-10 pairs with their midpoints; (b) the midpoint fraction against $w/w_c$.

- Data check (`paper_theory/figures/fig_cifar_curve.json`): the values at $10w_c$ sorted are 0.180/0.316/0.334/0.543/0.852/0.949/0.951/0.969. These match the column labels 18.0 … 96.9 % ✓. The mean at $10w_c$ is 0.637, matching the plotted mean ✓. At $2w_c$ every pair is ≥ 0.035, so "positive fraction for every pair from $2w_c$" ✓.
- Minor: the (b) x-axis is categorical with unequal steps (0, 0.5, 0.9 | 1.1, 2, 5, 10). The caption admits this, but the slopes are not readable. Use a log axis for $w/w_c-1$ on the right side, or keep it categorical and drop the connecting lines.
- Minor: the grey per-pair lines cannot be traced to the image columns. Label each line end with its column number (1-8), or colour the 8 lines with the ordinal ramp and frame the columns to match.
- Minor: the axis labels and legend are in Title Case ("Midpoint fraction", "Sampled guidance strength", "Individual pair"), while every other figure is lower-case.
- Minor: the 32-px images are resampled to 163 px, a non-integer 5.1×, and display soft. Save the tiles at an integer factor (160 px = 5×) so nearest-neighbour stays crisp.
- Minor: the figure is 4.3 in tall. (a) could drop the "At $10w_c$" row by printing the % under each midpoint tile.

---

## Cross-figure consistency and style guide

Problems seen across figures:
1. **Two sans faces.** The TikZ figures (1, 2, 4) use Latin Modern Sans (`\sffamily` with `lmodern`; `pdffonts` p2 shows `LMSans8/9/10`). The matplotlib figures (3, 5-10) use TeX Gyre Heros / Nimbus Sans (a Helvetica clone). Pick one. The cheapest route is `\renewcommand{\sfdefault}{qhv}` (TeX Gyre Heros) inside the TikZ files, which matches matplotlib. Math is CM in all figures ✓.
2. **Effective type sizes differ.** Matplotlib figures print at 7-8.5 pt; that is good, given `FULL_W=5.5` and `MIN_FONT_PT=7`. The TikZ figures print at 5-8 pt in ICLR, and Fig 2 at 0.72× is the worst. Rule: no text below 7 pt at print size; panel titles 8.5 pt bold-letter + regular.
3. **Text wider than the ICLR `\textwidth`.** Figs 1 and 4 overflow and Fig 3 clips its own panel. Draw TikZ at ≤ 13.9 cm, or `\resizebox` in ICLR only if the result stays ≥ 7 pt. Add an overfull-hbox gate on figure lines to `scripts/checks/`.
4. **Colour roles are overloaded.** figstyle declares blue = exact/reference and vermilion = generated/learned. In practice:
   - vermilion also means "blend/off-support" (Figs 1-5, 10) and "mean of pairs" (Fig 10);
   - blue also means "atom $a_1$" (Fig 3), "B=1" (Fig 9) and "field average / h=1" (Fig 8);
   - green means "atom $a_2$", "B=2", "prior average" and the "✓" status.

   Recommended roles:
   - vermilion = blend / off-support only. Learned-midpoint fractions are blends, so Fig 6 stays as is.
   - blue = exact field.
   - black/grey = atoms and baselines.
   - atom identities = a separate, validated trio drawn at stronger tints.
   - ordered parameters (B, h, w) = a sequential single-hue ramp, never categorical hues.
   - status green/red: do not use (see 5).
5. **✓ / × glyphs** (Figs 1, 2, 4) encode "on training set" as good and "blend" as bad. Replace them with neutral arrows ("→ atom", "→ blend").
6. **Panel labels.** Matplotlib uses "(a) Title" in bold letter + regular text (`lead_text`). TikZ uses "(a) Title" all bold, and in Fig 2 the title is coloured. Align TikZ to bold letter + regular text in ink.
7. **Case.** Labels are lower case everywhere except Fig 10. Use lower case.
8. **Line widths.** Data lines are 1.6 pt (rcParams), the TikZ arrows 1.1-1.6 pt, the diagonal/theory lines 1.4-1.8 pt, and the axes 0.8 pt. Standardise: data 1.5 pt, reference/theory 1.0 pt dashed black, axes 0.6-0.8 pt, schematic arrows 1.1 pt.
9. **Palette validation.** Okabe-Ito at full strength passes `validate_palette.js --mode light`: worst adjacent CVD ΔE 9.6, with a contrast WARN for orange, sky and pink, which needs labels. The 50 % tints used for basin fills fail (see Fig 3). Re-validate any tinted variant before use.
10. **Two copies of the Fig 5 file** (`_iclr` and TMLR) were built on different machines. Rebuild both in one `build_all.sh` run with `THEORY_AUX` set.

---

## Proposed new figures (ranked by value/effort)

The ICLR main text is exactly 9 pages and full: p9 ends with the Conclusion. Every addition must displace something.

1. **A data teaser on page 2: replace or merge Fig 1 with the repaired Fig 3 (basin maps plus the CIFAR-10 blend).**
   - Purpose: show, not only draw, that one field and guidance give atoms while the conjunction reaches blends, with a real image blend. Reviewers weigh page-2 evidence heavily, and today the ICLR main text has no data figure at all.
   - Section: §1.
   - Data: already computed (`results/theory_basin_map_20261121`, `results/cifar_composition_exact_20261105/figure_tiles`). Script: `make_theory_hero_figure.py` after the (d) fix.
   - Layout: 4 panels in one row at 5.5 in. Optionally add a 0.35 in strip of mini-schematic icons from Fig 1 above (a)-(c), to keep the "interventions" reading.
   - Effort: 2-4 h.
   - Fit: Fig 3 is 2.66 in high against about 1.4 in for Fig 1 (which also needs a fix), so about +0.6 in. Move Fig 1 to Appendix A (or drop it), and trim the "What this means in practice" paragraph by about 4 lines.
2. **The near-threshold law in the main text: swap the schematic Fig 2 for Fig 9, or a 2-panel version of it.**
   - Purpose: the bifurcation plot in Fig 9(a) is the quantitative version of the Fig 2 cartoon. Fig 9(b) shows exact computations collapsing on $\sqrt{2/\pi}(w/w_c-1)/\cosh B$, which is the visual of Theorem 5.3.
   - Section: §5.3.
   - Data and script: existing (`make_composition_figure.py`).
   - Effort: 1 h. Optionally reduce the height to 2.0 in.
   - Fit: about +0.5 in over Fig 2 at 0.72; this also removes Fig 2's 5-6 pt text problem. Move Fig 2 to Appendix A.3.
3. **A phase diagram over $(w, B)$ (or $(w,\ell/h)$) for the two-atom conjunction.**
   - Purpose: answer "for what practical guidance and label separations does blending happen?" in one picture.
   - Layout: a heat map of $P_0$ over $\log_{10}w \in[-3,2]$ and $B\in[0.25,4]$, with the curve $w_c=1/\sinh^2B$ and the asymptote $4e^{-2B}$ overlaid. A side strip shows the two-field guidance column as identically 0.
   - Section: §5.3 or §1 "What this means in practice".
   - Data: the 1-D stiff integration plus bisection (Algorithm 1, `scripts/theory/` composition code) on a 40×40 grid. CPU, minutes.
   - Effort: 0.5-1 day.
   - Fit: half-width (2.7 in) as a `wrapfigure` beside the §5.3 text, about 12 lines. It could share a row with proposal 2(b).
4. **A compact learned-versus-exact parity figure in §7, next to or instead of Table 2.**
   - Purpose: the main claim about learned fields (a standard CFM misses the blend; with the tie-centred input it follows exact) is clearer as two parity panels, (a) and (d) of Fig 6, than as a 5-column table.
   - Data and script: existing; the script needs a `--panels a,d --width 2.7` option.
   - Effort: 2 h.
   - Fit: replacing Table 2 with a half-width figure is about neutral in space.
5. **A CIFAR-10 trajectory filmstrip.**
   - Purpose: show $x_t$ at 6 times for the same source under (i) the single field, (ii) guidance, (iii) the conjunction, ending at $a_i$, $a_i$ and the midpoint. It makes the "blend" concrete for the image-generation audience.
   - Section: Appendix F.2 (`app:cifar-composition`).
   - Data: re-integrate one pair (158, 230) with `scripts/theory/cifar_composition_exact.py`, saving intermediate states. That needs the full CIFAR instance; it runs on CPU (N=2000, d=3072).
   - Effort: about 1 day.
   - Fit: appendix only.
6. **A visual of the sign rule (Prop. 5.5).** Fig 5(b) as a half-width main-text figure, or a 1-D diagram of the $B(p)$ axis with the "+ − +" pattern.
   - Purpose: Prop. 5.5 is a headline contribution (#2) and has no main-text visual in ICLR.
   - Effort: 1-2 h (re-crop the existing script).
   - Fit: displaces about 10 lines in §5.5. Lower priority than 1-4.
7. **A numerical check of the spectral classification (Table 7 as a figure).** A scatter of predicted class (sink/saddle/source, from the eigenvalues of Γ) against measured basin fraction, by configuration.
   - Effort: half a day.
   - Fit: appendix. Low value over the table.

Recommended ICLR main-text set (it still fits in 9 pages once Fig 1 and Fig 2 move to the appendix and about 8 lines are trimmed): (1) the repaired basin maps with CIFAR on p2; (2) Fig 9 in §5.3; optionally (4) as a half-width figure replacing Table 2.
