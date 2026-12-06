"""Draw the CIFAR-10 pair endpoints and observed midpoint fractions for the eight selected pairs.

Run python scripts/figures/make_theory_cifar_composition_figure.py from the repository or
supplement root. The small image archive contains the native 32-by-32 RGB training
images for all eight measured pairs. Use scripts/figures/make_cifar_composition_figure.py
with the full CIFAR instance to regenerate it.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from matplotlib.patches import FancyArrowPatch

from figstyle_paperA import (COLORS, FULL_W, GREY, INK, LW, assert_inside_canvas, lead_text, panel_title,
                             style, use_paper_style)

RESULTS = Path("results/cifar_composition_replay")
IMAGES = RESULTS / "selected_images.npz"
OUT = Path("paper_theory/figures/fig_cifar_composition.pdf")


def spread(values, gap, lo, hi):
    """Label heights near ``values``, at least ``gap`` apart, inside [lo, hi] (order kept)."""
    order = np.argsort(values)
    y = np.asarray(values, float)[order].copy()
    for _ in range(200):
        moved = False
        for k in range(1, len(y)):
            d = y[k] - y[k - 1]
            if d < gap - 1e-9:
                push = (gap - d) / 2
                y[k - 1] -= push
                y[k] += push
                moved = True
        y = np.clip(y, lo, hi)
        if not moved:
            break
    out = np.empty_like(y)
    out[order] = y
    return out


def main() -> None:
    use_paper_style()
    curves = json.loads((RESULTS / "summary.json").read_text())["selected"]
    pairs = sorted(curves, key=lambda pair: curves[pair]["10.0"])
    # Fixed canvas (5.5 in wide, no tight bbox); everything is placed in inches.
    W, H = FULL_W, 4.38
    fig = plt.figure(figsize=(W, H))
    fs_title = plt.rcParams["axes.titlesize"]
    lead_text(fig, 0.06 / W, 1 - 0.05 / H, "a", "Training pairs and their pixelwise midpoints",
              fontsize=fs_title, va="top")
    grid = fig.add_gridspec(3, len(pairs), left=0.85 / W, right=1 - 0.06 / W, top=1 - 0.42 / H,
                            bottom=2.27 / H, hspace=0.055, wspace=0.055)
    with np.load(IMAGES) as archive:
        for col, pair in enumerate(pairs):
            first, second = [archive[i].astype(float) / 255 for i in pair.split("/")]
            midpoint = (first + second) / 2
            for row, im in enumerate((first, midpoint, second)):
                ax = fig.add_subplot(grid[row, col])
                ax.imshow(im, interpolation="none")      # native 32 x 32 pixels, no resampling
                ax.set_xticks([])
                ax.set_yticks([])
                for spine in ax.spines.values():
                    spine.set_visible(row == 1)
                    spine.set_color(COLORS["generated"])
                    spine.set_linewidth(1.0)
                if col == 0:
                    label = (r"image $a_i$", r"midpoint $z$", r"image $a_j$")[row]
                    ax.text(-0.18, 0.5, label, transform=ax.transAxes, ha="right", va="center")
                if row == 2:
                    ax.text(0.5, -0.12, f"{curves[pair]['10.0']:.1%}", transform=ax.transAxes,
                            ha="center", va="top", fontsize=7)
                    if col == 0:
                        ax.text(-0.18, -0.12, r"at $10w_c$", transform=ax.transAxes,
                                ha="right", va="top", fontsize=7)
                if row == 0:                             # column number, repeated at the line ends of (b)
                    ax.text(0.5, 1.06, f"{col + 1}", transform=ax.transAxes, ha="center", va="bottom",
                            fontsize=7, color=INK)

    ax = fig.add_axes((0.62 / W, 0.40 / H, (W - 0.62 - 0.42) / W, 1.40 / H))
    ratios = sorted(curves[pairs[0]], key=float)
    xs = np.arange(len(ratios))
    values = np.array([[curves[pair][r] for r in ratios] for pair in pairs])
    mean = values.mean(axis=0)
    # Separate measured strengths on each side. No interpolation across the unsampled threshold.
    split = next(i for i, r in enumerate(ratios) if float(r) > 1)
    for segment in (slice(None, split), slice(split, None)):
        for row in values:
            ax.plot(xs[segment], row[segment], color="#8a8a8a", lw=0.8, marker="o", ms=3.0, mew=0)
        ax.plot(xs[segment], mean[segment], color=COLORS["generated"], lw=LW["data"], marker="o",
                ms=4.0, zorder=3)
    ax.axvline(split - 0.5, color="#444444", ls="--", lw=0.8)
    ax.text(split - 0.43, 1.0, r"$w=w_c$", ha="left", va="top", fontsize=7)
    ax.set_xticks(xs, [f"{float(r):g}" for r in ratios])
    ax.set_xlim(-0.16, len(xs) - 0.84)
    ylo, yhi = -0.045, 1.035
    ax.set_ylim(ylo, yhi)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
    # Every line is named at its right end, in a column outside the axes: grey lines by their column
    # number in (a), the thick line "mean"; labels are spread to one line height, thin leaders.
    ends = list(values[:, -1]) + [mean[-1]]
    names = [f"{j + 1}" for j in range(len(values))] + ["mean"]
    pt_per_unit = 1.40 * 72 / (yhi - ylo)
    yl = spread(ends, 8.6 / pt_per_unit, ylo, yhi + 0.06)
    x_end, x_lab = xs[-1], xs[-1] + 0.42
    for yv, ylab, name in zip(ends, yl, names):
        is_mean = name == "mean"
        ax.text(x_lab, ylab, name, fontsize=7, color=INK if is_mean else GREY, ha="left",
                va="center", clip_on=False)
        ax.add_patch(FancyArrowPatch((x_end, yv), (x_lab - 0.05, ylab), arrowstyle="-", lw=0.4,
                                     color="#aaaaaa", shrinkA=2.5, shrinkB=0, clip_on=False))
    ax.set_xlabel(r"sampled guidance strength $w/w_c$ (categorical axis)")
    ax.set_ylabel("midpoint fraction")
    panel_title(ax, "b", "Fraction of 512 shared sources reaching the midpoint", fontsize=fs_title)
    style(ax)
    assert_inside_canvas(fig)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, pad_inches=0.0)
    plt.close(fig)
    (OUT.parent / "fig_cifar_curve.json").write_text(json.dumps(curves, indent=2) + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
