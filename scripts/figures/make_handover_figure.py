"""Figure fig:handover of paper B: where the training set acts, and two published protocols under the test.

    PYTHONPATH=. python scripts/figures/make_handover_figure.py

(a) Landing of exact->net by the hand-over state: share of samples that land (endpoint d1/d2 < 1/3) within bins
    of the ratio d1/d2 of the state the exact field hands to the network (state at the first schedule level <= s),
    seen (exact field from the training images; solid, filled) against unseen (held-out images; hollow). The
    subset models at s = 1, the public model at s = 0.5, as quoted in the text. Bins with fewer than 5 samples
    are not drawn. From results/paperB_20261203/HANDOVER.json (scripts/mechanism/paperB_handover.py).
(b) Fixed hand-over: the same states, handed over at s by the exact field of the 2000-image model's training
    images (seen by both networks; solid) or of the CIFAR-10 test images (seen by neither; dashed), finished by
    the 2000-image network (squares) or the public network (circles). From
    results/paperB_e6_20261203/handover.json (scripts/mechanism/paperB_e6_experiments.py).
(c) The model exchange of Dodson et al.: share of samples that copy a reference image, against the training
    images (filled) and against unseen images (hollow). From results/paperB_e6_20261203/dodson.json.

Asserts that every value the text of Section "Swapping the field mid-trajectory" quotes equals the plotted one.
Writes paper_mechanism/figures/fig_handover.pdf and fig_handover.json.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from scripts.figures.figstyle import FULL_W, lead_text
from scripts.figures.figstyle_paperB import (LABEL_FS, TEXT_FS, TITLE_FS, ZERO, assert_close, legend_strip, save_fixed,
                                             seen_kw, swap_axis, unseen_kw, use_paperB_style)

HO = Path("results/paperB_20261203/HANDOVER.json")
FIX = Path("results/paperB_e6_20261203/handover.json")
DOD = Path("results/paperB_e6_20261203/dodson.json")
OUT = Path("paper_mechanism/figures/fig_handover.pdf")
BIN_LABELS = ["<.5", ".5\u2013.7", ".7\u2013.8", ".8\u2013.9", "\u2265.9"]
PANELS = (("sub500s0", "1", "500 images\n$s=1$"), ("sub2000", "1", "2000 images\n$s=1$"),
          ("public", "0.5", "public\n$s=0.5$"))
MIN_N = 5


def main():
    use_paperB_style()
    ho, fix, dod = (json.loads(p.read_text(encoding="utf-8")) for p in (HO, FIX, DOD))
    rec = {"a": {}, "b": fix, "c": dod}

    # --- the numbers the text quotes
    for m in ("sub500s0", "sub500s1", "sub2000"):
        sb, ub = ho["models"][m]["1"]["seen"]["bins"], ho["models"][m]["1"]["unseen"]["bins"]
        assert all(p == 1.0 for n, p in sb if n), m                                   # 1.00 in every bin
        assert max(p for n, p in ub if n) < 0.015, m                                  # "at most 0.01"
    pb = ho["models"]["public"]["0.5"]
    assert_close("public s=0.5 bin [0.5,0.7)", [pb["seen"]["bins"][1][1], pb["unseen"]["bins"][1][1]], [0.76, 0.76],
                 0.005)
    assert_close("public s=0.5 bin [0.7,0.8)", [pb["seen"]["bins"][2][1], pb["unseen"]["bins"][2][1]], [0.16, 0.26],
                 0.005)
    assert_close("public s=0.5 bin [0.8,0.9)", [pb["seen"]["bins"][3][1], pb["unseen"]["bins"][3][1]], [0.07, 0.05],
                 0.005)
    seenk, testk = "sub2000 train (seen by both)", "test set (seen by neither)"
    assert_close("fixed hand-over s=1", [fix[seenk]["1"]["sub2000"], fix[seenk]["1"]["public"],
                                         fix[testk]["1"]["sub2000"], fix[testk]["1"]["public"]],
                 [1.000, 0.476, 0.006, 0.328])
    assert_close("Dodson", [dod["sub500 outside, public inside"]["seen"], dod["public outside, sub500 inside"]["seen"],
                            dod["sub500 alone"]["seen"]], [0.004, 0.922, 0.962])
    assert max(v["unseen"] for k, v in dod.items() if "outside" in k) <= 0.002

    W, H = FULL_W, 1.9                                   # fixed canvas (printed height was 1.92 in)
    fig = plt.figure(figsize=(W, H))
    y_key = H - 0.02                                     # the key, then one baseline for the panel titles
    y_title = H - 0.36
    bot = 0.33
    top_bc = y_title - 0.07                              # axes tops of (b) and (c)
    top_a = top_bc                                       # same axes top everywhere; (a)'s model names sit above
    # (a) by hand-over bin: one point per bin, at the bin centre; the ticks mark the bin edges
    xa, wa, ga_ = 0.4, 0.7, 0.08
    for j, (m, s, title) in enumerate(PANELS):
        ax = fig.add_axes([(xa + j * (wa + ga_)) / W, bot / H, wa / W, (top_a - 0.27 - bot) / H])
        for arm, kw in (("unseen", unseen_kw(marker="s")), ("seen", seen_kw(marker="s"))):
            bins = ho["models"][m][s][arm]["bins"]
            xs = [i for i, (n, p) in enumerate(bins) if n and n >= MIN_N]
            ys = [bins[i][1] for i in xs]
            ax.plot(xs, ys, zorder=4 if arm == "seen" else 3, **kw)
            rec["a"][f"{m}|{s}|{arm}"] = {"bins": [BIN_LABELS[i] for i in xs], "lands": ys,
                                           "n": [bins[i][0] for i in xs]}
        ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.05, 1.05)
        ax.set_xticks([0.5, 1.5, 2.5, 3.5]); ax.set_xticklabels([".5", ".7", ".8", ".9"])
        ax.set_yticks([0, 0.5, 1])
        if j == 0:
            ax.set_ylabel("lands")
        else:
            ax.set_yticklabels([])
        ax.set_title(title, fontsize=TEXT_FS, pad=2.5, linespacing=1.0)
        ax.tick_params(length=2, width=0.6, pad=1.5)
    fig.text((xa + (3 * wa + 2 * ga_) / 2) / W, 0.03 / H, "hand-over $d_1/d_2$ (bin edges)", ha="center",
             va="bottom", fontsize=LABEL_FS)
    lead_text(fig, 0.02 / W, y_title / H, "a", "landing by hand-over state", fontsize=TITLE_FS, va="baseline")

    # (b) fixed hand-over
    xb, wb = 3.0, 0.82
    ax = fig.add_axes([xb / W, bot / H, wb / W, (top_bc - 0.27 - bot) / H])
    ss = [1.0, 0.5, 0.2]
    for key, kwf in ((testk, unseen_kw), (seenk, seen_kw)):
        for net, mk in (("public", "o"), ("sub2000", "s")):
            ax.plot(ss, [fix[key][f"{s:g}"][net] for s in ss], zorder=4, **kwf(marker=mk))
    swap_axis(ax, label=True, ticks=(1, 0.5, 0.2), lim=(1.3, 0.16))
    ax.set_ylim(-0.05, 1.05); ax.set_yticks([0, 0.5, 1])
    ax.set_ylabel("lands", labelpad=1)
    ax.xaxis.labelpad = 1
    ax.tick_params(length=2, width=0.6)
    lead_text(fig, (xb - 0.32) / W, y_title / H, "b", "fixed hand-over", fontsize=TITLE_FS, va="baseline")

    # (c) Dodson et al.: a dot plot, one row per sampler, named on the left
    xc, wc = 4.72, 0.7
    ax = fig.add_axes([xc / W, bot / H, wc / W, (top_bc - 0.27 - bot) / H])
    rows = [("sub500 alone", "500 net alone"), ("public alone", "public net alone"),
            ("sub500 outside, public inside", "500 out, public in"),
            ("public outside, sub500 inside", "public out, 500 in")]
    for k, (key, lab) in enumerate(rows):
        y = len(rows) - 1 - k
        ax.plot([dod[key]["unseen"]], [y], zorder=3,
                **{q: v for q, v in unseen_kw(marker="o", ms=3.4).items() if q != "ls"}, ls="none")
        ax.plot([dod[key]["seen"]], [y], zorder=4, **{q: v for q, v in seen_kw(marker="o", ms=3.4).items()
                                                       if q != "ls"}, ls="none")
        ax.axhline(y, color="#ededed", lw=0.5, zorder=0)
    ax.axvline(0, color=ZERO, lw=0.5, zorder=0)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([lab for _, lab in rows][::-1])
    ax.tick_params(axis="y", length=0, pad=3)
    ax.spines["left"].set_visible(False)
    ax.set_ylim(-0.5, len(rows) - 0.5)
    ax.set_xlim(-0.08, 1.08); ax.set_xticks([0, 0.5, 1]); ax.set_xticklabels(["0", "0.5", "1"])
    ax.set_xlabel("copies")
    ax.xaxis.labelpad = 1
    ax.tick_params(axis="x", length=2, width=0.6)
    lead_text(fig, (xc - 0.86) / W, y_title / H, "c", "model exchange", fontsize=TITLE_FS, va="baseline")

    legend_strip(fig, [Line2D([], [], **seen_kw()), Line2D([], [], **unseen_kw()),
                       Line2D([], [], color="#444444", marker="s", ls="none", ms=3.2),
                       Line2D([], [], color="#444444", marker="o", ls="none", ms=3.2)],
                 ["seen (training images)", "unseen (held-out images)", "(b) 2000-image net", "(b) public net"],
                 y_top=y_key, handlelength=2.0, columnspacing=1.2)
    save_fixed(fig, OUT)
    OUT.with_suffix(".json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
