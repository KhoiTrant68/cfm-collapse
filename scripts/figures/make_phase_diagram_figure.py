"""Figure fig:phase of paper_theory: where the two-atom conjunction blends, over (w, B).

    PYTHONPATH=. python scripts/figures/make_phase_diagram_figure.py            # draw (computes once)
    PYTHONPATH=. python scripts/figures/make_phase_diagram_figure.py --compute  # recompute the cache

Setting of Theorem thm:composition: atoms {-1, +1} in R, the average of two conditional fields whose
priors have log-odds +2B and -2B, guided with strength w against the uniform unconditional field,
source pi_0 = N(0, 1). The colour is the probability P_0 under pi_0 that the trajectory ends at the
midpoint 0, on a grid of log10 w in [-3, 2] (41 values) and B in [0.25, 4] (39 values).

* For w <= w_c = 1/sinh^2 B, P_0 = 0 by Theorem thm:composition(b); these cells are not integrated.
* For w > w_c the basin of 0 is a symmetric interval (-x*, x*) (flows on the line preserve order and
  the field is odd), and x* is found by bisection between 0 and 6 with the exact stopping rules and
  the stiff integrator of scripts/theory/composition_counterexample.py (imported, unchanged),
  bisection tolerance 1e-8; P_0 = 2 Phi(x*) - 1.

The computed grid is cached in results/paperA_figs_20261203/phase_diagram.npz with a summary.json
(grid, settings, timing, and the check point B = 1, w = 2 w_c against
results/theory_composition_20261019/summary.json). Overlaid: the threshold w_c = 1/sinh^2 B (solid),
its large-B asymptote 4 e^{-2B} (dashed); white contours at P_0 = 0.1, 0.5, 0.9. The narrow strip on the right is guidance on a single
field, (1 + w) v_p - w v_unc, whose endpoint is a training atom almost surely for every w >= 0 and
every B (Theorem thm:twofields), so P_0 = 0 there; it is drawn from that theorem, not computed.
CPU only.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

OUTDIR = Path("results/paperA_figs_20261203")
CACHE = OUTDIR / "phase_diagram.npz"
# LAYOUT=icml: a narrower copy (2.625 in, no strip, no dashed line), printed unscaled beside the tie schematic.
COMPACT = os.environ.get("LAYOUT") == "icml"
OUT = Path("paper_theory/figures/fig_phase_diagram" + ("_icml" if COMPACT else "") + ".pdf")
LOGW = np.linspace(-3.0, 2.0, 41)
BS = np.round(np.linspace(0.25, 4.0, 39), 6)
TOL = 1e-8


def basin_half_width(args):
    B, w = args
    from scipy.special import ndtr
    from scripts.theory.composition_counterexample import boundary, classifier, make_F, roots
    F, dF = make_F(w, (0.5, 0.5), (B, -B), 0.0)
    label = classifier(F, roots(F, dF))
    hi = boundary(F, label, 0.0, 6.0, tol=TOL)
    return hi, float(2 * ndtr(hi) - 1)


def compute(workers: int) -> None:
    t0 = time.time()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    W = 10.0 ** LOGW
    P = np.zeros((len(BS), len(W)))
    X = np.zeros_like(P)
    jobs = [(i, j, float(B), float(w)) for i, B in enumerate(BS) for j, w in enumerate(W)
            if w > 1 / math.sinh(B) ** 2]
    check = (1.0, 2 / math.sinh(1.0) ** 2)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        res = list(ex.map(basin_half_width, [(B, w) for _, _, B, w in jobs] + [check], chunksize=1))
    for (i, j, _, _), (x, p) in zip(jobs, res[:-1]):
        X[i, j], P[i, j] = x, p
    ref = [r for r in json.loads(Path("results/theory_composition_20261019/summary.json")
                                 .read_text(encoding="utf-8"))["rows"]
           if r["name"] == "symmetric_B1_w2wc"][0]["basin_probability"]
    np.savez(CACHE, logw=LOGW, B=BS, P=P, xstar=X)
    summary = {"script": "scripts/figures/make_phase_diagram_figure.py",
               "solver": "scripts/theory/composition_counterexample.py (Radau, exact stopping rules)",
               "bisection_tol": TOL, "grid": {"log10_w": [LOGW[0], LOGW[-1], len(LOGW)],
                                              "B": [float(BS[0]), float(BS[-1]), len(BS)]},
               "integrated_cells": len(jobs), "zero_by_theorem_cells": int(P.size - len(jobs)),
               "check_B1_w2wc": {"here": res[-1][1], "theory_composition_20261019": ref},
               "seconds": time.time() - t0}
    assert abs(res[-1][1] - ref) < 1e-6, summary["check_B1_w2wc"]
    (OUTDIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


def draw() -> None:
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    from figstyle_paperA import (BLEND_RAMP, GREY, INK, LW, TITLE_PT, assert_inside_canvas, style,
                                 use_paper_style)
    use_paper_style()
    z = np.load(CACHE)
    logw, Bs, P = z["logw"], z["B"], z["P"]
    W_IN, H_IN = (2.625, 1.625) if COMPACT else (3.6, 2.35)
    aw, ah, xs, xc = (1.62, 1.05, 0, 2.11) if COMPACT else (2.25, 1.72, 2.76, 3.03)
    fig = plt.figure(figsize=(W_IN, H_IN))
    ax = fig.add_axes((0.42 / W_IN, 0.38 / H_IN, aw / W_IN, ah / H_IN)) if COMPACT else \
        fig.add_axes((0.45 / W_IN, 0.40 / H_IN, aw / W_IN, ah / H_IN))
    if not COMPACT:
        sx = fig.add_axes((xs / W_IN, 0.40 / H_IN, 0.13 / W_IN, ah / H_IN))
    cax = fig.add_axes((xc / W_IN, (0.38 if COMPACT else 0.40) / H_IN, 0.07 / W_IN, ah / H_IN))
    cmap = LinearSegmentedColormap.from_list("blend", BLEND_RAMP, N=256)
    dw, dB = (logw[1] - logw[0]) / 2, (Bs[1] - Bs[0]) / 2
    xe = 10 ** np.concatenate([logw - dw, [logw[-1] + dw]])
    ye = np.concatenate([Bs - dB, [Bs[-1] + dB]])
    mesh = ax.pcolormesh(xe, ye, np.ma.masked_where(P <= 0, P), cmap=cmap, vmin=0, vmax=1,
                         shading="flat", rasterized=True, zorder=0)
    ax.contour(10 ** logw, Bs, P, levels=[0.1, 0.5, 0.9], colors="white", linewidths=0.6,
                    zorder=2)
    Bf = np.linspace(ye[0], ye[-1], 400)
    ax.plot(1 / np.sinh(Bf) ** 2, Bf, color=INK, lw=LW["theory"], zorder=4)
    if not COMPACT:
        ax.plot(4 * np.exp(-2 * Bf), Bf, color=INK, lw=LW["theory"], ls=(0, (3, 2)), zorder=4)
    ax.set_xscale("log")
    ax.set_xlim(xe[0], xe[-1]); ax.set_ylim(ye[0], ye[-1])
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 100])
    ax.set_xlabel(r"guidance strength $w$")
    ax.set_ylabel("separation $B$" if COMPACT else r"label separation $B=u_0\ell/h^2$")
    # labels in the white region (P_0 = 0, below the threshold), leaders drawn as patches
    from matplotlib.patches import FancyArrowPatch
    ax.text(1.3e-3, 0.52 if COMPACT else 0.36, "no blend" if COMPACT else r"tie repels: $P_0=0$",
            fontsize=7, color=GREY, ha="left", va="center")
    ax.text(12, 3.3 if COMPACT else 3.55, "blend" if COMPACT else "tie attracts:\n" r"$P_0>0$", fontsize=7,
            color="white", ha="center",
            va="center", linespacing=1.1)
    ax.text(1.3e-3, 1.42, r"$w=w_c$" if COMPACT else "threshold\n" r"$w_c=1/\sinh^2B$", fontsize=7,
            color=INK, ha="left", va="center", linespacing=1.1)
    ax.add_patch(FancyArrowPatch((2.0e-2 if COMPACT else 4.2e-2, 1.42), (1 / math.sinh(1.42) ** 2, 1.42), arrowstyle="-",
                                 lw=0.5, color=INK, shrinkA=0, shrinkB=1.5, zorder=5))
    if not COMPACT:
        ax.text(1.3e-3, 0.86, r"$4e^{-2B}$ (dashed)", fontsize=7, color=INK, ha="left", va="center")
        ax.add_patch(FancyArrowPatch((5.0e-2, 0.86), (4 * math.exp(-2 * 0.62), 0.62), arrowstyle="-",
                                 lw=0.5, color=INK, shrinkA=0, shrinkB=1.5, zorder=5))
    if COMPACT:
        from figstyle_paperA import lead_text
        lead_text(fig, 0.0, 1.49 / H_IN, "c", "Where the midpoint has mass", fontsize=TITLE_PT)
    else:
        fig.text(0.45 / W_IN, (0.40 + 1.72 + 0.07) / H_IN, "conjunction, "
             r"$(1+w)\,\frac{1}{2}(v_++v_-)-w\,v^\star_{\mathrm{unc}}$", fontsize=TITLE_PT, ha="left",
             va="bottom", color=INK)
    style(ax)
    # strip: guidance on one field, P_0 = 0 for every w and B (a theorem, not a computation)
    if not COMPACT:
        sx.set_xlim(0, 1); sx.set_ylim(ye[0], ye[-1])
        sx.set_xticks([]); sx.set_yticks([])
        for s in sx.spines.values():
            s.set_visible(True); s.set_linewidth(0.6); s.set_color("#999999")
        sx.text(0.5, 0.5, r"guidance on one field: $P_0=0$", rotation=90, transform=sx.transAxes,
            ha="center", va="center", fontsize=7, color=GREY)
    cb = fig.colorbar(mesh, cax=cax, ticks=[0, 0.5, 1])
    cb.ax.tick_params(labelsize=7, length=2, width=0.5)
    cb.outline.set_linewidth(0.5)
    cb.set_label("Pr(midpoint)", fontsize=7, labelpad=2)
    assert_inside_canvas(fig)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, pad_inches=0.0)
    plt.close(fig)
    nz = P > 0
    print(f"cells with P0 > 0: {int(nz.sum())} of {P.size}; max P0 = {P.max():.6f}")
    print(f"wrote {OUT}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true", help="recompute the cached grid")
    ap.add_argument("--workers", type=int, default=int(os.environ.get("PHASE_WORKERS", "32")))
    a = ap.parse_args()
    if a.compute or not CACHE.exists():
        compute(a.workers)
    draw()


if __name__ == "__main__":
    main()
