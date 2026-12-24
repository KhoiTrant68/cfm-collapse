"""Pictures of the exact flows of paper_theory: on the line, at the tie, in the plane and on CIFAR-10.

    PYTHONPATH=. python scripts/figures/make_exact_flow_figures.py [line tie plane cifar]

fig_flow_line.pdf (Figure fig:overview). Five fields on the two atoms a_1 = 1, a_2 = -1, time from left (noise) to
    right (data). Shading: density of X_t in the colour of the endpoint (blue a_1, green a_2, vermillion the
    midpoint), from the paths of a grid of sources by conservation of mass; thin lines: 20 equally likely sources;
    black: one source, the same in every panel; percentages: the endpoint law.
fig_tie_potential.pdf (Figure fig:tie-mechanism (a), (b)). The potential -int F of the profile function F of the
    conjunction (eq. composition-mean) at B = 1 for w = w_c/2 and w = 4 w_c, with its two ingredients, the potential
    of the unconditional field and that of the average of the two conditional fields. All of them behave like
    log 2 - |zeta| far from the tie, so the guided one lies w times their gap below the average. Closed forms:
    -log cosh for the unconditional field, minus the mean of log cosh(zeta + B) and log cosh(zeta - B) for the average.
fig_flow_plane.pdf (Figure fig:flow-plane). The triangle of Figure fig:unrolled: paths of 400 sources, and the basin maps
    of the conjunction at w/w_c = 1.1, 1.5, 5, 10 (results/theory_basin_map_20261121; w/w_c = 2 is in Figure fig:unrolled).
fig_flow_cifar.pdf (Figure fig:flow-cifar). One pair of CIFAR-10 images: position of 128 sources between the two images,
    endpoint fractions of the pool of 512, and the states of one source as images.

The paths are read from results/exact_flow_paths_20261224 (scripts/theory/exact_flow_paths.py). Colours: ATOM_FILL and
BLEND of figstyle_paperA; every endpoint is also marked by its shape and its label.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle_paperA import (ATOM_FILL, BLEND, GREY, INK, TITLE_PT, assert_inside_canvas, lead_text,  # noqa: E402
                             use_paper_style)

DATA = Path("results/exact_flow_paths_20261224")
MAPS = Path("results/theory_basin_map_20261121")
FIG = Path("paper_theory/figures")
W = 6.75                                         # ICML text width, printed unscaled
A1, A2, A3 = ATOM_FILL
FRAME = "#777777"
UNC, HALF = r"v^\star_{\mathrm{unc}}", r"\frac{1}{2}(v_1+v_2)"


class Canvas:
    """A fixed canvas addressed in inches from the lower left corner."""

    def __init__(self, w, h):
        self.w, self.h, self.fig = w, h, plt.figure(figsize=(w, h))

    def axes(self, x, y, w, h):
        return self.fig.add_axes((x / self.w, y / self.h, w / self.w, h / self.h))

    def text(self, x, y, s, **kw):
        kw = {"fontsize": 7, "color": INK, "ha": "left", "va": "bottom", **kw}
        return self.fig.text(x / self.w, y / self.h, s, **kw)

    def title(self, x, y, letter, s):
        return lead_text(self.fig, x / self.w, y / self.h, letter, s, fontsize=TITLE_PT)

    def rule(self, xa, xb, y, label, color):
        self.fig.add_artist(plt.Line2D([xa / self.w, xb / self.w], [y / self.h] * 2, color=color, lw=0.9))
        self.text((xa + xb) / 2, y + 0.02, label, fontsize=7.5, ha="center", color=color)

    def save(self, name, dpi=400):
        assert_inside_canvas(self.fig)
        self.fig.savefig(FIG / name, pad_inches=0.0, dpi=dpi)
        plt.close(self.fig)
        print(f"wrote {FIG / name}")


def frame(ax, color=FRAME, lw=0.6):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(True); s.set_color(color); s.set_linewidth(lw)


def mark(ax, x, y, blend=False, **kw):
    """An endpoint: black triangle for a training atom, vermillion diamond for a blend (as in Figure fig:unrolled)."""
    kw = {"clip_on": False, "zorder": 8, "mec": "white", "mew": 0.5, **kw}
    ax.plot([x], [y], marker="D" if blend else "^", ms=4.8 if blend else 5.4, color=BLEND if blend else "black", **kw)


def pct(p):
    """Whole percent, one decimal within 1% of 0 or 1 (never a rounded 0% or 100%)."""
    return f"{100 * p:.0f}%" if 0.0095 <= p <= 0.9905 or p in (0, 1) else f"{100 * p:.1f}%"


# ---------------------------------------------------------------------------------------------------- line
X_MAX, N_PIX, N_TIME = 2.35, 300, 240            # raster of the shading: about 300 dpi


def ndtr(x):
    return 0.5 * (1 + np.vectorize(math.erf)(np.asarray(x, float) / math.sqrt(2)))


def shade(times, paths, x0, bounds, cols):
    """RGB image over (x, t). Hue: the endpoint; strength: the density of X_t, the mass between neighbouring paths
    spread evenly between them, separately for the sources of each endpoint."""
    at = np.minimum((np.arange(N_TIME) + 0.5) / N_TIME, times[-1])
    to_columns = lambda a: np.stack([np.interp(at, times, col) for col in a.T.astype(float)], 1)   # noqa: E731
    paths, bounds = to_columns(paths), np.column_stack([bounds[:, 0], to_columns(bounds.T).T])     # [:, 0]: at t = 0
    edges = np.linspace(-X_MAX, X_MAX, N_PIX + 1)
    rgb, mass, cls = np.array([to_rgb(c) for c in cols]), ndtr(x0), np.searchsorted(bounds[:, 0], x0)
    img = np.ones((N_PIX, N_TIME, 3))
    for k in range(N_TIME):
        dens = np.zeros((len(cols), N_PIX))
        for c in range(len(cols)):
            xs, ms = paths[k][cls == c].astype(float), mass[cls == c]
            if c > 0:
                xs, ms = np.append(bounds[c - 1, k + 1], xs), np.append(ndtr(bounds[c - 1, 0]), ms)
            if c < len(cols) - 1:
                xs, ms = np.append(xs, bounds[c, k + 1]), np.append(ms, ndtr(bounds[c, 0]))
            dens[c] = np.diff(np.interp(edges, np.maximum.accumulate(xs), ms)) / (edges[1] - edges[0])
        total = dens.sum(0)
        mix = np.where(total[:, None] > 0, dens.T @ rgb / np.maximum(total, 1e-300)[:, None], 1.0)
        img[:, k] = 1 - (np.clip(total / 0.7, 0, 1) ** 0.8)[:, None] * (1 - mix)
    return img


def line():
    D = np.load(DATA / "line.npz")
    times, x0, shared = D["t"], D["x0"], float(D["shared"])
    find = lambda v: int(np.argmin(np.abs(x0 - v)))                                 # noqa: E731
    panels = (("exact", "Exact field", r"$v_p$"), ("noise", "Label noise", r"$v^\star_h$, $h>0$"),
              ("guidance", "Guidance", rf"$(1+w)\,v_p-w\,{UNC}$"),
              ("two", "Two fields", r"$c\,v_p+(1-c)\,v_q$, any $c$"),
              ("three", "Three fields", rf"$(1+w)\,{HALF}-w\,{UNC}$"))
    c = Canvas(W, 1.58)
    pw, gap, left, y0, ph, dens, bar = 1.27, 0.09, 0.03, 0.22, 1.0, 0.17, 0.27
    for k, (name, title, formula) in enumerate(panels):
        xk, blend = left + k * (pw + gap), name == "three"
        paths, bounds, law = D[f"{name}_x"], D[f"{name}_bounds"], D[f"{name}_law"]
        ends, cols = ((-1.0, 0.0, 1.0), (A2, BLEND, A1)) if blend else ((-1.0, 1.0), (A2, A1))
        cls = np.searchsorted(bounds[:, 0], x0)
        print(name, dict(zip(ends, np.round(law, 4))))
        ax = c.axes(xk, y0, dens, ph); ax.set_axis_off()                             # the source density
        g = np.linspace(-X_MAX, X_MAX, 200)
        ax.fill_betweenx(g, -np.exp(-g * g / 2), 0, color="#d4d4d4", lw=0)
        ax.plot(-np.exp(-g * g / 2), g, color="#8a8a8a", lw=0.7)
        ax.set_xlim(-1.12, 0); ax.set_ylim(-X_MAX, X_MAX)
        ax = c.axes(xk + dens, y0, pw - dens - bar, ph)
        ax.imshow(shade(times, paths, x0, bounds, cols), origin="lower", extent=(0, 1, -X_MAX, X_MAX), aspect="auto",
                  interpolation="bilinear", zorder=0)
        path = lambda i: (np.append(times, 1), np.append(paths[:, i], ends[cls[i]]))   # noqa: E731
        for v in D["quantiles"]:
            i = find(v)
            ax.plot(*path(i), color=np.array(to_rgb(cols[cls[i]])) * 0.6, lw=0.35, alpha=0.7)
        px, py = path(find(shared))
        ax.plot(px, py, color=INK, lw=1.0, zorder=4)
        for at in (0.40, 0.78):
            a = int(np.searchsorted(px, at)); b = a + 4
            ax.add_patch(FancyArrowPatch((px[a], py[a]), (px[b], py[b]), arrowstyle="-|>", mutation_scale=6.5, lw=0,
                                         color=INK, shrinkA=0, shrinkB=0, zorder=5))
        ax.plot([0], [shared], "o", ms=3.2, color=INK, mec="white", mew=0.4, clip_on=False, zorder=6)
        ax.set_xlim(0, 1); ax.set_ylim(-X_MAX, X_MAX)
        frame(ax, BLEND if blend else FRAME, 1.2 if blend else 0.6)
        ax = c.axes(xk + pw - bar, y0, bar, ph); ax.set_axis_off()                   # the endpoints
        ax.set_xlim(0, bar); ax.set_ylim(-X_MAX, X_MAX)
        for end, p in zip(ends, law):
            mark(ax, 0, end, blend=end == 0)
            ax.text(0.055, end, pct(p), fontsize=7, va="center", color=INK)
            if end:
                ax.text(0.055, end + 0.56 * end, r"$a_1$" if end > 0 else r"$a_2$", fontsize=7.5, va="center", color=INK)
        if k == 0:
            c.text(xk, y0 + 0.02, r"$\pi_0$", fontsize=7.5)
            c.text(xk + dens + 0.03, y0 + 0.03, "$t=0$", color=GREY)
            c.text(xk + pw - bar - 0.03, y0 + 0.03, "$t=1$", color=GREY, ha="right")
        c.title(xk, y0 + ph + 0.045, "abcde"[k], title)
        c.text(xk, y0 - 0.045, formula, fontsize=7.5, va="top")
    edge = lambda k: left + k * (pw + gap)                                           # noqa: E731
    yr = y0 + ph + 0.195
    c.rule(edge(0), edge(3) + pw, yr, "one or two fields: almost every source ends on a training atom", INK)
    c.rule(edge(4), edge(4) + pw, yr, "a blend for $w>w_c$", BLEND)
    c.save("fig_flow_line.pdf", dpi=250)


# ----------------------------------------------------------------------------------------------------- tie
def tie():
    B = 1.0
    wc = 1 / math.sinh(B) ** 2
    lc = lambda z: np.log(np.cosh(z))                                                # noqa: E731
    unc = lambda z: -lc(z)                                                           # noqa: E731
    avg = lambda z: -(lc(z + B) + lc(z - B)) / 2                                     # noqa: E731
    U = lambda z, w: (1 + w) * avg(z) - w * unc(z)                                   # noqa: E731
    z = np.linspace(-3.05, 3.05, 1201)
    for w in (0.5 * wc, 4 * wc):                                                     # -U' is F of eq. composition-mean
        f = (1 + w) / 2 * (np.tanh(z + B) + np.tanh(z - B)) - w * np.tanh(z)
        assert np.abs(np.gradient(-U(z, w), z) - f)[1:-1].max() < 1e-4
    c = Canvas(4.05, 1.625)                                                          # beside the 2.625 in phase diagram
    pw, gap, left, y0, ph, floor = 1.93, 0.13, 0.03, 0.16, 1.26, -3.25
    for k, (r, title) in enumerate(((0.5, "$w<w_c$: the tie repels"), (4.0, "$w>w_c$: the tie attracts"))):
        w, blend = r * wc, r > 1
        wall = math.acosh(math.sqrt(r)) if blend else 0.0                            # the repelling zeros of F
        ax = c.axes(left + k * (pw + gap), y0, pw, ph)
        u = U(z, w)
        for sel, col in ((z <= -wall, A2), (z >= wall, A1), (np.abs(z) <= wall, BLEND)):
            if sel.sum() > 1:
                ax.fill_between(z[sel], floor, u[sel], color=col, alpha=0.30, lw=0)
        ax.plot(z, unc(z), color=GREY, lw=1.0, ls=(0, (3, 2)))
        ax.plot(z, avg(z), color=GREY, lw=1.0)
        ax.plot(z, u, color=INK, lw=1.6)
        inner = np.abs(z) <= wall
        if blend:
            ax.plot(z[inner], u[inner], color=BLEND, lw=2.0)
        ax.plot([0], [U(0.0, w) + 0.19], "o", ms=7.5, color=BLEND if blend else "white", mec=INK, mew=0.8, zorder=6)
        kw = dict(arrowstyle="-|>", mutation_scale=7, lw=1.0, color=INK, shrinkA=0, shrinkB=0, zorder=7)
        for s in (1, -1):
            a, b, da, db, rad = (0.86 * wall, 0.36, 0.2, 0.2, -0.10) if blend else (0.42, 1.35, 0.24, 0.30, -0.16)
            ax.add_patch(FancyArrowPatch((s * a, U(a, w) + da), (s * b, U(b, w) + db), connectionstyle=f"arc3,rad={rad * s}", **kw))
        ax.set_xlim(z[0], z[-1]); ax.set_ylim(floor, 0.42); ax.set_axis_off()
        ax.text(-2.98, floor + 0.14, "to atom $-1$", fontsize=7, ha="left", va="bottom", color=INK)
        ax.text(2.98, floor + 0.14, "to atom $+1$", fontsize=7, ha="right", va="bottom", color=INK)
        if blend:
            ax.text(0, floor + 0.14, "blend", fontsize=7, ha="center", va="bottom", color=INK)
            ax.text(0.62, 0.10, r"$v^\star_{\mathrm{unc}}$", fontsize=7.5, color=GREY, ha="left", va="center")
            ax.text(-1.22, 0.02, r"$\frac{1}{2}(v_++v_-)$", fontsize=7.5, color=GREY, ha="right", va="center")
            ax.add_patch(FancyArrowPatch((-1.18, -0.02), (-0.42, float(avg(-0.42))), arrowstyle="-", lw=0.5, color=GREY,
                                         shrinkA=0, shrinkB=0, zorder=5))
        c.text(left + k * (pw + gap) + pw / 2, y0 - 0.02, "tie", ha="center", va="top", color=GREY)
        c.title(left + k * (pw + gap), y0 + ph + 0.076, "ab"[k], title)      # on the title line of (c)
    c.save("fig_tie_potential.pdf")


# --------------------------------------------------------------------------------------------------- plane
def plane():
    from make_theory_hero_figure import draw_map
    D, S = np.load(DATA / "plane.npz"), json.loads((MAPS / "summary.json").read_text(encoding="utf-8"))["fields"]
    M = np.load(MAPS / "maps.npz")
    A = D["atoms"]
    assert np.allclose(A, M["atoms"])
    ends = np.vstack([A, np.zeros((1, 2)), (A[1] + A[2]) / 2, (A[0] + A[2]) / 2, (A[0] + A[1]) / 2])   # classes 0-6
    cols = (*ATOM_FILL, BLEND, BLEND, BLEND, BLEND)
    side, gap, left, L = 1.62, 0.085, 0.01, 2.5
    c = Canvas(W, 2 * side + 0.70)
    y_top, y_low = side + 0.50, 0.17
    for k, (name, title) in enumerate((("one", "One field"), ("guidance", "Guidance, $w=2w_c$"),
                                       ("below", "Conjunction, $w=w_c/2$"), ("above", "Conjunction, $w=2w_c$"))):
        xk = left + k * (side + gap)
        ax = c.axes(xk, y_top, side, side)
        X, cls = D[f"{name}_x"], D[f"{name}_class"]
        for i in np.argsort(cls >= 3, kind="stable"):                                # blends on top
            p = np.vstack([X[:, i], ends[cls[i]]])
            step = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])  # 16 points, evenly along the path
            s = np.linspace(0, step[-1], 16)
            ax.plot(np.interp(s, step, p[:, 0]), np.interp(s, step, p[:, 1]), color=cols[cls[i]], lw=0.45, alpha=0.38, zorder=2)
        ax.scatter(*X[0].T, s=2.4, c=[cols[v] for v in cls], lw=0, zorder=3)
        for v in np.unique(cls):
            mark(ax, *ends[v], blend=v >= 3)
        for v in range(3):
            mark(ax, *A[v])
        ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_aspect("equal"); frame(ax, "#999999")
        c.title(xk, y_top + side + 0.05, "abcd"[k], title)
        print(name, np.bincount(cls, minlength=8))
    for k, r in enumerate(("1.1", "1.5", "5", "10")):
        xk = left + k * (side + gap)
        ax = c.axes(xk, y_low, side, side)
        draw_map(ax, M[f"conj_r{r}"], M["grid"], M["atoms"], show_blends=True)
        mc = S[f"conj_r{r}"]["mc"]
        c.title(xk, y_low + side + 0.05, "efgh"[k], rf"Conjunction, $w={r}\,w_c$")
        c.text(xk + side / 2, y_low - 0.03, f"centre {pct(mc['centre']['p'])}, edges {pct(mc['edges']['p'])}", ha="center", va="top")
        print(r, {n: round(mc[n]["p"], 4) for n in ("centre", "edges")})
    c.save("fig_flow_plane.pdf", dpi=300)


# --------------------------------------------------------------------------------------------------- cifar
def cifar():
    D, S = np.load(DATA / "cifar.npz"), json.loads((DATA / "summary.json").read_text(encoding="utf-8"))["cifar"]
    t, shown = D["t"], int(D["shown"])
    few = np.unique(np.concatenate([np.arange(0, 31, 2), np.arange(30, len(t), 5)]))   # enough times for a smooth line
    a_i, a_j = D["a_i"].astype(float) / 255, D["a_j"].astype(float) / 255
    tiles = {1: a_i, 0: (a_i + a_j) / 2, -1: a_j}
    col = {1: A1, 0: BLEND, -1: A2, 2: "#9a9a9a"}
    c = Canvas(W, 2.25)
    pw, gap, left = 1.62, 0.085, 0.01
    y0, ph, river, tile = 0.62, 1.24, 0.87, 0.38
    ys = 0.13                                                                          # the strip of states
    panels = (("one", "One condition", "$v_1$"), ("guidance", "Guidance, $w=2w_c$", rf"$(1+w)\,v_1-w\,{UNC}$"),
              ("below", "Conjunction, $w=w_c/2$", rf"$(1+w)\,{HALF}-w\,{UNC}$"),
              ("above", "Conjunction, $w=2w_c$", rf"$(1+w)\,{HALF}-w\,{UNC}$"))
    for k, (name, title, formula) in enumerate(panels):
        xk = left + k * (pw + gap)
        q, cls = D[f"{name}_q"], D[f"{name}_class"]
        ax = c.axes(xk, y0, river, ph)
        order = np.argsort([{2: 0, 1: 1, -1: 1, 0: 2}[int(v)] for v in cls[:q.shape[1]]], kind="stable")
        for i in order:
            v = int(cls[i])
            if v == 2:
                ax.plot(t[few], q[few, i], color=col[2], lw=0.4, alpha=0.5, zorder=1)
            else:
                ax.plot(np.append(t[few], 1), np.append(q[few, i], v), color=col[v], lw=0.45, alpha=0.55, zorder=2)
        v = int(cls[shown])
        ax.plot(np.append(t, 1), np.append(q[:, shown], v), color=INK, lw=1.0, zorder=4)
        ax.set_xlim(0, 1); ax.set_ylim(-1.33, 1.33)
        frame(ax, BLEND if name == "above" else FRAME, 1.2 if name == "above" else 0.6)
        n = len(cls)
        for u in (1, 0, -1):
            p = float((cls == u).mean())
            yc = y0 + ph * (u + 1.33) / 2.66
            ax = c.axes(xk + river + 0.05, yc - tile / 2, tile, tile)
            ax.imshow(tiles[u], interpolation="none", alpha=1.0 if p > 0 else 0.25)
            frame(ax, col[u] if p > 0 else "#cccccc", 1.4 if p > 0 else 0.6)
            c.text(xk + river + tile + 0.09, yc + 0.065, {1: "$a_i$", 0: "$z$", -1: "$a_j$"}[u], va="center", fontsize=7.5)
            c.text(xk + river + tile + 0.09, yc - 0.065, pct(p), va="center", color=INK if p > 0 else GREY)
        c.title(xk, y0 + ph + 0.225, "abcd"[k], title)
        c.text(xk, y0 + ph + 0.045, formula, fontsize=7.5)
        frames, ft = D[f"{name}_frames"], D["frame_t"]
        strip = [frames[list(np.round(ft, 3)).index(v)] / 255 for v in (0.0, 0.7, 0.9)] + [tiles[v]]
        for m, (im, lab) in enumerate(zip(strip, ("$t=0$", "$0.7$", "$0.9$", "$1$"))):
            ax = c.axes(xk + m * (tile + 0.033), ys, tile, tile)
            ax.imshow(im, interpolation="none")
            frame(ax, col[v] if m == 3 else "#cccccc", 1.4 if m == 3 else 0.4)
            c.text(xk + m * (tile + 0.033) + tile / 2, ys - 0.02, lab, ha="center", va="top", color=GREY)
        print(name, {u: round(float((cls == u).mean()), 4) for u in (1, 0, -1, 2)}, "of", n)
    c.save("fig_flow_cifar.pdf")


def main():
    use_paper_style()
    which = sys.argv[1:] or ["line", "tie", "plane", "cifar"]
    for name in which:
        {"line": line, "tie": tie, "plane": plane, "cifar": cifar}[name]()


if __name__ == "__main__":
    main()
