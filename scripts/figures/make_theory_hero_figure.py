"""Figure fig:unrolled of paper_theory: where every source ends, on a triangle of training atoms.

    PYTHONPATH=. python scripts/figures/make_theory_hero_figure.py

Endpoint basin maps of three exact fields on the triangle of Section sec:intervention-tests (three
training atoms a_1, a_2, a_3 on the unit circle, conditional priors favouring one vertex each with
B = 2, uniform unconditional prior; v_k is the exact field of the condition favouring a_k):

  (a) v_1                                      one exact field (Theorem thm:endpoint)
  (b) (1+w) v_1 - w v_unc,             w=2.32  guidance, two fields (Theorem thm:twofields)
  (c) (1+w) vbar - w v_unc,           w=2.32  vbar = (1/3) sum_k v_k:  guidance on the average of the three conditional
                                               fields, the conjunction (Theorem thm:spectral)
  (d) the same kind of blend on CIFAR-10: training images 158 and 230 and their pixelwise midpoint
      (the pair of Figure fig:cifar-composition; native 32 x 32 pixels from
      results/cifar_composition_replay/selected_images.npz, drawn without resampling).

w = 2.32 is twice the conjunction threshold w_c = 1.160 of the triangle (summary.json "w_c"); guidance
on one field has no threshold.

Every pixel of (a)-(c) is an initial point x0 of a 500 x 500 grid on [-2.5, 2.5]^2, coloured by the
endpoint of its exact trajectory: a training atom (ATOM_FILL of figstyle_paperA: blue, green, violet,
validated together with the blend colour) or a blend (vermillion: the centre of the triangle, solid;
the midpoint of an edge, hatched). Dashed circles: radius 1 and 2, one and two standard deviations of
pi_0. The bars under the maps are the endpoint law: atoms a_1, a_2, a_3, the three edge midpoints
together, the centre. The classes and the endpoint probabilities under pi_0 = N(0, I_2) (Monte Carlo
over 32768 fresh sources) are read from results/theory_basin_map_20261121/, written by
scripts/theory/theory_basin_map.py, which integrates the exact fields in float64 and reproduces, source
by source, the centre fractions of results/learned_composition_2d_20261021/exact/exact.json. Nothing
is computed here except colours and positions; the probabilities drawn are printed to stdout.

The canvas is the ICLR text width (5.5 in); every axes is asserted to lie inside it (an earlier
layout drew panel (d) off the canvas).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch
from matplotlib.patheffects import withStroke

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle_paperA import (ATOM_FILL, BLEND, FULL_W, GREY, INK, assert_inside_canvas,  # noqa: E402
                             TITLE_PT, lead_text, use_paper_style)

ROOT = Path("results/theory_basin_map_20261121")
IMAGES = Path("results/cifar_composition_replay/selected_images.npz")
PAIR = ("158", "230")
# LAYOUT=iclr writes fig_unrolled_exact_iclr.pdf, the page-2 data figure of the 9-page ICLR main text:
# the same panels without the two group headers (0.26 in lower; the caption's first sentence says it).
LAYOUT = os.environ.get("LAYOUT", "tmlr")
HEADERS = LAYOUT != "iclr"
OUT = Path("paper_theory/figures/fig_unrolled_exact" + ("_iclr" if LAYOUT == "iclr" else "") + ".pdf")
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


def _label_ink(col) -> str:
    """Ink or white, whichever has the higher contrast on the segment colour (WCAG luminance)."""
    lum = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]          # noqa: E731
    lin = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in col]
    L = lum(lin)
    return "white" if (1.05 / (L + 0.05)) >= (L + 0.05) / (0.0102 + 0.05) else INK


def draw_law(ax, mc) -> None:
    """Stacked bar of the endpoint law: a_1, a_2, a_3, edge midpoints (hatched), centre.

    Each percentage sits inside its own segment (gid figcheck-ok: a label deliberately inside its
    bar), in ink or white by contrast; on the hatched segment it gets a solid patch of the segment
    colour so the hatching does not run through the digits. Segments narrower than a label are
    named in one grey line under the bar.
    """
    segs = [(mc["atom0"]["p"], CLASS_RGB[0], "a", 1), (mc["atom1"]["p"], CLASS_RGB[1], "a", 2),
            (mc["atom2"]["p"], CLASS_RGB[2], "a", 3), (mc["edges"]["p"], CLASS_RGB[4], "e", 0),
            (mc["centre"]["p"], CLASS_RGB[3], "c", 0)]
    x = 0.0
    small = []
    for p, col, kind, j in segs:
        if p <= 0:
            continue
        with plt.rc_context({"hatch.color": "white", "hatch.linewidth": 0.6}):
            ax.barh(0, p, left=x, height=1.0, color=col, edgecolor="white", linewidth=0.8,
                    hatch=HATCH if kind == "e" else None)
        # inside the bar: the blends (the point of the figure) and a dominant atom; the other atoms
        # are named in one grey line under the bar
        inside = p >= 0.13 and (kind != "a" or p >= 0.5)
        if inside:
            txt = f"{100 * p:.1f}%" if p > 0.995 else f"{100 * p:.0f}%"
            box = dict(boxstyle="square,pad=0.08", fc=col, ec="none") if kind == "e" else None
            ax.text(x + p / 2, 0, txt, ha="center", va="center", fontsize=7, color=_label_ink(col),
                    bbox=box, gid="figcheck-ok")
        elif kind == "a":
            small.append((j, p))
        x += p
    if small:
        names = ", ".join(rf"$a_{j}$" for j, _ in small)
        pct = [f"{100 * q:.0f}%" if q >= 0.0095 else f"{100 * q:.1f}%" for _, q in small]
        val = f"{pct[0]} each" if len(set(pct)) == 1 else ", ".join(pct)
        ax.text(1.0, -0.62, f"{names}: {val}", ha="right", va="top", fontsize=7, color=GREY)
    ax.set_xlim(0, 1); ax.set_ylim(-0.5, 0.5)
    ax.axis("off")


def main() -> None:
    use_paper_style()
    z = np.load(ROOT / "maps.npz")
    S = json.loads((ROOT / "summary.json").read_text(encoding="utf-8"))
    g, A = z["grid"], z["atoms"]
    w2 = 2 * S["w_c"]
    panels = (("one_r0", "One exact field", r"$v_1$"),
              ("cfg_r2", "Guidance", rf"$(1+w)\,v_1-w\,v^\star_{{\mathrm{{unc}}}}$, $w={w2:.2f}$"),
              ("conj_r2", "Conjunction",
               r"$(1+w)\,\bar v-w\,v^\star_{\mathrm{unc}}$, same $w$"))
    W, H = FULL_W, (2.33 if HEADERS else 2.07)
    fig = plt.figure(figsize=(W, H))
    inch = lambda x, y, w, h: fig.add_axes((x / W, y / H, w / W, h / H))   # noqa: E731
    text = lambda x, y, t, **kw: fig.text(x / W, y / H, t, **kw)          # noqa: E731
    side, gap, x0, y0 = 1.38, 0.10, 0.03, 0.31
    y_title, y_formula, y_bar = y0 + side + 0.19, y0 + side + 0.04, 0.155
    axes = []
    for k, (tag, name, formula) in enumerate(panels):
        xk = x0 + k * (side + gap)
        ax = inch(xk, y0, side, side)
        draw_map(ax, z[tag], g, A, show_blends=(tag.startswith("conj")))
        lead_text(fig, xk / W, y_title / H, "abc"[k], name, fontsize=TITLE_PT)
        text(xk, y_formula, formula, ha="left", va="bottom", fontsize=7.0, color=INK)
        offs = ((0.0, 0.24, "center"), (-0.15, -0.08, "right"), (0.15, -0.08, "left"))
        for j, (dx, dy, ha) in enumerate(offs):                    # name the training points
            ax.text(A[j, 0] + dx, A[j, 1] + dy, rf"$a_{j + 1}$", ha=ha, va="center",
                    fontsize=7.5, color=INK, path_effects=HALO, zorder=6)
        mc = S["fields"][tag]["mc"]
        draw_law(inch(xk, y_bar, side, 0.12), mc)
        axes.append(ax)
        print(tag, {k2: round(v["p"], 4) for k2, v in mc.items() if isinstance(v, dict)})

    # Names of the marks sit in the corners of the maps, outside the outer source circle (radius 2),
    # one line each, with a thin leader (a patch, drawn apart from the text) to the mark they name.
    def name(ax, text, xy_text, ha, start, target):
        ax.text(*xy_text, text, fontsize=7, color=INK, ha=ha, va="center", path_effects=HALO,
                zorder=7)
        ax.add_patch(FancyArrowPatch(start, target, arrowstyle="-", lw=0.5, color=INK,
                                     shrinkA=0, shrinkB=3.5, zorder=6))
    a = axes[0]
    a.text(np.cos(-0.80) * 2.02, np.sin(-0.80) * 2.02, r"$\pi_0$", fontsize=7.5, color=INK,
           ha="left", va="top", path_effects=HALO)
    name(a, "training atom", (-2.38, -2.27), "left", (-1.6, -2.1), A[1])
    c = axes[2]
    name(c, "centre", (2.38, 2.27), "right", (1.55, 2.1), (0.0, 0.0))
    name(c, "edge midpoint", (-2.38, 2.27), "left", (-1.25, 2.1), (A[0] + A[1]) / 2)

    # (d) the same kind of endpoint on CIFAR-10, native pixels
    xd, ts, tg = x0 + 3 * (side + gap) + 0.06, 0.42, 0.06
    with np.load(IMAGES) as arc:
        ai, aj = (arc[k].astype(float) / 255 for k in PAIR)
    tiles = ((ai, r"$a_i$", "#999999"), ((ai + aj) / 2, "blend", BLEND), (aj, r"$a_j$", "#999999"))
    for i, (im, lab, col) in enumerate(tiles):
        ax = inch(xd, y0 + side - (i + 1) * ts - i * tg, ts, ts)
        ax.imshow(im, interpolation="none")
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(True); s.set_color(col); s.set_linewidth(1.3 if i == 1 else 0.6)
        ax.text(1.08, 0.5 if i != 1 else 0.68, lab, transform=ax.transAxes, ha="left", va="center",
                fontsize=7, color=INK)
        if i == 1:
            ax.text(1.08, 0.22, r"$\frac{1}{2}(a_i\!+\!a_j)$", transform=ax.transAxes, ha="left",
                    va="center", fontsize=7, color=INK)
    lead_text(fig, xd / W, y_title / H, "d", "CIFAR-10", fontsize=TITLE_PT)
    text(xd, y_formula, r"$d=3072$", ha="left", va="bottom", fontsize=7.0, color=INK)

    # group headers: what the number of fields does to the endpoints (text in ink, rule in the role colour)
    def header(xa, xb, label, color):
        y = (y0 + side + 0.43) / H
        fig.add_artist(plt.Line2D([xa / W, xb / W], [y, y], color=color, lw=0.9))
        fig.text((xa + xb) / 2 / W, y + 0.012, label, ha="center", va="bottom", fontsize=7.5,
                 color=INK)
    if HEADERS:
        header(x0 + 0.02, x0 + 2 * side + gap - 0.02, "Sources coloured by endpoint: training atoms",
               INK)
        header(x0 + 2 * (side + gap) + 0.02, W - 0.03, "The conjunction also reaches blends", BLEND)

    assert_inside_canvas(fig)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, bbox_inches=None, pad_inches=0.0)
    plt.close(fig)
    print(f"  wrote {OUT}")


def main_column() -> None:
    """LAYOUT=icmlcol: one 3.25 in column for the title page. (a)-(c) the three maps in a row,
    (d) the CIFAR-10 pair with its midpoint in the middle, native pixels."""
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
    out = Path("paper_theory/figures/fig_unrolled_exact_col.pdf")
    fig.savefig(out, bbox_inches=None, pad_inches=0.0)
    plt.close(fig)
    print(f"  wrote {out}")


if __name__ == "__main__":
    main_column() if LAYOUT == "icmlcol" else main()
