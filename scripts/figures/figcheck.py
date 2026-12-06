"""Layout checks for paper figures: text and legends must not sit on data or on each other.

Run any figure script under the checker; every ``savefig`` is intercepted, the figure is drawn,
checked and then saved as the script intended:

    PYTHONPATH=. python -m scripts.figures.figcheck scripts/figures/make_composition_figure.py

What is checked, in display coordinates after a full draw:

  text/text     two visible texts (titles, labels, tick labels, annotations, legend entries)
                whose boxes overlap;
  text/data     a text inside an axes (annotation, direct label) or a legend box that covers
                part of a plotted line or marker of the same axes (its own leader arrow and
                legend handles excepted);
  canvas        a text or axes that leaves the figure canvas.

Filled areas (fill_between, heatmaps, images) are not data for this check: a label on a shaded
band is allowed. A text whose ``gid`` is ``"figcheck-ok"`` is exempt (for a label that is meant to
sit on its own line, e.g. along a reference line). The report lists every hit; the exit status is
1 if any figure has hits, so the check can gate the build.
"""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection, PathCollection
from matplotlib.figure import Figure
from matplotlib.legend import Legend
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.text import Annotation, Text

PAD = 0.75  # points of tolerance on every box


def _px(fig, pt):
    return pt * fig.dpi / 72.0


def _visible_text(t):
    return t.get_visible() and t.get_text().strip() != "" and t.get_alpha() != 0


def _texts(fig):
    """(owner, Text) for every visible text in the figure, legends included."""
    out = []
    for t in fig.texts:
        if _visible_text(t):
            out.append(("figure", t))
    for leg in fig.legends:
        out += [("figlegend", t) for t in leg.get_texts() if _visible_text(t)]
    for ax in fig.axes:
        if not ax.get_visible():
            continue
        cands = [ax.title, ax._left_title, ax._right_title] + list(ax.texts)
        if ax.axison:
            for axis in (ax.xaxis, ax.yaxis):
                if not axis.get_visible():
                    continue
                cands.append(axis.label)
                for tick in axis._update_ticks():  # the ticks matplotlib actually draws
                    cands += [tick.label1, tick.label2]
        for t in cands:
            if _visible_text(t):
                out.append((ax, t))
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            out += [(ax, t) for t in leg.get_texts() if _visible_text(t)]
    return out


def _shrink(bb, fig):
    p = _px(fig, PAD)
    return bb.x0 + p, bb.y0 + p, bb.x1 - p, bb.y1 - p


def _boxes_overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _data_points(ax, fig):
    """Display-coordinate samples of every line and marker plotted in ax."""
    pts = []
    step = _px(fig, 0.5)
    for ln in ax.get_lines():
        if not ln.get_visible() or ln.get_gid() == "figcheck-skip":
            continue
        xy = ln.get_transform().transform(np.column_stack(ln.get_data(orig=False)).astype(float))
        xy = xy[np.all(np.isfinite(xy), axis=1)]
        if len(xy) == 0:
            continue
        if ln.get_linestyle() not in ("None", "none", " ", "") and len(xy) > 1:
            seg = []
            for a, b in zip(xy[:-1], xy[1:]):
                n = max(2, int(np.hypot(*(b - a)) / step) + 1)
                seg.append(a + np.linspace(0, 1, n)[:, None] * (b - a))
            pts.append(np.vstack(seg))
        if ln.get_marker() not in ("None", "none", None, "", " "):
            r = _px(fig, ln.get_markersize()) / 2
            ang = np.linspace(0, 2 * np.pi, 9)[:-1]
            pts.append(xy)
            pts.append((xy[:, None, :] + r * np.stack([np.cos(ang), np.sin(ang)], 1)[None]).reshape(-1, 2))
    for col in ax.collections:
        if not col.get_visible() or col.get_gid() == "figcheck-skip":
            continue
        if isinstance(col, PathCollection) and len(col.get_offsets()):
            off = col.get_offset_transform().transform(np.asarray(col.get_offsets(), float))
            pts.append(off[np.all(np.isfinite(off), axis=1)])
        elif isinstance(col, LineCollection):
            for seg in col.get_segments():
                if len(seg) > 1:
                    xy = col.get_transform().transform(np.asarray(seg, float))
                    for a, b in zip(xy[:-1], xy[1:]):
                        n = max(2, int(np.hypot(*(b - a)) / step) + 1)
                        pts.append(a + np.linspace(0, 1, n)[:, None] * (b - a))
    for p in ax.patches:  # bars
        if isinstance(p, Rectangle) and p.get_visible() and p.get_gid() != "figcheck-skip" and p.get_fill():
            bb = p.get_window_extent()
            if bb.width > 0 and bb.height > 0:
                xs = np.linspace(bb.x0, bb.x1, 6)
                ys = np.linspace(bb.y0, bb.y1, 6)
                pts.append(np.array([(x, y) for x in xs for y in ys]))
    if not pts:
        return np.zeros((0, 2))
    P = np.vstack(pts)
    # only what is visible inside the axes counts
    bb = ax.get_window_extent()
    keep = (P[:, 0] >= bb.x0) & (P[:, 0] <= bb.x1) & (P[:, 1] >= bb.y0) & (P[:, 1] <= bb.y1)
    return P[keep]


def check_figure(fig, name="figure", tight=False):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    hits = []
    texts = _texts(fig)
    boxes = []
    for owner, t in texts:
        try:
            bb = t.get_window_extent(r)
        except Exception:  # pragma: no cover
            continue
        if bb.width <= 0 or bb.height <= 0:
            continue
        boxes.append((owner, t, bb))
    # text/text
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            ti, tj = boxes[i][1], boxes[j][1]
            if "figcheck-ok" in (ti.get_gid(), tj.get_gid()):
                continue
            if _boxes_overlap(_shrink(boxes[i][2], fig), _shrink(boxes[j][2], fig)):
                hits.append(f"text/text: {ti.get_text()!r} overlaps {tj.get_text()!r}")
    # canvas
    W, H = fig.bbox.width, fig.bbox.height
    tol = _px(fig, 0.5)
    for owner, t, bb in boxes:
        if tight:  # bbox_inches="tight" grows the canvas to the content
            break
        if bb.x0 < -tol or bb.y0 < -tol or bb.x1 > W + tol or bb.y1 > H + tol:
            hits.append(f"canvas: text {t.get_text()!r} leaves the figure")
    # text/data and legend/data
    for ax in fig.axes:
        if not ax.get_visible():
            continue
        P = _data_points(ax, fig)
        if len(P) == 0:
            continue
        own = [t for t in ax.texts if _visible_text(t) and t.get_gid() != "figcheck-ok"]
        for t in own:
            bb = t.get_window_extent(r)
            x0, y0, x1, y1 = _shrink(bb, fig)
            inside = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1)
            if inside.any():
                hits.append(f"text/data: {t.get_text()!r} sits on {int(inside.sum())} data sample(s) "
                            f"in axes {ax.get_title() or ax.get_label()!r}")
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            bb = leg.get_window_extent(r)
            x0, y0, x1, y1 = _shrink(bb, fig)
            inside = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1)
            # legend handles are Line2D children of the legend, not of ax, so they are not in P
            if inside.any():
                hits.append(f"legend/data: legend of axes {ax.get_title() or ax.get_label()!r} covers "
                            f"{int(inside.sum())} data sample(s)")
    for ax in fig.axes:
        bb = ax.get_window_extent(r)
        if not tight and bb.x0 < -tol or bb.y0 < -tol or bb.x1 > W + tol or bb.y1 > H + tol:
            hits.append(f"canvas: axes {ax.get_title() or ax.get_label()!r} leaves the figure")
    return hits


_REPORT: list[tuple[str, list[str]]] = []
_orig_savefig = Figure.savefig


def _checked_savefig(self, fname, *a, **kw):
    name = str(fname)
    if not name.endswith((".png", ".jpg")) or not any(n.endswith(".pdf") for n, _ in _REPORT):
        hits = check_figure(self, name, tight=kw.get("bbox_inches") == "tight")
        if name.endswith(".pdf"):
            w, h = self.get_size_inches()
            hits = hits + ([] if kw.get("bbox_inches") != "tight" else
                           [f"size: saved with bbox_inches='tight', so the width is not fixed "
                            f"(canvas {w:.2f} x {h:.2f} in)"])
        _REPORT.append((name, hits))
    return _orig_savefig(self, fname, *a, **kw)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    script = argv[1]
    Figure.savefig = _checked_savefig
    plt.savefig = lambda *a, **kw: plt.gcf().savefig(*a, **kw)
    sys.argv = argv[1:]
    sys.path.insert(0, str(Path(script).resolve().parent))
    runpy.run_path(script, run_name="__main__")
    bad = 0
    for name, hits in _REPORT:
        print(f"== {name}: {'OK' if not hits else f'{len(hits)} hit(s)'}")
        for h in hits:
            print("   ", h)
        bad += bool(hits)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
