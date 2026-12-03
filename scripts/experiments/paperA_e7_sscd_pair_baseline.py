"""Baseline for paperA_e7_offsupport_sscd.py: SSCD cosine between the pixel average (a+b)/2 of each
off-support sample's nearest-midpoint pair and the nearer of its endpoints a, b (eps = 1e-4 samples).
Shows how far 'feature copy of the pixel average' can be told apart from 'copy of an endpoint'."""
import json, pathlib
import numpy as np, torch
from scripts.experiments.paperA_e7_offsupport_sscd import OUT, SRC, SSCD, embed

dev = torch.device("cuda")
model = torch.jit.load(SSCD, map_location=dev).eval()
res = {}
for h in (4, 6):
    vals = []
    for s in (0, 1, 2):
        X = np.load(OUT / f"cifar2000_seed{s}.npz")["X"].astype(np.float32)
        z = np.load(SRC / f"exp3_cifar_heff_h{h}_s{s}_ckpt_60000.npz")
        off = z["d1_2"] > z["d2_2"] / 3
        p = z["pair_2"][off]
        fa, fb = embed(model, X[p[:, 0]], dev), embed(model, X[p[:, 1]], dev)
        fm = embed(model, 0.5 * (X[p[:, 0]] + X[p[:, 1]]), dev)
        vals.append(torch.maximum((fm * fa).sum(1), (fm * fb).sum(1)).numpy())
    v = np.concatenate(vals)
    res[h] = {"n": int(v.size), "median_cos_avg_to_nearer_endpoint": float(np.median(v)), "share_gt_0.5": float((v > 0.5).mean())}
    print(h, res[h])
(OUT / "pair_average_baseline.json").write_text(json.dumps(res, indent=1))
