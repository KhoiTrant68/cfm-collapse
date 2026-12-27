"""Larger source samples for the simplex of the spectral check, at 1.1 and 2 times the threshold w_c.

See Table tab:spectral.

Same protocol as spectral_criterion_check.py (RK4 to t = 1/2, then RK45 rtol 1e-8 in the fast
time), with independent chunks of 2048 Gaussian sources (seeds 20261203 + k). A source is counted
as certified-trapped at fast time u = 1e4 when |xi| <= rho(kappa)/2 with the analytic certified
radius rho(kappa) = (lam_t - kappa)/C of Lemma S5.1 (lam_t certified by interval Cholesky in
paperA_certified_sink.py; C = 2(1 + 2w)). Floating-point trajectories (GAP as in the proof file).

    OMP_NUM_THREADS=1 /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.paperA_simplex_sampling --chunks 32
"""
from __future__ import annotations

import argparse
import json
import math
import multiprocessing as mp
import pathlib

import numpy as np

from scripts.theory.paperA_certified_sink import run_states
from scripts.theory.spectral_criterion_check import Field, simplex_fixed, vertex_priors

OUT = pathlib.Path("results/theory_spectral_20261206/certified_sink/simplex_sampling.json")  # 2026-12-03: paperA_proofs_20261203


def _chunk(args):
    ratio, k = args
    B, n_v = 2.0, 9
    m = (math.exp(B) - 1) / (math.exp(B) + n_v - 1)
    wc = (1 - m * m) / (m * m)
    w = ratio * wc
    fld = Field(simplex_fixed(n_v), vertex_priors(n_v, B), w)
    lam_t = float(-np.linalg.eigvalsh(fld.H0()).max()) * (1 - 1e-6)
    C = 2 * (1 + 2 * w)
    _, states, taus = run_states(fld, 2048, 20261203 + k, 1e-8, 1e-10)
    out = []
    for S, tau in zip(states, taus):
        t = -math.expm1(-tau)
        kappa = math.exp(-2 * tau) / t ** 2
        rho = (lam_t - kappa) / C
        nrm = np.linalg.norm(S, axis=1)
        out.append({"proxy": int((nrm < 5).sum()), "certified": int((nrm <= rho / 2).sum())})
    return ratio, k, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chunks", type=int, default=32)
    ap.add_argument("--procs", type=int, default=64)
    args = ap.parse_args()
    tasks = [(r, k) for r in (1.1, 2.0) for k in range(args.chunks)]
    res = {}
    with mp.get_context("fork").Pool(args.procs) as pool:
        for ratio, k, out in pool.imap_unordered(_chunk, tasks):
            res.setdefault(str(ratio), []).append(out)
            print(ratio, k, out[-1], flush=True)
    summ = {}
    for r, lst in res.items():
        n = 2048 * len(lst)
        summ[r] = {"sources": n,
                   "proxy_at_u": [sum(o[j]["proxy"] for o in lst) for j in range(4)],
                   "certified_at_u": [sum(o[j]["certified"] for o in lst) for j in range(4)],
                   "u": [1e1, 1e2, 1e3, 1e4]}
        c = summ[r]["certified_at_u"][-1]
        # exact (Clopper-Pearson) 95% interval for the certified fraction
        from scipy.stats import beta as Beta
        lo = 0.0 if c == 0 else Beta.ppf(0.025, c, n - c + 1)
        hi = Beta.ppf(0.975, c + 1, n - c)
        summ[r]["certified_fraction"] = c / n
        summ[r]["cp95"] = [lo, hi]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(summ, indent=1))
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
