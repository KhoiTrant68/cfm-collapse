"""Spread of the counts of the spectral check for the simplex in d = 8 over random orientations of the simplex.

Rows simplex8 of Table tab:spectral. Haar rotations applied to simplex(9); protocol of
spectral_criterion_check.run, seed 11, 2048 sources.

    python -m scripts.theory.paperA_e7_simplex8_rotations <ratio> <n_rot>
"""
from __future__ import annotations

import json
import math
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import special_ortho_group

from scripts.theory.spectral_criterion_check import Field, run, simplex, vertex_priors

OUT = pathlib.Path("results/paperA_e7_20261203/spectral_orientation")


def job(args):
    ratio, k = args
    R = special_ortho_group.rvs(8, random_state=1000 + k)
    atoms = simplex(9) @ R.T
    m = (math.exp(2.0) - 1) / (math.exp(2.0) + 8)
    wc = (1 - m * m) / (m * m)
    r = run(Field(atoms, vertex_priors(9, 2.0), ratio * wc), 2048, seed=11)
    return k, r["nfev"], [c["frac_bounded"] for c in r["checkpoints"]]


def main():
    ratio, n = float(sys.argv[1]), int(sys.argv[2])
    with ProcessPoolExecutor(min(n, 48)) as ex:
        rows = [{"rot_seed": 1000 + k, "nfev": nf, "frac_bounded": fb} for k, nf, fb in ex.map(job, [(ratio, k) for k in range(n)])]
    fin = np.array([r["frac_bounded"][-1] for r in rows])
    u10 = np.array([r["frac_bounded"][0] for r in rows])
    s = {"ratio": ratio, "rows": rows, "final_min": fin.min(), "final_max": fin.max(), "final_sd": fin.std(ddof=1),
         "u10_min": u10.min(), "u10_max": u10.max()}
    (OUT / f"simplex8_rotations_r{ratio:g}.json").write_text(json.dumps(s, indent=0, default=float))
    print(json.dumps({k: v for k, v in s.items() if k != "rows"}, default=float))


if __name__ == "__main__":
    main()
