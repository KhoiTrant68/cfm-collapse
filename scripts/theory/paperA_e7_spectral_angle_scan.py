"""Scan the orientation of the triangle for the one that reproduces the archived counts of the spectral check.

The vertex angles are theta + 120k deg; the protocol is that of Table tab:spectral (spectral_criterion_check.run,
seed 11, 2048 sources). The archived counts are frac_bounded and nfev of the tri2 rows of
results/theory_spectral_20261020/summary.json.

    python -m scripts.theory.paperA_e7_spectral_angle_scan <ratio> <deg_lo> <deg_hi> <step> [workers]
"""
from __future__ import annotations

import json
import math
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from scripts.theory.spectral_criterion_check import Field, run, vertex_priors

OUT = pathlib.Path("results/paperA_e7_20261203/spectral_orientation")
B = 2.0


def tri(theta_deg):
    a = math.radians(theta_deg) + 2 * math.pi * np.arange(3) / 3
    return np.stack([np.cos(a), np.sin(a)], 1)


def job(args):
    ratio, th = args
    m = (math.exp(B) - 1) / (math.exp(B) + 2)
    wc = (1 - m * m) / (m * m)
    r = run(Field(tri(th), vertex_priors(3, B), ratio * wc), 2048, seed=11)
    return th, r["nfev"], [c["frac_bounded"] for c in r["checkpoints"]]


def main():
    ratio, lo, hi, step = map(float, sys.argv[1:5])
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 48
    arch = [c for c in json.loads(pathlib.Path("results/theory_spectral_20261020/summary.json").read_text())["configs"]
            if c["name"] == "tri2" and c.get("w_over_wc") == ratio][0]["result"]
    a_fb = [c["frac_bounded"] for c in arch["checkpoints"]]
    thetas = list(np.arange(lo, hi, step))
    rows = []
    with ProcessPoolExecutor(workers) as ex:
        for th, nfev, fb in ex.map(job, [(ratio, t) for t in thetas]):
            rows.append({"theta_deg": float(th), "nfev": nfev, "frac_bounded": fb,
                         "match_fracs": fb == a_fb, "match_nfev": nfev == arch["nfev"]})
            if fb == a_fb:
                print(json.dumps(rows[-1]), flush=True)
    tag = f"scan_r{ratio:g}_{lo:g}_{hi:g}_{step:g}"
    (OUT / f"{tag}.json").write_text(json.dumps({"ratio": ratio, "archived": {"nfev": arch["nfev"], "frac_bounded": a_fb},
                                                  "rows": rows}, indent=0))
    print("matches(fracs):", sum(r["match_fracs"] for r in rows), "matches(fracs+nfev):",
          sum(r["match_fracs"] and r["match_nfev"] for r in rows), "of", len(rows))


if __name__ == "__main__":
    main()
