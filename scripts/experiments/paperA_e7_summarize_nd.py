"""Summarise the learned guided label averages in d = 8 and d = 32, from the archived runs and the reruns.

See Table tab:learned-composition-nd. Archived runs: results/learned_composition_nd_20261125; reruns:
results/paperA_e7_20261203/learned_composition_nd.

Per (variant, d, r): seeds finished, midpoint occupancy at eps = 1e-5, delta = 0.05 (max over seeds, as the
table; mean with a Student-t 95% interval over seeds, df = n_seeds - 1; pooled share with a Wilson 95% interval
over all sources of all seeds), the range over seeds of the 'neither atom nor midpoint' fraction, and the exact
midpoint probability under the sources. Arms whose solver did not finish are listed separately.

    python scripts/experiments/paperA_e7_summarize_nd.py
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
from scipy import stats

ROOT = pathlib.Path("/mnt/data/khoitm8/cfm-collapse/results")
SRC = {"archived": ROOT / "learned_composition_nd_20261125", "rerun": ROOT / "paperA_e7_20261203/learned_composition_nd"}
OUT = ROOT / "paperA_e7_20261203/learned_composition_nd_summary.json"
EPS, DL = 1e-5, 0.05


def wilson(k, n, z=1.959964):
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [max(0.0, c - hw), min(1.0, c + hw)]


def tci(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return [float("nan"), float("nan")]
    h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / math.sqrt(len(v))
    return [float(v.mean() - h), float(v.mean() + h)]


def main():
    runs = {}
    for origin, path in SRC.items():
        for f in sorted(path.glob("d*_seed*/summary.json")):
            s = json.loads(f.read_text())
            if "arms" not in s:
                continue
            runs[(s["variant"], s["dim"], s["seed"])] = (origin, s)
    table, failures = [], []
    for variant in ("cfm_v", "cfm_x_a", "cfm_x_s"):
        for d in (8, 32, 128):
            sel = {k: v for k, v in runs.items() if k[0] == variant and k[1] == d}
            for r in (0.0, 0.9, 2.0, 5.0, 10.0):
                occ, none, exact, seeds, n_src = [], [], None, [], None
                for (_, _, seed), (origin, s) in sorted(sel.items()):
                    arm = [a for a in s["arms"] if a["r"] == r]
                    if not arm:
                        continue
                    a = arm[0]
                    if "by_eps" not in a:
                        failures.append({"variant": variant, "dim": d, "seed": seed, "r": r, "origin": origin,
                                         "error": a.get("error")})
                        continue
                    e = [x for x in a["by_eps"] if x["eps"] == EPS][0]
                    occ.append(e[f"occ_{DL}"]); none.append(e[f"none_{DL}"]); seeds.append(seed)
                    exact = a["exact_midpoint_probability_sources"]
                    n_src = s.get("n_sources", 1024)
                if not seeds:
                    continue
                k = int(round(sum(o * n_src for o in occ)))
                table.append({"variant": variant, "dim": d, "r": r, "seeds": seeds,
                              "origins": [runs[(variant, d, sd)][0] for sd in seeds],
                              "exact": exact, "occ_per_seed": occ, "occ_max": max(occ),
                              "occ_mean": float(np.mean(occ)), "occ_mean_t95": tci(occ),
                              "occ_pooled_k": k, "occ_pooled_n": n_src * len(seeds),
                              "occ_pooled_wilson95": wilson(k, n_src * len(seeds)),
                              "none_range": [min(none), max(none)], "none_mean": float(np.mean(none)),
                              "none_mean_t95": tci(none)})
    OUT.write_text(json.dumps({"eps": EPS, "delta": DL, "rows": table, "unfinished_arms": failures,
                               "intervals": "occ_mean_t95: Student-t 95% over seeds (df = n-1); "
                                            "occ_pooled_wilson95: Wilson 95% on sources pooled over seeds"},
                              indent=1))
    for t in table:
        print(f"{t['variant']:8s} d={t['dim']:3d} r={t['r']:4g} seeds={t['seeds']} exact={t['exact']:.3f} "
              f"occ max={t['occ_max']:.4f} mean={t['occ_mean']:.4f} t95=[{t['occ_mean_t95'][0]:.4f},{t['occ_mean_t95'][1]:.4f}] "
              f"pooled {t['occ_pooled_k']}/{t['occ_pooled_n']} W95=[{t['occ_pooled_wilson95'][0]:.4f},{t['occ_pooled_wilson95'][1]:.4f}] "
              f"none {t['none_range'][0]:.2f}-{t['none_range'][1]:.2f}")
    for f in failures:
        print("UNFINISHED", f)


if __name__ == "__main__":
    main()
