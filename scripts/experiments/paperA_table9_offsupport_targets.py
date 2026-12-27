"""Where the off-support samples of the CIFAR-10 networks lie: nearest images, pair midpoints, segments and hulls.

Regenerates Table tab:cifar-offsupport (called Table 9 in the file names).

The pass that wrote results/cifar_offatom_midpoints_20261125 (d1, d2, d_mid, d_seg, d_hull, d_lab, pair,
hull and label n_eff per sample) was run with an analysis script that was not kept. This script recomputes
every per-sample quantity from the stored samples and the training draw alone and rebuilds the table:

  samples   endpoints_last of exp3_cifar_heff_h{4,6}_s{0,1,2}_ckpt_60000.npz (768 per network, float16 as
            stored, at eps = 1e-4; rows = the training index of each sample's condition);
  training  network seed s was trained on its own draw of 2000 CIFAR-10 images
            (results/paperA_e7_20261203/offsupport_sscd/cifar2000_seed{s}.npz, the draw of
            InpaintingProblem.create(seed=s), rebuilt by scripts/theory/paperA_draw_geometry.py --write-draws [--batches DIR]);
  d1, d2    nearest and second-nearest training image (pixel L2, [-1, 1] scale);
  K = 32    nearest training images of each sample (as the archived JSON records);
  d_mid     distance to the nearest midpoint (a_i + a_j)/2 over pairs of the K images;
  d_seg     distance to the nearest segment [a_i, a_j] over the same pairs; pair = that pair (the "nearest
            pair" of the text and of paperA_e7_offsupport_sscd.py), lam the weight of pair[0] at the
            nearest point of its segment;
  d_hull    distance to the convex hull of the K images (nonnegative least squares with a stiff
            sum-to-one row, float64), hull n_eff = 1 / sum lam_k^2 of its weights;
  d_lab     distance to the label average sum_i w_i x_i over all 2000 images, w = softmax(-|y - y_i|^2 /
            (2 h^2)) with y the observed top half of the condition image (src.train_exp3.cond_vectors),
            label n_eff = 1 / sum w_i^2.
Off-support: d1 > d2 / 3. Near a target at ratio q: d_target <= q * d1.

Output: results/paperA_table9_20261206/{summary.json, per_sample.npz, table9.tex}, and the comparison
with every archived per-sample quantity and every archived table fraction.

    /mnt/data/khoitm8/envs/bench/bin/python scripts/experiments/paperA_table9_offsupport_targets.py
"""
from __future__ import annotations

import json
import pathlib

import numpy as np
from scipy.optimize import nnls

ROOT = pathlib.Path("/mnt/data/khoitm8/cfm-collapse")
SRC = ROOT / "results/cifar_offatom_midpoints_20261125"
DRAW = ROOT / "results/paperA_e7_20261203/offsupport_sscd"
OUT = ROOT / "results/paperA_table9_20261206"
K = 32
CUT = 2                      # eps = 1e-4


def hull_weights(A, x, rho=1e4):
    """Nearest point of conv(rows of A) to x: nonnegative least squares (Lawson-Hanson, exact active set)
    on [A^T; rho 1^T] lam = [x; rho], whose penalty row enforces sum lam = 1 to about |residual|^2/rho^2;
    the weights are then renormalised to sum 1."""
    M = np.vstack([A.T, rho * np.ones((1, len(A)))])
    lam, _ = nnls(M, np.concatenate([x, [rho]]), maxiter=50 * len(A))
    return lam / lam.sum()


def cond_vec(X):
    """Observed top half (rows 0-15 of each channel) of (n, 3072) CHW images: src.train_exp3.cond_vectors."""
    return X.reshape(-1, 3, 32, 32)[:, :, :16, :].reshape(len(X), -1)


def analyse(h, s):
    z = np.load(SRC / f"exp3_cifar_heff_h{h}_s{s}_ckpt_60000.npz")
    X = np.load(DRAW / f"cifar2000_seed{s}.npz")["X"].astype(np.float64)
    E = z["endpoints_last"].astype(np.float64).reshape(len(z["rows"]), -1)
    rows = z["rows"]
    xx = (X ** 2).sum(1)
    D2 = np.maximum((E ** 2).sum(1)[:, None] + xx[None] - 2 * E @ X.T, 0)
    order = np.argsort(D2, 1)
    d1 = np.sqrt(D2[np.arange(len(E)), order[:, 0]])
    d2 = np.sqrt(D2[np.arange(len(E)), order[:, 1]])
    Y = cond_vec(X)
    n = len(E)
    d_mid = np.empty(n); d_seg = np.empty(n); lam_seg = np.empty(n); pair = np.empty((n, 2), int)
    d_hull = np.empty(n); hull_neff = np.empty(n); d_lab = np.empty(n); lab_neff = np.empty(n)
    for i in range(n):
        nb = order[i, :K]
        A = X[nb]                                             # (K, 3072)
        x = E[i]
        G = A @ A.T
        b = A @ x
        xx_i = x @ x
        # midpoints
        dm2 = xx_i - (b[:, None] + b[None, :]) + (np.diag(G)[:, None] + 2 * G + np.diag(G)[None, :]) / 4
        iu = np.triu_indices(K, 1)
        j = np.argmin(dm2[iu])
        p, q = iu[0][j], iu[1][j]
        d_mid[i] = np.sqrt(max(dm2[p, q], 0))
        # nearest segment [a_i, a_j] over the same pairs; pair = its argmin, lam = weight of pair[0]
        gd = np.diag(G)
        uu = gd[:, None] - 2 * G + gd[None, :]
        np.fill_diagonal(uu, 1.0)
        t = np.clip((b[None, :] - b[:, None] - G + gd[:, None]) / uu, 0, 1)        # t[i, j]: from a_i to a_j
        ds2 = (xx_i - 2 * ((1 - t) * b[:, None] + t * b[None, :]) + (1 - t) ** 2 * gd[:, None]
               + 2 * t * (1 - t) * G + t ** 2 * gd[None, :])
        j = np.argmin(ds2[iu])
        p, q = iu[0][j], iu[1][j]
        pair[i] = (nb[p], nb[q]); lam_seg[i] = 1 - t[p, q]
        d_seg[i] = np.sqrt(max(ds2[p, q], 0))
        # hull
        lam = hull_weights(A, x)
        d_hull[i] = np.sqrt(max(xx_i - 2 * lam @ b + lam @ G @ lam, 0))
        hull_neff[i] = 1 / (lam ** 2).sum()
        # label average
        lg = -((Y - Y[rows[i]]) ** 2).sum(1) / (2 * h ** 2)
        w = np.exp(lg - lg.max()); w /= w.sum()
        d_lab[i] = np.linalg.norm(x - w @ X)
        lab_neff[i] = 1 / (w ** 2).sum()
    return dict(d1=d1, d2=d2, d_mid=d_mid, d_seg=d_seg, lam=lam_seg, pair=pair, d_hull=d_hull,
                n_eff=hull_neff, d_lab=d_lab, label_n_eff=lab_neff), z


def fractions(r):
    off = r["d1"] > r["d2"] / 3
    o = lambda m: float(m[off].mean()) if off.any() else float("nan")
    return {"off_support": float(off.mean()), "n_off": int(off.sum()),
            "near_midpoint_1/3": o(r["d_mid"] <= r["d1"] / 3),
            "near_midpoint_1/2": o(r["d_mid"] <= r["d1"] / 2),
            "near_hull_1/3": o(r["d_hull"] <= r["d1"] / 3),
            "near_label_average_1/3": o(r["d_lab"] <= r["d1"] / 3)}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, arrays, compare = [], {}, []
    for h in (4, 6):
        for s in (0, 1, 2):
            r, z = analyse(h, s)
            key = f"h{h}_s{s}"
            arrays.update({f"{key}_{k}": v for k, v in r.items()})
            fr = fractions(r)
            arch = json.loads((SRC / f"exp3_cifar_heff_h{h}_s{s}_ckpt_60000.json").read_text())["cutoffs"][CUT]
            fa = {"off_support": arch["off_atom"], "near_midpoint_1/3": arch["off"]["near_midpoint_1/3"],
                  "near_midpoint_1/2": arch["off"]["near_midpoint_1/2"], "near_hull_1/3": arch["off"]["near_hull_1/3"],
                  "near_label_average_1/3": arch["off"]["near_label_average_1/3"]}
            stored = {k: z[f"{k}_{CUT}"] for k in ("d1", "d2", "d_mid", "d_seg", "d_hull", "d_lab", "n_eff",
                                                    "label_n_eff", "pair", "lam")}
            dev = {}
            for k, v in stored.items():
                if k == "pair":
                    dev["pair_same"] = float(np.mean([set(a) == set(b) for a, b in zip(v.tolist(), r["pair"].tolist())]))
                else:
                    rel = np.abs(r[k] - v) / np.maximum(np.abs(v), 1e-12)
                    dev[f"{k}_max_abs"] = float(np.abs(r[k] - v).max())
                    dev[f"{k}_median_rel"] = float(np.median(rel))
            row = {"h": h, "seed": s, "regenerated": fr, "archived": fa,
                   "fractions_equal": all(abs(fr[k] - fa[k]) < 1e-6 for k in fa),
                   "per_sample_vs_archived": dev}
            rows.append(row)
            print(key, json.dumps(fr), "\n   archived", json.dumps(fa), "\n   equal", row["fractions_equal"],
                  json.dumps({k: round(v, 6) for k, v in dev.items()}), flush=True)
    tab = {}
    for h in (4, 6):
        rr = [r["regenerated"] for r in rows if r["h"] == h]
        tab[h] = {k: (min(x[k] for x in rr), max(x[k] for x in rr)) for k in rr[0] if k != "n_off"}
    (OUT / "summary.json").write_text(json.dumps({"script": "scripts/experiments/paperA_table9_offsupport_targets.py",
                                                  "K": K, "cutoff_eps": 1e-4, "rows": rows,
                                                  "table_ranges_over_seeds": {str(h): v for h, v in tab.items()},
                                                  "all_fractions_equal_archived": all(r["fractions_equal"] for r in rows)},
                                                 indent=1))
    np.savez_compressed(OUT / "per_sample.npz", **arrays)
    f3 = lambda a, b: f"${a:.3f}$" if round(a, 3) == round(b, 3) else f"${a:.3f}$--${b:.3f}$"
    f2 = lambda a, b: f"${a:.2f}$" if round(a, 2) == round(b, 2) else f"${a:.2f}$--${b:.2f}$"
    lines = [f"${h}$ & {f3(*t['off_support'])} & {f3(*t['near_midpoint_1/3'])} & {f3(*t['near_midpoint_1/2'])} & "
             f"{f2(*t['near_hull_1/3'])} & {f3(*t['near_label_average_1/3'])}\\\\" for h, t in tab.items()]
    (OUT / "table9.tex").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
