"""Count the pairs among the 2000 CIFAR-10 images whose midpoint has only the two images as nearest images.

Under hard class labels the conjunction of two classes gives the midpoint z = (a + b)/2 of an image a of one
class and an image b of the other positive probability at every w >= 0 when nn(z) = {a, b}
(Proposition prop:shared-tie). Every other image x is farther from z than a and b exactly when
<x - a, x - b> > 0. The pixels are integers from 0 to 255 before scaling, and scaling and shifting all images
alike does not change the sign, so the test runs in integer arithmetic and has no rounding error.

    python -c "import torchvision; print(*torchvision.datasets.CIFAR10('data', train=True).targets, sep='\\n')" > targets.txt
    python scripts/theory/cifar_midpoint_pairs.py --data cifar2000_seed0.npz --targets targets.txt   # under a minute

cifar2000_seed0.npz holds the images X and their indices idx in the training split
(results/cifar_composition_replay/README.md); targets.txt holds the class of each training image, one per line.
"""
import argparse
import json
from pathlib import Path

import numpy as np

OUT = Path("results/cifar_midpoint_pairs_20261225")


def only_two_nearest(X):
    """ok[i, j]: every image other than i and j is farther from the midpoint of i and j than they are."""
    G = X @ X.T                                                # at most 3072 * 255^2 < 2^31 / 4, so int32 is exact
    n, big = np.diag(G).copy(), np.iinfo(np.int32).max
    ok = np.zeros(G.shape, dtype=bool)
    for i in range(len(G)):
        s = (n - G[i])[:, None] - G                            # <x_k - x_i, x_k - x_j> - <x_i, x_j>, k down, j across
        s[i] = big
        np.fill_diagonal(s, big)
        ok[i] = s.min(0).astype(np.int64) + G[i] > 0
    np.fill_diagonal(ok, False)
    assert (ok == ok.T).all()
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--targets", required=True)
    a = ap.parse_args()
    z = np.load(a.data)
    raw = (z["X"].astype(np.float64) + 1) * 127.5
    X = np.rint(raw).astype(np.int32)
    assert abs(raw - X).max() < 1e-4 and X.min() >= 0 and X.max() <= 255
    y = np.loadtxt(a.targets, dtype=int)[z["idx"]]
    ok, cross, upper = only_two_nearest(X), y[:, None] != y[None], np.triu(np.ones((len(X),) * 2, dtype=bool), 1)
    per_image = (ok & cross).sum(1)
    out = {"images": len(X), "pairs": int(upper.sum()), "pairs_only_two_nearest": int((ok & upper).sum()),
           "cross_class_pairs": int((cross & upper).sum()),
           "cross_class_pairs_only_two_nearest": int((ok & cross & upper).sum()),
           "cross_class_partners_per_image": {"min": int(per_image.min()), "median": float(np.median(per_image)),
                                              "max": int(per_image.max())},
           "images_per_class": np.bincount(y, minlength=10).tolist(),
           "class_of_each_image": "".join(map(str, y))}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in out.items() if k != "class_of_each_image"}))


if __name__ == "__main__":
    main()
