"""Images and data of the README and of the project page (website/).

    PYTHONPATH=. uv run --no-project --with numpy --with matplotlib --with pillow \
        python scripts/figures/make_readme_figures.py [--only flow|blends|test|photos|card|data]

Nothing is computed here: everything is read from results/ and from the data files of the papers' figures.

flow     docs/figures/anim_exact_flow.gif: 400 starting points under three exact flows on a triangle of
         training points (results/exact_flow_paths_20261224/plane.npz). The shares printed at the end are the
         Monte Carlo ones over 32768 starting points (results/theory_basin_map_20261121/summary.json).
blends   docs/figures/readme_blends.png: eight pairs of CIFAR-10 training images, their blends and the share of
         512 starting points that end on each (results/cifar_composition_replay/).
test     docs/figures/readme_held_out_test.png: the held-out test and its result for three EDM models
         (paper_mechanism/figures/fig_seen_unseen.json).
photos   website/assets/training.png and website/assets/blends.png: 32 x 32 tiles at native size. The first are cut
         from the grids saved during training (results/exp3/exp3_cifar_ddpm_h0/figures/).
card     website/assets/card.png: the picture shown when the page is shared.
data     website/data.js: the numbers behind the page's chart, its slider and its blends.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figstyle_paperA import ATOM_FILL, BLEND, EXACT, INK, use_paper_style  # noqa: E402

DOCS, SITE = Path("docs/figures"), Path("website/assets")
PATHS = Path("results/exact_flow_paths_20261224/plane.npz")
MAPS = Path("results/theory_basin_map_20261121/summary.json")
SEEN = Path("paper_mechanism/figures/fig_seen_unseen.json")
TRAIN = Path("results/exp3/exp3_cifar_ddpm_h0")
REPLAY = Path("results/cifar_composition_replay")
ITERS = (500, 2000, 8000, 20000, 40000, 60000)
ROWS = (0, 1, 2)                                 # conditions shown on the page
PAIRS = ("1104/1984", "17/678", "1315/1877", "1578/1677", "81/819", "292/1938", "158/230", "1491/1514")
MODELS = (("sub500s0", "500 training images"), ("sub2000", "2,000 training images"),
          ("public", "50,000 (public model)"))
GREY, DARK_BLEND = "#666666", "#9c4300"
PANELS = (("one", "one_r0", "One field", "label noise"),
          ("guidance", "cfg_r2", "Two fields", "guidance"),
          ("above", "conj_r2", "Four fields", "conjunction"))


# ------------------------------------------------------------------------------------------------ exact flow
class Flow:
    """The stored paths of one panel, continued by the straight line to the endpoint after the last time."""

    def __init__(self, name: str, key: str):
        D = np.load(PATHS)
        A = D["atoms"]
        self.atoms = A
        self.ends = np.vstack([A, np.zeros((1, 2)), (A[1] + A[2]) / 2, (A[0] + A[2]) / 2, (A[0] + A[1]) / 2])
        self.cls = D[f"{name}_class"]
        self.t = np.append(D["t"], 1.0)
        self.x = np.concatenate([D[f"{name}_x"].astype(float), self.ends[self.cls][None]])
        mc = json.loads(MAPS.read_text(encoding="utf-8"))["fields"][key]["mc"]
        each = mc["edge_each"]
        self.share = np.array([mc["atom0"]["p"], mc["atom1"]["p"], mc["atom2"]["p"], mc["centre"]["p"],
                               *(mc["edges"]["p"] * e / max(sum(each), 1) for e in each)])
        self.color = np.array([*ATOM_FILL, BLEND, BLEND, BLEND, BLEND])[self.cls]

    @property
    def blend(self) -> float:
        return float(self.share[3:].sum())

    def at(self, t: float) -> np.ndarray:
        k = int(np.clip(np.searchsorted(self.t, t, side="right") - 1, 0, len(self.t) - 2))
        s = (t - self.t[k]) / (self.t[k + 1] - self.t[k])
        return (1 - s) * self.x[k] + s * self.x[k + 1]


def bare(ax, color: str = "#d0d0d0", lw: float = 0.8) -> None:
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(True)
        s.set_color(color)
        s.set_linewidth(lw)


def draw_flow(ax, flow: Flow, t: float, final: float = 0.0) -> None:
    """The starting points at time t; final in [0, 1] grows the discs whose area is the share of each endpoint."""
    from matplotlib.collections import LineCollection
    tri = np.vstack([flow.atoms, flow.atoms[:1]])
    ax.plot(tri[:, 0], tri[:, 1], color="#c9c9c9", lw=0.8, zorder=1)
    if final < 1:
        now, tail = flow.at(t), flow.at(max(t - 0.07, 0.0))
        order = np.argsort(flow.cls >= 3, kind="stable")                            # blends on top
        ax.add_collection(LineCollection(np.stack([tail, now], 1)[order], colors=flow.color[order], lw=0.9,
                                         alpha=0.45, zorder=2))
        ax.scatter(*now[order].T, s=9, c=flow.color[order], lw=0, zorder=3)
    for z, p, col in zip(flow.ends, flow.share, (*ATOM_FILL, *[BLEND] * 4)):
        if final > 0 and p > 0:
            ax.scatter(*z, s=1500 * p * final, color=col, lw=0, zorder=4)
        if p > 0 and col == BLEND:
            ax.scatter(*z, marker="D", s=20, color=BLEND, edgecolors="white", linewidths=0.8, zorder=6)
    ax.scatter(*flow.atoms.T, marker="^", s=58, color="black", edgecolors="white", linewidths=0.8, zorder=6)
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.6, 2.6)
    ax.set_aspect("equal")
    bare(ax)


def flow_frame(flows, t: float, final: float, dpi: int = 150) -> Image.Image:
    W, H, side, gap, y0 = 8.0, 3.42, 2.56, 0.13, 0.38
    fig = plt.figure(figsize=(W, H), dpi=dpi, facecolor="white")
    for k, (flow, (_, _, title, sub)) in enumerate(zip(flows, PANELS)):
        x = (W - 3 * side - 2 * gap) / 2 + k * (side + gap)
        draw_flow(fig.add_axes([x / W, y0 / H, side / W, side / H]), flow, t, final)
        fig.text(x / W, (y0 + side + 0.09) / H, title, fontsize=11, fontweight="bold", color=INK, va="bottom")
        fig.text((x + side) / W, (y0 + side + 0.095) / H, sub, fontsize=9.5, color=GREY, va="bottom", ha="right")
        hot = final > 0 and flow.blend > 0
        fig.text((x + side / 2) / W, 0.13 / H, f"{100 * flow.blend:.0f}% end on a blend" if final > 0 else f"t = {t:.2f}",
                 fontsize=10.5, ha="center", va="bottom", color=BLEND if hot else INK if final > 0 else GREY,
                 fontweight="bold" if hot else "normal")
    buf = io.BytesIO()
    fig.savefig(buf, dpi=dpi, facecolor="white", pad_inches=0)
    plt.close(fig)
    return Image.open(buf).convert("RGB")


def flow() -> None:
    flows = [Flow(n, k) for n, k, _, _ in PANELS]
    for f, (n, *_rest) in zip(flows, PANELS):
        print(f"  {n}: shares {np.round(f.share, 3)}, blend {f.blend:.3f}, among the 400 drawn {np.mean(f.cls >= 3):.3f}")
    steps = 58
    frames, ms = [flow_frame(flows, 0.0, 0.0)], [900]
    for t in np.linspace(0, 1, steps + 1)[1:]:
        frames.append(flow_frame(flows, float(t), 0.0))
        ms.append(50)
    for a in (0.35, 0.7, 1.0):
        frames.append(flow_frame(flows, 1.0, a))
        ms.append(60)
    ms[-1] = 3200
    # one palette for all frames, so that the still parts do not flicker, with a true white
    both = Image.new("RGB", (frames[0].width, 2 * frames[0].height))
    both.paste(frames[steps // 2], (0, 0))
    both.paste(frames[-1], (0, frames[0].height))
    palette = both.quantize(64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    rgb = np.array(palette.getpalette()[:192]).reshape(-1, 3)
    rgb[rgb.min(1) > 244] = 255                                                     # Pillow matches white coarsely
    palette.putpalette(rgb.ravel().tolist())
    out = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    path = DOCS / "anim_exact_flow.gif"
    out[0].save(path, save_all=True, append_images=out[1:], duration=ms, loop=0, optimize=True, disposal=1)
    print(f"  {path}: {len(out)} frames, {out[0].size}, {path.stat().st_size / 1e6:.2f} MB")


# --------------------------------------------------------------------------------------- blends of CIFAR-10 images
def pair_images(pair: str) -> tuple:
    z = np.load(REPLAY / "selected_images.npz")
    a, b = (z[i].astype(float) for i in pair.split("/"))
    return tuple(np.floor(im + 0.5).astype(np.uint8) for im in (a, (a + b) / 2, b))


def blend_shares() -> tuple[float, list]:
    """The largest guidance strength of the replay, in units of the threshold, and each pair's share of blends there."""
    replay = json.loads((REPLAY / "selected.json").read_text(encoding="utf-8"))
    top = {max(replay[p], key=float) for p in PAIRS}
    assert len(top) == 1, top
    r = top.pop()
    cls = [replay[p][r]["classes"] for p in PAIRS]
    assert {len(c) for c in cls} == {512}
    return float(r), [sum(not v.startswith("atom") for v in c) / len(c) for c in cls]


def blends() -> None:
    r, shares = blend_shares()
    dpi, s, g, left, top = 200, 0.8, 0.04, 1.16, 0.06      # a tile is 160 px, five per image pixel
    W, H = left + len(PAIRS) * s + (len(PAIRS) - 1) * g + 0.06, top + 3 * s + 2 * g + 0.36
    fig = plt.figure(figsize=(W, H), dpi=dpi, facecolor="white")
    for row, name in enumerate(("training image", "blend", "training image")):
        y = H - top - s - row * (s + g)
        hot = row == 1
        fig.text((left - 0.1) / W, (y + s / 2) / H, name, ha="right", va="center", fontsize=9.5,
                 color=BLEND if hot else INK, fontweight="bold" if hot else "normal")
        for k, pair in enumerate(PAIRS):
            ax = fig.add_axes([(left + k * (s + g)) / W, y / H, s / W, s / H])
            ax.imshow(pair_images(pair)[row], interpolation="nearest")
            bare(ax, BLEND if hot else "#d0d0d0", 2.0 if hot else 0.5)
    fig.text((left - 0.1) / W, 0.2 / H, "end on it", ha="right", va="center", fontsize=9.5, color=INK)
    for k, p in enumerate(shares):
        fig.text((left + k * (s + g) + s / 2) / W, 0.2 / H, f"{100 * p:.0f}%", ha="center", va="center", fontsize=9.5, color=INK)
    fig.savefig(DOCS / "readme_blends.png", dpi=dpi, facecolor="white", pad_inches=0)
    plt.close(fig)
    print(f"  readme_blends.png at w = {r:g} w_c: {np.round(100 * np.array(shares), 1).tolist()}")


# ------------------------------------------------------------------------------------------------- held-out test
def test() -> None:
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
    data = json.loads(SEEN.read_text(encoding="utf-8"))
    W, H, dpi = 8.0, 4.62, 200
    fig = plt.figure(figsize=(W, H), dpi=dpi, facecolor="white")
    fig.text(0.08 / W, (H - 0.08) / H, "The test", fontsize=11, fontweight="bold", color=INK, va="top")
    # two runs, drawn on a canvas in inches
    ax = fig.add_axes([0, (H - 1.86) / H, 1, 1.86 / H])
    ax.set_xlim(0, W)
    ax.set_ylim(0, 1.86)
    ax.axis("off")
    x0, x1, x2 = 0.95, 4.72, 6.28                                                  # start, takeover, end
    ax.add_patch(FancyArrowPatch((x0, 1.38), (x2, 1.38), arrowstyle="-|>", mutation_scale=9, color=GREY, lw=1.0, shrinkA=0, shrinkB=0))
    ax.text(x0, 1.45, "noise level 80", fontsize=8.5, color=GREY, va="bottom")
    ax.text(x2, 1.45, "0", fontsize=8.5, color=GREY, va="bottom", ha="right")
    ax.plot([x1, x1], [0.06, 1.44], color=GREY, lw=0.9, ls=(0, (3, 2)))
    ax.text(x1, 1.47, "the network takes over", fontsize=8.5, color=INK, va="bottom", ha="center")
    for y, name, what, dash in ((0.76, "seen", "exact field of its training images", "-"),
                                (0.12, "unseen", "exact field of as many images it never saw", (0, (3, 2)))):
        ax.text(0.08, y + 0.23, name, fontsize=10, color=INK, va="center", fontweight="bold")
        for a, b, text, face, edge, ls in ((x0, x1 - 0.06, what, "#e8f1f8", EXACT, dash),
                                           (x1 + 0.06, x2, "network", "#f2f2f2", GREY, "-")):
            ax.add_patch(FancyBboxPatch((a + 0.04, y + 0.04), b - a - 0.08, 0.38, boxstyle="round,pad=0.04,rounding_size=0.06",
                                        facecolor=face, edgecolor=edge, lw=1.1, ls=ls))
            ax.text((a + b) / 2, y + 0.23, text, fontsize=9.5, color=INK, ha="center", va="center")
        ax.text(x2 + 0.14, y + 0.23, "ends on one of them?", fontsize=9.5, color=INK, va="center")
    # the result
    fig.text(0.08 / W, 2.58 / H, "The result", fontsize=11, fontweight="bold", color=INK, va="top")
    fig.text(0.98 / W, 2.575 / H, "share of samples that end on one of the reference images", fontsize=9.5, color=GREY, va="top")
    left, side, gap, y0, h = 0.62, 2.2, 0.27, 0.58, 1.42
    for k, (key, title) in enumerate(MODELS):
        d = data[key]
        x = -np.log(np.array(d["s"]))
        seen, unseen, diff = (np.array(d["land"][a]) for a in ("seen", "unseen", "diff"))
        assert np.allclose(seen - unseen, diff, atol=1e-9)
        ax = fig.add_axes([(left + k * (side + gap)) / W, y0 / H, side / W, h / H])
        ax.fill_between(x, unseen, seen, color=BLEND, alpha=0.2, lw=0, zorder=1)
        ax.plot(x, unseen, color=GREY, lw=1.8, ls=(0, (4, 2)), marker="o", ms=4.6, mfc="white", mew=1.3, zorder=3)
        ax.plot(x, seen, color=INK, lw=2.0, marker="o", ms=4.6, zorder=4)
        ax.set_ylim(-0.05, 1.07)
        ax.set_xticks(-np.log([5, 1, 0.2, 0.05]), ["5", "1", "0.2", "0.05"], fontsize=9)
        ax.set_yticks([0, 0.5, 1], ["0%", "50%", "100%"] if k == 0 else ["", "", ""], fontsize=9)
        ax.grid(axis="y", color="#ececec", lw=0.8)
        ax.set_axisbelow(True)
        for e in ("top", "right"):
            ax.spines[e].set_visible(False)
        ax.set_title(title, fontsize=9.5, loc="left", pad=6, color=INK)
        note = dict(fontsize=8.5, ha="center", textcoords="offset points", linespacing=1.05)
        if k == 0:
            ax.annotate("seen", (x[2], 1), xytext=(0, -6), va="top", color=INK, **note)
            ax.annotate("unseen", (x[2], 0), xytext=(0, 6), va="bottom", color=GREY, **note)
            ax.annotate("specific to the\ntraining set", (x[2], 0.5), xytext=(0, 0), va="center", color=DARK_BLEND, **note)
        if k == 2:
            ax.annotate(f"gap: at most\n{100 * np.abs(diff).max():.0f} points", (x[5], 0.5), xytext=(6, 0), va="center", color=INK, **note)
        print(f"  {key}: largest gap {np.abs(diff).max():.3f}, seen {seen.tolist()}, unseen {unseen.tolist()}")
    fig.text((left + 1.5 * side + gap) / W, 0.12 / H, "noise level at which the network takes over", ha="center", fontsize=9.5, color=INK)
    fig.savefig(DOCS / "readme_held_out_test.png", dpi=dpi, facecolor="white", pad_inches=0)
    plt.close(fig)


# --------------------------------------------------------------------------------------------------- photo tiles
def native(cell: np.ndarray) -> np.ndarray:
    """The 32 x 32 image behind one enlarged cell of a saved grid, whose frame and its blur take 1.5 px a side."""
    pos = [(1.5 + (np.arange(32) + 0.5) * (n - 3) / 32).astype(int) for n in cell.shape[:2]]
    return (255 * cell[pos[0]][:, pos[1]] + 0.5).astype(np.uint8)


def photos() -> None:
    from make_paperB_figures import cells
    cols = range(8)                              # observed half, six completions, the training image
    sheet = np.zeros((32 * len(ROWS) * len(ITERS), 32 * len(cols), 3), np.uint8)
    for i, it in enumerate(ITERS):
        grid = cells(TRAIN / "figures" / f"grid_it{it}.png")
        for r, row in enumerate(ROWS):
            for c in cols:
                y = 32 * (i * len(ROWS) + r)
                sheet[y:y + 32, 32 * c:32 * c + 32] = native(grid[row][c])
    Image.fromarray(sheet).save(SITE / "training.png", optimize=True)
    Image.fromarray(np.hstack([np.vstack(pair_images(p)) for p in PAIRS])).save(SITE / "blends.png", optimize=True)
    for n in ("training.png", "blends.png"):
        print(f"  {n}: {Image.open(SITE / n).size}, {(SITE / n).stat().st_size / 1e3:.0f} kB")


# -------------------------------------------------------------------------------------------------- shared card
def card() -> None:
    W, H, side, gap, x0 = 8.0, 4.2, 2.3, 0.14, 0.42
    fig = plt.figure(figsize=(W, H), dpi=150, facecolor="white")
    fig.text(x0 / W, (H - 0.40) / H, "Conditional flows copy their training set", fontsize=21, fontweight="bold", color=INK, va="top")
    fig.text(x0 / W, (H - 0.82) / H, "When do they stop, and what stops them?", fontsize=14, color=GREY, va="top")
    for k, (n, key, title, _) in enumerate(PANELS):
        f, x = Flow(n, key), x0 + k * (side + gap)
        draw_flow(fig.add_axes([x / W, 0.52 / H, side / W, side / H]), f, 0.42)
        fig.text(x / W, 0.22 / H, title, fontsize=10.5, fontweight="bold", color=INK, va="bottom")
        fig.text((x + side) / W, 0.22 / H, f"{100 * f.blend:.0f}% end on a blend", fontsize=10.5, ha="right", va="bottom",
                 color=BLEND if f.blend else GREY)
    fig.savefig(SITE / "card.png", dpi=150, facecolor="white", pad_inches=0)
    plt.close(fig)
    print(f"  card.png: {Image.open(SITE / 'card.png').size}")


# --------------------------------------------------------------------------------------------- data of the page
def data() -> None:
    raw = json.loads(SEEN.read_text(encoding="utf-8"))
    models = [{"title": title, "s": raw[key]["s"],
               **{a: [round(v, 4) for v in raw[key]["land"][a]] for a in ("seen", "unseen", "diff", "lo", "hi")}}
              for key, title in MODELS]
    with open(TRAIN / "raw" / "metrics.csv", encoding="utf-8") as fh:
        spread = {int(float(r["iter"])): float(r["trace_cov_mean"]) for r in csv.DictReader(fh)}
    obj = {"test": models, "training": [{"iter": i, "spread": round(spread[i], 3)} for i in ITERS],
           "blends": [round(p, 4) for p in blend_shares()[1]]}
    text = ("// Written by scripts/figures/make_readme_figures.py from results/ and paper_mechanism/figures/.\n"
            "window.PAGE_DATA = " + json.dumps(obj, separators=(",", ":")) + ";\n")
    (SITE.parent / "data.js").write_text(text, encoding="utf-8", newline="\n")
    print(f"  data.js: {len(text) / 1e3:.1f} kB, blends {obj['blends']}, training {obj['training']}")


def main() -> None:
    jobs = {"flow": flow, "blends": blends, "test": test, "photos": photos, "card": card, "data": data}
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=jobs)
    only = ap.parse_args().only
    use_paper_style()
    SITE.mkdir(parents=True, exist_ok=True)
    for name, job in jobs.items():
        if only in (None, name):
            print(name)
            job()


if __name__ == "__main__":
    main()
