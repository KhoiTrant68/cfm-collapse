"""Figure fig:test of paper B: the held-out test in one picture.

    PYTHONPATH=. python scripts/figures/make_test_idea_figure.py

(a) Schematic. A swap at level s runs one denoiser above s and the other at and below s, from the same latent.
    The exact field m*_R is the posterior mean over a reference set R, built once from the model's training
    images (seen) and once from as many images it never saw (unseen). Only the seen-minus-unseen difference of
    a readout is specific to the training set.
(b) Net->exact endpoints for one latent of the public model and one latent of the 2000-image model: the network's
    own sample (network alone), then, for s = 5, 2, 1, 0.5, 0.2, the endpoint when the exact field built from
    seen (top row of each pair) or unseen (bottom row) images takes over at s. Frame vermillion when the endpoint
    is the reference image nearest to the network's own sample (=L), grey otherwise.

Data: results/paperB_20261203/{public_fold0, public_unseen, sub2000_seen, sub2000_unseen}/{endpoints.npz,
swap_per_sample.npz} (n3_swap.py --save-endpoints; float16 endpoints in [-1, 1], CHW-flattened). These runs
reproduce the per-sample nearest-image indices of results/paperB_20261201 exactly (checked below). Endpoints were
saved only for these four runs, so the memorising example is the 2000-image model, not a 500-image model.
Latents: for each model, the first latent (in sampling order) whose =L pattern over s = 5, 2, 1, 0.5, 0.2 is the
most common non-trivial one: public model, seen and unseen both (no, no, yes, yes, yes); 2000-image model, seen
(yes x 5) and unseen (no, no, yes, yes, yes). The picks and their indices go to fig_test_idea.json.

Writes paper_mechanism/figures/fig_test_idea.pdf (schematic vector, tiles raster).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from scripts.figures.figstyle import FULL_W, lead_text
from scripts.figures.figstyle_paperB import NEUTRAL_FRAME, ROLE, TEXT_FS, TITLE_FS, save_fixed, use_paperB_style

E3 = Path("results/paperB_20261203")
E1 = Path("results/paperB_20261201")
OUT = Path("paper_mechanism/figures/fig_test_idea.pdf")
GS = (5.0, 2.0, 1.0, 0.5, 0.2)
RUNS = {"public": ("public_fold0", "public_unseen", "e1_public_seen1000", "e1_public_unseen",
                   ((False, False, True, True, True), (False, False, True, True, True))),
        "sub2000": ("sub2000_seen", "sub2000_unseen", "e2_sub2000_seed0", "e1_sub2000_unseen",
                    ((True,) * 5, (False, False, True, True, True)))}
NAME = {"public": "public model", "sub2000": "2000 images"}
NET, EXA = ROLE["network"], ROLE["exact"]


def img(v):
    return np.clip((v.astype(np.float32).reshape(3, 32, 32).transpose(1, 2, 0) + 1) / 2, 0, 1)


def eq_pattern(z, i):
    return tuple(bool(z[f"net2exact@{s:g}:nn"][i] == z["learned:nn"][i]) for s in GS)


def load_model(m):
    a, b, a1, b1, want = RUNS[m]
    za, zb = np.load(E3 / a / "swap_per_sample.npz"), np.load(E3 / b / "swap_per_sample.npz")
    for z, ref in ((za, a1), (zb, b1)):                       # same runs as the tables (paperB_20261201)
        zr = np.load(E1 / ref / "swap_per_sample.npz")
        for k in zr.files:
            if k.endswith(":nn") and k in z.files:
                assert np.array_equal(z[k], zr[k]), (m, ref, k)
    ea, eb = np.load(E3 / a / "endpoints.npz"), np.load(E3 / b / "endpoints.npz")
    assert np.array_equal(ea["learned"], eb["learned"])       # same latents, same network
    i = next(i for i in range(len(za["label"])) if (eq_pattern(za, i), eq_pattern(zb, i)) == want)
    return dict(i=int(i), label=int(za["label"][i]), own=img(ea["learned"][i]),
                rows=[[img(e[f"net2exact@{s:g}"][i]) for s in GS] for e in (ea, eb)],
                eq=[eq_pattern(za, i), eq_pattern(zb, i)])


def tile(fig, x, y, s, W, H, im, color, lw=1.1):
    ax = fig.add_axes([x / W, y / H, s / W, s / H])
    ax.imshow(im, interpolation="nearest")
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_color(color); sp.set_linewidth(lw)
    for a in ax.get_images():
        a.set_rasterized(True)
    return ax


def box(ax, x, y, w, h, text, color, ls="-", fill=0.10, fs=7.0, tc=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.035", fc=color,
                                alpha=fill, ec="none"))
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.035", fc="none", ec=color,
                                lw=0.9, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc or "#222222")


def schematic(fig, W, H, x0, w):
    """Left panel, drawn in inches inside an invisible axis."""
    ax = fig.add_axes([x0 / W, 0, w / W, 1])
    ax.set_xlim(0, w); ax.set_ylim(0, H); ax.axis("off")
    lead_text(ax, 0.02, H - 0.17, "a", "a swap at level $s$, with a held-out control", fontsize=TITLE_FS,
              transform=ax.transData, va="baseline")
    xa, xb = 0.66, w - 0.50                     # the bars run from sigma = 80 (left) to sigma -> 0 (right)
    xs = xa + 0.56 * (xb - xa)                  # the swap level s
    ya = H - 0.46
    ax.add_patch(FancyArrowPatch((xa, ya), (xb, ya), arrowstyle="-|>", mutation_scale=7, lw=0.8, color="#555555"))
    ax.text(xa, ya + 0.06, r"$\sigma=80$", ha="left", va="bottom", fontsize=7, color="#444444")
    ax.text(xb, ya + 0.06, r"$\sigma\to0$", ha="right", va="bottom", fontsize=7, color="#444444")
    ax.text(xa, ya - 0.05, "noise level", ha="left", va="top", fontsize=TEXT_FS,
            color="#666666")
    hb = 0.22
    rows = [(ya - 0.40, "net$\\to$exact", (NET, r"network $D_\theta$"), (EXA, r"exact $m^\star_R$"), "$=$L"),
            (ya - 0.76, "exact$\\to$net", (EXA, r"exact $m^\star_R$"), (NET, r"network $D_\theta$"), "landing")]
    ax.plot([xs, xs], [ya - 0.02, rows[-1][0] - 0.05], color="#444444", lw=0.7, ls=(0, (2, 1.5)))
    ax.text(xs, ya + 0.06, "$s$", ha="center", va="bottom", fontsize=7.5)
    for y, name, (c1, t1), (c2, t2), readout in rows:
        ax.text(xa - 0.05, y + hb / 2, name, ha="right", va="center", fontsize=7)
        box(ax, xa, y, xs - xa - 0.02, hb, t1, c1, tc=c1, fs=TEXT_FS)
        box(ax, xs + 0.02, y, xb - xs - 0.02, hb, t2, c2, tc=c2, fs=TEXT_FS)
        ax.add_patch(FancyArrowPatch((xb + 0.02, y + hb / 2), (xb + 0.13, y + hb / 2), arrowstyle="-|>",
                                     mutation_scale=6, lw=0.7, color="#555555"))
        ax.text(xb + 0.15, y + hb / 2, readout, ha="left", va="center", fontsize=7)
    # the reference set R
    yr = 0.27
    ax.text(0.02, yr + 0.31, r"reference images $R$ of the exact field $m^\star_R$:", ha="left", va="center",
            fontsize=7)
    bw = (w - 0.10) / 2
    box(ax, 0.02, yr, bw - 0.02, 0.2, "seen: training images", ROLE["image"], ls="-", fill=0.05, fs=TEXT_FS)
    box(ax, bw + 0.10, yr, bw - 0.02, 0.2, "unseen: held-out images", ROLE["image"], ls=(0, (3, 1.6)), fill=0.0,
        fs=TEXT_FS)
    ax.text(0.02, yr - 0.14, r"seen $-$ unseen: what is specific to the training set", ha="left", va="center",
            fontsize=TEXT_FS, fontweight="bold", color="#222222")


def main():
    use_paperB_style()
    data = {m: load_model(m) for m in RUNS}
    W, H = FULL_W, 2.05
    xs_left, w_left = 0.0, 2.72
    schematic(fig := plt.figure(figsize=(W, H)), W, H, xs_left, w_left)
    # (b) tiles
    s, g = 0.285, 0.03
    x_own = 3.06
    x_col = [x_own + s + 0.13 + j * (s + g) for j in range(len(GS))]
    ytop = H - 0.47 - s
    pair_gap = 0.20
    y_rows = {"public": (ytop, ytop - (s + g)), "sub2000": (ytop - 2 * (s + g) - pair_gap,
                                                            ytop - 3 * (s + g) - pair_gap)}
    lead_text(fig, (x_own - 0.22) / W, (H - 0.17) / H, "b", "net$\\to$exact, one latent per model",
              fontsize=TITLE_FS, va="baseline")
    yh = ytop + s + 0.03
    fig.text((x_own + s / 2) / W, yh / H, "network\nalone", ha="center", va="bottom", fontsize=TEXT_FS,
             linespacing=0.9)
    for j, sv in enumerate(GS):
        fig.text((x_col[j] + s / 2) / W, yh / H, f"$s={sv:g}$", ha="center", va="bottom", fontsize=TEXT_FS)
    rec = {}
    for m, d in data.items():
        y_seen, y_uns = y_rows[m]
        tile(fig, x_own, (y_seen + y_uns + s) / 2 - s / 2, s, W, H, d["own"], NET)
        for r, (y, lab) in enumerate(((y_seen, "seen"), (y_uns, "unseen"))):
            for j in range(len(GS)):
                tile(fig, x_col[j], y, s, W, H, d["rows"][r][j], NET if d["eq"][r][j] else NEUTRAL_FRAME,
                     lw=1.3 if d["eq"][r][j] else 0.8)
            fig.text((x_col[-1] + s + 0.04) / W, (y + s / 2) / H, lab, ha="left", va="center", fontsize=TEXT_FS,
                     color="#333333")
        fig.text((x_own - 0.08) / W, (y_uns + s + g / 2) / H, NAME[m], ha="right", va="center", fontsize=TEXT_FS,
                 fontweight="bold", rotation=90)
        rec[m] = {"latent": d["i"], "class": d["label"], "eqL_seen": d["eq"][0], "eqL_unseen": d["eq"][1]}
    save_fixed(fig, OUT, dpi=400)
    OUT.with_suffix(".json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print("wrote", OUT, rec)


if __name__ == "__main__":
    main()
