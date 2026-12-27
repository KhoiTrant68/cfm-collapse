"""Do copy filters flag typical blends of CIFAR-10 images?

See Table tab:blend-filters.

Groups of blends of the 2000 training images of seed 0:
  selected   midpoints of the eight selected pairs of appendix F.2;
  random     midpoints of the twelve random pairs of mutual nearest neighbours (seed 20261108);
  classes    midpoints of 2000 pairs drawn from the 494279 pairs from different classes whose midpoint has only the two
             images as nearest ones, the condition of Proposition prop:shared-tie (seed 20261226);
  flow_w*    endpoints of the exact conjunction of two classes, 24 sources for each of the 45 pairs of classes
             (scripts/theory/cifar_class_conjunction.py).
Filters:
  ratio      flagged if the nearest training image is at most a third as far as the second nearest;
  SSCD       flagged if the largest cosine to a training image exceeds c, for c = 0.5, the threshold used for the networks,
             and the thresholds that flag 1% and 0.1% of the held-out images (results/paperA_sscd_threshold_20261206).
The held-out images are the 10000 CIFAR-10 test images against the same 2000 training images (stored cosines). As for every
SSCD cosine of the paper, pixels are clamped to [-1, 1]; this changes only endpoints that have negative weights.

    python scripts/experiments/cifar_blend_filters.py --data cifar2000_seed0.npz --sscd sscd_disc_mixup.torchscript.pt

Needs torch; about ten minutes on a CPU. Without --sscd only the ratio test runs, and nothing is written.
"""
import argparse
import json
from pathlib import Path

import numpy as np

from cifar_neardup_composition import SELECTED
from paperA_e7_offsupport_sscd import embed, wilson

OUT = Path("results/cifar_blend_filters_20261226")
FLOW = Path("results/cifar_class_conjunction_20261226")
CLASSES = Path("results/cifar_midpoint_pairs_20261225/summary.json")
THRESHOLDS = Path("results/paperA_sscd_threshold_20261206")
RANDOM = Path("results/cifar_composition_random_20261108/random")
SEED, DRAWN = 20261226, 2000


def groups(X, y):
    """Name -> weights of the images in each blend of the group, one row per blend; X: pixel values 0..255."""
    n = len(X)

    def midpoints(pairs):
        W = np.zeros((len(pairs), n))
        for k, (i, j) in enumerate(pairs):
            W[k, [i, j]] = 0.5
        return W

    G = X @ X.T                                                              # exact: integers below 2^53
    g = np.diag(G)
    rng, drawn = np.random.default_rng(SEED), []
    while len(drawn) < DRAWN:
        i, j = sorted(rng.integers(n, size=2).tolist())
        if y[i] == y[j] or (i, j) in drawn:
            continue
        margin = np.delete(G[i, j] + g - G[i] - G[j], [i, j])                # <x-a, x-b> for every other image x
        if margin.min() > 0:
            drawn.append((i, j))
    out = {"selected": midpoints(SELECTED),
           "random": midpoints(sorted(tuple(map(int, p.stem.split("_")[1:3])) for p in RANDOM.glob("pair_*_B1.json"))),
           "classes": midpoints(drawn)}
    for p in sorted(FLOW.glob("endpoints_w*.json"), key=lambda p: float(p.stem.split("_w")[1])):
        d = json.loads(p.read_text(encoding="utf-8"))
        W = midpoints([r[3:5] for r in d["table"]])
        for k, r in enumerate(d["table"]):
            if not r[5]:
                W[k] = 0
                for i, v in d["weights"][str(r[0])].items():
                    W[k, int(i)] = v
        out["flow_w" + p.stem.split("_w")[1]] = W
    return out


def rate(mask):
    return {"flagged": int(mask.sum()), "of": int(mask.size), "share": round(float(mask.mean()), 4),
            "wilson95": [round(v, 4) for v in wilson(int(mask.sum()), int(mask.size))]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--sscd")
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()
    X = np.load(a.data)["X"].astype(np.float64)                             # pixels in [-1, 1]
    X255 = np.rint((X + 1) * 127.5)
    assert np.abs(X255 / 127.5 - 1 - X).max() < 1e-6
    y = np.array(list(json.loads(CLASSES.read_text(encoding="utf-8"))["class_of_each_image"]), dtype=int)
    blends = groups(X255, y)
    assert len(blends["selected"]) == 8 and len(blends["random"]) == 12
    res = {"script": "scripts/experiments/cifar_blend_filters.py", "seed": SEED, "groups": {}}
    Z = {k: W @ X for k, W in blends.items()}
    for k, z in Z.items():
        d = np.sort(np.sqrt(np.maximum((z ** 2).sum(1)[:, None] - 2 * z @ X.T + (X ** 2).sum(1), 0)), axis=1)[:, :2]
        res["groups"][k] = {"blends": len(z), "ratio_test": rate(d[:, 0] <= d[:, 1] / 3),
                            "least_ratio": round(float((d[:, 0] / d[:, 1]).min()), 4)}
    if not a.sscd:
        print(json.dumps(res, indent=1))
        return
    import torch
    model = torch.jit.load(a.sscd, map_location="cpu").eval()
    t = json.loads((THRESHOLDS / "summary.json").read_text(encoding="utf-8"))["calibrated"]
    thresholds = {"0.5": 0.5, "1% of held-out": t["0.99"]["threshold"], "0.1% of held-out": t["0.999"]["threshold"]}
    null = np.load(THRESHOLDS / "heldout_null.npz")["seed0"]
    res["thresholds"] = thresholds
    res["held_out"] = {"images": len(null), "median_cosine": round(float(np.median(null)), 4),
                       "sscd": {n: rate(null > c) for n, c in thresholds.items()}}
    F, keep = embed(model, X, "cpu"), {}
    for k, z in Z.items():
        C = (embed(model, z, "cpu") @ F.T).numpy()
        top = C.max(1)
        own = np.where(blends[k] > 0, C, np.inf).min(1)                     # the image of positive weight it resembles least
        other = np.where(blends[k] > 0, -np.inf, C).max(1)
        keep[k] = np.stack([top, own, other], 1).astype(np.float32)
        res["groups"][k] |= {
            "largest_cosine": {q: round(float(v), 4) for q, v in zip(("min", "median", "max"), np.quantile(top, (0, 0.5, 1)))},
            "sscd": {n: rate(top > c) for n, c in thresholds.items()},
            "sscd_both_images": {n: rate(own > c) for n, c in thresholds.items()},
            "nearest_image_is_one_of_its_own": round(float((top > other).mean()), 4)}
        print(k, {n: v["share"] for n, v in res["groups"][k]["sscd"].items()}, flush=True)
    stored = {tuple(s["pair"]): max(s["cos_a"], s["cos_b"], s["max_cos_other"]) for s in json.loads(Path(
        "results/cifar_composition_neardup_20261210/summary.json").read_text(encoding="utf-8"))["selected_pairs_of_the_paper"]}
    res["largest_difference_from_the_stored_cosines"] = round(float(max(
        abs(stored[p] - keep["selected"][i, 0]) for i, p in enumerate(SELECTED))), 5)
    a.out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(a.out / "cosines.npz", **keep)                      # largest, least over its own images, largest over others
    (a.out / "summary.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
