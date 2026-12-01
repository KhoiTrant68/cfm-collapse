# Paper B robustness re-analyses (review items R8, R10, R13), 2026-11-30

Script: `scripts/mechanism/paperB_robustness_20261130.py` (run `PYTHONPATH=. python scripts/mechanism/paperB_robustness_20261130.py`
from the repo root; about one minute). Outputs: `summary.json` (every number, interval and source) and `tables.tex`
(four booktabs tables: `tab:robust-choice`, `tab:robust-landing`, `tab:robust-ratio`, `tab:time-axes`; they use
`\resizebox`, `\citet` and `\ref{tab:window-main}`, `\ref{sec:related}` from main.tex). main.tex was not edited.
The tables were checked for balanced braces, even `$` and column counts, but not compiled (no LaTeX on this machine).

## Reproduction check (threshold 1/3)

All definitions are imported from `scripts/mechanism/paperB_swap.py` (`wilson`, `crossing`, `effective_levels`, `boot_levels`,
`RATIO`, `SEED`, `B_BOOT`), and the bootstrap indices are drawn from `default_rng(SEED)` in the same order as
`paperB_swap.main()`.

- 88 numbers parsed from `paper_mechanism/main.tex`: every =L and exact->net "off" entry of Table 1 (`tab:swap`;
  3 models x 8 levels x 2), the exact->net off-atom (%) columns of Table 2 (`tab:window-main`), its "half land from s"
  values and intervals (0.51 [0.47, 0.54], 1.33 [1.29, 1.37], "every s"), the "90% land / chosen" row
  (0.21/0.95, 0.56/0.82), and the Sec. 5.3 / App. D numbers 0.95 [0.74, 1.05], 0.76 (geometric mean),
  0.82 [0.65, 1.02]. **No mismatch.**
- 72 clock entries (value, lower, upper; s_sel, s_land, s_land90, s_land10; nominal and effective axes; 3 models)
  compared with `results/paperB_20261121/swap/swap_clocks.json`: **identical to machine precision.**
- Not checked: Table 7 (`tab:window`, window swaps), whose per-sample data is not among the three inputs; the
  review's R10 also asks for it.

## Main conclusions (5 lines)

1. The 88% figure is the 1000-image model at nominal s = 1: 0.880 [Wilson 0.849, 0.906]; public 0.896 [0.866, 0.920]; 500-image 0.996.
2. With each switch at the geometric mean of its schedule levels, =L at sigma = 1 is 0.830 [0.804, 0.855] (public) and 0.831 [0.801, 0.858] (1000-image), so "at least 88% by sigma ~ 1" does not hold on that axis; =L reaches 0.9 at s_bar = 0.76 and 0.66.
3. On samples whose own endpoint is not near-tied (d1/d2 < 0.9: 23, 133, 488 samples), =L at sigma = 1 is >= 0.97 on both axes, and these samples are chosen earlier (90% by s = 2.44 public, 1.77 1000-image). The near-tie concern does not drive the figure down; it is the near-tied samples that are chosen late.
4. The landing level moves a lot with the criterion (public half-landing s = 0.166 / 0.506 / 1.132 / 0.148 for d1/d2 < 0.2 / 1/3 / 0.5 / d1 < 3.40; 1000-image 0.342 / 1.331 / 2.184 / 0.154), but under every criterion half-landing comes after half-choice (2.48, 4.74), and the 500-image model lands from every level.
5. On t = 1/(1+sigma), the prior switch times (t = 0.15 to 0.3, sigma 2.3 to 5.7) are where the public model lands 0% (<= 1.2% even at d1/d2 < 0.5); the 1000-image model lands 10% at tau = 0.3, 47% under d1/d2 < 0.5. Our half-landing is at t = 0.66 (public), 0.47 under the looser criterion.

### Does the 88% headline survive?

| variant | min over models of =L at sigma ~ 1 | survives "at least 88%"? |
|---|---|---|
| nominal level (paper) | 0.880 (1000-image), Wilson [0.849, 0.906] | yes as a point estimate, not as a lower bound |
| geometric-mean level | 0.830 (public) [0.804, 0.855]; 0.831 (1000-image) | **no** (about 83%) |
| last level at which the network ran (extra, json only) | 0.889 (1000-image) [0.862, 0.915] | yes as a point estimate |
| margin-filtered d1/d2 < 0.9, nominal | 0.992 (1000-image), public 1.000 on 23 samples [Wilson 0.857, 1] | yes |
| margin-filtered, geometric mean | 0.970 (1000-image) [0.951, 0.985] | yes |
| top-2 / non-pixel distance | not computable from the stored outputs | n/a |

## Other findings worth a line

- Under d1/d2 < 0.5 the 1000-image model lands 90% from s = 1.115, before it has chosen 90% of its images (0.816);
  the half/half ordering still holds (2.18 vs 4.74). Under the absolute cutoff both non-memorising models land at
  almost the same level (half at 0.148 and 0.154), i.e. the landing distance scales with s, not with the model.
- d1/d2 of exact->net endpoints has no gap near 1/3: the public median passes 0.331 at s = 0.5, which is why the
  1/3 clock sits exactly where half the mass is. Net->exact d1/d2 <= 6.3e-7 everywhere (by construction).
- Under d1 < 3.40 the 500-image model's own off share rises from 0.038 to 0.050.

## Assumptions and choices

- "=L", "=E", off-atom (d1/d2 >= threshold), clock crossing (first crossing as s decreases, linear in log s),
  censoring (+inf / 0), Wilson and percentile-bootstrap intervals: exactly as in `paperB_swap.py`, imported.
- Nominal convention: switch at sigma = s (paper). Geometric-mean convention: `effective_levels` s_eff =
  sqrt(last level > s x first level <= s), the paper's "effective" axis (App. D: 2.8 and 0.76). A third axis,
  the last level at which the network ran, is in summary.json only.
- "=L at sigma ~ 1" (headline) is read as =L at sigma = 1 on each axis, interpolated linearly in log s; on the
  nominal axis sigma = 1 is a swap level, so it is the Table 1 value with its Wilson interval; on other axes the
  interval is the paired bootstrap of the interpolated value (same resamples).
- Margin filter: learned endpoint d1/d2 < 0.9 (as specified). The filtered subsets are resampled within the
  subset with seed SEED + 1130 (not paired with the full-sample bootstrap). Public keeps only 23 samples, so its
  filtered intervals are wide.
- Absolute cutoff: d1 < 3.396 = 2 x median d1 (1.698) of the 500-image model's own on-atom (d1/d2 < 1/3)
  endpoints, i.e. "within twice the distance at which the memorising network itself copies"; pixels in [-1, 1],
  d = 3072, so RMS 0.061 per coordinate (about 7.8 of 255 grey levels). The suggested "median d1 of exact-field
  endpoints times a factor" is degenerate: exact endpoints have d1 < 1e-5. The cutoff is common to all models.
- Landing clocks reported: half (s_land, off-share crossing 0.5) and 90% (s_land90); s_land10 is in the json.
  Clocks under all four criteria use the same bootstrap resamples (paired), equal to those of paperB_swap.
- R13 time axis: t = 1/(1+sigma), sigma = (1-t)/t, the mapping the paper itself uses (Sec. 5.3 "t = 1/(1+s)";
  Sec. 2 places Bertrand's tau = 0.3 and Liu's t = 0.2 on it, both with t = 0 at the prior). One t column therefore
  serves both works. Switch times taken from the paper's Sec. 2 text, not from the original papers: Bertrand
  tau >= 0.3 (no longer generalises), Bertrand t ~ 0.15 (network fails to fit; not a switch time, listed as the
  paper attributes it), Liu t = 0.2 (switch after it resembles training samples). Liu et al. work in a latent space
  with a different data scale, and both use other resemblance criteria, so equal t is not equal SNR or equal
  criterion; no SNR rescaling was attempted. Landing at those t is interpolated in log s; t = 0.15 (sigma = 5.67)
  lies outside the swept range s <= 5.
- Not done: top-2 =L and non-pixel (feature-space) =L, which need the stored second-nearest index or the endpoint
  images (the npz holds only d1, d2, nn, dist_to_learned); Table 7 window swaps; between-run variance (one latent
  seed, one training run per model).
