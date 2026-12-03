"""Paper A, panel item S5 gap: why the rerun of the Table 7 (tab:spectral) protocol does not reproduce
the archived simplex rows of results/theory_spectral_20261020/summary.json bit for bit.

simplex(n) in spectral_criterion_check.py takes the left singular vectors of e = I - 11^T/n. e has the
singular value 1 with multiplicity n-1, so any orthonormal basis of 1^perp is a valid SVD: the basis
(and hence the orientation of the simplex relative to the fixed Gaussian sources of seed 11) is
whatever the LAPACK build returns. This script runs the unchanged protocol (Field, run from
spectral_criterion_check.py) with the atoms produced by different numpy/LAPACK builds, saved by
    <python> -I dump.py atoms_<env>.npz      (simplex(3), simplex(9) of that build)
and compares the bounded fractions with the archive.

    /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.paperA_e7_spectral_orientation
"""
from __future__ import annotations

import json
import math
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from scripts.theory.spectral_criterion_check import Field, run, vertex_priors

OUT = pathlib.Path("results/paperA_e7_20261203/spectral_orientation")
ARCH = pathlib.Path("results/theory_spectral_20261020/summary.json")
B = 2.0


def job(args):
    tag, name, ratio = args
    atoms = np.load(OUT / f"atoms_{tag}.npz")[name]
    n_v = len(atoms)
    m = (math.exp(B) - 1) / (math.exp(B) + n_v - 1)
    wc = (1 - m * m) / (m * m)
    res = run(Field(atoms, vertex_priors(n_v, B), ratio * wc), 2048, seed=11)
    return tag, name, ratio, [r["frac_bounded"] for r in res["checkpoints"]], res["nfev"]


def main():
    tags = sys.argv[1:] or ["bench", "ktv"]
    arch = {(c["name"], c["w_over_wc"]): ([r["frac_bounded"] for r in c["result"]["checkpoints"]], c["result"]["nfev"])
            for c in json.loads(ARCH.read_text())["configs"] if "w_over_wc" in c}
    jobs = [(t, n, r) for t in tags for n in ("tri2", "simplex8") for r in (0.5, 0.9, 1.1, 2.0, 5.0)]
    rows = []
    with ProcessPoolExecutor(max_workers=min(len(jobs), 20)) as ex:
        for tag, name, ratio, fb, nfev in ex.map(job, jobs):
            a_fb, a_nfev = arch[(name, ratio)]
            row = {"atoms_from": tag, "config": name, "w_over_wc": ratio, "frac_bounded": fb, "nfev": nfev,
                   "archived_frac_bounded": a_fb, "archived_nfev": a_nfev,
                   "bit_identical_fracs": fb == a_fb, "identical_nfev": nfev == a_nfev}
            rows.append(row)
            print(json.dumps(row), flush=True)
    meta = {t: {k: str(v) for k, v in np.load(OUT / f"atoms_{t}.npz").items() if k in ("numpy", "lapack")} for t in tags}
    (OUT / "summary.json").write_text(json.dumps({"atoms_meta": meta, "rows": rows}, indent=1))


if __name__ == "__main__":
    # run with OPENBLAS_NUM_THREADS=4 set in the environment (20 worker processes)
    main()
