"""Draw samples of a CIFAR-10 network trained with label noise above their nearest training images, by copy test.

Figure fig:network-samples of paper_theory.

    PYTHONPATH=. python scripts/figures/make_network_samples_figure.py [--write-images]

Samples: endpoints_last of results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h4_s0_ckpt_60000.npz (h = 4, seed 0;
    RK4 to eps = 1e-4 from 16 sources at each of 48 training conditions: the second integration of
    Appendix app:kernel-protocol).
Copy tests of the text: ratio = d1_2 / d2_2 of the same file, the pixel distance to the nearest training image over that
    to the second nearest (a copy up to 1/3); cosine = h4_s0_nn_sim of
    results/paperA_e7_20261203/offsupport_sscd/per_sample.npz, the largest SSCD cosine to a training image (a copy
    above 0.5).
Panels: samples that both tests call copies, that only SSCD does, that neither does (no sample passes the ratio test
    alone). Each shows the first such sample of each of the first conditions that have one, above the training image
    nearest to it in pixels; the largest cosine can belong to another image. Bold: a copy by that test.

The training images of this figure and of the class pairs in Figure fig:composition(c) are in
results/cifar_figure_images_20261226/training_images.npz (uint8, 32 x 32 x 3, keyed by the index in the seed-0 draw).
--write-images cuts them from results/paperA_e7_20261203/offsupport_sscd/cifar2000_seed0.npz, which
scripts/theory/paperA_draw_geometry.py --write-draws rebuilds from the CIFAR-10 batches.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from figstyle_paperA import GREY, INK, assert_inside_canvas, lead_text, use_paper_style

SAMPLES = Path("results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h4_s0_ckpt_60000.npz")
SCORES = Path("results/paperA_e7_20261203/offsupport_sscd/per_sample.npz")
DRAW = Path("results/paperA_e7_20261203/offsupport_sscd/cifar2000_seed0.npz")
CLASSES = Path("results/cifar_class_conjunction_20261226/endpoints_w0.json")
IMAGES = Path("results/cifar_figure_images_20261226/training_images.npz")
OUT = Path("paper_theory/figures/fig_network_samples.pdf")
RATIO, COSINE = 1 / 3, 0.5                                  # the two thresholds of Section sec:intervention-tests


def load() -> dict[str, np.ndarray]:
    with np.load(SAMPLES) as z, np.load(SCORES) as s:
        d = dict(x=z["endpoints_last"].astype(float), ratio=z["d1_2"] / z["d2_2"], condition=z["rows"],
                 cosine=s["h4_s0_nn_sim"], nearest=s["h4_s0_pix_nn"])
        assert np.array_equal(s["h4_s0_off"], d["ratio"] > RATIO)
    return d


def panels(d: dict[str, np.ndarray]) -> list[tuple[str, int, int, list[int]]]:
    """title, number of samples, number of conditions that have one, the samples drawn"""
    by_ratio, by_sscd = d["ratio"] <= RATIO, d["cosine"] > COSINE
    assert not (by_ratio & ~by_sscd).any()
    out = []
    for title, mask, n in (("copies by both tests", by_ratio & by_sscd, 6),
                           ("copies by SSCD only", ~by_ratio & by_sscd, 4),
                           ("copies by neither", ~by_ratio & ~by_sscd, 4)):
        first: dict[int, int] = {}                          # condition -> its first sample in this group
        for i in np.flatnonzero(mask):
            first.setdefault(int(d["condition"][i]), int(i))
        out.append((title, int(mask.sum()), len(first), list(first.values())[:n]))
    return out


def write_images(d: dict[str, np.ndarray]) -> None:
    table = json.loads(CLASSES.read_text(encoding="utf-8"))["table"]
    pairs = [min((r for r in table if r[1:3] == p), key=lambda r: r[0])[3:5] for p in ([0, 1], [8, 9])]
    index = {int(d["nearest"][i]) for *_, idx in panels(d) for i in idx} | {i for p in pairs for i in p}
    with np.load(DRAW) as z:
        x = np.rint((z["X"].astype(float) + 1) * 127.5).astype(np.uint8).reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1)
    IMAGES.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(IMAGES, **{str(i): x[i] for i in sorted(index)})
    print("wrote", IMAGES, "with", len(index), "images")


def draw(d: dict[str, np.ndarray]) -> None:
    use_paper_style()
    # Fixed canvas: the 6.75 in text width of the ICML layout.
    W, side, gap, between, left = 6.75, 0.41, 0.02, 0.16, 0.44
    H = 0.20 + 2 * side + gap + 0.27
    top, y_ratio = H - 0.20, 0.24
    fig = plt.figure(figsize=(W, H))
    x = left
    with np.load(IMAGES) as images:
        for name, (title, count, conditions, idx) in zip("abc", panels(d)):
            lead_text(fig, x / W, (H - 0.165) / H, name, f"{title}: {count}", fontsize=8, color=INK)
            for i in idx:
                sample = (d["x"][i].clip(-1, 1).transpose(1, 2, 0) + 1) / 2
                for row, im in enumerate((sample, images[str(int(d["nearest"][i]))])):
                    ax = fig.add_axes((x / W, (top - side - row * (side + gap)) / H, side / W, side / H))
                    ax.imshow(im, interpolation="none")      # native 32 x 32 pixels, no resampling
                    ax.set_axis_off()
                for y, value, copy in ((y_ratio, d["ratio"][i], d["ratio"][i] <= RATIO),
                                       (y_ratio - 0.115, d["cosine"][i], d["cosine"][i] > COSINE)):
                    fig.text((x + side / 2) / W, y / H, f"{value:.2f}", fontsize=7, ha="center", va="top",
                             color=INK, fontweight="bold" if copy else "normal")
                x += side + gap
            x += between - gap
            print(f"({name}) {title}: {count}, under {conditions} conditions; samples {idx}")
    for text, y, va in (("sample", top - side / 2, "center"), ("nearest", top - 1.5 * side - gap, "center"),
                        ("ratio", y_ratio, "top"), ("cosine", y_ratio - 0.115, "top")):
        fig.text((left - 0.05) / W, y / H, text, fontsize=7, ha="right", va=va, color=GREY)
    assert_inside_canvas(fig)
    fig.savefig(OUT, pad_inches=0.0)
    print("wrote", OUT)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write-images", action="store_true", help=f"write {IMAGES} from {DRAW}")
    data = load()
    if ap.parse_args().write_images:
        write_images(data)
    draw(data)
