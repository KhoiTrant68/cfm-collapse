"""E3 reference sets for paper B (panel 2026-12-03: R9 seen-fold spread, S6 deduplicated unseen reference).

Writes into --out:
  public_fold{1..4}_indices.npy   four more seen references for the public model, 1000 training images per class each,
                                  disjoint from each other and from results/paperB_20261201/.../public_seen1000 (fold 0)
  cifar10_test_dedup.npz          X, labels, kept: the CIFAR-10 test set without the test images closest to the
                                  training set in pixel L2 (an approximation of ciFAIR-10, Barz and Denzler 2020, which
                                  replaces about 3.3% of the test images; we do not load its files): a test image is
                                  dropped if its nearest training image is closer than the 3.3% quantile of that
                                  distance over the test set, or if that distance is below 0.7 times the distance to
                                  its second-nearest training image
  e3_reference_sets.json          sizes, seeds, thresholds, overlaps

    python -m scripts.mechanism.prepare_e3 --cifar-root <dir> --e1 results/paperB_20261201/reference_sets --out <dir>
"""
from __future__ import annotations

import argparse
import json
import pathlib

import numpy as np
import torch
import torchvision


def flat(data):
    return data.transpose(0, 3, 1, 2).reshape(len(data), -1).astype(np.float32) / 127.5 - 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cifar-root", required=True)
    ap.add_argument("--e1", required=True, help="folder with public_seen1000_indices.npy and cifar10_test.npz")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--dup-quantile", type=float, default=0.033)
    ap.add_argument("--dup-ratio", type=float, default=0.7)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    e1 = pathlib.Path(a.e1)
    train = torchvision.datasets.CIFAR10(root=a.cifar_root, train=True, download=False)
    lab = np.asarray(train.targets)
    rng = np.random.default_rng(a.seed)
    fold0 = np.load(e1 / "public_seen1000_indices.npy")
    folds = [[] for _ in range(4)]
    for c in range(10):
        pool = rng.permutation(np.setdiff1d(np.where(lab == c)[0], fold0))
        assert len(pool) == 4000
        for k in range(4):
            folds[k].append(pool[1000 * k:1000 * (k + 1)])
    info = {"seed": a.seed, "folds": {}}
    allf = [set(fold0.tolist())]
    for k in range(4):
        f = np.sort(np.concatenate(folds[k]))
        assert all(not (set(f.tolist()) & s) for s in allf)
        allf.append(set(f.tolist()))
        np.save(out / f"public_fold{k + 1}_indices.npy", f)
        info["folds"][f"fold{k + 1}"] = {"n": int(len(f)), "per_class": 1000}

    z = np.load(e1 / "cifar10_test.npz")
    T = torch.from_numpy(z["X"]); X = torch.from_numpy(flat(train.data))
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    T, X = T.to(dev), X.to(dev)
    sq = (X ** 2).sum(1)
    d = []
    for i in range(0, len(T), 500):
        t = T[i:i + 500]
        dd = ((t ** 2).sum(1, keepdim=True) - 2 * t @ X.T + sq[None]).clamp_min(0).sqrt()
        d.append(dd.topk(2, dim=1, largest=False)[0].cpu())
    d = torch.cat(d).numpy().astype(np.float64)
    th = float(np.quantile(d[:, 0], a.dup_quantile))
    drop = (d[:, 0] < th) | (d[:, 0] < a.dup_ratio * d[:, 1])
    keep = np.where(~drop)[0]
    np.savez(out / "cifar10_test_dedup.npz", X=z["X"][keep], labels=z["labels"][keep], kept=keep)
    info["test_dedup"] = {"n_test": int(len(T)), "dropped": int(drop.sum()), "kept": int(len(keep)),
                          "distance_threshold": th, "dup_quantile": a.dup_quantile, "dup_ratio": a.dup_ratio,
                          "dropped_per_class": np.bincount(z["labels"][drop], minlength=10).tolist()}
    (out / "e3_reference_sets.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
