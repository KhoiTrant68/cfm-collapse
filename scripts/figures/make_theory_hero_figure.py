"""Draw the title-page figure: where every source ends, on a triangle of training atoms.

Figure fig:unrolled of paper_theory, one column wide.

    PYTHONPATH=. python scripts/figures/make_theory_hero_figure.py

Endpoint basin maps of three exact fields on the triangle of Section sec:intervention-tests (three
training atoms a_1, a_2, a_3 on the unit circle, conditional priors favouring one vertex each with
B = 2, uniform unconditional prior; v_k is the exact field of the condition favouring a_k):

  (a) v_1                                      one exact field (Theorem thm:endpoint)
  (b) (1+w) v_1 - w v_unc,             w=2.32  guidance, two fields (Theorem thm:twofields)
  (c) (1+w) vbar - w v_unc,           w=2.32  vbar = (1/3) sum_k v_k:  guidance on the average of the three conditional
                                               fields, the conjunction (Theorem thm:spectral)
  (d) the same kind of blend on CIFAR-10: training images 158 and 230, their pixelwise midpoint between them
      (the pair of Figure fig:cifar-composition; native 32 x 32 pixels from
      results/cifar_composition_replay/selected_images.npz, drawn without resampling).

w = 2.32 is twice the conjunction threshold w_c = 1.160 of the triangle (summary.json "w_c"); guidance
on one field has no threshold.

Every pixel of (a)-(c) is an initial point x0 of a 500 x 500 grid on [-2.5, 2.5]^2, coloured by the
endpoint of its exact trajectory: a training atom (ATOM_FILL of figstyle_paperA: blue, green, violet,
validated together with the blend colour) or a blend (vermillion: the centre of the triangle, solid;
the midpoint of an edge, hatched). Dashed circles: radius 1 and 2, one and two standard deviations of
pi_0. The line under each map is the probability of ending on a blend (the three edge midpoints and
the centre together). The classes and the endpoint probabilities under pi_0 = N(0, I_2) (Monte Carlo
over 32768 fresh sources) are read from results/theory_basin_map_20261121/, written by
scripts/theory/theory_basin_map.py, which integrates the exact fields in float64 and reproduces, source
by source, the centre fractions of results/learned_composition_2d_20261021/exact/exact.json. Nothing
is computed here except colours and positions; the probabilities drawn are printed to stdout.

The canvas is one ICML column (3.25 in); every axes is asserted to lie inside it.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch
from matplotlib.patheffects import withStroke

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle_paperA import (ATOM_FILL, BLEND, INK, TITLE_PT, assert_inside_canvas, lead_text,  # noqa: E402
                             use_paper_style)

ROOT = Path("results/theory_basin_map_20261121")
IMAGES = Path("results/cifar_composition_replay/selected_images.npz")
PAIR = ("158", "230")
OUT = Path("paper_theory/figures/fig_unrolled_exact_col.pdf")
HALO = [withStroke(linewidth=1.8, foreground="white")]
HATCH = "//////"

CLASS_RGB = np.array([to_rgb(ATOM_FILL[0]), to_rgb(ATOM_FILL[1]), to_rgb(ATOM_FILL[2]),
                      to_rgb(BLEND),                                  # centre of the triangle
                      to_rgb(BLEND), to_rgb(BLEND), to_rgb(BLEND),    # edge midpoints (hatched)
                      to_rgb("#888888")])                             # unresolved (none occur)


def draw_map(ax, cls, g, A, show_blends: bool) -> None:
    L = g[-1]
    ax.imshow(CLASS_RGB[cls], origin="lower", extent=(-L, L, -L, L), interpolation="nearest",
              zorder=0, rasterized=True)
    edge = np.isin(cls, (4, 5, 6)).astype(float)
    if edge.any():                                                 # texture: edge midpoints
        with plt.rc_context({"hatch.color": "white", "hatch.linewidth": 0.6}):
            ax.contourf(g, g, edge, levels=[0.5, 1.5], colors="none", hatches=[HATCH], zorder=1)
    for k in np.unique(cls):                                       # crisp cell boundaries
        ax.contour(g, g, (cls == k).astype(float), levels=[0.5], colors="white", linewidths=0.45,
                   zorder=1)
    th = np.linspace(0, 2 * np.pi, 400)
    for rad in (1.0, 2.0):                                         # source density pi_0: 1 and 2 sd
        ax.plot(rad * np.cos(th), rad * np.sin(th), color="#1a1a1a", lw=0.5, ls=(0, (3, 2)),
                alpha=0.6, zorder=2)
    tri = np.vstack([A, A[:1]])
    ax.plot(tri[:, 0], tri[:, 1], color="#1a1a1a", lw=0.5, alpha=0.5, zorder=2)
    ax.scatter(A[:, 0], A[:, 1], marker="^", s=34, color="black", edgecolors="white",
               linewidths=0.6, zorder=5)
    if show_blends:
        mids = np.vstack([np.zeros((1, 2)), [(A[i] + A[j]) / 2 for i, j in ((1, 2), (0, 2), (0, 1))]])
        ax.scatter(mids[:, 0], mids[:, 1], marker="D", s=20, color=BLEND, edgecolors="white",
                   linewidths=0.6, zorder=5)
    ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(True); s.set_color("#999999"); s.set_linewidth(0.6)


def main() -> None:
    use_paper_style()
    z = np.load(ROOT / "maps.npz")
    S = json.loads((ROOT / "summary.json").read_text(encoding="utf-8"))
    g, A = z["grid"], z["atoms"]
    W, H = 3.25, 2.72
    fig = plt.figure(figsize=(W, H))
    inch = lambda x, y, w, h: fig.add_axes((x / W, y / H, w / W, h / H))   # noqa: E731
    side, gap, x0, y0 = 1.03, 0.07, 0.01, 1.47
    for k, (tag, name) in enumerate((("one_r0", "One field"), ("cfg_r2", "Guidance"),
                                     ("conj_r2", "Conjunction"))):
        xk = x0 + k * (side + gap)
        ax = inch(xk, y0, side, side)
        draw_map(ax, z[tag], g, A, show_blends=tag.startswith("conj"))
        lead_text(fig, xk / W, (y0 + side + 0.05) / H, "abc"[k], name, fontsize=TITLE_PT)
        for j, (dx, dy, ha) in enumerate(((0.0, 0.36, "center"), (-0.2, -0.16, "right"),
                                          (0.2, -0.16, "left"))):
            ax.text(A[j, 0] + dx, A[j, 1] + dy, rf"$a_{j + 1}$", ha=ha, va="center", fontsize=7,
                    color=INK, path_effects=HALO, zorder=6)
        mc = S["fields"][tag]["mc"]
        blend = mc["edges"]["p"] + mc["centre"]["p"]
        atoms = sum(mc[f"atom{j}"]["p"] for j in range(3))
        print(tag, "atoms", round(atoms, 4), "blends", round(blend, 4))
        lab = "ends on a blend: " + f"{100 * blend:.0f}%" if blend > 0 else "ends on a blend: 0%"
        fig.text((xk + side / 2) / W, (y0 - 0.05) / H, lab, ha="center", va="top", fontsize=7,
                 color=BLEND if blend > 0 else INK)
    ts, y1 = 0.86, 0.17
    xs = (0.01, 0.01 + (3.23 - ts) / 2, 3.24 - ts)
    with np.load(IMAGES) as arc:
        ai, aj = (arc[k].astype(float) / 255 for k in PAIR)
    for i, (im, lab, col) in enumerate(((ai, "training image $a_i$", "#999999"),
                                        ((ai + aj) / 2, r"blend $\frac{1}{2}(a_i\!+\!a_j)$", BLEND),
                                        (aj, "training image $a_j$", "#999999"))):
        ax = inch(xs[i], y1, ts, ts)
        ax.imshow(im, interpolation="none")
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(True); s.set_color(col); s.set_linewidth(1.6 if i == 1 else 0.6)
        fig.text((xs[i] + ts / 2) / W, (y1 - 0.03) / H, lab, ha="center", va="top", fontsize=7,
                 color=INK)
    for i, d in ((0, 1), (1, -1)):                                  # both images feed the blend
        a, b = (xs[i] + ts + 0.05) / W, (xs[i + 1] - 0.05) / W
        if d < 0:
            a, b = b, a
        fig.add_artist(FancyArrowPatch((a, (y1 + ts / 2) / H), (b, (y1 + ts / 2) / H),
                                       transform=fig.transFigure, arrowstyle="-|>", lw=0.9,
                                       mutation_scale=7, color=BLEND, shrinkA=0, shrinkB=0))
    lead_text(fig, x0 / W, (y1 + ts + 0.05) / H, "d", "CIFAR-10, conjunction",
              fontsize=TITLE_PT)
    assert_inside_canvas(fig)
    fig.savefig(OUT, bbox_inches=None, pad_inches=0.0)
    plt.close(fig)
    print(f"  wrote {OUT}")


if __name__ == "__main__":
    main()
