"""Figure fig:swap of paper B (appendix in the 9-page layouts): swaps of the public model, image by image.

Two hybrids of the deterministic EDM sampler on CIFAR-10, 500 latents (seed 0):
  net->exact: trained denoiser for sigma > s, exact field at and below s;
  exact->net: exact field for sigma > s, trained denoiser at and below s.
The exact field is built from 1000 training images per class (fold 0; seen) or from the CIFAR-10 test set
(unseen), the reference density of Table tab:seen-unseen.

(a) Image grid, seen arm. For a few latents, the training image on which net->exact ends when the switch is at s
    (columns, s decreasing); the first column is the exact field from the start, the last one the nearest training
    image of the network's own endpoint. Frames: vermillion = the image nearest to the network's own sample,
    blue = the exact field's endpoint, grey = neither. The indices stored in swap_per_sample.npz are indices
    within the reference images of the latent's class (scripts/mechanism/n3_swap.py: Exact(X[lab == c]) after
    X, lab = X[idx], lab[idx] with idx = public_seen1000_indices.npy), and torchvision reads data_batch_1..5 in
    order, so the image is X[idx][Y[idx] == label][nn] with X, Y read here from the same python batches.
(b) Readouts against s, seen (solid, filled) and unseen (dashed, hollow): =L = share of net->exact endpoints that
    are the reference image nearest to the network's own sample; landing = share of exact->net endpoints on a
    reference image (d1/d2 < 1/3).

Reads results/paperB_20261201/{e1_public_seen1000, e1_public_unseen}/swap_per_sample.npz (the runs of Table
tab:seen-unseen; e1_public_seen1000 = results/paperB_20261203/public_fold0). Asserts that =L at s = 1, 5 equals
tab:seen-unseen and the landing shares equal results/paperB_e6_20261203/bertrand_axis.json (quoted in the text).
Usage: PYTHONPATH=. python scripts/figures/make_swap_figure.py [--cifar DIR]
Writes paper_mechanism/figures/fig_swap.pdf, fig_swap.json and fig_swap_tiles.npz. Without the CIFAR-10
folder the image tiles of panel (a) are read back from fig_swap_tiles.npz (saved by an earlier run).
"""
from __future__ import annotations

import argparse
import json
import pickle
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from scripts.figures.figstyle import COLORS, FULL_W, lead_text, panel_title, style
from scripts.figures.figstyle_paperB import (NEUTRAL_FRAME, TEXT_FS, TITLE_FS, assert_close, legend_strip, save_fixed,
                                             seen_kw, unseen_kw, use_paperB_style)

ROOT = Path("results/paperB_20261201")
SEEN_RUN, UNSEEN_RUN = "e1_public_seen1000", "e1_public_unseen"
SEEN_IDX = ROOT / "reference_sets" / "public_seen1000_indices.npy"
BERTRAND = Path("results/paperB_e6_20261203/bertrand_axis.json")
TAB_EQL = {"seen": {5: 0.384, 1: 0.900}, "unseen": {5: 0.396, 1: 0.896}}   # Table tab:seen-unseen, public row
RATIO = 1.0 / 3.0
OUT = Path("paper_mechanism/figures/fig_swap.pdf")
TILES = OUT.with_name("fig_swap_tiles.npz")
CIFAR_DEFAULT = Path("/mnt/data/khoitm8/datasets/cifar10/cifar-10-batches-py")
GRID_S = (5.0, 2.0, 1.0, 0.5, 0.2)
LEARNED, EXACT = COLORS["learned"], COLORS["exact"]


def load_cifar(d: Path):
    xs, ys = [], []
    for i in range(1, 6):
        with open(d / f"data_batch_{i}", "rb") as f:
            b = pickle.load(f, encoding="bytes")
        xs.append(b[b"data"]); ys += b[b"labels"]
    x = np.concatenate(xs).reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1)
    return x, np.asarray(ys)


def pick_sources(z, k: int = 3) -> list[int]:
    """Sources whose exact and learned endpoints differ, and whose net->exact image switches
    from another image to the network's own as s decreases (the generic case); one per class."""
    L, E = z["learned:nn"], z["exact:nn"]
    out, seen = [], set()
    for i in range(len(L)):
        if L[i] == E[i] or z["label"][i] in seen:
            continue
        seq = [z[f"net2exact@{s:g}:nn"][i] for s in GRID_S]
        if seq[0] != L[i] and seq[-1] == L[i] and len(set(seq)) >= 2:
            out.append(i); seen.add(z["label"][i])
        if len(out) == k:
            break
    return out


def frame(ax, color, lw=1.4):
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(True); s.set_color(color); s.set_linewidth(lw)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cifar", type=Path, default=CIFAR_DEFAULT)
    args = ap.parse_args()
    use_paperB_style()
    zs = {arm: np.load(ROOT / run / "swap_per_sample.npz") for arm, run in (("seen", SEEN_RUN),
                                                                            ("unseen", UNSEEN_RUN))}
    z = zs["seen"]
    rows = pick_sources(z)
    by_class, tiles = None, None
    try:
        X, Y = load_cifar(args.cifar)
        idx = np.load(SEEN_IDX)
        X, Y = X[idx], Y[idx]                                   # fold 0: 1000 training images per class
        by_class = {c: X[Y == c] for c in np.unique(Y)}
        assert all(z[k].max() < len(by_class[0]) for k in ("learned:nn", "exact:nn"))
    except OSError as err:
        # Fallback: the tiles drawn by an earlier run (same rows, same order).
        print(f"CIFAR-10 not readable ({err}); using the saved tiles {TILES}")
        tiles = np.load(TILES)["tiles"]

    W, H = FULL_W, 2.38                                 # fixed canvas (printed height was 2.40 in)
    fig = plt.figure(figsize=(W, H))
    ncol = len(GRID_S) + 2
    ts, tg = 0.38, 0.03                                  # tile and gap (inches)
    y_title = H - 0.36                                   # baseline of both panel titles, under the key of (b)
    tile_top = y_title - 0.31                            # room for the two-line column heads
    gl = fig.add_gridspec(len(rows), ncol, left=0.04 / W, right=(0.04 + ncol * ts + (ncol - 1) * tg) / W,
                          top=tile_top / H, bottom=(tile_top - len(rows) * ts - (len(rows) - 1) * tg) / H,
                          wspace=tg / ts, hspace=tg / ts)
    heads = ["exact\nonly"] + [rf"$s={s:g}$" for s in GRID_S] + ["network\nonly"]
    record = {"rows": []}
    for r, i in enumerate(rows):
        L, E = int(z["learned:nn"][i]), int(z["exact:nn"][i])
        idx = [E] + [int(z[f"net2exact@{s:g}:nn"][i]) for s in GRID_S] + [L]
        record["rows"].append({"source": int(i), "class": int(z["label"][i]), "index_in_class": idx})
        cls = int(z["label"][i])
        for c, j in enumerate(idx):
            ax = fig.add_subplot(gl[r, c])
            ax.imshow(by_class[cls][j] if by_class is not None else tiles[r, c], interpolation="nearest")
            frame(ax, LEARNED if j == L else (EXACT if j == E else NEUTRAL_FRAME))
            if r == 0:
                ax.set_title(heads[c], fontsize=TEXT_FS, pad=2.5, linespacing=1.0)
    lead_text(fig, 0.04 / W, y_title / H, "a", r"training image reached, exact field from $s$ on",
              fontsize=TITLE_FS, va="baseline")
    y_grid_bot = tile_top - len(rows) * ts - (len(rows) - 1) * tg
    fig.text((0.04 + (ncol * ts + (ncol - 1) * tg) / 2) / W, (y_grid_bot - 0.06) / H,
             r"switch later ($s\downarrow$) $\rightarrow$", fontsize=TEXT_FS, ha="center", va="top",
             color="#444444")
    # The frame colours are explained in the caption (with grey, which this footer left out); at the 5.5 in
    # width the footer was wider than panel (a) and stuck out of the figure.

    xb, yb_ = 3.52, 0.5
    ax = fig.add_axes([xb / W, yb_ / H, (W - 0.06 - xb) / W, (y_title - 0.06 - yb_) / H])
    bert = json.loads(BERTRAND.read_text(encoding="utf-8"))["public"]
    for arm, kwf in (("unseen", unseen_kw), ("seen", seen_kw)):
        za = zs[arm]
        s = np.asarray(za["swap_sigmas"], float)
        eql = [float(np.mean(za[f"net2exact@{v:g}:nn"] == za["learned:nn"])) for v in s]
        land = [float(np.mean(za[f"exact2net@{v:g}:d1"] / za[f"exact2net@{v:g}:d2"] < RATIO)) for v in s]
        assert_close(f"fig:swap =L {arm} vs tab:seen-unseen", [eql[list(s).index(5.0)], eql[list(s).index(1.0)]],
                     [TAB_EQL[arm][5], TAB_EQL[arm][1]])
        assert_close(f"fig:swap landing {arm} vs bertrand_axis.json", land, [bert[arm][f"{v:g}"] for v in s], 1e-9)
        ax.plot(s, eql, zorder=4, **kwf(marker="o", ms=3.2))
        ax.plot(s, land, zorder=4, **kwf(marker="s", ms=3.2))
        record[arm] = {"s": s.tolist(), "eqL": eql, "landing": land}
    sp = np.array(record["seen"]["s"])
    lo, hi = sp.min() / 1.25, sp.max() * 1.25
    ax.set_xscale("log"); ax.set_xlim(hi, lo); ax.set_ylim(-0.03, 1.05)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticks([5, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.02])
    ax.set_xticklabels(["5", "2", "1", "0.5", "0.2", "0.1", "0.05", "0.02"])
    ax.minorticks_off()
    ax.set_xlabel("swap level $s$\n" + r"(sampling runs left $\to$ right)", linespacing=1.1)
    ax.set_ylabel("share of samples")
    # Direct labels, each in empty space next to its curve (both readouts spelled out in the caption).
    ax.text(3.0, 0.66, "$=$L", color="#222222", fontsize=TEXT_FS, ha="right", va="center")
    ax.text(0.42, 0.30, "landing", color="#222222", fontsize=TEXT_FS, ha="left", va="center")
    from matplotlib.lines import Line2D
    # seen/unseen key above panel (b), outside its data area (it used to sit in the lower right corner)
    legend_strip(fig, [Line2D([], [], **seen_kw(ms=3.2)), Line2D([], [], **unseen_kw(ms=3.2))],
                 ["seen (training images)", "unseen (test images)"], y_top=H - 0.03,
                 x_center=W - 1.3)
    panel_title(ax, "b", "public model, seen and unseen")
    style(ax)

    save_fixed(fig, OUT)
    if by_class is not None:                                     # keep the tiles for machines without CIFAR-10
        ims = [[by_class[int(z["label"][i])][j] for j in rec["index_in_class"]]
               for i, rec in zip(rows, record["rows"])]
        np.savez_compressed(TILES, tiles=np.array(ims))
    OUT.with_suffix(".json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    print("wrote", OUT, "rows", rows)


if __name__ == "__main__":
    main()
