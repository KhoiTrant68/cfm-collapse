"""Figure fig:seen-unseen of paper B (and its appendix version fig:seen-unseen-all): the held-out test.

    PYTHONPATH=. python scripts/figures/make_seen_unseen_figure.py

For each model, the two swap readouts against the swap level s, with the exact field built from the model's
training images (seen, solid, filled markers) and from as many images it never saw (unseen, dashed, hollow),
and below each readout the paired seen-minus-unseen difference with its 95% paired bootstrap band:

  =L       share of net->exact endpoints (network above s, exact field at and below s) that are the reference
           image nearest to the network's own sample;
  landing  share of exact->net endpoints (exact field above s, network at and below s) on a reference image,
           d1/d2 < 1/3 (the copy share of the hybrid sampler of Bertrand et al. at t = 1/(1+s)).

Data, the runs of Table tab:seen-unseen (latent seed 0, 500 latents):
  results/paperB_20261201/{e2_<m>_seed0 | e1_public_seen1000, e1_<m>_unseen}/swap_per_sample.npz, read with
      scripts/mechanism/paperB_seen_unseen_stats.load (seen arm of the public model: 1000 training images per
      class, fold 0 = results/paperB_20261203/public_fold0; unseen: the CIFAR-10 test set);
  results/paperB_20261203/SEEN_UNSEEN_STATS.json  =L per s, seen, unseen, difference and paired 95% interval
      (B = 4000), and the half-landing levels; drawn as stored.
The landing difference and its interval are computed here with the same paired bootstrap over latents
(B = 4000, its own seed). Asserts: every =L, difference and interval at s = 1 and 5 and every half-landing level
equals Table tab:seen-unseen; the landing shares equal results/paperB_e6_20261203/bertrand_axis.json, which the
text quotes; =L recomputed from the per-sample files equals the stored JSON.

Writes paper_mechanism/figures/fig_seen_unseen.pdf (500-image runs, 2000-image and public model) and
fig_seen_unseen_all.pdf (adds the 1000-image model), plus fig_seen_unseen.json with every plotted value.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from scripts.figures.figstyle import FULL_W
from scripts.figures.figstyle_paperB import (BAND, DIFF, LABEL_FS, LW, SWAP_LEVELS, ZERO, assert_close, legend_strip,
                                             save_fixed, seen_kw, swap_axis, unseen_kw, use_paperB_style)
from scripts.mechanism.paperB_seen_unseen_stats import RATIO, eqL, load

STATS = Path("results/paperB_20261203/SEEN_UNSEEN_STATS.json")
BERTRAND = Path("results/paperB_e6_20261203/bertrand_axis.json")
OUT = Path("paper_mechanism/figures")
B, SEED = 4000, 20261204
TITLE = {"sub500s0": "500 images, run 1", "sub500s1": "500 images, run 2", "sub2000": "2000 images",
         "sub1000": "1000 images, 0.5 Mimg", "public": "public (50 000)"}

# Table tab:seen-unseen as printed: =L at s=1 and s=5 (seen, unseen, diff, CI), half-landing (seen, unseen;
# 5.0 stands for "from every swap level", printed ">= 5").
TABLE = {
    "sub500s0": {1: (0.996, 0.898, 0.098, 0.074, 0.126), 5: (0.926, 0.446, 0.480, 0.430, 0.528), "half": (5.0, 0.15)},
    "sub500s1": {1: (0.996, 0.860, 0.136, 0.104, 0.168), 5: (0.936, 0.444, 0.492, 0.448, 0.536), "half": (5.0, 0.14)},
    "sub2000": {1: (0.934, 0.808, 0.126, 0.084, 0.166), 5: (0.558, 0.294, 0.264, 0.206, 0.320), "half": (5.0, 0.23)},
    "sub1000": {1: (0.880, 0.914, -0.034, -0.070, 0.000), 5: (0.492, 0.510, -0.018, -0.078, 0.038), "half": (1.33, 0.39)},
    "public": {1: (0.900, 0.896, 0.004, -0.034, 0.042), 5: (0.384, 0.396, -0.012, -0.072, 0.046), "half": (0.56, 0.56)},
}


def landing(z, s):
    return (z[f"exact2net@{s:g}:d1"] / z[f"exact2net@{s:g}:d2"] < RATIO).astype(float)


def model_values(m, stats, rng):
    a, b = load(m, "seen"), load(m, "unseen")
    assert np.array_equal(a["label"], b["label"])
    swaps = np.asarray(a["swap_sigmas"], float)
    assert np.allclose(swaps, SWAP_LEVELS)
    st = stats["models"][m]
    n = len(a["label"])
    idx = rng.integers(0, n, size=(B, n))
    out = {"s": swaps.tolist(), "eqL": {"seen": [], "unseen": [], "diff": [], "lo": [], "hi": []},
           "land": {"seen": [], "unseen": [], "diff": [], "lo": [], "hi": []}}
    for s, e in zip(swaps, st["eqL"]):
        assert abs(e["s"] - s) < 1e-9
        assert_close(f"{m} =L s={s:g} recomputed vs SEEN_UNSEEN_STATS.json",
                     [eqL(a, s).mean(), eqL(b, s).mean()], [e["seen"], e["unseen"]], 1e-9)
        for k, v in (("seen", e["seen"]), ("unseen", e["unseen"]), ("diff", e["diff"]), ("lo", e["ci"][0]),
                     ("hi", e["ci"][1])):
            out["eqL"][k].append(v)
        la, lb = landing(a, s), landing(b, s)
        bd = la[idx].mean(1) - lb[idx].mean(1)
        lo, hi = np.percentile(bd, [2.5, 97.5])
        for k, v in (("seen", la.mean()), ("unseen", lb.mean()), ("diff", la.mean() - lb.mean()), ("lo", lo),
                     ("hi", hi)):
            out["land"][k].append(float(v))
    # --- the plotted values are the printed ones
    t = TABLE[m]
    for s in (1, 5):
        j = list(swaps).index(float(s))
        e = out["eqL"]
        assert_close(f"{m} =L s={s} vs tab:seen-unseen", [e["seen"][j], e["unseen"][j], e["diff"][j], e["lo"][j],
                                                          e["hi"][j]], t[s])
    hl = st["landing"]["1/3|nominal"]
    half = [hl["seen"][0], hl["unseen"][0]]
    assert_close(f"{m} half-landing vs tab:seen-unseen", half, t["half"], 0.005 + 1e-9)
    if t["half"][0] == 5.0:
        assert hl["seen"][1] == ">="
    out["half_land"] = half
    return out


def draw(models, values, fname, height):
    """Fixed canvas FULL_W x height (no tight bbox), inch layout: the key on top, one column per model, the rows
    =L, its difference, landing, its difference; one x label under the grid."""
    nc = len(models)
    W, H = FULL_W, height
    fig = plt.figure(figsize=(W, H))
    xl, xr, wg = 0.55, 0.06, 0.1                       # left margin (row labels), right margin, column gap
    pw = (W - xl - xr - (nc - 1) * wg) / nc
    ytop, ybot = H - 0.37, 0.33                        # under the key and the column heads; above the x label
    ratios, gaps = [1.0, 0.62, 1.0, 0.62], [0.05, 0.12, 0.05]
    unit = (ytop - ybot - sum(gaps)) / sum(ratios)
    row_y, y = [], ytop
    for r, hr in enumerate(ratios):
        y -= hr * unit
        row_y.append((y, hr * unit))
        if r < 3:
            y -= gaps[r]
    rows = [("eqL", False), ("eqL", True), ("land", False), ("land", True)]
    ylab = ["$=$L", "seen $-$\nunseen", "landing", "seen $-$\nunseen"]
    ylim = [(0.2, 1.04), (-0.14, 0.62), (-0.04, 1.04), (-0.14, 1.1)]
    yt = [[0.25, 0.5, 0.75, 1.0], [0, 0.25, 0.5], [0, 0.5, 1.0], [0, 0.5, 1.0]]
    for c, m in enumerate(models):
        v = values[m]
        s = np.array(v["s"])
        for r, (key, is_diff) in enumerate(rows):
            y0, hh = row_y[r]
            ax = fig.add_axes([(xl + c * (pw + wg)) / W, y0 / H, pw / W, hh / H])
            d = v[key]
            if is_diff:
                ax.axhline(0, color=ZERO, lw=0.5, zorder=1)
                ax.fill_between(s, d["lo"], d["hi"], color=BAND, lw=0, zorder=2)
                mk = "o" if key == "eqL" else "s"
                ax.plot(s, d["diff"], color=DIFF, lw=LW, marker=mk, ms=3.0, zorder=3)
            else:
                mk = "o" if key == "eqL" else "s"
                ax.plot(s, d["unseen"], zorder=3, **unseen_kw(marker=mk))
                ax.plot(s, d["seen"], zorder=4, **seen_kw(marker=mk))
            swap_axis(ax, label=False)
            if key == "land" and not is_diff:
                ax.axhline(0.5, color="#e3e3e3", lw=0.5, zorder=0)   # half-landing reference
            ax.set_ylim(*ylim[r])
            ax.set_yticks(yt[r])
            if c == 0:
                ax.set_ylabel(ylab[r], linespacing=0.95)
            else:
                ax.set_yticklabels([])
            if r < 3:
                ax.set_xticklabels([])
            if r == 0:
                ax.set_title(TITLE[m], fontsize=LABEL_FS, pad=3)
    for ax in fig.axes:
        ax.tick_params(length=2.2, width=0.6)
    fig.text((xl + (W - xl - xr) / 2) / W, 0.03 / H, r"swap level $s$ (sampling runs left to right)",
             ha="center", va="bottom", fontsize=LABEL_FS)
    handles = [Line2D([], [], **seen_kw()), Line2D([], [], **unseen_kw()),
               (Patch(color=BAND, lw=0), Line2D([], [], color=DIFF, lw=LW, marker="o", ms=3.0))]
    labels = ["seen (exact field from the training images)", "unseen (held-out images)",
              "seen $-$ unseen, paired 95% band"]
    legend_strip(fig, handles, labels, y_top=H - 0.02, x_center=W / 2, handlelength=2.0,
                 columnspacing=0.8)
    save_fixed(fig, OUT / fname)


def main():
    use_paperB_style()
    stats = json.loads(STATS.read_text(encoding="utf-8"))
    bert = json.loads(BERTRAND.read_text(encoding="utf-8"))
    rng = np.random.default_rng(SEED)
    order = ["sub500s0", "sub500s1", "sub2000", "sub1000", "public"]
    values = {m: model_values(m, stats, rng) for m in order}
    for m in ("public", "sub2000", "sub500s0"):              # landing = the numbers the text quotes
        for arm in ("seen", "unseen"):
            want = [bert[m][arm][f"{s:g}"] for s in values[m]["s"]]
            assert_close(f"{m} landing {arm} vs bertrand_axis.json", values[m]["land"][arm], want, 1e-9)
    draw(["sub500s0", "sub500s1", "sub2000", "public"], values, "fig_seen_unseen.pdf", 2.72)
    draw(order, values, "fig_seen_unseen_all.pdf", 2.72)
    (OUT / "fig_seen_unseen.json").write_text(json.dumps(values, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
