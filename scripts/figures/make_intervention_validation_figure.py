"""Draw the intervention diagnostics: distance to the atoms, sources near a tie, learned against exact averages.

Figure fig:intervention-validation of paper_theory, in the paper style.

    python -m scripts.figures.make_intervention_validation_figure

The three panels were first drawn by ``summarize_novelty_interventions.py`` with matplotlib
defaults. This script draws the same quantities from the same saved records, with the shared
colours and fonts of ``scripts.figures.figstyle``; it reads only, and writes only the figure.

  left    mean nearest-atom distance against the terminal gap, d=2, random atoms, h=1,
          averaged over the five geometry seeds (exact-field-stress-five-seeds)
  middle  nearest-atom distance of a source 1e-8 from a symmetric tie under field averaging
          (tie-neighborhood-boundary)
  right   normalised energy between learned and exact label averages at fresh labels, per
          checkpoint seed and their mean (learned-label-averaging-five-seeds)
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from scripts.figures.figstyle_paperA import (FULL_W, INK, OI, assert_inside_canvas, direct_label,
                                            panel_title, style, use_paper_style)

ROOT = Path("results/novelty_interventions_20261016")
OUT = Path("paper_theory/figures/fig_intervention_validation.pdf")
WIDTH = 0.98 * FULL_W            # printed at 0.98 textwidth
GREY = "#555555"


def rows(suite: str) -> list[dict]:
    rec = json.loads((ROOT / suite / "results.json").read_text(encoding="utf-8"))
    assert rec["status"] == "completed"
    return rec["rows"]


def main() -> None:
    use_paper_style()
    stress = rows("exact-field-stress-five-seeds")
    ties = rows("tie-neighborhood-boundary")
    learned = rows("learned-label-averaging-five-seeds")

    # fixed canvas, printed at 0.98\textwidth; axes placed in inches, the key of (a) in a strip on top
    W, H = WIDTH, 2.20
    fig = plt.figure(figsize=(W, H))
    y0, hh, wa = 0.36, 1.33, 1.13
    axes = [fig.add_axes((x / W, y0 / H, wa / W, hh / H)) for x in (0.47, 2.15, 3.83)]

    # (a) every arm converges to an atom at the rate of the gap
    ax = axes[0]
    gaps = [1e-2, 1e-4, 1e-6]
    # The four arms coincide to within a line width; they are drawn in ink with distinct markers,
    # dodged horizontally by factors 1.3^k (stated in the caption), so that every arm shows.
    arms = [("cfg", 0.0, "single field", "o", "-", 1 / 1.3 ** 1.5),
            ("cfg", 12.0, r"guidance $w=12$", "s", "-", 1 / 1.3 ** 0.5),
            ("average_fields", 0.0, "field average", "^", "--", 1.3 ** 0.5),
            ("average_priors", 0.0, "prior average", "D", ":", 1.3 ** 1.5)]
    for arm, w, lab, mk, ls, dodge in arms:
        ys = [np.mean([r["mean_nearest"] for r in stress
                       if r["d"] == 2 and r["geometry"] == "random" and r["h"] == 1.0
                       and r["eps"] == g and r["arm"] == arm and r["w"] == w]) for g in gaps]
        ax.loglog([g * dodge for g in gaps], ys, color=INK, marker=mk, ms=3.4, lw=0.9, ls=ls,
                  mfc="white", mew=0.8, label=lab)
    ax.invert_xaxis()
    ax.set_xlabel(r"terminal gap $1-T$")
    ax.set_ylabel("mean nearest-atom distance")
    ax.set_ylim(3e-7, 0.1)
    ax.set_yticks([1e-6, 1e-4, 1e-2])
    # the key of the four arms, in one row above the panels (they coincide, so no direct labels)
    h_, l_ = ax.get_legend_handles_labels()
    xk = 0.47 / W
    t = fig.text(xk, 1 - 0.035 / H, "Arms in (a):", ha="left", va="top", fontsize=7,
                 color=INK)
    fig.legend(h_, l_, loc="upper left", bbox_to_anchor=(xk + 0.62 / W, 1 - 0.005 / H), ncol=4,
               fontsize=7, handlelength=2.0, handletextpad=0.4, columnspacing=1.1, borderaxespad=0.0,
               frameon=False)
    panel_title(ax, "a", "Exact fields reach atoms")

    # (b) a source close to a tie leaves it late, or not before T, but its limit is still an atom
    ax = axes[1]
    # Every curve here is the field average of (a), so h=1 keeps its blue triangles; the two
    # bandwidths still at the tie at the cutoff are grey, not vermillion, because their limit is
    # an atom too (vermillion means a blend everywhere else in the paper).
    for h, c, mk, ms, ls in ((0.05, "#9a9a9a", "o", 5.0, "-"), (0.2, GREY, "s", 2.6, "--"),
                             (1.0, OI["blue"], "^", 3.2, "--")):
        rr = sorted((r for r in ties if r["arm"] == "average_fields" and r["h"] == h and r["x0"] == 1e-8),
                    key=lambda r: -r["eps"])
        dodge = 1.8 if h == 0.2 else 1.0                 # the squares sat exactly under the circles
        ax.loglog([r["eps"] * dodge for r in rr], [max(r["nearest_atom_distance"], 1e-15) for r in rr],
                  color=c, marker=mk, ms=ms, lw=1.2, ls=ls, mfc="white" if h == 0.05 else c)
    ax.set_xticks([1e-2, 1e-4, 1e-6, 1e-8])
    ax.set_ylim(top=8.0)                        # headroom: the markers at distance 1 no longer touch the title
    ax.invert_xaxis()
    # right-aligned under the grey curves, where the blue h=1 line has already dropped away
    ax.text(0.97, 0.86, r"$h=0.05$ (circles)," "\n" r"$0.2$ (squares):" "\n" "still at the tie", transform=ax.transAxes,
            ha="right", va="top", fontsize=7, color=GREY, multialignment="right")
    ax.text(0.05, 0.05, "$h=1$:\nreaches an atom", transform=ax.transAxes, ha="left", va="bottom",
            fontsize=7, color=INK, linespacing=1.1)
    ax.set_xlabel(r"terminal gap $1-T$")
    ax.set_ylabel("nearest-atom distance")
    panel_title(ax, "b", r"Near a tie (offset $10^{-8}$)")

    # (c) learned versus exact label averages
    ax = axes[2]
    radii = (0.0, 0.5, 1.5)
    seeds = sorted({r["seed"] for r in learned})
    per_seed = []
    for s in seeds:
        ys = [np.mean([r["network_reference_energy_normalized"] for r in learned
                       if r["seed"] == s and r["query_type"] == "fresh" and r["radius_in_label_std"] == a])
              for a in radii]
        per_seed.append(ys)
        ax.plot(radii, ys, color="#9a9a9a", lw=0.7, marker="o", ms=2.0, alpha=0.9)
    mean = np.mean(per_seed, axis=0)
    # Near-black, not vermillion: vermillion marks blends in this paper, and (c) shows none.
    ax.plot(radii, mean, color="#222222", lw=1.6, marker="o", ms=3.5)
    med = np.median(per_seed, axis=0)                   # the mean is pulled up by one seed
    ax.plot(radii, med, color="#222222", lw=1.2, ls=(0, (3, 1.5)), marker="s", ms=3.0, mfc="white")
    direct_label(ax, radii[-1], mean[-1], "mean", "#222222", dx=4, annotation_clip=False)
    direct_label(ax, radii[-1], med[-1], "median", "#222222", dx=4, annotation_clip=False)
    print("  (c) per-seed values at radius 1.5:", [round(y[-1], 3) for y in per_seed],
          "mean", round(float(mean[-1]), 3), "median", round(float(med[-1]), 3))
    top = int(np.argmax([y[-1] for y in per_seed]))
    direct_label(ax, radii[-1], per_seed[top][-1], "one seed", "#777777", dx=4, annotation_clip=False)
    ax.set_xticks(radii)
    ax.set_xlim(-0.08, 1.58)                    # the direct labels sit to the right of the axes
    # log scale (figure audit 2026-12-06): the five seeds span 0.002 to 0.55 at radius 1.5, and on a
    # linear axis four of them lay on the zero line; on the log axis each seed's line is visible
    ax.set_yscale("log"); ax.set_ylim(1e-3, 1.0)
    ax.set_yticks([1e-3, 1e-2, 1e-1, 1]); ax.set_yticklabels(["0.001", "0.01", "0.1", "1"])
    ax.minorticks_off()
    ax.set_xlabel("averaging radius / label s.d.")
    ax.set_ylabel("energy distance (normalised)")   # "to the exact average": in the caption
    panel_title(ax, "c", "Learned vs exact")

    for ax in axes:
        style(ax)
    assert_inside_canvas(fig)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, pad_inches=0.0)
    plt.close(fig)
    print(f"  wrote {OUT}")


if __name__ == "__main__":
    main()
