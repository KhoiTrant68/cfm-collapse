"""Paper B, re-review 2026-12-05 (R7 residual): paired seen-minus-unseen intervals at every swap level and
under every landing criterion, for all seven models.

The appendix gave paired intervals for =L at four levels and summarised the landing criteria by one log ratio.
This script gives, for every model and with the same paired bootstrap over the 500 latents (B = 4000; the
two arms share network, latents and learned trajectory, so the same resampled latent indices are used in both):

  =L        seen - unseen difference of the =L share at each of the 8 swap levels s;
  landing   seen - unseen difference of the share of exact->net endpoints on a training image at each s,
            under the four on-atom criteria (d1/d2 < 0.2, < 1/3, < 0.5; d1 < d_abs);
  half      log ratio of the seen and unseen half-landing levels under each criterion, on the nominal axis
            and on the geometric-mean axis (log-s interpolation; paperB_seen_unseen_stats.half).

Resamples: the five models of results/paperB_20261201 draw their latent indices exactly as
paperB_seen_unseen_stats.py (one generator seeded 20261203, one draw per model in its order), and the two
models of results/paperB_e5_20261204 as E5_STATS.json (one generator seeded 20261204: the 50000-image subset-
recipe model, then the second 2000-image model), so every interval already printed is reproduced, and is
checked against those files below. Writes results/paperB_rr_20261206/PAIRED_ALL.{json,md}.

    PYTHONPATH=. /mnt/data/khoitm8/envs/bench/bin/python -m scripts.mechanism.paperB_paired_all_levels
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np

from scripts.mechanism.paperB_seen_unseen_stats import (B, ORDER, RATIO, SEED, SW, THR, ci, effective_levels,
                                                        eqL, half, load, on_curves)

E5 = pathlib.Path("results/paperB_e5_20261204")
OUT = pathlib.Path("results/paperB_rr_20261206")
E5_ORDER = ["sub50000", "sub2000s1"]
NAME = {"sub500s0": "500, first", "sub500s1": "500, second", "sub2000": "2000, first", "sub2000s1": "2000, second",
        "sub1000": "1000, 0.5 Mimg", "sub50000": "50000, subset recipe", "public": "public (50000)"}
CRITS = ["0.2", "1/3", "0.5", "abs"]


def load_any(m, arm):
    if m in E5_ORDER:
        return np.load(E5 / f"{m}_{arm}" / "swap_per_sample.npz")
    return load(m, arm)


def model_stats(m, idx, d_abs):
    a, b = load_any(m, "seen"), load_any(m, "unseen")
    assert np.array_equal(a["label"], b["label"])
    swaps = np.asarray(a["swap_sigmas"], float)
    axes = {"nominal": swaps,
            "effective": np.array([x["s_eff"] for x in effective_levels(np.asarray(a["sigma"], float), swaps)])}
    r = {"n": int(len(a["label"])), "swaps": swaps.tolist(), "eqL": [], "landing": {}, "half": {}}
    for s in swaps:
        ea, eb = eqL(a, s), eqL(b, s)
        r["eqL"].append({"s": float(s), "seen": float(ea.mean()), "unseen": float(eb.mean()),
                         "diff": float(ea.mean() - eb.mean()), "ci": ci(ea[idx].mean(1) - eb[idx].mean(1))})
    for crit in CRITS:
        ca, cb = on_curves(a, swaps, crit, d_abs), on_curves(b, swaps, crit, d_abs)   # (levels, n)
        r["landing"][crit] = [{"s": float(s), "seen": float(ca[k].mean()), "unseen": float(cb[k].mean()),
                               "diff": float(ca[k].mean() - cb[k].mean()),
                               "ci": ci(ca[k][idx].mean(1) - cb[k][idx].mean(1))} for k, s in enumerate(swaps)]
        for ax, sax in axes.items():
            va, ta = half(sax, ca.mean(1)); vb, tb = half(sax, cb.mean(1))
            bl = np.array([math.log(half(sax, ca[:, idx[j]].mean(1))[0]) - math.log(half(sax, cb[:, idx[j]].mean(1))[0])
                           for j in range(len(idx))])
            r["half"][f"{crit}|{ax}"] = {"seen": [va, ta], "unseen": [vb, tb], "log_ratio": math.log(va) - math.log(vb),
                                         "ci": ci(bl)}
    return r


def main():
    z5 = load("sub500s0", "seen")
    r5 = z5["learned:d1"] / z5["learned:d2"]
    d_abs = 2.0 * float(np.median(z5["learned:d1"][r5 < RATIO]))
    res = {"script": "scripts/mechanism/paperB_paired_all_levels.py", "d_abs": d_abs,
           "bootstrap": {"B": B, "seeds": {"paperB_20261201": SEED, "paperB_e5_20261204": 20261204},
                         "unit": "latent (paired: same indices in both arms)", "interval": "95% percentile"},
           "models": {}}
    rng = np.random.default_rng(SEED)
    for m in ORDER:
        n = len(load(m, "seen")["label"])
        res["models"][m] = model_stats(m, rng.integers(0, n, size=(B, n)), d_abs)
        print("done", m, flush=True)
    rng = np.random.default_rng(20261204)
    for m in E5_ORDER:
        n = len(load_any(m, "seen")["label"])
        res["models"][m] = model_stats(m, rng.integers(0, n, size=(B, n)), d_abs)
        print("done", m, flush=True)
    # consistency with the files the paper already cites
    old = json.loads((pathlib.Path("results/paperB_20261203") / "SEEN_UNSEEN_STATS.json").read_text())["models"]
    e5 = json.loads((E5 / "E5_STATS.json").read_text())
    chk = []
    for m in ORDER:
        for e_new, e_old in zip(res["models"][m]["eqL"], old[m]["eqL"]):
            chk.append(abs(e_new["ci"][0] - e_old["ci"][0]) < 1e-12 and abs(e_new["ci"][1] - e_old["ci"][1]) < 1e-12)
        for k, v in old[m]["landing"].items():
            chk.append(np.allclose(res["models"][m]["half"][k]["ci"], v["log_ratio_ci"], atol=1e-12))
    for m, key in (("sub50000", "sub50000_s0"), ("sub2000s1", "sub2000_s1")):
        for e in res["models"][m]["eqL"]:
            chk.append(np.allclose(e["ci"], e5[key]["eqL"][f"{e['s']:g}"][3], atol=1e-12))
        chk.append(np.allclose(res["models"][m]["half"]["1/3|nominal"]["ci"], e5[key]["half_land_logratio_ci"], atol=1e-12))
    res["reproduces_cited_intervals"] = {"checked": len(chk), "equal": int(sum(chk))}
    print("reproduces cited intervals:", res["reproduces_cited_intervals"], flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "PAIRED_ALL.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    allm = ORDER + E5_ORDER
    f = lambda e: f"{e['diff']:+.3f} [{e['ci'][0]:+.3f}, {e['ci'][1]:+.3f}]"
    L = ["# Paired seen-minus-unseen differences at every swap level and criterion (paper B, R7)", "",
         f"Paired bootstrap over the 500 latents, B = {B}; 95% percentile intervals. d_abs = {d_abs:.3f}.",
         f"Reproduces the intervals already cited: {res['reproduces_cited_intervals']}.", "",
         "## =L, seen - unseen [95% CI]", "", "| model | " + " | ".join(f"s={s:g}" for s in res["models"]["public"]["swaps"]) + " |",
         "|---" * 9 + "|"]
    for m in allm:
        L.append(f"| {NAME[m]} | " + " | ".join(f(e) for e in res["models"][m]["eqL"]) + " |")
    for crit in CRITS:
        L += ["", f"## Landing share (exact->net on a training image), criterion {crit}, seen - unseen [95% CI]", "",
              "| model | " + " | ".join(f"s={s:g}" for s in res["models"]["public"]["swaps"]) + " |", "|---" * 9 + "|"]
        for m in allm:
            L.append(f"| {NAME[m]} | " + " | ".join(f(e) for e in res["models"][m]["landing"][crit]) + " |")
    L += ["", "## Half-landing level, log(seen/unseen) [95% CI]", "",
          "| model | " + " | ".join(f"{c} {ax}" for c in CRITS for ax in ("nominal", "effective")) + " |", "|---" * 9 + "|"]
    for m in allm:
        h = res["models"][m]["half"]
        L.append(f"| {NAME[m]} | " + " | ".join(
            f"{h[f'{c}|{ax}']['log_ratio']:+.2f} [{h[f'{c}|{ax}']['ci'][0]:+.2f}, {h[f'{c}|{ax}']['ci'][1]:+.2f}]"
            for c in CRITS for ax in ("nominal", "effective")) + " |")
    (OUT / "PAIRED_ALL.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
