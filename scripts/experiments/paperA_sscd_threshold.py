"""SSCD copy shares over a range of thresholds, and the threshold calibrated on held-out CIFAR-10 images
(panel item S20 of 2026-12-05).

The copy check of App. F.1 (paperA_e7_offsupport_sscd.py) counts a sample as a feature-space copy when its
SSCD cosine to a training image exceeds 0.5, a threshold set for full-resolution photographs; here the
images are 32x32 CIFAR-10 upsampled to 224. This script

  (1) sweeps the threshold c over 0.30-0.95 and reports, pooled over the three seeds of each bandwidth,
      the share of on-support, off-support and near-hull off-support samples whose nearest training image
      has cosine > c, and the share of off-support samples that are nearer the pixel average of their pair
      than either endpoint and above c (the blend statistic of the text);
  (2) calibrates c on held-out images: the 10000 CIFAR-10 test images are in no training draw, so their
      largest cosine to a network's 2000 training images is the null distribution of "not a copy" for
      that draw. c_q is its q-quantile (q = 0.95, 0.99, 0.999; the share of held-out images that the
      rule would call copies is then 1 - q), and the shares of (1) are reported at c_q, with Wilson 95%
      intervals on the pooled counts.

Per-sample cosines of the generated samples are read from results/paperA_e7_20261203/offsupport_sscd/
per_sample.npz (written by paperA_e7_offsupport_sscd.py); the held-out embeddings are computed here with
the same model and preprocessing (sscd_disc_mixup, 32 -> 224 bilinear, ImageNet normalisation).

    CUDA_VISIBLE_DEVICES=6 /mnt/data/khoitm8/envs/bench/bin/python scripts/experiments/paperA_sscd_threshold.py
Output: results/paperA_sscd_threshold_20261206/summary.json
"""
from __future__ import annotations

import json
import pathlib
import pickle
import sys

import numpy as np
import torch

ROOT = pathlib.Path("/mnt/data/khoitm8/cfm-collapse")
sys.path.insert(0, str(ROOT / "scripts/experiments"))
from paperA_e7_offsupport_sscd import SSCD, embed, wilson  # noqa: E402

E7 = ROOT / "results/paperA_e7_20261203/offsupport_sscd"
TEST = pathlib.Path("/mnt/data/khoitm8/datasets/cifar10/cifar-10-batches-py/test_batch")
OUT = ROOT / "results/paperA_sscd_threshold_20261206"
SWEEP = [round(c, 2) for c in np.arange(0.30, 0.951, 0.05)]
QUANTILES = (0.95, 0.99, 0.999)


def shares(ps, keys, c):
    out = {}
    for g in ("on", "off", "hull"):
        k = n = 0
        kb = 0
        for key in keys:
            off = ps[f"{key}_off"]; hull = ps[f"{key}_hull"]
            m = {"on": ~off, "off": off, "hull": hull}[g]
            nn = ps[f"{key}_nn_sim"][m]
            end = np.maximum(ps[f"{key}_cos_a"], ps[f"{key}_cos_b"])[m]
            mid = ps[f"{key}_cos_mid"][m]
            k += int((nn > c).sum()); n += int(m.sum())
            kb += int(((mid > c) & (mid > end)).sum())
        out[g] = {"copy": k / n, "copy_wilson95": wilson(k, n), "blend": kb / n, "blend_wilson95": wilson(kb, n),
                  "n": n}
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ps = dict(np.load(E7 / "per_sample.npz"))
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = torch.jit.load(SSCD, map_location=dev).eval()
    with open(TEST, "rb") as f:
        T = pickle.load(f, encoding="bytes")[b"data"].astype(np.float32) / 255.0 * 2 - 1     # (10000, 3072) CHW
    fT = embed(model, T, dev)
    null = {}
    for s in (0, 1, 2):
        X = np.load(E7 / f"cifar2000_seed{s}.npz")["X"].astype(np.float32)
        fX = embed(model, X, dev)
        null[s] = (fT @ fX.T).max(1).values.numpy()                 # held-out nearest-training cosine
        print("seed", s, "held-out max cosine: median", np.median(null[s]), "share > 0.5", (null[s] > 0.5).mean(),
              flush=True)
    pooled_null = np.concatenate([null[s] for s in (0, 1, 2)])
    res = {"script": "scripts/experiments/paperA_sscd_threshold.py", "n_heldout": int(len(T)),
           "heldout_null": {str(s): {"median": float(np.median(v)), "share_above_0.5": float((v > 0.5).mean()),
                                     "quantiles": {str(q): float(np.quantile(v, q)) for q in QUANTILES}}
                            for s, v in null.items()},
           "sweep": {}, "calibrated": {}}
    for h in (4, 6):
        keys = [f"h{h}_s{s}" for s in (0, 1, 2)]
        res["sweep"][str(h)] = {str(c): shares(ps, keys, c) for c in SWEEP}
        for q in QUANTILES:
            c = float(np.quantile(pooled_null, q))
            res["calibrated"].setdefault(str(q), {"threshold": c, "heldout_false_copy_share": float((pooled_null > c).mean())})
            res["calibrated"][str(q)][str(h)] = shares(ps, keys, c)
    res["at_0.5"] = {str(h): shares(ps, [f"h{h}_s{s}" for s in (0, 1, 2)], 0.5) for h in (4, 6)}
    (OUT / "summary.json").write_text(json.dumps(res, indent=1))
    np.savez_compressed(OUT / "heldout_null.npz", **{f"seed{s}": v for s, v in null.items()})
    for q, r in res["calibrated"].items():
        print(f"q={q} c={r['threshold']:.3f}", {h: {g: round(r[h][g]["copy"], 3) for g in ("on", "off", "hull")}
                                                 | {"blend_off": round(r[h]["off"]["blend"], 3)} for h in ("4", "6")})
    for h in ("4", "6"):
        print("h", h, "sweep off copy:", {c: round(v["off"]["copy"], 3) for c, v in res["sweep"][h].items()})


if __name__ == "__main__":
    main()
