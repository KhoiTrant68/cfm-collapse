"""Appendix figures of paper B (paper_mechanism/), and the helpers its other figure scripts share.

    PYTHONPATH=. python scripts/figures/make_paperB_figures.py [heun image_training image_class]
    (FIGOUT=<dir> writes elsewhere than paper_mechanism/figures, for previews.)

    fig_heun.pdf            Heun step weights, the contraction threshold, certificate coverage.
    fig_image_training.pdf  CIFAR-10 completions at every checkpoint.
    fig_image_class.pdf     class-conditional CIFAR-10.

The figures of the main text are drawn by scripts/figures/make_paperB_figures_v2.py. Every measured number and
every image is read from results/; nothing is typed in. Needs numpy and matplotlib only (no pandas, no torch).
"""
from __future__ import annotations

import csv
import glob
import os
import sys
from pathlib import Path

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from scripts.figures.figstyle import COLORS, FULL_W, OI, panel_title

R = Path("results")
OUT = Path(os.environ.get("FIGOUT", "paper_mechanism/figures"))   # FIGOUT=<dir> for previews
EXP1 = R / "exp1"
EXP3 = R / "exp3"

LEARNED, ATOM = COLORS["learned"], COLORS["atom"]
GREY = "#6E6E6E"
LIGHT = "#BDBDBD"
STEPS = {18: "#222222", 36: OI["green"], 64: OI["purple"]}   # colour of each sampler step count
N_ROWS, N_COLS = 4, 9        # cells of every saved grid_it*.png of EXP-3


# --------------------------------------------------------------------------- helpers
def save(fig, name: str, pad: float = 0.015, dpi: int = 300, **kw) -> None:
    """Fixed canvas, no tight bbox (redraw of 2026-12-05): the figure prints at its drawn size."""
    from scripts.figures.figstyle_paperB import save_fixed
    save_fixed(fig, OUT / name, dpi=dpi)


def axes_in(fig, x, y, w, h, **kw):
    """An axis placed in inches from the lower-left corner of the figure."""
    W, H = fig.get_size_inches()
    return fig.add_axes([x / W, y / H, w / W, h / H], **kw)


def figtitle(fig, x: float, y: float, letter: str, text: str = "", fs: float = 8.5):
    """'(a) takeaway' at figure coordinates (inches from the lower left): the letter bold, the text regular."""
    from matplotlib.text import Annotation
    W, H = fig.get_size_inches()
    t1 = fig.text(x / W, y / H, f"({letter})", fontweight="bold", fontsize=fs, ha="left", va="bottom")
    if text:
        fig.add_artist(Annotation(" " + text, xy=(1, 0), xycoords=t1, ha="left", va="bottom", fontsize=fs))
    return t1


def label(ax, x, y, text, color, ha="left", va="center", dx=3.0, dy=0.0, fs=7.0, **kw):
    """Direct label of a line, in its own colour."""
    return ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                       color=color, fontsize=fs, **kw)


def blank(ax) -> None:
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)


def tile(ax, img, frame=None, lw=1.0) -> None:
    """An image with a thin frame of the given colour (no frame if None)."""
    ax.imshow(img, interpolation="nearest")
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(frame is not None)
        if frame is not None:
            s.set_color(frame); s.set_linewidth(lw)


def read_csv(path) -> dict[str, np.ndarray]:
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for k in rows[0]:
        vals = [r[k] for r in rows]
        try:
            out[k] = np.array([float(v) if v != "" else np.nan for v in vals])
        except ValueError:
            out[k] = np.array(vals)
    return out


def seed_mean(pattern: str, group: str, col: str):
    """Mean and population SD across the five seeds, per iteration."""
    files = sorted(glob.glob(pattern))
    assert len(files) == 5, pattern
    per = []
    for f in files:
        d = read_csv(f)
        keep = d["group"] == group
        per.append(dict(zip(d["iter"][keep].astype(int), d[col][keep])))
    its = sorted(set.intersection(*(set(p) for p in per)))
    v = np.array([[p[i] for i in its] for p in per])
    return np.array(its, float), v.mean(0), v.std(0)


def band(ax, x, m, sd, color, ls="-", marker="o", ms=3.0, lw=1.4, alpha=0.15):
    ax.plot(x, m, color=color, ls=ls, marker=marker, ms=ms, lw=lw, mec="white", mew=0.4)
    ax.fill_between(x, m - sd, m + sd, color=color, alpha=alpha, lw=0)


def _runs(mask: np.ndarray, min_len: int) -> list[tuple[int, int]]:
    """Maximal runs of True at least ``min_len`` long, as (start, stop)."""
    out, start = [], None
    for i, v in enumerate(np.append(mask, False)):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= min_len:
                out.append((start, i))
            start = None
    return out


def cells(path: Path) -> list[list[np.ndarray]]:
    """Cut a saved grid into its N_ROWS x N_COLS cells, frames included."""
    img = mpimg.imread(path)[..., :3]
    dark = (img < 0.98).any(axis=-1)                       # anything that is not paper
    rows = _runs(dark.sum(axis=1) > 50, 60)
    assert len(rows) == N_ROWS, f"{path}: found {len(rows)} cell rows, expected {N_ROWS}"
    grid = []
    for (a, b) in rows:
        cols = _runs(dark[a:b].sum(axis=0) > 0, 60)
        assert len(cols) == N_COLS, f"{path}: found {len(cols)} cell columns in a row"
        grid.append([img[a:b, c:d] for (c, d) in cols])
    return grid


def frac_q(z):
    return z["d1"] / z["d2"]


# --------------------------------------------------------------------------- Heun
def _rhocrit(r):
    r = np.asarray(r, float)
    return np.where(r >= 0.5, 1.0, (np.sqrt(1 + 8 * r / (1 - r)) - 1) / 2)


def fig_heun():
    W, H = FULL_W, 1.86                                    # fixed canvas (printed height was 1.88 in)
    fig = plt.figure(figsize=(W, H))
    yb = 0.34
    top = H - 0.4                                          # the key of (b, c), then the panel titles
    pw, lefts = 1.33, (0.42, 2.25, 4.1)
    axes = [axes_in(fig, x, yb, pw, top - yb) for x in lefts]
    r = np.linspace(0.2, 0.95, 400)
    kap, th = (1 - r) * (2 * r - 1) / (2 * r), (1 - r) / (2 * r)
    fs, lw, ms = 7.0, 1.2, 3.0
    ax = axes[0]
    ax.axvspan(0.2, 0.5, color=LEARNED, alpha=0.07, lw=0)
    ax.axhline(0, color=GREY, lw=0.5, zorder=1)
    for y, c, lab in ((r, GREY, r"$r$ on $x_k$"), (kap, LEARNED, r"$\kappa$ on $D_k$"),
                      (th, ATOM, r"$\bar\kappa$ on $\tilde D_k$")):
        ax.plot(r, y, color=c, lw=lw)
    label(ax, 0.95, 0.95, r"$r$ on $x_k$", GREY, ha="right", dx=0, dy=6, va="bottom", fs=fs)
    label(ax, 0.62, ((1 - 0.62) * (2 * 0.62 - 1) / 1.24), r"$\kappa$ on $D_k$", LEARNED, dx=0, dy=-4,
          va="top", fs=fs)
    label(ax, 0.29, (1 - 0.29) / 0.58, r"$\bar\kappa$ on $\tilde D_k$", ATOM, dx=4, dy=2, fs=fs)
    ax.text(0.40, 1.88, "extrapolates\n" + r"($\kappa<0$)", ha="center", va="center", fontsize=fs,   # off the curve
            color=LEARNED, linespacing=1.0)
    ax.set_xlim(0.2, 0.95); ax.set_ylim(-1.0, 2.2); ax.set_yticks([-1, 0, 1, 2])
    ax.set_xticks([0.25, 0.5, 0.75])
    ax.set_xlabel(r"step ratio $r=\sigma_{k+1}/\sigma_k$"); ax.set_ylabel("weight in a Heun step")
    panel_title(ax, "a", "short steps extrapolate")

    ax = axes[1]
    ax.fill_between(r, 0, _rhocrit(r), color=GREY, alpha=0.10, lw=0)
    ax.plot(r, _rhocrit(r), color=ATOM, lw=lw)
    # the two regions are named where no measured curve runs: c_k >= 1 above the line on the left,
    # c_k < 1 inside the shaded region on the right
    ax.text(0.207, 0.70, r"$c_k\geq1$", fontsize=fs, color=ATOM, ha="left", va="center")
    ax.text(0.94, 0.45, "$c_k<1$", fontsize=fs, color=ATOM, ha="right", va="center")
    for S, c in STEPS.items():
        z = np.load(R / f"n3_steps_20261117/s{S}/sub500/q_per_sample.npz")
        on = frac_q(z) < 1 / 3
        rk = z["sigma"][1:] / z["sigma"][:-1]
        rt = np.median((z["errt"][:, :-1] / z["nt1"][:, :-1])[on], axis=0)
        ax.plot(rk, rt, color=c, lw=0.6, alpha=0.6)
        ax.plot(rk, rt, ls="none", marker="o", ms=ms, color=c, zorder=3, mec="white", mew=0.3)
    ax.set_xlim(0.2, 0.95); ax.set_ylim(0, 1.08)
    ax.set_xticks([0.25, 0.5, 0.75])
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_xlabel(r"step ratio $r_k$"); ax.set_ylabel(r"$\varrho$ at the predictor (median)")
    panel_title(ax, "b", r"contracts below $\varrho_{\rm crit}(r)$")

    ax = axes[2]
    # (c) as the share that FAILS, c_k >= 1, on a log scale (figure audit 2026-12-06): on the share
    # that certifies, 36 and 64 steps both sat on the 100% line and hid each other; failures of one
    # to four samples out of about 960 now show, with 0 on a floor row below the log axis.
    ends = {}
    sty = {18: "-", 36: (0, (4, 2)), 64: (0, (1, 1.2))}
    FLOOR = 0.03
    for S, c in STEPS.items():
        z = np.load(R / f"n3_steps_20261117/s{S}/sub500/q_per_sample.npz")
        on = frac_q(z) < 1 / 3; sg = z["sigma"]; rk = sg[1:] / sg[:-1]
        rho = np.maximum(z["err"][:, :-1] / z["n1"][:, :-1], z["errt"][:, :-1] / z["nt1"][:, :-1])
        ka, th_ = np.abs((1 - rk) * (2 * rk - 1) / (2 * rk)), (1 - rk) / (2 * rk)
        ck = rk + ka * rho + th_ * rho * (rk + (1 - rk) * rho)
        v = 100 * (ck[on] >= 1).mean(0)
        vp = np.where(v > 0, v, FLOOR)
        ax.plot(sg[:-1], vp, color=c, lw=lw, ls=sty[S])
        # markers only where some sample fails; the floor row is the line alone
        ax.plot(sg[:-1][v > 0], v[v > 0], ls="none", color=c, marker="o", ms=ms, mec="white", mew=0.3)
        ends[S] = (sg[:-1], v)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(100, 0.0015); ax.set_ylim(0.02, 180)
    ax.set_xticks([100, 1, 0.01]); ax.set_xticklabels(["100", "1", "0.01"]); ax.minorticks_off()
    ax.set_yticks([FLOOR, 0.1, 1, 10, 100]); ax.set_yticklabels(["0", "0.1", "1", "10", "100"])
    ax.axhspan(0.02, 0.05, color="0.93", lw=0, zorder=0)
    ax.set_xlabel(r"noise level $\sigma_k$"); ax.set_ylabel(r"samples with $c_k\geq1$ (%)")  # on-atom: caption
    panel_title(ax, "c", "more steps certify")
    # One key for the step counts of (b) and (c), above the two panels (the direct labels sat on the data).
    hs = [Line2D([], [], color=STEPS[S], lw=lw, ls=sty[S], marker="o", ms=ms, mec="white", mew=0.3)
          for S in STEPS]
    from scripts.figures.figstyle_paperB import legend_strip
    legend_strip(fig, hs, [f"{S} steps" for S in STEPS], y_top=H - 0.02,
                 x_center=(lefts[1] + lefts[2] + pw) / 2, handlelength=2.4, columnspacing=1.8)
    save(fig, "fig_heun.pdf")


# --------------------------------------------------------------------------- appendix: image grids
def fig_image_training():
    """Two conditions stacked (one block each) so the tiles stay readable at print size."""
    iters = (500, 2000, 8000, 20000, 40000, 60000)
    run = "exp3_cifar_ddpm_h0"
    sheets = {it: cells(EXP3 / run / "figures" / f"grid_it{it}.png") for it in iters}
    met = read_csv(EXP3 / run / "raw" / "metrics.csv")
    tr = dict(zip(met["iter"].astype(int), met["trace_cov_mean"]))
    conds, comp = (0, 2), (1, 2, 3, 4, 5, 6)
    # Round-2 restyle: drawn at its printed size (0.78 textwidth after the tight crop), so the 7 pt text
    # is 7 pt on paper; one header row for both blocks (the second block repeated it); row labels as in
    # fig_collapse ("tr 179"); frames as in fig_collapse (grey observed, vermillion completions, black
    # training image).
    s, g, gb, hd = 0.53, 0.025, 0.14, 0.2
    fs = 7.0
    nb = 1 + len(comp) + 1
    x0 = 0.62                                   # room for the row labels
    W = x0 + nb * s + (nb - 1) * g + 0.12 + 0.02
    bh = len(iters) * (s + g)                   # height of one block of rows
    H = hd + len(conds) * bh + (len(conds) - 1) * gb
    fig = plt.figure(figsize=(W, H))
    xs = [x0] + [x0 + s + 0.06 + j * (s + g) for j in range(len(comp))]
    xs.append(xs[-1] + s + 0.06)
    yh = H - hd + 0.03
    fig.text((xs[0] + s / 2) / W, yh / H, "observed", ha="center", va="bottom", fontsize=fs)
    fig.text((xs[1] + xs[len(comp)] + s) / 2 / W, yh / H, "six completions", ha="center",
             va="bottom", fontsize=fs)
    fig.text((xs[-1] + s / 2) / W, yh / H, "training image", ha="center", va="bottom", fontsize=fs)
    fig.text((x0 - 0.06) / W, yh / H, "iteration", ha="right", va="bottom", fontsize=fs)
    for b, cond in enumerate(conds):
        ytop = H - hd - b * (bh + gb) - s       # y of the first row of this block
        for r, it in enumerate(iters):
            y = ytop - r * (s + g)
            row = sheets[it][cond]
            imgs = [row[0]] + [row[c] for c in comp] + [row[7]]
            for j, (xx, im) in enumerate(zip(xs, imgs)):
                fr = LIGHT if j == 0 else (ATOM if j == len(imgs) - 1 else LEARNED)
                tile(axes_in(fig, xx, y, s, s), im, fr, 1.0)
            fig.text((x0 - 0.06) / W, (y + s / 2) / H, f"{it:,}".replace(",", r"$\,$") + "\n"
                     + f"tr {tr[it]:.3g}", ha="right", va="center", fontsize=fs, linespacing=1.0)
    save(fig, "fig_image_training.pdf", dpi=300)


def fig_image_class():
    runs = {0.0: "exp3_cifar_class_h0", 0.4: "exp3_cifar_class_h0p4"}
    met = {h: read_csv(EXP3 / r / "raw" / "metrics.csv") for h, r in runs.items()}
    for m in met.values():
        o = np.argsort(m["iter"])
        for k in m:
            m[k] = m[k][o]
    pop = float(met[0.0]["trace_cov_kernel_mean"][0])
    conds, comp = (0, 1, 2, 3), (1, 2, 3, 4, 5, 6)
    # Round-2 restyle. Both models are learned networks, so both are vermillion (blue is the exact field
    # in every figure): h=0 thick with circles, h=0.4 thin with squares (as public / 1000-image model in
    # fig_swap), and every completion frame is vermillion as in fig_collapse. The reference line is grey
    # and labelled where no curve runs. Panel (a) spans the height of the grids, and the grids end at the
    # printed width, so nothing is rescaled when the figure is set at \textwidth.
    W = FULL_W
    s, g, gx, gb = 0.345, 0.02, 0.05, 0.1         # fits the printed height of 3.35 in
    fs = 7.0
    hd = 0.3                                    # header row above the grids
    H = hd + 2 * len(conds) * (s + g) - g + gb + 0.04
    fig = plt.figure(figsize=(W, H))
    x_end = W - 0.04
    x0 = x_end - (2 * s + 2 * gx + len(comp) * s + (len(comp) - 1) * g)
    xs = [x0] + [x0 + s + gx + j * (s + g) for j in range(len(comp))]
    xs.append(xs[-1] + s + gx)
    ytop = H - hd - s
    # (a) trace against iteration
    hsty = {0.0: dict(lw=1.6, marker="o", ms=3.5, mec="white", mew=0.4),
            0.4: dict(lw=0.9, marker="s", ms=3.2, mfc="white", mec=LEARNED, mew=0.9)}
    # (a) as tall as the (b) block (audit 2026-12-03: the full-height panel was sparse)
    y_ax = ytop - (len(conds) - 1) * (s + g)
    ax = axes_in(fig, 0.6, y_ax, x0 - 0.52 - 0.6, ytop + s - y_ax)
    ax.axhline(pop, color=GREY, ls="--", lw=1.0)
    ax.annotate(f"within-class scatter {pop:.0f}", (7.0e4, pop), xytext=(0, 2.5), textcoords="offset points",
                fontsize=fs, color=GREY, va="bottom", ha="right")
    for h, m in met.items():
        ax.plot(m["iter"], m["trace_cov_mean"], color=LEARNED, **hsty[h])
        # labelled at the first checkpoint, where the two curves are far apart (they meet at the last)
        label(ax, m["iter"][0], m["trace_cov_mean"][0], f"$h={h:g}$", LEARNED, dx=6 if h == 0.4 else 0,
              dy=0 if h == 0.4 else -6, va="center" if h == 0.4 else "top", fs=fs)
    ax.set_xscale("log"); ax.set_ylim(0, 1100)
    ax.set_xlabel("training iteration"); ax.set_ylabel("trace of covariance\nof completions", linespacing=0.95)
    panel_title(ax, "a", "variance stays high")
    # (b, c) grids at 60000
    for b, (h, run) in enumerate(runs.items()):
        sheet = cells(EXP3 / run / "figures" / "grid_it60000.png")
        for r, cond in enumerate(conds):
            y = ytop - (b * len(conds) + r) * (s + g) - b * gb
            row = sheet[cond]
            imgs = [row[0]] + [row[c] for c in comp] + [row[7]]
            for j, (xx, im) in enumerate(zip(xs, imgs)):
                fr = LIGHT if j == 0 else (ATOM if j == len(imgs) - 1 else LEARNED)
                tile(axes_in(fig, xx, y, s, s), im, fr, 1.0)
            if r == 0:
                fig.text((x0 - 0.08) / W, (y + s) / H, f"({'bc'[b]})", fontweight="bold", ha="right",
                         va="top", fontsize=plt.rcParams["axes.titlesize"])
                fig.text((x0 - 0.08) / W, (y + s / 2 - (len(conds) - 1) * (s + g) / 2 - 0.05) / H,
                         f"$h={h:g}$", ha="right", va="center", fontsize=fs, color="#222222", rotation=90)
    yh = ytop + s + 0.04
    fig.text((xs[0] + s / 2) / W, yh / H, "observed", ha="center", va="bottom", fontsize=fs)
    fig.text((xs[1] + xs[len(comp)] + s) / 2 / W, yh / H, "six completions at iteration 60$\\,$000",
             ha="center", va="bottom", fontsize=fs)
    fig.text((xs[-1] + s / 2) / W, yh / H, "true\nimage", ha="center", va="bottom", fontsize=fs,
             linespacing=0.9)
    save(fig, "fig_image_class.pdf", dpi=300)


FIGURES = {"heun": fig_heun, "image_training": fig_image_training, "image_class": fig_image_class}

if __name__ == "__main__":
    from scripts.figures.figstyle_paperB import use_paperB_style
    use_paperB_style()
    for name in (sys.argv[1:] or FIGURES):
        FIGURES[name]()
