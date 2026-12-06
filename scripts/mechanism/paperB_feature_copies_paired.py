"""Paper B, re-review 2026-12-05 (R13 residual): paired seen-minus-unseen intervals for the SSCD readouts.

Recomputes, per sample, the SSCD feature-space readouts of paperB_feature_copies.py (same model, same
preprocessing, same threshold, same runs) and stores them, then gives paired bootstrap 95% intervals over the
500 latents (B = 4000, as paperB_seen_unseen_stats.py) for:
  f-land at each swap level   difference of the shares of exact->net endpoints that are feature copies
  half f-land                 log ratio of the seen and unseen half-landing levels (log-s interpolation)
  learned copy                difference of the shares of the network's own samples that are feature copies
The two arms share network, latents and learned trajectory, so resampling the same latent indices in both arms
is the paired bootstrap. Writes results/paperB_rr_20261205/FEATURE_COPIES_PAIRED.{json,md} and the per-sample
similarities to feature_sims.npz.

    PYTHONPATH=. CUDA_VISIBLE_DEVICES=6 python -m scripts.mechanism.paperB_feature_copies_paired
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
import torch
import torchvision

from scripts.mechanism.paperB_feature_copies import CIFAR, E3, RUNS, SSCD, THR, embed, reference
from scripts.mechanism.paperB_seen_unseen_stats import half

OUT = pathlib.Path("results/paperB_rr_20261205")
B = 4000
SEED = 20261205


def ci(x):
    lo, hi = np.percentile(x, [2.5, 97.5])
    return [float(lo), float(hi)]


def sims(model, dev, run, spec, train_X, train_y):
    z = np.load(E3 / run / "swap_per_sample.npz")
    ep = np.load(E3 / run / "endpoints.npz")
    RX, Ry = reference(spec, train_X, train_y)
    lab = z["label"]
    swaps = np.asarray(z["swap_sigmas"], float)
    fR = embed(model, RX, dev)
    cls_idx = {c: np.where(Ry == c)[0] for c in np.unique(lab)}

    def nearest(feats):
        sim = np.zeros(len(lab))
        for c, ii in cls_idx.items():
            rows = np.where(lab == c)[0]
            sim[rows] = (feats[rows] @ fR[ii].T).max(dim=1).values.numpy()
        return sim

    out = {"label": lab, "swaps": swaps, "learned": nearest(embed(model, ep["learned"].astype(np.float32), dev))}
    for s in swaps:
        out[f"exact2net@{s:g}"] = nearest(embed(model, ep[f"exact2net@{s:g}"].astype(np.float32), dev))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = torch.jit.load(SSCD, map_location=dev).eval()
    tr = torchvision.datasets.CIFAR10(root=CIFAR, train=True, download=False)
    train_X = (tr.data.transpose(0, 3, 1, 2).reshape(len(tr.data), -1).astype(np.float32) / 127.5 - 1)
    train_y = np.asarray(tr.targets, dtype=np.int64)
    S = {k: sims(model, dev, run, spec, train_X, train_y) for k, (run, spec) in RUNS.items()}
    np.savez_compressed(OUT / "feature_sims.npz",
                        **{f"{m}|{arm}|{key}": v for (m, arm), d in S.items() for key, v in d.items()})
    rng = np.random.default_rng(SEED)
    res = {"threshold": THR, "bootstrap": {"B": B, "seed": SEED}, "models": {}}
    for m in ("public", "sub2000"):
        a, b = S[(m, "seen")], S[(m, "unseen")]
        assert np.array_equal(a["label"], b["label"])
        n, swaps = len(a["label"]), a["swaps"]
        idx = rng.integers(0, n, size=(B, n))
        r = {"n": n, "f_land": [], "learned_copy": {}}
        ca = np.stack([a[f"exact2net@{s:g}"] > THR for s in swaps]).astype(float)
        cb = np.stack([b[f"exact2net@{s:g}"] > THR for s in swaps]).astype(float)
        for j, s in enumerate(swaps):
            bd = ca[j][idx].mean(1) - cb[j][idx].mean(1)
            r["f_land"].append({"s": float(s), "seen": float(ca[j].mean()), "unseen": float(cb[j].mean()),
                                "diff": float(ca[j].mean() - cb[j].mean()), "ci": ci(bd)})
        va, ta = half(swaps, ca.mean(1)); vb, tb = half(swaps, cb.mean(1))
        bl = [math.log(half(swaps, ca[:, idx[k]].mean(1))[0]) - math.log(half(swaps, cb[:, idx[k]].mean(1))[0])
              for k in range(B)]
        r["half_f_land"] = {"seen": [va, ta], "unseen": [vb, tb], "log_ratio": math.log(va) - math.log(vb),
                            "log_ratio_ci": ci(np.array(bl)), "ratio": va / vb,
                            "ratio_ci": [float(math.exp(x)) for x in ci(np.array(bl))]}
        la, lb = (a["learned"] > THR).astype(float), (b["learned"] > THR).astype(float)
        r["learned_copy"] = {"seen": float(la.mean()), "unseen": float(lb.mean()), "diff": float(la.mean() - lb.mean()),
                             "ci": ci(la[idx].mean(1) - lb[idx].mean(1))}
        res["models"][m] = r
    (OUT / "FEATURE_COPIES_PAIRED.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    L = ["# SSCD feature-space readouts, paired seen-minus-unseen (paper B, re-review 2026-12-05, R13)", "",
         f"Feature copy: cosine similarity > {THR}. Paired bootstrap over latents, B={B}, seed {SEED}.", "",
         "| model | readout | seen | unseen | diff or ratio [95% CI] |", "|---|---|---|---|---|"]
    for m, r in res["models"].items():
        lc = r["learned_copy"]
        L.append(f"| {m} | learned copy | {lc['seen']:.3f} | {lc['unseen']:.3f} | {lc['diff']:+.3f} [{lc['ci'][0]:+.3f}, {lc['ci'][1]:+.3f}] |")
        for e in r["f_land"]:
            L.append(f"| {m} | f-land s={e['s']:g} | {e['seen']:.3f} | {e['unseen']:.3f} | {e['diff']:+.3f} [{e['ci'][0]:+.3f}, {e['ci'][1]:+.3f}] |")
        h = r["half_f_land"]
        L.append(f"| {m} | half f-land | {h['seen'][1]}{h['seen'][0]:.3g} | {h['unseen'][1]}{h['unseen'][0]:.3g} | "
                 f"ratio {h['ratio']:.2f} [{h['ratio_ci'][0]:.2f}, {h['ratio_ci'][1]:.2f}] |")
    (OUT / "FEATURE_COPIES_PAIRED.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
