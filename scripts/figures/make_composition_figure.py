"""Draw the conjunction at two training atoms: equilibria and midpoint probability against w/w_c, and CIFAR-10 blends.

Figure fig:composition of paper_theory.

    PYTHONPATH=. python scripts/figures/make_composition_figure.py

(a) Profiles of the guided label average on the atoms -1, +1 (Theorem thm:composition): the zeros of
    F_w(s) = 2 tanh(s) (cosh^2 s - w sinh^2 B) / (cosh 2s + cosh 2B), eq. composition-mean, against
    w/w_c, w_c = 1/sinh^2 B. They are s = 0 and, for w > w_c, s = +-s_u with cosh s_u = sqrt(w/w_c)
    (the closed form cosh s_u = sqrt(w) sinh B), so in the coordinate s they depend on B only through
    w/w_c. Stability is the sign of F_w': F_w'(0) = sech^2 B (1 - w/w_c), and F_w'(+-s_u) > 0. In the
    profile time ds/du = F_w(s) + o(1), so for w > w_c the profiles in (-s_u, s_u) are attracted to
    the tie (shaded: the endpoint is the midpoint) and those outside leave for an atom. Curves are
    the closed forms; the circles are the roots computed numerically by
    scripts/theory/composition_counterexample.py for B = 1, 2, 3 (results/theory_composition_20261019/
    summary.json), which this script checks against the closed form (|difference| < 1e-9) together
    with the sign of the computed slope F_w'(0).
(b) Probability P_0 under N(0,1) that the trajectory ends at the midpoint, rescaled by the
    prefactor of the near-threshold law P_0 ~ sqrt(2/pi) (w/w_c - 1)/cosh B
    (Appendix apx:threshold-scaling), against w/w_c - 1 on log-log axes: the exact basin
    probabilities of results/composition_threshold_scaling_20261107/summary.json (w/w_c - 1 from
    3e-4 to 0.3) and results/theory_composition_20261019/summary.json (w/w_c = 2, 10 and w = 1, 3),
    for B = 1, 2, 3. The dashed line y = x is the law; the dotted lines are P_0 = 1. Below the
    threshold P_0 = 0 (Theorem thm:composition(b)).
(c) ICML layout only (fig_composition_cifar.pdf, drawn at the 6.75 in ICML text width and printed
    unscaled): CIFAR-10 blends of Appendix app:cifar-composition, each with its two training images and
    the pixelwise midpoint (framed). Top: two of the eight pairs under label noise, the one with the
    lowest midpoint fraction at 10 w_c and the one of Figure fig:flow-cifar, with the fractions at 2 w_c
    and 10 w_c from results/cifar_composition_replay/ (summary.json, selected_images.npz; the source of
    Figure fig:cifar-composition). Bottom: class labels without label noise, the endpoint at w = 0 of
    the first source of the first and of the last pair of classes in
    results/cifar_class_conjunction_20261226/endpoints_w0.json. No other image is as near to these two midpoints,
    so Proposition prop:shared-tie gives them positive probability at every w >= 0. Their images are in
    results/cifar_figure_images_20261226/ (make_network_samples_figure.py --write-images).
Colours of (a) as in Figures fig:overview and fig:tie-mechanism: the basins of the atoms +1 (blue) and
-1 (green) and of the midpoint (vermillion).

Nothing is computed here except closed forms; the plotted values are printed.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from figstyle_paperA import (ATOM_FILL, B_RAMP, COLORS, FULL_W, INK, LW, OI, assert_inside_canvas, panel_title, style,
                             use_paper_style)

SUMMARY = Path("results/theory_composition_20261019/summary.json")
SCALING = Path("results/composition_threshold_scaling_20261107/summary.json")
OUT = Path("paper_theory/figures/fig_composition.pdf")
OUT_CIFAR = Path("paper_theory/figures/fig_composition_cifar.pdf")
CIFAR = Path("results/cifar_composition_replay")
CLASSES = Path("results/cifar_class_conjunction_20261226/endpoints_w0.json")
CLASS_IMAGES = Path("results/cifar_figure_images_20261226/training_images.npz")
CIFAR_CLASSES = ("airplane", "automobile", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck")
ICML_W = 6.75
WIDTH = 0.98 * FULL_W
GREY = "#555555"
BLEND = OI["vermillion"]
# B is ordered: a one-hue ramp, light to dark (figstyle_paperA.B_RAMP, validated with --ordinal)
B_COLORS = {1.0: B_RAMP[0], 2.0: B_RAMP[1], 3.0: B_RAMP[2]}
PREF = math.sqrt(2 / math.pi)


def load_rows():
    rows = [r for r in json.loads(SUMMARY.read_text(encoding="utf-8"))["rows"]
            if r["name"].startswith("symmetric_")]
    for r in rows:                                      # check the closed forms against the numerics
        ratio = r["w_over_wc"]
        assert (r["dF0"] < 0) == (ratio > 1), r["name"]
        outer = sorted(x["s"] for x in r["roots"] if abs(x["s"]) > 1e-9)
        if ratio > 1:
            su = math.acosh(math.sqrt(ratio))
            assert len(outer) == 2 and max(abs(outer[1] - su), abs(outer[0] + su)) < 1e-9, r["name"]
            assert all(x["dF"] > 0 for x in r["roots"] if abs(x["s"]) > 1e-9)
        else:
            assert not outer, r["name"]
    return rows


def cifar_panel(fig, W, H, x0, ytop) -> None:
    """(c): CIFAR-10 blends, two by two: a_i | midpoint z | a_j. Top: two pairs under label noise with the
    fractions at 2 w_c and 10 w_c. Bottom: two pairs of classes without label noise, at w = 0."""
    curves = json.loads((CIFAR / "summary.json").read_text(encoding="utf-8"))["selected"]
    order = sorted(curves, key=lambda p: curves[p]["10.0"])
    side, gap, col, row_h = 0.40, 0.025, 1.36, 0.625
    cells = []
    with np.load(CIFAR / "selected_images.npz") as archive:
        for pair in (order[0], order[3]):          # the lowest at 10 w_c, and the pair of fig_flow_cifar.pdf
            c = curves[pair]
            cells.append(([archive[i].astype(float) / 255 for i in pair.split("/")],
                          rf"{100 * c['2.0']:.0f}% at $2w_c$, {100 * c['10.0']:.0f}% at $10w_c$"))
            print(f"(c) {pair}: 2w_c {c['2.0']:.4f}, 10w_c {c['10.0']:.4f}")
    table = json.loads(CLASSES.read_text(encoding="utf-8"))["table"]
    with np.load(CLASS_IMAGES) as archive:
        for k1, k2 in ((0, 1), (8, 9)):                    # the first and the last pair of classes
            source = min((r for r in table if r[1:3] == [k1, k2]), key=lambda r: r[0])
            assert source[5] == 1 and source[10] > 0           # it ends at the midpoint, and no other image is as near
            cells.append(([archive[str(i)].astype(float) / 255 for i in source[3:5]],
                          f"{CIFAR_CLASSES[k1]}, {CIFAR_CLASSES[k2]}"))
            print("(c) classes", CIFAR_CLASSES[k1], CIFAR_CLASSES[k2], "source", source[0], "images", source[3:5])
    for n, ((first, second), text) in enumerate(cells):
        x1, y1 = x0 + (n % 2) * col, ytop - side - (n // 2) * row_h
        for k, im in enumerate((first, (first + second) / 2, second)):
            ax = fig.add_axes(((x1 + k * (side + gap)) / W, y1 / H, side / W, side / H))
            ax.imshow(im, interpolation="none")      # native 32 x 32 pixels, no resampling
            ax.set_xticks([]); ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_visible(k == 1)
                spine.set_color(COLORS["generated"])
                spine.set_linewidth(1.2)
            if n < 2:
                fig.text((x1 + k * (side + gap) + side / 2) / W, (ytop + 0.025) / H,
                         (r"$a_i$", r"$z$", r"$a_j$")[k], fontsize=7.5, ha="center", va="bottom")
        fig.text((x1 + 1.5 * side + gap) / W, (y1 - 0.035) / H, text, fontsize=7, ha="center", va="top")


def draw(out: Path, cifar: bool) -> None:
    rows = load_rows()
    scal = json.loads(SCALING.read_text(encoding="utf-8"))["rows"]
    # Fixed canvas (no tight bbox): fig_composition.pdf is printed at 0.98\textwidth of the 5.5 in
    # layout; fig_composition_cifar.pdf unscaled at the 6.75 in text width of the ICML layout, lower and
    # with (a) and (b) narrowed to make room for (c).
    W, H = (ICML_W, 1.70) if cifar else (WIDTH, 1.97)
    fig = plt.figure(figsize=(W, H))
    inch = lambda x, y, w, h: fig.add_axes((x / W, y / H, w / W, h / H))   # noqa: E731
    y0, hh = 0.35, 1.14 if cifar else 1.37
    ax1 = inch(0.39, y0, 1.62, hh) if cifar else inch(0.50, y0, 2.02, hh)
    ax2 = inch(2.55, y0, 1.38, hh) if cifar else inch(3.06, y0, 1.66, hh)   # B key: inside, or right of it

    # (a) pitchfork of profiles
    r_lo, r_hi, s_max = 0.3, 12.0, 2.45
    r = np.geomspace(1.0, r_hi, 400)
    su = np.arccosh(np.sqrt(r))
    for lo, hi, col in ((0, s_max, ATOM_FILL[0]), (-s_max, 0, ATOM_FILL[1])):  # basins of the atoms
        ax1.fill_between([r_lo, r_hi], lo, hi, color=col, alpha=0.30, lw=0, zorder=0)
    ax1.fill_between(r, -su, su, color="white", lw=0, zorder=1)
    ax1.fill_between(r, -su, su, color=BLEND, alpha=0.30, lw=0, zorder=1)     # midpoint
    ax1.plot([r_lo, 1.0], [0, 0], color=GREY, lw=LW["theory"], ls=(0, (3, 2)), zorder=3)
    ax1.plot([1.0, r_hi], [0, 0], color=BLEND, lw=LW["data"], zorder=4)
    for sg in (1, -1):
        ax1.plot(r, sg * su, color=COLORS["atom"], lw=LW["theory"], ls=(0, (3, 2)), zorder=4)
    ax1.axvline(1.0, color="#999999", lw=0.6, zorder=2)
    # numerically computed roots (all B; they coincide in s)
    for row in rows:
        ratio = row["w_over_wc"]
        if r_lo <= ratio <= r_hi:
            ss = [x["s"] for x in row["roots"]]
            ax1.plot([ratio] * len(ss), ss, "o", ms=3.6, mfc="white", mec=COLORS["atom"], mew=0.7,
                     zorder=6, clip_on=False)
    # phase-line arrows: direction of ds/du
    kw = dict(arrowstyle="-|>", lw=0.7, color=GREY, mutation_scale=6, shrinkA=0, shrinkB=0)
    for y0_, y1_ in ((0.25, 1.05), (-0.25, -1.05)):
        ax1.annotate("", xy=(0.72, y1_), xytext=(0.72, y0_), arrowprops=kw, zorder=5)
    # phase-line arrows at w/w_c = 3, between the computed roots at 2 and 4.14 so they do not cross them
    r_ar = 3.0
    s3 = math.acosh(math.sqrt(r_ar))
    for y0_, y1_ in ((s3 - 0.12, 0.18), (-s3 + 0.12, -0.18), (s3 + 0.12, s3 + 0.62),
                     (-s3 - 0.12, -s3 - 0.62)):
        ax1.annotate("", xy=(r_ar, y1_), xytext=(r_ar, y0_), arrowprops=kw, zorder=5)
    # region labels in empty space inside their regions; text in ink/grey, the region carries the hue
    ax1.text(0.46, 0.22, "tie\nrepels", fontsize=7, color=INK, ha="center", va="bottom",
             linespacing=1.0)
    ax1.text(0.325, 2.32, "to atom $+1$", fontsize=7, color=INK, ha="left", va="top")
    ax1.text(0.325, -2.32, "to atom $-1$", fontsize=7, color=INK, ha="left", va="bottom")
    ax1.text(6.5, -0.66, "tie attracts:\nmidpoint", fontsize=7, color=INK, ha="center",
             va="center", linespacing=1.0)
    # the dashed separatrix, named at the top with a thin leader (a patch, apart from the text)
    ax1.text(5.9, 2.32, r"$\cosh \zeta_u=\sqrt{w/w_c}$", fontsize=7, ha="right", va="top", color=INK)
    from matplotlib.patches import FancyArrowPatch
    ax1.add_patch(FancyArrowPatch((6.1, 2.08), (8.0, math.acosh(math.sqrt(8.0))), arrowstyle="-",
                                  lw=0.5, color=INK, shrinkA=0, shrinkB=2, zorder=5))
    ax1.set_xscale("log")
    ax1.set_xlim(r_lo, r_hi); ax1.set_ylim(-s_max, s_max)
    ax1.set_xticks([0.5, 1, 2, 5, 10]); ax1.set_xticklabels(["0.5", "1", "2", "5", "10"])
    ax1.xaxis.set_minor_formatter(plt.NullFormatter())
    ax1.set_xlabel(r"guidance relative to threshold, $w/w_c$" if not cifar else "guidance over threshold, $w/w_c$",
                   labelpad=1.5 if cifar else None)
    ax1.set_ylabel(r"profile $\zeta=tx/\varepsilon^2$ at the tie" if not cifar else r"position $\zeta=tx/\varepsilon^2$",
                   labelpad=1.0 if cifar else None)
    ax1.grid(False)
    panel_title(ax1, "a", r"At $w_c$ the tie turns attracting")
    style(ax1)

    # (b) scaling collapse of the basin probability
    pts: dict[float, dict[float, float]] = {}
    for row in scal:
        pts.setdefault(row["B"], {})[round(row["delta"], 12)] = row["P0"]
    for row in rows:
        d = row["w_over_wc"] - 1
        Bv = float(row["name"].split("_")[1][1:])
        if d > 0:
            pts.setdefault(Bv, {}).setdefault(round(d, 12), row["basin_probability"])
    x_line = np.geomspace(1e-4, 600, 50)
    # the law is the dominant mark: the data collapse on it
    ax2.plot(x_line, x_line, color=COLORS["theory"], lw=LW["theory"], ls=(0, (4, 2)), zorder=2)
    if not cifar:                                           # in the ICML layout the caption gives the law
        ax2.text(450, 2.6e-4, "$y=x$, the near-threshold law\n"
                 r"$P_0\simeq\sqrt{2/\pi}\,(w/w_c-1)/\cosh B$", fontsize=7, ha="right", va="bottom",
                 linespacing=1.3)
    from matplotlib.lines import Line2D
    handles = []
    marks = {1.0: dict(marker="o", ms=5.2, mfc="white", mew=0.8),       # distinct shapes, so that the
             2.0: dict(marker="s", ms=4.0, mfc="white", mew=0.8),       # coinciding series all show
             3.0: dict(marker="o", ms=3.0, mew=0.0)}
    for Bv, col in B_COLORS.items():
        d = np.array(sorted(pts[Bv]))
        P = np.array([pts[Bv][k] for k in d])
        y = P * math.cosh(Bv) / PREF
        ax2.plot(d, y, "-", color=col, lw=1.2, zorder=3)
        ax2.plot(d, y, ls="none", color=col, mec=col, zorder=4 + Bv, **marks[Bv])
        sat = math.cosh(Bv) / PREF
        ax2.axhline(sat, color=col, lw=0.7, ls=(0, (1, 1.5)), zorder=1)
        handles.append(Line2D([], [], color=col, lw=1.2, mec=col, label=rf"$B={Bv:g}$", **marks[Bv]))
        print(f"B={Bv:g}", [(float(a), round(float(b), 5)) for a, b in zip(d, P)])
    handles.append(Line2D([], [], color=GREY, lw=0.7, ls=(0, (1, 1.5)), label=r"$P_0=1$"))
    # the key: in the empty corner under the law (ICML), or one column to the right of the axes
    if cifar:
        handles.append(Line2D([], [], color=COLORS["theory"], lw=LW["theory"], ls=(0, (4, 2)), label="$y=x$"))
        where = dict(loc="lower right", bbox_to_anchor=(1.02, 0.01), labelspacing=0.2, borderaxespad=0.0)
    else:
        where = dict(loc="upper left", bbox_to_anchor=(1.03, 1.0), labelspacing=0.45, borderaxespad=0.0)
    ax2.legend(handles=handles, fontsize=7, handlelength=1.8, handletextpad=0.5, **where)
    ax2.set_xscale("log"); ax2.set_yscale("log")
    ax2.set_xlim(1.2e-4, 600); ax2.set_ylim(1.5e-4, 40)
    ax2.set_xticks([1e-3, 1e-1, 1e1]); ax2.set_yticks([1e-3, 1e-1, 1e1])
    ax2.set_xlabel(r"distance to threshold, $w/w_c-1$" if cifar else r"distance to the threshold, $w/w_c-1$",
                   labelpad=1.5 if cifar else None)
    ax2.set_ylabel(r"$P_0\,\cosh B\,/\sqrt{2/\pi}$", labelpad=1.0 if cifar else None)
    panel_title(ax2, "b", r"Linear onset above $w_c$" if cifar else r"The blend starts linearly at $w_c$")
    style(ax2)

    if cifar:
        axc = inch(4.10, y0, 2.6, hh)
        axc.set_axis_off()
        panel_title(axc, "c", "CIFAR-10: endpoints at a midpoint $z$")
        cifar_panel(fig, W, H, 4.12, y0 + hh - 0.15)

    assert_inside_canvas(fig)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, pad_inches=0.0)
    plt.close(fig)
    print(f"wrote {out}")


def main() -> None:
    use_paper_style()
    draw(OUT, cifar=False)
    draw(OUT_CIFAR, cifar=True)


if __name__ == "__main__":
    main()
