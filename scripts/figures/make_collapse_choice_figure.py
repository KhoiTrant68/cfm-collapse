"""Figure fig:posterior of paper B (appendix): =L and landing against the concentration of the exact posterior.

    PYTHONPATH=. python scripts/figures/make_collapse_choice_figure.py

One panel per EDM model on CIFAR-10 (public, 1000 images, 500 images), on a common noise axis
(sampling runs left to right); readouts against the training images only:

  * blue: the exact posterior over the training images of a class, q_j ~ exp(-|x - a_j|^2 / 2 sigma^2),
    at x = y + sigma*eps with y a CIFAR-10 test image (dark blue: share of points whose largest weight is
    at least 1/2; sky blue: at least 0.9) and, dotted, at x = a_i + sigma*eps with a_i a training image
    (share whose weight on a_i is at least 1/2). From results/paperB_20261121/collapse_sigma
    (scripts/mechanism/paperB_collapse_sigma.py), for the training set of that model (all 5000 per class for
    the public model, the reference density of Table tab:swap and of the appendix paragraph on the posterior).
  * black circles: =L, the share of net->exact endpoints (network above s, exact field at and below s) that are
    the training image nearest to the network's own sample; Wilson 95% intervals; 500 latents per model.
  * black squares: landing, the share of exact->net endpoints (exact field above s, network at and below s)
    that end on a training image (d1/d2 < 1/3).
Swap readouts from the per-sample files of results/paperB_20261201 (latent seed 0): e2_public_seed0 (all 5000
training images per class, = Table tab:swap), e2_sub1000_seed0 (= Table tab:swap), e2_sub500s0_seed0 (= Table
tab:seen-unseen, seen arm); asserts check the plotted values against those tables. Drawn at the nominal swap
level s; the exact field takes over at the first schedule level at or below s.

Writes paper_mechanism/figures/fig_posterior_choice.{pdf,json} (Figure fig:posterior of paper B). (Until
2026-12-03 it also wrote results/paperB_20261121/collapse_sigma/fig_collapse_vs_choice.*, the older version drawn
from results/paperB_20261121/swap/swap_clocks.json; those files are left as they were.)
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from scripts.figures.figstyle import COLORS, FULL_W, OI, panel_title
from scripts.figures.figstyle_paperB import assert_close, legend_strip, save_fixed, use_paperB_style

R = Path("results/paperB_20261121")
PAPER_OUT = Path("paper_mechanism/figures/fig_posterior_choice.pdf")   # the copy used by paper B (fig:posterior)
LW, MS = 1.2, 3.0                                                      # one line width, one marker size
SW = Path("results/paperB_20261201")
MODELS = (("public", "full50k", "public model", "e2_public_seed0"),
          ("sub1000", "sub1000_s0", "1000 images", "e2_sub1000_seed0"),
          ("sub500", "sub500_s0", "500 images", "e2_sub500s0_seed0"))
EXACT, EXACT2, READ = COLORS["exact"], OI["sky"], OI["black"]
# Tables as printed: tab:swap (=L, off-atom of exact->net) for the public and 1000-image models; tab:seen-unseen
# (seen arm, =L at s=5 and 1) for the first 500-image model.
TAB = {"public": {"eqL": [0.306, 0.560, 0.896, 0.956, 0.986, 0.996, 0.998, 1.000],
                  "off": [1.000, 1.000, 0.956, 0.492, 0.070, 0.002, 0.000, 0.000]},
       "sub1000": {"eqL": [0.492, 0.632, 0.880, 0.948, 0.982, 1.000, 1.000, 1.000],
                   "off": [0.974, 0.882, 0.232, 0.074, 0.010, 0.000, 0.000, 0.000]},
       "sub500": {"eqL5_1": [0.926, 0.996]}}
RATIO = 1.0 / 3.0


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h


def readouts(run):
    z = np.load(SW / run / "swap_per_sample.npz")
    s = np.asarray(z["swap_sigmas"], float)
    n = len(z["label"])
    eq = [wilson(int(np.sum(z[f"net2exact@{v:g}:nn"] == z["learned:nn"])), n) for v in s]
    on = [wilson(int(np.sum(z[f"exact2net@{v:g}:d1"] / z[f"exact2net@{v:g}:d2"] < RATIO)), n) for v in s]
    return s, np.array(eq), np.array(on)


def crossing(x, y, level=0.5):
    """First sigma (running from high to low) at which y reaches level, interpolated in log sigma."""
    for i in range(1, len(x)):
        if y[i - 1] < level <= y[i]:
            f = (level - y[i - 1]) / (y[i] - y[i - 1])
            return float(np.exp(np.log(x[i - 1]) + f * (np.log(x[i]) - np.log(x[i - 1]))))
    return None


def main():
    # Layout (figure audit 2026-12-06): each model is a column of two axes on one noise axis. The thin
    # top row is the context, how concentrated the exact posterior is; the bottom row holds the two swap
    # readouts, named on the data. A blue guide marks where half of the noised test points have a
    # largest weight >= 1/2, through both rows, so the reader sees =L rise there and landing come later.
    # (The earlier single panel carried five line styles and a two-row key above the panels.)
    use_paperB_style()
    from matplotlib.patches import FancyArrowPatch
    col = json.loads((R / "collapse_sigma" / "summary.json").read_text(encoding="utf-8"))
    W, H = FULL_W, 2.34                                   # fixed canvas (printed height was 2.36 in)
    fig = plt.figure(figsize=(W, H))
    xl, gap, yb = 0.46, 0.13, 0.36
    pw = (W - 0.12 - xl - 2 * gap) / 3
    top = H - 0.42                                        # one key row, then the panel titles
    h_post, vgap = 0.36, 0.07
    h_read = top - yb - h_post - vgap
    tops, bots = [], []
    for j in range(3):
        x0 = (xl + j * (pw + gap)) / W
        tops.append(fig.add_axes([x0, (yb + h_read + vgap) / H, pw / W, h_post / H]))
        bots.append(fig.add_axes([x0, yb / H, pw / W, h_read / H]))
    for a in tops[1:] + bots[1:]:
        a.tick_params(labelleft=False)
    record = {}
    for axp, ax, (mkey, ckey, title, run), letter in zip(tops, bots, MODELS, "abc"):
        sub = col["subsets"][ckey]
        sg = np.array([r["sigma"] for r in sub["fresh"]])
        f05 = np.array([r["frac_maxw_ge_0.5"] for r in sub["fresh"]])
        f09 = np.array([r["frac_maxw_ge_0.9"] for r in sub["fresh"]])
        own = np.array([r["frac_own_ge_0.5"] for r in sub["train"]])
        axp.fill_between(sg, f09, f05, color=EXACT, alpha=0.15, lw=0)
        axp.plot(sg, f05, color=EXACT, lw=LW)
        axp.plot(sg, f09, color=EXACT2, lw=LW)
        axp.plot(sg, own, color=EXACT, lw=0.9, ls=":")
        s_half = crossing(sg, f05)
        for a in (axp, ax):
            a.axvline(s_half, color=EXACT, lw=0.6, ls=(0, (3, 2)), zorder=1)

        s, E, O = readouts(run)
        eqL, lo, hi = E[:, 0], E[:, 1], E[:, 2]
        on, on_lo, on_hi = O[:, 0], O[:, 1], O[:, 2]
        if mkey in ("public", "sub1000"):
            assert_close(f"fig:posterior {mkey} =L vs tab:swap", eqL, TAB[mkey]["eqL"])
            assert_close(f"fig:posterior {mkey} landing vs tab:swap", on, 1 - np.array(TAB[mkey]["off"]))
        else:
            assert_close("fig:posterior sub500 =L vs tab:seen-unseen", [eqL[0], eqL[2]], TAB[mkey]["eqL5_1"])
        err = lambda p, a, b: [np.clip(p - a, 0, None), np.clip(b - p, 0, None)]   # Wilson at p=0 gives a ~1e-19 lower end
        ax.errorbar(s, eqL, yerr=err(eqL, lo, hi), color=READ, marker="o", ms=MS, lw=LW,
                    capsize=1.2, elinewidth=0.7, zorder=4)
        ax.errorbar(s, on, yerr=err(on, on_lo, on_hi), color=READ, marker="s", ms=MS, lw=LW, mfc="white",
                    capsize=1.2, elinewidth=0.7, zorder=3)

        for a in (axp, ax):
            a.set_xscale("log"); a.minorticks_off(); a.set_xlim(30, 0.01)
            a.set_xticks([10, 1, 0.1, 0.01])
        axp.set_xticklabels([]); axp.set_ylim(-0.06, 1.1); axp.set_yticks([0, 1])
        ax.set_xticklabels(["10", "1", "0.1", "0.01"])
        ax.set_ylim(-0.03, 1.05); ax.set_yticks([0, 0.5, 1])
        ax.set_xlabel(r"noise level $\sigma$ (swap level $s$)")
        panel_title(axp, letter, title)
        record[mkey] = {"collapse_subset": ckey,
                        "sigma_c": {k: sub[k] for k in sub if k.startswith("sigma_")},
                        "sigma_half_maxw05": s_half,
                        "swap_run": run, "s": s.tolist(), "eqL": eqL.tolist(), "landing_on": on.tolist()}
        if mkey == "public":
            # the readouts named on the data, in empty space; leaders are patches, apart from the text
            ax.text(14, 0.62, "$=$L", fontsize=7, ha="center", va="bottom")
            ax.add_patch(FancyArrowPatch((14, 0.6), (5.6, 0.33), arrowstyle="-", lw=0.5, color=READ,
                                         shrinkA=0, shrinkB=2))
            ax.text(0.2, 0.36, "landing", fontsize=7, ha="left", va="center")
            ax.add_patch(FancyArrowPatch((0.21, 0.40), (0.45, 0.49), arrowstyle="-", lw=0.5, color=READ,
                                         shrinkA=0, shrinkB=2))
    bots[0].set_ylabel("swap readout")
    tops[0].set_ylabel("posterior", labelpad=6)
    # one key row for the posterior's lines; the readouts are named in (a), the dashed guide in the caption
    post = [("exact posterior, largest weight $\\geq 1/2$", dict(color=EXACT)),
            ("$\\geq 0.9$", dict(color=EXACT2)),
            ("own weight at a training image $\\geq 1/2$", dict(color=EXACT, ls=":"))]
    legend_strip(fig, [Line2D([], [], **({"lw": LW} | kw)) for _, kw in post], [t for t, _ in post],
                 y_top=H - 0.02, handlelength=1.8, columnspacing=1.0)
    save_fixed(fig, PAPER_OUT)
    PAPER_OUT.with_suffix(".json").write_text(json.dumps(record, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
