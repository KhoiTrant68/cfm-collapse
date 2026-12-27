"""Draw which learned guided label averages reproduce the exact probability of the midpoint.

Figure fig:learned-composition of paper_theory.

    PYTHONPATH=. python scripts/figures/make_learned_composition_figure.py

Parity plots, one per network parametrisation (the 2 x 2 design of Appendix app:learned-composition:
output = velocity or data, input = plain (x, t, y) or with the rescaled coordinate asinh(tx/(1-t)^2)):

  (a) cfm_v    velocity output, plain input (standard CFM)       results/learned_composition_20261021,
  (b) cfm_x    data output, plain input                          results/composition_ablation_20261105,
  (c) cfm_v_s  velocity output, rescaled input                   results/composition_ablation_20261105,
  (d) cfm_x_s  data output, rescaled input                       results/learned_composition_20261021,

with the triangle runs under the *_2d_* directories. Each point is one configuration (two atoms of
Theorem thm:composition with B = 1 or B = 2, or the triangle of Section sec:intervention-tests with
kappa = 2) at one guidance strength w/w_c: horizontally the exact probability that the composite ends at
the midpoint (the centre of the triangle) under N(0, I), E4 of results/learned_composition_20261021/
exact/summary.json and the centre fraction of results/learned_composition_2d_20261021/exact/
exact.json; vertically the learned occupancy, the fraction of the 2048 shared sources within
delta = 0.05 of the midpoint at 1 - t = 1e-5 (arm L3 of the per-seed summary.json files), as the
mean (marker) and population standard deviation (bar) over the five seeds, with each seed as a dot.
The diagonal is learned = exact. At the six strengths of Table tab:learned-composition (w/w_c = 0, 1,
1.1, 2, 5, 10) the values are its entries; the two-atom runs add 0.5, 0.8, 0.9, 1.2, 1.5 and the
triangle 0.5, 0.9, from the same files. Everything drawn is printed, with the mean absolute deviation
from the diagonal of each panel (the grey number in it).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from figstyle_paperA import COLORS, FULL_W, INK, LW, assert_inside_canvas, panel_title, use_paper_style

LC1, LC2 = Path("results/learned_composition_20261021"), Path("results/learned_composition_2d_20261021")
AB1, AB2 = Path("results/composition_ablation_20261105"), Path("results/composition_ablation_2d_20261105")
SEEDS = range(5)
EPS, DELTA = 1e-5, 0.05
OUT = Path("paper_theory/figures/fig_learned_composition.pdf")
WIDTH = FULL_W                                          # printed at the full text width
GREY = "#555555"
LEARNED = COLORS["learned"]
EXACT = COLORS["exact"]
# (a) is the standard CFM network; the header over (a, b) says so ("plain input"), since at the 5.5 in
# width a second label above (a) would run into its title.
PANELS = (("cfm_v", "Velocity", ""), ("cfm_x", "Data prediction", ""),
          ("cfm_v_s", "Velocity", ""), ("cfm_x_s", "Data prediction", ""))
CONFIGS = (("B1", "two atoms, $B=1$", "o", 4.0), ("B2", "two atoms, $B=2$", "s", 3.6),
           ("tri", r"triangle, $\kappa=2$", "^", 4.4))


def root_of(variant: str, cfg: str) -> Path:
    base = (AB2 if variant in ("cfm_v_s", "cfm_x") else LC2) if cfg == "tri" else \
        (AB1 if variant in ("cfm_v_s", "cfm_x") else LC1)
    return base


def learned(variant: str, cfg: str) -> dict[float, list[float]]:
    """w/w_c -> per-seed L3 midpoint occupancy at eps = 1e-5, delta = 0.05."""
    B = {"B1": 1.0, "B2": 2.0, "tri": None}[cfg]
    per: dict[float, list[float]] = {}
    for seed in SEEDS:
        s = json.loads((root_of(variant, cfg) / f"{variant}_seed{seed}" / "summary.json")
                       .read_text(encoding="utf-8"))
        for arm in s["arms"]:
            if arm["arm"] != "L3" or (B is not None and arm["B"] != B):
                continue
            row = next(e for e in arm["by_eps"] if abs(e["eps"] - EPS) < 1e-12)
            per.setdefault(arm["r"], []).append(row[f"occ_{DELTA:g}"])
    for r, v in per.items():
        assert len(v) == len(SEEDS), (variant, cfg, r, len(v))
    return per


def exact(cfg: str) -> dict[float, float]:
    if cfg == "tri":
        rows = json.loads((LC2 / "exact" / "exact.json").read_text(encoding="utf-8"))["rows"]
        return {r["r"]: r["midpoint_fraction"] for r in rows}
    B = {"B1": 1.0, "B2": 2.0}[cfg]
    rows = json.loads((LC1 / "exact" / "summary.json").read_text(encoding="utf-8"))["rows"]
    return {r["r"]: r["basin_probability"] for r in rows if r["arm"] == "E4" and r["B"] == B}


def main() -> None:
    use_paper_style()
    W, H = WIDTH, 2.05
    fig = plt.figure(figsize=(W, H))
    left, gap, side, bottom = 0.44, 0.14, 1.10, 0.53    # four squares across 5.5 in; key and x label below
    axes = []
    ex = {c: exact(c) for c, *_ in CONFIGS}
    for k, (variant, name, sub) in enumerate(PANELS):
        ax = fig.add_axes(((left + k * (side + gap)) / W, bottom / H, side / W, side / H))
        ax.plot([0, 1], [0, 1], color=EXACT, lw=LW["theory"], zorder=1)
        dev = []
        for cfg, lab, mk, ms in CONFIGS:
            L = learned(variant, cfg)
            for r in sorted(L):
                if r not in ex[cfg]:
                    continue
                x, v = ex[cfg][r], np.asarray(L[r])
                # seeds: visible at print size (alpha 0.55, about 3 pt); the mean +- SD bar is clipped
                # to [0, 1], the range of a fraction (the caption says so)
                ax.plot([x] * len(v), v, ls="none", marker=mk, ms=max(3.0, ms * 0.75), color=LEARNED,
                        alpha=0.55, mew=0, zorder=2)
                m, sd = v.mean(), v.std()
                lo, hi = max(m - sd, 0.0), min(m + sd, 1.0)
                ax.errorbar([x], [m], yerr=[[m - lo], [hi - m]], fmt=mk, ms=ms, color=LEARNED,
                            mfc="white", mew=0.9, elinewidth=0.8, capsize=1.6, zorder=3)
                dev.append(abs(v.mean() - x))
            print(variant, cfg, {r: (round(ex[cfg][r], 3), round(float(np.mean(L[r])), 3),
                                     round(float(np.std(L[r])), 3)) for r in sorted(L) if r in ex[cfg]})
        mad = float(np.mean(dev))
        print(f"  {variant}: mean |learned - exact| over {len(dev)} points = {mad:.4f}")
        # the caption defines the number (mean |learned - exact|); the short form stays clear of the diagonal
        ax.text(0.04, 0.96, f"mean deviation\n{mad:.3f}",
                transform=ax.transAxes, ha="left", va="top", fontsize=7, color=GREY, linespacing=1.25)
        ax.set_xlim(-0.04, 1.04); ax.set_ylim(-0.04, 1.04); ax.set_aspect("equal")
        ax.set_xticks([0, 0.5, 1]); ax.set_yticks([0, 0.5, 1])
        ax.set_xticklabels(["0", "0.5", "1"])
        if k == 0:
            ax.set_yticklabels(["0", "0.5", "1"])
            ax.set_ylabel("learned midpoint fraction")
        else:
            ax.set_yticklabels([])
        panel_title(ax, "abcd"[k], name)
        if sub:
            ax.text(1.0, 1.035, sub, transform=ax.transAxes, ha="right", va="bottom", fontsize=6.5,
                    color=GREY)
        ax.tick_params(length=2.5, width=0.6)
        axes.append(ax)

    # one key under the panels, outside every data area: the diagonal and the three configurations
    key = [Line2D([], [], color=EXACT, lw=LW["theory"], label="learned = exact")]
    key += [Line2D([], [], ls="none", marker=mk, ms=ms, color=LEARNED, mfc="white", mew=0.9, label=lab)
            for _, lab, mk, ms in CONFIGS]
    key += [Line2D([], [], ls="none", marker="o", ms=3.0, color=LEARNED, alpha=0.55, mew=0,
                   label="one seed")]
    xc = (left + 2 * side + 1.5 * gap) / W
    fig.legend(handles=key, loc="lower center", bbox_to_anchor=(xc, 0.0), ncol=len(key), fontsize=7,
               handlelength=1.6, handletextpad=0.4, columnspacing=1.3, borderaxespad=0.1, frameon=False)
    fig.text(xc, 0.195 / H, "exact midpoint probability", ha="center", va="bottom", fontsize=8)

    def header(k0, k1, text, color):
        xa = (left + k0 * (side + gap)) / W
        xb = (left + k1 * (side + gap) + side) / W
        y = (bottom + side + 0.27) / H
        fig.add_artist(Line2D([xa, xb], [y, y], color=color, lw=0.8))
        fig.text((xa + xb) / 2, y + 0.012, text, ha="center", va="bottom", fontsize=7.5, color=INK)
    header(0, 1, r"plain input $(x,t,y)$", COLORS["atom"])
    header(2, 3, r"rescaled input $\operatorname{asinh}(tx/\varepsilon^2)$", LEARNED)

    assert_inside_canvas(fig)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, pad_inches=0.0)
    plt.close(fig)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
