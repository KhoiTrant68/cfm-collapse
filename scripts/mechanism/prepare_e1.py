"""E0 of docs/plan/paperB_gpu_plan_2026-12-01.md: reference sets for the disjoint-reference control (E1).

Writes into --out:
  cifar10_test.npz                 X (float32, in [-1, 1], flat 3072), labels: the 10,000 CIFAR-10 test images
                                   (never seen by any model; the unseen reference for the public model)
  public_seen1000_indices.npy      1000 training images per class (seed 0): a seen reference of the same size as the
                                   test set, so the public model's seen and unseen references differ only in being seen
  <name>_disjoint_indices.npy      for each --subset name=indices.npy: 50 training images per class that are not in
                                   that subset (seed 0), the same size as the subset itself
  reference_sets.json              sizes, seeds and overlaps, for the record

    python prepare_e1.py --cifar-root <dir with cifar-10-batches-py> --out <dir> \
        --subset sub500s0=<cifar10_sub500_s0_indices.npy> --subset sub500s1=<...> --subset sub2000=<...>
"""
from __future__ import annotations

import argparse
import json
import pathlib

import numpy as np
import torchvision


def flat(data):
    return (data.transpose(0, 3, 1, 2).reshape(len(data), -1).astype(np.float32) / 127.5 - 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cifar-root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--subset", action="append", default=[], metavar="NAME=INDICES.npy")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    train = torchvision.datasets.CIFAR10(root=a.cifar_root, train=True, download=False)
    test = torchvision.datasets.CIFAR10(root=a.cifar_root, train=False, download=False)
    lab = np.asarray(train.targets)
    np.savez(out / "cifar10_test.npz", X=flat(test.data), labels=np.asarray(test.targets, dtype=np.int64))
    info = {"seed": a.seed, "test": {"n": len(test.data)}}

    seen = np.sort(np.concatenate([rng.choice(np.where(lab == c)[0], 1000, replace=False) for c in range(10)]))
    np.save(out / "public_seen1000_indices.npy", seen)
    info["public_seen1000"] = {"n": int(len(seen)), "per_class": 1000}

    subsets = {}
    for spec in a.subset:
        name, path = spec.split("=", 1)
        sub = np.load(path).astype(np.int64)
        subsets[name] = set(sub.tolist())
        per = int(np.bincount(lab[sub], minlength=10).max())
        dis = []
        for c in range(10):
            pool = np.setdiff1d(np.where(lab == c)[0], sub)
            dis.append(rng.choice(pool, per, replace=False))
        dis = np.sort(np.concatenate(dis))
        assert not (set(dis.tolist()) & subsets[name])
        np.save(out / f"{name}_disjoint_indices.npy", dis)
        info[name] = {"subset_n": int(len(sub)), "per_class": per, "disjoint_n": int(len(dis)), "subset_file": path}
    names = sorted(subsets)
    info["subset_overlaps"] = {f"{p}&{q}": len(subsets[p] & subsets[q]) for i, p in enumerate(names) for q in names[i + 1:]}
    (out / "reference_sets.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
