"""Paper B, panel 2026-12-03 R13: the seen/unseen readouts in a copy-detection feature space instead of pixels.

For the public model and the 2000-image model, seen and unseen reference sets (results/paperB_20261203 runs with
--save-endpoints), every endpoint and every reference image is embedded with SSCD (Pizzi et al. 2022,
sscd_disc_mixup torchscript; 32x32 images upsampled bilinearly to 224, ImageNet normalisation). Within the sample's
class, "feature copy" means cosine similarity > 0.5 to the nearest reference image (the replication threshold of
Somepalli et al. 2023). Readouts, seen and unseen:
  learned copy   share of the network's own samples that are feature copies of a reference image
  f=L at s       share whose net->exact endpoint (a reference image) is the learned endpoint's feature-nearest image
  f-land at s    share of exact->net endpoints that are feature copies; half-landing level, log-s interpolation

    PYTHONPATH=. python -m scripts.mechanism.paperB_feature_copies
"""
from __future__ import annotations

import json
import pathlib

import numpy as np
import torch
import torch.nn.functional as F
import torchvision

from scripts.mechanism.paperB_swap import crossing

E3 = pathlib.Path("results/paperB_20261203")
E1 = pathlib.Path("results/paperB_20261201/reference_sets")
SUB = pathlib.Path("/mnt/data/khoitm8/models/edm/subsets/data/edm_subsets")
SSCD = "/mnt/data/khoitm8/models/sscd/sscd_disc_mixup.torchscript.pt"
CIFAR = "/mnt/data/khoitm8/datasets/cifar10"
THR = 0.5
RUNS = {("public", "seen"): ("public_fold0", ("indices", E1 / "public_seen1000_indices.npy")),
        ("public", "unseen"): ("public_unseen", ("data", E1 / "cifar10_test.npz")),
        ("sub2000", "seen"): ("sub2000_seen", ("indices", SUB / "cifar10_sub2000_s0_indices.npy")),
        ("sub2000", "unseen"): ("sub2000_unseen", ("indices", E1 / "sub2000_disjoint_indices.npy"))}


def reference(spec, train_X, train_y):
    kind, path = spec
    if kind == "data":
        z = np.load(path)
        return z["X"].astype(np.float32), z["labels"].astype(np.int64)
    idx = np.load(path).astype(np.int64)
    return train_X[idx], train_y[idx]


@torch.no_grad()
def embed(model, X, dev, bs=500):
    out = []
    mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 3, 1, 1)
    for i in range(0, len(X), bs):
        x = torch.from_numpy(np.asarray(X[i:i + bs], dtype=np.float32)).to(dev).view(-1, 3, 32, 32)
        x = ((x.clamp(-1, 1) + 1) / 2)
        x = F.interpolate(x, size=224, mode="bilinear", align_corners=False)
        out.append(F.normalize(model((x - mean) / std), dim=1).cpu())
    return torch.cat(out)


def main():
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = torch.jit.load(SSCD, map_location=dev).eval()
    tr = torchvision.datasets.CIFAR10(root=CIFAR, train=True, download=False)
    train_X = (tr.data.transpose(0, 3, 1, 2).reshape(len(tr.data), -1).astype(np.float32) / 127.5 - 1)
    train_y = np.asarray(tr.targets, dtype=np.int64)
    res = {"threshold": THR, "model": SSCD, "runs": {}}
    for (m, arm), (run, spec) in RUNS.items():
        z = np.load(E3 / run / "swap_per_sample.npz")
        ep = np.load(E3 / run / "endpoints.npz")
        RX, Ry = reference(spec, train_X, train_y)
        lab = z["label"]
        swaps = np.asarray(z["swap_sigmas"], float)
        fR = embed(model, RX, dev)
        # per class: the within-class order used by the swap script (Exact(X[lab == c]))
        cls_idx = {c: np.where(Ry == c)[0] for c in np.unique(lab)}
        def nearest(feats):
            sim = np.zeros(len(lab)); nn = np.zeros(len(lab), dtype=np.int64)
            for c, ii in cls_idx.items():
                rows = np.where(lab == c)[0]
                S = feats[rows] @ fR[ii].T
                v, j = S.max(dim=1)
                sim[rows] = v.numpy(); nn[rows] = j.numpy()
            return sim, nn
        fL = embed(model, ep["learned"].astype(np.float32), dev)
        simL, nnL = nearest(fL)
        r = {"n": int(len(lab)), "learned_copy": float(np.mean(simL > THR)), "learned_sim_median": float(np.median(simL)),
             "f_eqL": {}, "f_land": {}}
        for s in swaps:
            r["f_eqL"][f"{s:g}"] = float(np.mean(z[f"net2exact@{s:g}:nn"] == nnL))
            simE, _ = nearest(embed(model, ep[f"exact2net@{s:g}"].astype(np.float32), dev))
            r["f_land"][f"{s:g}"] = float(np.mean(simE > THR))
        on = np.array([r["f_land"][f"{s:g}"] for s in swaps])
        v, st = crossing(swaps, on, 0.5, True)
        r["f_half_land"] = [float(swaps.max()) if st == "reached_at_max_s" else (float(swaps.min()) if st == "not_reached" else float(v)),
                            {"reached_at_max_s": ">=", "not_reached": "<"}.get(st, "=")]
        res["runs"][f"{m}|{arm}"] = r
        print(m, arm, json.dumps({k: r[k] for k in ("learned_copy", "learned_sim_median", "f_half_land")}),
              "f=L", r["f_eqL"], flush=True)
    (E3 / "FEATURE_COPIES.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    L = ["# Feature-space (SSCD) seen/unseen readouts (paper B, panel 2026-12-03, R13)", "",
         f"Feature copy: cosine similarity > {THR} to the nearest reference image of the class.", "",
         "| model | arm | learned copy | f=L s=5 | f=L s=1 | f=L s=0.5 | f-land s=1 | f-land s=0.2 | half f-land |",
         "|---|---|---|---|---|---|---|---|---|"]
    for k, r in res["runs"].items():
        m, arm = k.split("|")
        L.append(f"| {m} | {arm} | {r['learned_copy']:.3f} | {r['f_eqL']['5']:.3f} | {r['f_eqL']['1']:.3f} | "
                 f"{r['f_eqL']['0.5']:.3f} | {r['f_land']['1']:.3f} | {r['f_land']['0.2']:.3f} | "
                 f"{r['f_half_land'][1]}{r['f_half_land'][0]:.3g} |")
    (E3 / "FEATURE_COPIES.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
