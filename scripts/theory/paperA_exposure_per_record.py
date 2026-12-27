"""Per-record exposure of the exact label-noise field on the CIFAR-10 inpainting problem (numbers of the Impact Statement).

    CUDA_VISIBLE_DEVICES="" PYTHONPATH=. python scripts/theory/paperA_exposure_per_record.py

For the training set of results/exp3/exp3_cifar_ddpm_h{4,5,6} (N = 2000 CIFAR-10 images, seed 0,
label y^i = observed top half), the exact field at a query y returns record j with probability
p_j^(h)(y) (Theorem thm:endpoint). This reports, at the 48 evaluation conditions of
scripts/theory/reeval_exp3_cifar_ddpm.py (query y = y^i, i = linspace(0, N-1, 48)) and over all N
training conditions:

  * the self-weight p_i^(h)(y^i): the one-query success probability of an adversary who holds the
    label y^i and wants the image a_i (the inpainting threat model of Carlini et al. 2023, Sec. 5.3);
  * the largest weight max_j p_j^(h)(y^i);
  * n_eff = 1 / sum_j p_j^2 (the mean over the 48 conditions is the number printed in the paper);
  * the number of queries M needed for a record to be returned at least once with probability 1/2,
    M = ceil(log 2 / -log(1 - p));
  * whether each label is a vertex of the convex hull of the labels (then an adversary-chosen
    query y = y^i + lam * u, with <u, y^j - y^i> < 0 for all j != i, gives p_i -> 1 as lam -> inf).
    The vertex test is a Frank-Wolfe separation certificate on the Gram matrix (vertex_flags).
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import torch

from src.metrics.kernel_theory import kernel_weights, n_eff
from src.problems.inpainting import InpaintingProblem
from src.train_exp3 import cond_vectors

DATA_ROOT = "/mnt/data/khoitm8/datasets/cifar10"
OUT = Path("results/paperA_exposure_20261214")
HS = (4.0, 5.0, 6.0)


def q(v):
    v = np.asarray(v, dtype=float)
    return {"min": float(v.min()), "median": float(np.median(v)), "max": float(v.max()),
            "mean": float(v.mean())}


def budget(p):
    return math.inf if p <= 0 else (1 if p >= 0.5 else math.ceil(math.log(2) / -math.log1p(-p)))


def vertex_flags(Y: np.ndarray, iters: int = 20000) -> tuple[list[bool], float]:
    """Certify that each row y^i of Y is a vertex of conv(Y).

    Frank-Wolfe on min_{lam in simplex} |sum_j lam_j d_j|^2, d_j = y^j - y^i (j != i), run on the
    Gram matrix. With w = sum_j lam_j d_j, the direction u = -w separates y^i from the others
    whenever <u, d_j> < 0 for every j, i.e. min_j (D D^T lam)_j > 0; that is checked exactly from
    the Gram entries and is a certificate (a label without one is reported as not certified, not
    as interior). Returns the flags and the smallest certified margin min_j <u,d_j>/(|u| |d_j|).
    """
    G = Y @ Y.T
    N = Y.shape[0]
    flags, margins = [], []
    for i in range(N):
        o = np.r_[0:i, i + 1:N]
        K = G[np.ix_(o, o)] - G[o, i][:, None] - G[i, o][None, :] + G[i, i]   # d_j . d_l
        lam = np.zeros(N - 1)
        j0 = int(np.argmin(np.diag(K)))
        lam[j0] = 1.0
        s_ = K[:, j0].copy()                                                   # D D^T lam
        ok = False
        for _ in range(iters):
            if s_.min() > 0:
                ok = True
                break
            j = int(np.argmin(s_))
            ww, wd, dd = float(lam @ s_), float(s_[j]), float(K[j, j])
            den = ww - 2 * wd + dd
            gam = 1.0 if den <= 0 else min(1.0, max(0.0, (ww - wd) / den))
            lam *= 1 - gam
            lam[j] += gam
            s_ = (1 - gam) * s_ + gam * K[:, j]
        flags.append(ok)
        if ok:
            nu = math.sqrt(max(float(lam @ s_), 0.0))
            margins.append(float((s_ / (nu * np.sqrt(np.diag(K)))).min()))
    return flags, (min(margins) if margins else float("nan"))


def main():
    problem = InpaintingProblem.create(N=2000, seed=0, data_root=DATA_ROOT, mask_kind="bottom_half",
                                       dataset="cifar10", cond_kind="inpaint")
    Y = cond_vectors(problem).to(torch.float64)
    N = Y.shape[0]
    idx48 = sorted(set(np.linspace(0, N - 1, 48).round().astype(int).tolist()))
    out = {"N": N, "k": int(Y.shape[1]), "conditions_48": idx48, "h": {}}
    for h in HS:
        self_w, max_w, neffs = [], [], []
        for i in range(N):
            w = kernel_weights(Y[i], Y, h)
            self_w.append(float(w[i]))
            max_w.append(float(w.max()))
            neffs.append(n_eff(w))
        sw48 = [self_w[i] for i in idx48]
        mw48 = [max_w[i] for i in idx48]
        ne48 = [neffs[i] for i in idx48]
        out["h"][f"{h:g}"] = {
            "at_48": {"self_weight": q(sw48), "max_weight": q(mw48), "n_eff": q(ne48),
                      "self_is_max": int(sum(abs(a - b) < 1e-15 for a, b in zip(sw48, mw48))),
                      "queries_for_half_self": q([budget(p) for p in sw48]),
                      "self_weight_per_condition": sw48},
            "all_N": {"self_weight": q(self_w), "max_weight": q(max_w), "n_eff": q(neffs),
                      "self_weight_ge_0.5": int(sum(p >= 0.5 for p in self_w)),
                      "self_weight_le_1/N": int(sum(p <= 1.0 / N for p in self_w)),
                      "queries_for_half_self": q([budget(p) for p in self_w])},
        }
        print(f"h={h:g}: 48 conds self {q(sw48)} max {q(mw48)} neff mean {np.mean(ne48):.3f}")
        print(f"       all N self {q(self_w)}")
    (OUT).mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(out, indent=1))
    flags, mmin = vertex_flags(Y.numpy())
    out["hull_vertices"] = {"certified": int(sum(flags)), "of": N, "smallest_certified_margin": mmin}
    print(f"hull vertices certified: {sum(flags)}/{N} (smallest margin {mmin:.3g})", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(out, indent=1))
    print(f"wrote {OUT / 'summary.json'}")


if __name__ == "__main__":
    main()
