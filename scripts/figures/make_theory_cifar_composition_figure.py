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

from figstyle_paperA import COLORS, FULL_W, INK, lead_text, panel_title, style, use_paper_style

RESULTS = Path("results/cifar_composition_replay")
IMAGES = RESULTS / "selected_images.npz"
OUT = Path("paper_theory/figures/fig_cifar_composition.pdf")


def main() -> None:
    use_paper_style()
    curves = json.loads((RESULTS / "summary.json").read_text())["selected"]
    pairs = sorted(curves, key=lambda pair: curves[pair]["10.0"])
    fig = plt.figure(figsize=(FULL_W, 4.5))
    # Round-2 restyle: panel heads at the shared title size (axes.titlesize, 8.5 pt), per-column numbers at the
    # tick-label size (7 pt), one frame width (1.0) as in the other image grids, the mean line and markers at
    # the rcParams defaults (1.6, 3.5), the legend at the rcParams legend size.
    fs_title = plt.rcParams["axes.titlesize"]
    lead_text(fig, 0.015, 0.973, "a", "Training pairs and their pixelwise midpoints",
              fontsize=fs_title, va="top")
    grid = fig.add_gridspec(3, len(pairs), left=0.155, right=0.985, top=0.905, bottom=0.515,
                            hspace=0.055, wspace=0.055)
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
                    ax.text(0.5, -0.16, f"{curves[pair]['10.0']:.1%}", transform=ax.transAxes,
                            ha="center", va="top", fontsize=7)
                    if col == 0:
                        ax.text(-0.18, -0.16, r"at $10w_c$", transform=ax.transAxes,
                                ha="right", va="top", fontsize=7)
                if row == 0:                             # column number, repeated at the line ends of (b)
                    ax.text(0.5, 1.06, f"{col + 1}", transform=ax.transAxes, ha="center", va="bottom",
                            fontsize=7, color=INK)

    ax = fig.add_axes([0.112, 0.105, 0.855, 0.30])
    ratios = sorted(curves[pairs[0]], key=float)
    xs = np.arange(len(ratios))
    values = np.array([[curves[pair][r] for r in ratios] for pair in pairs])
    # Separate measured strengths on each side. No interpolation across the unsampled threshold.
    split = next(i for i, r in enumerate(ratios) if float(r) > 1)
    for segment in (slice(None, split), slice(split, None)):
        for j, row in enumerate(values):
            ax.plot(xs[segment], row[segment], color="#888888", lw=0.85, marker=".", ms=3.4,
                    label="individual pair (column number)" if segment.start is None and j == 0 else None)
        ax.plot(xs[segment], values.mean(axis=0)[segment], color=COLORS["generated"], lw=1.6,
                marker="o", ms=3.5, zorder=3, label="mean of eight pairs" if segment.start is None else None)
    ax.axvline(split - 0.5, color="#444444", ls="--", lw=0.8)
    ax.text(split - 0.43, 0.94, r"$w=w_c$", ha="left", va="top", fontsize=7)
    ax.set_xticks(xs, [f"{float(r):g}" for r in ratios])
    ax.set_xlim(-0.16, len(xs) - 0.5)
    ax.set_ylim(-0.045, 1.035)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
    # each grey line is labelled at its right end with its column number in (a)
    ends = sorted(((row[-1], j + 1) for j, row in enumerate(values)), reverse=True)
    placed: list[float] = []
    for yv, num in ends:
        yl = yv if not placed or placed[-1] - yv >= 0.075 else placed[-1] - 0.075
        placed.append(yl)
        ax.annotate(f"{num}", (xs[-1], yv), xytext=(xs[-1] + 0.22, yl), textcoords="data",
                    fontsize=7, color="#555555", ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.4, color="#aaaaaa", shrinkA=0, shrinkB=1))
    ax.set_xlabel(r"sampled guidance strength $w/w_c$ (categorical axis)")
    ax.set_ylabel("midpoint fraction")
    ax.legend(loc="upper left")
    panel_title(ax, "b", "Fraction of 512 shared sources reaching the midpoint", fontsize=fs_title)
    style(ax)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, bbox_inches="tight", pad_inches=0.025)
    plt.close(fig)
    (OUT.parent / "fig_cifar_curve.json").write_text(json.dumps(curves, indent=2) + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
