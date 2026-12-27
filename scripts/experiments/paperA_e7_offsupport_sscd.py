"""SSCD copy-detection check of the off-support samples of the CIFAR-10 networks.

The samples are those of Table tab:cifar-offsupport.

Inputs (read only):
  results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h{4,6}_s{0,1,2}_ckpt_60000.npz
     endpoints_last (768,3,32,32) float16 samples at eps=1e-4 (cutoff index 2), d1_2/d2_2 nearest and
     second-nearest pixel distances, pair_2 the training pair whose midpoint is nearest, d_hull_2 etc.
  Training draw of network seed s: first 2000 indices of torch.randperm(50000, manual_seed(s)) of the
     CIFAR-10 train batches (InpaintingProblem.create(seed=s)); read from OUT/cifar2000_seed{s}.npz, which
     scripts/theory/paperA_draw_geometry.py --write-draws [--batches DIR] rebuilds from the batches.
     Checked: nearest-neighbour pixel distances recomputed from that draw reproduce d1_2 to <5e-4 (float16
     rounding) for every h and seed; seeds 1, 2 do NOT match the seed-0 draw.
SSCD: sscd_disc_mixup torchscript, 32x32 -> 224 bilinear, ImageNet normalisation, L2-normalised
(the standard SSCD preprocessing).

Per sample: cosine to the nearest training image in SSCD space (max over the 2000), cosine to the
two endpoints a, b of its nearest-midpoint pair and to the pixel average (a+b)/2.
A sample is a feature copy when the cosine exceeds 0.5.
Off-support (as in the paper): d1 > d2/3 at eps=1e-4.
Intervals: Wilson 95% for shares pooled over the three seeds; per-seed shares are also listed.

    /mnt/data/khoitm8/envs/bench/bin/python scripts/experiments/paperA_e7_offsupport_sscd.py
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
import torch
import torch.nn.functional as F

ROOT = pathlib.Path("/mnt/data/khoitm8/cfm-collapse")
SRC = ROOT / "results/cifar_offatom_midpoints_20261125"
OUT = ROOT / "results/paperA_e7_20261203/offsupport_sscd"
SSCD = "/mnt/data/khoitm8/models/sscd/sscd_disc_mixup.torchscript.pt"
THR = 0.5


def wilson(k, n, z=1.959964):
    if n == 0:
        return [float("nan"), float("nan")]
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [max(0.0, c - hw), min(1.0, c + hw)]


@torch.no_grad()
def embed(model, X, dev, bs=256):
    out = []
    mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 3, 1, 1)
    for i in range(0, len(X), bs):
        x = torch.from_numpy(np.asarray(X[i:i + bs], dtype=np.float32)).to(dev).view(-1, 3, 32, 32)
        x = (x.clamp(-1, 1) + 1) / 2
        x = F.interpolate(x, size=224, mode="bilinear", align_corners=False)
        out.append(F.normalize(model((x - mean) / std), dim=1).cpu())
    return torch.cat(out)


def share(mask):
    k, n = int(mask.sum()), int(mask.size)
    return {"k": k, "n": n, "share": (k / n if n else float("nan")), "wilson95": wilson(k, n)}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = torch.jit.load(SSCD, map_location=dev).eval()
    per_sample = {}
    pooled = {}
    rows = []
    for h in (4, 6):
        for s in (0, 1, 2):
            X = np.load(OUT / f"cifar2000_seed{s}.npz")["X"].astype(np.float32)
            fX = embed(model, X, dev)
            z = np.load(SRC / f"exp3_cifar_heff_h{h}_s{s}_ckpt_60000.npz")
            E = z["endpoints_last"].astype(np.float32).reshape(len(z["rows"]), -1)
            fE = embed(model, E, dev)
            sim = fE @ fX.T
            nn_sim, nn_idx = sim.max(1)
            pair = z["pair_2"]
            mid = 0.5 * (X[pair[:, 0]] + X[pair[:, 1]])
            fM = embed(model, mid, dev)
            cos_a = (fE * fX[pair[:, 0]]).sum(1).numpy()
            cos_b = (fE * fX[pair[:, 1]]).sum(1).numpy()
            cos_m = (fE * fM).sum(1).numpy()
            cos_ab = (fX[pair[:, 0]] * fX[pair[:, 1]]).sum(1).numpy()
            nn_sim = nn_sim.numpy()
            # pixel nearest neighbour (index) for comparison with the SSCD nearest neighbour
            d2 = (E ** 2).sum(1)[:, None] + (X ** 2).sum(1)[None] - 2 * E @ X.T
            pix_nn = d2.argmin(1)
            off = z["d1_2"] > z["d2_2"] / 3
            hull = off & (z["d_hull_2"] <= z["d1_2"] / 3)
            midh = off & (z["d_mid_2"] <= z["d1_2"] / 2)
            cos_end = np.maximum(cos_a, cos_b)
            groups = {"on_support": ~off, "off_support": off, "off_near_hull_1/3": hull,
                      "off_near_midpoint_1/2": midh}
            key = f"h{h}_s{s}"
            per_sample[key] = dict(nn_sim=nn_sim, nn_idx=nn_idx.numpy(), pix_nn=pix_nn, cos_a=cos_a, cos_b=cos_b,
                                   cos_mid=cos_m, cos_ab=cos_ab, off=off, hull=hull, midh=midh)
            for g, m in groups.items():
                r = {"h": h, "seed": s, "group": g, "n": int(m.sum()),
                     "copy_nn": share(nn_sim[m] > THR),
                     "copy_endpoint": share(cos_end[m] > THR),
                     "copy_pixel_average": share(cos_m[m] > THR),
                     "mid_gt_endpoint_and_copy": share((cos_m[m] > THR) & (cos_m[m] > cos_end[m])),
                     "sscd_nn_is_pixel_nn": share(nn_idx.numpy()[m] == pix_nn[m]),
                     "sscd_nn_in_pair": share((nn_idx.numpy()[m] == pair[m, 0]) | (nn_idx.numpy()[m] == pair[m, 1])),
                     "median_nn_sim": float(np.median(nn_sim[m])) if m.any() else None,
                     "median_cos_endpoint": float(np.median(cos_end[m])) if m.any() else None,
                     "median_cos_pixel_average": float(np.median(cos_m[m])) if m.any() else None}
                rows.append(r)
                P = pooled.setdefault((h, g), {k: [] for k in ("nn", "end", "mid", "midwin")})
                P["nn"].append(nn_sim[m]); P["end"].append(cos_end[m]); P["mid"].append(cos_m[m])
                P["midwin"].append((cos_m[m] > THR) & (cos_m[m] > cos_end[m]))
            print(key, json.dumps({g: [x for x in rows if x["group"] == g and x["h"] == h and x["seed"] == s][0]["copy_nn"]
                                   for g in groups}), flush=True)
    pooled_rows = []
    for (h, g), P in pooled.items():
        nn = np.concatenate(P["nn"]); end = np.concatenate(P["end"]); mid = np.concatenate(P["mid"])
        mw = np.concatenate(P["midwin"])
        pooled_rows.append({"h": h, "group": g, "n": int(nn.size), "copy_nn": share(nn > THR),
                            "copy_endpoint": share(end > THR), "copy_pixel_average": share(mid > THR),
                            "mid_gt_endpoint_and_copy": share(mw),
                            "median_nn_sim": float(np.median(nn)) if nn.size else None,
                            "median_cos_endpoint": float(np.median(end)) if nn.size else None,
                            "median_cos_pixel_average": float(np.median(mid)) if nn.size else None})
    (OUT / "summary.json").write_text(json.dumps({"threshold": THR, "cutoff_eps": 1e-4, "per_seed": rows,
                                                  "pooled_over_seeds": pooled_rows,
                                                  "interval": "Wilson 95% on the pooled count (samples pooled over 3 seeds)",
                                                  "torch": torch.__version__}, indent=1))
    np.savez_compressed(OUT / "per_sample.npz", **{f"{k}_{f}": v for k, d in per_sample.items() for f, v in d.items()})
    for r in pooled_rows:
        print(r["h"], r["group"], r["n"], "nn>0.5", r["copy_nn"]["share"], r["copy_nn"]["wilson95"],
              "end>0.5", r["copy_endpoint"]["share"], "mid>0.5", r["copy_pixel_average"]["share"],
              "midwin", r["mid_gt_endpoint_and_copy"]["share"], "med nn", r["median_nn_sim"])


if __name__ == "__main__":
    main()
