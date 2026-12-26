"""Figures of paper B (paper_mechanism/), second design, drawn at their printed widths.

    PYTHONPATH=. python scripts/figures/make_paperB_figures_v2.py [teaser mechanism landing collapse details]
    (FIGOUT=<dir> writes elsewhere than paper_mechanism/figures, for previews.)

Writes into paper_mechanism/figures (names as in paper_mechanism/main.tex):

  fig_teaser.pdf       Figure 1 (fig:intuition), "one latent, two clocks". One Gaussian latent sampled by the public
                       EDM model (never copies) and by a model trained on 500 images (copies). For each model, the
                       network's guess D_theta(x_k) and the exact field's guess m*(x_k) (the class posterior mean
                       over the training images, at the network's own state x_k) at the levels sigma_7..sigma_17
                       of the 18-step Heun schedule, then the output and its nearest training image. (The choice and
                       landing curves of the swaps, formerly below the tiles, are drawn only in fig_swap.pdf (b).)
  fig_mechanism.pdf    Figure 2 (fig:mechanism): 1-D flows
                       over the exact density p_t of four training points, for the exact field and two learned
                       fields x1hat = m* + rho_t (z - m*); the rho_t profiles; the distance to the training point.
  fig_collapse.pdf     Figure 3 (fig:collapse): EXP-1 variance
                       through training and CIFAR-10 completions through training. The label-smoothing panel
                       (generated against the kernel reference Cov_h) is no longer drawn.
  fig_landing.pdf      Figure 5 (fig:landing): rho along EDM trajectories by outcome
                       and model; the late contraction per sample; AUCs at sigma >= 0.585 only (below, the
                       nearest-neighbour baseline is bookkeeping: D_theta at sigma = 0.002 is the sample).
  fig_collapse_details.pdf  Appendix (fig:collapse-details): the EXP-1 and CIFAR-10 panels moved out of the main text
                       (without the EXP-1 ratio to Cov_h, which is no longer drawn).
The appendix figures fig_heun, fig_image_training and fig_image_class are drawn by make_paperB_figures.py, and
fig_swap by make_swap_figure.py.

Data (every number and image drawn is read from these files, or computed here as stated):
  results/n3_strips_20261118/{public,sub500}.npz   x, D, m, end, y1, y2, rho, d1, d2, sigma (scripts/mechanism/n3_image_strips.py;
      same seed and classes for both models, so latent i is the same Gaussian draw in both files).
  results/n3_followup_20261111/swap_summary.json, results/n3_followup_sub500_20261111/swap_summary.json
      =L of net->exact and the off-atom share of exact->net, public and 500-image models.
  results/n3_rho_20261117/{sub500,public}/q_per_sample.npz, results/n3_rho2_20261118/sub2000/q_per_sample.npz
      err = |D - m*|, n1 = |x - y1|, d1, d2, dD (distance of D to its nearest training image), rhoA, radA (relative
      error and radial ratio anchored at the nearest training image of D), sigma.
  results/exp1/exp1_{cond,ext_sched,uncond}_seed*/raw/metrics.csv,
  results/exp3/exp3_cifar_ddpm_h0*/{raw/metrics.csv,figures/grid_it*.png}.
Computed here: rho = err / n1; the late contraction C = int_{0.002}^{0.585} (1 - rho) dlog(1/sigma) by the
trapezoidal rule on the sampler's levels (as in the paper); AUCs with the rank formula of
scripts/mechanism/n3_edm_memorization.auc; the toy flows of
Figure 2 by RK4 from the closed-form fields; whether an image tile "is" the output's nearest training image y1,
by the off-atom criterion applied to the tile v: |v - y1| < |v - y2| / 3, with y2 the output's second-nearest
training image.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from scripts.figures.figstyle import COLORS, FULL_W, OI, panel_title
from scripts.figures.figstyle_paperB import LEADER, TEXT_FS, legend_strip, save_fixed, use_paperB_style
from scripts.figures.make_paperB_figures import axes_in, blank, figtitle, frac_q, tile

try:
    from scripts.mechanism.n3_edm_memorization import auc
except (ImportError, OSError):  # that module imports torch; the figures only need this helper
    def auc(pos, neg):
        """P(pos > neg) + P(pos = neg)/2; a copy of scripts.mechanism.n3_edm_memorization.auc."""
        pos, neg = pos[np.isfinite(pos)], neg[np.isfinite(neg)]
        if len(pos) == 0 or len(neg) == 0:
            return float("nan")
        x = np.concatenate([pos, neg]); r = np.empty(len(x)); o = x.argsort(kind="mergesort")
        r[o] = np.arange(1, len(x) + 1)
        for v in np.unique(x):
            m = x == v
            r[m] = r[m].mean()
        return float((r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))

R = Path("results")
OUT = Path(os.environ.get("FIGOUT", "paper_mechanism/figures"))


def save(fig, name: str, dpi: int = 300, **_) -> None:
    """Fixed canvas (FULL_W wide), no tight bbox: the figure prints at 100%."""
    save_fixed(fig, OUT / name, dpi=dpi)


EXACT, LEARNED, ATOM = COLORS["exact"], COLORS["learned"], COLORS["atom"]
GREY = "#6E6E6E"
LIGHT = "#BDBDBD"
FAINT = "#E9E9E9"
COPY = "#222222"          # outcome "copies a training image" (on-atom): near-black
NEW = OI["vermillion"]    # outcome "new image" (off-atom)


# --------------------------------------------------------------------------- helpers
def rho_of(z):
    return z["err"] / z["n1"]


def late_contraction(z, k0: int = 11):
    """C = int (1 - rho) dlog(1/sigma) from sigma_k0 (= 0.585 on the 18-step schedule) to sigma_17 = 0.002."""
    rho, sg = rho_of(z), z["sigma"]
    inc = (1 - 0.5 * (rho[:, :-1] + rho[:, 1:])) * np.log(sg[:-1] / sg[1:])
    return inc[:, k0:].sum(1)


def _img(v):
    return np.clip((np.asarray(v, np.float32).reshape(3, 32, 32).transpose(1, 2, 0) + 1) / 2, 0, 1)


def on_image(v, y1, y2) -> bool:
    """The tile v counts as the training image y1 by the paper's off-atom criterion applied to v."""
    return float(np.linalg.norm(v - y1)) < float(np.linalg.norm(v - y2)) / 3


def framed(ax, img, color, lw=1.0):
    tile(ax, img, color, lw)


# --------------------------------------------------------------------------- Figure 1
def fig_teaser(i: int = 7, k0: int = 7):
    """One latent, two models.

    Tiles: rows D_theta(x_k) and m*(x_k) of results/n3_strips_20261118/{public,sub500}.npz for latent i at the
    levels k0..17 of the 18-step schedule, then the output and its nearest training image y1. Frames: vermillion
    (network) or blue (exact field), black where the tile is y1 by on_image(). The swap curves that were drawn
    below the tiles are in fig_swap.pdf (b) only."""
    zp = np.load(R / "n3_strips_20261118/public.npz")
    zs = np.load(R / "n3_strips_20261118/sub500.npz")
    sg = zp["sigma"]
    assert np.allclose(sg, zs["sigma"])
    ks = list(range(k0, len(sg)))                      # columns: the sampler's levels sigma_k0 ... 0.002
    nc = len(ks)

    W, H = FULL_W, 1.95                                 # fixed canvas (printed height was 1.96 in)
    fig = plt.figure(figsize=(W, H))
    s, g = 0.335, 0.03                                  # tile and gap (inches): uniform gaps on a fixed grid
    x0 = 0.92                                           # left edge of the first column
    xs = [x0 + j * (s + g) for j in range(nc)]
    xe = xs[-1] + s + 0.13                              # the last column: the output (sigma -> 0)
    cx = [x + s / 2 for x in xs]
    ytop = H - 0.17 - s                                 # rows, top to bottom: public D, m*; 500-image D, m*
    pair_gap = 0.155
    yrows = [ytop, ytop - (s + g), ytop - 2 * (s + g) - pair_gap, ytop - 3 * (s + g) - pair_gap]
    assert xe + s < W - 0.03 and yrows[3] - 0.13 > 0

    fs, lw_f = TEXT_FS, 1.0
    yh = ytop + s + 0.035                               # column heads: the noise level of each column
    for j, k in enumerate(ks):
        fig.text(cx[j] / W, yh / H, f"{sg[k]:.2g}", ha="center", va="bottom", fontsize=fs)
    fig.text((x0 - 0.06) / W, yh / H, r"noise level $\sigma$", ha="right", va="bottom", fontsize=fs)
    fig.text((xe + s / 2) / W, yh / H, "output", ha="center", va="bottom", fontsize=fs)

    models = ((zp, "public model", yrows[0], yrows[1]), (zs, "500 images", yrows[2], yrows[3]))
    for z, nm, yD, ym in models:
        y1 = z["y1"][i].astype(np.float32); y2 = z["y2"][i].astype(np.float32)
        for j, k in enumerate(ks):
            D = z["D"][i, k].astype(np.float32); m = z["m"][i, k].astype(np.float32)
            framed(axes_in(fig, xs[j], yD, s, s), _img(D), ATOM if on_image(D, y1, y2) else LEARNED, lw_f)
            framed(axes_in(fig, xs[j], ym, s, s), _img(m), ATOM if on_image(m, y1, y2) else EXACT, lw_f)
        end = z["end"][i].astype(np.float32)
        framed(axes_in(fig, xe, yD, s, s), _img(end), ATOM if on_image(end, y1, y2) else LEARNED, lw_f)
        framed(axes_in(fig, xe, ym, s, s), _img(y1), ATOM, lw_f)
        fig.text((x0 - 0.06) / W, (yD + s / 2) / H, "network\n" + r"$D_\theta(x)$", ha="right", va="center",
                 fontsize=fs, color=LEARNED, linespacing=1.0)
        fig.text((x0 - 0.06) / W, (ym + s / 2) / H, "exact field\n" + r"$m^\star(x)$", ha="right", va="center",
                 fontsize=fs, color=EXACT, linespacing=1.0)
        fig.text(0.07 / W, (ym + s + g / 2) / H, nm, ha="center", va="center", fontsize=plt.rcParams["axes.titlesize"],
                 fontweight="bold", rotation=90)
        q = float(z["d1"][i] / z["d2"][i])
        verdict = (rf"copy, $d_1/d_2={q:.2f}$" if q < 1 / 3 else rf"new image, $d_1/d_2={q:.2f}$")
        fig.text((xe + s) / W, (ym - 0.025) / H, verdict, ha="right", va="top", fontsize=fs,
                 color=COPY if q < 1 / 3 else NEW)

    # The choice/landing curves of the swaps that used to sit below the tiles are drawn only in
    # Figure fig:swap(b) (make_swap_figure.py), REVIEW.md 3.3 B-F2.
    save(fig, "fig_teaser.pdf", dpi=300)


# --------------------------------------------------------------------------- Figure 2 (toy mechanism)
AT4 = np.array([-2.1, -0.7, 0.7, 2.1])
P4 = np.array([0.12, 0.48, 0.28, 0.12])


def _m1d(z, t, atoms, p):
    lg = np.log(p)[None] - (z[:, None] - t * atoms[None]) ** 2 / (2 * (1 - t) ** 2)
    lg -= lg.max(1, keepdims=True); w = np.exp(lg); w /= w.sum(1, keepdims=True)
    return w @ atoms


def _run1d(F, z0, T=12.0, n=3000):
    """Integrate dz/dtau = F(z, t) in log time tau = -log(1-t) (the flow is dz/dt = F/(1-t)); RK4."""
    taus = np.linspace(0, T, n + 1); t = lambda s: 1 - np.exp(-s)  # noqa: E731
    z = z0.copy(); out = [z.copy()]
    for a, b in zip(taus[:-1], taus[1:]):
        h = b - a
        k1 = F(z, t(a)); k2 = F(z + h / 2 * k1, t(a + h / 2)); k3 = F(z + h / 2 * k2, t(a + h / 2)); k4 = F(z + h * k3, t(b))
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); out.append(z.copy())
    return 1 - np.exp(-taus), np.array(out)


def _toy_fields():
    """The three 1-D fields of the mechanism figure: the exact
    field (rho = 0) and learned fields x1hat = m* + rho_t (z - m*) with rho_t = 0.6 and 1 - rho_t = 0.6 (1-t)^(1/2).
    dz/dtau = F(z, t) in log time tau = -log(1 - t)."""
    return [
        ("exact", lambda t: 0.0 * t, lambda z, t: _m1d(z, t, AT4, P4) - z),
        ("rho06", lambda t: 0.6 + 0.0 * t, lambda z, t: 0.4 * (_m1d(z, t, AT4, P4) - z)),
        ("late", lambda t: 1 - 0.6 * np.sqrt(1 - t), lambda z, t: 0.6 * np.sqrt(1 - t) * (_m1d(z, t, AT4, P4) - z)),
    ]


def fig_mechanism():
    """(a-c) 1-D flows from 1500 sources over the exact density p_t (grey, normalised per time), with the output law
    at the bottom; (d) the relative error rho_t of the three fields; (e) the median distance (IQR shaded) of the
    trajectories to the training point their endpoint is nearest to. RK4 in log time (_run1d)."""
    from matplotlib.colors import LinearSegmentedColormap
    rng = np.random.default_rng(0)
    z0 = np.sort(rng.normal(size=1500))
    fields = _toy_fields()
    runs = {k: _run1d(F, z0) for k, _, F in fields}

    W, H = FULL_W, 2.58                               # fixed canvas (printed height was 2.60 in)
    fig = plt.figure(figsize=(W, H))
    cw, gap, xl = 1.12, 0.08, 0.04                    # unrolled column width, gap, left margin (inches)
    ytop_h, ymid_h, ybot_h = 0.22, 1.50, 0.34         # heights of the source, path and output rows
    ytp = H - 0.2 - ytop_h                            # 0.2 in above the source row for the panel titles
    ymid = ytp - ymid_h
    ybot = ymid - ybot_h
    xs = np.linspace(-3.4, 3.4, 600)
    # exact density p_t(x), normalised per row so that every tube keeps its contrast
    tg = np.linspace(0.0, 0.997, 420)
    sd = (1 - tg)[:, None]
    dens = (P4[None, None, :] * np.exp(-(xs[None, :, None] - tg[:, None, None] * AT4[None, None, :]) ** 2
                                        / (2 * sd[..., None] ** 2)) / sd[..., None]).sum(-1)
    dens /= dens.max(1, keepdims=True)
    cmap = LinearSegmentedColormap.from_list("bg", ["#FFFFFF", "#C4C4C4"])
    heads = {"exact": (r"exact field, $\varrho=0$", "copies", EXACT),
             "rho06": (r"learned, $\varrho_t=0.6$", "still copies", LEARNED),
             "late": (r"learned, $\varrho_t\to1$ late", "new samples", LEARNED)}
    for c, (key, _, _) in enumerate(fields):
        ts, P = runs[key]
        end = P[-1]
        x = xl + c * (cw + gap)
        col = heads[key][2]
        top = axes_in(fig, x, ytp, cw, ytop_h); mid = axes_in(fig, x, ymid, cw, ymid_h)
        bot = axes_in(fig, x, ybot, cw, ybot_h)
        top.fill_between(xs, 0, np.exp(-xs ** 2 / 2), color=LIGHT, alpha=0.7, lw=0)
        mid.imshow(dens ** 0.6, extent=(xs[0], xs[-1], tg[-1], tg[0]), aspect="auto", cmap=cmap,
                   interpolation="bilinear", rasterized=True, zorder=0)
        for j in np.linspace(15, len(z0) - 16, 64).astype(int):     # 64 of the 1500, the extreme tails left out
            mid.plot(P[:, j], ts, color=col, lw=0.4, alpha=0.65, zorder=2)
        if key == "late":                            # new samples: a smooth density
            kde = np.exp(-(xs[:, None] - end[None]) ** 2 / (2 * 0.06 ** 2)).sum(1)
            bot.fill_between(xs, 0, -0.78 * kde / kde.max(), color=col, alpha=0.85, lw=0)
        else:                                        # copies: point masses, stems of height = mass
            for a_ in AT4:
                m = float(np.mean(np.abs(end - a_) < 0.1))
                if m > 0.005:
                    bot.plot([a_, a_], [0, -m], color=col, lw=2.0, solid_capstyle="butt")
                    bot.scatter([a_], [-m], s=8, color=col, zorder=4, lw=0)
        bot.scatter(AT4, np.zeros_like(AT4), marker="|", s=34, color=ATOM, zorder=3, lw=1.0)
        for a in (top, mid, bot):
            blank(a); a.set_xlim(xs[0], xs[-1])
        mid.set_ylim(1.0, 0.0); bot.set_ylim(-1.0, 0.12); top.set_ylim(0, 1.15)
        panel_title(top, "abc"[c], heads[key][0])
        bot.text(0.5, -0.04, heads[key][1], transform=bot.transAxes, ha="center", va="top", fontsize=TEXT_FS,
                 color=col)
        if c == 0:
            mid.annotate("", xy=(-3.25, 0.93), xytext=(-3.25, 0.07),
                         arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.6))
            mid.text(-3.08, 0.5, r"$t$", fontsize=8, color=GREY, va="center")
            top.text(-3.4, 0.98, "noise", fontsize=TEXT_FS, color=GREY, va="top")
            bot.text(-3.4, -0.32, "output", fontsize=TEXT_FS, color=GREY, va="top")

    # (d) relative error, (e) distance to the training point reached, against 1 - t on a log axis. The curves
    # are named at their right ends, outside the data area.
    xr0 = xl + 3 * cw + 2 * gap + 0.44
    wr = 0.98
    hd = 0.78
    ytop_r = ytp + ytop_h
    ax_d = axes_in(fig, xr0, ytop_r - hd, wr, hd)
    ye0 = 0.36
    ax_e = axes_in(fig, xr0, ye0, wr, ytop_r - hd - 0.27 - ye0)
    eps = np.geomspace(1.0, 6e-6, 400)
    styles = {"exact": (EXACT, "-"), "rho06": (LEARNED, (0, (4, 2))), "late": (LEARNED, "-")}
    for key, rho_t, _ in fields:
        c, ls = styles[key]
        ax_d.plot(eps, rho_t(1 - eps), color=c, ls=ls, lw=1.2)
        ts, P = runs[key]
        end = P[-1]
        a_end = AT4[np.abs(end[:, None] - AT4[None]).argmin(1)]
        n = np.abs(P - a_end[None])
        q = np.percentile(n, [25, 50, 75], axis=1)
        e_ = 1 - ts
        keep = e_ > 6e-6
        ax_e.fill_between(e_[keep], q[0][keep], q[2][keep], color=c, alpha=0.12, lw=0)
        ax_e.plot(e_[keep], q[1][keep], color=c, ls=ls, lw=1.2)
    late = fields[2][1]
    ax_d.fill_between(eps, late(1 - eps), 1, color=LEARNED, alpha=0.12, lw=0)
    ax_d.axhline(1, color=GREY, lw=0.5, ls=":")
    for a in (ax_d, ax_e):
        a.set_xscale("log"); a.set_xlim(1.0, 6e-6)
    ax_d.set_ylim(-0.05, 1.08); ax_d.set_yticks([0, 0.5, 1])
    ax_d.set_xticks([1, 1e-5]); ax_d.set_xticklabels([])
    ax_d.set_ylabel(r"$\varrho_t$")
    ax_e.set_yscale("log"); ax_e.set_ylim(3e-6, 6)
    ax_e.set_yticks([1e-5, 1e-3, 1e-1])
    ax_e.set_xticks([1, 1e-5])
    ax_e.set_ylabel("distance")
    ax_e.set_xlabel(r"time left $\varepsilon=1-t$", labelpad=1)
    for a in (ax_d, ax_e):
        a.grid(False); a.minorticks_off()
    panel_title(ax_d, "d", r"relative error")
    panel_title(ax_e, "e", "distance left")
    end_lab = dict(xycoords=("axes fraction", "data"), xytext=(3, 0), textcoords="offset points", ha="left",
                   va="center", fontsize=TEXT_FS, annotation_clip=False)
    for key, tag in (("exact", r"$\varrho_t=0$"), ("rho06", r"$\varrho_t=0.6$"), ("late", r"$\varrho_t\to1$")):
        rho_t = dict((k_, r_) for k_, r_, _ in fields)[key]
        ax_d.annotate(tag, (1.0, float(rho_t(1 - eps[-1]))), color=styles[key][0], **end_lab)
    # which curve is which in (e), at its right end, named by the relative error of its field (audit 2026-12-03)
    for key, tag in (("exact", r"$\varrho_t=0$"), ("rho06", r"$\varrho_t=0.6$"), ("late", r"$\varrho_t\to1$")):
        ts, P = runs[key]
        end = P[-1]
        a_end = AT4[np.abs(end[:, None] - AT4[None]).argmin(1)]
        e_ = 1 - ts
        j = int(np.searchsorted(-e_, -6e-6)) - 1
        v = float(np.median(np.abs(P[j] - a_end)))
        ax_e.annotate(tag, (1.0, v), color=styles[key][0], **end_lab)
    save(fig, "fig_mechanism.pdf", dpi=300)


# --------------------------------------------------------------------------- Figure 5 (landing in EDM models)
def fig_landing():
    """(a) Median relative error rho = err / n1 (IQR shaded for the 500-image model) of on-atom and off-atom
    samples, 500-image model (n3_rho sub500) and 2000-image model (n3_rho2 sub2000), and of the public model
    (n3_rho public). (b) Per sample, the late contraction C = int_{0.002}^{0.585} (1 - rho) dlog(1/sigma) by
    model and outcome, with medians and the AUC of -C. (c) Balanced 2000-image model: AUC (off- vs on-atom) at
    each sigma >= 0.585 of rho and of the radial ratio, both anchored at the nearest training image of
    D_theta(x, sigma) (rhoA, radA), and of the distance from D_theta to its nearest training image (dD); the AUC
    of C, whose window starts at sigma = 0.585, as one point there."""
    zs = np.load(R / "n3_rho_20261117/sub500/q_per_sample.npz")
    z2 = np.load(R / "n3_rho2_20261118/sub2000/q_per_sample.npz")
    zp = np.load(R / "n3_rho_20261117/public/q_per_sample.npz")
    sg = zs["sigma"]
    for z in (z2, zp):
        assert np.allclose(z["sigma"], sg)
    on_s, on_2 = frac_q(zs) < 1 / 3, frac_q(z2) < 1 / 3
    assert (~on_s).sum() == 41 and (~on_2).sum() == 501

    W, H = FULL_W, 2.08                               # fixed canvas (printed height was 2.09 in)
    fig = plt.figure(figsize=(W, H))
    yb = 0.34
    hh = H - 0.40 - yb                                # 0.40 in on top: the shared key, then the panel titles
    # One key for (a) and (b), above the panels: colour = outcome, line style = model.
    hs = [Line2D([], [], color=COPY, lw=1.3), Line2D([], [], color=NEW, lw=1.3)]
    hs += [Line2D([], [], color=GREY, lw=1.1, ls=ls) for ls in ("-", (0, (4, 2)), (0, (1, 1.3)))]
    legend_strip(fig, hs, ["copies (on-atom)", "new images (off-atom)", "500 images", "2000 images", "public"],
                 y_top=H - 0.02, handlelength=1.9, columnspacing=1.4)

    ax = axes_in(fig, 0.42, yb, 1.62, hh)
    XL = (25, 0.0015)
    ax.axvspan(0.585, 0.002, ymax=1 / 1.22, color=FAINT, lw=0, zorder=0)
    ax.text(0.0019, 1.035, r"late window of $C$", ha="right", va="bottom", fontsize=TEXT_FS, color=GREY)
    series = ((rho_of(zs)[on_s], COPY, "-", True), (rho_of(zs)[~on_s], NEW, "-", True),
              (rho_of(z2)[on_2], COPY, (0, (4, 2)), False), (rho_of(z2)[~on_2], NEW, (0, (4, 2)), False),
              (rho_of(zp), NEW, (0, (1, 1.3)), False))
    for v, c, ls, fill in series:
        q = np.percentile(v, [25, 50, 75], axis=0)
        ax.plot(sg, q[1], color=c, lw=1.2, ls=ls, zorder=3)
        if fill:
            ax.fill_between(sg, q[0], q[2], color=c, alpha=0.13, lw=0, zorder=2)
    ax.axhline(1, color=GREY, lw=0.5, ls=":", zorder=1, xmax=1)
    ax.set_xscale("log"); ax.set_xlim(*XL); ax.set_ylim(0, 1.22)
    ax.set_xticks([10, 1, 0.1, 0.01]); ax.set_xticklabels(["10", "1", "0.1", "0.01"])
    ax.set_yticks([0, 0.5, 1]); ax.spines["left"].set_bounds(0, 1)
    ax.set_xlabel(r"noise level $\sigma$"); ax.set_ylabel(r"relative error $\varrho$ (median)")
    ax.grid(False); ax.minorticks_off()
    panel_title(ax, "a", "new images lose contraction first")

    # (b) the late contraction per sample
    axb = axes_in(fig, 2.62, yb, 1.15, hh)
    rows = [("500\nimages", late_contraction(zs), on_s), ("2000\nimages", late_contraction(z2), on_2),
            ("public", late_contraction(zp), np.zeros(len(zp["d1"]), bool))]
    rng = np.random.default_rng(1)
    y = 0.0
    for nm, C, on in rows:
        y_first = y
        for grp, c in ((on, COPY), (~on, NEW)):
            if grp.sum() == 0:
                continue
            v = C[grp]
            jit = rng.uniform(-0.3, 0.3, len(v))
            axb.scatter(v, y + jit, s=1.5, color=c, alpha=0.3, lw=0, rasterized=True)
            med = float(np.median(v))
            axb.plot([med, med], [y - 0.4, y + 0.4], color=c, lw=1.6, solid_capstyle="butt")
            axb.text(med, y + 0.43, f"{med:.2f}", ha="center", va="bottom", fontsize=TEXT_FS, color=c)
            y -= 1.0
        y_last = y + 1.0
        axb.text(-0.12, (y_first + y_last) / 2, nm, ha="right", va="center", fontsize=TEXT_FS, linespacing=0.95)
        if on.any():                                 # in the empty space of the off-atom row
            a = auc(-C[~on], -C[on])
            axb.text(3.38, y_last, f"AUC {a:.3f}", ha="right", va="center", fontsize=TEXT_FS, color=GREY)
        y -= 0.5
    axb.set_yticks([]); axb.set_ylim(y + 0.55, 0.85)
    axb.set_xlim(0, 3.4); axb.set_xticks([0, 1, 2, 3])
    axb.set_xlabel(r"late contraction $C$")
    axb.spines["left"].set_visible(False)
    axb.grid(False)
    panel_title(axb, "b", "per sample")

    # (c) AUC at sigma >= 0.585 on the balanced model; curves named in the empty corners with thin leaders
    axc = axes_in(fig, 4.3, yb, 1.08, hh)
    kk = np.arange(0, 12)
    curves = {}
    cc = {"dD": GREY, "rhoA": OI["purple"], "radA": OI["green"]}
    for key, ls in (("dD", (0, (4, 2))), ("rhoA", "-"), ("radA", "-")):
        a = np.array([auc(z2[key][~on_2, i], z2[key][on_2, i]) for i in kk])
        curves[key] = a
        axc.plot(sg[kk], a, color=cc[key], lw=1.2, ls=ls)
    assert abs(curves["dD"][11] - 0.990) < 5e-4
    aC = auc(-late_contraction(z2)[~on_2], -late_contraction(z2)[on_2])
    assert abs(aC - 0.983) < 5e-4
    axc.scatter([sg[11]], [aC], s=16, color=OI["black"], zorder=5, lw=0)   # C is not rho: black (audit)
    axc.set_xscale("log"); axc.set_xlim(100, 0.4); axc.set_ylim(0.45, 1.06)
    axc.set_xticks([100, 10, 1]); axc.set_xticklabels(["100", "10", "1"])
    axc.spines["left"].set_bounds(0.45, 1.0)
    axc.set_xlabel(r"noise level $\sigma$"); axc.set_ylabel("AUC, off- vs on-atom")
    axc.grid(False); axc.minorticks_off()

    def leader(key, level, txt, xy_text, ha):
        """Label at xy_text (data), leader to the curve where it first passes `level` (interpolated in log sigma)."""
        a = curves[key]
        i = int(np.argmax(a >= level))
        f = (level - a[i - 1]) / (a[i] - a[i - 1])
        xs_ = float(np.exp(np.log(sg[i - 1]) + f * (np.log(sg[i]) - np.log(sg[i - 1]))))
        axc.annotate(txt, (xs_, level), xytext=xy_text, textcoords="data", color=cc[key], fontsize=TEXT_FS,
                     ha=ha, va="center", linespacing=0.95, arrowprops=LEADER)

    leader("dD", 0.9, "distance\n" + r"of $D_\theta$", (38, 0.94), "center")
    leader("radA", 0.66, "radial\nratio", (38, 0.76), "center")
    leader("rhoA", 0.72, r"$\varrho$", (1.0, 0.60), "center")
    axc.annotate(r"$C$", (sg[11], aC), xytext=(0, 3.5), textcoords="offset points", color=OI["black"],
                 fontsize=TEXT_FS, ha="center", va="bottom")
    panel_title(axc, "c", "detection")              # the 2000-image model is named in the caption
    save(fig, "fig_landing.pdf", dpi=300)


# --------------------------------------------------------------------------- Figure 3 (collapse in trained nets)
def fig_collapse():
    """(a) EXP-1 at h = 0: generated conditional variance through training, five seeds (mean, population SD);
    constant learning rate (solid) and cosine schedule (dashed); unconditional model (grey); references
    tr Sigma_post (exact posterior) and tr Xhat. (b) CIFAR-10 U-Net at h = 0, first instance: all six completions
    of one condition at four checkpoints (cells of results/exp3/exp3_cifar_ddpm_h0/figures/grid_it*.png) with the
    training-time trace. The former panel (c), label smoothing against the kernel reference Cov_h, is no
    longer drawn here."""
    from scripts.figures.make_paperB_figures import EXP1, EXP3, band, cells, read_csv, seed_mean
    W, H = FULL_W, 2.4                                # fixed canvas (printed height was 2.42 in)
    fig = plt.figure(figsize=(W, H))
    yb = 0.36
    hh = H - 0.21 - yb

    # (a)
    const = f"{EXP1}/exp1_cond_seed[0-4]/raw/metrics.csv"
    cosine = f"{EXP1}/exp1_ext_sched_seed[0-4]/raw/metrics.csv"
    uncond = f"{EXP1}/exp1_uncond_seed[0-4]/raw/metrics.csv"
    it_c, tc, tc_sd = seed_mean(const, "train", "trace_cov_mean")
    it_s, ts_, ts_sd = seed_mean(cosine, "train", "trace_cov_mean")
    it_u, tu, tu_sd = seed_mean(uncond, "uncond", "trace_cov_mean")
    post = seed_mean(const, "train", "trace_post")[1].mean()
    data = seed_mean(uncond, "uncond", "trace_data")[1].mean()
    assert abs(tc[list(it_c).index(200000)] - 0.396) < 5e-4 and abs(ts_[list(it_s).index(1000000)] - 0.120) < 5e-4
    # Round-2 restyle: line width 1.3 and dotted references at 0.6 as in fig_mechanism/fig_landing, one marker
    # size, 7 pt direct labels, panel_title for the panel heads.
    LW, MS, FS = 1.3, 2.2, 7.0
    ax = axes_in(fig, 0.42, yb, 1.55, hh)          # inch positions for the 5.5 in canvas
    ax.axhline(post, color=EXACT, ls=":", lw=0.8, zorder=1)
    ax.axhline(data, color=GREY, ls=":", lw=0.6, zorder=1)
    band(ax, it_u, tu, tu_sd, GREY, ms=MS, lw=LW)
    band(ax, it_c, tc, tc_sd, LEARNED, ms=MS, lw=LW)
    band(ax, it_s, ts_, ts_sd, LEARNED, ls=(0, (4, 2)), marker="s", ms=MS, lw=LW)
    # reference lines named in the empty space just off them; the two runs named at their last checkpoint
    ax.text(85, post * 0.76, "exact posterior\n" + r"$\mathrm{tr}\,\Sigma_{\rm post}$", fontsize=FS, color=EXACT,
            va="top", linespacing=1.0)
    ax.text(85, data * 1.42, r"unconditional, $\mathrm{tr}\,\hat X$", fontsize=FS, color=GREY, va="bottom")
    ax.annotate(f"constant lr {tc[-1]:.2f}", (it_c[-1], tc[-1]), xytext=(-4, -3), textcoords="offset points",
                fontsize=FS, color=LEARNED, ha="right", va="top")
    ax.annotate(f"cosine {ts_[-1]:.2f}", (it_s[-1], ts_[-1]), xytext=(3, -5), textcoords="offset points",
                fontsize=FS, color=LEARNED, ha="right", va="top")   # was on panel (b) (audit)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(60, 2.5e6); ax.set_ylim(0.05, 4.4)
    ax.set_yticks([0.1, 0.3, 1, 3]); ax.set_yticklabels(["0.1", "0.3", "1", "3"])
    ax.set_xlabel("training iteration"); ax.set_ylabel(r"generated $\mathrm{tr}\,\mathrm{Cov}$")
    ax.grid(False); ax.minorticks_off()
    panel_title(ax, "a", "EXP-1 collapses")

    # (b) CIFAR completions through training
    runs = ["exp3_cifar_ddpm_h0"]
    met = read_csv(EXP3 / runs[0] / "raw" / "metrics.csv")
    tr = dict(zip(met["iter"].astype(int), met["trace_cov_mean"]))
    assert abs(tr[500] - 179.1) < 0.05 and abs(tr[60000] - 0.431) < 5e-4
    iters = (500, 2000, 8000, 60000)
    cond, comp = 0, (1, 2, 3, 4, 5, 6)              # every completion stored in the sheet
    s, g, sep, rg = 0.33, 0.03, 0.07, 0.06           # tile, gap, gap around the completions, row gap (inches)
    xb0 = W - 0.04 - (8 * s + 5 * g + 2 * sep)
    cols = [xb0] + [xb0 + s + sep + j * (s + g) for j in range(len(comp))]
    cols.append(cols[-1] + s + sep)
    ytop_t = yb + hh - s - 0.27
    for r, it in enumerate(iters):
        y = ytop_t - r * (s + rg)
        sheet = cells(EXP3 / runs[0] / "figures" / f"grid_it{it}.png")
        imgs = [sheet[cond][0]] + [sheet[cond][c] for c in comp] + [sheet[cond][7]]
        for j, (xx, im) in enumerate(zip(cols, imgs)):
            fr = LIGHT if j == 0 else (ATOM if j == len(imgs) - 1 else LEARNED)
            tile(axes_in(fig, xx, y, s, s), im, fr, 1.0)       # frame width as in fig_teaser
        # numbers in the sans text font, as the printed numbers of fig_landing
        fig.text((xb0 - 0.05) / W, (y + s / 2) / H, f"{it:,}".replace(",", r"$\,$") + "\n" +
                 f"tr {tr[it]:.3g}", ha="right", va="center", fontsize=FS, linespacing=1.0)
    hy = ytop_t + s + 0.03
    fig.text((cols[0] + s / 2) / W, hy / H, "top\nhalf", ha="center", va="bottom", fontsize=FS, linespacing=0.9)
    fig.text((cols[1] + cols[len(comp)] + s) / 2 / W, hy / H, "completions", ha="center", va="bottom",
             fontsize=FS)
    fig.text((cols[-1] + s / 2) / W, hy / H, "training\nimage", ha="center", va="bottom", fontsize=FS,
             linespacing=0.9)
    fig.text((xb0 - 0.05) / W, hy / H, "iteration", ha="right", va="bottom", fontsize=FS)
    figtitle(fig, 2.1, yb + hh + plt.rcParams["axes.titlepad"] / 72, "b", "CIFAR-10 U-Net collapses",
             fs=plt.rcParams["axes.titlesize"])

    save(fig, "fig_collapse.pdf", dpi=300)


def fig_collapse_details():
    """Appendix companion of fig_collapse (the panels moved out of the main text). (a, b) EXP-1 at h = 0, five
    seeds (mean, population SD; constant learning rate solid, cosine schedule dashed): distance of the generated
    mean to the training atom x^i and to the posterior mean, and the relative velocity error to the collapsed
    field (*). (c) CIFAR-10 U-Net at h = 0: training-time trace of the
    three independently redrawn instances (results/exp3/exp3_cifar_ddpm_h0{,_seed1,_seed2}/raw/metrics.csv).
    The EXP-1 ratio to the kernel reference Cov_h (former panel c) is no longer drawn."""
    from scripts.figures.make_paperB_figures import EXP1, EXP3, band, read_csv, seed_mean
    const = f"{EXP1}/exp1_cond_seed[0-4]/raw/metrics.csv"
    cosine = f"{EXP1}/exp1_ext_sched_seed[0-4]/raw/metrics.csv"
    W, H = FULL_W, 1.82                            # fixed canvas (printed height was 1.83 in)
    fig = plt.figure(figsize=(W, H))
    yb, w = 0.34, 1.27
    hh = H - 0.42 - yb                             # 0.42 in on top: the shared key of (a, b), then the titles
    xs_ = [0.55, 2.26, 4.06]                        # inch positions for the 5.5 in canvas
    # Round-2 restyle: one line width (1.3), marker size and dash pattern for every curve, as in fig_collapse;
    # 7 pt direct labels; the solid/dashed key of (b) as a frameless legend; panel_title for the panel heads.
    LW, MS, FS, DASH = 1.3, 2.2, 7.0, (0, (4, 2))
    ax = axes_in(fig, xs_[0], yb, w, hh)
    for pat, ls, mk in ((const, "-", "o"), (cosine, DASH, "s")):
        for colname, c in (("mean_err_train_point_mean", ATOM), ("mean_err_post_mean", EXACT)):
            it, m, sd = seed_mean(pat, "train", colname)
            band(ax, it, m, sd, c, ls=ls, marker=mk, ms=MS, lw=LW, alpha=0.1)
    ax.set_xscale("log"); ax.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6]); ax.minorticks_off(); ax.set_ylim(0, 1.45); ax.set_xlim(60, 2.5e6)
    ax.text(110, 1.24, r"to the atom $a_i$", fontsize=FS, color=ATOM, va="bottom")  # above the band
    ax.text(110, 0.47, "to the posterior\nmean", fontsize=FS, color=EXACT, va="center", linespacing=1.0)
    ax.set_ylabel("distance of the\ngenerated mean", linespacing=0.95)
    panel_title(ax, "a", "EXP-1: mean")
    ax = axes_in(fig, xs_[1], yb, w, hh)
    for pat, ls, mk in ((const, "-", "o"), (cosine, DASH, "s")):
        it, m, sd = seed_mean(pat, "train", "vel_rel_err_mean_mean")
        band(ax, it, m, sd, LEARNED, ls=ls, marker=mk, ms=MS, lw=LW)
    ax.set_xscale("log"); ax.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6]); ax.minorticks_off(); ax.set_ylim(0, 0.9); ax.set_xlim(60, 2.5e6)
    ax.set_ylabel(r"velocity error to $(\star)$")
    # the line-style key of (a) and (b), once, above the panels (it used to sit on the data of (b))
    hs = [Line2D([], [], color="#444444", lw=LW, ls=ls, marker=mk, ms=MS + 0.6, mec="white", mew=0.4)
          for ls, mk in (("-", "o"), (DASH, "s"))]
    legend_strip(fig, hs, ["constant learning rate", r"cosine schedule to $10^6$"], y_top=H - 0.02,
                 x_center=(xs_[0] + xs_[1] + w) / 2, handlelength=2.4)
    panel_title(ax, "b", "EXP-1: field")
    for a in fig.axes:
        a.set_xlabel("training iteration"); a.grid(False)
    # (c) CIFAR-10 trace through training, three instances; x range tightened to the logged iterations
    runs = ["exp3_cifar_ddpm_h0", "exp3_cifar_ddpm_h0_seed1", "exp3_cifar_ddpm_h0_seed2"]
    ax = axes_in(fig, xs_[2], yb, w, hh)
    for r, c, mk in zip(runs, [LEARNED, "#E8955E", "#F2B48A"], ("o", "s", "^")):
        m = read_csv(EXP3 / r / "raw" / "metrics.csv")
        ax.plot(m["iter"], m["trace_cov_mean"], color=c, marker=mk, ms=MS, lw=LW, mec="white", mew=0.4)
    ax.set_xscale("log"); ax.set_xticks([1e3, 1e4, 1e5]); ax.set_xlim(250, 1.5e5); ax.minorticks_off()
    ax.set_yscale("log"); ax.minorticks_off()
    ax.set_yticks([1, 10, 100]); ax.set_yticklabels(["1", "10", "100"])
    ax.set_xlabel("training iteration"); ax.set_ylabel(r"generated $\mathrm{tr}\,\mathrm{Cov}$")
    ax.text(0.05, 0.08, "three instances", transform=ax.transAxes, fontsize=FS, color=LEARNED)
    ax.grid(False)
    panel_title(ax, "c", "CIFAR-10, $h=0$")
    save(fig, "fig_collapse_details.pdf")


ALL = {"teaser": fig_teaser, "mechanism": fig_mechanism, "landing": fig_landing, "collapse": fig_collapse,
       "details": fig_collapse_details}

if __name__ == "__main__":
    use_paperB_style()
    for name in (sys.argv[1:] or ALL):
        ALL[name]()
